# Psicòleg

Web de salut mental **en català, castellà i anglès**: fitxes psicoeducatives (22 trastorns i condicions, incloent el burnout), eines d'autoajuda (respiració, grounding, relaxació, registre d'ànim, diari de pensaments, activació conductual, diari de son, registre de pànic), eines de TCC per a l'ansietat social amb assistent d'IA opcional, cribratges PHQ-9 / GAD-7 / CBI (burnout), guies («Com parlar-ne», per a joves, per a familiars) i recursos d'ajuda a Catalunya.

- HTML + CSS + JavaScript pur, sense dependències en execució. Les pàgines es **generen** amb Python (`build/`).
- Tipografies pròpies (Inter, Poppins; SIL OFL), sense peticions a tercers.
- Sense comptes ni cookies: els registres es guarden només al navegador (localStorage). Es poden imprimir, exportar i importar (`meves-dades.html`) i es poden crear recordatoris `.ics`.
- Barra d'ajuda urgent (112 / 024) visible a totes les pàgines.
- **El meu pla** (`pla.html`): qüestionari de 5 preguntes que proposa petits passos enllaçats a les eines; es guarda al navegador i entra a la còpia de seguretat.
- **Cerca i índex A-Z** (`cerca.html`): cerca a tot el web en cada idioma; l'índex es genera a `js/search/<idioma>.js` en compilar.
- **Qui ho revisa i fonts** (`fonts-i-revisio.html`) i una línia de revisió al peu de fitxes i guies.
- Mode clar/fosc, mida de text ajustable, lectura en veu alta, `prefers-reduced-motion`.
- **Calma't ara** (`calma.html`): una pàgina per a un moment d'angoixa o un atac de pànic (respiració 4-6, grounding 5-4-3-2-1, a qui trucar). Codi: `js/calma.js`.
- **Historial dels qüestionaris** (opcional): a `cribratges.html` es pot desar la puntuació (no les respostes) al navegador (`psi-screen`), i surt a l'informe de `meves-dades.html`. La puntuació és a `js/cribratges-logica.js`, sense DOM, i la fan servir la pàgina, l'informe, les proves i el dossier.
- **Parlar amb un professional** (`professional.html`): com trobar i triar un psicòleg (sanitat pública o privada, col·legiació, senyals d'alerta, què preguntar, la primera visita). Hi porten la portada, el final de cada fitxa, els resultats dels qüestionaris i «Trobar ajuda».
- **Guies de preguntes freqüents** (contingut a `build/guies.py`): `psicoleg-o-psiquiatre.html`, `quan-anar-al-psicoleg.html`, `terapia-en-linia.html` i `que-es-la-tcc.html`, amb fonts verificades i enllaçades des de «Parlar amb un professional». Les fitxes que parlen de TCC enllacen la guia de la TCC.
- **Pla de seguretat** (`pla-seguretat.html`, `js/seguretat.js`): set passos per a una crisi (model de Stanley i Brown), desat només al dispositiu (`psi-safety`), imprimible, amb telèfons que es poden trucar i inclòs a «Les meves dades». Té sortida ràpida i no es desa a la memòria cau.
- **Guia per veu** (`js/veu.js`, compartit): «Calma't ara» (veu i vibració) i, a «Eines», la respiració, el grounding i la relaxació muscular. Opcional; la preferència és a `psi-calma-opts`.
- **Situacions de la vida** (contingut a `build/situacions.py`): `situacions.html` i quinze pàgines `situacio-*.html` (ruptura, perdre la feina, exàmens, tenir un fill, solitud, cuidar algú, assetjament, migrar, jubilació, malaltia crònica, dol per suïcidi, pèrdua d'un embaràs, violència masclista, persones LGBTI+ i joc i pantalles), amb què és normal sentir, què ajuda, quan demanar ajuda, recursos i fonts. A la portada, la fila «Si estàs passant per...» en mostra una selecció (`HOME_SITS` a `build/build.py`) i enllaça totes les altres. La de violència masclista té sortida ràpida.
- **Fàcil de llegir** (esborranys): `ajuda-facil.html`, `calma-facil.html` i `pla-seguretat-facil.html`, amb frases curtes i una idea per frase, enllaçades amb la versió completa i a l'inrevés. El pla fàcil fa servir `js/seguretat.js` i les mateixes dades (`psi-safety`); els títols del pla surten de les preguntes de cada pàgina. No porten el logotip de Lectura Fàcil: abans cal que les validin persones expertes i persones lectores (norma UNE 153101 EX).
- **Centres a prop teu** (`trobar-centres.html`, `js/centres.js`): cerca per municipi o per ubicació (calculada només al dispositiu) els CAP, l'atenció continuada i els CSMA/CSMIJ. Dades a `js/data/centres.js`, generat amb `python3 scripts/centres-salut.py` a partir de les dades obertes de la Generalitat (cal tornar a compilar després). La llista de salut mental és incompleta i la pàgina ho diu. Si les dades tenen més de sis mesos, la compilació avisa (a GitHub Actions, com a avís de l'execució).
- **Imatges per compartir:** `python3 scripts/imatges-compartir.py` crea `img/og/<llengua>.png` i una imatge per fitxa, guia i situació (`img/og/<llengua>/<pàgina>.png`) amb el títol traduït; cal compilar abans i després. Fa servir Pillow, pngquant i la tipografia Avenir Next del macOS.
- **Lectors de pantalla:** en compilar, els emojis i les fletxes dels títols, enllaços i botons s'amaguen amb `aria-hidden` (després de traduir, perquè no canviïn les unitats de traducció).
- **Captació de visites (preparada, desactivada):** si omples `PRACTICE` a `build/data.py` amb les dades d'un psicòleg col·legiat que atengui, la pàgina mostra «Demana una primera visita» (reserva en línia, telèfon, WhatsApp, correu sense demanar el motiu per escrit) i totes les crides hi porten. Per veure com queda sense tocar res: `PSI_DEMO_PRACTICE=1 python3 build/build.py` (i després compila sense la variable). Els textos fixos ja estan traduïts; només cal traduir les dades que hi posis.
- **Portada per necessitats:** «Ara mateix», «Entendre què em passa», «Cuidar-me cada dia» i «Parlar-ne i acompanyar», i una franja amb el que fa fiable el web (privat, amb fonts, gratuït, tres llengües).
- **Accessibilitat** (`accessibilitat.html`): declaració amb objectiu (WCAG 2.2 AA), mesures, limitacions conegudes i com informar d'un problema.
- **Instal·lable i fora de línia:** `manifest.webmanifest` i `sw.js` (generat). Sense connexió funcionen la portada, «Calma't ara» (també la versió fàcil), «Trobar ajuda», «Parlar amb un professional» i les pàgines ja visitades; la resta porta a «Calma't ara». Les pàgines de `QUICK_EXIT` no es desen mai.
- **Versions dels fitxers:** cada enllaç a un CSS o JS porta `?v=<hash del contingut>`, així que després d'un canvi ningú veu una versió antiga de la memòria cau.
- **Dades estructurades** (schema.org, JSON-LD) a cada pàgina i en cada llengua: `MedicalWebPage` a les fitxes, ruta de navegació i, si hi ha consulta, `MedicalBusiness`.
- **Sortida ràpida** (botó o Esc dues vegades) a les pàgines de temes sensibles: la llista és `QUICK_EXIT` a `build/build.py` i el codi, a `js/sortida.js`. Cada fitxa de trastorn té un índex «En aquesta pàgina».

Es publica amb GitHub Pages a https://francescsolsonatehas.github.io/Psicoleg/ (català), `/es/` (castellano), `/en/` (English). **Ara mateix el web està aturat**: no hi ha site de Pages i el workflow «Desplegar a GitHub Pages» està desactivat. Per tornar-lo a publicar: `gh workflow enable "Desplegar a GitHub Pages"`, crear el site de Pages en mode «GitHub Actions» (Settings → Pages, o `gh api -X POST repos/francescsolsonatehas/Psicoleg/pages -f build_type=workflow`) i llançar el workflow.

## Com es genera

```bash
python3 build/build.py            # regenera totes les pàgines (ca, es, en) i js/lang/*.js
python3 build/build.py --strict   # falla si falta alguna traducció
python3 scripts/check-links.py    # enllaços interns, àncores i telèfons (--external: també externs)
node --test tests/*.test.js       # proves: qüestionaris, detecció de crisi, estructura, dades estructurades, versions, fora de línia, accessibilitat bàsica
```

- El contingut en català és la font: `build/build.py` (pàgines) i `build/data.py` (fitxes de trastorns).
- Les pàgines `es/` i `en/` es generen traduint cada text per identificador: `build/i18n/<lang>.tsv` (HTML) i `build/i18n/js.<lang>.tsv` (JavaScript). `build/i18n/missing-*.tsv` llista el que falta per traduir, i `build/i18n/unit-pages.tsv`, a quines pàgines surt cada text.
- **Revisió nativa del castellà i l'anglès:** `python3 scripts/revisio-traduccions.py` crea `notes/revisio-traduccions-es.xlsx` i `-en.xlsx` (tots els textos per prioritat, amb instruccions en la llengua del revisor), i `python3 scripts/revisio-traduccions.py import FITXER.xlsx` passa les correccions a un fitxer de traduccions nou. Com fer-ho, a `notes/revisio-traduccions.md`.
- **Títols:** com a molt 65 caràcters amb « | Psicòleg» (ho comprova una prova). A les fitxes amb el nom llarg, `title` a `build/data.py`.
- No editis a mà els `.html`, `js/lang/*.js` ni `js/search/*.js`: es reescriuen en generar.
- **Revisió professional:** `REVIEWERS` a `build/data.py` està buit i el web ho indica com a «pendent». Quan hi hagi un professional revisor, omple'l (hi ha un exemple al comentari), torna a compilar i tradueix les cadenes noves (`--strict` les llista).
- **Cercadors:** ara no s'indexa (`INDEXABLE = False` a `build/data.py`): totes les pàgines porten `noindex` i no hi ha `sitemap.xml`. Expressament **no hi ha** `robots.txt` amb `Disallow`: si Google no pot rastrejar la pàgina, no veu el `noindex`. Per sortir a Google, posa `INDEXABLE = True` i recompila: les pàgines passen a `index, follow` (menys la 404) i es genera `sitemap.xml` amb les tres llengües, que s'envia des de Google Search Console (a GitHub Pages el web és a `/Psicoleg/` i el `robots.txt` d'una subcarpeta no el llegeix cap cercador). Fes-ho només amb el web publicat, revisat i amb les dades del titular a l'avís legal.
- **Dossier de revisió professional:** `python3 scripts/dossier-revisio.py --docx` genera `notes/dossier-revisio.html` i `.docx` amb tot el contingut clínic (fitxes, qüestionaris, assistent, ajuda, guies, situacions i cercador de centres) perquè un psicòleg el revisi, i `notes/missatge-candidats.md` té plantilles de correu per trobar-lo.
- GitHub Actions comprova a cada push que les traduccions siguin completes, els enllaços i telèfons, i passa les proves de `tests/` (Node 22, sense dependències). Setmanalment també comprova els enllaços externs. Les proves fallen si canvia un llindar del PHQ-9/GAD-7, la puntuació del CBI o el text castellà validat del CBI, si l'assistent deixa de detectar una frase de crisi, o si una fitxa perd l'índex, les fonts o l'avís d'ajuda urgent.

> Contingut informatiu. No substitueix un professional sanitari. Cal que un psicòleg o psiquiatre col·legiat revisi el contingut clínic (i les traduccions) abans de difondre'l, i completar les dades del titular a `avis-legal.html`.
