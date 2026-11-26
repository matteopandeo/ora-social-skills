#!/usr/bin/env python3
"""Mostra come apparirà la copertina su YouTube, dal grande al piccolissimo.

Uso:
    python anteprima_youtube.py COPERTINA.jpg [--out anteprima.png] [--durata 12:34]

Crea un'immagine con la copertina a 4 grandezze (pagina del video, home,
elenco da telefono, colonna dei suggeriti) e con il riquadro della durata
che YouTube sovrappone in basso a destra. Sulla versione grande evidenzia
in rosso la zona che il riquadro della durata copre nelle miniature piccole:
lì non devono stare nomi, loghi o parole del titolo.

Controlla anche formato, dimensioni e peso del file (YouTube: 1280x720, max 2 MB).
"""
import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from _ambiente import usa_ambiente_della_skill  # noqa: E402

usa_ambiente_della_skill(__file__)

import argparse
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("ERRORE: manca pillow. Installa con: python -m pip install pillow", file=sys.stderr)
    sys.exit(1)

LIMITE = 2 * 1024 * 1024
# zona coperta dalla durata nelle miniature piccole, in pixel su 1280x720
ZONA_DURATA = (1280 - 270, 720 - 135, 1280, 720)


def carattere(dimensione):
    for nome in ("DejaVuSans-Bold.ttf", "Arial Bold.ttf", "arialbd.ttf", "Arial.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(nome, dimensione)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=dimensione)
    except TypeError:
        return ImageFont.load_default()


def con_durata(img, testo):
    """Disegna il riquadro della durata a grandezza fissa, come fa YouTube."""
    img = img.copy()
    d = ImageDraw.Draw(img)
    font = carattere(12)
    larghezza = int(d.textlength(testo, font=font)) + 8
    altezza = 17
    x1, y1 = img.width - 4, img.height - 4
    d.rounded_rectangle([x1 - larghezza, y1 - altezza, x1, y1], radius=4, fill=(0, 0, 0))
    d.text((x1 - larghezza + 4, y1 - altezza + 2), testo, fill=(255, 255, 255), font=font)
    return img


def tratteggio(d, box, colore, passo=10):
    x0, y0, x1, y1 = box
    for x in range(int(x0), int(x1), passo * 2):
        d.line([(x, y0), (min(x + passo, x1), y0)], fill=colore, width=2)
        d.line([(x, y1 - 1), (min(x + passo, x1), y1 - 1)], fill=colore, width=2)
    for y in range(int(y0), int(y1), passo * 2):
        d.line([(x0, y), (x0, min(y + passo, y1))], fill=colore, width=2)
        d.line([(x1 - 1, y), (x1 - 1, min(y + passo, y1))], fill=colore, width=2)


def main():
    p = argparse.ArgumentParser(description="Anteprima della copertina come su YouTube.")
    p.add_argument("copertina")
    p.add_argument("--out", help="file di uscita (predefinito: <copertina>_anteprima.png)")
    p.add_argument("--durata", default="12:34", help="testo del riquadro durata")
    a = p.parse_args()

    if not os.path.exists(a.copertina):
        print(f"ERRORE: il file non esiste: {a.copertina}", file=sys.stderr)
        return 1

    img = Image.open(a.copertina).convert("RGB")
    peso = os.path.getsize(a.copertina)
    problemi = []
    if img.size != (1280, 720):
        rapporto = img.width / img.height
        if abs(rapporto - 16 / 9) > 0.01:
            problemi.append(f"proporzioni {img.width}x{img.height}: non è 16:9")
        else:
            problemi.append(f"dimensioni {img.width}x{img.height}: va bene ma lo standard è 1280x720")
    if peso > LIMITE:
        problemi.append(f"pesa {peso / 1024 / 1024:.1f} MB: YouTube accetta al massimo 2 MB")
    estensione = os.path.splitext(a.copertina)[1].lower()
    if estensione not in (".jpg", ".jpeg", ".png", ".gif"):
        problemi.append(f"formato {estensione}: YouTube accetta JPG, PNG o GIF")

    base = img.resize((1280, 720), Image.LANCZOS)
    grandi = base.resize((640, 360), Image.LANCZOS)
    zona = tuple(v / 2 for v in ZONA_DURATA)
    velo = Image.new("RGBA", grandi.size, (0, 0, 0, 0))
    ImageDraw.Draw(velo).rectangle(zona, fill=(255, 40, 40, 70))
    grandi = Image.alpha_composite(grandi.convert("RGBA"), velo).convert("RGB")
    d = ImageDraw.Draw(grandi)
    tratteggio(d, (zona[0], zona[1], zona[2] - 1, zona[3] - 1), (255, 40, 40))
    d.text((zona[0] + 6, zona[1] + 6), "zona durata", fill=(255, 255, 255), font=carattere(12))

    formati = [((360, 202), "home (computer)"), ((246, 138), "elenco (telefono)"), ((168, 94), "suggeriti (colonna)")]
    piccole = [(con_durata(base.resize(dim, Image.LANCZOS), a.durata), nome) for dim, nome in formati]

    margine, titolo = 16, 22
    larghezza_destra = max(im.width for im, _ in piccole)
    larghezza = margine * 3 + grandi.width + larghezza_destra
    altezza = max(grandi.height + titolo, sum(im.height + titolo + margine for im, _ in piccole)) + margine * 2
    foglio = Image.new("RGB", (larghezza, altezza), (15, 15, 15))
    disegno = ImageDraw.Draw(foglio)
    font = carattere(14)
    disegno.text((margine, margine), "pagina del video (la zona rossa va lasciata libera)", fill=(230, 230, 230), font=font)
    foglio.paste(grandi, (margine, margine + titolo))
    y = margine
    x = margine * 2 + grandi.width
    for im, nome in piccole:
        disegno.text((x, y), nome, fill=(230, 230, 230), font=font)
        foglio.paste(im, (x, y + titolo))
        y += im.height + titolo + margine

    destinazione = a.out or os.path.splitext(a.copertina)[0] + "_anteprima.png"
    foglio.save(destinazione)
    print(f"Anteprima: {destinazione}")
    print(f"File: {img.width}x{img.height}, {peso / 1024:.0f} KB")
    if problemi:
        print("Da sistemare:")
        for pr in problemi:
            print(f"  - {pr}")
    else:
        print("Formato e peso vanno bene per YouTube.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
