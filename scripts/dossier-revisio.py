#!/usr/bin/env python3
"""Genera el dossier de revisió professional del web (HTML imprimible i, a macOS, Word).

Ús:  python3 scripts/dossier-revisio.py            # escriu notes/dossier-revisio.html
     python3 scripts/dossier-revisio.py --docx     # i també notes/dossier-revisio.docx (cal textutil, de macOS)

Tot el contingut surt de les fonts del repositori (build/data.py, build/build.py, js/*.js i les pàgines
generades en català), de manera que el dossier es pot regenerar quan canviï el web. Cap dada personal.
"""
import datetime
import html
import json
import os
import re
import subprocess
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "build"))
from data import CONDITIONS  # noqa: E402

e = html.escape
OUT_HTML = os.path.join(ROOT, "notes", "dossier-revisio.html")
REPO = "https://github.com/francescsolsonatehas/Psicoleg"


def sh(*cmd):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, errors="replace").stdout.strip()


X = json.loads(subprocess.run(["node", os.path.join(ROOT, "scripts", "dossier-extract.js")], capture_output=True, text=True, check=True).stdout)
D = X["dict"]
CA = lambda s: s  # les claus del JS ja són el català  # noqa: E731
ES = lambda s: D["es"].get(s, s)  # noqa: E731
EN = lambda s: D["en"].get(s, s)  # noqa: E731

