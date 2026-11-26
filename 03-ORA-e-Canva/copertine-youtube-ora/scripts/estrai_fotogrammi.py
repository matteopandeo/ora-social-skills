#!/usr/bin/env python3
"""Estrae dal video i fotogrammi più adatti a una copertina YouTube.

Uso:
    python estrai_fotogrammi.py VIDEO [--out CARTELLA] [--ogni SECONDI] [--quanti N]
                                [--inizio TEMPO] [--fine TEMPO]

Esempi:
    python estrai_fotogrammi.py intervista.mp4
    python estrai_fotogrammi.py intervista.mp4 --inizio 12:00 --fine 14:00 --ogni 0.5

Cosa produce in CARTELLA (predefinita: <video>_copertina accanto al video):
    candidati/NN_tMMmSSs.jpg   i fotogrammi migliori a piena risoluzione
    provino.jpg                tutti i candidati in una griglia con numero e minuto
    fotogrammi.json            punteggi di tutti i fotogrammi analizzati

Come valuta: nitidezza (soprattutto del volto), esposizione, contrasto e,
se OpenCV ha il rilevatore di volti, presenza e grandezza del volto.
Evita i doppioni: scarta i fotogrammi troppo simili o troppo vicini nel tempo.
Non riconosce le persone: trova solo dove sono i volti.
"""
import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from _ambiente import usa_ambiente_della_skill  # noqa: E402

usa_ambiente_della_skill(__file__)

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile


def errore(msg, codice=1):
    print(f"ERRORE: {msg}", file=sys.stderr)
    sys.exit(codice)


try:
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:  # pragma: no cover
    errore(f"manca una libreria ({exc}). Installa con: python -m pip install opencv-python numpy pillow")


def leggi_tempo(testo):
    """'754.5', '12:34', '12:34.5' o '1:02:03' -> secondi (float)."""
    if testo is None:
        return None
    parti = str(testo).strip().split(":")
    try:
        valori = [float(p) for p in parti]
    except ValueError:
        errore(f"tempo non valido: {testo}")
    secondi = 0.0
    for v in valori:
        secondi = secondi * 60 + v
    return secondi


def formatta_tempo(sec):
    sec = max(0.0, sec)
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    if h:
        return f"{h}:{m:02d}:{s:04.1f}"
    return f"{m:02d}:{s:04.1f}"


def nome_tempo(sec):
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    return f"{h:d}h{m:02d}m{s:02d}s" if h else f"{m:02d}m{s:02d}s"


def info_video(video):
    cmd = [
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,avg_frame_rate:format=duration",
        "-of", "json", video,
    ]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:
        errore(f"ffprobe non riesce a leggere il video: {out.stderr.strip()}")
    dati = json.loads(out.stdout or "{}")
    stream = (dati.get("streams") or [{}])[0]
    durata = float((dati.get("format") or {}).get("duration") or 0)
    fps_txt = stream.get("avg_frame_rate") or "0/1"
    try:
        num, den = fps_txt.split("/")
        fps = float(num) / float(den) if float(den) else 0.0
    except ValueError:
        fps = 0.0
    return {
        "durata": durata,
        "larghezza": stream.get("width"),
        "altezza": stream.get("height"),
        "fps": round(fps, 3),
    }


def carica_cascata():
    candidati = []
    if os.environ.get("HAAR_CASCADE"):
        candidati.append(os.environ["HAAR_CASCADE"])
    base = getattr(getattr(cv2, "data", None), "haarcascades", None)
    if base:
        candidati.append(os.path.join(base, "haarcascade_frontalface_default.xml"))
    for percorso in candidati:
        if percorso and os.path.exists(percorso):
            cascata = cv2.CascadeClassifier(percorso)
            if not cascata.empty():
                return cascata
    return None


def dhash(gray):
    piccolo = cv2.resize(gray, (9, 8), interpolation=cv2.INTER_AREA)
    bits = (piccolo[:, 1:] > piccolo[:, :-1]).flatten()
    valore = 0
    for b in bits:
        valore = (valore << 1) | int(b)
    return valore


def distanza_hash(a, b):
    return bin(a ^ b).count("1")


def valuta(percorso, cascata):
    img = cv2.imread(percorso)
    if img is None:
        return None
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape
    nitidezza = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    luce = float(gray.mean())
    contrasto = float(gray.std())
    volti = []
    if cascata is not None:
        minimo = max(24, int(min(w, h) * 0.06))
        trovati = cascata.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(minimo, minimo))
        for (x, y, fw, fh) in trovati:
            zona = gray[y:y + fh, x:x + fw]
            volti.append({
                "x": int(x), "y": int(y), "w": int(fw), "h": int(fh),
                "area": round(fw * fh / float(w * h), 4),
                "nitidezza": round(float(cv2.Laplacian(zona, cv2.CV_64F).var()), 1),
            })
        volti.sort(key=lambda v: v["area"], reverse=True)
    return {
        "nitidezza": round(nitidezza, 1),
        "luce": round(luce, 1),
        "contrasto": round(contrasto, 1),
        "volti": volti,
        "hash": dhash(gray),
    }


