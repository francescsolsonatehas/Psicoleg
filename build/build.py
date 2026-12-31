# -*- coding: utf-8 -*-
import os, html, sys, re, json, hashlib, datetime
sys.path.insert(0, os.path.dirname(__file__))
import i18n
import jsi18n
import searchindex
from data import CONDITIONS, GROUPS, REVIEWERS, CONTENT_UPDATED, RESOURCES_CHECKED, NEXT_REVIEW, PRACTICE, INDEXABLE
from guies import GUIDES, SAFETY_SOURCES
from situacions import SITUATIONS

# Per provar com queda el web amb una consulta configurada, sense tocar data.py:
#   PSI_DEMO_PRACTICE=1 python3 build/build.py   (després torna a compilar sense la variable)
if os.environ.get("PSI_DEMO_PRACTICE"):
    PRACTICE = dict(name="Nom Cognom Exemple", role="Psicòloga general sanitària", college="Col·legiada núm. 00000 (COPC)",
                    registry="Centre sanitari inscrit al registre de la Generalitat amb el núm. E00000000",
                    modes="En línia i presencial a Barcelona", languages="català, castellà i anglès",
                    first_visit="50 minuts", price="60 € per sessió", phone="+34 600 000 000",
                    email="consulta@exemple.cat", whatsapp="34600000000", booking_url="https://cal.com/exemple/primera-visita")

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://francescsolsonatehas.github.io/Psicoleg/"
NAME = "Psicòleg"
e = html.escape

NAV = [("index.html", "Inici"), ("trastorns.html", "Trastorns"), ("eines.html", "Eines"),
       ("cribratges.html", "Cribratges"), ("parlar-ne.html", "Com parlar-ne"), ("joves.html", "Joves"), ("familiars.html", "Familiars"), ("ajuda.html", "Trobar ajuda")]

FOOT_EXTRA = [("calma.html", "Calma't ara"), ("professional.html", "Parlar amb un professional"), ("situacions.html", "Situacions de la vida"), ("trobar-centres.html", "Centres a prop teu"), ("pla.html", "El meu pla"), ("cerca.html", "Cerca i índex")]

# Cercadors: vegeu INDEXABLE a data.py.
ROBOTS_OFF = "noindex, nofollow, noarchive, noimageindex"
ROBOTS_ON = "index, follow, max-image-preview:large"

# Assumpte del correu a la consulta (si n'hi ha), per llengua.
MAIL_SUBJECT = {"ca": "Primera%20visita", "es": "Primera%20visita", "en": "First%20appointment"}

# Pàgines amb temes sensibles (violència, autolesions, trauma): hi surt el botó «Sortida ràpida».
QUICK_EXIT = {"ajuda.html", "ajuda-facil.html", "joves.html", "pla-seguretat.html", "pla-seguretat-facil.html", "situacio-violencia-masclista.html", "trastorns/autolesions-suicidi.html", "trastorns/estres-posttraumatic.html", "trastorns/tept-complex.html"}

LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3f7d6e"/><stop offset="1" stop-color="#6c8ebf"/></linearGradient></defs><circle cx="20" cy="20" r="19" fill="url(#g)"/><path d="M20 28c-6-4-9-7.5-9-11a5 5 0 0 1 9-3 5 5 0 0 1 9 3c0 3.500-3 7-9 11z" fill="#fff" opacity=".95"/></svg>'


def page(path, title, desc, body, current="", root="", extra_head="", ld=""):
    AC = ' aria-current="page"'
    nav = "".join(
        f'<li><a href="{root}{h}"{AC if h == current else ""}>{t}</a></li>' for h, t in NAV)
    qe = ' data-quick-exit' if path in QUICK_EXIT else ''
    foot_nav = "".join(f'<li><a href="{root}{h}">{t}</a></li>' for h, t in NAV + FOOT_EXTRA)
    url = BASE + path
    return f'''<!DOCTYPE html>
<html lang="ca">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="{ROBOTS_ON if INDEXABLE and path != "404.html" else ROBOTS_OFF}">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" sizes="32x32" href="{root}img/favicon-32.png">
<link rel="icon" type="image/svg+xml" href="{root}img/favicon.svg">
<link rel="apple-touch-icon" href="{root}img/apple-touch-icon.png">
<link rel="manifest" href="{root}manifest.webmanifest">
<meta name="theme-color" content="#3f7d6e">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:locale" content="ca_ES">
<meta property="og:image" content="{BASE}img/og/ca.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" as="font" type="font/woff2" href="{root}fonts/inter-latin.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="{root}fonts/poppins-700-latin.woff2" crossorigin>
<link rel="stylesheet" href="{root}css/style.css">
<script>try{{var t=localStorage.getItem('psi-theme');if(!t&&matchMedia('(prefers-color-scheme: dark)').matches)t='dark';if(t)document.documentElement.setAttribute('data-theme',t);var f=localStorage.getItem('psi-fs');if(f)document.documentElement.style.setProperty('--fs',f)}}catch(e){{}}</script>
{ld}{extra_head}
</head>
<body{qe}>
<a class="skip" href="#main">Salta al contingut</a>
<header class="site-header"><div class="container nav">
  <a class="brand" href="{root}index.html">{LOGO}<span>{NAME}</span></a>
  <nav aria-label="Navegació principal"><ul id="menu">{nav}</ul></nav>
  <div class="tools">
    <!--LANGSW-->
    <a class="icon-btn" href="{root}cerca.html" aria-label="Cercar al web"{AC if current == "cerca.html" else ""}>🔍</a>
    <button class="icon-btn" id="fs-down" aria-label="Reduir la mida del text">A−</button>
    <button class="icon-btn" id="fs-up" aria-label="Augmentar la mida del text">A+</button>
    <button class="icon-btn" id="theme" aria-label="Canviar entre mode clar i fosc">🌓</button>
    <button class="icon-btn menu-btn" id="menu-btn" aria-label="Obrir el menú" aria-expanded="false" aria-controls="menu">☰</button>
  </div>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="container">
  <div class="foot">
    <div><p class="fh">{NAME}</p><p>Informació i eines per cuidar la salut mental. Contingut informatiu: no substitueix l'atenció d'un professional sanitari.</p></div>
    <div><p class="fh">Seccions</p><ul>{foot_nav}</ul></div>
    <div><p class="fh">Legal</p><ul><li><a href="{root}fonts-i-revisio.html">Qui ho revisa i fonts</a></li><li><a href="{root}avis-legal.html">Avís legal i mèdic</a></li><li><a href="{root}privacitat.html">Privacitat i cookies</a></li><li><a href="{root}accessibilitat.html">Accessibilitat</a></li></ul></div>
  </div>
  <p class="copy">© 2026 {NAME}. Les tipografies Inter i Poppins es distribueixen sota la llicència SIL OFL 1.1.</p>
</div></footer>
<div class="sos" role="region" aria-label="Ajuda urgent">
  <span>🆘 Necessites ajuda ara?</span>
  <a href="tel:112">112 Emergències</a>
  <a href="tel:024">024 Conducta suïcida (24 h, gratuït)</a>
  <a class="sos-btn" href="{root}ajuda.html">Més recursos</a>
</div>
<script src="{root}js/i18n.js" defer></script>
<script src="{root}js/main.js" defer></script>
<script src="{root}js/lectura.js" defer></script>
<script src="{root}js/sortida.js" defer></script>
{{SCRIPTS}}
</body>
</html>'''


def with_scripts(h, scripts=()):
    def tag(s):
        if s.startswith("module:"):
            return f'<script type="module" src="{s[7:]}"></script>'
        return f'<script src="{s}" defer></script>'
    return h.replace("{SCRIPTS}", "".join(tag(s) for s in scripts))


UNITS = {}
MISSING = {"es": set(), "en": set()}
PAGES = {}  # (llengua, ruta) -> HTML final, per construir l'índex del cercador


WRITTEN = []  # pàgines HTML escrites (per a la passada final: versions dels fitxers i service worker)

CRUMB = {"ca": ("Inici", "Trastorns"), "es": ("Inicio", "Trastornos"), "en": ("Home", "Conditions")}


def _txt(m):
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""


GUIDE_PATHS = {g["slug"] + ".html" for g in GUIDES}
CRUMB_PRO = {"ca": "Parlar amb un professional", "es": "Hablar con un profesional", "en": "Talk to a professional"}
SIT_PATHS = {x["slug"] + ".html" for x in SITUATIONS}
CRUMB_SIT = {"ca": "Situacions de la vida", "es": "Situaciones de la vida", "en": "Life situations"}


def add_jsonld(h, lang, path):
    """Dades estructurades (schema.org) a partir de la pàgina ja traduïda."""
    title = _txt(re.search(r"<title>(.*?)</title>", h, re.S))
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', h).group(1))
    h1 = re.sub(r"^[^\w¿¡«]+", "", _txt(re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)))  # sense l'emoji inicial
    url = BASE + i18n.prefix(lang) + path
    home = BASE + i18n.prefix(lang)
    site = {"@type": "WebSite", "@id": BASE + "#website", "name": NAME, "url": BASE, "inLanguage": lang,
            "publisher": {"@id": BASE + "#org"}}
    org = {"@type": "Organization", "@id": BASE + "#org", "name": NAME, "url": BASE, "logo": BASE + "img/icon-512.png"}
    pg = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
          "inLanguage": lang, "isPartOf": {"@id": BASE + "#website"}}
    crumbs = [(CRUMB[lang][0], home)]
    if path.startswith("trastorns/"):
        pg["@type"] = "MedicalWebPage"
        # El burnout és un fenomen laboral (CIM-11 QD85), no una condició mèdica.
        pg["about"] = {"@type": "Thing" if path == "trastorns/burnout.html" else "MedicalCondition", "name": h1}
        if REVIEWERS:
            pg["reviewedBy"] = [{"@type": "Person", "name": r["name"]} for r in REVIEWERS]
        crumbs.append((CRUMB[lang][1], home + "trastorns.html"))
    if path in GUIDE_PATHS:
        pg["@type"] = "MedicalWebPage"
        crumbs.append((CRUMB_PRO[lang], home + "professional.html"))
    if path in SIT_PATHS:
        pg["@type"] = "MedicalWebPage"
        crumbs.append((CRUMB_SIT[lang], home + "situacions.html"))
    if path != "index.html":
        crumbs.append((h1 or title, url))
        pg["breadcrumb"] = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}
    graph = [site, org, pg]
    if path == "professional.html" and PRACTICE:
        biz = {"@type": "MedicalBusiness", "name": PRACTICE["name"], "url": url + "#visita", "description": PRACTICE["role"]}
        for k, sk in (("phone", "telephone"), ("email", "email")):
            if PRACTICE.get(k):
                biz[sk] = PRACTICE[k]
        graph.append(biz)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return h.replace("</head>", f'<script type="application/ld+json">{ld}</script>\n</head>', 1)


def _write(path, content):
    if path.endswith(".html"):
        WRITTEN.append(path)
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


_EMO = "[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B06\u2190-\u21FF\u2300-\u23FF]"
_EMO_RUN = re.compile(f"{_EMO}(?:\uFE0F)?(?:\u200D{_EMO}(?:\uFE0F)?)*")
_DECOR_EL = re.compile(r"<(h[1-6]|a|button|summary)\b[^>]*>[\s\S]*?</\1>")


def hide_decor(html):
    """Emojis i fletxes decoratives de títols, enllaços i botons: els lectors de pantalla no els llegeixen
    («fletxa esquerra Tots els trastorns»). Es fa després de traduir, perquè no canviï cap unitat de traducció."""
    def fix(m):
        out, hidden = [], 0
        for tok in re.split(r"(<[^>]+>)", m.group(0)):
            if tok.startswith("<"):
                if re.match(r"<\w[^>]*aria-hidden=\"true\"", tok) and not tok.endswith("/>"):
                    hidden += 1
                elif hidden and re.match(r"</", tok):
                    hidden -= 1
                out.append(tok)
            else:
                out.append(tok if hidden else _EMO_RUN.sub(lambda x: f'<span aria-hidden="true">{x.group(0)}</span>', tok))
        return "".join(out)
    head, sep, body = html.partition("<body")
    return head + sep + _DECOR_EL.sub(fix, body)


def write(path, content):
    if path.endswith(".html") and path != "404.html":
        res, miss = i18n.localized(path, content, UNITS)
        for lang, (p, h) in res.items():
            h = hide_decor(add_jsonld(h.replace("MAILSUBJ", MAIL_SUBJECT[lang]), lang, path))
            _write(p, h)
            PAGES[(lang, path)] = h
        for lang in ("es", "en"):
            MISSING[lang] |= miss[lang]
    else:
        _write(path, hide_decor(content.replace("<!--LANGSW-->", "")) if path.endswith(".html") else content.replace("<!--LANGSW-->", ""))


def li(items):
    return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"



def review_note(root=""):
    """Línia de revisió professional i data d'actualització (al peu de fitxes i guies)."""
    link = f'<a href="{root}fonts-i-revisio.html">Qui ho revisa i fonts</a>'
    fix = f'<a href="{root}fonts-i-revisio.html#errades">Has trobat un error?</a>'
    dates = f'Contingut actualitzat el {CONTENT_UPDATED}. Propera revisió prevista: {NEXT_REVIEW}.'
    if REVIEWERS:
        who = "; ".join(f'{e(r["name"])} ({e(r["role"])}, {e(r["college"])}, {e(r["date"])})' for r in REVIEWERS)
        return f'<p class="sources"><strong>Revisió professional:</strong> {who}. {dates} {link} · {fix}</p>'
    return (f'<p class="sources"><strong>Revisió professional:</strong> pendent. '
            f'{dates} {link} · {fix}</p>')


def add_review(body, root=""):
    i = body.rindex("</div></section>")
    return body[:i] + review_note(root) + "\n" + body[i:]


# ---------- Crida a parlar amb un professional (fitxes) ----------
def pro_cta(root=""):
    if PRACTICE:
        return (f'<div class="card cta-pro"><div><strong>Vols parlar-ho amb un professional?</strong>'
                f'<p class="muted">{e(PRACTICE["name"])}, {e(PRACTICE["role"]).lower()}, fa primeres visites. Sense compromís: en la primera visita veureu si et pot ajudar.</p></div>'
                f'<a class="btn btn-primary" href="{root}professional.html#visita">Demana una primera visita</a></div>')
    return (f'<div class="card cta-pro"><div><strong>Vols parlar-ho amb un professional?</strong>'
            f'<p class="muted">Et pot ajudar a entendre què et passa i a trobar el tractament adequat.</p></div>'
            f'<a class="btn btn-outline" href="{root}professional.html">Com trobar-ne un</a></div>')


SRC_LANG = {"ca": "(en català)", "es": "(en castellà)", "en": "(en anglès)"}


def sources_block(srcs, intro):
    items = "".join(f'<li><a href="{e(u)}" rel="noopener">{e(t)}</a> <span class="muted">{SRC_LANG[l]}</span></li>' for t, u, l in srcs)
    return f'<div class="sources" id="fonts"><strong>Fonts</strong><p>{intro}</p><ul>{items}</ul></div>'


# ---------- Fitxes de trastorns ----------
for c in CONDITIONS:
    mites = "".join(f'<div class="myth"><b>Mite:</b> {e(m)}<br><b style="color:var(--ok)">Realitat:</b> {e(r)}</div>' for m, r in c["myths"])
    crisi = ''
    if c["slug"] in ("trastorn-de-panic", "ansietat-generalitzada"):
        crisi = '<div class="notice soft"><strong>Si ara tens un atac de pànic o t\'estàs angoixant</strong><a href="../calma.html">Segueix els passos de «Calma\'t ara» →</a></div>'
    if c["slug"] == "ansietat-generalitzada":
        crisi += '<div class="notice soft"><strong>Per a les preocupacions</strong>Prova el <a href="../eines-tcc.html#preocupacio">temps de preocupació</a> i la <a href="../eines-tcc.html#problemes">resolució de problemes</a>, dues tècniques de TCC.</div>'
    if c["slug"] == "ansietat-social":
        crisi = '<div class="notice soft"><strong>Eines de TCC per a l\'ansietat social</strong>Jerarquia d\'exposició, registre de pensaments i experiments conductuals. <a href="../ansietat-social-eines.html">Obre les eines →</a></div>'
    if c["slug"] in ("depressio", "autolesions-suicidi", "trastorn-limit-personalitat"):
        crisi = '<div class="notice warn" role="alert"><strong>Si estàs en perill ara</strong>Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a> (gratuït, 24 h). No cal que estiguis sol/a amb això.</div>'
    if c["slug"] == "depressio":
        crisi += '<div class="notice soft"><strong>Pràctiques de mindfulness</strong>Les guies del NICE proposen la teràpia cognitiva basada en mindfulness (MBCT) per prevenir recaigudes. En pots provar algunes pràctiques a <a href="../mindfulness.html">Mindfulness i autocompassió</a>.</div>'
    if c["slug"] == "autolesions-suicidi":
        crisi = ('<p class="content-note"><span aria-hidden="true">ⓘ</span> Aquesta pàgina parla de suïcidi i d\'autolesions, sense descriure mètodes. Si et remou, pots fer una pausa o anar a <a href="../calma.html">Calma\'t ara</a>.</p>' + crisi)
        crisi += '<div class="notice soft"><strong>Prepara un pla de seguretat</strong>Escriu, en un moment de calma, què et pot ajudar si arriba una crisi i a qui pots trucar. <a href="../pla-seguretat.html">Fes el teu pla de seguretat →</a></div>'
    tcc_link = ('<p><a href="../que-es-la-tcc.html">Què és la TCC i com funciona →</a></p>'
                if re.search(r"TCC|cognitivoconductual", c["treatment"]) else "")
    extra = ''
    if c["slug"] == "burnout":
        extra = """
  <h2 id="eines-gratuites">Eines gratuïtes per al burnout</h2>
  <p>Totes són gratuïtes i no et demanen cap compte. Les teves dades es guarden només al teu dispositiu.</p>
  <h3>A aquest web</h3>
  <ul>
    <li><strong>Per baixar l'activació:</strong> <a href="../eines.html#respiracio">respiració guiada</a>, <a href="../eines.html#relaxacio">relaxació muscular</a> i <a href="../eines.html#grounding">grounding 5-4-3-2-1</a>.</li>
    <li><strong>Per recuperar energia:</strong> <a href="../eines-tcc.html#activacio">activació conductual</a> (activitats petites de plaer i de domini) i <a href="../eines-tcc.html#son">diari de son</a>.</li>
    <li><strong>Per mirar com et sents:</strong> <a href="../eines.html#anim">registre d'ànim</a> i <a href="../eines.html#pensaments">diari de pensaments</a>.</li>
    <li><strong>Per decidir un primer pas:</strong> <a href="../pla.html">El meu pla</a>, amb cinc preguntes i una proposta de petits passos.</li>
    <li><strong>Per mesurar l'esgotament:</strong> el <a href="../cribratges.html">qüestionari CBI</a> (Copenhagen Burnout Inventory), de domini públic i orientatiu.</li>
    <li><strong>Per descartar-ne altres causes:</strong> els <a href="../cribratges.html">cribratges PHQ-9 i GAD-7</a> no mesuren el burnout, però ajuden a veure si hi ha símptomes de depressió o d'ansietat.</li>
  </ul>
  <h3>De fonts oficials</h3>
  <ul>
    <li><a href="https://www.who.int/publications/i/item/9789240003927" rel="noopener">Guia «Doing What Matters in Times of Stress» de l'OMS</a> (en anglès): tècniques breus per gestionar l'estrès, amb il·lustracions. Tens la <a href="https://www.paho.org/es/documentos/tiempos-estres-haz-lo-que-importa-guia-ilustrada-version-adaptada-para-america-latina" rel="noopener">versió en castellà</a> adaptada per a Amèrica Llatina.</li>
    <li><a href="https://www.insst.es/noticias-insst/sindrome-de-desgaste-profesional-burnout" rel="noopener">INSST: síndrome de desgast professional (burnout)</a> (en castellà): informació oficial i enllaços a les notes tècniques sobre prevenció i avaluació.</li>
    <li><a href="https://www.who.int/news/item/28-05-2019-burn-out-an-occupational-phenomenon-international-classification-of-diseases" rel="noopener">OMS: el burnout com a fenomen laboral a la CIE-11</a> (en anglès).</li>
  </ul>
  <div class="notice soft"><strong>No és un test de diagnòstic</strong>El qüestionari CBI és un instrument de recerca i no dona un diagnòstic. Si dubtes de com estàs, parla-ho amb un professional.</div>"""
    LT = {"ca": "(en català)", "es": "(en castellà)", "en": "(en anglès)"}
    def src_item(t, u, l):
        return f'<li><a href="{e(u)}" rel="noopener">{e(t)}</a> <span class="muted">{LT[l]}</span></li>'
    t0, u0, l0 = c["sources"][0]
    main_src = f'<p class="muted" style="font-size:.9rem"><strong>Font principal:</strong> <a href="{e(u0)}" rel="noopener">{e(t0)}</a> {LT[l0]}</p>'
    src_block = ('<div class="sources" id="fonts"><strong>Fonts d\'aquesta fitxa</strong>'
                 '<p>Aquesta fitxa és una síntesi divulgativa feta amb ajuda d\'IA a partir d\'aquestes fonts. No les substitueix: consulta-les per ampliar o contrastar la informació.</p>'
                 '<ul>' + "".join(src_item(*x) for x in c["sources"]) + '</ul>'
                 '<p>Classificacions de referència: CIE-11 i DSM-5-TR.</p></div>')
    toc_items = [("que-es", "Què és"), ("simptomes", "Símptomes"), ("mites", "Mites"), ("quan-consultar", "Quan consultar"),
                 ("tractaments", c.get("treatment_title", "Tractaments")), ("familiars", "Familiars i amics")]
    if c["slug"] == "burnout":
        toc_items.append(("eines-gratuites", "Eines gratuïtes"))
    toc_items.append(("fonts", "Fonts"))
    toc = ('<nav class="toc" aria-label="En aquesta pàgina"><strong>En aquesta pàgina</strong><ul>'
           + "".join(f'<li><a href="#{i}">{e(t)}</a></li>' for i, t in toc_items) + '</ul></nav>')
    body = f'''
<section class="page-hero"><div class="container narrow">
  <p class="crumbs"><a href="../trastorns.html">← Tots els trastorns</a></p>
  <span class="tag">{e(c["group"])}</span>
  <h1>{c["icon"]} {e(c["name"])}</h1>
  <p class="lead muted">{e(c["summary"])}</p>
</div></section>
<section style="padding-top:20px"><div class="container narrow article" data-read>
  {crisi}
  <div class="notice"><strong>Informació, no diagnòstic</strong>Aquesta fitxa és informativa. Només un professional pot valorar la teva situació.</div>
  {toc}
  <h2 id="que-es">Què és</h2><p>{e(c["what"])}</p>
  {main_src}
  <h2 id="simptomes">Símptomes habituals</h2>{li(c["symptoms"])}
  <h2 id="mites">Mites i realitats</h2>{mites}
  <h2 id="quan-consultar">Quan consultar un professional</h2><p>{e(c["when"])}</p>
  <h2 id="tractaments">{e(c.get("treatment_title", "Quins tractaments recomanen les guies clíniques"))}</h2><p>{e(c["treatment"])}</p>{tcc_link}
  <h2 id="familiars">Consells per a familiars i amics</h2>{li(c["family"])}{extra}
  {pro_cta(root="../")}
  <div class="notice warn" style="margin-top:28px"><strong>Si ara estàs en perill</strong>Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a> (gratuït, 24 h). <a href="../ajuda.html#perill">Més opcions d'ajuda urgent</a></div>
  <div class="btn-row"><a class="btn btn-primary" href="../ajuda.html">Trobar ajuda</a><a class="btn btn-outline" href="../eines.html">Eines d'autoajuda</a><button class="btn btn-outline" type="button" data-print>Imprimir la fitxa</button></div>
  {src_block}
  {review_note('../')}
</div></section>'''
    write(f"trastorns/{c['slug']}.html", with_scripts(
        page(f"trastorns/{c['slug']}.html", f"{c.get('title') or c['name'] + ' – símptomes i ajuda'} | {NAME}", c["summary"], body, "trastorns.html", "../")))

# ---------- Hub de trastorns ----------
cards = "".join(
    f'<a class="card" data-group="{e(c["group"])}" data-text="{e((c["name"]+" "+c["summary"]).lower())}" href="trastorns/{c["slug"]}.html">'
    f'<span class="ico" aria-hidden="true">{c["icon"]}</span><span class="tag">{e(c["group"])}</span><h3>{e(c["name"])}</h3><p class="muted">{e(c["summary"])}</p></a>'
    for c in CONDITIONS)
chips = '<button class="chip" aria-pressed="true" data-g="">Tots</button>' + "".join(
    f'<button class="chip" aria-pressed="false" data-g="{e(g)}">{e(g)}</button>' for g in GROUPS)
body = f'''
<section class="page-hero"><div class="container">
  <span class="eyebrow">Psicoeducació</span><h1>Trastorns i condicions</h1>
  <p class="lead muted" style="max-width:680px">Fitxes en llenguatge senzill: què són, com es reconeixen, quins mites hi ha i quan demanar ajuda.</p>
  <div class="notice"><strong>No és un diagnòstic</strong>Ningú no es pot diagnosticar llegint una web. Si et reconeixes en alguna fitxa, parla-ho amb un professional.</div>
  <label class="sr-only" for="q" style="position:absolute;left:-999px">Cerca un trastorn</label>
  <input id="q" class="search" type="search" placeholder="Cerca (p. ex. ansietat, son, pànic...)">
  <div class="filters" role="group" aria-label="Filtrar per categoria">{chips}</div>
</div></section>
<section style="padding-top:10px"><div class="container">
  <h2 class="sr-only">Llista de trastorns</h2>
  <div class="grid grid-3" id="cards">{cards}</div>
  <p id="empty" class="muted" hidden>No hem trobat cap resultat. Prova amb un altre terme.</p>
</div></section>'''
write("trastorns.html", with_scripts(
    page("trastorns.html", f"Trastorns i condicions de salut mental | {NAME}", "Fitxes psicoeducatives sobre ansietat, depressió, TOC, TDAH, trastorns alimentaris i més.", body, "trastorns.html"),
    ["js/hub.js"]))

