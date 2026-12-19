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
- **Sortida ràpida** (botó o Esc dues vegades) a les pàgines de temes sensibles: la llista és `QUICK_EXIT` a `build/build.py` i el codi, a `js/sortida.js`. Cada fitxa de trastorn té un índex «En aquesta pàgina».

Es publica amb GitHub Pages a https://francescsolsonatehas.github.io/Psicoleg/ (català), `/es/` (castellano), `/en/` (English). **Ara mateix el web està aturat**: no hi ha site de Pages i el workflow «Desplegar a GitHub Pages» està desactivat. Per tornar-lo a publicar: `gh workflow enable "Desplegar a GitHub Pages"`, crear el site de Pages en mode «GitHub Actions» (Settings → Pages, o `gh api -X POST repos/francescsolsonatehas/Psicoleg/pages -f build_type=workflow`) i llançar el workflow.

## Com es genera

```bash
python3 build/build.py            # regenera totes les pàgines (ca, es, en) i js/lang/*.js
python3 build/build.py --strict   # falla si falta alguna traducció
python3 scripts/check-links.py    # enllaços interns, àncores i telèfons (--external: també externs)
node --test tests/*.test.js       # proves: puntuació dels qüestionaris, detecció de crisi, estructura de les pàgines
```

- El contingut en català és la font: `build/build.py` (pàgines) i `build/data.py` (fitxes de trastorns).
- Les pàgines `es/` i `en/` es generen traduint cada text per identificador: `build/i18n/<lang>.tsv` (HTML) i `build/i18n/js.<lang>.tsv` (JavaScript). `build/i18n/missing-*.tsv` llista el que falta per traduir.
- No editis a mà els `.html`, `js/lang/*.js` ni `js/search/*.js`: es reescriuen en generar.
- **Revisió professional:** `REVIEWERS` a `build/data.py` està buit i el web ho indica com a «pendent». Quan hi hagi un professional revisor, omple'l (hi ha un exemple al comentari), torna a compilar i tradueix les cadenes noves (`--strict` les llista).
- **No s'indexa als cercadors:** totes les pàgines porten `<meta name="robots" content="noindex, nofollow, noarchive, noimageindex">` (a `page()` de `build/build.py`). Expressament **no hi ha** `sitemap.xml` ni `robots.txt` amb `Disallow`: si Google no pot rastrejar la pàgina, no veu el `noindex`. Per treure les pàgines que ja s'havien indexat, usa l'eina «Eliminacions» de Google Search Console. Per tornar-ho a permetre, treu la línia `robots` de `page()` i recompila.
- **Dossier de revisió professional:** `python3 scripts/dossier-revisio.py --docx` genera `notes/dossier-revisio.html` i `.docx` amb tot el contingut clínic (fitxes, qüestionaris, assistent, ajuda, guies) perquè un psicòleg el revisi, i `notes/missatge-candidats.md` té plantilles de correu per trobar-lo.
- GitHub Actions comprova a cada push que les traduccions siguin completes, els enllaços i telèfons, i passa les proves de `tests/` (Node 22, sense dependències). Setmanalment també comprova els enllaços externs. Les proves fallen si canvia un llindar del PHQ-9/GAD-7, la puntuació del CBI o el text castellà validat del CBI, si l'assistent deixa de detectar una frase de crisi, o si una fitxa perd l'índex, les fonts o l'avís d'ajuda urgent.

> Contingut informatiu. No substitueix un professional sanitari. Cal que un psicòleg o psiquiatre col·legiat revisi el contingut clínic (i les traduccions) abans de difondre'l, i completar les dades del titular a `avis-legal.html`.
