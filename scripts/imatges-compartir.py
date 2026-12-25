#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Imatges per compartir a les xarxes (Open Graph, 1200×630), en cada llengua:
  img/og/<llengua>.png                       imatge general del web
  img/og/<llengua>/<pàgina>.png              una per fitxa, guia i situació, amb el títol de la pàgina

Llegeix els títols de les pàgines ja generades, així que primer cal compilar:
  python3 build/build.py && python3 scripts/imatges-compartir.py && python3 build/build.py
Necessita Pillow i pngquant (opcional, per reduir-ne el pes). Fa servir la tipografia Avenir Next del macOS.
"""
import html
import os
import re
import shutil
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "build"))
from data import CONDITIONS  # noqa: E402
from guies import GUIDES  # noqa: E402
from situacions import SITUATIONS  # noqa: E402

W, H = 1200, 630
FONT = "/System/Library/Fonts/Avenir Next.ttc"  # 0 Bold, 2 Demi Bold, 5 Medium
LANGS = {"ca": "", "es": "es/", "en": "en/"}
TAGLINE = {"ca": "Salut mental: informació, eines i recursos",
           "es": "Salud mental: información, herramientas y recursos",
           "en": "Mental health: information, tools and support"}
GENERAL = {"ca": "Entén el que et passa i troba ajuda", "es": "Entiende lo que te pasa y encuentra ayuda",
           "en": "Understand what you are going through and find help"}
KIND = {"ca": ("Fitxa", "Guia", "Situacions de la vida"),
        "es": ("Ficha", "Guía", "Situaciones de la vida"),
        "en": ("Fact sheet", "Guide", "Life situations")}


def font(size, idx):
    return ImageFont.truetype(FONT, size, index=idx)


def background():
    """Colors plans (pesen poc): el verd del web i un cercle blau a la dreta."""
    img = Image.new("RGB", (W, H), (53, 109, 96))
    d = ImageDraw.Draw(img)
    d.ellipse([W - 330, -160, W + 260, 430], fill=(92, 128, 176))
    d.ellipse([W - 190, H - 170, W + 90, H + 110], fill=(73, 132, 117))
    return img


BG = None


def heart(d, x, y, s):
    """Logotip senzill: cercle blanc amb un cor del color principal."""
    d.ellipse([x, y, x + s, y + s], fill=(255, 255, 255))
    c = (63, 125, 110)
    r = s * 0.16
    cx, cy = x + s / 2, y + s * 0.44
    d.ellipse([cx - 2 * r, cy - r, cx, cy + r], fill=c)
    d.ellipse([cx, cy - r, cx + 2 * r, cy + r], fill=c)
    d.polygon([(cx - 2 * r + 1, cy + r * 0.25), (cx + 2 * r - 1, cy + r * 0.25), (cx, cy + 2.35 * r)], fill=c)


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render(out, lang, title, kind=None):
    global BG
    BG = BG or background()
    img = BG.copy()
    d = ImageDraw.Draw(img)
    heart(d, 80, 70, 76)
    d.text((176, 84), "Psicòleg", font=font(44, 2), fill=(255, 255, 255))
    if kind:
        f = font(26, 5)
        tw = d.textlength(kind.upper(), font=f)
        d.rounded_rectangle([80, 196, 80 + tw + 36, 196 + 46], radius=23, fill=(255, 255, 255))
        d.text((98, 204), kind.upper(), font=f, fill=(46, 94, 82))
    size = 72
    while True:
        f = font(size, 0)
        lines = wrap(d, title, f, W - 160)
        if len(lines) <= 3 or size <= 48:
            break
        size -= 6
    y = 270 if kind else 230
    for ln in lines[:3]:
        d.text((80, y), ln, font=f, fill=(255, 255, 255))
        y += int(size * 1.18)
    d.text((80, H - 92), TAGLINE[lang], font=font(30, 5), fill=(235, 243, 240))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, optimize=True)
    if shutil.which("pngquant"):
        subprocess.run(["pngquant", "--force", "--skip-if-larger", "--quality=60-85", "--speed", "1", "16", "--output", out, out], check=False)


def h1_of(rel):
    h = open(os.path.join(ROOT, rel), encoding="utf-8").read()
    t = re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S).group(1))
    return re.sub(r"^[^\w¿¡«“]+", "", html.unescape(t)).strip()


def main():
    pages = ([(f"trastorns/{c['slug']}.html", 0) for c in CONDITIONS]
             + [(g["slug"] + ".html", 1) for g in GUIDES] + [(x["slug"] + ".html", 2) for x in SITUATIONS])
    n = 0
    for lang, pre in LANGS.items():
        render(os.path.join(ROOT, "img", "og", lang + ".png"), lang, GENERAL[lang])
        for rel, k in pages:
            name = rel.replace("trastorns/", "").replace(".html", ".png")
            render(os.path.join(ROOT, "img", "og", lang, name), lang, h1_of(pre + rel), KIND[lang][k])
            n += 1
    print(f"{n + len(LANGS)} imatges a img/og/")


if __name__ == "__main__":
    main()
