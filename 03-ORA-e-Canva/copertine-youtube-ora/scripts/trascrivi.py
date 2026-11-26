#!/usr/bin/env python3
"""Trascrive l'audio del video sul computer (nessun file esce dal PC).

Uso:
    python trascrivi.py VIDEO [--out CARTELLA] [--modello small] [--lingua it]
                        [--max-minuti N]

Modelli: tiny, base, small (predefinito), medium, large-v3.
Più grande = più preciso ma più lento. Senza scheda video NVIDIA conviene
"small"; per un video di un'ora "base" è molto più rapido e basta per i titoli.
La prima volta il modello viene scaricato (small: circa 500 MB).

Cosa produce in CARTELLA (predefinita: <video>_copertina accanto al video):
    trascrizione.txt           con i minuti, es. [12:34] testo
    trascrizione_semplice.txt  solo il testo, per una lettura veloce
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
import time


def errore(msg, codice=1):
    print(f"ERRORE: {msg}", file=sys.stderr)
    sys.exit(codice)


def mmss(sec):
    sec = int(sec)
    h, resto = divmod(sec, 3600)
    m, s = divmod(resto, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def main():
    p = argparse.ArgumentParser(description="Trascrive l'audio di un video in locale.")
    p.add_argument("video")
    p.add_argument("--out", help="cartella di lavoro (predefinita: <video>_copertina)")
    p.add_argument("--modello", default="small")
    p.add_argument("--lingua", default="it")
    p.add_argument("--max-minuti", type=float, help="trascrive solo i primi N minuti")
    a = p.parse_args()

    if not os.path.exists(a.video):
        errore(f"il video non esiste: {a.video}")
    if not shutil.which("ffmpeg"):
        errore("ffmpeg non è installato (vedi controlla_ambiente.py)")
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        errore("manca faster-whisper. Installa con: python -m pip install faster-whisper", codice=2)

    video = os.path.abspath(a.video)
    base = os.path.splitext(os.path.basename(video))[0]
    cartella = os.path.abspath(a.out or os.path.join(os.path.dirname(video), f"{base}_copertina"))
    os.makedirs(cartella, exist_ok=True)

    dispositivo, calcolo = "cpu", "int8"
    try:
        import ctranslate2

        if ctranslate2.get_cuda_device_count() > 0:
            dispositivo, calcolo = "cuda", "float16"
    except Exception:  # noqa: BLE001
        pass

    with tempfile.TemporaryDirectory() as tmp:
        audio = os.path.join(tmp, "audio.wav")
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "16000"]
        if a.max_minuti:
            cmd += ["-t", str(a.max_minuti * 60)]
        cmd += [audio]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0 or not os.path.exists(audio):
            errore(f"ffmpeg non ha estratto l'audio (il video ha una traccia audio?): {r.stderr.strip()}")

        print(f"Carico il modello '{a.modello}' su {dispositivo} (la prima volta lo scarica)…", flush=True)
        try:
            modello = WhisperModel(a.modello, device=dispositivo, compute_type=calcolo)
        except Exception as exc:  # noqa: BLE001
            errore(f"non riesco a caricare il modello: {exc}\n"
                   "La prima volta il modello si scarica da internet (Hugging Face): "
                   "controlla la connessione o un eventuale firewall aziendale e riprova.")

        inizio = time.time()
        segmenti, info = modello.transcribe(audio, language=a.lingua or None, vad_filter=True, beam_size=5)
        durata = getattr(info, "duration", 0) or 0
        righe, testo = [], []
        ultimo_avviso = 0.0
        for seg in segmenti:
            frase = seg.text.strip()
            if not frase:
                continue
            righe.append(f"[{mmss(seg.start)}] {frase}")
            testo.append(frase)
            if time.time() - ultimo_avviso > 15:
                quota = f" ({100 * seg.end / durata:.0f}%)" if durata else ""
                print(f"  …arrivato a {mmss(seg.end)}{quota}", flush=True)
                ultimo_avviso = time.time()

    with open(os.path.join(cartella, "trascrizione.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(righe) + "\n")
    with open(os.path.join(cartella, "trascrizione_semplice.txt"), "w", encoding="utf-8") as fh:
        fh.write(" ".join(testo) + "\n")

    minuti = (time.time() - inizio) / 60
    print(f"\nFatto in {minuti:.1f} min: {len(righe)} frasi.")
    print(f"Trascrizione: {os.path.join(cartella, 'trascrizione.txt')}")


if __name__ == "__main__":
    main()
