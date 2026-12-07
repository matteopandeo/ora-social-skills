# Sviluppo delle skill

Questa cartella è per chi migliora le skill. Per usarle basta il [README](../README.md) principale.

| Cartella | Contenuto |
|---|---|
| [`batteria-test/`](batteria-test/) | 14 casi di test (caroselli pubblicati trasformati in input + risultato atteso), rubrica di valutazione, istruzioni per esecutore e valutatore, risultati delle batterie |
| [`riferimenti/analisi-discovery/`](riferimenti/analisi-discovery/) | report della fase di discovery della skill caroselli (template, CTA, prove tecniche) |
| [`riferimenti/03-ORA-e-Canva/`](riferimenti/03-ORA-e-Canva/) | copie di riferimento di altre skill del team (ora-canva, copertine-youtube-ora) e di skill Canva generiche: non mantenute qui |
| [`strumenti/scraper-instagram/`](strumenti/scraper-instagram/) | script che scarica i caroselli di @ora__italia per il training |
| [`strumenti/crea-zip.sh`](strumenti/crea-zip.sh) | rigenera gli zip installabili in `scarica/` |

## Come si pubblica una nuova versione di una skill

1. Modifica i file in `skills/<nome>/`. Non toccare le cartelle `.claude/skills/` e `.agents/skills/`: sono collegamenti alle stesse cartelle.
2. Prova la modifica con la **batteria di test** ([`batteria-test/README.md`](batteria-test/README.md)): almeno la batteria rapida, valutata con la rubrica.
3. Registra le novità nel `CHANGELOG.md` della skill e aggiorna il numero di versione nel titolo del `SKILL.md`.
4. Rigenera gli zip:
   ```bash
   bash sviluppo/strumenti/crea-zip.sh
   ```
5. **Congela la versione**: copia `scarica/<nome>.zip` in `scarica/versioni/<nome>-vX.Y.zip` e aggiungi la riga alla tabella delle versioni del README principale.
6. Apri una pull request: mai direttamente su `main`.

## Regole per scrivere una skill

- `SKILL.md` con `name` e `description` (massimo 1024 caratteri) nell'intestazione: la descrizione dice all'assistente **quando** usarla.
- Le istruzioni lunghe vanno nei file di `references/`, richiamate dal `SKILL.md` nel momento in cui servono.
- Niente segreti né dati personali nei file: il repository viene condiviso.
- Testi in italiano, diretti, con esempi concreti presi dai caroselli pubblicati.
