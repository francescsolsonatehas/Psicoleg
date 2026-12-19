# Missatges per trobar un psicòleg o psicòloga revisor

Quatre plantilles segons a qui t'adreces. Les parts entre claudàtors les has d'omplir tu.

## Abans d'enviar-ne cap

- **Adjunta el dossier.** És a `notes/dossier-revisio.docx` (Word, per poder-hi escriure comentaris). Si el prefereixes en PDF, obre `notes/dossier-revisio.html` en un navegador i imprimeix-lo com a PDF. Es regenera amb `python3 scripts/dossier-revisio.py --docx` quan el web canviï.
- **Un correu per persona**, personalitzat. No ho enviïs en obert a molta gent.
- **Decideix abans l'abast i si ofereixes pagament.** Hi ha una frase opcional per al pagament; esborra-la si no és el cas. Revisar 22 fitxes, 3 qüestionaris i l'assistent és molta feina: proposar-ho **per parts** (prioritat 1 primer) ho fa més fàcil d'acceptar.
- **Comprova la col·legiació** (número de col·legiat/da) abans d'escriure's al web que algú ha revisat el contingut.
- **No prometis més del que és cert**: el web diu obertament que els textos els ha redactat una IA i que encara no els ha revisat cap professional. Mantén-ho així en el correu.

---

## 1. Psicòleg o psicòloga clínic/a (correu directe)

**Assumpte:** Revisió professional d'un web divulgatiu de salut mental, sense ànim de lucre

Hola [nom],

Em dic [el teu nom] i faig un web gratuït de psicoeducació i autoajuda en salut mental, en català, castellà i anglès. No té comptes ni cookies, i les dades de les eines es queden al navegador de qui les fa servir. Inclou fitxes de 22 trastorns i condicions, eines d'autoajuda, tres qüestionaris orientatius (PHQ-9, GAD-7 i un de burnout, el CBI) i un assistent d'IA opcional.

Els textos els ha redactat una eina d'intel·ligència artificial a partir de fonts oficials (OMS, NICE, NHS, Canal Salut…), i cada fitxa en cita les fonts amb enllaç. **Cap professional sanitari no els ha revisat encara**, i el web ho diu obertament. Per això busco una persona amb mirada clínica que els revisi i em digui què cal corregir, treure o afegir.

Et demano:
- una revisió del contingut. Et passaria un dossier amb tot el text, ordenat per prioritats i amb espai per als comentaris. Es pot fer per parts: només les fitxes que et semblin més importants;
- si t'hi sents còmode/a, que hi consti el teu nom, el número de col·legiat/da i la data de revisió.

[Opcional: Puc compensar el teu temps amb [import o condicions].]

Si et ve de gust, t'envio el dossier i en parlem. Si prefereixes, ho comentem primer en una trucada de 15 minuts.

Gràcies per llegir-me.

[el teu nom] · [correu] · [telèfon]

---

## 2. Secció de Psicologia Clínica i de la Salut del COPC, o departament universitari

**Assumpte:** Cerco col·laboració per revisar contingut divulgatiu de salut mental

Bon dia,

Faig un web gratuït i sense ànim de lucre de psicoeducació i autoajuda en salut mental, en català, castellà i anglès: 22 fitxes de trastorns, eines d'autoajuda i tres qüestionaris orientatius. Els textos els ha redactat una eina d'IA a partir de fonts oficials, que es citen a cada fitxa, i **encara no els ha revisat cap professional** (el web ho indica a totes les pàgines).

Busco un psicòleg o psicòloga clínic/a, o un grup de recerca, que vulgui revisar-los. Podria fer-ho de manera voluntària, com a col·laboració acadèmica o de la manera que us sembli millor, i el web en citaria el nom i l'entitat. Tinc un dossier amb tot el contingut i espais per als comentaris.

Podríeu indicar-me a qui m'he d'adreçar, o fer arribar aquesta petició als vostres membres o professorat?

Moltes gràcies.

[el teu nom] · [correu]

---

## 3. Entitat d'un àmbit concret (Salut Mental Catalunya, ACAB…)

**Assumpte:** Revisió professional de la informació sobre [àmbit] d'un web divulgatiu

Bon dia,

Faig un web gratuït de psicoeducació en salut mental, en català, castellà i anglès. Hi ha una fitxa sobre [trastorns alimentaris / el tema que sigui] i la pàgina «Trobar ajuda» enllaça a la vostra entitat.

Els textos els ha redactat una eina d'IA a partir de fonts oficials, i encara no els ha revisat cap professional. Voldria demanar-vos si algú de l'equip clínic podria revisar les fitxes que afecten el vostre àmbit i dir-me si la informació és correcta, prudent i respectuosa. També m'aniria bé saber si el vostre telèfon i els vostres serveis estan ben descrits.

Us puc enviar el contingut tal com surt al web, amb un espai per als comentaris. Si us sembla bé, també podem acordar com citar-vos.

Gràcies.

[el teu nom] · [correu]

---

## 4. Psiquiatre (només per a les parts amb medicació)

**Assumpte:** Revisió de les mencions a fàrmacs d'un web divulgatiu de salut mental

Hola [nom],

Faig un web gratuït de psicoeducació en salut mental. Els textos els ha redactat una eina d'IA a partir de fonts oficials i encara no els ha revisat cap professional. Les fitxes de trastorn bipolar, esquizofrènia, depressió, TOC, TDAH, ansietat i insomni esmenten fàrmacs de manera general (per exemple, «antidepressius», «estabilitzadors de l'ànim», «inhibidors de la recaptació de serotonina»), sempre amb la idea que els prescriu i els controla un professional.

Et demano només una revisió d'aquestes frases, que són poques. Et passo els fragments extrets del dossier, amb espai per als comentaris. Si t'hi sents còmode/a, hi constaria el teu nom i la data de revisió.

Gràcies.

[el teu nom] · [correu]

---

## Si algú diu que sí

1. Envia el dossier i acorda l'abast (quines parts), el termini i com vol retornar els comentaris (sobre el Word, per correu, en una trucada).
2. Demana-li, per escrit, el vistiplau per constar al web amb nom, càrrec, número de col·legiat/da i data.
3. Quan tinguis els comentaris, em pots demanar que els incorpori: ho faig a `build/data.py` i `build/build.py`, torno a traduir el que canviï i ho comprovo.
4. Per registrar la revisió, s'omple la llista `REVIEWERS` de `build/data.py` (hi ha un exemple al comentari) i es recompila amb `python3 build/build.py --strict`. El «Revisió professional: pendent» de totes les fitxes passa a mostrar el seu nom i la data. Cal traduir les cadenes noves al castellà i a l'anglès.
5. Guarda una còpia dels correus de la seva conformitat.
