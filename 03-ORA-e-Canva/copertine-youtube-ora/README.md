# Copertine YouTube ORA! — installazione e uso con Claude Code

Questa skill insegna a Claude Code a fare le copertine YouTube di ORA! partendo da un video che hai sul computer. Claude estrae i fotogrammi migliori, trascrive l'audio, ti propone formato e titoli, monta la copertina su Canva sul template ORA e salva il JPG accanto al video.

## 1. Installazione (una volta sola)

**a. Copia la cartella della skill**

Estrai lo zip e metti la cartella `copertine-youtube-ora` (quella che contiene `SKILL.md`) qui:

- Mac: `~/.claude/skills/copertine-youtube-ora/`
- Windows: `C:\Users\<il tuo nome>\.claude\skills\copertine-youtube-ora\`

Se la cartella `skills` non esiste, creala. La cartella `.claude` è nascosta: sul Mac si vede nel Finder con Cmd+Maiusc+. (punto).

**b. Installa ffmpeg e le librerie Python**

Mac (serve [Homebrew](https://brew.sh)). Le librerie vanno in un ambiente separato, dentro la cartella della skill: il Python di Homebrew non permette di installarle nel sistema. Gli script lo usano da soli. Un comando alla volta:
```
brew install ffmpeg
brew install python@3.12
"$(brew --prefix python@3.12)/bin/python3.12" -m venv ~/.claude/skills/copertine-youtube-ora/.venv
~/.claude/skills/copertine-youtube-ora/.venv/bin/python -m pip install --upgrade pip
~/.claude/skills/copertine-youtube-ora/.venv/bin/python -m pip install opencv-python numpy pillow faster-whisper
```

Windows (da PowerShell):
```
winget install Gyan.FFmpeg
python -m pip install opencv-python numpy pillow faster-whisper
```
Dopo l'installazione di ffmpeg chiudi e riapri il terminale.

`faster-whisper` serve per trascrivere l'audio. La prima trascrizione scarica il modello, circa 500 MB.

**c. Collega Canva a Claude Code**

Apri Claude Code e scrivi `/mcp`. Se Canva non compare nell'elenco, esci da Claude Code e aggiungilo dal terminale:
```
claude mcp add --transport http canva https://mcp.canva.com/mcp
```
Poi riapri Claude Code, scrivi `/mcp`, scegli Canva e accedi. Usa **lo stesso account Canva** in cui c'è il template.

**d. Controllo finale**

In Claude Code scrivi: `controlla se la skill delle copertine YouTube ha tutto quello che le serve`. Claude esegue lo script di controllo e ti dice se manca qualcosa.

## 2. Uso di tutti i giorni

1. Apri il terminale **nella cartella del video**:
   - Mac: tasto destro sulla cartella → Servizi → Nuovo terminale nella cartella;
   - Windows: nella cartella, tasto destro → Apri nel terminale.
2. Scrivi `claude` e premi Invio.
3. Chiedi la copertina, per esempio:
   - `fammi la copertina YouTube per intervista_boldrin.mp4`
   - `copertina per pensieri_novembre.mov, è un Pensieri del segretario sulla legge elettorale`
   - `copertina per rossoenero_12nov.mp4: Michele Boldrin ospite a Rosso&Nero, l'altro ospite è della Lega`
   - `fai le copertine di tutti i video in questa cartella`
4. Claude analizza il video e ti propone formato, 2–3 titoli e i fotogrammi migliori. Puoi aprire `provino.jpg` nella cartella `<video>_copertina` per vederli. Rispondi con la tua scelta, per esempio "titolo 2, fotogramma 4", oppure "vai tu".
5. Alla fine trovi:
   - la copertina modificabile su Canva, nella cartella post prodotti;
   - il file `<video>_copertina.jpg` accanto al video, pronto da caricare su YouTube;
   - `<video>_copertina_anteprima.png`, che mostra come appare in piccolo.

Più dettagli dai, meno domande ti fa: chi compare, la trasmissione, il tema.

## 3. Cosa c'è nella cartella

- `SKILL.md`: le istruzioni per Claude.
- `references/stile-copertine-yt.md`: colori, font, i 10 formati con le misure, come scrivere i titoli, checklist.
- `references/canva-protocollo.md`: come lavorare con Canva senza errori.
- `references/analisi-archivio.md`: l'analisi delle 119 copertine esistenti.
- `scripts/`: gli script che lavorano sul tuo computer. Puoi usarli anche da soli; ognuno spiega come con `--help`.
- `dati/persone.json`: le persone ricorrenti con le loro foto già scontornate. Si riempie col tempo.

## 4. Su Canva

- Template: "TEMPLATE copertine YouTube – formati ORA", nella cartella template. **Non rinominarlo e non cancellarlo**: la skill lo trova tramite il suo ID. Se ne fai uno nuovo, aggiorna l'ID in `SKILL.md`.
- Ogni copertina finisce nella cartella post prodotti, con il titolo "Copertina YT – … – data".
- Se nasce un formato nuovo, aggiungi la pagina al template e chiedi a Claude di aggiornare il catalogo in `references/stile-copertine-yt.md`.