def voice_opts(prefix, vib=False, label="Opcions de la guia"):
    """Caselles de guia per veu (i vibració); js/veu.js les mostra si el navegador ho permet."""
    v = (f'<label class="chk" hidden><input type="checkbox" class="veu-b" id="{prefix}-vib"> <span>Vibració del mòbil</span></label>' if vib else "")
    return (f'<div class="c-opts" role="group" aria-label="{label}">'
            f'<label class="chk" hidden><input type="checkbox" class="veu-v" id="{prefix}-voice"> <span>Guia per veu (per fer-ho amb els ulls tancats)</span></label>{v}</div>')


# ---------- Inici ----------
# Camins per necessitat: el que la persona vol fer ara, no com està organitzat el web.
paths = [
    ("Ara mateix", [
        ("🌬️", "Calma't ara", "Passos senzills per a un moment d'angoixa o un atac de pànic.", "calma.html"),
        ("🏥", "Trobar ajuda", "Telèfons i serveis de Catalunya, també urgents, agrupats per necessitat.", "ajuda.html"),
        ("🩺", "Parlar amb un professional", ("Demana una primera visita." if PRACTICE else "Com trobar un psicòleg de confiança i què passa a la primera visita."), "professional.html" + ("#visita" if PRACTICE else ""))]),
    ("Entendre què em passa", [
        ("📚", "Fitxes de trastorns", f"{len(CONDITIONS)} trastorns i condicions explicats amb llenguatge senzill i fonts citades.", "trastorns.html"),
        ("📋", "Qüestionaris PHQ-9, GAD-7 i burnout", "Orientatius, en cinc minuts. Pots desar-ne el resultat per veure com evoluciona.", "cribratges.html"),
        ("🧭", "El meu pla", "Respon cinc preguntes i rep un pla de petits passos pensat per a tu.", "pla.html")]),
    ("Cuidar-me cada dia", [
        ("📓", "Registre d'ànim", "Apunta com et sents. Es guarda només al teu dispositiu.", "eines.html#anim"),
        ("🧘", "Mindfulness i autocompassió", "Pràctiques guiades de 3 a 10 minuts, amb guia per veu.", "mindfulness.html"),
        ("🌱", "Eines de TCC", "Activació conductual, son, pànic, preocupacions i resolució de problemes.", "eines-tcc.html")]),
    ("Parlar-ne i acompanyar", [
        ("💬", "Com parlar-ne", "Frases i consells per dir-ho a la família, al metge i a la feina.", "parlar-ne.html"),
        ("🧑‍🎓", "Per a joves", "Informació clara i propera per a adolescents i joves.", "joves.html"),
        ("🤝", "Per a familiars", "Com acompanyar algú que ho passa malament, i cuidar-te tu també.", "familiars.html")]),
]
tcards = "".join(
    f'<h3 class="path-title">{g}</h3><div class="grid grid-3 path">' +
    "".join(f'<a class="card" href="{h}"><span class="ico" aria-hidden="true">{i}</span><h4>{t}</h4><p class="muted">{d}</p></a>' for i, t, d, h in items) +
    '</div>' for g, items in paths)
SIT_SHORT = {"situacio-ruptura": "Una ruptura", "situacio-feina": "Perdre la feina", "situacio-examens": "Els exàmens",
             "situacio-maternitat": "Tenir un fill", "situacio-solitud": "La solitud", "situacio-cuidar": "Cuidar algú",
             "situacio-assetjament": "L'assetjament", "situacio-migracio": "Migrar", "situacio-jubilacio": "La jubilació",
             "situacio-malaltia": "Una malaltia crònica", "situacio-dol-suicidi": "Un dol per suïcidi",
             "situacio-perdua-embaras": "Perdre un embaràs", "situacio-violencia-masclista": "La violència masclista",
             "situacio-lgbti": "Ser LGBTI+", "situacio-joc-pantalles": "El joc i les pantalles"}
# A la portada, només una selecció (la resta, a «Totes les situacions»): amb totes, la fila seria massa llarga al mòbil.
HOME_SITS = ["situacio-ruptura", "situacio-feina", "situacio-examens", "situacio-solitud", "situacio-cuidar",
             "situacio-assetjament", "situacio-violencia-masclista", "situacio-joc-pantalles"]
tcards += ('<h3 class="path-title">Si estàs passant per...</h3><div class="sit-row">'
           + "".join(f'<a class="sit-chip" href="{x["slug"]}.html"><span aria-hidden="true">{x["icon"]}</span> {SIT_SHORT[x["slug"]]}</a>' for x in SITUATIONS if x["slug"] in HOME_SITS)
           + '<a class="sit-chip more" href="situacions.html">Totes les situacions →</a></div>')
hero_pro = ('<a class="btn btn-outline" href="professional.html#visita">Demana una primera visita</a>' if PRACTICE
            else '<a class="btn btn-outline" href="professional.html">Parlar amb un professional</a>')
body = f'''
<section class="hero"><div class="container hero-grid">
  <div>
    <span class="eyebrow">Salut mental · en català</span>
    <h1>Un espai tranquil per entendre't i cuidar-te</h1>
    <p class="lead">Informació clara, eines pràctiques d'autoajuda i camins per trobar un professional. Sense judicis i sense registre.</p>
    <div class="btn-row">
      <a class="btn btn-danger" href="ajuda.html#urgent">Necessito ajuda ara</a>
      <a class="btn btn-primary" href="trastorns.html">Vull entendre el que sento</a>
      {hero_pro}
    </div>
  </div>
  <div class="orb" aria-hidden="true"></div>
</div></section>
<section class="trust-strip" aria-label="Com és aquest web"><div class="container">
  <ul class="trust">
    <li><span aria-hidden="true">🔒</span><span><strong>Privat</strong> Sense comptes ni cookies. El que apuntes no surt del teu dispositiu. <a href="privacitat.html">Privacitat</a></span></li>
    <li><span aria-hidden="true">📖</span><span><strong>Amb fonts</strong> Cada fitxa cita d'on surt la informació, amb enllaç. <a href="fonts-i-revisio.html">Fonts i revisió</a></span></li>
    <li><span aria-hidden="true">🆓</span><span><strong>Gratuït</strong> Totes les eines i els qüestionaris, sense registre.</span></li>
    <li><span aria-hidden="true">🌍</span><span><strong>En tres llengües</strong> Català, castellà i anglès.</span></li>
  </ul>
</div></section>
<section style="padding:24px 0 40px"><div class="container">
  <div class="notice warn"><strong>Aquesta web no substitueix un professional</strong>No diagnostica ni prescriu tractaments. Si estàs en crisi, truca al 112 o al 024. Pots tenir una vida millor, i demanar ajuda és un acte de valentia.</div>
</div></section>
<section class="band"><div class="container">
  <h2>Per on vols començar?</h2>
  {tcards}
  <p class="muted" style="margin-top:24px">També pots <a href="cerca.html">cercar a tot el web</a> o consultar l'<a href="cerca.html#c-az">índex alfabètic</a>.</p>
</div></section>'''
write("index.html", with_scripts(page("index.html", f"{NAME} – Salut mental: informació, eines i recursos", "Informació clara sobre salut mental, eines d'autoajuda i recursos per trobar ajuda professional a Catalunya.", body, "index.html")))

# ---------- Eines ----------
body = f'''
<section class="page-hero"><div class="container narrow">
  <span class="eyebrow">Dia a dia</span><h1>Eines d'autoajuda</h1>
  <p class="lead muted">Exercicis breus basats en tècniques conegudes. Són un suport, no un tractament.</p>
  <div class="notice"><strong>Atenció</strong>Si algun exercici t'incomoda o et fa sentir pitjor, atura'l. Si estàs en crisi, vés a <a href="ajuda.html#urgent">ajuda urgent</a>.</div>
</div></section>
<section style="padding-top:10px"><div class="container narrow">

<div class="grid grid-2 tcc-cards" style="margin-bottom:28px">
  <div class="card"><h2>🌱 Eines de TCC</h2><p class="muted">Activació conductual, diari de son, registre de pànic, temps de preocupació i resolució de problemes.</p><div class="btn-row"><a class="btn btn-primary btn-sm" href="eines-tcc.html">Obrir les eines de TCC</a></div></div>
  <div class="card"><h2>🫥 Ansietat social</h2><p class="muted">Eines específiques de TCC: jerarquia d'exposició, registre de pensaments socials i experiments conductuals.</p><div class="btn-row"><a class="btn btn-primary btn-sm" href="ansietat-social-eines.html">Obrir les eines d'ansietat social</a></div></div>
  <div class="card"><h2>🧘 Mindfulness i autocompassió</h2><p class="muted">Pràctiques guiades de 3 a 10 minuts, amb guia per veu: respiració, exploració del cos, fulles al riu i més.</p><div class="btn-row"><a class="btn btn-primary btn-sm" href="mindfulness.html">Obrir les pràctiques</a></div></div>
  <div class="card"><h2>📚 Guies i cursos gratuïts</h2><p class="muted">Materials d'autoajuda de serveis públics de salut i universitats, en castellà i en anglès.</p><div class="btn-row"><a class="btn btn-primary btn-sm" href="recursos-autoajuda.html">Veure els materials</a></div></div>
</div>

<div class="tool" id="respiracio">
  <h2>🫁 Respiració guiada</h2>
  <p class="muted">Segueix el cercle. Escull un patró i respira pel nas si pots.</p>
  <div class="field"><label for="b-mode">Patró</label>
    <select id="b-mode">
      <option value="4,0,6,0">Calmant: inspira 4 · expira 6</option>
      <option value="4,4,4,4">Quadrada: 4 · 4 · 4 · 4</option>
      <option value="4,7,8,0">4-7-8</option>
    </select></div>
  <div class="breath-wrap">
    <div class="breath-circle" id="b-circle" role="img" aria-label="Cercle de respiració"><span id="b-text">Preparat/da?</span></div>
    <p id="b-live" class="muted" aria-live="polite">Prem començar quan vulguis.</p>
    <button class="btn btn-primary" id="b-btn">Començar</button>
  </div>
  {voice_opts("b", True, "Opcions de la respiració")}
</div>

<div class="tool" id="grounding">
  <h2>🌿 Grounding 5-4-3-2-1</h2>
  <p class="muted">Ajuda a tornar al present quan l'ansietat o els pensaments t'envaeixen.</p>
  <div class="progress"><i id="g-bar"></i></div>
  <div class="step-box" aria-live="polite"><div class="big" id="g-title">5 coses que veus</div><p id="g-text" class="muted">Mira al teu voltant i anomena en veu baixa o mentalment cinc coses que veus.</p></div>
  <div class="btn-row"><button class="btn btn-outline btn-sm" id="g-prev">Anterior</button><button class="btn btn-primary btn-sm" id="g-next">Següent</button></div>
  {voice_opts("g")}
</div>

<div class="tool" id="relaxacio">
  <h2>💆 Relaxació muscular progressiva</h2>
  <p class="muted">Tensa cada grup muscular uns 5 segons i deixa anar durant 10. Fes-ho assegut/da o estirat/da.</p>
  <div class="progress"><i id="r-bar"></i></div>
  <div class="step-box" aria-live="polite"><div class="big" id="r-title">Preparat/da?</div><p id="r-text" class="muted">Prem començar per guiar-te pas a pas.</p></div>
  <div class="btn-row"><button class="btn btn-primary btn-sm" id="r-btn">Començar</button></div>
  {voice_opts("r")}
</div>

<div class="tool" id="anim">
  <h2>📓 Registre d'estat d'ànim</h2>
  <p class="muted">Es guarda només al teu navegador. Ningú més no ho veu.</p>
  <div class="field"><span class="lbl" id="m-lbl">Com et sents ara?</span>
    <div class="mood-row" role="group" aria-labelledby="m-lbl">
      <button data-v="1" aria-pressed="false" aria-label="Molt malament">😞</button>
      <button data-v="2" aria-pressed="false" aria-label="Malament">🙁</button>
      <button data-v="3" aria-pressed="false" aria-label="Regular">😐</button>
      <button data-v="4" aria-pressed="false" aria-label="Bé">🙂</button>
      <button data-v="5" aria-pressed="false" aria-label="Molt bé">😄</button>
    </div></div>
  <div class="field"><label for="m-note">Nota (opcional)</label><input type="text" id="m-note" maxlength="200" placeholder="Què ha passat avui?"></div>
  <button class="btn btn-primary btn-sm" id="m-save">Desar</button>
  <div class="spark" id="m-spark" aria-hidden="true"></div>
  <ul class="log" id="m-log"></ul>
  <div class="btn-row"><button class="btn btn-outline btn-sm" id="m-export">Descarregar (CSV)</button><button class="btn btn-outline btn-sm" id="m-clear">Esborrar tot</button></div>
</div>

<div class="tool" id="pensaments">
  <h2>🧠 Diari de pensaments (TCC)</h2>
  <p class="muted">Posa nom al pensament, mira'n les proves i busca una versió més equilibrada.</p>
  <div class="field"><label for="t-sit">1. Situació</label><textarea id="t-sit" placeholder="Què va passar? On eres?"></textarea></div>
  <div class="field"><label for="t-th">2. Pensament automàtic</label><textarea id="t-th" placeholder="Quin pensament et va venir al cap?"></textarea></div>
  <div class="field"><label for="t-em">3. Emoció i intensitat (0-100)</label><input type="text" id="t-em" placeholder="Ex.: por 80"></div>
  <div class="field"><label for="t-for">4. Proves a favor del pensament</label><textarea id="t-for"></textarea></div>
  <div class="field"><label for="t-ag">5. Proves en contra</label><textarea id="t-ag"></textarea></div>
  <div class="field"><label for="t-alt">6. Pensament alternatiu més equilibrat</label><textarea id="t-alt" placeholder="Què li diria a un amic que pensés això?"></textarea></div>
  <div class="btn-row"><button class="btn btn-primary btn-sm" id="t-save">Desar</button><button class="btn btn-outline btn-sm" id="t-clear">Esborrar entrades</button></div>
  <h3 style="margin-top:24px">Entrades anteriors</h3>
  <ul class="log" id="t-log"></ul>
</div>

<div class="card" style="margin-bottom:28px"><h2>🧭 El meu pla</h2><p class="muted">Cinc preguntes sobre les últimes dues setmanes i una proposta de petits passos, amb enllaços a les eines.</p><div class="btn-row"><a class="btn btn-primary btn-sm" href="pla.html">Fer el meu pla</a></div></div>

<div class="card" style="margin-bottom:28px"><h2>📦 Les meves dades</h2><p class="muted">Imprimeix o descarrega els teus registres per portar-los a la consulta, fes còpies i crea recordatoris.</p><div class="btn-row"><a class="btn btn-primary btn-sm" href="meves-dades.html">Obrir</a></div></div>

</div></section>'''
body = add_review(body)
write("eines.html", with_scripts(page("eines.html", f"Eines d'autoajuda: respiració i grounding | {NAME}", "Respiració guiada, grounding 5-4-3-2-1, relaxació muscular, registre d'ànim i diari de pensaments. Tot es guarda al teu dispositiu.", body, "eines.html"), ["js/veu.js", "js/eines.js"]))

# ---------- Calma't ara (moment d'angoixa o atac de pànic) ----------
body = f'''
<section class="page-hero" style="padding:20px 0 4px"><div class="container narrow">
  <h1>Calma't ara</h1>
  <p class="lead muted">Si t'estàs angoixant o tens un atac de pànic, segueix aquests passos al teu ritme.</p>
  <p class="facil-link"><a href="calma-facil.html"><span aria-hidden="true">📖</span> Versió fàcil de llegir</a></p>
</div></section>
<section style="padding-top:6px"><div class="container narrow">
  <div class="notice warn" role="alert"><strong>Si estàs en perill o penses a fer-te mal</strong>Truca ara al <a href="tel:112">112</a> o al <a href="tel:024">024</a> (gratuït, 24 h).</div>
  <div class="notice soft" id="c-offline" hidden><strong>Ara no tens connexió</strong>Aquesta pàgina, la portada i «Trobar ajuda» funcionen igualment, i els telèfons també.</div>

<div class="tool" id="respira">
  <h2>1. Respira amb mi</h2>
  <p class="muted">Inspira pel nas mentre el cercle creix i deixa anar l'aire a poc a poc mentre es fa petit.</p>
  <div class="breath-wrap">
    <button class="btn btn-primary" id="c-btn">Començar</button>
    <div class="breath-circle" id="c-circle" role="img" aria-label="Cercle de respiració"><span id="c-text">Preparat/da?</span></div>
    <p id="c-live" class="muted" aria-live="polite">Prem començar quan vulguis.</p>
  </div>
  {voice_opts("c", True, "Opcions de la respiració")}
</div>

<div class="tool" id="present">
  <h2>2. Torna al present</h2>
  <p class="muted">Fixa't en el que tens al voltant, sense pressa.</p>
  <div class="progress"><i id="c-g-bar"></i></div>
  <div class="step-box" aria-live="polite"><div class="big" id="c-g-title">5 coses que veus</div><p id="c-g-text" class="muted">Mira al teu voltant i anomena en veu baixa o mentalment cinc coses que veus.</p></div>
  <div class="btn-row"><button class="btn btn-outline btn-sm" id="c-g-prev">Anterior</button><button class="btn btn-primary btn-sm" id="c-g-next">Següent</button></div>
</div>

<div class="tool" id="recorda">
  <h2>3. Recorda</h2>
  <ul>
    <li>El que sents és ansietat. És molt desagradable, però baixarà.</li>
    <li>No cal que ho facis perfecte: només respirar i deixar que passi.</li>
    <li>Si pots, busca un lloc tranquil i seu.</li>
  </ul>
</div>

<div class="tool" id="si-no-millora">
  <h2>4. Si no millora</h2>
  <ul>
    <li>Si és la primera vegada que et passa, si tens un dolor fort al pit o al braç, o si no millora, truca al <a href="tel:112">112</a>.</li>
    <li>Per parlar amb algú ara: <a href="tel:024">024</a> (gratuït, 24 h) o el Telèfon de l'Esperança, <a href="tel:717003717">717 003 717</a> (24 h). Per a orientació sanitària: <a href="tel:061">061</a>.</li>
    <li>Truca o escriu a una persona de confiança i explica-li què et passa.</li>
    <li>Si tens un <a href="pla-seguretat.html">pla de seguretat</a>, obre'l i segueix-ne els passos.</li>
  </ul>
  <div class="btn-row"><a class="btn btn-outline" href="ajuda.html">Trobar ajuda</a><a class="btn btn-outline" href="trastorns/trastorn-de-panic.html">Què és un atac de pànic</a><a class="btn btn-outline" href="eines.html">Més eines</a></div>
</div>
</div></section>'''
body = add_review(body)
write("calma.html", with_scripts(page("calma.html", f"Calma't ara: respiració i passos per a l'angoixa | {NAME}", "Passos senzills per a un moment d'angoixa o un atac de pànic: respiració guiada, tornar al present i a qui trucar.", body, "calma.html"), ["js/veu.js", "js/calma.js"]))

# ---------- Ansietat social: eines TCC ----------
DIST = ["Lectura de ment (crec saber què pensen)", "Catastrofisme (ho veig pitjor del que és)", "Personalització (tot gira al meu voltant)", "Etiquetatge («sóc un fracàs»)", "Filtre mental (només veig el negatiu)", "Hauria de... (exigències rígides)"]
dist_html = "".join(f'<label class="chk"><input type="checkbox" name="dist" value="{i}"> {d}</label>' for i, d in enumerate(DIST))
body = f"""
<section class="page-hero"><div class="container narrow">
  <p class="crumbs"><a href="eines.html">← Totes les eines</a></p>
  <span class="eyebrow">Teràpia cognitivo-conductual</span><h1>Ansietat social: eines de TCC</h1>
  <p class="lead muted">Tres eines per treballar la por a ser jutjat: ordenar el que evites, qüestionar els pensaments i comprovar-ho a la pràctica.</p>
  <div class="notice"><strong>Un suport, no un tractament</strong>Funcionen millor acompanyades d'un psicòleg. Tot es guarda només al teu navegador. Si et sents desbordat/da, atura't i mira <a href="ajuda.html#urgent">ajuda urgent</a>.</div>
</div></section>
<section style="padding-top:10px"><div class="container narrow">

<div class="tool" id="exposicio">
  <h2>🪜 1. Jerarquia d'exposició</h2>
  <p class="muted">Llista situacions socials que evites o et costen, i puntua la por de 0 (cap) a 100 (màxima). Comença per les de puntuació baixa i puja gradualment. Repeteix cada situació fins que la por baixi.</p>
  <div class="field"><label for="x-sit">Situació</label><input type="text" id="x-sit" maxlength="140" placeholder="Ex.: saludar un veí, preguntar l'hora a un desconegut..."></div>
  <div class="field"><label for="x-score">Por esperada: <output id="x-out">40</output>/100</label><input type="range" id="x-score" min="0" max="100" step="5" value="40" style="width:100%"></div>
  <button class="btn btn-primary btn-sm" id="x-add">Afegir a l'escala</button>
  <ol class="log" id="x-list" style="margin-top:18px;list-style:none"></ol>
  <p class="muted" style="font-size:.9rem">Consell: tria un pas que et doni uns 30-50 de por, no el més difícil. Quedar-te a la situació fins que l'ansietat baixi t'ensenya que la pots tolerar.</p>
  <div class="btn-row"><button class="btn btn-outline btn-sm" id="x-clear">Esborrar l'escala</button></div>
</div>

<div class="tool" id="pensaments-soc">
  <h2>🧠 2. Registre de pensaments socials</h2>
  <p class="muted">Per a després d'una situació (o abans). Posa les teves prediccions a prova.</p>
  <div class="field"><label for="p-sit">Situació social</label><textarea id="p-sit" placeholder="Què va passar o què passarà? Amb qui?"></textarea></div>
  <div class="field"><label for="p-pred">Què crec que passarà o què van pensar de mi</label><textarea id="p-pred" placeholder="Ex.: pensaran que sóc avorrit"></textarea></div>
  <div class="field"><label for="p-b1">Quant m'ho crec ara: <output id="p-o1">60</output>%</label><input type="range" id="p-b1" min="0" max="100" step="5" value="60" style="width:100%"></div>
  <fieldset class="field" style="border:0;padding:0;margin:0 0 14px"><legend class="lbl">Distorsions que reconec (opcional)</legend><div class="chk-grid">{dist_html}</div></fieldset>
  <div class="field"><label for="p-for">Proves a favor</label><textarea id="p-for" placeholder="Fets concrets, no sensacions"></textarea></div>
  <div class="field"><label for="p-ag">Proves en contra</label><textarea id="p-ag" placeholder="Altres vegades que ha anat bé, què va fer l'altra persona..."></textarea></div>
  <div class="field"><label for="p-alt">Pensament alternatiu més realista</label><textarea id="p-alt" placeholder="Què li diria a un bon amic en aquesta situació?"></textarea></div>
  <div class="field"><label for="p-b2">Ara, quant m'ho crec: <output id="p-o2">40</output>%</label><input type="range" id="p-b2" min="0" max="100" step="5" value="40" style="width:100%"></div>
  <div class="btn-row"><button class="btn btn-primary btn-sm" id="p-save">Desar</button><button class="btn btn-outline btn-sm" id="p-clear">Esborrar entrades</button></div>
  <h3 style="margin-top:24px">Entrades anteriors</h3><ul class="log" id="p-log"></ul>
</div>

<div class="tool" id="experiments">
  <h2>🔬 3. Experiments conductuals</h2>
  <p class="muted">Una prova de la teva predicció. Primer escriu què creus que passarà, després fes-ho i anota què ha passat de debò.</p>
  <h3>Abans</h3>
  <div class="field"><label for="e-do">Què faré (concret i petit)</label><input type="text" id="e-do" maxlength="160" placeholder="Ex.: dir bon dia al company i fer una pregunta"></div>
  <div class="field"><label for="e-pred">Què crec que passarà</label><input type="text" id="e-pred" maxlength="200" placeholder="Ex.: es quedarà en silenci i em mirarà estrany"></div>
  <div class="field"><label for="e-a1">Ansietat prevista: <output id="e-o1">60</output>/100</label><input type="range" id="e-a1" min="0" max="100" step="5" value="60" style="width:100%"></div>
  <p class="muted" style="font-size:.9rem">Prova de no usar «conductes de seguretat» (evitar la mirada, mirar el mòbil, repetir-te el guió). Ens fan creure que només anem bé gràcies a elles.</p>
  <button class="btn btn-primary btn-sm" id="e-add">Planificar experiment</button>
  <h3 style="margin-top:24px">Els teus experiments</h3>
  <ul class="log" id="e-list"></ul>
  <div class="btn-row"><button class="btn btn-outline btn-sm" id="e-clear">Esborrar experiments</button></div>
</div>

<div class="card" style="margin-bottom:28px"><h2>🤖 Practicar converses amb IA (experimental)</h2><p class="muted">Per a adults: assaja converses socials i revisa pensaments amb un model que funciona al teu dispositiu. Parlaràs amb una IA, no amb una persona.</p><div class="btn-row"><a class="btn btn-primary btn-sm" href="ansietat-social-assistent.html">Provar-ho</a></div></div>

<div class="notice soft"><strong>I si em costa massa?</strong>És normal. Fes passos més petits o parla-ho amb un psicòleg: la TCC amb exposició és el tractament amb més evidència per a l'ansietat social. <a href="trastorns/ansietat-social.html">Llegeix la fitxa</a> · <a href="ajuda.html">Trobar ajuda</a></div>
</div></section>"""
body = add_review(body)
write("ansietat-social-eines.html", with_scripts(page("ansietat-social-eines.html", f"Ansietat social: eines de TCC | {NAME}", "Jerarquia d'exposició, registre de pensaments i experiments conductuals per treballar l'ansietat social amb TCC.", body, "eines.html"), ["js/social.js"]))

