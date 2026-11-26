#!/usr/bin/env python3
"""Carica su Canva le immagini locali dell'utente e scarica le slide esportate.

Uso:
    python3 canva_file.py carica FILE --url UPLOAD_URL
    python3 canva_file.py scarica URL --out FILE

carica:  UPLOAD_URL è l'indirizzo restituito dallo strumento Canva
         "create-upload-url". Vale per UN solo caricamento e scade dopo circa
         30 minuti: se il caricamento fallisce, chiedine uno nuovo. Lo script
         invia il file così com'è (POST, Content-Type: application/octet-stream)
         e stampa la risposta di Canva, che contiene l'ID dell'immagine (MA…)
         da usare con update_fill.
scarica: URL è uno degli indirizzi restituiti da "export-design" (uno per
         pagina). Lo script salva il file nel percorso indicato.

Serve che il computer raggiunga www.canva.com (upload) ed
export-download.canva.com (download). Negli ambienti cloud con rete limitata
questi host vanno abilitati nelle impostazioni di rete dell'ambiente.

Deriva da copertine-youtube-ora/scripts/canva_file.py. Usa solo la libreria
standard di Python.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def carica(percorso, url):
    if not os.path.exists(percorso):
        print(f"ERRORE: il file non esiste: {percorso}", file=sys.stderr)
        return 1
    with open(percorso, "rb") as fh:
        dati = fh.read()
    richiesta = urllib.request.Request(
        url, data=dati, method="POST",
        headers={"Content-Type": "application/octet-stream"},
    )
    print(f"Carico {os.path.basename(percorso)} ({len(dati) / 1024:.0f} KB)…", flush=True)
    try:
        with urllib.request.urlopen(richiesta, timeout=300) as risposta:
            corpo = risposta.read().decode("utf-8", errors="replace")
            print(f"Risposta {risposta.status}:")
    except urllib.error.HTTPError as exc:
        corpo = exc.read().decode("utf-8", errors="replace")
        print(f"ERRORE {exc.code}: {corpo}", file=sys.stderr)
        print("L'indirizzo vale una sola volta: chiedine uno nuovo a create-upload-url e riprova.",
              file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"ERRORE di rete: {exc.reason}", file=sys.stderr)
        print("Se sei in un ambiente cloud, probabilmente www.canva.com non è tra gli host consentiti.",
              file=sys.stderr)
        return 1
    try:
        print(json.dumps(json.loads(corpo), ensure_ascii=False, indent=2))
    except json.JSONDecodeError:
        print(corpo)
    return 0


def scarica(url, destinazione):
    destinazione = os.path.abspath(destinazione)
    os.makedirs(os.path.dirname(destinazione), exist_ok=True)
    try:
        with urllib.request.urlopen(url, timeout=300) as risposta, open(destinazione, "wb") as fh:
            fh.write(risposta.read())
    except urllib.error.URLError as exc:
        print(f"ERRORE nello scaricare: {exc}", file=sys.stderr)
        return 1
    print(f"Salvato {destinazione} ({os.path.getsize(destinazione) / 1024:.0f} KB)")
    return 0


def main():
    p = argparse.ArgumentParser(description="Carica immagini su Canva e scarica le slide esportate.")
    sotto = p.add_subparsers(dest="comando", required=True)
    pc = sotto.add_parser("carica")
    pc.add_argument("file")
    pc.add_argument("--url", required=True)
    ps = sotto.add_parser("scarica")
    ps.add_argument("url")
    ps.add_argument("--out", required=True)
    a = p.parse_args()
    if a.comando == "carica":
        return carica(a.file, a.url)
    return scarica(a.url, a.out)


if __name__ == "__main__":
    sys.exit(main())
