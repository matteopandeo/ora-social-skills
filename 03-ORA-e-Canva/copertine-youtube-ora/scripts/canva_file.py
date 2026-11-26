#!/usr/bin/env python3
"""Carica un file locale su Canva e scarica i file esportati da Canva.

Uso:
    python canva_file.py carica FILE --url UPLOAD_URL
    python canva_file.py scarica URL --out FILE

carica:  UPLOAD_URL è l'indirizzo restituito dallo strumento Canva
         "create-upload-url". Vale per un solo caricamento e scade presto:
         se il caricamento fallisce, chiedine uno nuovo. Lo script invia il file
         così com'è (POST, Content-Type: application/octet-stream) e stampa la
         risposta di Canva, che contiene gli ID da usare negli altri strumenti.
scarica: URL è l'indirizzo restituito da "export-design". Lo script salva il
         file e avvisa se supera i 2 MB, il limite di YouTube per le miniature.

Usa solo la libreria standard di Python.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

LIMITE_YOUTUBE = 2 * 1024 * 1024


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
        print("L'indirizzo vale una sola volta: chiedine uno nuovo a create-upload-url e riprova.", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"ERRORE di rete: {exc.reason}", file=sys.stderr)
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
    dimensione = os.path.getsize(destinazione)
    print(f"Salvato {destinazione} ({dimensione / 1024:.0f} KB)")
    if destinazione.lower().endswith((".jpg", ".jpeg", ".png")) and dimensione > LIMITE_YOUTUBE:
        print("ATTENZIONE: supera i 2 MB, YouTube non lo accetta come miniatura. "
              "Riesporta in JPG con qualità più bassa (es. 80).")
    return 0


def main():
    p = argparse.ArgumentParser(description="Carica file su Canva e scarica le esportazioni.")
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