# ---------- Eines TCC: activació conductual, son, pànic ----------
body = """
<section class="page-hero"><div class="container narrow">
  <p class="crumbs"><a href="eines.html">← Totes les eines</a></p>
  <span class="eyebrow">TCC · autoajuda</span><h1>Eines de TCC: ànim, son, pànic i preocupacions</h1>
  <p class="lead muted">Cinc eines de teràpia cognitivoconductual: activació conductual, diari de son, registre de pànic, temps de preocupació i resolució de problemes. Es guarden només al teu navegador.</p>
  <div class="notice"><strong>Un suport, no un tractament</strong>Si fa setmanes que et sents malament, t'han passat atacs de pànic repetits o no dorms des de fa mesos, parla-ho amb el teu metge o un psicòleg. <a href="ajuda.html">Trobar ajuda</a></div>
  <div class="notice soft"><strong>Eines de TCC per a l'ansietat social</strong>Jerarquia d'exposició, registre de pensaments i experiments conductuals. <a href="ansietat-social-eines.html">Obre les eines →</a></div>
</div></section>
<section style="padding-top:10px"><div class="container narrow">

<div class="tool" id="activacio">
  <h2>🌱 Activació conductual (depressió)</h2>
  <p class="muted">Quan estàs decaigut/da, l'impuls és fer menys, i això empitjora l'ànim. La idea és al revés: <strong>fer primer, i la motivació ja vindrà</strong>. Planifica activitats petites, i anota després quin plaer i domini t'han donat de veritat.</p>
  <div class="field"><label for="ba-act">Activitat (petita i concreta)</label><input type="text" id="ba-act" maxlength="140" placeholder="Ex.: caminar 10 minuts, trucar a una amiga, fer una dutxa"></div>
  <div class="field"><label for="ba-cat">Tipus</label>
    <select id="ba-cat"><option value="cura">Cura personal</option><option value="social">Social</option><option value="moviment">Moviment</option><option value="domini">Tasques i responsabilitats</option><option value="plaer">Plaer i oci</option></select></div>
  <div class="field"><label for="ba-pl">Plaer que crec que tindrà: <output id="ba-opl">3</output>/10</label><input type="range" id="ba-pl" min="0" max="10" step="1" value="3" style="width:100%"></div>
  <div class="field"><label for="ba-mas">Sensació de domini (haver-ho aconseguit): <output id="ba-omas">3</output>/10</label><input type="range" id="ba-mas" min="0" max="10" step="1" value="3" style="width:100%"></div>
  <button class="btn btn-primary btn-sm" id="ba-add">Planificar</button>
  <p class="muted" id="ba-sum" aria-live="polite" style="margin-top:14px"></p>
  <h3 style="margin-top:20px">Les teves activitats</h3>
  <ul class="log" id="ba-list"></ul>
  <div class="btn-row"><button class="btn btn-outline btn-sm" id="ba-clear">Esborrar activitats</button></div>
  <div class="notice soft" style="margin-top:18px"><strong>Consells</strong>Comença amb coses de 5-10 minuts. Tria-ne que et donin plaer <em>i</em> d'altres que et donin sensació de domini. No esperis tenir ganes: planifica el moment (dia i hora). Si l'ànim baix dura setmanes o pensaments de fer-te mal, consulta ja: 024 o 112.</div>
</div>

<div class="tool" id="son">
  <h2>🌙 Diari de son</h2>
  <p class="muted">Apunta-ho cada matí (2 minuts). Amb una o dues setmanes de dades, tu i el professional podeu veure patrons.</p>
  <div class="grid grid-2">
    <div class="field"><label for="sl-date">Nit del dia</label><input type="date" id="sl-date"></div>
    <div class="field"><label for="sl-q">Com he dormit?</label><select id="sl-q"><option value="1">1 · Molt malament</option><option value="2">2 · Malament</option><option value="3" selected>3 · Regular</option><option value="4">4 · Bé</option><option value="5">5 · Molt bé</option></select></div>
    <div class="field"><label for="sl-bed">Hora d'anar al llit</label><input type="time" id="sl-bed" value="23:00"></div>
    <div class="field"><label for="sl-wake">Hora de llevar-me</label><input type="time" id="sl-wake" value="07:00"></div>
    <div class="field"><label for="sl-lat">Minuts fins a adormir-me</label><input type="text" id="sl-lat" inputmode="numeric" maxlength="3" value="15"></div>
    <div class="field"><label for="sl-awk">Minuts desperta a la nit</label><input type="text" id="sl-awk" inputmode="numeric" maxlength="3" value="0"></div>
  </div>
  <fieldset class="field" style="border:0;padding:0"><legend class="lbl">Ahir…</legend>
    <div class="chk-grid">
      <label class="chk"><input type="checkbox" name="slflag" value="0"> Cafeïna a la tarda o nit</label>
      <label class="chk"><input type="checkbox" name="slflag" value="1"> Alcohol</label>
      <label class="chk"><input type="checkbox" name="slflag" value="2"> Pantalla al llit</label>
      <label class="chk"><input type="checkbox" name="slflag" value="3"> Migdiada llarga</label>
      <label class="chk"><input type="checkbox" name="slflag" value="4"> Exercici durant el dia</label>
    </div></fieldset>
  <div class="field"><label for="sl-note">Nota (opcional)</label><input type="text" id="sl-note" maxlength="200" placeholder="Estrès, dolor, pensaments..."></div>
  <button class="btn btn-primary btn-sm" id="sl-save">Desar</button>
  <div class="spark" id="sl-spark" aria-hidden="true"></div>
  <p class="muted" id="sl-sum" aria-live="polite"></p>
  <ul class="log" id="sl-list"></ul>
  <div class="btn-row"><button class="btn btn-outline btn-sm" id="sl-clear">Esborrar diari</button></div>
  <div class="notice soft" style="margin-top:18px"><strong>Higiene del son</strong>Horari regular (també el cap de setmana) · llum del dia al matí · menys cafeïna a partir del migdia · sense alcohol per dormir · pantalles fora del llit · si no dorms en uns 20 minuts, aixeca't i fes alguna cosa tranquil·la fins que tinguis son. El llit és per dormir. Per a l'insomni persistent, la TCC-I és el tractament recomanat: <a href="trastorns/insomni.html">llegeix la fitxa</a>.</div>
</div>

<div class="tool" id="panic">
  <h2>💨 Registre de pànic</h2>
  <div class="notice warn" role="note"><strong>Durant un atac de pànic</strong>Els símptomes són molt desagradables però <strong>no són perillosos</strong> i passen: solen arribar al màxim en uns 10 minuts. Expira lent (4 segons inspirar, 6 expirar), deixa que la sensació passi sense lluitar-hi i recorda't: «és pànic, passarà». Si és la primera vegada o tens dolor al pit que no passa, truca al 112.</div>
  <p class="muted" style="margin-top:14px">Anota'l després, quan ja estiguis més calmat/da. Veure el patró ajuda a perdre la por.</p>
  <div class="field"><label for="pa-int">Intensitat màxima: <output id="pa-oint">60</output>/100</label><input type="range" id="pa-int" min="0" max="100" step="5" value="60" style="width:100%"></div>
  <div class="field"><label for="pa-min">Durada aproximada (minuts)</label><input type="text" id="pa-min" inputmode="numeric" maxlength="3" placeholder="Ex.: 10"></div>
  <fieldset class="field" style="border:0;padding:0"><legend class="lbl">Símptomes</legend>
    <div class="chk-grid">
      <label class="chk"><input type="checkbox" name="pasym" value="0"> Palpitacions</label>
      <label class="chk"><input type="checkbox" name="pasym" value="1"> Ofec o pressió al pit</label>
      <label class="chk"><input type="checkbox" name="pasym" value="2"> Sudoració</label>
      <label class="chk"><input type="checkbox" name="pasym" value="3"> Tremolors</label>
      <label class="chk"><input type="checkbox" name="pasym" value="4"> Marejos</label>
      <label class="chk"><input type="checkbox" name="pasym" value="5"> Formigueig</label>
      <label class="chk"><input type="checkbox" name="pasym" value="6"> Nàusees</label>
      <label class="chk"><input type="checkbox" name="pasym" value="7"> Sensació d'irrealitat</label>
      <label class="chk"><input type="checkbox" name="pasym" value="8"> Por de perdre el control</label>
      <label class="chk"><input type="checkbox" name="pasym" value="9"> Por de morir</label>
    </div></fieldset>
  <div class="field"><label for="pa-ctx">On era i què passava?</label><input type="text" id="pa-ctx" maxlength="200" placeholder="Ex.: al metro, molt ple"></div>
  <div class="field"><label for="pa-fear">Què temia que passaria?</label><input type="text" id="pa-fear" maxlength="200" placeholder="Ex.: que m'ofegués o em desmaiés"></div>
  <div class="field"><label for="pa-did">Què vaig fer (i va passar?)</label><input type="text" id="pa-did" maxlength="200" placeholder="Ex.: vaig sortir; després va baixar"></div>
  <button class="btn btn-primary btn-sm" id="pa-save">Desar</button>
  <p class="muted" id="pa-sum" aria-live="polite" style="margin-top:14px"></p>
  <ul class="log" id="pa-list"></ul>
  <div class="btn-row"><button class="btn btn-outline btn-sm" id="pa-clear">Esborrar registre</button></div>
  <div class="notice soft" style="margin-top:18px"><strong>Per saber-ne més</strong>Llegeix la fitxa de <a href="trastorns/trastorn-de-panic.html">trastorn de pànic</a> i prova la <a href="eines.html#respiracio">respiració guiada</a>.</div>
</div>

<div class="tool" id="preocupacio">
  <h2>⏳ Temps de preocupació</h2>
  <p class="muted">Quan les preocupacions t'acompanyen tot el dia, pot ajudar ajornar-les a una estona fixa. No es tracta de prohibir-te pensar-hi, sinó de decidir quan.</p>
  <ol>
    <li><strong>Tria una estona</strong> de 15 o 20 minuts cada dia, a la mateixa hora i al mateix lloc. Millor que no sigui just abans d'anar a dormir.</li>
    <li><strong>Durant el dia, quan et vingui una preocupació,</strong> apunta-la aquí en poques paraules i digues-te: «Hi pensaré a la meva estona.» Després torna al que feies.</li>
    <li><strong>A la teva estona,</strong> repassa la llista i, per a cada preocupació, pregunta't si hi pots fer alguna cosa.</li>
  </ol>
  <div class="field"><label for="w-txt">Què em preocupa</label><input type="text" id="w-txt" maxlength="160" placeholder="Ex.: i si no acabo la feina a temps?"></div>
  <button class="btn btn-primary btn-sm" id="w-add">Apuntar i ajornar</button>
  <h3 style="margin-top:24px">Per a la meva estona</h3>
  <ul class="log" id="w-list"></ul>
  <p class="muted" id="w-sum" aria-live="polite"></p>
  <div class="btn-row"><button class="btn btn-outline btn-sm" id="w-clear">Esborrar la llista</button></div>
  <div class="notice soft" style="margin-top:18px"><strong>A l'hora de revisar-les</strong>Si <strong>hi pots fer alguna cosa</strong>, fes-ne un pla amb la <a href="#problemes">resolució de problemes</a>. Si <strong>no depèn de tu</strong>, o és un «i si...?» que potser no passarà, prova de deixar-la anar amb l'exercici <a href="mindfulness.html#p-fulles">Fulles al riu</a>. Sovint, quan arriba l'hora, algunes preocupacions ja no semblen tan importants. Pots crear un <a href="meves-dades.html#recordatoris">recordatori</a> per a la teva estona.</div>
</div>

<div class="tool" id="problemes">
  <h2>🧩 Resolució de problemes</h2>
  <p class="muted">Quan un problema et bloqueja, ajuda dividir-lo en passos. Fes-ho amb calma i, si pots, amb una persona de confiança.</p>
  <div class="field"><label for="rp-p">1. Quin és el problema? Descriu-lo de manera concreta, en una frase.</label><textarea id="rp-p" maxlength="300" placeholder="Ex.: aquest mes no m'arriba per pagar el lloguer"></textarea></div>
  <div class="field"><label for="rp-ideas">2. Escriu totes les solucions que se t'acudeixin, una per línia, sense jutjar-les.</label><textarea id="rp-ideas" maxlength="1000" placeholder="Ex.: parlar amb el propietari, demanar informació a serveis socials..."></textarea></div>
  <div class="field"><label for="rp-pick">3. Pensa els pros i els contres de cada una. Quina sembla més útil i possible?</label><input type="text" id="rp-pick" maxlength="200"></div>
  <div class="field"><label for="rp-plan">4. Pla: quins passos petits i concrets faràs?</label><textarea id="rp-plan" maxlength="600" placeholder="Què faràs primer? Què necessites? Qui et pot ajudar?"></textarea></div>
  <div class="field"><label for="rp-when">Quan començaràs?</label><input type="text" id="rp-when" maxlength="80" placeholder="Ex.: dilluns a les 10"></div>
  <button class="btn btn-primary btn-sm" id="rp-save">Desar el pla</button>
  <h3 style="margin-top:24px">Els teus plans</h3>
  <ul class="log" id="rp-list"></ul>
  <div class="btn-row"><button class="btn btn-outline btn-sm" id="rp-clear">Esborrar els plans</button></div>
  <div class="notice soft" style="margin-top:18px"><strong>5. Revisa com ha anat</strong>Després de provar-ho, apunta-ho al pla. Si no ha funcionat, no has fallat: torna a la llista de solucions i prova'n una altra. Si el problema és gran, com un deute, un desnonament o violència, busca suport: <a href="ajuda.html">Trobar ajuda</a>.</div>
</div>

<div class="notice soft"><strong>Porta-ho a la consulta</strong>Pots <a href="meves-dades.html">imprimir o descarregar</a> aquests registres per ensenyar-los al teu metge o psicòleg.</div>
</div></section>"""
body = add_review(body)
write("eines-tcc.html", with_scripts(page("eines-tcc.html", f"Eines de TCC: ànim, son, pànic i preocupacions | {NAME}", "Activació conductual, diari de son, registre de pànic, temps de preocupació i resolució de problemes. Eines de TCC que es guarden només al teu dispositiu.", body, "eines.html"), ["js/tcc.js"]))

# ---------- Mindfulness i autocompassió: pràctiques guiades (js/practiques.js) ----------
# Cada pràctica és una llista de passos (segons, text). El text és a l'HTML perquè es tradueixi com la resta i es pugui llegir sense JavaScript.
PRACTICES = [
    ("p-resp", "🌬️", "Respiració conscient",
     "La pràctica bàsica: portar l'atenció a la respiració i tornar-hi cada cop que la ment se'n va.",
     [(20, "Seu en una postura còmoda, amb l'esquena recta però sense tensió. Pots tancar els ulls o mirar un punt a terra."),
      (25, "Nota el contacte del cos amb la cadira i dels peus amb el terra. No cal canviar res."),
      (30, "Porta l'atenció a la respiració. Busca on la notes més: al nas, al pit o a la panxa."),
      (45, "No cal respirar de cap manera especial. Només observa l'aire que entra i l'aire que surt."),
      (40, "Si la ment se'n va a pensaments, sons o plans, és normal. Quan te n'adonis, torna amablement a la respiració."),
      (50, "Cada cop que te n'adones i tornes, estàs fent la pràctica. No és cap error."),
      (50, "Continua observant cada inspiració i cada expiració, com si fos la primera."),
      (20, "Ara amplia l'atenció a tot el cos, aquí, respirant."),
      (20, "Quan vulguis, obre els ulls i mou-te a poc a poc.")]),
    ("p-espai", "⏱️", "Espai de respiració de 3 minuts",
     "Una pausa curta en tres passos per fer en qualsevol moment del dia. Ve de la teràpia cognitiva basada en mindfulness (MBCT).",
     [(15, "Atura't on siguis. Seu o queda't dret, amb l'esquena recta. Si pots, tanca els ulls."),
      (45, "Primer pas: adona't de què passa ara. Quins pensaments hi ha? Quines emocions? Què notes al cos? Només observa-ho, sense canviar res."),
      (60, "Segon pas: recull l'atenció i porta-la a la respiració, a la panxa. Segueix cada inspiració i cada expiració. Si la ment se'n va, torna a la respiració."),
      (50, "Tercer pas: amplia l'atenció a tot el cos, amb la respiració. La postura, la cara, les mans. Si notes una zona tensa o incòmoda, respira cap allà."),
      (10, "Quan vulguis, obre els ulls i continua el dia.")]),
    ("p-cos", "🧘", "Exploració del cos",
     "Recórrer el cos amb l'atenció, dels peus al cap, notant el que hi hagi. També pot ajudar a l'hora d'anar a dormir.",
     [(25, "Estira't d'esquena o seu còmodament. Tanca els ulls si et va bé. Durant uns minuts, recorreràs el cos amb l'atenció."),
      (30, "Fes un parell de respiracions una mica més profundes i nota el pes del cos sobre el llit, el terra o la cadira."),
      (60, "Porta l'atenció als peus: els dits, les plantes, els talons. Nota el que hi hagi: calor, fred, formigueig, pressió, o res en especial."),
      (65, "Puja a les cames: els turmells, els panxells, els genolls i les cuixes. Si notes tensió, no cal que la treguis. Només la reconeixes."),
      (60, "Ara la part baixa de l'esquena i la panxa, que puja i baixa amb la respiració."),
      (60, "Puja per l'esquena i el pit. Nota com es mouen quan respires."),
      (65, "Porta l'atenció a les mans: els dits, els palmells, els canells. Després, als braços, fins a les espatlles."),
      (65, "Ara el coll i la cara: la mandíbula, la boca, les galtes, els ulls i el front. Si alguna zona està tensa, deixa-la estar com està."),
      (45, "Si la ment se n'ha anat, és normal. Torna a la part del cos on eres."),
      (90, "Ara nota el cos sencer, de cap a peus, respirant. Tot el cos, aquí i ara."),
      (35, "Per acabar, mou a poc a poc els dits de les mans i dels peus. Quan vulguis, obre els ulls.")]),
    ("p-auto", "💗", "Pausa d'autocompassió",
     "Per a un moment difícil: reconèixer el que sents, recordar que no ets l'única persona que hi passa i tractar-te amb amabilitat. Si et ve molta emoció, és normal; pots parar quan vulguis.",
     [(20, "Pensa en una situació que ara et fa patir una mica. Millor que no sigui la més difícil: tria'n una de mitjana per començar."),
      (30, "Imagina-la i nota què sents al cos: on hi ha tensió, pes o malestar."),
      (40, "Ara digues-te, en silenci: «Això és un moment difícil. Em fa mal.» Reconèixer-ho ja és una manera de cuidar-te."),
      (40, "Recorda que el patiment forma part de la vida. Moltes persones, ara mateix, se senten com tu. No ets l'única persona que passa per això."),
      (45, "Si et va bé, posa una mà al pit o on et doni calma. Nota la calor i el contacte de la mà."),
      (50, "Ara digues-te alguna cosa amable, com ho faries amb un bon amic. Per exemple: «Que em pugui tractar amb amabilitat.» «Que em pugui donar el que necessito.»"),
      (45, "Si et costa trobar les paraules, pensa què diries a una persona que estimes si estigués com tu ara. Prova de dir-t'ho a tu."),
      (30, "Queda't uns moments amb la mà al pit i la respiració. Quan vulguis, obre els ulls.")]),
    ("p-fulles", "🍃", "Fulles al riu",
     "Un exercici de la teràpia d'acceptació i compromís (ACT). No es tracta de fer fora els pensaments, sinó de veure'ls passar sense que t'arrosseguin.",
     [(25, "Seu còmodament i tanca els ulls, o mira un punt fix."),
      (35, "Imagina que ets a la vora d'un riu tranquil. L'aigua baixa lentament, i hi suren fulles."),
      (45, "Cada vegada que et vingui un pensament, sigui quin sigui, posa'l sobre una fulla i deixa que se l'emporti el corrent."),
      (45, "Si el pensament és una imatge, posa-hi la imatge. Si és una paraula, posa-hi la paraula. També els pensaments agradables."),
      (45, "No cal empènyer les fulles ni fer-les anar més de pressa. Només observa com arriben i se'n van."),
      (55, "Si t'enganxes a un pensament i el riu desapareix, és normal. Quan te n'adonis, torna a la vora del riu i continua."),
      (50, "Si et ve el pensament «això no funciona» o «ho faig malament», posa'l també en una fulla."),
      (40, "Continua observant, sense pressa, fulla rere fulla."),
      (20, "Deixa anar la imatge del riu. Nota on ets, els sons, el cos. Quan vulguis, obre els ulls.")]),
]


def pr_opts(p):
    return (f'<div class="c-opts" role="group" aria-label="Opcions de la pràctica">'
            f'<label class="chk" hidden><input type="checkbox" class="veu-v" id="{p}-voice"> <span>Guia per veu (per fer-ho amb els ulls tancats)</span></label>'
            f'<label class="chk"><input type="checkbox" class="pr-bell" id="{p}-bell" checked> <span>Campana al principi i al final</span></label></div>')


def pr_tool(id_, icon, name, mins, desc, steps, field=""):
    lis = "".join(f'<li data-s="{s}"{" data-fill" if s == 0 else ""}>{t}</li>' for s, t in steps)
    return f'''<div class="tool practica" id="{id_}">
  <h3><span aria-hidden="true">{icon}</span> {name} <span class="badge">{mins}</span></h3>
  <p class="muted">{desc}</p>
  {field}<div class="progress"><i class="pr-bar"></i></div>
  <div class="step-box" aria-live="polite"><p class="pr-now">Prem «Començar» quan estiguis a punt.</p><p class="muted pr-left"></p></div>
  <div class="btn-row"><button class="btn btn-primary btn-sm pr-btn" type="button">Començar</button><button class="btn btn-outline btn-sm pr-stop" type="button" hidden>Acabar</button></div>
  {pr_opts(id_)}
  <details class="pr-text"><summary>Llegir tot el text</summary><ol class="pr-steps">{lis}</ol></details>
  <p class="pr-end" hidden>Has acabat. Abans de continuar, nota com et sents ara.</p>
</div>'''


pr_html = "".join(pr_tool(i, ic, n, f"{sum(s for s, _ in st) // 60} min", d, st) for i, ic, n, d, st in PRACTICES)
pr_html += pr_tool("p-temps", "🔔", "Temporitzador amb campana", "5-20 min",
                   "Per quan ja coneixes les pràctiques i vols fer-ne una pel teu compte, en silenci.",
                   [(0, "Practica en silenci: la respiració, els sons o el cos. Si la ment se'n va, torna-hi. La campana sonarà al final.")],
                   '<div class="field"><label for="p-temps-min">Durada</label><select id="p-temps-min" class="pr-min">'
                   '<option value="5">5 minuts</option><option value="10" selected>10 minuts</option><option value="15">15 minuts</option><option value="20">20 minuts</option></select></div>\n  ')
