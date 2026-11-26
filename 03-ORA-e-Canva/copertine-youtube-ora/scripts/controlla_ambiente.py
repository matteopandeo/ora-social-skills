#!/usr/bin/env python3
"""Controlla che sul computer ci sia tutto il necessario per la skill.

Uso:
    python controlla_ambiente.py

Non installa niente: elenca cosa manca e stampa i comandi per installarlo.
Codice di uscita 0 se l'essenziale c'è, 1 se manca qualcosa di essenziale.
"""
import os as _os
import sys as _sys

_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from _ambiente import usa_ambiente_della_skill  # noqa: E402

usa_ambiente_della_skill(__file__)

import importlib
import os
import platform
import shutil
import subprocess
import sys


def versione_comando(cmd):
    try:
        out = subprocess.run([cmd, "-version"], capture_output=True, text=True, timeout=20)
        return (out.stdout or out.stderr).splitlines()[0]
    except Exception as exc:  # noqa: BLE001
        return f"errore: {exc}"


def prova_modulo(nome):
    try:
        mod = importlib.import_module(nome)
        return True, getattr(mod, "__version__", "?")
    except Exception as exc:  # noqa: BLE001
        return False, str(exc).splitlines()[0]


def cascata_volti():
    """Restituisce il percorso del rilevatore di volti di OpenCV, se c'è."""
    candidati = []
    env = os.environ.get("HAAR_CASCADE")
    if env:
        candidati.append(env)
    try:
        import cv2  # noqa: WPS433

        base = getattr(getattr(cv2, "data", None), "haarcascades", None)
        if base:
            candidati.append(os.path.join(base, "haarcascade_frontalface_default.xml"))
    except Exception:  # noqa: BLE001
        pass
    for percorso in candidati:
        if percorso and os.path.exists(percorso):
            return percorso
    return None


def main():
    from _ambiente import in_venv

    sistema = platform.system()
    print(f"Sistema: {sistema} {platform.release()}  |  Python {sys.version.split()[0]}")
    print(f"Python in uso: {sys.executable}" + ("  (ambiente della skill)" if in_venv() else ""))
    manca_essenziale = False

    if sys.version_info < (3, 9):
        print("✗ Serve Python 3.9 o più recente.")
        manca_essenziale = True

    print("\nProgrammi")
    for cmd in ("ffmpeg", "ffprobe"):
        percorso = shutil.which(cmd)
        if percorso:
            print(f"✓ {cmd}: {versione_comando(cmd)}")
        else:
            print(f"✗ {cmd}: non trovato")
            manca_essenziale = True

    print("\nLibrerie Python")
    essenziali = {"numpy": "numpy", "cv2": "opencv-python", "PIL": "pillow"}
    mancanti_pip = []
    for modulo, pacchetto in essenziali.items():
        ok, info = prova_modulo(modulo)
        print(("✓ " if ok else "✗ ") + f"{pacchetto}: {info}")
        if not ok:
            mancanti_pip.append(pacchetto)
            manca_essenziale = True

    ok_fw, info_fw = prova_modulo("faster_whisper")
    print(("✓ " if ok_fw else "– ") + f"faster-whisper (facoltativo, per trascrivere): {info_fw if ok_fw else 'non installato'}")
    if ok_fw:
        try:
            import ctranslate2  # noqa: WPS433

            gpu = ctranslate2.get_cuda_device_count()
            print(f"  scheda video NVIDIA utilizzabile: {'sì' if gpu else 'no (userà il processore, più lento)'}")
        except Exception:  # noqa: BLE001
            pass

    haar = cascata_volti()
    print(("✓ " if haar else "– ") + "rilevatore di volti di OpenCV: " + (haar or "non trovato (i fotogrammi verranno valutati senza volti)"))

    print("\nCosa installare")
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        if sistema == "Darwin":
            print("  ffmpeg:  brew install ffmpeg      (serve Homebrew: https://brew.sh)")
        elif sistema == "Windows":
            print("  ffmpeg:  winget install Gyan.FFmpeg   (poi chiudi e riapri il terminale)")
        else:
            print("  ffmpeg:  sudo apt install ffmpeg")
    pip_da_installare = list(mancanti_pip)
    if not ok_fw:
        pip_da_installare.append("faster-whisper")
    from _ambiente import cartella_venv, in_venv, python_venv

    venv = cartella_venv()
    if pip_da_installare:
        if python_venv() and in_venv():
            print(f'  Python:  "{sys.executable}" -m pip install ' + " ".join(pip_da_installare))
        elif sistema == "Darwin":
            print("  Python (ambiente separato per la skill, un comando alla volta):")
            print("    brew install python@3.12")
            print(f'    "$(brew --prefix python@3.12)/bin/python3.12" -m venv "{venv}"')
            print(f'    "{os.path.join(venv, "bin", "python")}" -m pip install opencv-python numpy pillow faster-whisper')
        else:
            print(f'  Python:  "{sys.executable}" -m pip install ' + " ".join(pip_da_installare))
    if not pip_da_installare and shutil.which("ffmpeg"):
        print("  niente, è tutto a posto.")

    if manca_essenziale:
        print("\nManca qualcosa di essenziale: installalo prima di estrarre i fotogrammi.")
        return 1
    print("\nPronto.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
