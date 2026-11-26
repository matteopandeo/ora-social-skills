---
name: "ora-canva"
description: "Metodo di lavoro completo di ORA! su Canva: creare post e soprattutto copertine dei reel Instagram (1080x1920) secondo il sistema visivo ORA (Poppins Black + Spline Sans, forme gialle #ffd957, logo ((ORA!)) in posizione fissa, zona sicura 1080x1440), partendo dai template; più modifica sicura dei design, feedback e brand check, applicazione dei commenti dei revisori, creazione in blocco da tabelle, ridimensionamento per i social e uso della Canva CLI. Usala SEMPRE quando l'utente scrive /post, chiede un post, una copertina, un reel, un titolo per un reel, un template, oppure vuole creare, modificare, controllare, ridimensionare o generare in blocco qualunque design Canva, anche se non nomina ORA o le regole di stile. Per i caroselli Instagram a più slide vale invece la skill caroselli-canva-ora."
---

# ORA! su Canva — metodo di lavoro unificato

Questa skill fonde la skill `/post` di ORA con le skill Canva dell'account (edit-design, design-feedback, brand-check, implement-feedback, bulk-create, resize-for-social-media, canva-cli) e con tutte le regole di stile concordate per le copertine dei reel.

## 1. Dove stanno le cose

| Cosa | Link | ID |
|---|---|---|
| Cartella **template** | https://canva.link/la46d2bi1qsywh9 | `FAHZ-UWrjSk` |
| Cartella **post prodotti** | https://canva.link/3ev01ups7gplgf7 | `FAHZ-Xyh_6Y` |
| Cartella **copertine reel** (archivio storico) | https://canva.link/5wz8tbj94adz0nu | `FAHDixkmoQ8` |
| Template "TEMPLATE copertine reel – forme gialle" | — | `DAHaQI4a_b8` |
| "MATRICE copertine reel ORA – definitive" (riferimento visivo, 64 copertine) | — | `DAHaQONCGZY` |

Regole:
- **Destinazione dei post: regola fissa.** Ogni post o copertina creato su richiesta dell'utente finisce **sempre** nella cartella post prodotti (`FAHZ-Xyh_6Y`), **a meno che l'utente non indichi espressamente un'altra cartella**. Fai lo spostamento con `move-item-to-folder` subito dopo la creazione, prima di modificarlo, così anche se il lavoro si interrompe il file è già al posto giusto. Nel messaggio finale scrivi sempre in quale cartella si trova. Le copie della prima creazione (`copy-design`, `create-design`) finiscono nella cartella principale finché non le sposti: non lasciarle lì.
- Prima di creare un post, elenca la cartella template e scegli da lì il template. Se non c'è un template adatto, chiedi all'utente invece di inventarne uno.
- I template non si modificano mai direttamente quando si produce un post: si lavora sempre su una **copia** (`copy-design`). Si modificano solo quando l'utente chiede esplicitamente di costruire o correggere il template.
- Ogni post creato da un template va spostato nella cartella post prodotti (`move-item-to-folder` → `FAHZ-Xyh_6Y`).
- I design originali dell'utente non si toccano: per leggerli usa transazioni in sola lettura e chiudile con `cancel`.

## 2. Copertine reel: regole essenziali

Le regole complete, con misure, livelli, forme e schemi di titolo, sono in `references/stile-copertine-reel.md`. Leggilo **prima** di creare o modificare qualsiasi copertina. In sintesi:

1. **Formato** 1080×1920. La griglia profilo di Instagram mostra solo il **1080×1440 centrale**, quindi le bande **0–240** e **1680–1920** restano vuote: niente testo, niente logo, niente elementi importanti.
2. **Metà verticale = y 960.** Il **titolo** sta tra 240 e 960 ed è centrato in quello spazio. La **persona** sta sotto, a mezzo busto, con la sommità della testa intorno a y 960. Il titolo può passare *leggermente* dietro la testa per dare profondità, ma resta sempre leggibile.
3. **Logo** ((ORA!)): asset `MAG0kt1aasU`, top 1576.46, left 428.08, 216×66.01. Va **sempre** in questo punto esatto.
4. **Font.** La keyword grande è **Poppins Black**, bianca e maiuscola. Tutto il resto è **Spline Sans Bold**.
5. **Etichette gialle** (testo nero con riempimento #ffd957): metti uno **spazio all'inizio e alla fine** di ogni riga e ruota la casella di **−0,5°**. **Mai due caselle con riempimento impilate una sull'altra**, perché il riempimento dell'una copre l'altra: se l'etichetta va su più righe, usa **una sola casella con l'a capo e interlinea 1.1**. Le etichette possono stare affiancate sulla stessa riga solo se non si toccano.
6. **Margini laterali.** Nessun testo deve arrivare ai bordi: lascia almeno **~80 px per lato** (il contenuto sta tra x 80 e x 1000). Se una keyword è troppo larga, rimpiccioliscila o mandala a capo.
7. **Interlinea molto stretta.** Il titolo è un corpo unico e compatto: le caselle si sovrappongono e non ci sono spazi vuoti tra le righe.
8. **Ordine dei livelli.** La keyword in Poppins sta *davanti* alle scritte in Spline Sans (la sua ombra sfuma sulla particella sopra). La persona sta davanti al titolo e il logo sta in cima a tutto.
9. **Forma gialla.** Non si inventa: si copia da quelle già usate. Ogni slide del template corrisponde a una forma.
10. **Ombre.** Dietro al titolo va un'ombra circolare (`MAGST1YpLwo`), così le etichette gialle non si confondono con la forma gialla. Dietro alla persona va un'ombra morbida (`MAG_O5VR_1I`) sopra la forma, per staccarla dallo sfondo.
11. **La frase d'attacco non va troppo in alto** (top ≥ ~340) e non va rimpicciolita sotto ~80 px: se il titolo è lungo, compatta e ingrandisci invece di salire.
12. **Lettere accentate in una keyword su più righe** (È, À, Ù…): con interlinea 0.8 l'accento si confonde con la riga sopra. Dividi la keyword in **caselle separate, una per riga**, con la riga dell'accento su un livello superiore, e mantieni la stessa interlinea: la seconda casella inizia esattamente `dimensione × 0.8` più in basso (210 px → +168 px).

## 3. Limiti dell'API Canva e come aggirarli

I dettagli sono in `references/canva-api-protocollo.md`. I punti critici:
- **Non si può scegliere il font** di un testo e `add_text` crea testo nel font predefinito. Per questo i titoli si costruiscono **sempre partendo da caselle già formattate**: si duplica una slide del template (con `merge-designs`, inserendo la pagina) e si modificano testo, dimensione e posizione. Mai `add_text` per i titoli.
- L'effetto riempimento delle etichette non si crea via API: si riusa un'etichetta che lo ha già.
- L'ordine dei livelli si cambia solo con `layer_element` front/back. Per ottenere un ordine preciso, porta in primo piano gli elementi uno alla volta, dal più basso al più alto.
- `merge-designs` accetta **una sola operazione per chiamata**.
- Per cambiare formato (es. da 1080×1440 a 1080×1920) non si ridimensiona la pagina: si ricostruisce sulla base di una slide del template, oppure si usa `resize-design`, che crea un nuovo design.
- Non c'è ricerca nelle foto stock di Canva. Le alternative sono le foto già presenti nei design dell'utente, quelle fornite dall'utente, oppure un design generato con `create-design`, da cui recuperare le immagini.

## 4. Flusso /post (copertina reel o post da template)

1. Leggi `references/stile-copertine-reel.md`.
2. **Scegli la slide del template in base al TITOLO**, che è la cosa che conta: tutto il resto (persona, forma, logo) è sempre uguale e la forma è solo variazione. Scrivi prima il titolo, contane i pezzi (attacco, keyword, etichette, domanda, citazione), poi scegli dal **catalogo slide** in `references/stile-copertine-reel.md` §7 quella con la stessa struttura e una lunghezza simile.
3. Crea il post: `copy-design` di **quella sola pagina** del template `DAHaQI4a_b8`, poi **subito** `move-item-to-folder` → `FAHZ-Xyh_6Y`. Adatta la copia senza aggiungere caselle di testo nuove: si riusano quelle della slide. Se il titolo ha meno pezzi della slide, elimina le caselle in più; se ne ha di più, scegli un'altra slide. Se il materiale arriva da un'altra grafica, leggila in sola lettura e recupera gli ID delle immagini (sfondo, persona scontornata).
4. Apri una transazione sulla copia e procedi così:
   - sostituisci lo sfondo (`update_fill`, poi resize, posizione e `crop_media` per coprire 1080×1920);
   - sostituisci la persona (`update_fill`) e dimensionala a mezzo busto, con la testa intorno a y 960;
   - scrivi il titolo con uno degli schemi A–F: separa keyword, frase d'attacco ed etichette e spezza le righe dove cambia il senso;
   - imposta dimensioni e posizioni secondo le misure del file di stile, con il titolo centrato in 240–960;
   - controlla la miniatura (leggibilità, sovrapposizione con la testa, bande vuote, logo al suo posto) e correggi.
5. Mostra l'anteprima e salva (commit). Se l'utente ha chiesto esplicitamente di creare il post, quella richiesta vale come approvazione; per modifiche ad-hoc a design esistenti, chiedi conferma prima del commit.
6. Controlla che il design sia nella cartella post prodotti (`FAHZ-Xyh_6Y`), salvo indicazione diversa dell'utente, e consegna il link indicando la cartella.

## 5. Altri flussi Canva

Per i **caroselli Instagram** (3:4, più slide, dai brand template ORA) usa la skill `caroselli-canva-ora`.


I dettagli sono in `references/flussi-canva.md`:
- **Modificare un design esistente** (protocollo transazione → operazioni → commit con approvazione).
- **Feedback di design** (sola lettura, priorità High/Med/Low per pagina, sempre con una correzione concreta).
- **Brand check** rispetto al brand kit e al sistema visivo ORA (sola lettura).
- **Applicare i commenti dei revisori** (una sola approvazione iniziale, poi esecuzione completa e risposta nei thread).
- **Creazione in blocco** da CSV o tabella con brand template e autofill.
- **Ridimensionare per i social** (tabella formati inclusa).
- **Canva CLI** per lavori programmatici.

## 6. Regole di comportamento

- Non dichiarare mai salvato qualcosa prima che il commit sia andato a buon fine.
- Se una transazione resta aperta senza commit, dillo all'utente: le bozze non salvate si perdono.
- I design di servizio creati durante il lavoro (tele vuote, copie di prova) non si possono cancellare via API: segnalali all'utente perché li metta nel cestino.
- Quando l'utente corregge a mano una slide del template, rileggila e tratta le sue correzioni come regole nuove.
