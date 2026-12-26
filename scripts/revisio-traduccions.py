#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Full de càlcul perquè una persona nativa revisi el castellà o l'anglès del web, i importació de les correccions.

  python3 scripts/revisio-traduccions.py            crea notes/revisio-traduccions-es.xlsx i -en.xlsx
  python3 scripts/revisio-traduccions.py import FITXER.xlsx
                                                    passa la columna «Correcció» a build/i18n/<llengua>.NN.tsv
                                                    i build/i18n/js.<llengua>.NN.tsv (i després cal compilar)

Primer cal haver compilat (python3 build/build.py), perquè llegeix build/i18n/units.tsv i unit-pages.tsv.
Les files surten per prioritat: 1 = urgències i seguretat (i el que surt a totes les pàgines), 2 = contingut de salut,
3 = la resta. Necessita openpyxl.
"""
import datetime
import glob
import os
import re
import sys

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N = os.path.join(ROOT, "build", "i18n")
sys.path.insert(0, os.path.join(ROOT, "build"))
import jsi18n  # noqa: E402

SAFETY_PAGES = {"ajuda.html", "pla-seguretat.html", "calma.html", "cribratges.html", "trastorns/autolesions-suicidi.html", "trobar-centres.html",
                "ajuda-facil.html", "calma-facil.html", "pla-seguretat-facil.html", "situacio-dol-suicidi.html", "situacio-violencia-masclista.html"}
SAFETY_JS = {"calma.js", "cribratges.js", "cribratges-logica.js", "seguretat.js", "sortida.js", "centres.js"}
OTHER_PAGES = {"avis-legal.html", "privacitat.html", "accessibilitat.html", "fonts-i-revisio.html", "meves-dades.html", "cerca.html"}
EVERYWHERE = 40  # una unitat que surt en tantes pàgines és de la capçalera, el peu o la barra d'ajuda urgent

TXT = {
    "es": dict(
        sheet="Textos", info="Instrucciones",
        head=["Prioridad", "Dónde aparece", "Clave", "Original (catalán)", "Traducción actual", "Corrección", "Comentario"],
        all="Todas las páginas", lang_name="castellano",
        intro=[
            "Revisión del castellano de Psicòleg",
            "",
            "Psicòleg es un web de información sobre salud mental, escrito en catalán y traducido al castellano y al inglés. "
            "Te pedimos que revises si el castellano suena natural, es correcto y se entiende bien. No hace falta revisar el contenido clínico.",
            "",
            "Cómo hacerlo:",
            "1. En la hoja «Textos», lee la columna «Traducción actual». Si quieres ver el texto en su contexto, la columna «Dónde aparece» dice en qué página está (por ejemplo, es/ajuda.html).",
            "2. Si algo se puede mejorar, escribe el texto completo corregido en la columna «Corrección». Si está bien, déjala vacía.",
            "3. Si tienes una duda o una propuesta que no es una corrección, escríbela en «Comentario».",
            "4. Empieza por la prioridad 1 (urgencias, seguridad y lo que sale en todas las páginas). Si no tienes tiempo para todo, con la prioridad 1 y 2 ya es una gran ayuda.",
            "",
            "Muy importante:",
            "• Deja exactamente igual las marcas como <a#0>…</a>, <strong>…</strong> o {0}: son enlaces, negritas o números que el web pone solo.",
            "• Usamos «comillas latinas» y formas inclusivas como «solo/a».",
            "• Tuteamos al lector (tú), con un tono cercano y sin tecnicismos.",
            "• Los títulos de las fuentes en catalán o inglés se dejan en el idioma original.",
            "",
            "Gracias por tu ayuda.",
        ]),
    "en": dict(
        sheet="Texts", info="Instructions",
        head=["Priority", "Where it appears", "Key", "Original (Catalan)", "Current translation", "Correction", "Comment"],
        all="Every page", lang_name="English",
        intro=[
            "English review for Psicòleg",
            "",
            "Psicòleg is a mental health information website, written in Catalan and translated into Spanish and English. "
            "We would like you to check whether the English sounds natural, is correct and is easy to understand. You do not need to review the clinical content.",
            "",
            "How to do it:",
            "1. In the «Texts» sheet, read the «Current translation» column. To see a text in context, «Where it appears» tells you the page (for example, en/ajuda.html).",
            "2. If something could be better, write the full corrected text in the «Correction» column. If it is fine, leave it empty.",
            "3. If you have a question or a suggestion that is not a correction, write it in «Comment».",
            "4. Start with priority 1 (urgent help, safety and text shown on every page). If you cannot do everything, priorities 1 and 2 already help a lot.",
            "",
            "Very important:",
            "• Keep markers such as <a#0>…</a>, <strong>…</strong> or {0} exactly as they are: they are links, bold text or numbers the site fills in.",
            "• We use British English, “curly quotes” and gender-neutral wording.",
            "• We speak to the reader as “you”, in a warm, plain tone without jargon.",
            "• Source titles in Catalan are translated; titles in English stay as they are. The services described are in Catalonia, Spain.",
            "",
            "Thank you for your help.",
        ]),
}


def read_tr(lang):
    d = {}
    for p in sorted(glob.glob(os.path.join(I18N, f"{lang}.*.tsv"))):
        for line in open(p, encoding="utf-8"):
            if "\t" in line and not line.startswith("#"):
                h, t = line.rstrip("\n").split("\t", 1)
                d[h] = t
    return d


def js_files():
    """Cadena del JavaScript -> fitxers on surt."""
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "js", "*.js"))):
        src = open(p, encoding="utf-8").read()
        for m in jsi18n.PAT.finditer(src):
            for g in m.groups():
                if g is not None:
                    out.setdefault(jsi18n.unesc(g), set()).add(os.path.basename(p))
        for m in re.finditer(r"PSI\.[tf]\(\s*'((?:[^'\\\n]|\\.)*)'", src):
            out.setdefault(jsi18n.unesc(m.group(1)), set()).add(os.path.basename(p))
    return out


def page_priority(p):
    if p in SAFETY_PAGES:
        return 1
    if p in OTHER_PAGES:
        return 3
    return 2


def rows(lang):
    units = [l.rstrip("\n").split("\t", 1) for l in open(os.path.join(I18N, "units.tsv"), encoding="utf-8") if "\t" in l]
    pages = {}
    for l in open(os.path.join(I18N, "unit-pages.tsv"), encoding="utf-8"):
        h, _, ps = l.rstrip("\n").partition("\t")
        pages[h] = ps.split()
    tr = read_tr(lang)
    pre = lang + "/"
    out = []
    for i, (h, ca) in enumerate(units):
        ps = pages.get(h, [])
        if len(ps) >= EVERYWHERE:
            prio, where = 1, TXT[lang]["all"]
        else:
            prio = min((page_priority(p) for p in ps), default=3)
            where = ", ".join(pre + p for p in ps[:3]) + (f" (+{len(ps) - 3})" if len(ps) > 3 else "")
        out.append((prio, where, h, ca, tr.get(h, ""), i))
    jtr = jsi18n.load(lang)
    files = js_files()
    for i, k in enumerate(l.rstrip("\n") for l in open(os.path.join(I18N, "js-units.tsv"), encoding="utf-8") if l.strip()):
        k = jsi18n.unesc_tsv(k)
        fs = sorted(files.get(k, ()))
        prio = 1 if SAFETY_JS & set(fs) else 2
        out.append((prio, ", ".join("js/" + f for f in fs), "js", k, jtr.get(k, ""), 100000 + i))
    out.sort(key=lambda r: (r[0], r[5]))
    return out


def export():
    for lang in ("es", "en"):
        t = TXT[lang]
        wb = Workbook()
        wb.properties.subject = "psicoleg-traduccions-" + lang
        info = wb.active
        info.title = t["info"]
        for r, line in enumerate(t["intro"], 1):
            c = info.cell(row=r, column=1, value=line)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if r == 1:
                c.font = Font(bold=True, size=14)
        info.column_dimensions["A"].width = 110
        ws = wb.create_sheet(t["sheet"])
        ws.append(t["head"])
        for c in ws[1]:
            c.font = Font(bold=True)
        data = rows(lang)
        for prio, where, key, ca, cur, _ in data:
            ws.append([prio, where, key, ca, cur, "", ""])
        widths = [9, 28, 8, 55, 55, 55, 30]
        for i, w in enumerate(widths):
            ws.column_dimensions["ABCDEFG"[i]].width = w
        yellow = PatternFill("solid", fgColor="FFF6D5")
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
            row[5].fill = yellow
        ws.freeze_panes = "D2"
        ws.auto_filter.ref = f"A1:G{ws.max_row}"
        path = os.path.join(ROOT, "notes", f"revisio-traduccions-{lang}.xlsx")
        wb.save(path)
        n1 = sum(1 for r in data if r[0] == 1)
        print(f"{os.path.relpath(path, ROOT)}: {len(data)} textos ({n1} de prioritat 1)")


TAG = re.compile(r"</?[a-z]+(?:#\d+)?>")


def problems(ca, new, is_js):
    if is_js:
        a = sorted(re.findall(r"</?[a-zA-Z]+|\{\d+\}", ca))
        b = sorted(re.findall(r"</?[a-zA-Z]+|\{\d+\}", new))
        return "" if a == b else "les etiquetes HTML o els {0} no coincideixen amb l'original"
    if sorted(TAG.findall(ca)) != sorted(TAG.findall(new)):
        return "les marques <a#0>, <strong>… no coincideixen amb l'original"
    if re.search(r"&(?!amp;|lt;|gt;|quot;|#\d+;)", new):
        return "hi ha un «&» sense escapar (cal escriure &amp;)"
    return ""


def next_file(pattern):
    nums = [int(m.group(1)) for p in glob.glob(os.path.join(I18N, pattern.replace("NN", "*")))
            for m in [re.search(r"\.(\d+)\.tsv$", p)] if m]
    return os.path.join(I18N, pattern.replace("NN", f"{max(nums, default=0) + 1:02d}"))


def do_import(path):
    wb = load_workbook(path)
    subj = wb.properties.subject or ""
    m = re.search(r"traduccions-(es|en)$", subj) or re.search(r"-(es|en)\.xlsx$", os.path.basename(path))
    if not m:
        sys.exit("No sé de quina llengua és el fitxer (esperava psicoleg-traduccions-es o -en).")
    lang = m.group(1)
    ws = wb[TXT[lang]["sheet"]]
    html_rows, js_rows, errors = [], [], []
    for r, row in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
        _, _, key, ca, cur, new = (list(row) + [None] * 7)[:6]
        new = (new or "").strip()
        if not new or new == (cur or "").strip():
            continue
        is_js = key == "js"
        err = problems(ca or "", new, is_js)
        if err:
            errors.append(f"fila {r}: {err}")
            continue
        (js_rows if is_js else html_rows).append((key, ca, new))
    stamp = datetime.date.today().isoformat()
    if html_rows:
        p = next_file(f"{lang}.NN.tsv")
        with open(p, "w", encoding="utf-8") as f:
            f.write(f"# Correccions de la revisió nativa ({stamp})\n")
            for key, _, new in html_rows:
                f.write(f"{key}\t{new}\n")
        print(f"{os.path.relpath(p, ROOT)}: {len(html_rows)} correccions")
    if js_rows:
        p = next_file(f"js.{lang}.NN.tsv")
        with open(p, "w", encoding="utf-8") as f:
            f.write(f"# Correccions de la revisió nativa ({stamp})\n")
            for _, ca, new in js_rows:
                f.write(jsi18n.esc(ca) + "\t" + jsi18n.esc(new) + "\n")
        print(f"{os.path.relpath(p, ROOT)}: {len(js_rows)} correccions")
    if not html_rows and not js_rows:
        print("No hi ha cap correcció nova.")
    for e in errors:
        print("NO IMPORTAT,", e)
    if html_rows or js_rows:
        print("Ara compila: python3 build/build.py --strict")
    return 1 if errors else 0


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "import":
        sys.exit(do_import(sys.argv[2]))
    export()
