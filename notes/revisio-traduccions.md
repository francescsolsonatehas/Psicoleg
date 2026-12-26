# Revisió del castellà i l'anglès per persones natives

Els textos en castellà i en anglès són traduccions del català. Abans de publicar el web, convé que una persona nativa de cada llengua els llegeixi.

## Què cal enviar

- Al revisor de castellà: [revisio-traduccions-es.xlsx](revisio-traduccions-es.xlsx)
- Al revisor d'anglès: [revisio-traduccions-en.xlsx](revisio-traduccions-en.xlsx)

Cada full té una pestanya d'instruccions en la llengua del revisor. Hi ha uns 2.300 textos per llengua. Estan ordenats per prioritat:

1. Urgències, seguretat i el que surt a totes les pàgines (uns 420 textos). És el mínim imprescindible.
2. Contingut de salut: fitxes, situacions, guies i eines.
3. La resta: avís legal, privacitat, accessibilitat…

El revisor escriu el text corregit a la columna groga («Corrección» / «Correction») i deixa buides les files que estan bé.

## Qui ho pot fer

Una persona nativa que escrigui bé, millor si està acostumada a textos de salut. Per exemple, un traductor o corrector professional, o un psicòleg o metge nadiu. La revisió és de llengua, no clínica: el contingut clínic el revisa el psicòleg col·legiat (vegeu el [dossier de revisió](dossier-revisio.html)).

Abans d'enviar el full, acordeu el termini i, si és un encàrrec professional, el preu. Si només hi ha temps per a una part, demaneu la prioritat 1.

## Missatge per acompanyar el full

**En castellà**

> Hola, [nombre]:
>
> Estoy preparando Psicòleg, un web gratuito de información sobre salud mental en catalán, castellano e inglés. Antes de publicarlo, me gustaría que una persona nativa revisara el castellano.
>
> Te adjunto una hoja de cálculo con los textos. La primera pestaña explica cómo hacerlo: solo hay que escribir la corrección en la columna amarilla cuando algo se pueda mejorar. Empieza por la prioridad 1; si no hay tiempo para más, con eso ya es una gran ayuda.
>
> ¿Te iría bien tenerlo para el [fecha]? Gracias.

**En anglès**

> Hi [name],
>
> I am preparing Psicòleg, a free mental health information website in Catalan, Spanish and English. Before it goes live, I would like a native speaker to check the English.
>
> I have attached a spreadsheet with the texts. The first tab explains what to do: just write a correction in the yellow column when something could be better. Please start with priority 1; if there is no time for more, that alone is a big help.
>
> Would [date] work for you? Thank you.

## Quan torni el full

```bash
python3 scripts/revisio-traduccions.py import notes/revisio-traduccions-es.xlsx
python3 build/build.py --strict
```

L'script només importa les files amb correcció. Si una correcció ha esborrat o canviat una marca com `<a#0>` o `{0}`, no la importa i diu quina fila és, perquè la corregiu a mà. Els comentaris no s'importen: llegiu-los al full.

Si després es canvien textos del web, torneu a crear els fulls abans d'enviar-ne un de nou:

```bash
python3 build/build.py && python3 scripts/revisio-traduccions.py
```
