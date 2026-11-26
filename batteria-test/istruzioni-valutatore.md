# Istruzioni per il valutatore di un caso di test

Valuti un carosello prodotto dalla skill `caroselli-canva-ora` per un caso della batteria. Sei un art director e un editor severo ma giusto. **Sola lettura**: non modificare nulla su Canva.

## Cosa leggere

1. `batteria-test/rubrica.md` (punteggio e errori bloccanti).
2. Del caso: `atteso.md`, `fonte.txt`, l'input usato (`input-diviso.md` o `input-continuo.md`, indicato in `esecuzione.md`) e le slide pubblicate in `riferimento/` (guardale tutte).
3. Del risultato (`batteria-test/risultati/<data>/<caso>/`): `piano.md` ed `esecuzione.md`.
4. Il carosello prodotto su Canva: `read-design` con `filter.fields:["page_metadata","thumbnails"]` e `thumbnail_pages` su tutte le pagine; guarda ogni miniatura. Se alcune miniature non sono ancora disponibili, usa `read-design` con `open_transaction:true` e `fields:["design_content","thumbnails"]` 2 pagine alla volta e poi chiudi **sempre** con `edit-design finalize:"cancel"`. Per verificare il testo puoi leggere `design_content`.

Nota: valuta solo rispetto a ciò che l'esecutore aveva: il file di input indicato. Informazioni presenti solo in `fonte.txt` (per esempio fonti citate nella descrizione del post) non vanno pretese nel carosello prodotto.

Nota: lo sfondo di pagina delle pagine bonus p.2–5 non si può eliminare via API; se è **completamente coperto** (rettangolo nero + nuova foto) non è un errore e non va penalizzato.

Nota: il carosello di test ha **due copertine** in testa (le due proposte del piano): valuta la migliore delle due come copertina e la seconda solo come alternativa.

## Cosa scrivere

`batteria-test/risultati/<data>/<caso>/valutazione.md` con:
- **Errori bloccanti**: elenco (o "nessuno"), con la slide.
- **Punteggio per area** (tabella della rubrica), con una motivazione di una riga per area.
- **Totale /100** e **esito** (superato ≥ 75 e nessun bloccante).
- **Confronto con il carosello pubblicato**: 3–5 righe da art director (cosa ha fatto meglio o peggio la skill).
- **Problemi attribuibili alla skill** (regole mancanti, sbagliate o ambigue) separati da quelli dovuti all'esecuzione o all'ambiente (es. immagini non trovate). Per ognuno, la correzione concreta proposta alla skill.
