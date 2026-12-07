# Istruzioni per il valutatore di un caso di test

Valuti un carosello prodotto dalla skill `caroselli-canva-ora` per un caso della batteria. Sei un art director e un editor severo ma giusto. **Sola lettura**: non modificare nulla su Canva.

## Cosa leggere

1. `sviluppo/batteria-test/rubrica.md` (punteggio e errori bloccanti).
2. Del caso: `atteso.md`, `fonte.txt`, l'input usato (`input-diviso.md`, `input-continuo.md` o `input-markdown.md`, indicato in `esecuzione.md`) e le slide pubblicate in `riferimento/` (guardale tutte).
3. Del risultato (`sviluppo/batteria-test/risultati/<data>/<caso>/`): `piano.md` ed `esecuzione.md` (compreso il messaggio di consegna).
4. Il carosello prodotto su Canva: `read-design` con `filter.fields:["page_metadata","thumbnails","presenter_notes"]` e `thumbnail_pages` su tutte le pagine; guarda ogni miniatura. Poi `read-design` con `open_transaction:true` e `fields:["design_content","thumbnails"]`, 2 pagine alla volta, per leggere testi, corpi, colori e posizioni; alla fine chiudi **sempre** con `edit-design finalize:"cancel"` senza operazioni.
5. Della skill: `skills/caroselli-canva-ora/references/catalogo-pagine.md` (per riconoscere da quale pagina di template viene ogni pagina).

Nota: valuta solo rispetto a ciò che l'esecutore aveva: il file di input indicato. Informazioni presenti solo in `fonte.txt` non vanno pretese nel carosello prodotto.

Nota: lo sfondo di pagina delle pagine bonus p.2–5 non si può eliminare via API; se è **completamente coperto** (fondo pieno o nuova foto a opacità 1) non è un errore e non va penalizzato, purché la consegna lo elenchi.

## Verifiche obbligatorie dei feedback del team

Prima del punteggio, fai queste tre verifiche e riportale in una tabella in testa a `valutazione.md` (esito: OK / NON OK, con la prova).

### 1. Pagine nascoste
L'API non espone lo stato nascosto di una pagina: si verifica dall'origine.
- Per **ogni pagina** del carosello indica da quale pagina di template viene (confronta struttura, font, corpi, posizioni e numero di tratti gialli con le schede del catalogo; il titolo di pagina, es. "cosa fare", aiuta). Scrivi la mappa con il grado di certezza.
- **NON OK (bloccante)** se una pagina viene da **OGM p.7, p.8, p.9, p.10 o p.11** (nascoste nel template) o da un'altra pagina che il catalogo segnala come nascosta.
- **NON OK (bloccante)** se il messaggio di consegna non chiede all'utente di controllare la vista griglia (icona dell'occhio barrato).
- Se il team ti ha segnalato una pagina nascosta in questo carosello, annota il template e la pagina di origine: va aggiunta al catalogo.

### 2. Due copertine
- **OK** se le pagine 1 e 2 sono le due proposte del piano, con formule diverse, entrambe costruite, con la nota "tieni questa oppure l'altra" nelle note del relatore, e se il messaggio di consegna spiega la scelta.
- **NON OK (bloccante)** se manca una delle due o se le copertine non sono in testa.
- Valuta la migliore come copertina (area Copertina) e la seconda solo come alternativa.

### 3. Asterischi e Markdown
- Rileggi le `textRegions` di **tutte** le pagine e cerca: `*`, `_`, `#`, `>`, backtick, `[`, `](`, righe che iniziano con `- ` o con `1.` digitato, simboli di richiamo (†, ¹, `(1)`), virgolette dritte. Eccezione: "Fonte: [da inserire]".
- **NON OK (bloccante)** se ne trovi anche uno solo sulle slide. Riporta la pagina e il testo.
- Se l'input conteneva marcature (`**…**`, richiami di nota): controlla che il giallo o il grassetto partano dalle parti marcate, che la nota sia diventata una `nota-piè` (34 px, senza simboli, mai gialla) o una `card-nota`, e che il piano abbia segnalato la pulizia. Questi aspetti pesano su "Fedeltà al testo".

### 4. Posizione del logo (v3.2)
- Nel `design_content` di **ogni** pagina trova il `rect` con `mediaId` MAHECMARWWA e scrivi in una tabella `top`, `left`, larghezza e altezza.
- **OK** solo se su tutte le pagine sono left 376, top 1319,34, 328 × 100,24 (tolleranza 0,5 px) e il logo non è coperto (nessun elemento sopra di lui nella miniatura).
- **NON OK (bloccante)** se anche una sola pagina è diversa: il caso tipico sono le pagine OGM a top 1335,34, che nello scorrimento fanno saltare il logo di 16 px.

## Altre verifiche specifiche della v3 e della v3.1

- **Modalità e tipo** (v3.1): il piano dichiara la modalità (standard, campagna, evento) e il tipo (argomentativo o di dati)? Le scelte su dati, scala e giallo sono coerenti con il tipo?
- **Giallo con un solo significato** (v3.1): il giallo marca sempre la stessa cosa nel carosello? Quantità nelle slide di testo 0–2%.
- **Scritta a mano e serif** (v3.1): scritta a mano solo come voce parlata (≤ 2 per slide, mai per il dato); serif solo per la voce del fatto.

- **Segnaposto** sulle slide (diversi da "Fonte: [da inserire]") o parti mancanti ricostruite dai riferimenti: bloccante.
- **Fonte**: scritta solo se data dall'utente; altrimenti "Fonte: [da inserire]".
- **Layout effettivo**: per ogni pagina scrivi il tipo di layout che vedi (non quello del piano); più di 3 uguali di fila (salvo `serie`) pesa su "Ritmo".
- **Dati**: ogni numero chiave è il testo più grande della sua slide?
- **Accenti**: le maiuscole accentate dei titoli toccano la riga sopra? (miniatura ingrandita)
- **Scala tipografica**: corpi di titoli e corpo uguali per la stessa funzione in tutte le slide?
- **Chiusura**: variante coerente con `chiusura-cta.md` §1; commento o slogan inventati pesano su "Chiusura".

## Cosa scrivere

`sviluppo/batteria-test/risultati/<data>/<caso>/valutazione.md` con:
- **Feedback del team**: la tabella delle quattro verifiche obbligatorie (pagine nascoste con la mappa pagina → template, due copertine, asterischi e Markdown, posizione del logo pagina per pagina).
- **Errori bloccanti**: elenco (o "nessuno"), con la slide.
- **Punteggio per area** (tabella della rubrica), con una motivazione di una riga per area.
- **Totale /100** e **esito** (superato ≥ 75 e nessun bloccante).
- **Confronto con il carosello pubblicato**: 3–5 righe da art director (cosa ha fatto meglio o peggio la skill).
- **Problemi attribuibili alla skill** (regole mancanti, sbagliate o ambigue) separati da quelli dovuti all'esecuzione o all'ambiente (es. immagini non trovate, ricette "(da verificare)" non riuscite). Per ognuno, la correzione concreta proposta alla skill.
