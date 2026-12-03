# Scraper dei caroselli Instagram di ORA!

Scarica dal profilo [@ora__italia](https://www.instagram.com/ora__italia/) tutti i **caroselli** (post a più immagini), con le slide in alta risoluzione, la caption, like, commenti e data. I file finiscono nella stessa struttura della cartella di training v3, pronti per allenare la skill `caroselli-canva-ora`.

Si usa **dal tuo computer**: Instagram chiede un account collegato e blocca le connessioni da server e ambienti cloud.

## 1. Installazione (una volta)

Sul Mac con Python di Homebrew `pip install` diretto è bloccato ("externally-managed-environment"): si usa un ambiente virtuale. Nel Terminale, un comando alla volta:

```bash
python3 -m venv ~/ora-scraper
```

```bash
source ~/ora-scraper/bin/activate
```

```bash
pip install instaloader
```

Poi salva la sessione del tuo account Instagram, scrivendo il **tuo** nome utente al posto di `TUO_UTENTE` (chiede password ed eventuale codice a due fattori; la password non viene salvata, solo la sessione):

```bash
instaloader --login TUO_UTENTE
```

Usa il tuo account personale o quello del team, non quello di ORA!, per non rischiare blocchi temporanei su di esso.

Il repository è privato: scarica `scarica_caroselli.py` da GitHub (pulsante "Download raw file") e mettilo in `~/ora-scraper`. Ogni volta che apri un nuovo Terminale, riattiva l'ambiente con `source ~/ora-scraper/bin/activate`.

## 2. Scaricare i caroselli

Dalla cartella `~/ora-scraper`, con l'ambiente attivo:

```bash
python3 scarica_caroselli.py --utente TUO_UTENTE --min-slide 5 --uscita ~/Desktop/caroselli-ora
```

| Opzione | Cosa fa |
|---|---|
| `--min-slide 5` | solo i caroselli con almeno 5 slide (i "long"); predefinito 2 = tutti i caroselli |
| `--dal 2026-01-01` / `--al 2026-11-30` | solo un periodo |
| `--max 30` | fermati dopo 30 caroselli (utile per una prima prova) |
| `--aggiorna` | per gli aggiornamenti: si ferma quando trova 3 caroselli già scaricati di fila |
| `--video` | scarica anche i video delle slide video (di norma solo l'anteprima) |
| `--pausa 4` | secondi medi di pausa tra un carosello e l'altro (alzala se Instagram blocca) |
| `--zip` | alla fine crea `caroselli-ora.zip`, da caricare in una sessione di Claude |
| `--profilo` | un altro profilo pubblico (predefinito `ora__italia`) |

Prima prova consigliata:

```bash
python3 scarica_caroselli.py --utente TUO_UTENTE --min-slide 5 --max 10
```

## 3. Cosa produce

```
caroselli-ora/
  indice.md / indice.csv         tutti i caroselli, dal più lungo: slide, data, like, commenti, link
  carosello-<codice>/
    immagini/slide-01.jpg …      le slide nell'ordine
    post.md                      autore, link, data, numero di slide, like, commenti, caption
    testo.md                     bozza della trascrizione slide per slide (con il testo alternativo di Instagram, se c'è)
    metadati.json                dati grezzi
```

- Il `testo.md` è una **bozza**: la trascrizione vera la fa Claude guardando le immagini durante l'analisi (se la completi tu, lo scraper non la sovrascrive).
- Si può **interrompere** in qualsiasi momento (Ctrl+C) e rilanciare lo stesso comando: riparte da dove era arrivato, senza riscaricare.
- Se Instagram risponde con un blocco ("Please wait a few minutes", 401, 429): aspetta qualche ora e rilancia, magari con `--pausa 8`.

## 4. Come passarli a Claude

Crea lo zip (`--zip`) e caricalo nella sessione, come la cartella di training v3. Per il training della skill servono soprattutto i caroselli lunghi con molti like: l'`indice.md` li mette in cima.

## Note

- Scarica solo contenuti pubblici del profilo indicato, a ritmo moderato. Usalo per lo studio interno del team: le slide restano materiale di ORA!.
- Collaudato offline con dati simulati il 03/12/2026 (instaloader 4.16); il primo uso reale sul Mac dirà se Instagram ha cambiato qualcosa. In quel caso aggiorna instaloader (`python3 -m pip install --user -U instaloader`).