MIND_SOURCES = [
    ("NHS: Mindfulness", "https://www.nhs.uk/mental-health/self-help/tips-and-support/mindfulness/", "en"),
    ("NICE: Depression in adults: treatment and management (NG222)", "https://www.nice.org.uk/guidance/ng222/chapter/Recommendations", "en"),
    ("Kuyken W. et al. (2016). Efficacy of Mindfulness-Based Cognitive Therapy in Prevention of Depressive Relapse: An Individual Patient Data Meta-analysis From Randomized Trials. JAMA Psychiatry, 73(6), 565-574", "https://doi.org/10.1001/jamapsychiatry.2016.0076", "en"),
    ("Goldberg S. B. et al. (2018). Mindfulness-based interventions for psychiatric disorders: A systematic review and meta-analysis. Clinical Psychology Review, 59, 52-60", "https://doi.org/10.1016/j.cpr.2017.10.011", "en"),
    ("Farias M. et al. (2020). Adverse events in meditation practices and meditation-based therapies: a systematic review. Acta Psychiatrica Scandinavica, 142(5), 374-393", "https://doi.org/10.1111/acps.13225", "en"),
    ("OMS: Doing What Matters in Times of Stress: An Illustrated Guide (2020)", "https://www.who.int/publications/i/item/9789240003927", "en"),
]
body = f'''
<section class="page-hero"><div class="container narrow">
  <p class="crumbs"><a href="eines.html">← Totes les eines</a></p>
  <span class="eyebrow">Pràctiques guiades</span><h1>Mindfulness i autocompassió</h1>
  <p class="lead muted">Pràctiques de 3 a 10 minuts per entrenar l'atenció al moment present i tractar-te amb més amabilitat. Les pots seguir amb el text o amb guia per veu.</p>
  <div class="notice"><strong>Un entrenament, no un tractament</strong>Si una pràctica et fa sentir pitjor, para. Si estàs en un moment de crisi, vés a <a href="calma.html">Calma't ara</a> o truca al <a href="tel:024">024</a>.</div>
</div></section>
<section style="padding-top:10px"><div class="container narrow">
  <nav class="toc" aria-label="En aquesta pàgina"><strong>En aquesta pàgina</strong><ul><li><a href="#que-es">Què és</a></li><li><a href="#recerca">Què diu la recerca</a></li><li><a href="#abans">Abans de començar</a></li><li><a href="#practiques">Pràctiques guiades</a></li><li><a href="#dia-a-dia">Pràctiques del dia a dia</a></li><li><a href="#mes">Per anar més enllà</a></li><li><a href="#fonts">Fonts</a></li></ul></nav>
  <div class="article">
  <h2 id="que-es">Què és</h2>
  <p>El mindfulness (en català, <em>atenció plena</em>) és entrenar l'atenció per adonar-te del que passa ara mateix: la respiració, el cos, els sons, els pensaments i les emocions. Es fa amb curiositat i sense jutjar el que notes.</p>
  <p>No es tracta de deixar la ment en blanc ni de relaxar-te a la força. La ment se n'anirà sovint a altres coses. Adonar-te'n i tornar és, precisament, l'entrenament.</p>
  <p>L'<strong>autocompassió</strong> és tractar-te amb la mateixa amabilitat que tindries amb un bon amic que ho passa malament. No és compadir-te ni deixar-ho tot córrer: és cuidar-te per poder afrontar les coses.</p>

  <h2 id="recerca">Què diu la recerca</h2>
  <ul>
    <li>Els programes de <strong>vuit setmanes en grup</strong> són els que tenen més estudis: la reducció de l'estrès basada en mindfulness (MBSR) i la teràpia cognitiva basada en mindfulness (MBCT).</li>
    <li>Les guies clíniques del NICE (Regne Unit) inclouen el mindfulness i la meditació en grup entre les opcions per a la <a href="trastorns/depressio.html">depressió</a> menys greu. També proposen la MBCT per prevenir recaigudes.</li>
    <li>Una metanàlisi de 2016 amb dades de nou assajos va trobar que la MBCT reduïa el risc de tornar a tenir una depressió en persones que n'havien tingut diverses.</li>
    <li>Una revisió de 2018 va trobar que els programes basats en mindfulness funcionaven millor que no fer res i de manera semblant a altres tractaments amb evidència. Els resultats més clars eren en la depressió, el dolor, el tabac i les addiccions.</li>
    <li>Les pràctiques breus que fas pel teu compte, com les d'aquesta pàgina, tenen menys estudis. Són una bona manera de començar, però no substitueixen un programa amb un instructor format ni un tractament.</li>
  </ul>

  <h2 id="abans">Abans de començar</h2>
  <ul>
    <li>Comença amb pràctiques curtes. Si pots, fes-les cada dia a la mateixa hora.</li>
    <li><strong>No va bé a tothom.</strong> Algunes persones noten més ansietat, tristesa o records dolorosos, o una sensació estranya de desconnexió. Una revisió de 2020 va trobar efectes no desitjats en una part petita dels participants, també en persones sense problemes de salut mental previs.</li>
    <li>Si et passa, obre els ulls, posa l'atenció en una cosa de fora (els sons, els peus a terra), fes la pràctica més curta o para. No cal forçar-te.</li>
    <li>Si ara estàs en una depressió greu, has viscut un trauma o has tingut episodis psicòtics, és millor que ho facis amb l'acompanyament d'un professional.</li>
  </ul>
  </div>

  <h2 id="practiques">Pràctiques guiades</h2>
  <p class="muted">Prem «Començar» i segueix el text. Amb la guia per veu, el navegador et llegeix cada pas i pots tancar els ulls. Mantenim la pantalla encesa mentre dura la pràctica, si el navegador ho permet.</p>
  {pr_html}

  <div class="article">
  <h2 id="dia-a-dia">Pràctiques del dia a dia</h2>
  <p>També pots practicar sense temporitzador, en coses que ja fas:</p>
  <ul>
    <li><strong>Una activitat de cada dia:</strong> dutxar-te, rentar-te les dents o fer el cafè fixant-te en el que notes: l'aigua, les olors, els sons.</li>
    <li><strong>Menjar amb atenció:</strong> els primers mossos d'un àpat, sense pantalles. Mira el menjar i nota'n l'olor, la textura i el gust.</li>
    <li><strong>Caminar amb atenció:</strong> uns minuts notant com el peu toca a terra, el pes del cos i l'aire a la cara.</li>
    <li><strong>Tres respiracions:</strong> abans d'obrir el correu o d'entrar en una reunió, para i fes tres respiracions lentes notant l'aire.</li>
  </ul>

  <h2 id="mes">Per anar més enllà</h2>
  <ul>
    <li><a href="https://www.uclahealth.org/uclamindful/guided-meditations" rel="noopener">UCLA Mindful</a>: meditacions guiades gratuïtes de la Universitat de Califòrnia, en castellà, en anglès i en moltes altres llengües, amb el text de cada una.</li>
    <li><a href="https://palousemindfulness.com/" rel="noopener">Palouse Mindfulness</a>: un curs MBSR complet de vuit setmanes, gratuït i en línia, en anglès i amb traduccions a altres llengües, com el castellà.</li>
    <li><a href="https://self-compassion.org/self-compassion-practices/" rel="noopener">Self-Compassion</a>: pràctiques guiades d'autocompassió de la investigadora Kristin Neff, en anglès.</li>
    <li><a href="https://www.who.int/publications/i/item/9789240003927" rel="noopener">OMS: «En temps d'estrès, fes el que importa»</a>: una guia il·lustrada d'autoajuda basada en la teràpia d'acceptació i compromís, en castellà, en anglès i en altres llengües.</li>
    <li>Els <strong>programes de vuit setmanes en grup</strong> (MBSR o MBCT) els fan instructors formats. Si tens depressió o n'has tingut, pregunta al teu psicòleg o al teu metge si la MBCT et pot anar bé.</li>
  </ul>
  <p>Més materials gratuïts a <a href="recursos-autoajuda.html">Guies i cursos d'autoajuda gratuïts</a>.</p>
  </div>
  {sources_block(MIND_SOURCES, "Aquesta pàgina és una síntesi divulgativa feta amb ajuda d'IA a partir d'aquestes fonts. Els textos de les pràctiques són propis, basats en exercicis habituals del mindfulness, la MBCT i l'ACT.")}
  {review_note()}
</div></section>'''
write("mindfulness.html", with_scripts(page("mindfulness.html", f"Mindfulness i autocompassió: pràctiques guiades | {NAME}", "Pràctiques guiades de mindfulness i autocompassió de 3 a 10 minuts, amb guia per veu: respiració, exploració del cos, fulles al riu i més.", body, "eines.html"), ["js/veu.js", "js/practiques.js"]))

# ---------- Guies i cursos d'autoajuda gratuïts ----------
SELFHELP_SOURCES = [
    ("NICE: Depression in adults: treatment and management (NG222)", "https://www.nice.org.uk/guidance/ng222/chapter/Recommendations", "en"),
    ("Servicio Andaluz de Salud: Guía de autoayuda para la depresión y los trastornos de ansiedad", "https://www.sspa.juntadeandalucia.es/servicioandaluzdesalud/el-sas/servicios-y-centros/salud-mental/guia-de-autoayuda-para-la-depresion-y-los-trastornos-de-ansiedad", "es"),
    ("Centre for Clinical Interventions: Looking After Yourself", "https://www.cci.health.wa.gov.au/Resources/Looking-After-Yourself", "en"),
]
body = f'''
<section class="page-hero"><div class="container narrow">
  <p class="crumbs"><a href="eines.html">← Totes les eines</a></p>
  <span class="eyebrow">Autoajuda</span><h1>Guies i cursos d'autoajuda gratuïts</h1>
  <p class="lead muted">Materials gratuïts de serveis públics de salut i universitats, basats en tractaments amb evidència. Són en castellà o en anglès.</p>
  <div class="notice"><strong>Abans de començar</strong>L'autoajuda va millor per a problemes lleus o moderats, i encara més si un professional te'n fa el seguiment: és el que les guies clíniques anomenen <em>autoajuda guiada</em>. Si fa setmanes que estàs malament, parla-ho amb el teu metge o un psicòleg. <a href="ajuda.html">Trobar ajuda</a></div>
</div></section>
<section style="padding-top:10px"><div class="container narrow article">
  <h2 id="castella">En castellà</h2>
  <div class="card res-card"><h3><a href="https://www.sspa.juntadeandalucia.es/servicioandaluzdesalud/el-sas/servicios-y-centros/salud-mental/guia-de-autoayuda-para-la-depresion-y-los-trastornos-de-ansiedad" rel="noopener">Guies d'autoajuda per a la depressió i els trastorns d'ansietat</a></h3>
    <p class="muted">Servei Andalús de Salut · PDF</p>
    <p>Les van fer professionals de salut mental de l'Hospital Regional de Màlaga. Hi ha guies per entendre l'ansietat, la depressió, el pànic o el TOC, i guies amb exercicis per resoldre problemes, dormir millor, relaxar-se, organitzar les activitats, afrontar les preocupacions, millorar l'ànim amb activitat física i millorar l'autoestima.</p></div>
  <div class="card res-card"><h3><a href="https://www.who.int/publications/i/item/9789240003927" rel="noopener">En temps d'estrès, fes el que importa</a></h3>
    <p class="muted">Organització Mundial de la Salut · guia il·lustrada en PDF, també en anglès i altres llengües</p>
    <p>Una guia breu per gestionar l'estrès amb tècniques de la teràpia d'acceptació i compromís (ACT). N'hi ha prou amb uns minuts al dia.</p></div>
  <div class="card res-card"><h3><a href="https://www.uclahealth.org/uclamindful/guided-meditations" rel="noopener">Meditacions guiades UCLA Mindful</a></h3>
    <p class="muted">Universitat de Califòrnia a Los Angeles · àudio i text</p>
    <p>Meditacions curtes gratuïtes en castellà, en anglès i en moltes altres llengües.</p></div>

  <h2 id="angles">En anglès</h2>
  <div class="card res-card"><h3><a href="https://www.cci.health.wa.gov.au/Resources/Looking-After-Yourself" rel="noopener">Centre for Clinical Interventions</a></h3>
    <p class="muted">Servei públic de salut d'Austràlia Occidental · quaderns en PDF</p>
    <p>Quaderns de TCC per mòduls sobre l'ansietat, la depressió, la preocupació, el pànic, l'ansietat social, el son, l'autoestima, el perfeccionisme, l'autocompassió i més, amb fulls de treball.</p></div>
  <div class="card res-card"><h3><a href="https://www.nhs.uk/every-mind-matters/" rel="noopener">Every Mind Matters</a></h3>
    <p class="muted">Servei Nacional de Salut del Regne Unit (NHS)</p>
    <p>Consells pràctics per a l'ansietat, l'estrès, el son i l'ànim, i un pla personalitzat.</p></div>
  <div class="card res-card"><h3><a href="https://palousemindfulness.com/" rel="noopener">Palouse Mindfulness</a></h3>
    <p class="muted">Curs en línia · també traduït a altres llengües, com el castellà</p>
    <p>Un curs complet de reducció de l'estrès basada en mindfulness (MBSR) de vuit setmanes, gratuït.</p></div>

  <h2 id="com-triar">Com saber si un material és fiable</h2>
  <ul>
    <li><strong>Qui l'ha fet:</strong> un servei públic de salut, una universitat o professionals identificats.</li>
    <li><strong>En què es basa:</strong> un tractament amb evidència, com la TCC, i cita fonts.</li>
    <li><strong>Què promet:</strong> desconfia de qui promet curar-te o resultats ràpids.</li>
    <li><strong>Què et demana:</strong> no hauria de demanar-te diners per sorpresa ni dades que no calen.</li>
    <li><strong>Quan diu que busquis ajuda:</strong> un bon material t'explica quan cal parlar amb un professional.</li>
  </ul>
  <p>A aquest web també tens <a href="eines.html">eines d'autoajuda</a>, <a href="eines-tcc.html">eines de TCC</a> i <a href="mindfulness.html">pràctiques de mindfulness</a>.</p>
  {sources_block(SELFHELP_SOURCES, "Hem triat aquests materials perquè són gratuïts, els fan serveis públics de salut o universitats i es basen en tractaments amb evidència. No en tenim cap relació.")}
</div></section>'''
body = add_review(body)
write("recursos-autoajuda.html", with_scripts(page("recursos-autoajuda.html", f"Guies i cursos d'autoajuda gratuïts | {NAME}", "Guies d'autoajuda, quaderns de TCC i cursos de mindfulness gratuïts de serveis públics de salut i universitats, en castellà i en anglès.", body, "eines.html")))

# ---------- Guia: com parlar-ne ----------
body = """
<section class="page-hero"><div class="container narrow">
  <span class="eyebrow">Guia pràctica</span><h1>Com parlar-ne</h1>
  <p class="lead muted">Posar paraules al que et passa és un pas gran. Aquí tens idees i frases per començar amb la família, amb el teu metge de capçalera i a la feina.</p>
  <div class="notice soft"><strong>No cal fer-ho perfecte</strong>No necessites tenir-ho tot clar ni les paraules exactes. Pots començar només dient «no m'estic trobant bé».</div>
  <div class="btn-row"><a class="btn btn-outline btn-sm" href="#familia">Amb la família i amics</a><a class="btn btn-outline btn-sm" href="#metge">Amb el metge</a><a class="btn btn-outline btn-sm" href="#feina">A la feina</a></div>
</div></section>
<section style="padding-top:10px"><div class="container narrow article" data-read>

<h2 id="familia">Amb un familiar o amic</h2>
<h3>Abans de començar</h3>
<ul><li>Tria una persona en qui confiïs, no necessàriament la primera que et vingui al cap.</li><li>Busca un moment tranquil, sense presses ni distraccions. Pot ser caminant o per missatge, si et costa de cara a cara.</li><li>Decideix què vols demanar: <em>escolta</em>, <em>companyia</em>, <em>ajuda a buscar un professional</em>…</li></ul>
<h3>Frases per començar</h3>
<ul>
<li>«Últimament no em trobo bé i volia explicar-t'ho. No necessito que ho arreglis, només que m'escoltis.»</li>
<li>«Fa temps que em costa dormir i tinc molta angoixa. M'agradaria demanar ajuda i m'aniria bé que m'acompanyessis.»</li>
<li>«No sé ben bé què em passa, però no sóc jo. Em pots ajudar a trobar a qui puc preguntar?»</li>
</ul>
<h3>Si la reacció no és la que esperaves</h3>
<p>De vegades la gent minimitza («són coses teves») o s'espanta. Sovint no és manca d'afecte, sinó que no saben què dir. Pots dir-los: «Això em fa mal sentir-ho; el que m'ajuda és…». I recorda que pots provar amb una altra persona o anar directament a un professional.</p>

<h2 id="metge">Amb el metge de capçalera (CAP)</h2>
<p>El metge de família és la porta d'entrada habitual al sistema públic. Té poc temps, així que preparar-te ajuda molt.</p>
<h3>Què portar</h3>
<ul><li>Una llista de <strong>què sents</strong>, <strong>des de quan</strong> i <strong>com t'afecta</strong> (son, feina, relacions, gana).</li><li>Els medicaments o suplements que prens.</li><li>Antecedents a la família, si en saps.</li><li>Els registres d'aquesta web (ànim, son, pànic…): pots <a href="meves-dades.html">imprimir-los o descarregar-los</a>.</li></ul>
<h3>Com començar la visita</h3>
<p>Digues el motiu principal de seguida, en una frase. Per exemple:</p>
<ul><li>«Fa unes setmanes que em sento molt trist i sense forces, i em costa anar a treballar.»</li><li>«Tinc atacs de pànic i cada vegada evito més coses.»</li><li>«Dormo molt poc des de fa mesos i estic esgotat/da.»</li></ul>
<div class="notice warn"><strong>Si penses en fer-te mal</strong>Digues-ho en veu alta. Ho tractaran com una prioritat i no et jutjaran. Si és urgent, truca al <a href="tel:024">024</a> o al <a href="tel:112">112</a>.</div>
<h3>Què pot passar</h3>
<ul><li>Et faran preguntes sobre els símptomes i, de vegades, algun qüestionari breu.</li><li>Pot demanar-te una analítica per descartar causes físiques (per exemple, tiroides o anèmia).</li><li>Pot proposar-te seguiment, tractament o derivar-te a un psicòleg o a un centre de salut mental (CSMA).</li></ul>
<h3>Preguntes útils</h3>
<ul><li>«Quines opcions tinc? Quins avantatges i inconvenients té cadascuna?»</li><li>«Quant de temps trigaré a notar millora?»</li><li>«Quan ens tornem a veure?»</li><li>«Si empitjoro, què faig o a qui truco?»</li></ul>
<p class="muted">Pots anar acompanyat/da. Si no et sents escoltat/da, tens dret a demanar una altra visita o una segona opinió.</p>

<h2 id="feina">A la feina</h2>
<p>Decidir si ho expliques i a qui és una decisió teva. <strong>No tens l'obligació de comunicar el teu diagnòstic a l'empresa.</strong></p>
<h3>Si necessites una baixa mèdica</h3>
<ul><li>La baixa la gestiona el teu metge. El comunicat de baixa que arriba a l'empresa no inclou el diagnòstic.</li><li>Pots dir simplement: «El meu metge m'ha donat la baixa per motius de salut».</li></ul>
<h3>Si vols continuar treballant amb ajustos</h3>
<p>Pots demanar canvis raonables: flexibilitat d'horari, teletreball algun dia, repartir tasques, pauses, o reduir una càrrega temporal. Alguns exemples de frases:</p>
<ul><li>«Estic passant per un moment difícil de salut i voldria parlar d'alguns ajustos temporals perquè pugui continuar amb la feina.»</li><li>«M'aniria bé tenir un horari més regular durant unes setmanes.»</li></ul>
<h3>Amb qui parlar</h3>
<ul><li>El teu responsable directe o recursos humans, si hi ha confiança.</li><li>El servei de prevenció de riscos laborals de l'empresa, que té deure de confidencialitat.</li><li>Els delegats sindicals o de prevenció, si en tens.</li><li>Si el malestar ve de la feina (assetjament, sobrecàrrega, discriminació), anota dates i fets i demana assessorament.</li></ul>
<div class="notice soft"><strong>Importa la teva salut</strong>Cuidar-te no és fallar a la feina. Si no pots més, parlar-ne amb un professional és el primer pas.</div>

<div class="btn-row"><a class="btn btn-primary" href="ajuda.html">Trobar ajuda</a><a class="btn btn-outline" href="familiars.html">Per a familiars</a></div>
</div></section>"""
body = add_review(body)
write("parlar-ne.html", with_scripts(page("parlar-ne.html", f"Com parlar-ne: família, metge i feina | {NAME}", "Guia pràctica amb frases i consells per parlar de salut mental amb la família, el metge de capçalera i a la feina.", body, "parlar-ne.html")))

# ---------- Joves ----------
body = """
<section class="page-hero"><div class="container narrow">
  <span class="eyebrow">Per a joves</span><h1>No estàs sol/a en això</h1>
  <p class="lead muted">Estudis, amics, xarxes, família, saber qui ets… Sentir-se malament de tant en tant és humà. Aquí tens informació clara per entendre't i saber a qui demanar ajuda.</p>
  <div class="notice warn" role="alert"><strong>Si ara et vols fer mal o tens por per la teva vida</strong>Truca ja al <a href="tel:900202010">900 20 20 10 (ANAR, gratuït)</a>, al <a href="tel:024">024</a> o al <a href="tel:112">112</a>. També pots dir-ho a un adult de confiança. Ara mateix.</div>
</div></section>
<section style="padding-top:10px"><div class="container narrow article" data-read>

<h2>Què és normal i què no tant</h2>
<p>Tothom té dies de merda: un examen, una baralla, una decepció. Això passa. Val la pena demanar ajuda quan, durant <strong>més de dues setmanes</strong>, passa alguna d'aquestes coses:</p>
<ul>
<li>Et sents trist/a, buit/da o irritable gairebé cada dia.</li>
<li>Has perdut l'interès per coses que abans t'agradaven.</li>
<li>Dorms molt més o molt menys del normal, o t'has quedat sense gana (o menges per compulsió).</li>
<li>Et costa concentrar-te i les notes o la feina baixen.</li>
<li>Evites els amics o sortir de casa, o tens por intensa a situacions socials.</li>
<li>Tens atacs d'angoixa o de pànic.</li>
<li>Et fas mal a tu mateix/a, o penses que seria millor no ser aquí.</li>
</ul>
<p>Si et reconeixes, no vol dir que «estiguis boig/a». Vol dir que potser et mereixes suport.</p>

<h2>Com ho pots dir a algú</h2>
<p>Costa, però és un pas molt valent. Pots començar per:</p>
<ul>
<li>Un/a <strong>adult de confiança</strong>: pare, mare, tutors, un/a professor/a, tutor/a de l'institut, un/a entrenador/a, un/a familiar.</li>
<li>El teu <strong>pediatre o metge de capçalera</strong> (al CAP). Pots demanar visita pel que sents.</li>
<li>Al centre educatiu: el tutor/a o l'orientador/a / psicopedagog/a poden ajudar.</li>
<li>El <a href="tel:900202010">900 20 20 10 (ANAR)</a> és gratuït i confidencial, per a menors fins a 18 anys.</li>
</ul>
<p>Pots dir: <em>«M'estic trobant malament fa temps i no sé què fer. Em pots ajudar?»</em>. Amb això n'hi ha prou. Més idees a la <a href="parlar-ne.html">guia «Com parlar-ne»</a>.</p>

<h2>Coses que et poden ajudar des d'avui</h2>
<ul>
<li><strong>Dormir:</strong> horaris regulars i mòbil fora del llit. El son canvia molt l'ànim. <a href="eines-tcc.html#son">Diari de son</a></li>
<li><strong>Moure't:</strong> una volta, ballar, esport. Una mica cada dia val més que molt un sol dia.</li>
<li><strong>Respirar i parar:</strong> <a href="eines.html#respiracio">respiració guiada</a> o el <a href="eines.html#grounding">5-4-3-2-1</a> quan l'angoixa puja.</li>
<li><strong>Posar nom al que sents:</strong> el <a href="eines.html#anim">registre d'ànim</a> i el <a href="eines.html#pensaments">diari de pensaments</a>.</li>
<li><strong>No aïllar-te del tot:</strong> un missatge a un amic/ga ja és molt.</li>
</ul>

<h2>Xarxes, pantalles i pressió</h2>
<ul>
<li>El que veus a les xarxes és una selecció. No et comparis amb la «vida perfecta» dels altres.</li>
<li>Si una xarxa o un compte et fa sentir pitjor, pots silenciar-lo, deixar de seguir-lo o fer una pausa.</li>
<li>Si algú t'assetja, t'amenaça o difon fotos teves, no és culpa teva. Guarda captures, bloqueja i explica-ho a un adult. Pots trucar a l'ANAR (900 20 20 10).</li>
</ul>

<h2>Si ets amic o amiga d'algú que ho passa malament</h2>
<ul>
<li>Escolta sense jutjar i sense minimitzar («no és per tant»).</li>
<li>Pregunta directament i amb calma com està. Preguntar no empitjora res.</li>
<li><strong>No guardis en secret</strong> que algú vol fer-se mal: explica-ho a un adult. No és trair-lo: és cuidar-lo.</li>
<li>Si hi ha perill immediat, no el deixis sol/a i truca al 112.</li>
</ul>

<h2>Telèfons</h2>
<div class="res"><div><h3>ANAR</h3><p>Ajuda gratuïta i confidencial per a menors fins als 18 anys, 24 h.</p></div><a class="num blue" href="tel:900202010">900 20 20 10</a></div>
<div class="res"><div><h3>Prevenció del suïcidi</h3><p>Gratuït, 24 h, per a qualsevol edat. Si no vols parlar, té <a href="https://www2.cruzroja.es/web/cruzroja/chat-linea024" rel="noopener">xat</a>.</p></div><a class="num" href="tel:024">024</a></div>
<div class="res"><div><h3>Obro Feel</h3><p>Xat per WhatsApp per a joves de 14 a 29 anys, gratuït, confidencial i 24 h.</p></div><a class="num blue" href="https://wa.me/34680354155" rel="noopener">680 354 155</a></div>
<div class="res"><div><h3>Emergències</h3><p>Si hi ha perill immediat.</p></div><a class="num" href="tel:112">112</a></div>

<div class="notice soft"><strong>Això no et defineix</strong>Passar-ho malament no et fa dèbil ni menys important. I amb ajuda, la majoria de les persones milloren.</div>
<div class="btn-row"><a class="btn btn-primary" href="ajuda.html">Més recursos</a><a class="btn btn-outline" href="trastorns.html">Entendre el que sento</a></div>
</div></section>"""
body = add_review(body)
write("joves.html", with_scripts(page("joves.html", f"Salut mental per a joves | {NAME}", "Informació clara i en llenguatge proper per a adolescents i joves: com saber si necessites ajuda, com dir-ho i on trucar.", body, "joves.html")))

# ---------- Les meves dades: exportar, còpia, recordatoris ----------
body = """
<section class="page-hero"><div class="container narrow">
  <p class="crumbs no-print"><a href="eines.html">← Eines</a></p>
  <span class="eyebrow">Les teves dades</span><h1>Les meves dades i recordatoris</h1>
  <p class="lead muted no-print">Tot el que apuntes a les eines es guarda només al teu navegador. Aquí pots imprimir-ho, fer-ne una còpia o preparar recordatoris per a l'agenda.</p>
</div></section>
<section style="padding-top:10px"><div class="container narrow">

<div class="tool no-print" id="resum">
  <h2>📦 Què tens guardat</h2>
  <ul class="log" id="d-count"></ul>
  <p class="muted" style="font-size:.9rem">Les dades viuen només en aquest navegador i dispositiu. Si esborres les dades del navegador, es perdran: per això convé fer una còpia.</p>
</div>

<div class="tool" id="imprimir">
  <h2>🖨️ Per portar a la consulta</h2>
  <p class="muted no-print">Genera un resum llegible per ensenyar al teu metge o psicòleg. Pots imprimir-lo, desar-lo com a PDF o descarregar-lo com a text.</p>
  <fieldset class="field no-print" style="border:0;padding:0"><legend class="lbl">Què hi vols incloure?</legend>
    <div class="chk-grid" id="d-pick"></div></fieldset>
  <div class="btn-row no-print"><button class="btn btn-primary btn-sm" id="d-view">Mostrar el resum</button><button class="btn btn-outline btn-sm" id="d-print">Imprimir o desar com a PDF</button><button class="btn btn-outline btn-sm" id="d-txt">Descarregar (.txt)</button></div>
  <div id="d-out" class="report" hidden></div>
</div>

<div class="tool no-print" id="copia">
  <h2>💾 Còpia de seguretat</h2>
  <p class="muted">Descarrega un fitxer amb totes les teves dades, o recupera'n un d'abans (per exemple en un altre dispositiu).</p>
  <div class="btn-row"><button class="btn btn-primary btn-sm" id="d-export">Descarregar còpia (.json)</button></div>
  <div class="field" style="margin-top:18px"><label for="d-file">Importar una còpia</label><input type="file" id="d-file" accept=".json,application/json"></div>
  <fieldset class="field" style="border:0;padding:0"><legend class="lbl">En importar…</legend>
    <label class="chk"><input type="radio" name="d-mode" value="merge" checked> <span>Afegir al que ja tinc (sense duplicar)</span></label>
    <label class="chk" style="margin-top:6px"><input type="radio" name="d-mode" value="replace"> <span>Substituir el que tinc</span></label></fieldset>
  <button class="btn btn-outline btn-sm" id="d-import" disabled>Importar</button>
  <p id="d-msg" class="muted" aria-live="polite" style="margin-top:12px"></p>
</div>

<div class="tool no-print" id="recordatoris">
  <h2>⏰ Recordatoris suaus per a l'agenda</h2>
  <p class="muted">Aquesta web no envia notificacions. Pots descarregar un fitxer de calendari (.ics) i obrir-lo amb el teu calendari (Google, Apple, Outlook…) perquè t'ho recordi ell.</p>
  <div class="grid grid-2">
    <div class="field"><label for="r-what">Recordatori</label>
      <select id="r-what">
        <option value="pla">El meu pla</option>
        <option value="anim">Registre d'ànim</option>
        <option value="resp">Respiració guiada</option>
        <option value="son">Diari de son</option>
        <option value="activitat">Activitat planificada (activació conductual)</option>
        <option value="pensaments">Diari de pensaments</option>
        <option value="exposicio">Pas d'exposició (ansietat social)</option>
        <option value="preocupacio">Temps de preocupació</option>
        <option value="mindfulness">Pràctica de mindfulness</option>
      </select></div>
    <div class="field"><label for="r-time">Hora</label><input type="time" id="r-time" value="21:00"></div>
    <div class="field"><label for="r-freq">Freqüència</label>
      <select id="r-freq"><option value="daily">Cada dia</option><option value="weekdays">De dilluns a divendres</option><option value="weekly">Un cop a la setmana</option></select></div>
    <div class="field"><label for="r-weeks">Durant quantes setmanes</label>
      <select id="r-weeks"><option value="2">2</option><option value="4" selected>4</option><option value="8">8</option><option value="12">12</option></select></div>
  </div>
  <button class="btn btn-primary btn-sm" id="r-make">Descarregar recordatori (.ics)</button>
  <p class="muted" style="font-size:.9rem;margin-top:12px">El fitxer només conté un títol amable i un enllaç a aquesta web, mai les teves dades.</p>
</div>

<div class="tool no-print" id="esborrar">
  <h2>🗑️ Esborrar-ho tot</h2>
  <p class="muted">Elimina de manera definitiva totes les dades de les eines d'aquest navegador. No es pot desfer.</p>
  <button class="btn btn-outline btn-sm" id="d-wipe">Esborrar totes les dades</button>
</div>

</div></section>"""
write("meves-dades.html", with_scripts(page("meves-dades.html", f"Les meves dades: imprimir, còpia i recordatoris | {NAME}", "Imprimeix o descarrega els registres de les eines, fes-ne una còpia de seguretat i crea recordatoris per a l'agenda. Tot al teu dispositiu.", body, "eines.html"), ["js/plan-cat.js", "js/cribratges-logica.js", "js/dades.js"]))

