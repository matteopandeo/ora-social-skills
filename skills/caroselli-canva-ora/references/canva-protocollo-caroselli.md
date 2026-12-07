# Protocollo Canva MCP per i caroselli

Indice: 1. Regole generali · 2. Assemblare il carosello · 3. Leggere il design · 4. Transazione di modifica · 5. Testo · 6. Immagini · 7. Frecce ed emoji · 8. Pulizia delle pagine · 9. Commit, anteprime, export · 10. Rete e ambienti cloud · 11. Errori frequenti · Checklist finale

Tutto ciò che segue è stato **verificato con una prova reale** sui brand template ORA! (26/11/2026), salvo dove è scritto "non verificato". Per i protocolli generali del team (transazioni, cartelle, scontorno) vale anche `sviluppo/riferimenti/03-ORA-e-Canva/ora-canva/references/canva-api-protocollo.md`.

---

## 1. Regole generali

- **I brand template non si modificano mai.** Si crea un design a partire dal template e si lavora su quello.
- Ogni design creato va **subito** nella cartella post prodotti `FAHZ-Xyh_6Y` con `move-item-to-folder`, prima di modificarlo, salvo che l'utente indichi un'altra cartella.
- **Non dichiarare mai salvato** qualcosa prima che il commit sia andato a buon fine.
- I design non si cancellano via API: i design di servizio (copie intermedie, prove) si segnalano all'utente per il cestino.
- Gli ID di pagine ed elementi **cambiano a ogni copia/unione**: dopo ogni `merge-designs` rileggi il design. Riconosci gli elementi per tipo, testo e posizione, mai per ID ricordato.
- **Non usare `add_text` per titoli o corpo.** Due sole eccezioni: la riga **"Fonte:"** e la **nota a piè** (`stile-caroselli.md` §10–11). `add_text` crea testo 16 px **nero** nel font predefinito di Canva (il font non si sceglie via API): servono due chiamate, `add_text(page_id, text, left:108, top:<1270 − altezza>, width:864)` e poi `format_text(font_size:34, color:"#C8C8C8", text_align:"start", line_height:1.1)` sul `locator_id` restituito. Il font resta quello predefinito, diverso dal corpo: scrivilo nella consegna ("righe Fonte e note nel font predefinito: selezionale e applica il font del corpo, se vuoi uniformarle"). Tutto il resto del testo si scrive dentro caselle già formattate dei template.
- **`insert_shape`**: ammesso solo per gli elementi grafici elencati in `ricette-impaginazione.md` §8 (barra gialla, velo, barre e linea dei grafici, separatore, box dello scarto, quadratini numerati, fondo pieno). `insert_shape` mette la forma in cima: per i fondi e i veli serve poi `layer_element back`; per le forme che devono stare sotto un testo, porta il testo davanti (`layer_element front`).
- `autofill-design` non serve: i template carosello non hanno campi autofill (`get-brand-template-dataset` → `{}`).

## 2. Assemblare il carosello

### 2.1 Un design di servizio per ogni template usato
`create-design-from-brand-template(brand_template_id)`, di norma **senza** `page_numbers` (ammesso con `page_numbers` se servono poche pagine: ma allora nel `merge-designs` i numeri di pagina sono quelli del design di servizio, rinumerati da 1): è sincrono e restituisce `design.id` (D…), titolo "Copia di …". Senza `page_numbers` la numerazione delle pagine coincide con quella del template e con il `catalogo-pagine.md`.

Subito dopo, per ciascuno:
- `move-item-to-folder(item_id, FAHZ-Xyh_6Y)`;
- annota l'ID: è un **design di servizio** da segnalare per il cestino a fine lavoro.

### 2.2 Unire le pagine nell'ordine del piano
`merge-designs` accetta **una sola operazione per chiamata** e **non accetta ID di brand template** come sorgente (solo design D…).