def rango(valori):
    """Percentile di ogni valore (0..1)."""
    if not valori:
        return []
    ordinati = sorted(valori)
    n = len(valori)
    if n == 1:
        return [1.0]
    return [ordinati.index(v) / (n - 1) for v in valori]


def punteggi(fotogrammi, con_volti):
    nit = rango([f["nitidezza"] for f in fotogrammi])
    nit_volto = rango([(f["volti"][0]["nitidezza"] if f["volti"] else 0.0) for f in fotogrammi])
    for i, f in enumerate(fotogrammi):
        esposizione = max(0.0, 1.0 - abs(f["luce"] - 125.0) / 125.0)
        contrasto = min(1.0, f["contrasto"] / 60.0)
        if con_volti:
            if f["volti"]:
                # un volto grande conta solo se è anche nitido
                volto = (0.5 + min(0.5, f["volti"][0]["area"] * 6)) * (0.3 + 0.7 * nit_volto[i])
                nitido = 0.3 * nit[i] + 0.7 * nit_volto[i]
            else:
                volto = 0.0
                nitido = nit[i]
            totale = 0.40 * nitido + 0.15 * esposizione + 0.10 * contrasto + 0.35 * volto
        else:
            totale = 0.60 * nit[i] + 0.25 * esposizione + 0.15 * contrasto
        # i fotogrammi quasi neri o bruciati (dissolvenze, schermate) vanno in fondo
        if f["luce"] < 25 or f["luce"] > 235:
            totale *= 0.3
        f["punteggio"] = round(totale, 3)


def scegli(fotogrammi, quanti, distanza_minima_sec):
    """Prende i migliori ma sparsi nel tempo.

    Con un'inquadratura fissa (webcam, studio TV) i fotogrammi si somigliano tutti:
    per questo il criterio principale è la distanza nel tempo, mentre la
    somiglianza dell'immagine scarta solo i doppioni veri (fermo immagine, slide).
    Se non bastano, allenta i vincoli in due passaggi.
    """
    ordinati = sorted(fotogrammi, key=lambda x: x["punteggio"], reverse=True)
    # fuori i fotogrammi inutilizzabili (neri, bruciati, mossi), se ne restano abbastanza
    buoni = [f for f in ordinati if f["punteggio"] >= 0.25]
    if len(buoni) >= min(quanti, 3):
        ordinati = buoni
    scelti = []
    for soglia_hash, distanza in ((3, distanza_minima_sec), (1, distanza_minima_sec / 2), (-1, 0.0)):
        for f in ordinati:
            if len(scelti) >= quanti:
                break
            if any(f is s for s in scelti):
                continue
            troppo_vicino = any(
                distanza_hash(f["hash"], s["hash"]) <= soglia_hash or abs(f["t"] - s["t"]) < distanza
                for s in scelti
            )
            if not troppo_vicino:
                scelti.append(f)
        if len(scelti) >= quanti:
            break
    return scelti


def estrai_piena_risoluzione(video, t, destinazione):
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1", "-q:v", "2", destinazione,
    ]
    subprocess.run(cmd, check=False)
    return os.path.exists(destinazione)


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


