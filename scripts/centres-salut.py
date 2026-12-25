#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Descarrega de les dades obertes de la Generalitat els CAP, els centres d'atenció continuada i els centres de salut
mental comunitaris (CSMA i CSMIJ), i escriu js/data/centres.js per a la pàgina «Centres a prop teu».

Font: «Equipaments de Catalunya» (Dades obertes de la Generalitat de Catalunya), conjunt 8gmd-gz7i.
Ús: python3 scripts/centres-salut.py   (després, python3 build/build.py perquè s'actualitzi la versió del fitxer)

La llista de centres de salut mental d'aquest conjunt no és completa: la pàgina ho diu i enllaça el cercador del CatSalut.
"""
import json
import os
import re
import subprocess
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://analisi.transparenciacatalunya.cat/resource/8gmd-gz7i.json"
DATASET = "https://analisi.transparenciacatalunya.cat/d/8gmd-gz7i"
CAT = {"cap": "1. Centres d'atenció primària", "ac": "2. Centres amb atenció continuada", "csm": "5. Centres de salut mental"}
COMMUNITY = re.compile(r"\bCSMA\b|\bCSMIJ\b|Centre de Salut Mental|\bUSM\b|Consulta Perif", re.I)
YOUTH = re.compile(r"infantil|juvenil|\bCSMIJ\b", re.I)
SMALL = {"de", "del", "dels", "la", "les", "el", "els", "i", "d", "l", "a"}


def fetch():
    where = " OR ".join("categoria like '%" + v.replace("'", "''") + "%'" for v in CAT.values())  # SoQL: ' es dobla
    url = API + "?" + urllib.parse.urlencode({"$where": where, "$limit": 5000})
    # curl fa servir els certificats del sistema (el Python de python.org de vegades no en té)
    out = subprocess.run(["curl", "-sS", "--fail", "--max-time", "120", "-A", "psicoleg-build", url], capture_output=True, check=True)
    return json.loads(out.stdout)


def title(s):
    """«MOLLET DEL VALLÈS» → «Mollet del Vallès». Si ja té minúscules, es deixa igual."""
    s = (s or "").strip()
    if not s or re.search(r"[a-zà-ü]", s):
        return s
    out = []
    for i, w in enumerate(re.split(r"(\s+|'|-)", s.lower())):
        out.append(w if (w in SMALL and i) else w[:1].upper() + w[1:])
    return "".join(out)


ABBR = {"CR": "C.", "PL": "Pl.", "AV": "Av.", "PS": "Pg.", "PG": "Pg.", "CT": "Ctra.", "CM": "Camí", "RB": "Rbla.", "RD": "Rda.",
        "VI": "Via", "TS": "Trav.", "UR": "Urb.", "RI": "Riera"}
FULL = {"CARRER", "CARRERÓ", "PLAÇA", "PLACETA", "AVINGUDA", "PASSEIG", "PASSATGE", "CARRETERA", "CAMÍ", "RAMBLA", "RONDA", "TRAVESSERA",
        "TRAVESSIA", "VIA", "URBANITZACIÓ", "PARC", "POLÍGON", "BARRI", "PUJADA", "BAIXADA", "ESCALES", "AVDA", "PL", "C"}


def address(via, num):
    """«CR SANT IGNASI, 27, pis BA» → «C. Sant Ignasi, 27, pis BA»; «PS PASSEIG DEL PUJALÓ» → «Passeig del Pujaló»."""
    head, _, rest = re.sub(r"\s+", " ", via or "").strip().partition(",")
    words = head.split(" ")
    kind_, name = words[0].upper(), " ".join(words[1:])
    if not name:
        kind_, name = "", head
    prefix = "" if (name.split(" ")[0].upper() in FULL) else ABBR.get(kind_, "")
    name = title(name)
    if prefix:  # «Pg. del Priorat», no «Pg. Del Priorat»
        name = re.sub(r"^(De|Del|Dels|D'|La|Les|L')(?=\s|')", lambda m: m.group(0).lower(), name)
    street = (prefix + " " + name).strip()
    rest = re.sub(r"S/N", "s/n", rest.strip(), flags=re.I)
    if not rest and num:
        rest = "s/n" if num.strip().upper() == "S/N" else num.strip()
    return street + (", " + rest if rest else "")


def kind(x):
    c = x.get("categoria", "")
    if CAT["csm"] in c:
        if not COMMUNITY.search(x.get("nom", "")):
            return None
        return "csmij" if YOUTH.search(x["nom"]) else "csma"
    if CAT["ac"] in c:
        return "ac"
    if CAT["cap"] in c:
        # Les unitats ASSIR (salut sexual i reproductiva) són dins dels CAP: no són la porta d'entrada general
        return None if x.get("nom", "").startswith("ASSIR") else "cap"
    return None


def main():
    rows, seen, updated = [], set(), ""
    for x in fetch():
        k = kind(x)
        try:
            lat, lon = round(float(x["latitud"]), 5), round(float(x["longitud"]), 5)
        except (KeyError, ValueError):
            continue
        if not k or x.get("idequipament") in seen or not (40.4 < lat < 42.95 and 0.1 < lon < 3.4):
            continue
        seen.add(x.get("idequipament"))
        addr = address(x.get("via", ""), x.get("num") or "")
        tel = re.sub(r"\s+", " ", (x.get("telefon1") or "").replace("-", " ")).strip()
        rows.append([k, re.sub(r"\s+", " ", x.get("nom", "")).strip(), addr, title(x.get("poblacio", "")), tel, lat, lon])
        updated = max(updated, (x.get("data_modificacio") or "")[:10])
    rows.sort(key=lambda r: (r[3], r[0], r[1]))
    data = {"u": updated, "src": DATASET, "c": rows}
    os.makedirs(os.path.join(ROOT, "js", "data"), exist_ok=True)
    with open(os.path.join(ROOT, "js", "data", "centres.js"), "w", encoding="utf-8") as f:
        f.write("/* Generat per scripts/centres-salut.py a partir de les dades obertes de la Generalitat. No editar a mà. */\n")
        f.write("window.PSI_CENTRES=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
    n = {}
    for r in rows:
        n[r[0]] = n.get(r[0], 0) + 1
    print("js/data/centres.js:", n, "actualitzat", updated)


if __name__ == "__main__":
    main()