0. **Mai OGM p.7–p.11**: sono nascoste nel brand template e arrivano nascoste nel carosello; l'API non mostra né toglie lo stato nascosto e `edit-design` non ha un'operazione per mostrare una pagina (`catalogo-pagine.md`, in testa).
1. Raggruppa le slide del piano in **blocchi consecutivi provenienti dallo stesso template**. Le due copertine sono le pagine 1 e 2 del carosello.
2. Primo blocco: `merge-designs(type:"create_new_design", title:"Carosello – <tema> – AAAA-MM-GG", operations:[{type:"insert_pages", source:{type:"design", design_id:<D servizio>, page_numbers:[…]}}])`. La stessa pagina si può ripetere: `page_numbers:[1,2,2,2,5]` produce 5 pagine.
3. I design di servizio possono sparire tra una sessione e l'altra (l'utente li mette nel cestino): prima di riusarne uno verificalo con `read-design`, altrimenti creane uno nuovo.
4. Blocchi successivi: `merge-designs(type:"modify_existing_design", design_id:<carosello>, operations:[{type:"insert_pages", source:{…}}])` senza `after_page_number` = in coda.
   Per inserire all'inizio: `after_page_number: 0`. Prima di ogni `merge-designs` chiudi le transazioni aperte sul design.
5. Se serve riordinare: `move_pages` (una chiamata) oppure `reorder_page` dentro la transazione (non verificato).
6. **Ultimo blocco, sempre**: la slide CTA dal modello `DAHbZG4u9gU` pagina 2 (`insert_pages` con `design_id:"DAHbZG4u9gU"`, `page_numbers:[2]`), vedi `chiusura-cta.md`.
7. `move-item-to-folder` del carosello in `FAHZ-Xyh_6Y`.

`merge-designs` chiede conferma all'utente a ogni chiamata: l'approvazione del piano copre queste unioni, ma lo strumento può comunque mostrare la richiesta. Meno blocchi = meno richieste: a parità di resa scegli pagine dallo stesso template per slide consecutive.

**Note copiate**: le note del relatore della pagina sorgente vengono copiate su ogni pagina inserita. Vanno sostituite (§4).

## 3. Leggere il design

`read-design(design_id, open_transaction:true, filter:{fields:["design_content","thumbnails"], page_indices:[1,2], thumbnail_pages:[1,2]})`