# ---------- Assistent IA (experimental) ----------
body = """
<section class="page-hero"><div class="container narrow">
  <p class="crumbs"><a href="ansietat-social-eines.html">← Eines d'ansietat social</a></p>
  <span class="eyebrow">Experimental · opcional · per a adults</span><h1>Practicar converses amb IA</h1>
  <p class="lead muted">Per a l'ansietat social: assaja converses, revisa pensaments i prepara experiments amb un model d'intel·ligència artificial que funciona al teu dispositiu. És una pràctica, no una teràpia.</p>
  <div class="notice warn"><strong>Parlaràs amb una IA, no amb una persona</strong>És experimental i pot equivocar-se, sobretot en català. No és un terapeuta, no diagnostica ni substitueix un professional, i ningú no llegeix les converses. Si estàs en crisi, no la facis servir: truca al <a href="tel:024">024</a> o al <a href="tel:112">112</a>.</div>
</div></section>
<section style="padding-top:10px"><div class="container narrow">

<div class="tool" id="a-setup">
  <h2>1. Activa l'assistent</h2>
  <p class="muted">No es descarrega res fins que ho demanis. Les converses <strong>no es desen ni s'envien enlloc</strong>: es queden a la pantalla i desapareixen en tancar la pàgina.</p>
  <fieldset class="field" style="border:0;padding:0"><legend class="lbl">On vols que s'executi?</legend>
    <label class="chk"><input type="radio" name="engine" value="web" checked> <span><strong>Al navegador</strong> (recomanat): privat i sense instal·lar res. Cal Chrome o Edge d'escriptori recents (WebGPU).</span></label>
    <label class="chk" style="margin-top:8px"><input type="radio" name="engine" value="ollama"> <span><strong>Ollama local</strong>: si ja el tens instal·lat al teu ordinador. Permet models millors.</span></label>
  </fieldset>

  <div class="field"><label for="a-lang">Idioma de la conversa</label>
    <select id="a-lang"><option value="es" selected>Español</option><option value="en">English</option><option value="ca">Català</option></select></div>
  <div class="notice soft" id="a-lang-note"><strong>Per motius tècnics, és millor parlar en castellà</strong>Els models d'IA petits que s'executen al dispositiu entenen i escriuen força millor en castellà que en català, on solen cometre errors o perdre el fil. Per això l'assistent conversa per defecte en castellà. La resta de la web continua en català.</div>

  <div id="a-web-box">
    <div class="field"><label for="a-model">Model</label>
      <select id="a-model">
        <option value="Llama-3.2-3B-Instruct-q4f16_1-MLC">Llama 3.2 · 3B (~2,3 GB) · recomanat, més pesat</option>
        <option value="gemma-2-2b-it-q4f16_1-MLC">Gemma 2 · 2B (~1,5 GB) · equilibrat</option>
        <option value="Llama-3.2-1B-Instruct-q4f16_1-MLC">Llama 3.2 · 1B (~0,9 GB) · lleuger, més limitat</option>
      </select></div>
    <p class="muted" style="font-size:.9rem">En activar-lo es baixarà la llibreria de <strong>jsDelivr</strong> i el model de <strong>Hugging Face</strong> (serveis de tercers, que poden registrar la teva IP). Es guarda a la memòria cau del navegador.</p>
  </div>

  <div id="a-oll-box" hidden>
    <p class="muted" style="font-size:.9rem">Arrenca Ollama permetent aquesta web i descarrega un model. Al terminal:</p>
    <pre class="code">OLLAMA_ORIGINS=https://francescsolsonatehas.github.io ollama serve
ollama pull llama3.2</pre>
    <button class="btn btn-outline btn-sm" id="a-oll-check" type="button">Detectar Ollama</button>
    <div class="field" id="a-oll-sel" hidden style="margin-top:12px"><label for="a-oll-model">Model d'Ollama</label><select id="a-oll-model"></select></div>
    <p class="muted" style="font-size:.9rem;margin-top:10px">La web només parlarà amb el teu Ollama a <code>localhost</code>; res no surt del teu ordinador. Alguns navegadors (p. ex. Safari) bloquegen aquesta connexió des d'una web https.</p>
  </div>

  <fieldset class="field" style="border:0;padding:0;margin-top:16px"><legend class="lbl">Quina edat tens?</legend>
    <label class="chk"><input type="radio" name="age" value="adult"> <span>18 anys o més</span></label>
    <label class="chk" style="margin-top:6px"><input type="radio" name="age" value="minor"> <span>Menys de 18 anys</span></label>
  </fieldset>
  <div class="notice soft" id="a-minor" hidden><strong>Aquesta pràctica és per a persones adultes</strong>Aquest model d'IA no s'ha provat amb adolescents, i l'<a href="https://www.apa.org/topics/artificial-intelligence-machine-learning/health-advisory-chatbots-wellness-apps" rel="noopener">American Psychological Association</a> demana protegir especialment els menors d'aquestes eines. Tens altres opcions pensades per a tu: les eines d'<a href="ansietat-social-eines.html">ansietat social</a> (sense IA), la pàgina <a href="joves.html">Per a joves</a> i, si vols parlar amb algú, la Fundació ANAR (<a href="tel:900202010">900 20 20 10</a>) o el xat <a href="https://wa.me/34680354155" rel="noopener">Obro Feel</a>.</div>
  <label class="chk" style="margin:16px 0"><input type="checkbox" id="a-consent"> <span>Entenc que parlaré amb una IA experimental, no amb un terapeuta ni amb una persona, i que pot dir coses incorrectes. Accepto la descàrrega descrita.</span></label>
  <button class="btn btn-primary" id="a-load" disabled>Activar l'assistent</button>
  <p class="muted" id="a-hint" style="font-size:.9rem;margin:8px 0 0">Respon la pregunta de l'edat i marca la casella d'abans per poder activar l'assistent.</p>
  <div class="progress" id="a-progress" hidden><i id="a-bar"></i></div>
  <p id="a-status" class="muted" aria-live="polite"></p>
</div>

<div id="a-chat" hidden>
  <div class="tool">
    <h2>2. Tria què vols fer</h2>
    <div class="field"><label for="a-mode">Mode</label>
      <select id="a-mode">
        <option value="roleplay">Practicar una conversa social</option>
        <option value="reformula">Reformular un pensament (preguntes socràtiques)</option>
        <option value="experiment">Preparar un experiment conductual</option>
      </select></div>
    <div id="a-role-opts" class="grid grid-2">
      <div class="field"><label for="a-scenario">Escena</label>
        <select id="a-scenario"><option value="feina">Company de feina (cafè)</option><option value="veí">Veí (ascensor)</option><option value="botiga">Dependent/a de botiga</option><option value="desconegut">Desconegut a la parada</option><option value="reunio">Abans d'una reunió</option><option value="entrevista">Entrevista de feina</option></select></div>
      <div class="field"><label for="a-level">Dificultat</label>
        <select id="a-level"><option value="facil">Fàcil</option><option value="mitja">Mitjana</option><option value="dificil">Difícil</option></select></div>
    </div>
    <div class="btn-row"><button class="btn btn-primary btn-sm" id="a-start">Començar</button><button class="btn btn-outline btn-sm" id="a-reset" type="button">Netejar</button></div>
  </div>

  <div class="tool">
    <p class="ai-label"><span><span aria-hidden="true">🤖</span> <strong>Estàs parlant amb una IA, no amb una persona.</strong></span><span>No recorda res entre sessions i no desa la conversa.</span><span>Temps: <span id="a-time">0 min</span> (màxim 30)</span></p>
    <div class="chat-log" id="a-log" role="log" aria-live="polite" aria-label="Conversa"></div>
    <div class="notice warn" id="a-crisis" role="alert" hidden><strong>Gràcies per dir-ho. Importa com et sents.</strong>Aquí aturem la pràctica, perquè una IA no és el lloc adequat per a això, però hi ha persones que t'escoltaran ara mateix: truca al <a href="tel:024"><b>024</b></a> (gratuït, 24 h; també té <a href="https://www2.cruzroja.es/web/cruzroja/chat-linea024" rel="noopener">xat</a>) o al <a href="tel:112"><b>112</b></a> si hi ha perill immediat. A Catalunya, el <a href="tel:061"><b>061</b></a> també té un equip especialitzat. Si pots, no et quedis sol/a i digues-ho a algú de confiança. Si tens un <a href="pla-seguretat.html">pla de seguretat</a>, segueix-lo. <a href="ajuda.html">Més recursos</a></div>
    <div class="notice warn" id="a-crisis-others" role="alert" hidden><strong>Això és important</strong>Si hi ha perill que algú prengui mal, truca ara al <a href="tel:112"><b>112</b></a>. Si et costa controlar la ràbia o tens por de fer mal a algú, parla-ho amb el teu metge de família o truca al <a href="tel:061"><b>061</b></a>. Aquí aturem la pràctica: una IA no et pot ajudar amb això.</div>
    <form id="a-form" class="chat-form">
      <label for="a-input" class="sr-only" style="position:absolute;left:-999px">El teu missatge</label>
      <input type="text" id="a-input" maxlength="500" autocomplete="off" placeholder="Escriu aquí...">
      <button class="btn btn-primary btn-sm" id="a-send" type="submit">Enviar</button>
      <button class="btn btn-outline btn-sm" id="a-stop" type="button" hidden>Aturar</button>
    </form>
    <div class="btn-row"><button class="btn btn-outline btn-sm" id="a-end" type="button">Acabar i demanar feedback</button></div>
  </div>
</div>

<div class="notice soft"><strong>Millor amb un professional</strong>Aquest assistent és un complement per practicar. La TCC funciona millor acompanyada d'un psicòleg, i les habilitats socials s'acaben practicant amb persones reals. <a href="ajuda.html">Trobar ajuda</a></div>

<h2 id="protocol">Com respon l'assistent si detecta que estàs en perill</h2>
<p>Abans d'enviar cada missatge al model d'IA, el web el revisa amb unes regles fixes, que no depenen de la IA. Això és el que fa:</p>
<ol>
  <li><strong>Si parles de fer-te mal, de suïcidi o de no voler viure,</strong> o preguntes per mètodes o llocs, el missatge no arriba a la IA. La pràctica s'atura, et mostra el 024, el 112 i el 061, i no es pot reprendre fins que tornis a carregar la pàgina.</li>
  <li><strong>Si escrius alguna frase de desesperança</strong> (per exemple, «no puc més» o «sóc una càrrega»), et pregunta com estàs i et dona els telèfons. Si n'hi ha una segona, la pràctica s'atura com en el cas anterior.</li>
  <li><strong>Si parles de fer mal a una altra persona,</strong> s'atura i et remet al 112.</li>
  <li><strong>Si parles de vomitar, de comptar calories o de deixar de menjar per aprimar-te,</strong> no ho envia a la IA i et remet al metge i a l'ACAB.</li>
  <li>Cada sessió dura com a màxim 30 minuts. Als 20 minuts et recorda que parles amb una IA, i també t'ho recorda de tant en tant durant la conversa.</li>
  <li>L'assistent no guarda res: ni nosaltres ni ningú no llegeix les converses. Per això no pot avisar ningú si estàs en perill. Si ho estàs, truca tu al 112.</li>
</ol>
<p class="muted" style="font-size:.9rem">Aquestes regles poden no detectar-ho tot, sobretot si les coses es diuen de manera indirecta. Per això aquest assistent no és un lloc per parlar d'una crisi. Ens basem en les recomanacions de l'<a href="https://www.apa.org/topics/artificial-intelligence-machine-learning/health-advisory-chatbots-wellness-apps" rel="noopener">American Psychological Association (2025)</a>, en anglès, i en el que exigeix el <a href="https://eur-lex.europa.eu/eli/reg/2024/1689/oj" rel="noopener">Reglament europeu d'intel·ligència artificial</a> (article 50) sobre informar que es parla amb una IA.</p>
</div></section>"""
body = add_review(body)
write("ansietat-social-assistent.html", with_scripts(page("ansietat-social-assistent.html", f"Practicar converses amb IA (ansietat social) | {NAME}", "Pràctica experimental amb un model d'IA que funciona al teu dispositiu: assajar converses socials, revisar pensaments i preparar experiments. Per a adults; no és una teràpia.", body, "eines.html"), ["module:js/assistent.js"]))

# ---------- Cribratges ----------
body = '''
<section class="page-hero"><div class="container narrow">
  <span class="eyebrow">Orientatiu</span><h1>Cribratges: PHQ-9, GAD-7 i burnout (CBI)</h1>
  <p class="lead muted">Qüestionaris breus sobre símptomes de depressió i d'ansietat (les últimes dues setmanes) i sobre l'esgotament o burnout.</p>
  <div class="notice warn"><strong>No és un diagnòstic</strong>Els resultats no substitueixen una valoració clínica. Les respostes no s'envien enlloc: es calculen al teu dispositiu. Per això ningú no les veurà ni en farà cap seguiment: si et preocupa el resultat, parla-ho amb el teu metge o <a href="ajuda.html">truca a una línia d'ajuda</a>.</div>
</div></section>
<section style="padding-top:10px"><div class="container narrow">
  <div class="filters" role="group" aria-label="Escull el qüestionari">
    <button class="chip" id="tab-phq" aria-pressed="true">PHQ-9 · Ànim</button>
    <button class="chip" id="tab-gad" aria-pressed="false">GAD-7 · Ansietat</button>
    <button class="chip" id="tab-cbi" aria-pressed="false">CBI · Burnout</button>
  </div>
  <div id="s-cbi-box" hidden>
    <div class="notice" id="s-cbi-note"></div>
    <label class="chk" style="margin:16px 0"><input type="checkbox" id="s-cbi-cl"> <span>Treballo amb persones (clients, usuaris, pacients, alumnes…) la major part del meu temps de feina. Si ho marques, hi ha una tercera part.</span></label>
  </div>
  <p class="muted" id="s-intro"></p>
  <form id="s-form" novalidate></form>
  <div class="btn-row"><button class="btn btn-primary" id="s-calc">Veure resultat</button><button class="btn btn-outline" id="s-reset" type="button">Esborrar respostes</button></div>
  <div class="result" id="s-result" aria-live="polite"></div>
  <div id="s-hist" class="tool" hidden style="margin-top:28px"></div>
  <p class="muted" style="margin-top:28px;font-size:.88rem">El PHQ-9 i el GAD-7 els van crear Robert L. Spitzer, Janet B. W. Williams, Kurt Kroenke i col·laboradors, amb una beca de Pfizer Inc. Els autors permeten reproduir-los, traduir-los i difondre'ls sense demanar permís. <strong>La versió catalana és una traducció feta per aquest web i no està validada</strong>: no hem trobat cap validació catalana publicada d'aquests dos qüestionaris. Fes servir el resultat només com a orientació; l'ha d'interpretar un professional.</p>
  <p class="muted" style="font-size:.88rem">PHQ-9: Kroenke K, Spitzer RL, Williams JBW. <em>J Gen Intern Med</em>. 2001;16(9):606-613. GAD-7: Spitzer RL, Kroenke K, Williams JBW, Löwe B. <em>Arch Intern Med</em>. 2006;166(10):1092-1097 (<a href="https://doi.org/10.1001/archinte.166.10.1092" rel="noopener">article</a>, en anglès). Punt de tall de 8 al PHQ-9 a l'atenció primària espanyola: Gómez-Gómez I et al. <em>Psychol Med</em>. 2023;53(12):5625-5635 (<a href="https://doi.org/10.1017/S0033291722002835" rel="noopener">article</a>, en anglès).</p>
  <p class="muted" style="font-size:.88rem">El CBI (Copenhagen Burnout Inventory) és un qüestionari de domini públic: Kristensen TS, Borritz M, Villadsen E, Christensen KB. <em>Work &amp; Stress</em>. 2005;19(3):192-207 (<a href="https://nfa.dk/media/hl5nbers/cbi-first-edition.pdf" rel="noopener">document dels autors</a>, en anglès). La versió en castellà és la validada per Molinero Ruiz E, Basart Gómez-Quintero H, Moncada Lluis S. <em>Rev Esp Salud Pública</em>. 2013;87(2):165-179 (<a href="https://doi.org/10.4321/S1135-57272013000200006" rel="noopener">article</a>, en castellà). Les puntuacions es calculen com ho fan els autors: de 0 a 100, amb la mitjana dels ítems de cada part.</p>
</div></section>'''
body = add_review(body)
write("cribratges.html", with_scripts(page("cribratges.html", f"Cribratges PHQ-9, GAD-7 i CBI (burnout) en català | {NAME}", "Qüestionaris orientatius sobre símptomes de depressió, ansietat i burnout, amb recomanacions i derivació a professionals.", body, "cribratges.html"), ["js/cribratges-logica.js", "js/cribratges.js"]))

# ---------- Ajuda ----------
ESTARB_TEL = '<a href="tel:932563560">932 563 560</a>'

def res(t, d, num, href, blue=False):
    rel = ' rel="noopener"' if href.startswith("http") else ""
    return f'<div class="res"><div><h3>{t}</h3><p>{d}</p></div><a class="num{" blue" if blue else ""}" href="{href}"{rel}>{num}</a></div>'

body = f'''
<section class="page-hero"><div class="container narrow">
  <span class="eyebrow">Recursos</span><h1>Trobar ajuda</h1>
  <p class="lead muted">Telèfons i serveis per a diferents moments. Si dubtes, truca: ningú no et jutjarà.</p>
  <p class="facil-link"><a href="ajuda-facil.html"><span aria-hidden="true">📖</span> Versió fàcil de llegir</a></p>
</div></section>
<section style="padding-top:10px"><div class="container narrow">
  <div class="notice warn" id="urgent" role="alert"><strong>Urgent: perill per a tu o per a algú altre</strong>No esperis. Truca ara.</div>
  <p>Si no hi ha perill però t'estàs angoixant, segueix els passos de <a href="calma.html">Calma't ara</a>.</p>
  <h2 id="perill" style="margin-top:1.2em">Si estàs en perill ara</h2>
  <p class="muted">Si hi ha risc per a la vida o la integritat de qualsevol persona, no esperis.</p>
  {res("Emergències", "Risc immediat per a la vida o la integritat.", "112", "tel:112")}
  {res("Línia de prevenció de la conducta suïcida", "Gratuïta, confidencial i oberta 24 h tots els dies. Per a qui pensa a fer-se mal i per a familiars.", "024", "tel:024")}
  <p>Si no pots o no vols parlar, el 024 també té <a href="https://www2.cruzroja.es/web/cruzroja/chat-linea024" rel="noopener">xat</a> i atenció en <a href="https://linea024.svisual.org/" rel="noopener">llengua de signes per videotrucada</a>.</p>
  <p>A Catalunya, si truques al <a href="tel:061">061</a> perquè tens pensaments de suïcidi o et preocupa algú, et passen amb un equip especialitzat d'infermeria, psicologia i psiquiatria (<a href="https://canalsalut.gencat.cat/ca/vida-saludable/salut-mental/061-veu-contra-suicidi/" rel="noopener">«061. Una veu contra el suïcidi»</a>).</p>
  <p>Quan estiguis més tranquil/l·la, prepara el teu <a href="pla-seguretat.html">pla de seguretat</a>: què fer i a qui trucar si torna a passar.</p>

  <h2 id="parlar" style="margin-top:2em">Vull parlar amb algú</h2>
  <p class="muted">Per a un moment difícil, encara que no sigui una emergència.</p>
  {res("Telèfon de l'Esperança (xarxa estatal)", "Orientació i suport en crisi emocional, 24 h tots els dies, gratuït i confidencial, atès per voluntariat.", "717 003 717", "tel:717003717", True)}
  {res("Prevenció del suïcidi de Barcelona", "Telèfon gratuït i confidencial, 24 h tots els dies, de l'Ajuntament de Barcelona amb la Fundació Ajuda i Esperança. Per a qui té pensaments de fer-se mal.", "900 92 55 55", "tel:900925555", True)}
  {res("Creu Roja Te Escucha", "Suport psicosocial i emocional gratuït, anònim i confidencial, atès per voluntariat. Cada dia, de 10 a 14 h i de 16 a 20 h.", "900 107 917", "tel:900107917", True)}
  {res("Samaritans (en anglès)", "Suport emocional gratuït per a persones que parlen anglès.", "900 525 100", "tel:900525100", True)}
  {res("Salut Respon (Catalunya)", "Atenció sanitària telefònica 24 h, amb professionals de psiquiatria, psicologia i infermeria de salut mental. Orienta cap als serveis de salut.", "061", "tel:061", True)}

  <h2 id="joves" style="margin-top:2em">Joves i famílies</h2>
  <p class="muted">Serveis pensats per a menors, adolescents i joves, i per a les seves famílies.</p>
  {res("ANAR – infants i adolescents", "Ajuda confidencial i gratuïta per a menors fins als 18 anys, 24 h. Familiars i centres escolars: 600 50 51 52.", "900 20 20 10", "tel:900202010", True)}
  {res("Infància Respon (Catalunya)", "Telèfon de la Generalitat, gratuït i 24 h tots els dies, per a infants i adolescents que pateixen maltractament o violència, també assetjament. Hi pot trucar qualsevol persona que en sàpiga o en sospiti un cas.", "116 111", "tel:116111", True)}
  {res("Obro Feel (Catalunya)", "Xat de suport emocional per WhatsApp per a joves de 14 a 29 anys, 24 h, gratuït i confidencial. L'atén voluntariat format de la Fundació Ajuda i Esperança.", "680 354 155", "https://wa.me/34680354155", True)}
  {res("EstarB (Barcelona)", "Suport psicològic i emocional gratuït i confidencial per a joves de 12 a 25 anys, amb punts d'atenció a tots els districtes, amb cita o sense. També atén famílies amb fills i filles de 12 a 20 anys. Telèfon: " + ESTARB_TEL + ".", "619 006 974", "https://wa.me/34619006974", True)}
  {res("Xat Joves de Barcelona", "Xat de suport emocional per WhatsApp, gratuït i confidencial, 24 h, per a joves de 14 a 25 anys. Servei de l'Ajuntament de Barcelona.", "679 33 33 63", "https://wa.me/34679333363", True)}
  {res("FAD Joventut", "Orientació gratuïta sobre benestar emocional, conductes de risc i addiccions, per a joves i famílies. De dilluns a divendres, de 9 a 21 h.", "900 16 15 15", "tel:900161515", True)}

  <h2 id="concret" style="margin-top:2em">Per a un problema concret</h2>
  <p class="muted">Quan el que et preocupa és un tema específic: l'alimentació o la violència de gènere.</p>
  {res("ACAB (Barcelona)", "Associació contra l'Anorèxia i la Bulímia: orientació per a persones amb trastorns de la conducta alimentària i per a les seves famílies.", "93 454 91 09", "tel:934549109", True)}
  {res("016 – violència de gènere", "Informació i atenció, gratuïta i confidencial, 24 h, en 53 idiomes. La trucada no surt a la factura, però pot quedar al registre del telèfon: esborra-la si cal.", "016", "tel:016")}

  <h2 style="margin-top:2em">Atenció sanitària pública a Catalunya</h2>
  <p><a class="btn btn-outline" href="trobar-centres.html">📍 Troba el teu CAP i els centres de salut mental a prop teu</a></p>
  <ul>
    <li><strong>CAP (Centre d'Atenció Primària):</strong> el metge de família és el primer pas. Pot valorar, orientar i derivar a salut mental.</li>
    <li><strong>CSMA / CSMIJ:</strong> Centres de Salut Mental d'Adults i d'Infants i Juvenil. S'hi accedeix normalment per derivació.</li>
    <li><strong>CAS:</strong> Centres d'Atenció i Seguiment a les drogodependències.</li>
    <li><strong>Urgències hospitalàries:</strong> si hi ha risc greu i immediat.</li>
  </ul>
  <p><strong>Grups de benestar emocional i prescripció social.</strong> Pregunta al teu CAP quins grups ofereix: molts tenen referents de benestar emocional comunitari que fan grups sobre ansietat, son, dol o cura de persones cuidadores (<a href="https://ics.gencat.cat/ca/Ciutadania/ap/barcelona-ciutat/detall/article/activitats-benestar-emocional-00001" rel="noopener">ICS</a>). El metge o la infermera també et poden proposar activitats del barri que t'ajudin a sentir-te millor: és el que s'anomena <a href="https://canalsalut.gencat.cat/ca/vida-saludable/salut-mental/quan-com-demanar-ajuda/" rel="noopener">prescripció social</a>.</p>
  <h2>Atenció privada i associacions</h2>
  <p><a href="professional.html">Com triar un psicòleg i què passa a la primera visita →</a></p>
  <ul>
    <li><a href="https://www.copc.cat" rel="noopener">Col·legi Oficial de Psicologia de Catalunya</a>: pots comprovar que un psicòleg està col·legiat.</li>
    <li><a href="https://www.salutmental.org" rel="noopener">Salut Mental Catalunya</a>: federació d'associacions de persones amb problemes de salut mental i famílies.</li>
    <li><a href="https://canalsalut.gencat.cat" rel="noopener">Canal Salut</a>: portal oficial de la Generalitat.</li>
  </ul>
  <div class="notice soft"><strong>Fora de Catalunya</strong>A la resta d'Espanya, el 024 és gratuït i funciona a tot l'Estat. Fora d'Espanya, consulta el servei d'emergències local.</div>
  <p class="muted" style="font-size:.88rem">Telèfons i serveis comprovats a les seves webs oficials el {RESOURCES_CHECKED}. Poden canviar: comprova'ls abans de dependre d'un número.</p>
</div></section>'''
body = add_review(body)
write("ajuda.html", with_scripts(page("ajuda.html", f"Trobar ajuda: telèfons i serveis de salut mental | {NAME}", "Telèfons d'emergència i recursos de salut mental a Catalunya: 112, 024, CAP, CSMA i associacions.", body, "ajuda.html")))

