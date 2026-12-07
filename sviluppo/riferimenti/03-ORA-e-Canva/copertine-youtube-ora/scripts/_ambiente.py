"""Fa girare gli script con l'ambiente Python della skill (.venv), se esiste.

Su macOS il Python di Homebrew non permette di installare librerie nel sistema.
Per questo le librerie della skill stanno in un ambiente separato:
<cartella della skill>/.venv. Qualunque Python lanci lo script (python3,
python…), lo script si riavvia da solo con quello di .venv, se c'è.
Se .venv non c'è, lo script continua con il Python che lo ha lanciato.
Per disattivare il riavvio: COPERTINE_NO_VENV=1.
"""
import os
import sys


def cartella_venv():
    skill = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(skill, ".venv")


def python_venv():
    base = cartella_venv()
    for relativo in (os.path.join("bin", "python"), os.path.join("Scripts", "python.exe")):
        percorso = os.path.join(base, relativo)
        if os.path.exists(percorso):
            return percorso
    return None


def in_venv():
    return os.path.realpath(sys.prefix) == os.path.realpath(cartella_venv())


def usa_ambiente_della_skill(script):
    if os.environ.get("COPERTINE_NO_VENV") or os.environ.get("COPERTINE_IN_VENV"):
        return
    py = python_venv()
    if not py or in_venv():
        return
    os.environ["COPERTINE_IN_VENV"] = "1"
    try:
        os.execv(py, [py, os.path.abspath(script)] + sys.argv[1:])
    except OSError as exc:
        print(f"Nota: non riesco a usare {py} ({exc}); continuo con {sys.executable}", file=sys.stderr)