- Restituisce `transaction_id` e circa **2 pagine per chiamata** (`truncated:true`): continua con `transaction_id` e `page_indices:[3,4]`, ecc.
- Subito dopo un merge le miniature possono mancare ("No stored thumbnail available yet"): arrivano nelle letture successive.
- Struttura della pagina: `{type:"fixed", id:"PB…", notes, dimensions, background, elements[], isEditable}`.
- Tipi di elemento:
  - `text`: `textRegions[]`, ognuna con `characters` e `formatting` (fontSize, fontWeight normal/bold/heavy, color, lineHeight, fontRef). **Più regioni = testo multicolore** (bianco #fafafa + giallo #ffd957).
  - `rect`: cornice immagine (`fill.media.mediaId`, `imageBox`), `isMediaReplaceable`.
  - `shape`: sfumature (`linear_gradient`), box neri "pennarello", card tratteggiate (con `textContents` se contengono testo).
  - `group`: `children[]`.
- `locator_id` = `"<PBpagina>-<LBelemento>"`; per un figlio di gruppo `"<PB>-<LBgruppo>-<LBfiglio>"`. Usa sempre il `locator_id` completo.
- Il logo è un `rect` immagine (`mediaId` **MAHECMARWWA**) in basso al centro. Nei template sta a top 1319,34 (ddl, bonus, modello CTA) **oppure a top 1335,34 (tutte le pagine OGM)**: senza correzione il logo salta di 16 px tra una slide e l'altra. Non si sostituisce, non si ricolora, non si copre; l'**unico** intervento ammesso è riportarlo alla posizione standard (§8-bis).
- La lettura **senza** transazione restituisce solo testo piatto non ordinato: per lavorare serve la transazione.

## 4. Transazione di modifica

1. `read-design` con `open_transaction:true` (§3) → `transaction_id`.
2. Per ogni pagina: **una** chiamata `edit-design(transaction_id, page_index, operations:[…], finalize:"keep_open")` con tutte le operazioni della pagina. La risposta contiene la miniatura dopo la modifica: **guardala sempre**.
3. In ogni pagina sostituisci le note: `replace_speaker_notes(page_id, notes)` con il testo sorgente completo della slide (e la fonte). È la convenzione del team: lo script intero nelle note, il testo breve sulla slide.
4. Rinomina se serve: `update_title` (vuole comunque un `page_index`).
5. Anteprima all'utente → approvazione → `edit-design(transaction_id, finalize:"commit")` **senza** operazioni.
6. Per sole letture o per abbandonare: `finalize:"cancel"`.

Fino al commit le modifiche sono invisibili agli altri (e all'editor dell'utente). Se la transazione resta aperta senza commit, dillo all'utente: le bozze non salvate si perdono.

## 5. Testo

| Operazione | Effetto verificato | Quando usarla |
|---|---|---|
| `replace_text` | sostituisce tutto; **appiattisce i colori** al primo tratto (si perde il giallo) | caselle monocolore (titoli tutti bianchi, etichette, CTA) |
| `find_and_replace_text` | sostituisce un pezzo **mantenendo colore e peso** del tratto in cui si trova | caselle bicolore: si sostituisce ogni tratto con il suo pezzo nuovo |
| `format_text` | agisce su **tutta** la casella (niente intervalli) | dimensione (`font_size`), interlinea, allineamento, colore di **tutta** la casella (verdetto giallo in copertina) |
| `recolor_element` | cambia il colore di una forma | box dietro al testo nel colore forte della foto (copertina formula B) |
| `resize_element` (testo) | solo larghezza; l'altezza si ricalcola | allargare etichette ed evidenziatori |
| `update_text_anchoring` | lato che resta fermo quando la casella cresce | casella che deve crescere verso l'alto (non verificato) |

### 5.1 Testo bicolore (parole gialle)
Non si può colorare una parte di casella. Procedura:
1. Leggi le `textRegions` della casella: es. `[bianco "Partiamo dal dire che … riguarda "] [giallo "solo chi viene assunto o confermato"] [bianco " con contratto "] …`.
2. Prepara il testo nuovo spezzato negli **stessi tratti**: bianco – giallo – bianco – giallo – … Il numero di pezzi gialli del testo nuovo deve essere ≤ a quello della casella.
3. Per ogni tratto: `find_and_replace_text(locator_id, find_text:<testo esatto del tratto>, replace_text:<pezzo nuovo>)`. Copia `find_text` **sempre dalle `textRegions` lette**, mai dal catalogo (apostrofi tipografici ’ e piccole differenze).
4. **Attenzione: `find_and_replace_text` sostituisce TUTTE le occorrenze** di `find_text` nella casella, non solo la prima. Quindi:
   - sostituisci **per primi** i tratti corti o ambigui (", ", ".", " e ", " del "), finché sono ancora unici;
   - non cercare mai un testo che hai appena inserito tu con una sostituzione precedente;
   - occhio alle sottostringhe: "non chi è " è contenuto in "non chi è già ";
   - per cambiare un tratto che è solo "." quando ci sono altri punti: sostituisci prima gli altri punti con un segnaposto ("@"), poi il ".", poi riporta "@" a ".".
5. **Titoli bicolore** (es. OGM p.6 "COSA DEVE FARE L'**ITALIA**?", 3 tratti): mai `replace_text`, sempre `find_and_replace_text` tratto per tratto, poi controlla che il giallo sia rimasto (nel test 03 un `replace_text` ha lasciato il titolo tutto bianco).
6. **Attenzione a svuotare un tratto giallo che sta prima di testo bianco**: il testo che segue può ereditarne il colore (nel test 07 un intero elenco è diventato giallo). Svuota i tratti in più **partendo dall'ultimo**; se un tratto giallo intermedio non serve, riempilo con una parola della frase invece di svuotarlo; ricontrolla le `textRegions` dopo ogni svuotamento.
7. I tratti in più: sostituiscili con stringa vuota `""` (verificato: il tratto sparisce, anche se giallo). Restano a volte "\n" finali innocui.
8. Controlla la miniatura e l'altezza della casella nel documento restituito: un "\n" può migrare tra tratti senza effetti visivi.
9. **Residui di formattazione del template**: prima di scrivere in una casella a più tratti, elenca i tratti (colore, peso, corsivo). Ogni tratto che non userai per il giallo va svuotato o assorbito nel tratto bianco vicino: mai riempire con il testo dell'utente un tratto bianco in grassetto non voluto, in corsivo o di colore #fafafa/#fffffa (test v2: grassetti non voluti in "Crisi demografica", un corsivo giallo su "300 EURO" in "Bonus sanità"). Dopo la scrittura rileggi le `textRegions`.
10. **Segni dell'input**: il testo che scrivi è già pulito (`stile-caroselli.md` §7). Quando spezzi un testo in tratti per `find_and_replace_text`, nessun `*` o `_` deve restare ai bordi dei tratti (test v2 "Fuga all'estero": «prima.**», «**Parte dell'aumento…»).
Se la casella non ha tratti gialli, il giallo non si può ottenere: scegli un'altra pagina del catalogo o rinuncia all'evidenziazione e segnalalo.

### 5.2 Testo che non entra
Canva non riduce il testo: la casella cresce verso il basso, oltre gli elementi sotto e il logo (verificato: 740 caratteri → altezza da 450 a 1474, fuori pagina).
- Prima difesa: il **piano**, che rispetta le capienze del catalogo.
- Dopo aver cambiato un titolo, rileggi la sua nuova altezza nel documento restituito e sposta il corpo con `position_element` a `top titolo + altezza + ~40`.
- Se un titolo va a capo dove non deve (es. "PATRIMONIALI" ingrandito), allarga la casella con `resize_element` (fino a 864).
- **Maiuscole accentate**: se una riga del titolo dopo la prima contiene À È É Ì Ò Ù, `format_text line_height` ≥ 1,05 (o porta la parola in prima riga). Guarda la miniatura su quella parola.
- Se sfora di poco: `format_text font_size` −4/−8 px (mai sotto 44 px per il corpo e 64 px per i titoli) oppure sposta in alto con `position_element`.
- Se sfora davvero: **dividi su un'altra slide** (aggiungendo una pagina con `merge-designs`), non accorciare oltre il minimo concordato.
- Card con testo dentro (`shape` con `textContents`): la card cresce ma gli elementi vicini non si spostano → riposiziona con `position_element`.
- Etichette con evidenziatore (testo con sfondo giallo/nero): la larghezza resta fissa e spezza le parole ("CATEGO/RIA") → `resize_element` con la larghezza giusta.
- Titoli su **box neri separati per riga** (gruppo testo + shape nere): i box non seguono il nuovo testo. Mantieni lo stesso numero di righe e lunghezze simili, poi ridimensiona/sposta ogni box (`resize_element`, `position_element`) controllando la miniatura; se non torna, scegli una copertina senza box per riga.

## 6. Immagini

### 6.1 Procurarsi l'asset
- **URL pubblico**: `upload-asset-from-url(url, name)` → sincrono, `asset.id` (MA…) e `metadata.width/height`.
- **File sul computer**: `create-upload-url` → URL monouso (scade in ~30 min, uno per file e per tentativo) → `python3 <skill>/scripts/canva_file.py carica FILE --url "<uploadUrl>"` → ID MA… nella risposta. Mai caricare i file su siti esterni per ottenere un link pubblico.
- **Immagine trovata sul web** (Unsplash, Pexels, Wikimedia Commons, Commissione europea): URL diretto dell'immagine → `upload-asset-from-url`. Come cercare e scegliere: `ricerca-immagini-web.md`.
- **Immagine in chat** senza file né URL: chiedi all'utente il percorso del file o un link.
- **Stock Canva**: non c'è ricerca via API. L'utente trascina la foto scelta **sulla slide** nell'editor (meglio: sopra la cornice dello sfondo, così Canva la mette già dentro). Poi rileggi la pagina: se la foto è finita nella cornice, sistemi solo il ritaglio; se è un elemento nuovo, prendi il suo `mediaId`, fai `update_fill` sulla cornice di sfondo e `delete_element` sull'elemento aggiunto.
- **AI** (ultima risorsa): `generate-image(prompt, aspectRatio)` → `jobId` → `get-generate-image-job` finché SUCCESS → `media_id`. Consuma crediti AI. Rapporto più vicino al 3:4 disponibile; prompt in inglese, stile editoriale fotografico, nessuna persona reale riconoscibile, nessun logo di partito, nessun testo nell'immagine.
- Dimensioni dell'asset: `get-assets`.

### 6.2 Mettere l'immagine nella slide
- **Pagina con cornice di sfondo** (`rect` 1080×1440 con foto): `update_fill(locator_id, asset_type:"image", asset_id, alt_text)`. La foto riempie la cornice da sola (effetto "cover") e resta **sotto** le sfumature scure: testo e logo restano leggibili.
- **Ritaglio**: `crop_media(locator_id, left, top, width, height)`, dove i valori descrivono il riquadro dell'immagine rispetto alla cornice. Per coprire 1080×1440 con una foto larga: `height = 1440`, `width = 1440 × w_img / h_img`, `left` tra `-(width − 1080)` e `0` per scegliere il soggetto (0 = parte sinistra). Per una foto alta: `width = 1080`, `height = 1080 × h_img / w_img`, `top` tra `-(height − 1440)` e `0`.
- **Pagina senza cornice**: `insert_fill(page_id, …, left:0, top:0, width:1080, height:1440)` poi `layer_element(position:"back")`. `insert_fill` mette l'immagine davanti a tutto e non la ritaglia alla pagina: va sempre mandata dietro. Su pagine che hanno già una cornice usa `update_fill`, non `insert_fill`.
- **Testo sopra le sfumature**: dopo `update_fill`/`insert_fill` controlla che nessuna sfumatura o velo stia **sopra** il testo; le caselle di testo vanno in primo piano (`layer_element front`).
- **Persone scontornate dei template** (`isMediaReplaceable:false`): non si sostituiscono → `delete_element`. Se serve una persona scontornata nuova: `remove-background` su una foto caricata a piena risoluzione, poi `insert_fill` e livelli; controlla capelli, spalle, mani.

## 7. Frecce ed emoji

Decisione del team (26/11/2026, confermata il 03/12/2026): **nessuna freccia di avanzamento**, nessun contatore e nessuna scritta "scorri". Se una pagina ne contiene una (per esempio un carosello di una versione precedente della skill: gruppo di due forme bianche, cerchio + freccia, in basso a destra a left 952, top 1331, 76×76), eliminala con `delete_element` sul gruppo.

Ammesse solo dentro un contenuto e solo se l'utente le ha scritte: la freccia "→" dentro un dato ("85.000 → 100.000 €"), un solo `ponte` per carosello, la freccia ↓ di una `timeline`, le frecce disegnate a mano dei template accanto a un dato. Emoji: solo come icone di una `serie` scritte dall'utente (`stile-caroselli.md` §7); la resa in Canva va controllata sulla miniatura.

## 8. Pulizia delle pagine

Ogni pagina presa da un template porta con sé elementi del vecchio tema. Per ogni pagina, prima di scrivere:
- loghi di testate (TODAY, Il Sole 24 ORE…): tienili solo se la nuova slide cita la stessa testata; altrimenti `delete_element` (o sostituisci con il logo della testata giusta fornito dall'utente);
- persone scontornate, punti interrogativi disegnati, etichette scritte a mano del vecchio tema: elimina o riscrivi;
- immagini di sfondo dei template: **sempre** sostituite (§6), comprese le copie ritagliate della stessa foto in primo piano e gli sfondi astratti (sfocato blu/oro di bonus p.2–5, che è anche sfondo della pagina: sostituisci la cornice ruotata e copri lo sfondo pagina con la nuova immagine o con il rettangolo nero);
- caselle di testo in più rispetto al piano: `delete_element`, **insieme alla loro forma di fondo** (nel DDL pubblicato resta un rettangolo scuro vuoto);
- scritte a mano di OGM p.4: si tengono solo se il piano vi mette una nota dell'utente (`ricette-impaginazione.md`, `card`); altrimenti `delete_element`;
- **sfondo pagina di bonus p.2–5** (immagine `MAGIb1GOecI`): via API non si elimina; va coperto al 100% dalla nuova foto o da un fondo pieno a opacità 1. Elenca nella consegna le pagine dove resta coperto;
- note del relatore: sostituite (§4).

## 8-bis. Logo: una sola posizione su tutte le pagine (v3.2)

**Posizione standard** (misurata sui caroselli pubblicati: in 19 su 25 il logo non si sposta mai, ed è a questa posizione; è anche quella del modello CTA e delle pagine ddl e bonus):

| Proprietà | Valore |
|---|---|
| elemento | `rect` con immagine `mediaId` MAHECMARWWA |
| left | **376** (375,9996) |
| top | **1319,34** (1319,3445…) |
| larghezza × altezza | **328 × 100,24** |
| livello | in primo piano (niente lo copre) |

Sul pubblicato le lettere "((ORA!))" occupano x 432–648 e y 1338–1400 (centro x 540, centro y 1369).

**Passata logo, obbligatoria su tutte le pagine**: dopo aver finito i testi e le immagini di ogni pagina, e prima dei controlli del §9, per **ogni** pagina del carosello:
1. trova nel `design_content` il `rect` con `mediaId` MAHECMARWWA (riconoscilo da questo, non dall'ID dell'elemento);
2. se `top` non è 1319,34 o `left` non è 376 (tolleranza 0,5 px): `position_element(locator_id, top: 1319.34, left: 376)`;
3. se la dimensione non è 328 × 100,24: `resize_element(locator_id, width: 328, height: 100.24)`;
4. `layer_element(locator_id, position: "front")` se un'immagine o un velo inserito dopo lo copre.
Si fa nella stessa chiamata `edit-design` della pagina, così non costa chiamate in più. Le pagine **OGM** vanno **sempre** corrette (da 1335,34 a 1319,34); ddl, bonus e modello CTA di norma sono già a posto, ma si controllano lo stesso.

Casi particolari:
- **pagina senza logo** (OGM p.10, foto inserita con `insert_fill` sopra tutto, logo eliminato per errore): non si consegna: via API non si copia un elemento da una pagina all'altra, quindi rifai la slide partendo da una pagina di template che ha il logo;
- **logo bloccato** (`isLocked:true`, alcune pagine bonus): se è già a 1319,34 va bene; se non lo è e `position_element` fallisce, segnalalo nella consegna con il numero di pagina;
- **logo diverso** (bonus p.6: 271×83, altra immagine): pagina da non usare;
- il contenuto resta sopra y 1280 su tutte le pagine (la zona del logo inizia a 1319).
- In modalità **campagna** il logo ORA! non c'è: vale la posizione dell'adesivo indicata nel kit, identica su tutte le pagine interne.

## 9. Commit, anteprime, export

- **Controlli prima del commit** (sulle `textRegions` e sulle miniature di tutte le pagine):
  1. nessun `*`, `_`, `#`, `>`, backtick, `[`, `](`, riga che inizia con `- `, virgolette dritte (l'unica parentesi quadra ammessa è "Fonte: [da inserire]");
  2. testo di ogni casella confrontato **carattere per carattere** con il piano (refusi nati in impaginazione);
  3. **layout effettivo** di ogni pagina scritto guardando le miniature: mai più di 3 uguali di fila (salvo `serie`);
  4. nessuna pagina presa da OGM p.7–p.11;
  5. nessun segnaposto sulle slide salvo "Fonte: [da inserire]";
  6. **logo**: su ogni pagina il `rect` MAHECMARWWA è a left 376, top 1319,34, 328 × 100,24 (§8-bis). Scrivi nella tabella dei controlli la posizione del logo pagina per pagina: deve essere identica.
- L'anteprima per l'utente sono le **miniature** restituite da `read-design`/`edit-design` dentro la transazione: mostrale (o descrivile pagina per pagina) prima di chiedere il commit.
- Dopo il commit: `export-design(design_id, format:{type:"png", pages:[1…N], width:1080})` → un URL per pagina (validi ~15 ore). Scarica con `canva_file.py scarica URL --out <cartella>/slide-01.png` se l'ambiente lo permette; altrimenti consegna il link Canva.
- L'export legge solo la versione salvata: esporta **dopo** il commit.
- **Pagine nascoste**: l'API non le vede (l'export del 27/11 su "Crisi demografica" ha restituito tutte le pagine, anche quella nascosta). Nel messaggio finale chiedi sempre all'utente di controllare la vista griglia (`SKILL.md`, Passo 5).

## 10. Rete e ambienti cloud

In un ambiente cloud con rete limitata:
- `create-upload-url` funziona, ma il POST verso **www.canva.com** viene bloccato dal proxy (403) se l'host non è consentito;
- gli URL di export e miniature su **export-download.canva.com** non si scaricano.

Soluzioni: lavorare dall'app desktop / Claude Code sul computer dell'utente (rete libera), oppure abilitare questi due host nelle impostazioni di rete dell'ambiente (richiede l'approvazione dell'utente). `upload-asset-from-url` funziona sempre, perché a scaricare è Canva.

## 11. Errori frequenti

- **"Only a single operation per merge request is supported"**: una sola operazione per chiamata di `merge-designs`.
- **"Invalid at operations[0].source.design_id"**: hai passato un ID di brand template (EAH…) a `merge-designs`; crea prima il design di servizio (§2.1).
- **"Must be a design ID or a full Canva design share URL"**: `read-design` non legge i brand template; leggi il design di servizio.
- **Testo diventato tutto bianco / tutto giallo**: hai usato `replace_text` o `format_text color` su una casella bicolore. Se non hai ancora fatto commit, `cancel` e rifai con `find_and_replace_text`.
- **Casella che copre il logo**: testo troppo lungo (§5.2).
- **Immagine davanti al testo**: hai usato `insert_fill` senza `layer_element back`.
- **"No stored thumbnail available yet"**: design appena creato; rileggi.
- **Upload 403 / CONNECT tunnel failed**: rete dell'ambiente (§10).
- **"Not allowed to access/edit"** su un asset di colleghi: copia la pagina che lo contiene o ricarica l'immagine.

---

## Checklist finale (prima del commit)

- [ ] Template mai modificati; carosello e design di servizio in `FAHZ-Xyh_6Y`.
- [ ] Nessuna pagina da OGM p.7–p.11; copertine alle pagine 1 e 2.
- [ ] Logo a left 376, top 1319,34, 328 × 100,24 su **tutte** le pagine, in primo piano (§8-bis).
- [ ] Ogni pagina riletta dopo l'unione; `add_text` solo per Fonte e nota a piè.
- [ ] Controlli prima del commit (§9) fatti: niente segni Markdown, testo identico al piano, layout effettivo vario.
- [ ] Caselle bicolore modificate con `find_and_replace_text`; giallo al posto giusto.
- [ ] Nessuna foto, testata o persona residua dei template.
- [ ] Note del relatore sostituite su ogni pagina.
- [ ] Nessuna freccia di avanzamento né contatore.
- [ ] Miniature controllate pagina per pagina; anteprima mostrata e commit approvato.
- [ ] Elenco dei design di servizio pronto per l'utente.