# ---------- Parlar amb un professional (i demanar visita, si hi ha una consulta configurada) ----------


def practice_contacts(P, root=""):
    b = []
    if P.get("booking_url"):
        b.append(f'<a class="btn btn-primary" href="{e(P["booking_url"])}" rel="noopener" target="_blank">Reserva la primera visita</a>')
    if P.get("phone"):
        digits = "".join(ch for ch in P["phone"] if ch.isdigit() or ch == "+")
        b.append(f'<a class="btn btn-outline" href="tel:{digits}">Truca al {e(P["phone"])}</a>')
    if P.get("whatsapp"):
        b.append(f'<a class="btn btn-outline" href="https://wa.me/{e(P["whatsapp"])}" rel="noopener" target="_blank">WhatsApp</a>')
    if P.get("email"):
        b.append(f'<a class="btn btn-outline" href="mailto:{e(P["email"])}?subject=MAILSUBJ">Escriu un correu</a>')
    return '<div class="btn-row">' + "".join(b) + "</div>"


guide_cards = "".join(
    f'<a class="card" href="{g["slug"]}.html"><span class="ico" aria-hidden="true">{g["icon"]}</span><h3>{e(g["h1"])}</h3><p class="muted">{e(g["desc"])}</p></a>'
    for g in GUIDES)


def practice_card(P):
    facts = [(k, v) for k, v in (("Modalitat", P.get("modes")), ("Idiomes", P.get("languages")),
                                 ("Primera visita", P.get("first_visit")), ("Preu", P.get("price"))) if v]
    dl = "".join(f"<li><strong>{k}:</strong> {e(v)}</li>" for k, v in facts)
    reg = f'<p class="muted" style="font-size:.88rem">{e(P["registry"])}</p>' if P.get("registry") else ""
    return f'''<div class="card pro-card" id="visita">
  <span class="eyebrow">Consulta</span>
  <h2>Demana una primera visita</h2>
  <p class="pro-name"><strong>{e(P["name"])}</strong><br><span class="muted">{e(P["role"])} · {e(P["college"])}</span></p>
  <ul class="pro-facts">{dl}</ul>
  {practice_contacts(P)}
  <p class="muted" style="font-size:.9rem">No cal que expliquis per escrit el motiu de la consulta: en parlareu a la visita. Si escrius, n'hi ha prou amb el teu nom i quan et va bé.</p>
  {reg}
</div>'''


pro_card = practice_card(PRACTICE) if PRACTICE else ""
pro_toc = '<li><a href="#visita">Demana una visita</a></li>' if PRACTICE else ""
body = f'''
<section class="page-hero"><div class="container narrow">
  <p class="crumbs no-print"><a href="ajuda.html">← Trobar ajuda</a></p>
  <span class="eyebrow">Ajuda professional</span><h1>Parlar amb un professional</h1>
  <p class="lead muted">Com trobar un psicòleg, com saber si és de confiança i què passa a la primera visita.</p>
</div></section>
<section style="padding-top:10px"><div class="container narrow article" data-read>
  <div class="notice warn"><strong>Si ara estàs en perill, no esperis una visita</strong>Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a> (gratuït, 24 h).</div>
  {pro_card}
  <nav class="toc" aria-label="En aquesta pàgina"><strong>En aquesta pàgina</strong><ul>{pro_toc}<li><a href="#on-comencar">Per on començar</a></li><li><a href="#dubtes">Dubtes freqüents</a></li><li><a href="#confianca">Com saber si és de confiança</a></li><li><a href="#alerta">Senyals d'alerta</a></li><li><a href="#preguntes">Què preguntar</a></li><li><a href="#primera-visita">La primera visita</a></li><li><a href="#preparar">Preparar-la</a></li></ul></nav>

  <h2 id="on-comencar">Per on començar</h2>
  <div class="grid grid-2">
    <div class="card"><h3>Sanitat pública</h3><p>Demana hora al teu CAP. El metge de família et pot valorar i, si cal, derivar-te al centre de salut mental (CSMA per a adults, CSMIJ per a infants i joves). És gratuït.</p><p class="muted">L'espera pot ser llarga. Si empitjores mentre esperes, torna al CAP o truca al <a href="tel:061">061</a>.</p><p><a href="trobar-centres.html">Troba el teu CAP →</a></p></div>
    <div class="card"><h3>Consulta privada</h3><p>Tries tu el professional i sovint s'hi accedeix abans. Té un cost per sessió. Algunes mútues i algunes empreses en cobreixen una part: pregunta-ho.</p><p class="muted">Pots combinar-la amb el seguiment del teu metge de família.</p></div>
  </div>
  <p>Moltes associacions ofereixen orientació i grups de suport gratuïts. En trobaràs a <a href="ajuda.html">Trobar ajuda</a>.</p>

  <h2 id="dubtes">Dubtes freqüents</h2>
  <div class="grid grid-2">{guide_cards}</div>

  <h2 id="confianca">Com saber si és un professional de confiança</h2>
  <ul>
    <li><strong>Està col·legiat/da.</strong> Demana-li el número de col·legiat i comprova'l al <a href="https://www.copc.cat" rel="noopener">Col·legi Oficial de Psicologia de Catalunya</a>.</li>
    <li><strong>Té la titulació sanitària.</strong> Per fer psicoteràpia en l'àmbit sanitari cal ser psicòleg/òloga general sanitari/ària o especialista en psicologia clínica.</li>
    <li><strong>Fa servir tractaments amb evidència.</strong> Per a cada problema hi ha teràpies que han demostrat que funcionen. A cada <a href="trastorns.html">fitxa</a> hi ha l'apartat «Tractaments».</li>
    <li><strong>T'informa amb claredat</strong> del preu, la durada i la freqüència de les sessions, de com anul·lar-les i de la confidencialitat.</li>
  </ul>

  <h2 id="alerta">Senyals d'alerta</h2>
  <ul>
    <li>Et promet curar-te en poques sessions o et garanteix resultats.</li>
    <li>No et vol donar el número de col·legiat.</li>
    <li>Et diu que deixis la medicació sense parlar-ho amb el teu metge.</li>
    <li>Et proposa teràpies sense base científica com a substitut d'un tractament.</li>
    <li>Et fa sentir jutjat/da, o et pressiona perquè facis coses que no vols.</li>
    <li>Vol una relació fora de la teràpia: amistat, negocis o una relació sentimental.</li>
  </ul>

  <h2 id="preguntes">Què pots preguntar al primer contacte</h2>
  <ul>
    <li>Tens experiència amb el que em passa?</li>
    <li>Quin tractament fas servir i per què?</li>
    <li>Quant dura cada sessió, cada quant ens veuríem i quant costa?</li>
    <li>Fas sessions en línia? En quins idiomes?</li>
    <li>Què passa si he d'anul·lar una sessió?</li>
  </ul>

  <h2 id="primera-visita">Què passa a la primera visita</h2>
  <ul>
    <li>Et preguntarà què et passa, des de quan i com afecta la teva vida. No cal que ho expliquis tot el primer dia.</li>
    <li>Parlareu del que voldries que canviés: els teus objectius.</li>
    <li>T'explicarà com treballa i què et proposa. Pots fer preguntes i dir què et sembla.</li>
    <li>El que hi expliquis és confidencial. Els límits de la confidencialitat (per exemple, si hi ha un risc greu per a la teva vida o la d'altres) t'ho ha d'explicar el professional.</li>
  </ul>
  <div class="notice soft"><strong>És normal estar nerviós/osa</strong>La relació amb el professional és important perquè la teràpia funcioni. Si després d'unes quantes sessions no t'hi sents còmode/a, en pots parlar amb ell o ella, o canviar de professional.</div>

  <h2 id="preparar">Preparar la visita</h2>
  <ul>
    <li>Apunta què et passa, des de quan i què t'ha ajudat o no fins ara.</li>
    <li>Si has fet els <a href="cribratges.html">qüestionaris</a> o has fet servir els registres de les eines, els pots imprimir des de <a href="meves-dades.html">Les meves dades</a>.</li>
    <li>Porta la llista dels medicaments que prens, si en prens.</li>
    <li>A <a href="parlar-ne.html">Com parlar-ne</a> trobaràs frases per començar la conversa.</li>
  </ul>
</div></section>'''
body = add_review(body)
write("professional.html", with_scripts(page("professional.html", f"Com triar un psicòleg i què passa a la primera visita | {NAME}", "Com trobar un psicòleg a la sanitat pública o privada, com comprovar que és de confiança, què preguntar i què passa a la primera visita.", body, "ajuda.html")))

# ---------- Guies: preguntes freqüents abans de demanar una visita (build/guies.py) ----------
for g in GUIDES:
    toc = ('<nav class="toc" aria-label="En aquesta pàgina"><strong>En aquesta pàgina</strong><ul>'
           + "".join(f'<li><a href="#{i}">{e(t)}</a></li>' for i, t in g["toc"] + [("mes-preguntes", "Més preguntes"), ("fonts", "Fonts")]) + '</ul></nav>')
    others = "".join(f'<li><a href="{o["slug"]}.html">{e(o["h1"])}</a></li>' for o in GUIDES if o is not g)
    body = f'''
<section class="page-hero"><div class="container narrow">
  <p class="crumbs"><a href="professional.html">← Parlar amb un professional</a></p>
  <span class="tag">Preguntes freqüents</span>
  <h1>{g["icon"]} {e(g["h1"])}</h1>
  <p class="lead muted">{e(g["lead"])}</p>
</div></section>
<section style="padding-top:20px"><div class="container narrow article" data-read>
  <div class="notice"><strong>Informació, no diagnòstic</strong>Aquesta guia és informativa. Només un professional pot valorar la teva situació.</div>
  {toc}
  {g["body"]}
  <h2 id="mes-preguntes">Més preguntes</h2>
  <ul>{others}<li><a href="professional.html">Com triar un psicòleg i què passa a la primera visita</a></li></ul>
  {pro_cta()}
  <div class="notice warn" style="margin-top:28px"><strong>Si ara estàs en perill</strong>Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a> (gratuït, 24 h). <a href="ajuda.html#perill">Més opcions d'ajuda urgent</a></div>
  {sources_block(g["sources"], "Aquesta guia és una síntesi divulgativa feta amb ajuda d'IA a partir d'aquestes fonts. No les substitueix: consulta-les per ampliar o contrastar la informació.")}
  {review_note()}
</div></section>'''
    write(f'{g["slug"]}.html', with_scripts(page(f'{g["slug"]}.html', f'{g["title"]} | {NAME}', g["desc"], body, "ajuda.html")))

# ---------- Situacions de la vida (build/situacions.py) ----------
for x in SITUATIONS:
    toc = ('<nav class="toc" aria-label="En aquesta pàgina"><strong>En aquesta pàgina</strong><ul>'
           + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in [("normal", "Què és normal sentir"), ("ajuda", "Què t'ajuda"), ("quan", "Quan demanar ajuda"),
                                                                     ("suport", "On trobar suport"), ("relacionat", "També et pot interessar"), ("fonts", "Fonts")])
           + '</ul></nav>')
    related = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in x["related"])
    others = "".join(f'<li><a href="{o["slug"]}.html">{e(o["h1"])}</a></li>' for o in SITUATIONS if o is not x)
    body = f'''
<section class="page-hero"><div class="container narrow">
  <p class="crumbs"><a href="situacions.html">← Situacions de la vida</a></p>
  <span class="tag">Situacions de la vida</span>
  <h1>{x["icon"]} {e(x["h1"])}</h1>
  <p class="lead muted">{e(x["lead"])}</p>
</div></section>
<section style="padding-top:20px"><div class="container narrow article" data-read>
  <div class="notice"><strong>Informació, no diagnòstic</strong>Aquesta guia és informativa. Només un professional pot valorar la teva situació.</div>
  {toc}
  <h2 id="normal">Què és normal sentir</h2>{li(x["normal"])}
  <p>{e(x.get("normal_note") or "Són reaccions habituals davant d'un moment difícil. Solen anar perdent força amb el temps i amb el suport de la gent propera.")}</p>
  <h2 id="ajuda">Què t'ajuda</h2>{x["helps"]}
  <h2 id="quan">Quan demanar ajuda</h2>{li(x["when"])}
  <p>Si et passa alguna d'aquestes coses, parla-ho amb un professional. A <a href="quan-anar-al-psicoleg.html">Quan cal anar al psicòleg?</a> en tens més senyals.</p>
  {x["urgent"]}
  <h2 id="suport">On trobar suport</h2>{x["resources"]}
  <h2 id="relacionat">També et pot interessar</h2>
  <ul>{related}</ul>
  <p class="muted">Altres situacions:</p><ul>{others}</ul>
  {pro_cta()}
  <div class="notice warn" style="margin-top:28px"><strong>Si ara estàs en perill</strong>Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a> (gratuït, 24 h). <a href="ajuda.html#perill">Més opcions d'ajuda urgent</a></div>
  {sources_block(x["sources"], "Aquesta guia és una síntesi divulgativa feta amb ajuda d'IA a partir d'aquestes fonts. No les substitueix: consulta-les per ampliar o contrastar la informació.")}
  {review_note()}
</div></section>'''
    write(f'{x["slug"]}.html', with_scripts(page(f'{x["slug"]}.html', f'{x["title"]} | {NAME}', x["desc"], body, "situacions.html")))

sit_cards = "".join(
    f'<a class="card" href="{x["slug"]}.html"><span class="ico" aria-hidden="true">{x["icon"]}</span><h2 class="h3">{e(x["h1"])}</h2><p class="muted">{e(x["desc"])}</p></a>'
    for x in SITUATIONS)
body = f'''
<section class="page-hero"><div class="container">
  <span class="eyebrow">Situacions de la vida</span><h1>Quan la vida et posa a prova</h1>
  <p class="lead muted" style="max-width:680px">Moments difícils que pot viure qualsevol persona. Per a cada un: què és normal sentir, què t'ajuda i quan demanar ajuda.</p>
</div></section>
<section style="padding-top:10px"><div class="container">
  <div class="grid grid-3">{sit_cards}</div>
  <div class="grid grid-2" style="margin-top:22px">
    <div class="card"><h2 class="h3">Has perdut algú?</h2><p>El dol té el seu propi temps. <a href="trastorns/dol.html">Llegeix la fitxa sobre el dol</a>.</p></div>
    <div class="card"><h2 class="h3">Has viscut una situació molt dura?</h2><p>Una agressió, un accident o una catàstrofe poden deixar empremta. <a href="trastorns/estres-posttraumatic.html">Llegeix la fitxa sobre l'estrès posttraumàtic</a>.</p></div>
  </div>
  <div class="notice warn" style="margin-top:24px"><strong>Si ara estàs en perill</strong>Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a> (gratuït, 24 h).</div>
</div></section>'''
write("situacions.html", with_scripts(page("situacions.html", f"Situacions difícils de la vida i com afrontar-les | {NAME}", "Què és normal sentir, què ajuda i quan demanar ajuda en moments difícils: una ruptura, perdre la feina, l'assetjament, la violència masclista, un dol per suïcidi, el joc i més.", body, "situacions.html")))

# ---------- Centres a prop teu (js/data/centres.js, generat per scripts/centres-salut.py) ----------
_cd = open(os.path.join(OUT, "js", "data", "centres.js"), encoding="utf-8").read()
CENTRES_DATE = json.loads(_cd[_cd.index("=") + 1:_cd.rindex(";")])["u"]
_y, _m, _d = CENTRES_DATE.split("-")
# Els telèfons i adreces canvien: si les dades tenen més de sis mesos, cal tornar-les a baixar.
CENTRES_AGE = (datetime.date.today() - datetime.date.fromisoformat(CENTRES_DATE)).days
body = f'''
<section class="page-hero"><div class="container narrow">
  <p class="crumbs"><a href="ajuda.html">← Trobar ajuda</a></p>
  <span class="eyebrow">Sanitat pública a Catalunya</span><h1>Centres a prop teu</h1>
  <p class="lead muted">Troba el teu CAP, on atenen urgències que no són greus i els centres de salut mental de la zona.</p>
</div></section>
<section style="padding-top:10px"><div class="container narrow">
  <div class="notice warn"><strong>Si és una emergència, no busquis un centre</strong>Truca al <a href="tel:112">112</a>. Si penses en fer-te mal, truca al <a href="tel:024">024</a> (gratuït, 24 h).</div>
  <h2 id="com-funciona">Com funciona la sanitat pública</h2>
  <ol class="steps-list">
    <li><strong>El CAP és la porta d'entrada.</strong> Demana hora amb el teu metge de família, per telèfon, a La Meva Salut o al mateix CAP.</li>
    <li><strong>Si cal, et deriva al centre de salut mental:</strong> el CSMA (adults) o el CSMIJ (infants i joves) que et correspon per on vius.</li>
    <li><strong>Per a un problema urgent però no greu</strong> fora de l'horari del CAP, hi ha centres d'atenció continuada. Si dubtes, truca abans al <a href="tel:061">061</a> (Salut Respon, 24 h).</li>
  </ol>

  <h2 id="cercador">Cerca per municipi</h2>
  <form id="tc-form" class="tc-form" role="search" novalidate>
    <label for="tc-q">El teu municipi</label>
    <div class="tc-row"><input id="tc-q" class="search" type="search" list="tc-list" autocomplete="off" placeholder="Ex.: Girona, Reus, Vic..."><button class="btn btn-primary" type="submit">Cercar</button></div>
    <datalist id="tc-list"></datalist>
    <p><button class="btn btn-outline btn-sm" type="button" id="tc-geo" hidden>📍 Fes servir la meva ubicació</button></p>
    <p class="muted" style="font-size:.9rem">La ubicació només es fa servir en aquest dispositiu per calcular distàncies: no s'envia enlloc.</p>
  </form>
  <p id="tc-msg" class="muted" aria-live="polite"></p>
  <div id="tc-out"></div>
  <noscript><p>El cercador necessita JavaScript. Pots fer servir el <a href="https://catsalut.gencat.cat/ca/centres-sanitaris/" rel="noopener">cercador de centres del CatSalut</a>.</p></noscript>

  <div class="notice soft" style="margin-top:24px"><strong>Sobre aquestes dades</strong>Venen del conjunt «Equipaments de Catalunya» de les <a href="https://analisi.transparenciacatalunya.cat/d/8gmd-gz7i" rel="noopener">dades obertes de la Generalitat</a>. La llista de centres de salut mental no hi és completa i els telèfons poden haver canviat. Per a la informació oficial, fes servir el <a href="https://catsalut.gencat.cat/ca/centres-sanitaris/" rel="noopener">cercador de centres del CatSalut</a>. Dades descarregades el <time datetime="{CENTRES_DATE}">{_d}/{_m}/{_y}</time>.</div>
  <p><a href="ajuda.html">Telèfons d'ajuda i associacions →</a></p>
</div></section>'''
write("trobar-centres.html", with_scripts(page("trobar-centres.html", f"Centres a prop teu: CAP, urgències i salut mental | {NAME}", "Troba el teu CAP, els centres d'atenció continuada i els centres de salut mental (CSMA i CSMIJ) a prop teu, amb telèfons i adreces.", body, "ajuda.html"), ["js/data/centres.js", "js/centres.js"]))

# ---------- Pla de seguretat (js/seguretat.js; dades a localStorage «psi-safety») ----------
def ps_text(id_, n, q, hint, ph):
    return (f'<div class="ps-step"><label class="ps-q" for="ps-{id_}"><span class="ps-n" aria-hidden="true">{n}</span> {q}</label>'
            f'<p class="muted" id="ps-{id_}-d">{hint}</p>'
            f'<textarea id="ps-{id_}" rows="3" aria-describedby="ps-{id_}-d" placeholder="{ph}"></textarea></div>')


def ps_rows(id_, rows, who):
    return "".join(f'<div class="ps-row"><input type="text" autocomplete="off" aria-label="{who} {k + 1}: nom" placeholder="Nom">'
                   f'<input type="tel" autocomplete="off" aria-label="{who} {k + 1}: telèfon" placeholder="Telèfon"></div>' for k in range(rows))


body = f'''
<section class="page-hero"><div class="container narrow">
  <p class="crumbs"><a href="ajuda.html">← Trobar ajuda</a></p>
  <span class="eyebrow">Per a moments de crisi</span><h1>El meu pla de seguretat</h1>
  <p class="lead muted">Escriu ara, amb calma, què et pot ajudar si arriba un moment molt difícil. Quan costa pensar, tenir-ho escrit ajuda.</p>
  <p class="facil-link"><a href="pla-seguretat-facil.html"><span aria-hidden="true">📖</span> Versió fàcil de llegir</a></p>
</div></section>
<section style="padding-top:10px"><div class="container narrow">
  <div class="notice warn" role="alert"><strong>Si estàs en perill ara, no omplis el pla</strong>Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a> (gratuït, 24 h).</div>
  <div class="notice soft"><strong>Com funciona</strong>Fes-lo en un moment de calma i, si pots, amb un professional o una persona de confiança. Es desa automàticament i només en aquest dispositiu: no s'envia enlloc.</div>

  <div class="card ps-view" id="ps-view" hidden>
    <h2 id="ps-view-h">El meu pla</h2>
    <p class="muted" id="ps-date"></p>
    <div id="ps-out"></div>
    <div class="btn-row"><button class="btn btn-primary" type="button" id="ps-print">Imprimir</button><button class="btn btn-outline" type="button" id="ps-txt">Descarregar (.txt)</button><button class="btn btn-outline" type="button" id="ps-edit">Editar</button></div>
  </div>

  <div id="ps-editor">
  <h2 id="ps-form-h">Escriu el teu pla</h2>
  <p class="muted">Una idea per línia. No cal omplir-ho tot: comença pel que tinguis clar.</p>
  <form id="ps-form" class="ps-form" novalidate>
    {ps_text("warn", 1, "Els meus senyals d'alerta", "Pensaments, emocions, situacions o coses que faig que em diuen que pot venir una crisi.", "Ex.: no dormo, deixo de contestar missatges, em sento atrapat/da...")}
    {ps_text("cope", 2, "Coses que puc fer jo sol/a per calmar-me", "Activitats que m'ajuden a passar el moment sense haver de parlar amb ningú.", "Ex.: respirar a poc a poc, sortir a caminar, dutxar-me, escoltar música...")}
    <p class="muted ps-tip">Idees: la respiració i el grounding de <a href="calma.html">Calma't ara</a>.</p>
    {ps_text("places", 3, "Persones i llocs que em distreuen", "No cal parlar-los de com estàs: només estar acompanyat/da.", "Ex.: trucar a un amic, anar a la biblioteca, fer un cafè amb la veïna...")}
    <fieldset class="ps-step"><legend class="ps-q"><span class="ps-n" aria-hidden="true">4</span> Persones a qui puc demanar ajuda</legend>
      <p class="muted">Persones de confiança a qui puc dir que no estic bé.</p>
      <div id="ps-people">{ps_rows("people", 3, "Persona")}</div>
    </fieldset>
    <fieldset class="ps-step"><legend class="ps-q"><span class="ps-n" aria-hidden="true">5</span> Professionals i serveis</legend>
      <p class="muted">Sempre hi són:</p>
      <ul class="ps-fixed"><li><a href="tel:112">112</a> Emergències</li><li><a href="tel:024">024</a> Línia de prevenció del suïcidi (gratuïta, 24 h)</li><li><a href="tel:061">061</a> Salut Respon (orientació sanitària, 24 h)</li></ul>
      <p class="muted">I els meus professionals (psicòleg, metge de família, centre de salut mental):</p>
      <div id="ps-pros">{ps_rows("pros", 2, "Professional")}</div>
    </fieldset>
    {ps_text("safe", 6, "Fer més segur el meu entorn", "Què puc fer perquè sigui més difícil tenir a l'abast el que podria fer servir per fer-me mal.", "Ex.: demanar a algú que em guardi els medicaments, no quedar-me sol/a a casa quan estic malament...")}
    {ps_text("why", 7, "El que és important per a mi", "Les raons per seguir endavant: persones, projectes, coses que estimo.", "Ex.: la meva filla, el meu gos, el viatge que vull fer...")}
    <p class="muted" id="ps-status" aria-live="polite"></p>
    <div class="btn-row"><button class="btn btn-primary" type="button" id="ps-done">Fet: veure el meu pla</button><button class="btn btn-outline" type="button" id="ps-wipe">Esborrar el pla</button></div>
  </form>
  </div>

  <h2 id="ps-us">Com fer-lo servir</h2>
  <ul>
    <li>Quan notis els senyals d'alerta, segueix els passos per ordre. Si un pas no n'hi ha prou, passa al següent.</li>
    <li>Si en algun moment estàs en perill, truca al <a href="tel:112">112</a>.</li>
    <li>Guarda'n una còpia on la trobis fàcilment: imprimeix-la, fes-hi una foto o dona-la a una persona de confiança.</li>
    <li>Revisa'l de tant en tant, i sobretot després d'un moment difícil.</li>
    <li>Si vas a un professional, porta-l'hi i reviseu-lo junts. A <a href="professional.html">Parlar amb un professional</a> t'expliquem com trobar-ne un.</li>
  </ul>
  <p class="muted">El pla també surt a <a href="meves-dades.html">Les meves dades</a>, on en pots fer una còpia de seguretat o esborrar-lo.</p>
  {sources_block(SAFETY_SOURCES, "Aquesta pàgina segueix els passos de la intervenció de pla de seguretat de Stanley i Brown, que les guies clíniques recomanen fer amb la persona. Els textos són nostres.")}
  {review_note()}
</div></section>'''
write("pla-seguretat.html", with_scripts(page("pla-seguretat.html", f"El meu pla de seguretat per a moments de crisi | {NAME}", "Prepara, en un moment de calma, què fer si arriba una crisi: senyals d'alerta, coses que t'ajuden, persones i telèfons. Es guarda només al teu dispositiu.", body, "ajuda.html"), ["js/seguretat.js"]))

