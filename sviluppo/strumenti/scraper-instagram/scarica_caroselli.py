#!/usr/bin/env python3
"""Scarica i caroselli (post a più immagini) di un profilo Instagram, con le slide,
la caption e i metadati, nella struttura usata per il training della skill
caroselli-canva-ora:

    <uscita>/
      indice.csv, indice.md            elenco dei caroselli (slide, data, like, link)
      carosello-<shortcode>/
        immagini/slide-01.jpg ...      tutte le slide, nell'ordine
        post.md                        autore, link, data, numero di slide, like, caption
        testo.md                       bozza della trascrizione slide per slide
        metadati.json                  dati grezzi utili all'analisi

Si usa dal proprio computer, con una sessione Instagram salvata da instaloader
(vedi README.md). Scarica solo contenuti pubblici del profilo indicato, con pause
tra un post e l'altro.

Esempi:
    python3 scarica_caroselli.py --utente MIO_UTENTE
    python3 scarica_caroselli.py --utente MIO_UTENTE --min-slide 6 --dal 2026-01-01
    python3 scarica_caroselli.py --utente MIO_UTENTE --aggiorna --zip
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import shutil
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

PROFILO_PREDEFINITO = "ora__italia"


# ---------------------------------------------------------------------------
# Utilità pure (testabili senza rete)
# ---------------------------------------------------------------------------

def slide_del_post(post):
    """Elenco delle slide: dict con indice, tipo, url, testo alternativo."""
    alt = []
    try:  # testo alternativo automatico di Instagram, per slide (non sempre presente)
        edges = post._field("edge_sidecar_to_children", "edges")
        alt = [e.get("node", {}).get("accessibility_caption") for e in edges]
    except Exception:
        pass
    slide = []
    for i, nodo in enumerate(post.get_sidecar_nodes(), start=1):
        slide.append({
            "n": i,
            "video": bool(nodo.is_video),
            "url_immagine": nodo.display_url,
            "url_video": nodo.video_url if nodo.is_video else None,
            "testo_alternativo": alt[i - 1] if i - 1 < len(alt) else None,
        })
    return slide


def scrivi_post_md(cartella: Path, post, n_slide: int, profilo: str) -> None:
    d = post.date_utc.replace(tzinfo=timezone.utc)
    righe = [
        "# Post Instagram",
        "",
        f"- Autore: {profilo}",
        f"- Link: https://www.instagram.com/p/{post.shortcode}/",
        f"- Data di pubblicazione: {d.astimezone().strftime('%d/%m/%Y %H:%M')} ({d.isoformat()})",
        f"- Data di consultazione: {date.today().strftime('%d/%m/%Y')}",
        f"- Numero totale di slide: {n_slide}",
        f"- Like: {valore(lambda: post.likes)}",
        f"- Commenti: {valore(lambda: post.comments)}",
        "",
        "## Caption integrale",
        "",
        (post.caption or "(nessuna caption)").strip(),
        "",
    ]
    (cartella / "post.md").write_text("\n".join(righe), encoding="utf-8")


def scrivi_testo_md(cartella: Path, slide: list[dict]) -> None:
    """Bozza da completare: per ogni slide il testo alternativo di Instagram, se c'è."""
    righe = [
        "<!-- Bozza generata dallo scraper. Il testo delle slide va trascritto guardando le immagini:",
        "     il 'testo alternativo' è quello automatico di Instagram, spesso incompleto. -->",
        "",
    ]
    for s in slide:
        righe.append(f"Slide {s['n']}")
        if s["video"]:
            righe.append("[slide video]")
        alt = (s.get("testo_alternativo") or "").strip()
        righe.append(f"[testo alternativo di Instagram: {alt}]" if alt else "[da trascrivere]")
        righe.append("")
    (cartella / "testo.md").write_text("\n".join(righe), encoding="utf-8")


def valore(f, predefinito=""):
    try:
        v = f()
        return predefinito if v is None else v
    except Exception:
        return predefinito


def carosello_completo(cartella: Path, n_slide: int) -> bool:
    imm = cartella / "immagini"
    if not (cartella / "post.md").exists() or not imm.exists():
        return False
    return len([p for p in imm.iterdir() if p.name.startswith("slide-")]) >= n_slide