def provino(scelti, cartella_candidati, destinazione):
    colonne = 4 if len(scelti) > 6 else 3
    righe = math.ceil(len(scelti) / colonne)
    tw, th, barra = 400, 225, 34
    foglio = Image.new("RGB", (colonne * tw + (colonne + 1) * 8, righe * (th + barra) + (righe + 1) * 8), (30, 30, 30))
    disegno = ImageDraw.Draw(foglio)
    font = carattere(18)
    for i, f in enumerate(scelti):
        r, c = divmod(i, colonne)
        x = 8 + c * (tw + 8)
        y = 8 + r * (th + barra + 8)
        try:
            img = Image.open(os.path.join(cartella_candidati, f["file"])).convert("RGB")
            img.thumbnail((tw, th))
            sfondo = Image.new("RGB", (tw, th), (0, 0, 0))
            sfondo.paste(img, ((tw - img.width) // 2, (th - img.height) // 2))
            foglio.paste(sfondo, (x, y))
        except OSError:
            pass
        disegno.rectangle([x, y + th, x + tw, y + th + barra], fill=(255, 217, 87))
        testo = f"#{i + 1}  {formatta_tempo(f['t'])}   voto {f['punteggio']:.2f}   volti {len(f['volti'])}"
        disegno.text((x + 8, y + th + 7), testo, fill=(0, 0, 0), font=font)
    foglio.save(destinazione, quality=90)


def main():
    p = argparse.ArgumentParser(description="Estrae i fotogrammi migliori di un video per la copertina YouTube.")
    p.add_argument("video")
    p.add_argument("--out", help="cartella di lavoro (predefinita: <video>_copertina)")
    p.add_argument("--ogni", type=float, help="secondi tra un campione e l'altro (predefinito: automatico)")
    p.add_argument("--quanti", type=int, default=12, help="quanti candidati tenere (predefinito 12)")
    p.add_argument("--inizio", help="da dove partire, es. 12:30")
    p.add_argument("--fine", help="dove fermarsi, es. 15:00")
    a = p.parse_args()

    if not os.path.exists(a.video):
        errore(f"il video non esiste: {a.video}")
    for cmd in ("ffmpeg", "ffprobe"):
        if not shutil.which(cmd):
            errore(f"{cmd} non è installato (vedi controlla_ambiente.py)")

    video = os.path.abspath(a.video)
    base = os.path.splitext(os.path.basename(video))[0]
    cartella = os.path.abspath(a.out or os.path.join(os.path.dirname(video), f"{base}_copertina"))
    cartella_candidati = os.path.join(cartella, "candidati")
    os.makedirs(cartella_candidati, exist_ok=True)
    for vecchio in os.listdir(cartella_candidati):
        if vecchio.lower().endswith(".jpg"):
            os.remove(os.path.join(cartella_candidati, vecchio))

    info = info_video(video)
    durata = info["durata"]
    inizio = leggi_tempo(a.inizio) or 0.0
    fine = leggi_tempo(a.fine) or durata
    if durata and fine > durata:
        fine = durata
    tratto = fine - inizio
    if tratto <= 0:
        errore("l'intervallo da analizzare è vuoto: controlla --inizio e --fine")
    ogni = a.ogni or max(1.0, min(10.0, tratto / 150.0))

    print(f"Video: {os.path.basename(video)}  {info['larghezza']}x{info['altezza']}  {formatta_tempo(durata)}")
    print(f"Analizzo da {formatta_tempo(inizio)} a {formatta_tempo(fine)}, un fotogramma ogni {ogni:g} s…")

    cascata = carica_cascata()
    if cascata is None:
        print("Nota: rilevatore di volti non disponibile, valuto solo nitidezza e luce.")

    with tempfile.TemporaryDirectory() as tmp:
        cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-ss", f"{inizio:.3f}", "-i", video, "-t", f"{tratto:.3f}",
            "-vf", f"fps=1/{ogni},scale=640:-2", "-q:v", "3",
            os.path.join(tmp, "f_%05d.jpg"),
        ]
        risultato = subprocess.run(cmd, capture_output=True, text=True)
        if risultato.returncode != 0:
            errore(f"ffmpeg non è riuscito a estrarre i fotogrammi: {risultato.stderr.strip()}")
        file_tmp = sorted(f for f in os.listdir(tmp) if f.endswith(".jpg"))
        if not file_tmp:
            errore("nessun fotogramma estratto: il video è leggibile?")
        fotogrammi = []
        for k, nome in enumerate(file_tmp):
            dati = valuta(os.path.join(tmp, nome), cascata)
            if dati is None:
                continue
            dati["t"] = round(inizio + k * ogni, 2)
            fotogrammi.append(dati)

    punteggi(fotogrammi, cascata is not None)
    distanza_minima = max(2 * ogni, tratto / (a.quanti * 3.0))
    scelti = scegli(fotogrammi, a.quanti, distanza_minima)
    scelti.sort(key=lambda f: f["punteggio"], reverse=True)

    for i, f in enumerate(scelti, start=1):
        nome = f"{i:02d}_t{nome_tempo(f['t'])}.jpg"
        if estrai_piena_risoluzione(video, f["t"], os.path.join(cartella_candidati, nome)):
            f["file"] = nome
    scelti = [f for f in scelti if f.get("file")]
    if not scelti:
        errore("non sono riuscito a salvare i candidati a piena risoluzione")

    provino(scelti, cartella_candidati, os.path.join(cartella, "provino.jpg"))

    def pulito(f):
        return {k: v for k, v in f.items() if k != "hash"}

    with open(os.path.join(cartella, "fotogrammi.json"), "w", encoding="utf-8") as fh:
        json.dump({
            "video": video,
            "info": info,
            "intervallo": {"inizio": inizio, "fine": fine, "ogni": ogni},
            "rilevatore_volti": cascata is not None,
            "candidati": [dict(pulito(f), numero=i) for i, f in enumerate(scelti, start=1)],
            "tutti": [pulito(f) for f in sorted(fotogrammi, key=lambda x: x["t"])],
        }, fh, ensure_ascii=False, indent=1)

    print(f"\nCartella di lavoro: {cartella}")
    print(f"Provino: {os.path.join(cartella, 'provino.jpg')}")
    print("Candidati (dal migliore):")
    for i, f in enumerate(scelti, start=1):
        print(f"  #{i:<2} {formatta_tempo(f['t']):>9}  voto {f['punteggio']:.2f}  volti {len(f['volti'])}  candidati/{f['file']}")


if __name__ == "__main__":
    main()