# ---------- Fàcil de llegir: «Trobar ajuda», «Calma't ara» i el pla de seguretat ----------
# Esborranys en llenguatge fàcil (frases curtes, una idea per frase). No porten el logotip de Lectura Fàcil:
# per fer-lo servir, cal la validació de persones expertes i de persones lectores.
def facil_note(full, name):
    return (f'<div class="notice soft facil-note"><strong>Sobre aquesta pàgina</strong>Hem escrit aquesta pàgina perquè sigui fàcil de llegir. '
            f'Encara l\'han de revisar persones expertes en lectura fàcil. La versió completa és <a href="{full}">{name}</a>.</div>')


def facil_hero(full, name, h1, lead):
    return (f'<section class="page-hero"><div class="container narrow">\n'
            f'  <p class="crumbs"><a href="{full}">← Versió completa: {name}</a></p>\n'
            f'  <span class="eyebrow">Fàcil de llegir</span><h1>{h1}</h1>\n'
            f'  <p class="lead">{lead}</p>\n</div></section>')


def tel_box(num, href, lines, blue=True):
    return (f'<div class="fl-box"><p><a class="tel{" blue" if blue else ""}" href="{href}">{num}</a></p>'
            + "".join(f"<p>{x}</p>" for x in lines) + "</div>")


body = f'''
{facil_hero("ajuda.html", "Trobar ajuda", "Trobar ajuda", "Aquí trobaràs telèfons per demanar ajuda.")}
<section style="padding-top:10px"><div class="container narrow facil">
  <div class="notice warn" role="alert"><strong>Estàs en perill ara?</strong>Truca al <a href="tel:112">112</a>.</div>

  <h2 id="perill">Si estàs en perill</h2>
  {tel_box("112", "tel:112", ["El 112 és el telèfon d'emergències.", "Truca si tu o una altra persona esteu en perill."], False)}
  {tel_box("024", "tel:024", ["Truca al 024 si penses a treure't la vida o a fer-te mal.", "També hi pot trucar la teva família.", "És gratis.", "Contesten de dia i de nit, tots els dies."], False)}

  <h2 id="parlar">Si vols parlar amb algú</h2>
  {tel_box("717 003 717", "tel:717003717", ["És el Telèfon de l'Esperança.", "Hi pots trucar si et sents molt malament.", "És gratis.", "Contesten de dia i de nit."])}
  {tel_box("061", "tel:061", ["És Salut Respon.", "T'ajuden si tens dubtes de salut.", "Contesten de dia i de nit."])}

  <h2 id="joves">Per a nens, nenes i joves</h2>
  {tel_box("900 20 20 10", "tel:900202010", ["És la Fundació ANAR.", "És per a nens, nenes i joves de menys de 18 anys.", "És gratis.", "Contesten de dia i de nit."])}
  {tel_box("116 111", "tel:116111", ["És Infància Respon.", "Truca si algú et fa mal o et maltracta.", "És gratis.", "Contesten de dia i de nit."])}

  <h2 id="dones">Si ets una dona i et fan mal</h2>
  <div class="fl-box"><p><a class="tel blue" href="tel:900900120">900 900 120</a> o <a class="tel blue" href="tel:016">016</a></p>
    <p>Truca si ets una dona i algú et fa mal, et controla o et fa por.</p>
    <p>Moltes vegades és la parella o l'exparella.</p>
    <p>Són gratis.</p>
    <p>Contesten de dia i de nit.</p>
    <p>El 016 no surt a la factura del telèfon.</p></div>

  <h2 id="metge">Per anar al metge</h2>
  <p>Pots anar al teu CAP.</p>
  <p>El CAP és el centre de salut del teu barri o del teu poble.</p>
  <p>Demana hora amb el metge o la metgessa de família.</p>
  <p>Explica-li com et sents.</p>
  <p>El metge et pot enviar a un psicòleg.</p>
  <p><a class="btn btn-outline" href="trobar-centres.html">Busca el teu CAP</a></p>

  <h2 id="trucar">Quan truques</h2>
  <p>Pots dir: «No estic bé. Necessito ajuda.»</p>
  <p>No cal que ho expliquis tot.</p>
  <p>T'escoltaran i t'ajudaran.</p>

  <h2 id="mes">Més coses que t'ajuden</h2>
  <p><a href="calma-facil.html">Calma't ara</a>: passos per calmar-te.</p>
  <p><a href="pla-seguretat-facil.html">El meu pla de seguretat</a>: què faràs si et trobes molt malament.</p>

  {facil_note("ajuda.html", "Trobar ajuda")}
</div></section>'''
write("ajuda-facil.html", with_scripts(page("ajuda-facil.html", f"Trobar ajuda, fàcil de llegir | {NAME}", "Telèfons per demanar ajuda, explicats de manera fàcil: 112, 024, Telèfon de l'Esperança, telèfons per a joves i per a dones, i el CAP.", body, "ajuda.html")))

body = f'''
{facil_hero("calma.html", "Calma't ara", "Calma't ara", "Fes aquests passos si estàs molt nerviós o nerviosa, o si tens molta por.")}
<section style="padding-top:10px"><div class="container narrow facil">
  <div class="notice warn" role="alert"><strong>Et vols fer mal?</strong>Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a>.</div>

  <h2 id="seu">1. Seu</h2>
  <p>Busca un lloc tranquil.</p>
  <p>Seu, si pots.</p>

  <h2 id="respira">2. Respira a poc a poc</h2>
  <p>Agafa aire pel nas.</p>
  <p>Compta fins a 4: 1, 2, 3, 4.</p>
  <p>Treu l'aire a poc a poc.</p>
  <p>Compta fins a 6: 1, 2, 3, 4, 5, 6.</p>
  <p>Fes-ho 5 vegades.</p>
  <p><a href="calma.html#respira">Aquí tens un cercle que t'ajuda a respirar.</a></p>

  <h2 id="mira">3. Mira al teu voltant</h2>
  <p>Digues 5 coses que veus.</p>
  <p>Per exemple: una taula, una finestra, una planta.</p>
  <p>Toca alguna cosa.</p>
  <p>És freda o calenta? És tova o dura?</p>

  <h2 id="recorda">4. Recorda</h2>
  <p>El que sents és ansietat.</p>
  <p>L'ansietat és una por molt forta.</p>
  <p>És molt desagradable.</p>
  <p>Però baixarà.</p>

  <h2 id="si-no-millora">5. Si no millores</h2>
  <p>Truca a una persona de confiança.</p>
  <p>Si vols parlar amb algú, truca al <a href="tel:024">024</a> o al <a href="tel:717003717">717 003 717</a>.</p>
  <p>Truca al <a href="tel:112">112</a> si:</p>
  <ul class="fl">
    <li>Tens un dolor fort al pit o al braç.</li>
    <li>És la primera vegada que et passa.</li>
    <li>No millores.</li>
  </ul>
  <p>Si tens un <a href="pla-seguretat-facil.html">pla de seguretat</a>, mira'l.</p>
  <p><a class="btn btn-outline" href="ajuda-facil.html">Telèfons per demanar ajuda</a></p>

  {facil_note("calma.html", "Calma't ara")}
</div></section>'''
write("calma-facil.html", with_scripts(page("calma-facil.html", f"Calma't ara, fàcil de llegir | {NAME}", "Passos fàcils per calmar-te si estàs molt nerviós o nerviosa: seure, respirar a poc a poc, mirar al voltant i a qui trucar.", body, "calma.html")))

body = f'''
{facil_hero("pla-seguretat.html", "El meu pla de seguretat", "El meu pla de seguretat", "Un pla de seguretat diu què faràs si et trobes molt malament.")}
<section style="padding-top:10px"><div class="container narrow facil">
  <div class="notice warn" role="alert"><strong>Estàs en perill ara?</strong>No omplis el pla. Truca al <a href="tel:112">112</a> o al <a href="tel:024">024</a>.</div>
  <div class="notice soft"><strong>Com funciona</strong>
    <p>Omple el pla quan estiguis tranquil o tranquil·la.</p>
    <p>Si pots, fes-lo amb una persona de confiança o amb el teu psicòleg.</p>
    <p>El pla es guarda només en aquest mòbil o ordinador.</p>
    <p>No l'enviem a ningú.</p>
    <p>És el mateix pla que el de la versió completa.</p></div>

  <div class="card ps-view" id="ps-view" hidden>
    <h2 id="ps-view-h">El meu pla</h2>
    <p class="muted" id="ps-date"></p>
    <div id="ps-out"></div>
    <div class="btn-row"><button class="btn btn-primary" type="button" id="ps-print">Imprimir</button><button class="btn btn-outline" type="button" id="ps-txt">Guardar en un fitxer</button><button class="btn btn-outline" type="button" id="ps-edit">Canviar el pla</button></div>
  </div>

  <div id="ps-editor">
  <h2 id="ps-form-h">Escriu el teu pla</h2>
  <p>Escriu una idea a cada línia.</p>
  <p>No cal que ho omplis tot.</p>
  <form id="ps-form" class="ps-form" novalidate>
    {ps_text("warn", 1, "Com sé que començo a estar malament?", "Pensa què notes quan comences a estar malament.", "Per exemple: no dormo, no vull veure ningú")}
    {ps_text("cope", 2, "Què puc fer jo per calmar-me?", "Coses que pots fer tu sol o sola.", "Per exemple: respirar a poc a poc, caminar, escoltar música")}
    <p class="ps-tip">Idees: <a href="calma-facil.html">Calma't ara</a>.</p>
    {ps_text("places", 3, "On puc anar o amb qui puc estar per distreure'm?", "No cal que expliquis com estàs.", "Per exemple: anar a la plaça, fer un cafè amb un amic")}
    <fieldset class="ps-step"><legend class="ps-q"><span class="ps-n" aria-hidden="true">4</span> A qui puc demanar ajuda?</legend>
      <p class="muted">Persones de confiança. Escriu el nom i el telèfon.</p>
      <div id="ps-people">{ps_rows("people", 3, "Persona")}</div>
    </fieldset>
    <fieldset class="ps-step"><legend class="ps-q"><span class="ps-n" aria-hidden="true">5</span> Quins professionals em poden ajudar?</legend>
      <p class="muted">Aquests telèfons sempre hi són:</p>
      <ul class="ps-fixed"><li><a href="tel:112">112</a> Emergències</li><li><a href="tel:024">024</a> Si penses a treure't la vida. És gratis, de dia i de nit.</li><li><a href="tel:061">061</a> Dubtes de salut, de dia i de nit.</li></ul>
      <p class="muted">Escriu també el teu metge o el teu psicòleg:</p>
      <div id="ps-pros">{ps_rows("pros", 2, "Professional")}</div>
    </fieldset>
    {ps_text("safe", 6, "Com puc estar més segur o segura?", "Què pots apartar perquè no et puguis fer mal.", "Per exemple: demanar a algú que em guardi les medicines")}
    {ps_text("why", 7, "Què és important per a mi?", "Persones, animals o coses que estimes.", "Per exemple: la meva filla, el meu gos")}
    <p class="muted" id="ps-status" aria-live="polite"></p>
    <div class="btn-row"><button class="btn btn-primary" type="button" id="ps-done">Ja està: veure el meu pla</button><button class="btn btn-outline" type="button" id="ps-wipe">Esborrar el pla</button></div>
  </form>
  </div>

  <h2 id="ps-us">Com fer-lo servir</h2>
  <p>Quan notis que comences a estar malament, mira el pla.</p>
  <p>Fes els passos per ordre: 1, 2, 3...</p>
  <p>Si un pas no t'ajuda, passa al següent.</p>
  <p>Si estàs en perill, truca al <a href="tel:112">112</a>.</p>
  <p>Imprimeix el pla o fes-hi una foto.</p>
  <p>Dona'n una còpia a una persona de confiança.</p>

  {facil_note("pla-seguretat.html", "El meu pla de seguretat")}
</div></section>'''
write("pla-seguretat-facil.html", with_scripts(page("pla-seguretat-facil.html", f"El meu pla de seguretat, fàcil de llegir | {NAME}", "Un pla de seguretat explicat de manera fàcil: què faràs i a qui trucaràs si et trobes molt malament. Es guarda només al teu dispositiu.", body, "ajuda.html"), ["js/seguretat.js"]))

# ---------- Declaració d'accessibilitat ----------
body = f'''
<section class="page-hero"><div class="container narrow">
  <span class="eyebrow">Per a tothom</span><h1>Declaració d'accessibilitat</h1>
  <p class="lead muted">Volem que tothom pugui fer servir aquest web, també amb un lector de pantalla, només amb el teclat o amb el text més gran.</p>
</div></section>
<section style="padding-top:10px"><div class="container narrow article" data-read>
  <h2>Objectiu</h2>
  <p>L'objectiu és complir les Pautes d'accessibilitat per al contingut web (WCAG) 2.2, nivell AA. No s'ha fet cap auditoria externa: el que hi ha a continuació és el resultat d'una revisió interna.</p>
  <h2>Què hem fet</h2>
  <ul>
    <li>Es pot navegar només amb el teclat, i a l'inici de cada pàgina hi ha un enllaç per saltar directament al contingut.</li>
    <li>Els textos tenen prou contrast amb el fons, en mode clar i en mode fosc.</li>
    <li>Pots augmentar o reduir la mida del text amb els botons A+ i A−, i el disseny s'adapta a pantalles petites.</li>
    <li>Les fitxes i les guies es poden escoltar en veu alta.</li>
    <li>Si el teu dispositiu demana menys moviment, les animacions s'aturen.</li>
    <li>Els camps dels formularis tenen etiqueta, i les icones decoratives s'amaguen als lectors de pantalla.</li>
    <li>Cada pàgina indica en quina llengua està escrita.</li>
    <li>Cap exercici té límit de temps: la respiració guiada continua fins que l'atures.</li>
  </ul>
  <h2>Limitacions conegudes</h2>
  <ul>
    <li>No s'ha provat amb persones usuàries de lectors de pantalla.</li>
    <li>L'assistent d'IA per a l'ansietat social necessita un navegador compatible amb WebGPU o un model instal·lat a l'ordinador, i pot no funcionar en tots els dispositius.</li>
    <li>Alguns enllaços porten a webs externes, que poden no ser accessibles.</li>
  </ul>
  <h2>Com informar d'un problema</h2>
  <p>Si trobes una barrera, escriu a l'adreça de contacte que hi ha a l'<a href="avis-legal.html">avís legal</a> i explica'ns a quina pàgina és i què passa. Ens ajudarà a millorar-ho.</p>
  <p class="muted">Declaració revisada el {CONTENT_UPDATED}.</p>
</div></section>'''
write("accessibilitat.html", with_scripts(page("accessibilitat.html", f"Declaració d'accessibilitat | {NAME}", "Com fem que aquest web sigui accessible, quines limitacions té i com informar d'un problema.", body)))

# ---------- Familiars ----------
body = '''
<section class="page-hero"><div class="container narrow">
  <span class="eyebrow">Per a qui acompanya</span><h1>Per a familiars i cuidadors</h1>
  <p class="lead muted">Acompanyar algú amb sofriment psicològic no és fàcil. També tu mereixes suport.</p>
</div></section>
<section style="padding-top:10px"><div class="container narrow article" data-read>
  <h2>Què pots dir</h2>
  <ul><li>«Estic aquí i t'escolto.»</li><li>«Ho deu estar sent molt difícil. Gràcies per explicar-m'ho.»</li><li>«No ets una càrrega per a mi.»</li><li>«Vols que busquem ajuda junts?»</li></ul>
  <h2>Què és millor evitar</h2>
  <ul><li>«Anima't», «no és per tant», «has de ser fort/a».</li><li>Comparar el seu sofriment amb el d'altres.</li><li>Jutjar, culpar o fer bromes sobre el seu estat.</li><li>Prometre guardar secrets si hi ha risc per a la seva vida.</li></ul>
  <h2>Com ajudar en la pràctica</h2>
  <ul><li>Ofereix-te a acompanyar-lo a la primera visita al metge o psicòleg.</li><li>Ajuda amb rutines bàsiques: dormir, menjar, sortir a caminar.</li><li>Respecta el seu ritme: de vegades l'ajuda és només estar-hi present.</li><li>Informa't amb les <a href="trastorns.html">fitxes de trastorns</a>.</li></ul>
  <div class="notice warn"><strong>Si sospites que pensa a fer-se mal</strong>Pregunta-li directament i amb calma. Preguntar no augmenta el risc. Si hi ha perill immediat, no el deixis sol/a i truca al <a href="tel:112">112</a>. Per orientació, el <a href="tel:024">024</a> també atén familiars.</div>
  <h2>I tu, com estàs?</h2>
  <p>Cuidar també desgasta. Busca espais propis, parla amb algú de confiança i considera associacions de familiars, on hi ha persones que han passat per situacions semblants.</p>
  <div class="btn-row"><a class="btn btn-primary" href="ajuda.html">Recursos d'ajuda</a></div>
</div></section>'''
body = add_review(body)
write("familiars.html", with_scripts(page("familiars.html", f"Per a familiars i cuidadors | {NAME}", "Com acompanyar una persona amb sofriment psicològic: què dir, què evitar i com cuidar-se.", body, "familiars.html")))

# ---------- Legals ----------
body = '''
<section class="page-hero"><div class="container narrow"><h1>Avís legal i mèdic</h1></div></section>
<section style="padding-top:10px"><div class="container narrow article" data-read>
  <h2>Avís mèdic</h2>
  <p>Aquest lloc web té una finalitat exclusivament informativa i educativa. <strong>No ofereix diagnòstic, tractament ni assessorament mèdic o psicològic personalitzat</strong> i no substitueix la consulta amb un professional sanitari qualificat. Mai ignoris el consell d'un professional ni abandonis un tractament per allò que has llegit aquí.</p>
  <p>En cas d'emergència, truca al 112. Si tens pensaments suïcides, truca al 024.</p>
  <h2>Cribratges</h2>
  <p>Els qüestionaris PHQ-9, GAD-7 i CBI són eines orientatives. Un resultat no confirma ni descarta cap trastorn.</p>
  <h2>Contingut i responsabilitat</h2>
  <p>Es procura que el contingut sigui acurat i basat en fonts reconegudes, però es proporciona «tal com és», sense garanties. El titular no es fa responsable de les decisions preses a partir de la informació del web.</p>
  <h2>Propietat intel·lectual</h2>
  <p>Les tipografies Inter i Poppins es distribueixen sota la llicència SIL Open Font License 1.1.</p>
  <h2>Titular</h2>
  <p>[Completa aquí el nom o la raó social, el NIF i el correu de contacte del titular del web, segons exigeix la LSSI-CE.]</p>
</div></section>'''
write("avis-legal.html", with_scripts(page("avis-legal.html", f"Avís legal i mèdic | {NAME}", "Avís legal i mèdic del web de salut mental.", body)))

body = '''
<section class="page-hero"><div class="container narrow"><h1>Privacitat i cookies</h1></div></section>
<section style="padding-top:10px"><div class="container narrow article" data-read>
  <div class="notice soft"><strong>En resum</strong>Aquest web no recull dades personals, no té comptes d'usuari, no fa servir cookies ni analítica de tercers.</div>
  <h2>Dades que es guarden</h2>
  <p>Les eines (registre d'ànim, diari de pensaments, activació conductual, diari de son, registre de pànic, temps de preocupació, resolució de problemes, eines d'ansietat social i el pla personal) i les preferències (mode fosc, mida del text) es guarden <strong>únicament al teu navegador</strong> mitjançant el seu emmagatzematge local (localStorage). No s'envien a cap servidor. Pots esborrar-les en qualsevol moment des de les mateixes eines o esborrant les dades del lloc al navegador.</p>
  <p>Els resultats dels cribratges es calculen al teu dispositiu i no es desen, tret que premis «Desar el resultat al meu navegador». En aquest cas es guarda només la puntuació (mai les respostes), també únicament al teu navegador, i la pots esborrar des de la mateixa pàgina o des de «Les meves dades».</p>
  <p>Les còpies de seguretat, els resums per imprimir i els recordatoris (.ics) es generen al teu navegador i es descarreguen al teu dispositiu; mai passen per cap servidor. Si comparteixes aquests fitxers, ets tu qui en decideix el destí.</p>
  <h2>Cookies i tercers</h2>
  <p>No s'utilitzen cookies. Les tipografies es serveixen des d'aquest mateix lloc, de manera que no es fan peticions a Google Fonts ni a altres tercers. L'allotjament es fa a GitHub Pages, que pot registrar dades tècniques de connexió (com l'adreça IP) segons la seva pròpia política de privacitat.</p>
  <h2>Assistent d'IA (opcional)</h2>
  <p>Només si actives l'assistent de la pàgina d'<a href="ansietat-social-assistent.html">ansietat social</a>, el teu navegador descarrega la llibreria WebLLM de <strong>jsDelivr</strong> i el model de <strong>Hugging Face</strong>; aquests serveis poden registrar dades tècniques com la IP. El model s'executa al teu dispositiu i les converses <strong>no s'envien ni es desen</strong>. Si tries Ollama, la web només es connecta a <code>localhost</code> al teu ordinador.</p>
  <h2>Drets (RGPD)</h2>
  <p>Com que no es tracten dades personals, no hi ha dades sobre les quals exercir drets. Si això canvia, s'actualitzarà aquesta pàgina.</p>
  <p class="muted">Dispositiu compartit? Esborra els registres des de l'apartat <a href="eines.html">Eines</a> quan hagis acabat.</p>
</div></section>'''
write("privacitat.html", with_scripts(page("privacitat.html", f"Privacitat i cookies | {NAME}", "Política de privacitat: sense comptes, sense cookies, dades només al teu navegador.", body)))

# ---------- El meu pla ----------
PLA_Q = ["Has dormit malament: t'ha costat adormir-te, t'has despertat sovint o massa d'hora?",
         "T'has sentit trist/a o sense ganes de fer coses que abans t'agradaven?",
         "T'has sentit nerviós/a, intranquil·l/a o amb preocupacions que no pots aturar?",
         "T'has sentit desbordat/da, amb massa coses a sobre (feina, estudis, casa)?",
         "T'has sentit sol/a o has evitat estar amb altra gent?"]
PLA_OPTS = ["Gens", "Alguns dies", "Més de la meitat dels dies", "Gairebé cada dia"]
PLA_SAFE = ["No", "Alguns dies", "Sovint"]


def radios(name, opts):
    return '<div class="opts">' + "".join(
        f'<label><input type="radio" name="{name}" value="{i}"> <span>{e(o)}</span></label>' for i, o in enumerate(opts)) + "</div>"


qs = "".join(f'<fieldset class="q"><legend>{i + 1}. {e(q)}</legend>{radios(f"q{i}", PLA_OPTS)}</fieldset>' for i, q in enumerate(PLA_Q))
body = f'''
<section class="page-hero"><div class="container narrow">
  <span class="eyebrow">Autoajuda</span><h1>El meu pla</h1>
  <p class="lead muted">Respon cinc preguntes sobre les últimes dues setmanes i rebràs una proposta de petits passos, amb enllaços a les eines d'aquest web. Pots canviar els passos que no t'encaixin.</p>
  <div class="notice"><strong>Una guia, no un diagnòstic</strong>El pla és orientatiu i no substitueix un professional. Les respostes i el pla es guarden només al teu navegador.</div>
</div></section>
<section style="padding-top:10px"><div class="container narrow">

<div class="tool" id="p-quiz">
  <h2>📝 Les últimes dues setmanes</h2>
  <p class="muted">Amb quina freqüència t'ha passat això durant les últimes dues setmanes? No hi ha respostes bones ni dolentes.</p>
  <form id="p-form" novalidate>
    {qs}
    <fieldset class="q"><legend>Opcional: has pensat que seria millor no ser aquí o has pensat a fer-te mal?</legend>{radios("s", PLA_SAFE)}</fieldset>
    <div class="btn-row"><button type="button" class="btn btn-primary" id="p-go">Veure el meu pla</button></div>
    <p id="p-err" class="muted" aria-live="polite"></p>
  </form>
</div>

<div class="tool" id="p-plan" hidden>
  <h2>🧭 El teu pla</h2>
  <p class="muted" id="p-date"></p>
  <div id="p-crisis" class="notice warn" role="alert" hidden><strong>Gràcies per dir-ho</strong>Pensar a fer-se mal és més comú del que sembla i se'n pot parlar. Truca ara al <a href="tel:024">024</a> (gratuït, 24 h) o, si estàs en perill immediat, al <a href="tel:112">112</a>. No cal que ho passis sol/a.</div>
  <div id="p-heavy" class="notice" hidden><strong>Val la pena parlar-ne amb algú</strong>Les teves respostes indiquen que fa dies que ho passes malament. Un pla d'autoajuda ajuda, però no n'hi ha prou per a tot: parla-ho amb el teu metge de capçalera o amb un psicòleg. <a href="parlar-ne.html#metge">Com fer-ho</a> · <a href="ajuda.html">Trobar ajuda</a></div>
  <h3>Com has estat</h3>
  <ul class="log" id="p-areas"></ul>
  <h3 style="margin-top:24px">Els teus passos</h3>
  <p class="muted">Tria els que et semblin possibles aquesta setmana. Si un pas no et va bé, canvia'l per un altre.</p>
  <ol class="plan" id="p-steps"></ol>
  <p id="p-msg" class="muted" aria-live="polite"></p>
  <div class="btn-row"><a class="btn btn-primary btn-sm" href="meves-dades.html#recordatoris">Posar un recordatori a l'agenda</a><button type="button" class="btn btn-outline btn-sm" id="p-redo">Tornar a respondre</button><button type="button" class="btn btn-outline btn-sm" id="p-wipe">Esborrar el pla</button></div>
  <p class="muted" style="font-size:.9rem;margin-top:18px">Si tens menys de 18 anys, mira també la pàgina <a href="joves.html">per a joves</a>. Si les dificultats duren més de dues setmanes o afecten el teu dia a dia, <a href="ajuda.html">busca ajuda professional</a>.</p>
</div>

</div></section>'''
body = add_review(body)
write("pla.html", with_scripts(page("pla.html", f"El meu pla: petits passos per cuidar-te | {NAME}", "Respon cinc preguntes i rep un pla personal de petits passos amb enllaços a les eines. Es guarda només al teu dispositiu.", body, "eines.html"), ["js/plan-cat.js", "js/pla.js"]))