def scrivi_indice(uscita: Path, righe: list[dict]) -> None:
    righe = sorted(righe, key=lambda r: r["data"], reverse=True)       # più recenti prima…
    righe = sorted(righe, key=lambda r: int(r["slide"]), reverse=True)  # …a parità di lunghezza
    campi = ["shortcode", "data", "slide", "like", "commenti", "link", "cartella", "inizio_caption"]
    with open(uscita / "indice.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campi)
        w.writeheader()
        for r in righe:
            w.writerow({k: r.get(k, "") for k in campi})
    md = ["# Caroselli scaricati", "",
          f"Aggiornato il {date.today().strftime('%d/%m/%Y')}: {len(righe)} caroselli, dal più lungo.", "",
          "| Slide | Data | Like | Commenti | Inizio caption | Cartella |",
          "|---|---|---|---|---|---|"]
    for r in righe:
        cap = str(r.get("inizio_caption", "")).replace("|", "/")
        md.append(f"| {r['slide']} | {r['data']} | {r['like']} | {r['commenti']} | {cap} | "
                  f"[{r['cartella']}]({r['cartella']}/post.md) |")
    (uscita / "indice.md").write_text("\n".join(md) + "\n", encoding="utf-8")


def leggi_indice(uscita: Path) -> dict[str, dict]:
    p = uscita / "indice.csv"
    if not p.exists():
        return {}
    with open(p, encoding="utf-8") as f:
        return {r["shortcode"]: r for r in csv.DictReader(f)}


# ---------------------------------------------------------------------------
# Download
# ---------------------------------------------------------------------------

def salva_carosello(L, post, uscita: Path, profilo: str, con_video: bool) -> dict:
    slide = slide_del_post(post)
    cartella = uscita / f"carosello-{post.shortcode}"
    imm = cartella / "immagini"
    imm.mkdir(parents=True, exist_ok=True)
    data = post.date_utc
    for s in slide:
        base = imm / f"slide-{s['n']:02d}"
        # Per le slide video si salva sempre l'anteprima; il video solo con --video.
        if not any(imm.glob(base.name + ".*")):
            L.download_pic(str(base), s["url_immagine"], data)
        if s["video"] and con_video and s["url_video"] and not any(imm.glob(base.name + "-video.*")):
            L.download_pic(str(base) + "-video", s["url_video"], data)
    scrivi_post_md(cartella, post, len(slide), profilo)
    if not (cartella / "testo.md").exists():  # non sovrascrivere una trascrizione già fatta
        scrivi_testo_md(cartella, slide)
    meta = {
        "shortcode": post.shortcode,
        "link": f"https://www.instagram.com/p/{post.shortcode}/",
        "data_utc": post.date_utc.replace(tzinfo=timezone.utc).isoformat(),
        "slide": len(slide),
        "like": valore(lambda: post.likes, None),
        "commenti": valore(lambda: post.comments, None),
        "caption": post.caption,
        "hashtag": valore(lambda: post.caption_hashtags, []),
        "fissato": valore(lambda: post.is_pinned, None),
        "slide_dettaglio": slide,
    }
    (cartella / "metadati.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return riga_indice(meta, cartella.name)


def riga_indice(meta: dict, nome_cartella: str) -> dict:
    cap = (meta.get("caption") or "").strip().replace("\n", " ")
    return {
        "shortcode": meta["shortcode"],
        "data": meta["data_utc"][:10],
        "slide": meta["slide"],
        "like": meta.get("like") if meta.get("like") is not None else "",
        "commenti": meta.get("commenti") if meta.get("commenti") is not None else "",
        "link": meta["link"],
        "cartella": nome_cartella,
        "inizio_caption": cap[:80] + ("…" if len(cap) > 80 else ""),
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Scarica i caroselli di un profilo Instagram per il training della skill.")
    ap.add_argument("--profilo", default=PROFILO_PREDEFINITO, help="profilo da scaricare (predefinito: ora__italia)")
    ap.add_argument("--utente", help="il TUO nome utente Instagram, con sessione già salvata da `instaloader --login`")
    ap.add_argument("--uscita", default="caroselli-ora", help="cartella di destinazione (predefinita: ./caroselli-ora)")
    ap.add_argument("--min-slide", type=int, default=2, help="numero minimo di slide (predefinito 2; per i caroselli lunghi usa 5 o 6)")
    ap.add_argument("--dal", help="solo post da questa data (AAAA-MM-GG)")
    ap.add_argument("--al", help="solo post fino a questa data (AAAA-MM-GG)")
    ap.add_argument("--max", type=int, default=0, help="fermati dopo N caroselli scaricati (0 = nessun limite)")
    ap.add_argument("--aggiorna", action="store_true", help="fermati quando trovi 3 caroselli già scaricati di fila (per gli aggiornamenti)")
    ap.add_argument("--pausa", type=float, default=4.0, help="secondi di pausa media tra un carosello e l'altro (predefinito 4)")
    ap.add_argument("--video", action="store_true", help="scarica anche i video delle slide video (di norma solo l'anteprima)")
    ap.add_argument("--zip", action="store_true", help="alla fine crea <uscita>.zip")
    a = ap.parse_args(argv)

    try:
        import instaloader
    except ImportError:
        print("Manca instaloader: installa con  python3 -m pip install instaloader", file=sys.stderr)
        return 2

    dal = datetime.fromisoformat(a.dal) if a.dal else None
    al = datetime.fromisoformat(a.al + "T23:59:59") if a.al else None
    uscita = Path(a.uscita).expanduser().resolve()
    uscita.mkdir(parents=True, exist_ok=True)

    L = instaloader.Instaloader(quiet=True, download_pictures=True, download_videos=False,
                                save_metadata=False, compress_json=False)
    if a.utente:
        try:
            L.load_session_from_file(a.utente)
        except FileNotFoundError:
            print(f"Sessione di {a.utente} non trovata. Prima esegui:  instaloader --login {a.utente}", file=sys.stderr)
            return 2
    else:
        print("Attenzione: senza --utente Instagram di solito blocca il download dopo pochi post.", file=sys.stderr)

    indice = leggi_indice(uscita)
    profilo = instaloader.Profile.from_username(L.context, a.profilo)
    print(f"Profilo {a.profilo}: {profilo.mediacount} post. Destinazione: {uscita}")

    scaricati = gia_presenti_di_fila = esaminati = 0
    try:
        for post in profilo.get_posts():
            esaminati += 1
            d = post.date_utc
            if al and d > al:
                continue
            if dal and d < dal:
                if valore(lambda: post.is_pinned, False):
                    continue  # i post fissati compaiono per primi anche se vecchi
                break  # i post arrivano dal più recente: oltre la data minima si può smettere
            if post.typename != "GraphSidecar" or post.mediacount < a.min_slide:
                continue
            cartella = uscita / f"carosello-{post.shortcode}"
            if carosello_completo(cartella, post.mediacount):
                gia_presenti_di_fila += 1
                if a.aggiorna and gia_presenti_di_fila >= 3:
                    print("Trovati 3 caroselli già scaricati di fila: aggiornamento finito.")
                    break
                continue
            gia_presenti_di_fila = 0
            print(f"[{scaricati + 1}] {d:%Y-%m-%d} {post.shortcode}: {post.mediacount} slide")
            riga = salva_carosello(L, post, uscita, a.profilo, a.video)
            indice[post.shortcode] = riga
            scrivi_indice(uscita, list(indice.values()))  # salva a ogni passo: si può interrompere
            scaricati += 1
            if a.max and scaricati >= a.max:
                break
            time.sleep(a.pausa * random.uniform(0.6, 1.4))
    except KeyboardInterrupt:
        print("\nInterrotto: quello che è stato scaricato resta; rilancia lo stesso comando per continuare.")
    except Exception as e:  # rate limit, sessione scaduta, rete
        print(f"\nInterrotto da Instagram o dalla rete: {e}\n"
              "Aspetta qualche ora e rilancia lo stesso comando: riprende da dove si era fermato.", file=sys.stderr)

    scrivi_indice(uscita, list(indice.values()))
    print(f"Post esaminati: {esaminati}; caroselli nuovi: {scaricati}; totale in indice: {len(indice)}.")
    print(f"Indice: {uscita / 'indice.md'}")
    if a.zip:
        z = shutil.make_archive(str(uscita), "zip", root_dir=uscita.parent, base_dir=uscita.name)
        print(f"Archivio: {z}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
