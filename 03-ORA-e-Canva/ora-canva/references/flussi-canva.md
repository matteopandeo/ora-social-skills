# Altri flussi Canva

Indice: 1. Modificare un design · 2. Feedback di design · 3. Brand check · 4. Applicare i commenti dei revisori · 5. Creazione in blocco · 6. Ridimensionare per i social · 7. Canva CLI

---

## 1. Modificare un design esistente
1. Risolvi il design e apri la transazione mostrando la miniatura.
2. Traduci la richiesta in operazioni. Se un `find_and_replace_text` può colpire più punti, chiedi quali. Per le eliminazioni, conferma prima cosa va eliminato.
3. Esegui le operazioni in un'unica chiamata, poi mostra l'anteprima e un elenco in parole semplici di cosa è cambiato.
4. Commit dopo approvazione, poi condividi il link.
5. Se la richiesta tocca cose impossibili via API (vedi `canva-api-protocollo.md`), dillo e indica come farle a mano nell'editor.

## 2. Feedback di design (sola lettura)
- Leggi miniature, testo e (con una transazione in sola lettura, poi `cancel`) posizioni, font e colori.
- Valuta: gerarchia visiva, layout e spaziature, testi e messaggio, coerenza, leggibilità e contrasto, accessibilità, adeguatezza al canale.
- Per le copertine ORA aggiungi sempre la checklist di `stile-copertine-reel.md` (bande vuote, centratura del titolo, font, etichette, livelli, logo).
- Formato della risposta: prima le priorità principali, poi pagina per pagina, ogni punto con gravità **High/Med/Low** e una correzione concreta. Chiudi con cosa funziona e con l'offerta di applicare le correzioni.
- Non modificare mai nulla.

## 3. Brand check (sola lettura)
- Riferimento: brand kit (`list-brand-kits`) **più** il sistema visivo ORA: giallo #ffd957, nero, bianco/#f1f1f1, Poppins Black + Spline Sans, logo ((ORA!)) nella posizione fissa.
- Se il brand kit non espone colori e font, non inventarli: usa i valori ORA qui sopra o chiedili. Quello che non è verificabile segnalo come "Non verificabile".
- Per ogni pagina controlla colore, tipografia, logo, tono dei testi e coerenza: "In linea / Fuori brand / Non verificabile", con il valore trovato e quello atteso.
- Offri di correggere quello che l'API permette (colore del testo, dimensione e peso). Font e sfondi vanno corretti a mano.
- Se manca il permesso brandkit:read, l'utente deve scollegare e ricollegare il connettore Canva.

## 4. Applicare i commenti dei revisori
1. `list-comments` più `list-replies` per ogni thread, e lettura del contenuto del design.
2. Classifica ogni thread: **Da fare** (interpretalo con generosità), **Manuale** (impossibile via API), **Risolto**. Chiedi chiarimenti solo per conflitti reali o riferimenti introvabili.
3. Presenta il piano e chiedi **una sola** approvazione.
4. Dopo l'approvazione: transazione, tutte le operazioni e commit, **senza chiedere di nuovo**. Poi mostra la miniatura.
5. Fornisci la checklist delle modifiche manuali (pagina, cosa cambiare, chi l'ha chiesto, passaggi da seguire).
6. Rispondi in ogni thread con `reply-to-comment`, indicando cosa è stato fatto.

## 5. Creazione in blocco da dati tabellari
1. Leggi i dati (file, tabella incollata, JSON) e mostra colonne, numero di righe e un'anteprima.
2. Scegli il brand template (`search-brand-templates`, dataset non vuoto) e leggine i campi (`get-brand-template-dataset`).
3. Proponi la corrispondenza tra colonne e campi e falla confermare. Per le immagini: se c'è una colonna con l'ID asset, usala; se ci sono URL, usa prima `upload-asset-from-url`; se non ci sono immagini, chiedi se saltare il campo.
4. Un `autofill-design` per riga, **in sequenza**, con un titolo descrittivo. Se una riga fallisce, continua con le altre.
5. Riepilogo finale con riuscite (con link) e fallite (con motivo). Sopra le 50 righe, avvisa prima e proponi una prova su 3 righe. Serve il piano Enterprise.

## 6. Ridimensionare per i social
Ogni `resize-design` crea un nuovo design e l'originale resta invariato. Elimina i formati doppi, mostra in anticipo quali formati creerai, esegui senza chiedere conferme intermedie e alla fine riporta una tabella con formato, dimensioni, stato e link di modifica.

| Formato | Dimensioni |
|---|---:|
| Instagram/Facebook feed verticale | 1080 × 1350 |
| Instagram/Facebook Story e Reel, TikTok, YouTube Short | 1080 × 1920 |
| LinkedIn / X / Facebook link orizzontale | 1200 × 627 (628 per X, 630 per Facebook se richiesti espressamente) |
| LinkedIn quadrato | 1200 × 1200 |
| Pinterest | 1000 × 1500 |
| YouTube video | 1920 × 1080 |
| Quadrato 1:1 | 1080 × 1080 |

"Tutti i canali" senza altre indicazioni: 1080×1350, 1080×1920, 1200×627, 1920×1080. "Tutti i formati": 9:16, 4:5, 1:1, 16:9.
Nota ORA: una copertina reel 1080×1920 ridimensionata a 1080×1440 o 1080×1350 deve tenere il titolo dentro la zona sicura; dopo il ridimensionamento, ricontrollalo.

## 7. Canva CLI (lavori programmatici)
- Verifica con `canva --version`. Serve Node.js v24 e npm v11; installa (`npm install -g @canva/cli@latest`) solo se l'utente lo approva. Login con `canva login` (in ambienti senza interfaccia: `--mode manual`). Non leggere né copiare mai il token.
- Non tirare a indovinare i comandi: usa `canva api --help`, `canva api <gruppo> <comando> --help` e `canva api describe ...`.
- Prima delle operazioni che modificano qualcosa, usa `--dry-run`. Controlla `ok` nella risposta; in caso di errore riporta `error.code` e `error.message`.
- Per i job asincroni, interroga lo stato con attese crescenti e fermati a `success` o `failed`.
- Questo flusso funziona solo dove c'è un terminale con accesso alla rete (Claude Code o Cowork).