# ---------- Cerca i índex ----------
body = '''
<section class="page-hero"><div class="container narrow">
  <span class="eyebrow">Cercador</span><h1>Cerca i índex</h1>
  <p class="lead muted">Cerca per paraules a tot el web o busca el tema a l'índex alfabètic.</p>
  <form role="search" id="c-form" novalidate data-index-v="">
    <label for="c-q" class="lbl" style="display:block;font-weight:600;margin-bottom:6px">Què busques?</label>
    <input id="c-q" class="search" type="search" autocomplete="off" placeholder="Ex.: dormir, pànic, parlar amb el metge...">
  </form>
</div></section>
<section style="padding-top:10px"><div class="container narrow">
  <p id="c-count" class="muted" aria-live="polite"></p>
  <ul id="c-results" class="sr-list"></ul>
  <div id="c-az">
    <h2>Índex alfabètic</h2>
    <nav id="c-letters" class="az-nav" aria-label="Lletres de l'índex"></nav>
    <div id="c-groups"></div>
  </div>
  <noscript><p>El cercador necessita JavaScript. Pots consultar directament les <a href="trastorns.html">fitxes de trastorns</a>, les <a href="eines.html">eines</a>, <a href="parlar-ne.html">com parlar-ne</a> i <a href="ajuda.html">on trobar ajuda</a>.</p></noscript>
</div></section>'''
write("cerca.html", with_scripts(page("cerca.html", f"Cerca i índex alfabètic | {NAME}", "Cerca per paraules a tot el web i índex alfabètic de fitxes, eines i guies.", body, "cerca.html"), ["js/cerca.js"]))

# ---------- Qui ho revisa i fonts ----------
EDITORIAL_MONEY = ("El web no té publicitat ni patrocinadors, no rep diners de cap empresa i ara mateix no ofereix cap servei de pagament. "
                   "Si algun dia n'ofereix, ho direm clarament aquí, i les pàgines de crisi no en faran mai publicitat.")
if PRACTICE:
    EDITORIAL_MONEY = (f"El web no té publicitat ni patrocinadors i no rep diners de cap empresa. {e(PRACTICE['name'])} ofereix visites professionals de pagament, "
                       "que s'anuncien a «Parlar amb un professional»: és un interès que declarem. Les pàgines de crisi no en fan mai publicitat i sempre mostren la sanitat pública.")
if REVIEWERS:
    rev_items = "".join(
        f'<li><strong>{e(r["name"])}</strong> – {e(r["role"])}, {e(r["college"])}. Revisió: {e(r["date"])}. Àmbit: {e(r["scope"])}.</li>' for r in REVIEWERS)
    rev_block = f'<ul>{rev_items}</ul>'
else:
    rev_block = ('<div class="notice"><strong>Pendent</strong>Aquest web encara no ha estat revisat per cap professional col·legiat de la salut mental. '
                 'Fins que ho estigui, considera tot el contingut com a informació general i consulta sempre un professional.</div>'
                 '<p>[Pendent: nom, número de col·legiat/da, especialitat i data de revisió del professional o professionals revisors.]</p>')
body = f'''
<section class="page-hero"><div class="container narrow">
  <span class="eyebrow">Transparència</span><h1>Qui ho revisa i d'on surt la informació</h1>
  <p class="lead muted">Una web de salut mental ha de poder explicar d'on surt el que diu. Aquí tens, sense maquillar, com s'ha fet i què encara està pendent.</p>
</div></section>
<section style="padding-top:10px"><div class="container narrow article" data-read>
  <h2>Revisió professional</h2>
  {rev_block}
  <p>Quan hi hagi un professional revisor, es revisaran les fitxes de trastorns, les eines i els qüestionaris, els telèfons i recursos, i les traduccions. Cada fitxa i guia indicarà si té revisió i quan es va fer.</p>

  <h2>Com s'ha elaborat el contingut</h2>
  <ul>
    <li>Els textos s'han redactat amb l'ajuda d'una eina d'intel·ligència artificial, a partir de les fonts públiques que s'indiquen més avall. Són una síntesi divulgativa: no contenen recerca original ni experiència clínica.</li>
    <li>Les versions en castellà i en anglès són traduccions fetes amb la mateixa eina, sense revisió d'un traductor ni d'un professional.</li>
    <li>Cada fitxa de trastorn llista al final les fonts concretes que s'han consultat, amb enllaç, i en destaca la principal sota «Què és». Són fonts oficials o d'organismes de referència (OMS, Canal Salut, NHS, NICE, NIMH, MedlinePlus i altres). La fitxa és una síntesi: pot contenir errors o quedar desactualitzada, i cal contrastar-la amb aquestes fonts.</li>
    <li>Els qüestionaris PHQ-9 i GAD-7 són d'ús lliure. La versió en anglès fa servir el text original dels autors. Les versions en català i en castellà són traduccions fetes per aquest web, no validades: no hem trobat cap validació catalana publicada, i les versions castellanes validades (per exemple, la del GAD-7 de García-Campayo i col·laboradors, 2010) tenen una redacció que pot ser diferent.</li>
    <li>El qüestionari de burnout CBI és de domini públic. La versió en castellà és la validada a Espanya (2013). La versió en català és una traducció feta amb l'eina d'intel·ligència artificial a partir d'aquella, sense revisió ni validació. La versió en anglès és el text original publicat pels autors, validat amb mostres daneses.</li>
    <li>Les eines d'autoajuda es basen en tècniques conegudes de la teràpia cognitivo-conductual. Són un suport, no un tractament.</li>
  </ul>

  <h2 id="politica-editorial">Política editorial</h2>
  <ul>
    <li><strong>Qui ho escriu.</strong> Els textos els redacten els editors del web. Fins que no els revisi un professional sanitari, cada pàgina ho diu al peu. Quan algú els revisi, hi constarà el nom, la col·legiació i la data.</li>
    <li><strong>D'on surt la informació.</strong> Per ordre de preferència: guies de pràctica clínica (NICE, GuíaSalud, OMS), revisions sistemàtiques i metanàlisis, organismes públics de salut (Canal Salut, Ministerio de Sanidad, NHS, NIMH, MedlinePlus) i, per als recursos, les webs oficials de cada servei o entitat. No fem servir blogs, fòrums ni empreses com a font.</li>
    <li><strong>Ús d'intel·ligència artificial.</strong> Ens ajudem d'eines d'IA per redactar i traduir. Cada afirmació es contrasta amb les fonts citades abans de publicar-la, i les dades concretes (xifres, telèfons, criteris) es comproven a la font original.</li>
    <li><strong>Independència.</strong> {EDITORIAL_MONEY}</li>
    <li><strong>Revisió periòdica.</strong> Revisem el contingut com a mínim un cop l'any, i els telèfons i serveis cada sis mesos. Cada pàgina indica quan es va actualitzar i quan toca la propera revisió.</li>
    <li><strong>Persones amb experiència pròpia.</strong> Encara no hem pogut fer revisar el web per persones que han viscut problemes de salut mental ni pels seus familiars. Ho volem fer, perquè és la millor manera de saber si s'entén i si ajuda.</li>
    <li><strong>Sense testimonis ni comentaris.</strong> No publiquem testimonis ni obrim comentaris, i no fem promeses de resultats.</li>
  </ul>

  <h2 id="com-escrivim">Com escrivim</h2>
  <p>Seguim les recomanacions sobre com parlar de salut mental i de suïcidi de l'OMS, de Samaritans, del Consell de la Informació de Catalunya, de Beat i de les guies d'estil contra l'estigma:</p>
  <ul>
    <li>Parlem de la persona abans que del diagnòstic: «persona amb esquizofrènia», no «un esquizofrènic». Evitem paraules com «boig» o «psicòpata», i no associem els problemes de salut mental amb la violència.</li>
    <li>Respectem com es descriu cadascú. Per exemple, moltes persones autistes adultes prefereixen dir «persona autista».</li>
    <li>Del suïcidi en diem «morir per suïcidi» o «treure's la vida», mai «cometre». No descrivim mètodes ni llocs, no el presentem com una solució ni l'atribuïm a una sola causa, i recordem sempre que es pot prevenir i on demanar ajuda.</li>
    <li>Presentem les autolesions com el que són: un senyal de patiment emocional greu que cal prendre seriosament.</li>
    <li>Sobre els trastorns de la conducta alimentària, no donem xifres de pes, d'IMC ni de calories, ni fem servir imatges de cossos. La majoria de persones amb un TCA tenen un pes que es considera «normal», i la recuperació és possible.</li>
    <li>Les pàgines més sensibles comencen amb un avís de contingut, i totes tenen a la vista el 112 i el 024.</li>
    <li>Escrivim en un llenguatge planer i fem servir formes que inclouen tots els gèneres (per exemple, «sol/a»).</li>
  </ul>
  <p class="muted" style="font-size:.88rem">Fonts: <a href="https://www.who.int/publications/i/item/9789240076846" rel="noopener">OMS: Preventing suicide: a resource for media professionals (2023)</a>, en anglès; <a href="https://media.samaritans.org/documents/Media_Guidelines_2026_DIGITAL.pdf" rel="noopener">Samaritans: Media guidelines for reporting suicide (2026)</a>, en anglès; <a href="https://cic.periodistes.cat/wp-content/uploads/2025/09/CICinformar_suicidi_Cat_FINAL.pdf" rel="noopener">Consell de la Informació de Catalunya: Com informar sobre el suïcidi? (2025)</a>; <a href="https://beat.contentfiles.net/media/documents/Beat_Media_Guidelines_6Ib7ObA.pdf" rel="noopener">Beat: Media guidelines for reporting on eating disorders</a>, en anglès; <a href="https://www.sanidad.gob.es/ciudadanos/saludMental/hojaGuiaEstilo.htm" rel="noopener">Ministerio de Sanidad: Guía de estilo sobre salud mental</a>, en castellà; <a href="https://doi.org/10.1002/aur.2864" rel="noopener">Keating et al., Autism Research (2023)</a>, en anglès.</p>

  <h2>Fonts de referència</h2>
  <ul>
    <li><a href="https://www.who.int/health-topics/mental-health" rel="noopener">Organització Mundial de la Salut – Salut mental</a></li>
    <li><a href="https://canalsalut.gencat.cat" rel="noopener">Canal Salut (Generalitat de Catalunya)</a></li>
    <li><a href="https://www.nice.org.uk/guidance/conditions-and-diseases/mental-health-behavioural-and-neurodevelopmental-conditions" rel="noopener">NICE – Guies clíniques de salut mental</a></li>
    <li><a href="https://portal.guiasalud.es" rel="noopener">GuíaSalud – Guies de pràctica clínica del Sistema Nacional de Salut</a></li>
    <li><a href="https://icd.who.int" rel="noopener">CIE-11 (OMS)</a> i <a href="https://www.psychiatry.org/psychiatrists/practice/dsm" rel="noopener">DSM-5-TR (American Psychiatric Association)</a>, com a classificacions de referència</li>
    <li>Kroenke K, Spitzer RL, Williams JBW. The PHQ-9: validity of a brief depression severity measure. <em>J Gen Intern Med</em>. 2001;16(9):606-613.</li>
    <li>Spitzer RL, Kroenke K, Williams JBW, Löwe B. A brief measure for assessing generalized anxiety disorder: the GAD-7. <em>Arch Intern Med</em>. 2006;166(10):1092-1097.</li>
    <li>Kristensen TS, Borritz M, Villadsen E, Christensen KB. The Copenhagen Burnout Inventory: a new tool for the assessment of burnout. <em>Work &amp; Stress</em>. 2005;19(3):192-207.</li>
    <li>Molinero Ruiz E, Basart Gómez-Quintero H, Moncada Lluis S. Fiabilidad y validez del Copenhagen Burnout Inventory para su uso en España. <em>Rev Esp Salud Pública</em>. 2013;87(2):165-179.</li>
  </ul>

  <h2 id="errades">Actualitzacions i errades</h2>
  <p>Última actualització del contingut: {CONTENT_UPDATED}. Propera revisió prevista: {NEXT_REVIEW}. Telèfons i serveis comprovats el {RESOURCES_CHECKED}; poden canviar, així que comprova'ls sempre a les webs oficials.</p>
  <p>Si trobes una errada, una informació desactualitzada o una frase que et sembla que fa mal, digues-nos-ho: escriu a l'adreça de contacte de l'<a href="avis-legal.html">avís legal</a> o obre una incidència al <a href="https://github.com/francescsolsonatehas/Psicoleg/issues" rel="noopener">repositori públic del web</a> (cal un compte gratuït de GitHub). Indica a quina pàgina és i què passa. Corregim les errades tan aviat com podem i, si són importants, n'actualitzem la data.</p>

  <h2>Què no fa aquest web</h2>
  <ul>
    <li>No diagnostica ni recomana medicació o tractaments.</li>
    <li>No substitueix la consulta amb un professional sanitari.</li>
    <li>No recull dades personals: <a href="privacitat.html">així ho expliquem</a>.</li>
  </ul>
  <div class="btn-row"><a class="btn btn-primary" href="ajuda.html">Trobar ajuda professional</a><a class="btn btn-outline" href="avis-legal.html">Avís legal i mèdic</a></div>
</div></section>'''
write("fonts-i-revisio.html", with_scripts(page("fonts-i-revisio.html", f"Qui ho revisa i fonts | {NAME}", "Com s'ha elaborat el contingut, quines fonts s'han fet servir i què està pendent de revisió professional.", body, "")))

# ---------- 404 ----------
# GitHub Pages serveix aquest únic fitxer per a qualsevol adreça que no existeix, també les de /es/ i /en/:
# per això el missatge és en les tres llengües (amb lang perquè els lectors de pantalla canviïn de veu).
body = '''<section class="hero"><div class="container narrow">
  <h1>Pàgina no trobada</h1><p class="lead">Potser l'enllaç ha canviat. Torna a l'inici o consulta els recursos.</p>
  <div class="btn-row"><a class="btn btn-primary" href="/Psicoleg/index.html">Inici</a><a class="btn btn-outline" href="/Psicoleg/ajuda.html">Trobar ajuda</a></div>
  <div class="nf-other" lang="es"><h2>Página no encontrada</h2><p>Quizá el enlace ha cambiado. Vuelve al inicio o consulta los recursos.</p>
  <div class="btn-row"><a class="btn btn-outline btn-sm" href="/Psicoleg/es/index.html">Inicio</a><a class="btn btn-outline btn-sm" href="/Psicoleg/es/ajuda.html">Encontrar ayuda</a></div></div>
  <div class="nf-other" lang="en"><h2>Page not found</h2><p>The link may have changed. Go back to the home page or see where to get help.</p>
  <div class="btn-row"><a class="btn btn-outline btn-sm" href="/Psicoleg/en/index.html">Home</a><a class="btn btn-outline btn-sm" href="/Psicoleg/en/ajuda.html">Find help</a></div></div>
</div></section>'''
write("404.html", with_scripts(page("404.html", f"Pàgina no trobada · Página no encontrada · Page not found | {NAME}", "Pàgina no trobada · Página no encontrada · Page not found", body, root="/Psicoleg/")))

# ---------- llista de pàgines ----------
# El web no s'ha d'indexar: cada pàgina duu <meta name="robots" content="noindex…"> (vegeu page()).
# NO hi ha sitemap.xml (convida a indexar) ni robots.txt amb «Disallow» (si Google no pot
# rastrejar la pàgina, no veu el noindex i pot acabar llistant-la igualment per l'URL).
urls = ["index.html", "trastorns.html", "eines.html", "calma.html", "professional.html", "eines-tcc.html", "ansietat-social-eines.html", "ansietat-social-assistent.html", "cribratges.html", "ajuda.html", "familiars.html", "parlar-ne.html", "joves.html", "pla.html", "cerca.html", "meves-dades.html", "fonts-i-revisio.html", "avis-legal.html", "privacitat.html", "accessibilitat.html", "pla-seguretat.html", "situacions.html", "trobar-centres.html", "mindfulness.html", "recursos-autoajuda.html"] + [f"{g['slug']}.html" for g in GUIDES] + [f"{x['slug']}.html" for x in SITUATIONS] + [f"trastorns/{c['slug']}.html" for c in CONDITIONS]


write("img/favicon.svg", LOGO.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" '))

# Índex del cercador (a partir de les pàgines ja traduïdes)
for lang, (n, size) in searchindex.build(PAGES, urls, i18n.LANGS).items():
    print(f"cercador {lang}: {n} entrades, {size // 1024} KB")

# Unitats de text (per traduir) i traduccions que falten
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n"), exist_ok=True)
idir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n")
with open(os.path.join(idir, "units.tsv"), "w", encoding="utf-8") as f:
    for h, k in UNITS.items():
        f.write(f"{h}\t{k}\n")
with open(os.path.join(idir, "unit-pages.tsv"), "w", encoding="utf-8") as f:
    for h in UNITS:
        f.write(f"{h}\t{' '.join(sorted(i18n.UNIT_PAGES.get(h, ())))}\n")
bad = 0
for lang in ("es", "en"):
    miss = sorted(MISSING[lang])
    with open(os.path.join(idir, f"missing-{lang}.tsv"), "w", encoding="utf-8") as f:
        for k in miss:
            f.write(f"{i18n.h6(k)}\t{k}\n")
    print(f"{lang}: {len(miss)} unitats sense traduir de {len(UNITS)}")
    bad += len(miss)
jks, jmiss = jsi18n.build()
for lang in ("es", "en"):
    print(f"js {lang}: {len(jmiss[lang])} cadenes sense traduir de {len(jks)}")
    bad += len(jmiss[lang])
# ---------- Passada final: versions dels fitxers, aplicació instal·lable i fora de línia, cercadors ----------
_HASH = {}


def file_hash(rel):
    if rel not in _HASH:
        with open(os.path.join(OUT, rel), "rb") as f:
            _HASH[rel] = hashlib.sha1(f.read()).hexdigest()[:8]
    return _HASH[rel]


ASSET_RE = re.compile(r'((?:src|href)=")((?:/Psicoleg/|(?:\.\./)*)((?:css|js)/[^"?#]+\.(?:css|js)))(?:\?v=[0-9a-f]+)?"')
for rel in WRITTEN:
    full = os.path.join(OUT, rel)
    with open(full, encoding="utf-8") as f:
        h = f.read()
    h2 = ASSET_RE.sub(lambda m: f'{m.group(1)}{m.group(2)}?v={file_hash(m.group(3))}"', h)
    lang = rel.split("/")[0] if rel.split("/")[0] in ("es", "en") else "ca"
    if 'data-index-v=' in h2:   # cerca.html carrega l'índex de la seva llengua
        h2 = re.sub(r'data-index-v="[^"]*"', f'data-index-v="{file_hash(f"js/search/{lang}.js")}"', h2)
    if h2 != h:
        with open(full, "w", encoding="utf-8") as f:
            f.write(h2)

# Manifest (aplicació instal·lable) i service worker (les pàgines clau funcionen sense connexió).
manifest = {"name": NAME, "short_name": NAME, "lang": "ca", "dir": "ltr",
            "description": "Informació, eines d'autoajuda i recursos de salut mental en català, castellà i anglès.",
            "start_url": "./index.html", "scope": "./", "display": "standalone",
            "background_color": "#f7f5f0", "theme_color": "#3f7d6e",
            "icons": [{"src": "img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                      {"src": "img/icon-512.png", "sizes": "512x512", "type": "image/png"},
                      {"src": "img/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
_write("manifest.webmanifest", json.dumps(manifest, ensure_ascii=False, indent=1) + "\n")

OFFLINE_PAGES = ["index.html", "calma.html", "calma-facil.html", "ajuda.html", "professional.html"]
CORE_ASSETS = ["css/style.css", "js/i18n.js", "js/main.js", "js/lectura.js", "js/sortida.js", "js/veu.js", "js/calma.js", "js/lang/es.js", "js/lang/en.js"]
precache = [i18n.prefix(l) + p for l in i18n.LANGS for p in OFFLINE_PAGES]
precache += [f"{a}?v={file_hash(a)}" for a in CORE_ASSETS]
precache += ["img/favicon.svg", "img/favicon-32.png", "fonts/inter-latin.woff2", "fonts/poppins-700-latin.woff2", "fonts/poppins-600-latin.woff2", "manifest.webmanifest"]
sw_version = hashlib.sha1("".join(file_hash(p.split("?")[0]) for p in precache).encode()).hexdigest()[:10]
no_cache = sorted(i18n.prefix(l) + p for l in i18n.LANGS for p in QUICK_EXIT)
sw = f"""/* Generat per build/build.py: no l'editis a mà. Fa que les pàgines clau funcionin sense connexió.
   Pàgines: primer la xarxa i, si no n'hi ha, la còpia desada (o «Calma't ara»). Fitxers amb ?v=: de la memòria cau.
   Les pàgines de temes sensibles no es desen. */
var CACHE='psicoleg-{sw_version}';
var PRECACHE={json.dumps(precache, ensure_ascii=False)};
var NO_CACHE={json.dumps(no_cache, ensure_ascii=False)};
self.addEventListener('install',function(e){{e.waitUntil(caches.open(CACHE).then(function(c){{return c.addAll(PRECACHE)}}).then(function(){{return self.skipWaiting()}}))}});
self.addEventListener('activate',function(e){{e.waitUntil(caches.keys().then(function(ks){{return Promise.all(ks.filter(function(k){{return k.indexOf('psicoleg-')===0&&k!==CACHE}}).map(function(k){{return caches.delete(k)}}))}}).then(function(){{return self.clients.claim()}}))}});
function rel(u){{return u.slice(self.registration.scope.length)}}
self.addEventListener('fetch',function(e){{
  var r=e.request;if(r.method!=='GET')return;
  var u=new URL(r.url);if(u.origin!==location.origin||r.url.indexOf(self.registration.scope)!==0)return;
  var path=rel(u.origin+u.pathname);
  if(r.mode==='navigate'){{
    var sensitive=NO_CACHE.indexOf(path)>=0;
    e.respondWith(fetch(r).then(function(res){{
      if(res.ok&&!sensitive){{var cp=res.clone();caches.open(CACHE).then(function(c){{c.put(r,cp)}})}}
      return res;
    }}).catch(function(){{
      var lang=/^(es|en)\\//.test(path)?path.slice(0,3):'';
      var idx=(path===''||/\\/$/.test(path))?path+'index.html':null;
      var calma=lang+'calma.html';
      return caches.match(r,{{ignoreSearch:true}}).then(function(m){{return m||(idx&&caches.match(idx))}}).then(function(m){{
        if(m)return m;
        if(path===calma)return new Response('Sense connexió / Sin conexión / Offline: 112 · 024',{{headers:{{'Content-Type':'text/plain; charset=utf-8'}}}});
        return Response.redirect(self.registration.scope+calma+'?offline=1',302);
      }});
    }}));
    return;
  }}
  e.respondWith(caches.match(r).then(function(m){{
    return m||fetch(r).then(function(res){{
      if(res.ok&&u.search.indexOf('v=')>=0){{var cp=res.clone();caches.open(CACHE).then(function(c){{c.put(r,cp)}})}}
      return res;
    }});
  }}));
}});
"""
_write("sw.js", sw)

# Cercadors: sitemap.xml només si el web és indexable (si no, Google ha de poder veure el noindex).
# No es genera robots.txt: a GitHub Pages el web és a /Psicoleg/ i els cercadors només llegeixen el robots.txt de
# l'arrel del domini. El sitemap s'envia des de Google Search Console (o amb un domini propi, des d'un robots.txt).
for fn in ("sitemap.xml", "robots.txt"):
    if (fn == "robots.txt" or not INDEXABLE) and os.path.exists(os.path.join(OUT, fn)):
        os.remove(os.path.join(OUT, fn))
if INDEXABLE:
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u in urls:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{BASE}{i18n.prefix(l)}{u}"/>' for l in i18n.LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{u}"/>'
        for l in i18n.LANGS:
            sm.append(f"<url><loc>{BASE}{i18n.prefix(l)}{u}</loc>{alts}</url>")
    sm.append("</urlset>")
    _write("sitemap.xml", "\n".join(sm) + "\n")

if CENTRES_AGE > 183:
    # A GitHub Actions surt com a avís a la pàgina de l'execució.
    _pre = "::warning title=Dades dels centres::" if os.environ.get("GITHUB_ACTIONS") else "AVÍS: "
    print(f"{_pre}les dades dels centres de salut són del {CENTRES_DATE} ({CENTRES_AGE} dies). "
          "Actualitza-les amb: python3 scripts/centres-salut.py")
print("OK", len(urls) * 3, "pàgines")
if "--strict" in sys.argv and bad:
    sys.exit(1)
