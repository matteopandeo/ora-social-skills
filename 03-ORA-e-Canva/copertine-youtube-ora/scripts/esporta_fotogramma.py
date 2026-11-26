#!/usr/bin/env python3
"""Esporta un fotogramma preciso del video a piena risoluzione.

Uso:
    python esporta_fotogramma.py VIDEO --t TEMPO [--out FILE] [--yt] [--png]

Esempi:
    python esporta_fotogramma.py intervista.mp4 --t 12:34.5
    python esporta_fotogramma.py intervista.mp4 --t 754.5 --yt --out sfondo.jpg

--yt   ritaglia e ridimensiona a 1280x720 (16:9) riempiendo tutta l'area, per gli
       sfondi a tutta pagina. Se trova un volto, centra il ritaglio sul volto
       (utile con i video verticali). Senza --yt l'immagine resta com'è: è la
       scelta giusta per le foto da scontornare, perché più pixel = scontorno migliore.
--png  salva in PNG invece che in JPG.
"""
import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from _ambiente import usa_ambiente_della_skill  # noqa: E402

usa_ambiente_della_skill(__file__)

import argparse
import os
import shutil
import subprocess
import sys
import tempfile


def errore(msg, codice=1):
    print(f"ERRORE: {msg}", file=sys.stderr)
    sys.exit(codice)


def leggi_tempo(testo):
    parti = str(testo).strip().split(":")
    try:
        valori = [float(p) for p in parti]
    except ValueError:
        errore(f"tempo non valido: {testo}")
    secondi = 0.0
    for v in valori:
        secondi = secondi * 60 + v
    return secondi


def centro_volto(percorso):
    """Centro (x, y) del volto più grande, oppure None."""
    try:
        import cv2
    except ImportError:
        return None
    candidati = []
    if os.environ.get("HAAR_CASCADE"):
        candidati.append(os.environ["HAAR_CASCADE"])
    base = getattr(getattr(cv2, "data", None), "haarcascades", None)
    if base:
        candidati.append(os.path.join(base, "haarcascade_frontalface_default.xml"))
    cascata = None
    for c in candidati:
        if c and os.path.exists(c):
            cascata = cv2.CascadeClassifier(c)
            break
    if cascata is None or cascata.empty():
        return None
    img = cv2.imread(percorso)
    if img is None:
        return None
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    minimo = max(24, int(min(gray.shape) * 0.06))
    volti = cascata.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(minimo, minimo))
    if len(volti) == 0:
        return None
    x, y, w, h = max(volti, key=lambda v: v[2] * v[3])
    return (x + w / 2.0, y + h / 2.0)


def taglia_16_9(sorgente, destinazione, png):
    from PIL import Image

    img = Image.open(sorgente).convert("RGB")
    w, h = img.size
    rapporto = 16 / 9
    centro = centro_volto(sorgente)
    if w / h > rapporto:  # troppo largo: taglio i lati
        nuova_w = int(round(h * rapporto))
        cx = centro[0] if centro else w / 2
        sinistra = int(min(max(cx - nuova_w / 2, 0), w - nuova_w))
        box = (sinistra, 0, sinistra + nuova_w, h)
    else:  # troppo alto (es. video verticale): taglio sopra e sotto
        nuova_h = int(round(w / rapporto))
        # il volto va nel terzo alto del riquadro, non al centro
        cy = (centro[1] + nuova_h * 0.15) if centro else h / 2
        alto = int(min(max(cy - nuova_h / 2, 0), h - nuova_h))
        box = (0, alto, w, alto + nuova_h)
    ritaglio = img.crop(box).resize((1280, 720), Image.LANCZOS)
    if png:
        ritaglio.save(destinazione)
    else:
        ritaglio.save(destinazione, quality=92)
    return box, centro is not None


def main():
    p = argparse.ArgumentParser(description="Esporta un fotogramma del video a piena risoluzione.")
    p.add_argument("video")
    p.add_argument("--t", required=True, help="istante, es. 12:34.5 oppure 754.5")
    p.add_argument("--out", help="file di uscita (predefinito: <video>_copertina/fotogramma_<tempo>.jpg)")
    p.add_argument("--yt", action="store_true", help="ritaglia a 1280x720 per uno sfondo a tutta pagina")
    p.add_argument("--png", action="store_true", help="salva in PNG")
    a = p.parse_args()

    if not os.path.exists(a.video):
        errore(f"il video non esiste: {a.video}")
    if not shutil.which("ffmpeg"):
        errore("ffmpeg non è installato (vedi controlla_ambiente.py)")

    t = leggi_tempo(a.t)
    video = os.path.abspath(a.video)
    base = os.path.splitext(os.path.basename(video))[0]
    estensione = ".png" if a.png else ".jpg"
    if a.out:
        destinazione = os.path.abspath(a.out)
    else:
        cartella = os.path.join(os.path.dirname(video), f"{base}_copertina")
        etichetta = f"{int(t // 60):02d}m{t % 60:04.1f}s".replace(".", "_")
        suffisso = "_1280x720" if a.yt else ""
        destinazione = os.path.join(cartella, f"fotogramma_{etichetta}{suffisso}{estensione}")
    os.makedirs(os.path.dirname(destinazione), exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        grezzo = os.path.join(tmp, "grezzo.png")
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
               "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1", grezzo]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0 or not os.path.exists(grezzo):
            errore(f"ffmpeg non ha estratto il fotogramma: {r.stderr.strip()}")
        if a.yt:
            box, con_volto = taglia_16_9(grezzo, destinazione, a.png)
            nota = "centrato sul volto" if con_volto else "centrato"
            print(f"Salvato 1280x720 ({nota}, ritaglio {box}): {destinazione}")
        else:
            from PIL import Image

            img = Image.open(grezzo).convert("RGB")
            if a.png:
                img.save(destinazione)
            else:
                img.save(destinazione, quality=95)
            print(f"Salvato {img.width}x{img.height}: {destinazione}")


if __name__ == "__main__":
    main()