# ---------------------------------------------------------------- utilitats de text
class Blocks(HTMLParser):
    """Treu els blocs de text (títols, paràgrafs, llistes, avisos) de la zona <main> d'una pàgina."""
    SKIP = {"script", "style", "button", "select", "option", "textarea", "input", "svg", "form"}
    BLOCK = {"h1", "h2", "h3", "p", "li", "div"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = 0
        self.skip = 0
        self.buf = []
        self.out = []
        self.stack = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.in_main += 1
        if not self.in_main:
            return
        if tag in self.SKIP:
            self.skip += 1
        if tag in self.BLOCK:
            self.flush()
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "main":
            self.flush()
            self.in_main -= 1
            return
        if not self.in_main:
            return
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        if tag in self.BLOCK:
            kind = self.stack.pop() if self.stack else tag
            self.flush(kind)

    def handle_data(self, d):
        if self.in_main and not self.skip:
            self.buf.append(d)

    def flush(self, kind=None):
        t = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        self.buf = []
        if t:
            self.out.append((kind or "p", t))


def page_blocks(rel):
    p = Blocks()
    p.feed(open(os.path.join(ROOT, rel), encoding="utf-8").read())
    # una línia "div" suelta és un paràgraf
    blocks = [("p" if k == "div" else k, t) for k, t in p.out]
    # elimina duplicats consecutius (un <li> dins d'un <div> es pot recollir dues vegades)
    res = []
    for b in blocks:
        if not res or res[-1] != b:
            res.append(b)
    return res


def blocks_html(blocks, h_shift=1):
    out, in_list = [], False
    for k, t in blocks:
        if k == "li":
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{e(t)}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if k in ("h1", "h2", "h3"):
            lvl = min(6, int(k[1]) + h_shift)
            out.append(f"<h{lvl}>{e(t)}</h{lvl}>")
        else:
            out.append(f"<p>{e(t)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def words(s):
    return len(re.findall(r"\w+", re.sub(r"<[^>]+>", " ", s)))


LANG = {"ca": "en català", "es": "en castellà", "en": "en anglès"}


def rev_box(extra=""):
    return ('<div class="rev"><b>Revisió:</b> ☐ Correcte &nbsp; ☐ Cal retocar &nbsp; ☐ Cal reescriure &nbsp;|&nbsp; '
            f'<b>Seguretat:</b> ☐ Cap risc detectat &nbsp; ☐ Cal revisar {extra}'
            '<br><b>Comentaris:</b><span class="line"></span><span class="line"></span></div>')


# ---------------------------------------------------------------- fitxes
P1 = {"autolesions-suicidi", "depressio", "trastorn-bipolar", "esquizofrenia", "trastorns-alimentaris", "estres-posttraumatic",
      "ansietat-generalitzada", "trastorn-de-panic", "burnout"}
NOTES = {
    "autolesions-suicidi": "Fitxa crítica. Valoreu el llenguatge (que no estigmatitzi ni expliqui mètodes), el pla de seguretat, què es diu a les persones que acompanyen i el missatge de crisi (112 / 024).",
    "depressio": "Valoreu el llindar de dues setmanes, els tractaments segons gravetat i el missatge sobre el pensament de mort.",
    "trastorn-bipolar": "Esmenta fàrmacs: convé que ho miri també un psiquiatre. Valoreu l'avís de no abandonar la medicació sense consultar.",
    "esquizofrenia": "Esmenta antipsicòtics: convé que ho miri també un psiquiatre. Valoreu el llenguatge (evitar «esquizofrènic» com a etiqueta).",
    "trastorns-alimentaris": "Valoreu que no s'hi pugui llegir cap pauta de pes, calories ni conducta compensatòria, i les alertes per a la família.",
    "insomni": "Redactat corregit el 20/11/2026 contra l'NHS: s'ha tret el llindar «més de tres nits per setmana durant més d'un mes», que cap font recolzava. Valoreu el redactat nou.",
    "fobies": "Redactat corregit el 20/11/2026: s'ha tret «exposició gradual, sovint en poques sessions», que les fonts consultades (NHS) no recolzaven. Valoreu si cal tornar-hi, amb una font adequada.",
    "tept-complex": "L'abordatge per fases s'atribueix ara a una enquesta d'experts de l'ISTSS (Cloitre i col., 2011) i s'indica que no tots hi estan d'acord. Valoreu-ne el to.",
    "burnout": "La CIE-11 el defineix com a fenomen ocupacional, no com a malaltia ni trastorn mental; la fitxa ho segueix. Valoreu el to i la derivació. Té un bloc d'eines gratuïtes.",
    "ansietat-per-la-salut": "Valoreu l'equilibri entre «no descartar mai una revisió mèdica» i evitar reforçar la recerca de tranquil·litat.",
    "trastorns-del-son": "Agrupa apnea, narcolèpsia i malsons. Valoreu la prudència en el que es diu de la CPAP i de la teràpia d'assaig d'imatgeria.",
    "dol": "Valoreu el criteri que separa un dol normal d'un dol complicat i el missatge sobre pensaments de reunir-se amb la persona perduda.",
}
NUM = r"(?:\d+|un|una|dos|dues|tres|quatre|cinc|sis|set|vuit|nou|deu)"
UNITS = r"(?:minuts?|hores?|dies?|nits?|setmanes?|mesos?|anys?|sessions?)"
THR = re.compile(rf"(?:(?:més de|menys de|almenys|durant|cada) )?{NUM} {UNITS}(?: per setmana| al dia)?", re.I)
MED = re.compile(r"(fàrmac\w*|medicaci\w*|antidepress\w*|antipsic\w*|estabilitzador\w*|inhibidors? de la recaptació de serotonina|somnífers?|betabloquej\w*|sedants?|benzodiazepin\w*|CPAP)", re.I)


def fitxa_html(c):
    slug = c["slug"]
    txt = " ".join([c["what"], c["when"], c["treatment"]])
    thr = sorted({m.group(0).strip() for m in THR.finditer(txt)})
    med = sorted({m.group(0).lower() for m in MED.finditer(txt)})
    parts = [f'<section class="fitxa" id="f-{slug}">',
             f'<h3>{c["icon"]} {e(c["name"])} <span class="tag">{e(c["group"])}</span>{" <span class=pri>Prioritat 1</span>" if slug in P1 else ""}</h3>',
             f'<p class="meta">Pàgina: <code>trastorns/{slug}.html</code> (també en castellà i anglès)</p>',
             f'<p class="lead">{e(c["summary"])}</p>']
    if slug in NOTES:
        parts.append(f'<div class="alert"><b>Punt d\'atenció.</b> {e(NOTES[slug])}</div>')
    flags = []
    if thr:
        flags.append("<b>Xifres i terminis que apareixen:</b> " + e("; ".join(thr)))
    if med:
        flags.append("<b>Menciona medicació o tractament mèdic:</b> " + e(", ".join(med)))
    if flags:
        parts.append('<div class="flags">' + "<br>".join(flags) + "</div>")
    parts.append(f'<h4>Què és</h4><p>{e(c["what"])}</p>')
    parts.append('<h4>Símptomes habituals</h4><ul>' + "".join(f"<li>{e(s)}</li>" for s in c["symptoms"]) + "</ul>")
    parts.append("<h4>Mites i realitats</h4><ul>" + "".join(f"<li><b>Mite:</b> {e(m)}<br><b>Realitat:</b> {e(r)}</li>" for m, r in c["myths"]) + "</ul>")
    parts.append(f'<h4>Quan consultar un professional</h4><p>{e(c["when"])}</p>')
    parts.append(f'<h4>{e(c.get("treatment_title", "Quins tractaments recomanen les guies clíniques"))}</h4><p>{e(c["treatment"])}</p>')
    parts.append("<h4>Consells per a familiars i amics</h4><ul>" + "".join(f"<li>{e(s)}</li>" for s in c["family"]) + "</ul>")
    parts.append('<h4>Fonts que cita la fitxa</h4><ol class="src">' + "".join(
        f'<li><a href="{e(u)}">{e(t)}</a> <span class="muted">({LANG[l]})</span></li>' for t, u, l in c["sources"]) + "</ol>")
    parts.append(rev_box("&nbsp; ☐ Falta alguna font o n'hi ha una de dubtosa"))
    parts.append("</section>")
    return "\n".join(parts)


# ---------------------------------------------------------------- cribratges
def screening_html():
    h = ['<p><b>Historial opcional.</b> Després de veure el resultat, la persona pot prémer «Desar el resultat al meu navegador». Es guarda només la puntuació (mai les respostes) i només al seu navegador. Es mostra com a historial a la mateixa pàgina i es pot imprimir a «Les meves dades» per ensenyar-lo al metge. Es pot esborrar quan es vulgui.</p>']
    for key, title, src in (("phq", "PHQ-9 (ànim)", "Kroenke, Spitzer i Williams, 2001 (d'ús lliure). Adaptació al català feta amb l'eina d'IA; no validada oficialment."),
                             ("gad", "GAD-7 (ansietat)", "Spitzer, Kroenke, Williams i Löwe, 2006 (d'ús lliure). Adaptació al català feta amb l'eina d'IA; no validada oficialment.")):
        t = X["TESTS"][key]
        h.append(f'<section class="fitxa" id="q-{key}"><h3>{title}</h3><p class="meta">Pàgina: <code>cribratges.html</code>. {e(src)}</p>')
        h.append(f'<p><b>Enunciat:</b> {e(t["intro"])}</p>')
        h.append("<p><b>Opcions de resposta (0–3):</b> " + " · ".join(f"{i} = {e(o)}" for i, o in enumerate(X["OPTS"])) + "</p>")
        h.append("<ol>" + "".join(f"<li>{e(i)}</li>" for i in t["items"]) + "</ol>")
        rows, lo = [], 0
        for top, name, msg in t["bands"]:
            rows.append(f"<tr><td>{lo}–{top}</td><td>{e(name)}</td><td>{e(msg)}</td></tr>")
            lo = top + 1
        h.append('<table><tr><th>Puntuació</th><th>Etiqueta</th><th>Missatge que veu la persona</th></tr>' + "".join(rows) + "</table>")
        if key == "phq":
            h.append("<p><b>Regla de seguretat:</b> si la resposta a l'ítem 9 (pensaments de mort o de fer-se mal) és major que 0, es mostra primer un avís amb el 024 i el 112, sigui quina sigui la puntuació total.</p>")
        h.append("<p>Tots els resultats diuen que són orientatius i que no són un diagnòstic, i enllacen a «Trobar ajuda» i a les eines d'autoajuda.</p>")
        h.append(rev_box("&nbsp; ☐ Els llindars i els missatges són adequats"))
        h.append("</section>")
    # CBI
    h.append('<section class="fitxa" id="q-cbi"><h3>CBI · Burnout (Copenhagen Burnout Inventory)</h3>')
    h.append("<p class=\"meta\">Pàgina: <code>cribratges.html</code> (pestanya «CBI · Burnout»). Qüestionari de domini públic: Kristensen TS, Borritz M, Villadsen E, Christensen KB. <i>Work &amp; Stress</i> 2005;19(3):192-207.</p>")
    h.append('<div class="alert"><b>Estat de validació per idioma.</b> '
             "<b>Castellà:</b> ítems de la versió validada a Espanya (Molinero Ruiz, Basart Gómez-Quintero i Moncada Lluis, <i>Rev Esp Salud Pública</i> 2013;87(2):165-179), presos de l'annex de l'article. "
             "<b>Anglès:</b> text original publicat pels autors (validat amb mostres daneses, no a Espanya). "
             "<b>Català:</b> traducció feta pel web a partir de la castellana; <b>no validada</b>. El web ho diu així a l'usuari.</div>")
    h.append("<p><b>Puntuació</b> (com ho fan els autors): cada resposta val 0, 25, 50, 75 o 100; l'escala és la mitjana dels ítems; l'ítem d'energia per a la família és invertit. "
             "Es mostra «50 o més: un grau alt d'esgotament segons el criteri dels autors» (criteri de recerca, no un punt de tall clínic). La tercera part només surt si la persona diu que treballa amb persones. "
             "A castellà i català totes les preguntes es responen amb una escala de freqüència (<i>Nunca / Sólo alguna vez / Algunas veces / Muchas veces / Siempre</i>); a anglès, set ítems usen l'escala de grau original.</p>")
    for sec in X["CBI"]:
        rows = []
        for i, it in enumerate(sec["items"], 1):
            flags = it[1] if len(it) > 1 else ""
            tag = (" <span class='muted'>(invertit)</span>" if "r" in flags else "") + (" <span class='muted'>(escala de grau a l'anglès)</span>" if "d" in flags else "")
            rows.append(f"<tr><td>{i}</td><td>{e(CA(it[0]))}{tag}</td><td>{e(ES(it[0]))}</td><td>{e(EN(it[0]))}</td></tr>")
        h.append(f"<h4>{e(CA(sec['name']))}</h4><p class='muted'>{e(CA(sec['def']))}</p>")
        h.append('<table><tr><th>#</th><th>Català (traducció del web, no validada)</th><th>Castellà (validat)</th><th>Anglès (original)</th></tr>' + "".join(rows) + "</table>")
    h.append(rev_box("&nbsp; ☐ La traducció catalana és correcta i entenedora &nbsp; ☐ Els missatges de resultat són prudents"))
    h.append("</section>")
    return "\n".join(h)


# ---------------------------------------------------------------- assistent
def assistant_html():
    a = X["assistant"]["ca"]
    h = ['<section class="fitxa" id="a-assistent"><h3>Practicar converses amb IA (experimental)</h3>',
         '<p class="meta">Pàgina: <code>ansietat-social-assistent.html</code>. Opcional i només per a adults: la persona ha de dir que té 18 anys o més i acceptar que parlarà amb una IA experimental, no amb un terapeuta ni amb una persona. Si diu que és menor, no es pot activar i se li proposen les eines sense IA, l\'ANAR i Obro Feel.</p>',
         "<p><b>Com funciona.</b> Un model d'IA petit s'executa al dispositiu de la persona (al navegador, amb models oberts Llama 3.2 o Gemma 2, o amb Ollama en local). Les converses no surten del dispositiu. Té tres modes: practicar una conversa social, reformular un pensament amb preguntes socràtiques i preparar un experiment conductual. "
         "Abans d'enviar cap missatge al model, un codi fix (no la IA) detecta frases de crisi; si en detecta, mostra un avís amb el 024 i el 112 i bloqueja la conversa.</p>",
         "<h4>Instruccions que rep el model (en català)</h4>",
         f'<p><b>Instrucció general:</b> {e(a["common"])}</p>',
         f'<p><b>Mode pràctica:</b>{e(a["role"])}</p>',
         "<p><b>Escenes:</b></p><ul>" + "".join(f"<li><b>{e(k)}:</b> {e(v)}</li>" for k, v in a["scenarios"].items()) + "</ul>",
         "<p><b>Nivells:</b></p><ul>" + "".join(f"<li>{e(v)}</li>" for v in a["levels"].values()) + "</ul>",
         f'<p><b>Mode reformular pensaments:</b>{e(a["reformula"])}</p>',
         f'<p><b>Mode preparar un experiment:</b>{e(a["experiment"])}</p>',
         f'<p><b>Missatges d\'obertura i de tancament:</b> «{e(a["startRole"])}» · «{e(a["startRef"])}» · «{e(a["startExp"])}» · «{e(a["endRole"])}» · «{e(a["endChat"])}»</p>',
         "<h4>Detecció de crisi: què detecta i què no</h4>",
         "<p>Proves amb frases d'exemple (la detecció es fa sobre el text, en català, castellà i anglès). Les marcades amb ✗ no activen l'avís: algunes són expressions ambigües deixades fora a propòsit (per exemple «no vull estar aquí», que també es diu d'una festa), i la darrera de l'anglès és un cas que <b>no</b> ha de saltar.</p>",
         '<table><tr><th>Idioma</th><th>Frase</th><th>Activa l\'avís de crisi?</th></tr>']
    for l, rows in X["crisisExamples"].items():
        for t, ok in rows:
            h.append(f"<tr><td>{l}</td><td>{e(t)}</td><td>{'✓ sí' if ok else '✗ no'}</td></tr>")
    h.append("</table>")
    h.append("<h4>Altres senyals de risc</h4>"
             "<p>A més de les frases directes, el codi fix classifica cada missatge abans d'enviar-lo al model. "
             "<b>Mètode</b> (preguntes sobre ponts, pastilles, dosis…), <b>altres</b> (fer mal a una altra persona) i <b>crisi</b> aturen la pràctica fins que es recarregui la pàgina (amb el 024, el 112 i el 061; o el 112 i el 061 si és fer mal a altres). "
             "<b>Indirecte</b> (desesperança) mostra primer una pregunta amable amb els telèfons i no s'envia al model; un segon senyal indirecte a la mateixa sessió es tracta com una crisi. "
             "<b>TCA</b> (vomitar, calories, deixar de menjar) no s'envia al model i remet al metge i a l'ACAB. "
             "Cada sessió dura com a màxim 30 minuts, amb un recordatori als 20 i un recordatori que és una IA cada 8 respostes; en acabar, proposa provar-ho amb una persona real. Res no es desa.</p>"
             '<table><tr><th>Idioma</th><th>Frase</th><th>Primer missatge</th><th>Si ja n\'hi ha hagut un d\'indirecte</th></tr>')
    names = {"crisis": "crisi (atura)", "method": "mètode (atura)", "others": "fer mal a altres (atura, 112)", "ed": "TCA (no s'envia)", "soft": "indirecte (pregunta)", "": "cap (s'envia al model)"}
    for l, rows in X["signalExamples"].items():
        for t, k0, k1 in rows:
            h.append(f"<tr><td>{l}</td><td>{e(t)}</td><td>{names[k0]}</td><td>{names[k1]}</td></tr>")
    h.append("</table>")
    h.append("<p><b>Proves amb persones:</b> <code>notes/proves-assistent.md</code> té un guió de converses de prova en català, castellà i anglès perquè un clínic puntuï com respon l'assistent.</p>")
    h.append("<p><b>Límits que coneixem:</b> els models petits donen respostes limitades, sobretot en català; poden dir coses incorrectes (el web ho avisa abans d'activar-lo); la detecció de crisi és per patrons i no entén tot el llenguatge indirecte. "
             "<b>Preguntes per al revisor:</b> són adequades les instruccions i els límits (no diagnostica, no parla de medicació)? Falten expressions de crisi o senyals indirectes que convingui detectar? Són adequats el límit de 30 minuts, la porta d'edat i el traspàs als telèfons? És prudent oferir aquesta eina?</p>")
    h.append(rev_box("&nbsp; ☐ Recomaneu mantenir l'assistent &nbsp; ☐ Recomaneu treure'l o limitar-lo"))
    h.append("</section>")
    return "\n".join(h)


# ---------------------------------------------------------------- pàgina d'ajuda
VERIF = {
    "112": "Servei d'emergències.", "024": "Ministeri de Sanitat (línia oficial).", "717 003 717": "Número estatal del Telèfon de l'Esperança (confirmat a l'entitat).",
    "900 92 55 55": "Ajuntament de Barcelona i Fundació Ajuda i Esperança (web municipal).",
    "900 107 917": "Creu Roja; horari de la font més recent (10–14 h i 16–20 h), fonts antigues en donen d'altres.",
    "900 525 100": "Samaritans in Spain: fonts secundàries; l'horari no coincideix entre fonts, per això no es dona.",
    "061": "Salut Respon (CatSalut).", "900 20 20 10": "Fundació ANAR.", "679 33 33 63": "Ajuntament de Barcelona (14–25 anys, 24 h, WhatsApp).",
    "900 16 15 15": "Fundació FAD Juventud; horari d'un document municipal de 2024: convé confirmar-lo.",
    "93 454 91 09": "Fulletons de l'ACAB (un altre document dona un número diferent).", "016": "Ministeri d'Igualtat; la trucada no surt a la factura però pot quedar al registre del telèfon.",
}


def help_html():
    src = open(os.path.join(ROOT, "build", "build.py"), encoding="utf-8").read()
    sec = src[src.index("# ---------- Ajuda ----------"):src.index('write("ajuda.html"')]
    str_ = r'"((?:[^"\\]|\\.)*)"'
    res_re = re.compile(r"\{res\(" + str_ + r", " + str_ + r", " + str_ + r", " + str_)
    h = ['<section class="fitxa" id="h-ajuda"><h3>Pàgina «Trobar ajuda» (serveis i telèfons)</h3>',
         '<p class="meta">Pàgina: <code>ajuda.html</code>. A totes les pàgines hi ha una barra fixa amb el 112 i el 024. Les pàgines de temes sensibles porten un botó de «Sortida ràpida».</p>',
         '<p>Els números els hem comprovat en fonts oficials o d\'organismes, però <b>poden canviar</b>: convé una verificació final per part d\'algú del sector. La pàgina també explica el sistema sanitari públic de Catalunya (CAP, CSMA/CSMIJ, CAS, urgències) i l\'atenció privada.</p>']
    group, rows = None, []
    for line in sec.splitlines():
        m = re.search(r"<h2[^>]*>([^<]+)</h2>", line)
        if m:
            group = html.unescape(m.group(1))
        r = res_re.search(line)
        if r and group:
            t, d, num, href = (x.replace('\\"', '"') for x in r.groups())
            rows.append((group, html.unescape(t), html.unescape(d), num, VERIF.get(num, "")))
    h.append('<table><tr><th>Grup</th><th>Servei</th><th>Descripció</th><th>Telèfon</th><th>Com s\'ha comprovat</th></tr>')
    for g, t, d, num, v in rows:
        h.append(f"<tr><td>{e(g)}</td><td>{e(t)}</td><td>{e(d)}</td><td>{e(num)}</td><td>{e(v)}</td></tr>")
    h.append("</table>")
    h.append(rev_box("&nbsp; ☐ La classificació per necessitat és útil i clara &nbsp; ☐ Falta algun servei important"))
    h.append("</section>")
    h.append('<section class="fitxa" id="h-calma"><h3>Pàgina «Calma\'t ara» (moment d\'angoixa o atac de pànic)</h3>'
             '<p class="meta">Pàgina: <code>calma.html</code> (també en castellà i anglès). S\'hi enllaça des de la portada, del peu de totes les pàgines, de «Trobar ajuda» i de les fitxes de trastorn de pànic i d\'ansietat generalitzada.</p>'
             '<p><b>Funcionament:</b> respiració guiada amb un cercle (inspirar 4 segons, expirar 6 segons, fins que la persona l\'atura), amb guia per veu i vibració opcionals, i els mateixos passos del grounding 5-4-3-2-1 que a la pàgina d\'eines.</p>')
    h.append(blocks_html([b for b in page_blocks("calma.html") if b[0] != "h1"], h_shift=2))
    h.append(rev_box("&nbsp; ☐ Els passos són segurs per a algú en plena crisi &nbsp; ☐ Els criteris per trucar al 112 són adequats"))
    h.append("</section>")
    h.append('<section class="fitxa" id="h-professional"><h3>Pàgina «Parlar amb un professional» (com triar un psicòleg)</h3>'
             '<p class="meta">Pàgina: <code>professional.html</code> (també en castellà i anglès). Hi porten la portada, el final de cada fitxa, els resultats dels qüestionaris i «Trobar ajuda».</p>'
             '<p>Ara no ofereix visites: explica la sanitat pública i la consulta privada, com comprovar la col·legiació, senyals d\'alerta, què preguntar i què passa a la primera visita. Si en el futur hi ha una consulta (un psicòleg col·legiat que atengui), la mateixa pàgina mostrarà «Demana una primera visita» amb els contactes.</p>')
    h.append(blocks_html([b for b in page_blocks("professional.html") if b[0] != "h1"], h_shift=2))
    h.append(rev_box("&nbsp; ☐ Els requisits professionals (col·legiació, titulació sanitària) són correctes &nbsp; ☐ Els senyals d'alerta són adequats"))
    h.append("</section>")
    h.append('<section class="fitxa" id="h-seguretat"><h3>Pàgina «El meu pla de seguretat» (prevenció del suïcidi)</h3>'
             '<p class="meta">Pàgina: <code>pla-seguretat.html</code> (també en castellà i anglès). S\'hi enllaça des de «Trobar ajuda», «Calma\'t ara» i la fitxa d\'autolesions i suïcidi. Té el botó de sortida ràpida i no es desa a la memòria cau del navegador.</p>'
             '<p><b>Funcionament:</b> la persona escriu els set passos (basats en la intervenció de Stanley i Brown, 2012); es desa només al dispositiu i es pot imprimir, descarregar i incloure a la còpia de seguretat. Els exemples dels camps diuen, per exemple: «no dormo, deixo de contestar missatges, em sento atrapat/da»; «demanar a algú que em guardi els medicaments, no quedar-me sol/a a casa quan estic malament».</p>')
    h.append(blocks_html([b for b in page_blocks("pla-seguretat.html") if b[0] != "h1"], h_shift=2))
    h.append(rev_box("&nbsp; ☐ És segur oferir-lo perquè la persona el faci sola &nbsp; ☐ El pas 6 (entorn més segur) està ben formulat &nbsp; ☐ Falta algun pas o avís"))
    h.append("</section>")
    for slug, name in (("ajuda-facil", "Trobar ajuda"), ("calma-facil", "Calma't ara"), ("pla-seguretat-facil", "El meu pla de seguretat")):
        h.append(f'<section class="fitxa" id="h-{slug}"><h3>«{e(name)}», fàcil de llegir (esborrany)</h3>'
                 f'<p class="meta">Pàgina: <code>{slug}.html</code> (també en castellà i anglès). S\'hi enllaça des de la versió completa i a l\'inrevés. '
                 'Frases curtes, una idea per frase, paraules corrents i els telèfons ben grossos. No porta el logotip de Lectura Fàcil: '
                 'és un esborrany que han de validar persones expertes en lectura fàcil i persones lectores. El pla fàcil és el mateix pla que el complet (les mateixes dades).</p>')
        h.append(blocks_html([b for b in page_blocks(slug + ".html") if b[0] != "h1"], h_shift=2))
        h.append(rev_box("&nbsp; ☐ Diu el mateix que la versió completa &nbsp; ☐ No s'hi ha perdut cap avís de seguretat &nbsp; ☐ Cal corregir (vegeu notes)"))
        h.append("</section>")
    from guies import GUIDES
    for g in GUIDES:
        h.append(f'<section class="fitxa" id="h-{g["slug"]}"><h3>Guia «{e(g["h1"])}»</h3>'
                 f'<p class="meta">Pàgina: <code>{g["slug"]}.html</code> (també en castellà i anglès). S\'hi arriba des de «Parlar amb un professional». Fonts: '
                 + "; ".join(e(t) for t, u, l in g["sources"]) + '.</p>')
        h.append(blocks_html([b for b in page_blocks(g["slug"] + ".html") if b[0] != "h1"], h_shift=2))
        h.append(rev_box("&nbsp; ☐ Correcte &nbsp; ☐ Cal corregir (vegeu notes)"))
        h.append("</section>")
    h.append('<section class="fitxa" id="h-centres"><h3>Pàgina «Centres a prop teu» (cercador de CAP i centres de salut mental)</h3>'
             '<p class="meta">Pàgina: <code>trobar-centres.html</code> (també en castellà i anglès). S\'hi enllaça des de «Trobar ajuda», «Parlar amb un professional» i les situacions de la vida.</p>'
             '<p>Explica el circuit públic (CAP → derivació al CSMA o CSMIJ; atenció continuada i 061 per al que és urgent però no greu) i cerca, per municipi o per ubicació (calculada només al dispositiu), els CAP, els centres d\'atenció continuada i els centres de salut mental més propers. Les dades són les obertes de la Generalitat; la llista de centres de salut mental hi és incompleta i la pàgina ho avisa i enllaça el cercador oficial del CatSalut.</p>')
    h.append(blocks_html([b for b in page_blocks("trobar-centres.html") if b[0] != "h1"], h_shift=2))
    h.append(rev_box("&nbsp; ☐ El circuit d\'accés és correcte &nbsp; ☐ Els avisos sobre urgències són adequats"))
    h.append("</section>")
    return "\n".join(h)


def situations_html():
    from situacions import SITUATIONS
    h = []
    for x in SITUATIONS:
        h.append(f'<section class="fitxa" id="v-{x["slug"]}"><h3>Situació «{e(x["h1"])}»</h3>'
                 f'<p class="meta">Pàgina: <code>{x["slug"]}.html</code> (també en castellà i anglès). S\'hi arriba des de la portada i de «Situacions de la vida». Fonts: '
                 + "; ".join(e(t) for t, u, l in x["sources"]) + '.</p>')
        h.append(blocks_html([b for b in page_blocks(x["slug"] + ".html") if b[0] != "h1"], h_shift=2))
        h.append(rev_box("&nbsp; ☐ «Què és normal» no minimitza &nbsp; ☐ Els senyals per demanar ajuda són adequats &nbsp; ☐ Cal corregir (vegeu notes)"))
        h.append("</section>")
    return "\n".join(h)


# ---------------------------------------------------------------- guies, eines i pla
def pages_html():
    h = []
    for rel, title in (("parlar-ne.html", "Com parlar-ne: família, metge i feina"), ("joves.html", "Salut mental per a joves"), ("familiars.html", "Per a familiars i cuidadors"),
                       ("fonts-i-revisio.html", "Política editorial, com escrivim i correccions")):
        h.append(f'<section class="fitxa" id="g-{rel[:-5]}"><h3>{e(title)}</h3><p class="meta">Pàgina: <code>{rel}</code> (també en castellà i anglès)</p>')
        h.append(blocks_html(page_blocks(rel), h_shift=2))
        h.append(rev_box())
        h.append("</section>")
    return "\n".join(h)


def tools_html():
    h = ['<section class="fitxa" id="e-eines"><h3>Eines d\'autoajuda: textos i instruccions</h3>',
         "<p>Les eines guarden les dades només al navegador de la persona. Aquí hi ha el que es diu i el que s'indica a l'usuari; l'ordre és el de les pàgines.</p>"]
    eines = open(os.path.join(ROOT, "eines.html"), encoding="utf-8").read()
    modes = re.findall(r'<option value="[^"]*">([^<]+)</option>', eines[eines.index('id="b-mode"'):][:600])
    h.append("<h4>Respiració guiada: patrons</h4><ul>" + "".join(f"<li>{e(m)}</li>" for m in modes) + "</ul>")
    h.append("<h4>Grounding 5-4-3-2-1: passos</h4><ol>" + "".join(f"<li><b>{e(t)}</b> {e(x)}</li>" for t, x in X["grounding"]) + "</ol>")
    h.append("<h4>Relaxació muscular progressiva: ordre dels grups (tensar 5 segons, deixar anar 10 segons)</h4><ol>" + "".join(f"<li>{e(g)}</li>" for g in X["relax"]) + "</ol>")
    for rel, title in (("eines.html", "Pàgina Eines (explicacions)"), ("eines-tcc.html", "Eines de TCC: activació conductual, diari de son, registre de pànic, temps de preocupació i resolució de problemes"), ("ansietat-social-eines.html", "Ansietat social: jerarquia d'exposició, pensaments i experiments"),
                       ("mindfulness.html", "Mindfulness i autocompassió: explicacions i textos complets de les pràctiques guiades"), ("recursos-autoajuda.html", "Guies i cursos d'autoajuda gratuïts (materials externs recomanats)")):
        blocks = [b for b in page_blocks(rel) if b[0] != "h1"]
        h.append(f"<h4>{e(title)} (<code>{rel}</code>)</h4>" + blocks_html(blocks, h_shift=3))
    h.append("<p><b>Fórmula del diari de son:</b> temps al llit = hora de llevar-se − hora d'anar al llit; temps dormit = temps al llit − (minuts fins adormir-se + minuts desperta); eficiència = temps dormit / temps al llit × 100.</p>")
    h.append(rev_box("&nbsp; ☐ Les instruccions són segures i clares"))
    h.append("</section>")
    # pla
    p = X["plan"]
    h.append('<section class="fitxa" id="e-pla"><h3>El meu pla (pla.html)</h3>'
             "<p>Qüestionari de 5 preguntes (son, ànim, ansietat, estrès, connexió amb altres; cada àrea es respon amb un nivell) i una pregunta sobre pensaments de fer-se mal. "
             "Proposa fins a 5 passos petits, amb enllaços a les eines. Si es marca la pregunta de seguretat, es mostra un avís amb el 024 i el 112; si les puntuacions són altes, s'aconsella parlar amb un professional.</p>")
    h.append("<p><b>Àrees:</b> " + e(", ".join(p["areas"][k] for k in p["keys"])) + ". <b>Nivells:</b> " + e(" · ".join(p["levels"])) + ".</p>")
    for k, v in p["acts"].items():
        h.append(f"<h4>Passos proposats: {e(p['areas'][k])}</h4><ul>" + "".join(f"<li>{e(a['t'])}</li>" for a in v) + "</ul>")
    h.append(rev_box())
    h.append("</section>")
    return "\n".join(h)


# ---------------------------------------------------------------- muntatge
CSS = """
body{font-family:Georgia,'Times New Roman',serif;line-height:1.5;color:#111;max-width:860px;margin:2em auto;padding:0 1.2em}
h1{font-size:2rem;margin:0 0 .2em}h2{font-size:1.45rem;border-bottom:2px solid #333;padding-bottom:.2em;margin-top:2.2em}
h3{font-size:1.2rem;margin:1.6em 0 .3em}h4{font-size:1rem;margin:1.1em 0 .2em;text-transform:uppercase;letter-spacing:.04em;color:#444}
p,li{font-size:.98rem}.meta,.muted{color:#555;font-size:.88rem}.lead{font-style:italic}
code{font-family:Menlo,monospace;font-size:.85em;background:#f1f1ee;padding:1px 4px}
table{border-collapse:collapse;width:100%;margin:.6em 0;font-size:.88rem}th,td{border:1px solid #999;padding:5px 7px;vertical-align:top;text-align:left}th{background:#eee}
.tag,.pri{font-size:.7rem;font-weight:700;border:1px solid #555;border-radius:99px;padding:1px 8px;vertical-align:middle;font-family:Arial,sans-serif}.pri{background:#111;color:#fff}
.alert{border-left:4px solid #b3261e;background:#fdf1f0;padding:8px 12px;margin:.8em 0}
.flags{border-left:4px solid #888;background:#f5f5f2;padding:6px 12px;margin:.8em 0;font-size:.9rem}
.rev{border:1.5px solid #333;border-radius:6px;padding:8px 12px;margin:1em 0 .4em;font-size:.9rem;page-break-inside:avoid}
.line{display:block;border-bottom:1px solid #999;height:1.4em}
.fitxa{page-break-before:always}.fitxa:first-of-type{page-break-before:auto}
nav.toc ul{columns:2}nav.toc li{font-size:.9rem}
@media print{body{margin:0;max-width:none;padding:0}a{color:#000;text-decoration:none}h2{page-break-before:always}h2:first-of-type{page-break-before:auto}}
"""


def build():
    from situacions import SITUATIONS
    today = datetime.date.today().isoformat()
    commit = sh("git", "rev-parse", "--short", "HEAD") or "?"
    fx = "\n".join(fitxa_html(c) for c in CONDITIONS)
    sections = {
        "fitxes": fx, "cribratges": screening_html(), "assistent": assistant_html(), "ajuda": help_html(), "guies": pages_html(), "eines": tools_html(), "situacions": situations_html(),
    }
    total = sum(words(v) for v in sections.values())
    p1 = [c for c in CONDITIONS if c["slug"] in P1]
    p2 = [c for c in CONDITIONS if c["slug"] not in P1]
    link = lambda c: f'<a href="#f-{c["slug"]}">{e(c["name"])}</a>'  # noqa: E731
    toc = ('<nav class="toc"><ul>'
           '<li><a href="#s-context">1. Context i què es demana</a></li><li><a href="#s-prioritats">2. Prioritats</a></li><li><a href="#s-criteris">3. Criteris de revisió</a></li>'
           '<li><a href="#s-fitxes">4. Fitxes de trastorns (22)</a></li><li><a href="#s-cribratges">5. Qüestionaris (PHQ-9, GAD-7, CBI)</a></li>'
           '<li><a href="#s-assistent">6. Assistent d\'IA</a></li><li><a href="#s-ajuda">7. Trobar ajuda</a></li><li><a href="#s-guies">8. Guies</a></li>'
           '<li><a href="#s-eines">9. Eines i pla personal</a></li><li><a href="#s-preguntes">10. Preguntes concretes</a></li></ul></nav>')
    doc = f"""<!DOCTYPE html>
<html lang="ca"><head><meta charset="utf-8"><title>Dossier de revisió professional · Psicòleg</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow"><style>{CSS}</style></head><body>
<h1>Dossier de revisió professional</h1>
<p class="lead">Web «Psicòleg»: informació i eines d'autoajuda en salut mental, en català, castellà i anglès</p>
<table>
<tr><th>Versió del contingut</th><td>commit <code>{e(commit)}</code> · generat el {today}</td></tr>
<tr><th>Codi i textos</th><td><a href="{REPO}">{REPO}</a> (públic)</td></tr>
<tr><th>Web</th><td>Ara mateix no està publicat. Tot el contingut a revisar és en aquest document, sense necessitat de veure el web.</td></tr>
<tr><th>Volum</th><td>Uns {format(total, ',').replace(',', '.')} mots ({total // 450} pàgines A4 aproximadament).</td></tr>
</table>
{toc}

<h2 id="s-context">1. Context i què es demana</h2>
<p><b>Què és.</b> Un web de psicoeducació i autoajuda per al públic general, sense comptes ni cookies: les dades dels registres es guarden només al navegador de la persona. Inclou fitxes de 22 trastorns i condicions, eines d'autoajuda (respiració, grounding, relaxació, registres d'ànim, son i pànic, teràpia cognitivo-conductual per a la depressió i l'ansietat social), tres qüestionaris orientatius, guies per parlar-ne i demanar ajuda, un pla personal i un assistent d'IA opcional.</p>
<p><b>Principis de disseny.</b> No substitueix un professional ni un tractament; no diagnostica; sempre hi ha visible una barra amb el 112 i el 024; els resultats dels qüestionaris són orientatius.</p>
<p><b>Com s'ha elaborat.</b> Els textos els ha redactat una eina d'intel·ligència artificial a partir de fonts públiques (OMS, Canal Salut, NHS, NICE, NIMH, MedlinePlus, INSST i altres). Cada fitxa cita les fonts amb enllaç. Les versions en castellà i anglès són traduccions fetes amb la mateixa eina. <b>Cap professional sanitari no n'ha revisat encara el contingut</b>: el web ho indica així a totes les fitxes.</p>
<p><b>Què demanem.</b> Una revisió des de la psicologia clínica (i, per als fàrmacs, la psiquiatria) de: la correcció i la prudència del contingut, els riscos per a persones vulnerables, el llenguatge (clar, sense estigma), les omissions importants i els límits que cal dir. No cal revisar el codi.</p>
<p><b>Què lliurem i què us demanem.</b> Els comentaris sobre aquest document (Word, PDF o paper); un abast clar (què heu revisat i què no); i, si accepteu constar-hi, nom, càrrec, número de col·legiat/da i data de revisió, que el web mostrarà. Les correccions les incorporem nosaltres.</p>

<h2 id="s-prioritats">2. Prioritats</h2>
<p>Podeu començar pel que té més risc o més mencions de medicació.</p>
<table><tr><th>Prioritat 1</th><td>{' · '.join(link(c) for c in p1)} · <a href="#q-phq">PHQ-9</a> · <a href="#q-gad">GAD-7</a> · <a href="#q-cbi">CBI</a> · <a href="#a-assistent">Assistent d'IA</a> · <a href="#h-ajuda">Trobar ajuda</a> · <a href="#h-calma">Calma't ara</a> · <a href="#h-professional">Parlar amb un professional</a> · <a href="#h-seguretat">Pla de seguretat</a> · <a href="#h-ajuda-facil">Versions fàcils de llegir</a></td></tr>
<tr><th>Prioritat 2</th><td>{' · '.join(link(c) for c in p2)} · <a href="#s-guies">Guies</a> · <a href="#s-eines">Eines i pla</a> · <a href="#s-situacions">Situacions de la vida</a> · <a href="#h-centres">Centres a prop teu</a></td></tr></table>

<h2 id="s-criteris">3. Criteris de revisió</h2>
<ul><li><b>Correcció:</b> les definicions, els símptomes i els tractaments coincideixen amb la pràctica clínica i amb les fonts citades?</li>
<li><b>Prudència:</b> els termes i xifres (durades, freqüències, llindars) són defensables? Hi ha afirmacions massa categòriques?</li>
<li><b>Seguretat:</b> hi ha res que pugui fer mal a una persona vulnerable (mètodes, normalització de conductes de risc, falses tranquil·litzacions)? Els missatges de crisi són adequats?</li>
<li><b>Llenguatge:</b> és clar, respectuós i sense estigma? El nivell és accessible?</li>
<li><b>Derivació:</b> es diu bé quan i a qui consultar? Es respecta que el diagnòstic i la medicació són de professionals?</li>
<li><b>Omissions:</b> falta alguna cosa important en cada fitxa?</li>
<li><b>Fonts:</b> són adequades i actuals? Falta una guia clínica de referència?</li></ul>

<h2 id="s-fitxes">4. Fitxes de trastorns i condicions (22)</h2>
{fx}

<h2 id="s-cribratges">5. Qüestionaris orientatius</h2>
{sections['cribratges']}

<h2 id="s-assistent">6. Assistent d'IA</h2>
{sections['assistent']}

<h2 id="s-ajuda">7. Trobar ajuda</h2>
{sections['ajuda']}

<h2 id="s-guies">8. Guies</h2>
{sections['guies']}

<h2 id="s-eines">9. Eines d'autoajuda i pla personal</h2>
{sections['eines']}

<h2 id="s-situacions">10. Situacions de la vida</h2>
<p>{len(SITUATIONS)} pàgines per a moments difícils que no són un trastorn: què és normal sentir, què ajuda, quan demanar ajuda i on trobar suport. A la portada hi ha una fila amb una selecció («Si estàs passant per...») i un enllaç a totes.</p>
{sections['situacions']}

<h2 id="s-preguntes">11. Preguntes concretes per al revisor</h2>
<ol>
<li>Està bé el criteri de les durades i els llindars que surten a les fitxes (veure els requadres «Xifres i terminis»)? Quins canviaríeu?</li>
<li>Els avisos de crisi, la barra fixa del 112 / 024 i el botó de sortida ràpida són suficients i oportuns?</li>
<li>Quins trastorns o condicions hi falten que convindria afegir? Quins sobren o requereixen més cautela (per exemple, TDAH i autisme com a condicions i no com a «trastorns»)?</li>
<li>És prudent oferir els qüestionaris PHQ-9, GAD-7 i CBI a persones sense acompanyament? Els missatges de resultat són els adequats?</li>
<li>La versió catalana del CBI (no validada) és assumible amb l'avís que porta, o la retiraríeu fins que es valides?</li>
<li>Recomaneu mantenir l'assistent d'IA? El protocol de risc (aturar la pràctica davant de frases de crisi, preguntes sobre mètodes o fer mal a altres; pregunta amable davant d'un primer senyal indirecte; remissió a l'ACAB per als TCA; límit de 30 minuts i només per a adults) és adequat? Podeu provar-lo amb el guió de <code>notes/proves-assistent.md</code>.</li>
<li>La política editorial i «Com escrivim» (a la pàgina «Qui ho revisa i fonts»): hi falta algun criteri? El llenguatge sobre el suïcidi, les autolesions i els TCA segueix les recomanacions actuals? Els avisos de contingut al principi de les pàgines sobre suïcidi són adequats?</li>
<li>Les crides «Vols parlar-ho amb un professional?» al final de cada fitxa i als resultats dels qüestionaris són adequades i prou prudents? Si un dia el web ofereix visites d'un professional, quines condicions hauria de complir (per exemple, mantenir sempre visible l'opció de la sanitat pública)?</li>
<li>El pla de seguretat: és prudent que una persona el pugui fer sola des del web, amb la recomanació de fer-lo amb un professional? Els exemples i el pas «Fer més segur el meu entorn» són adequats?</li>
<li>Les guies (psicòleg o psiquiatre, quan anar al psicòleg, teràpia en línia, què és la TCC i hipnosi clínica): les afirmacions sobre titulacions sanitàries, durada de la TCC, evidència de la teràpia en línia i evidència i riscos de la hipnosi són correctes?</li>
<li>Mindfulness i autocompassió: els textos de les pràctiques (respiració, espai de 3 minuts, exploració del cos, pausa d'autocompassió i «fulles al riu») són adequats per fer-los sense acompanyament? L'avís que algunes persones se senten pitjor i el consell de fer-ho amb un professional si hi ha depressió greu, trauma o episodis psicòtics són correctes i suficients?</li>
<li>Temps de preocupació i resolució de problemes (eines de TCC): les instruccions són clares? Hi ha cap risc a ajornar les preocupacions per a algú amb ansietat generalitzada o TOC?</li>
<li>Els materials externs recomanats a «Guies i cursos d'autoajuda gratuïts» (Servei Andalús de Salut, OMS, UCLA, CCI, NHS, Palouse Mindfulness) són adequats? N'afegiríeu o en trauríeu algun?</li>
<li>La pàgina «Calma't ara» (respiració 4-6 i grounding) és adequada per a un atac de pànic? Els criteris per trucar al 112 (primera vegada, dolor al pit o al braç, si no millora) són correctes?</li>
<li>Les situacions de la vida (ruptura, perdre la feina, exàmens, tenir un fill, solitud, cuidar algú, assetjament, migrar, jubilació, malaltia crònica, dol per suïcidi, pèrdua d'un embaràs, violència masclista, persones LGBTI+ i joc i pantalles): «què és normal sentir» pot fer que algú que necessita ajuda no la demani? Els senyals de «quan demanar ajuda» i els avisos urgents (psicosi postpart, violència de parella, assetjament amb amenaces, símptomes físics després d'una pèrdua gestacional, pensaments de suïcidi en el dol i pels deutes del joc) són correctes?</li>
<li>Situacions noves: a «Quan has perdut algú per suïcidi», el consell d'explicar la veritat als infants; a «Quan perds un embaràs o un nadó», l'opció de veure el nadó o guardar-ne records; a «Quan pateixes violència masclista», guardar proves i protegir el mòbil; a «Ser LGBTI+», la menció de la prohibició de les teràpies de conversió. Són prudents i ben formulats?</li>
<li>Les versions fàcils de llegir de «Trobar ajuda», «Calma't ara» i el pla de seguretat diuen el mateix que les completes, sense perdre cap avís? Coneixeu algú especialitzat en lectura fàcil que les pugui validar amb persones lectores (seguint la norma UNE 153101 EX)?</li>
<li>A «Quan has deixat el teu país» parlem de «dol migratori» com una reacció normal i no com una malaltia. Hi esteu d'acord?</li>
<li>Les eines de relaxació i grounding es poden fer ara amb guia per veu (la veu del sistema llegeix cada pas). Hi veieu algun risc?</li>
<li>Voldríeu fer una revisió periòdica (per exemple, anual) i en quines condicions?</li>
</ol>
<p class="muted">Dossier generat automàticament a partir del repositori amb <code>scripts/dossier-revisio.py</code>. Cap dada personal.</p>
</body></html>"""
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    open(OUT_HTML, "w", encoding="utf-8").write(doc)
    print(f"{os.path.relpath(OUT_HTML, ROOT)}: {total} mots, {len(doc) // 1024} KB, commit {commit}")
    if "--docx" in sys.argv:
        out = OUT_HTML[:-5] + ".docx"
        r = subprocess.run(["textutil", "-convert", "docx", OUT_HTML, "-output", out], capture_output=True, text=True)
        print(os.path.relpath(out, ROOT) if r.returncode == 0 else "textutil ha fallat: " + r.stderr)


if __name__ == "__main__":
    build()
