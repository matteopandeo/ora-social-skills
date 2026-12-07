# Test tecnico Canva MCP – carosello ORA!

Designs creati (tutti spostati in FAHZ-Xyh_6Y, da cestinare):
- DAHcAUEdssw  "TEST CAROSELLO – da cestinare (bonus copy)" (4 pag da EAHbd-RcYYo [1,2,3,5]) https://www.canva.com/d/6Mdens_9yLdSHnA
- DAHcAQOfnsk  "TEST CAROSELLO – da cestinare (OGM copy)" (OGM [1,4] + 1 pagina vuota aggiunta = 3 pag) https://www.canva.com/d/LCzQ8z69Wb4E2r5
- DAHcAWINspU  "TEST CAROSELLO – da cestinare (merge)" (6 pag, editato+committato) https://www.canva.com/d/Z53oBhfLbullPqv
Asset importato: MAHcAddgGL8 "TEST CAROSELLO ant" (libreria, da cestinare). Tentativo btm-merge fallito: nessun design creato.
Nessun template o design preesistente modificato.

## A. create-design-from-brand-template
- Accetta id brand template (EAH...) + page_numbers [1,2,3,5] -> SINCRONO, nessun job async. Risposta: {design:{id,title:"Copia di <nome template>",owner,urls{edit_url,view_url},created_at,updated_at,page_count,design_types:["custom"]}}. Nessun thumbnail.
- page_numbers rispettato (4 pagine e 2 pagine). Funziona anche su EAHbd1vsyAY [1,4].
- Titolo = "Copia di ..." ; rinominare con edit-design update_title (testato, serve transazione + page_index) o con title di merge-designs.
- Va spostato manualmente in cartella (move-item-to-folder OK).

## B. merge-designs
- UNA sola operazione per chiamata (2 ops -> "Only a single operation per merge request is supported").
- Stessa pagina ripetuta nello stesso op: page_numbers [1,2,2,3] -> OK, 4 pagine (duplicate ammesse). Quindi si può duplicare una pagina N volte in una sola chiamata.
- Append a design esistente: modify_existing_design + insert_pages (omettere after_page_number = in coda) OK: 4 -> 6 pagine. Altre ops: move_pages, delete_pages (permanente).
- Brand template id come source: RIFIUTATO dalla validazione schema ("Invalid at operations[0].source.design_id": deve essere ^D...11 caratteri). Serve prima create-design-from-brand-template (o copy-design) per avere un design "D...".
- Risposta: {job:{id,status:"success",result:{design:{id,title,thumbnail{width,height,url},urls,page_count}}}} sincrona. Richiede approvazione utente per ogni chiamata.
- Il merge in create_new_design crea un design da spostare in cartella; modify mantiene l'id.
- Le presenter notes della pagina sorgente vengono copiate su ogni pagina (notes con tutto il testo "Slide 1.. Slide 4" del template: attenzione, svuotare/sostituire con replace_speaker_notes).
- Gli id elemento/pagina cambiano ad ogni copia: rileggere con read-design dopo ogni merge.
- Flusso consigliato per carosello: 1) create-design-from-brand-template del template (tutte le pagine o selezione) -> D_src; 2) merge create_new_design con page_numbers nell'ordine/ripetizioni desiderati (es. [1,2,2,2,5]); 3) move in cartella; 4) edit.

## C. read-design (open_transaction + design_content)
- open_transaction:true + filter {fields:[design_content,thumbnails], page_indices:[1,2], thumbnail_pages:[2]} -> {thumbnails:[...], transaction:{transaction_id}, design_content:{title,pages[],page_metadata{returned_page_indices,total_pages,truncated,message}}}.
- Max ~2 pagine per chiamata (truncated:true). Si può rileggere con transaction_id + page_indices (le pagine 5,6 lette ok). Thumbnail subito dopo merge: "No stored thumbnail available yet" per design appena creati; con transaction_id successiva arriva.
- Pagina: {type:"fixed", id:"PB...", title?, notes (presenter notes), dimensions{1080,1440}, background{color|media{mediaId,imageBox}}, elements[], isEditable, locator_id}.
- Elemento comune: id "LB...", top,left,width,height,rotation,opacity,isLocked, locator_id = "<PBpage>-<LBelem>" (nei gruppi: PB-LBgroup-LBchild). Va usato il locator_id completo (o solo LB per filter.element_ids).
- Tipi: "rect" (frame immagine: fill.media{type:"image",mediaId,imageBox{top,left,width,height,rotation} relativo al frame, recoloring?, altText?}, isMediaReplaceable, flipX/Y), "shape" (viewBox, paths[{d, fill{color{solid|linear_gradient stops,rotation}}, stroke, cornerRounding}], textContents[{textRegions[]}], nineSlice), "text" (textRegions[{characters, formatting{fontSize, fontWeight(normal|bold|heavy), fontStyle,color,textAlign,decoration,strikethrough,link,listMarker,listLevel,lineHeight,letterSpacing,fontRef}}]), "group" (children[]).
- Bonus cover (pag 1): foto sfondo = rect LBD4c.. 1080x1440 con mediaId; due gradienti = shape con paths.fill linear_gradient (NON bloccati, sopra la foto, sotto i testi); logo ORA! = rect fill immagine con isLocked:true (id LB7gd.., top 1319, 328x100); logo testata (TODAY) = rect immagine non bloccato; titolo = text 74.67px bold; sottotitolo = gruppo (testo + 2 shape nere come highlight "marker" separato per riga + testo 85px heavy). Cutout (donna) = rect immagine isMediaReplaceable:false.
- Pag OGM 6: caselle con bordo tratteggiato = shape con textContents (il testo è nella shape); etichette NGT-x = text con background giallo (marker) che fa parte del testo.
- Testo bicolore: textRegions multipli (bianco #fafafa + giallo #ffd957 bold). Giallo brand = #ffd957.
- Il logo ORA! è locked in alcune pagine (isLocked:true sul bonus), non locked su OGM (LB1Yk..).

Excerpt campione (tratto da read-design, pag. 2 bonus):
```
{"id":"LBG2RBgJWsb54ffX","top":108,"left":108,"width":864,"height":450.8,"type":"text","isLocked":false,
 "textRegions":[
  {"characters":"Partiamo dal dire che la misura principale riguarda ","formatting":{"fontSize":56,"fontWeight":"normal","color":"#fafafa","textAlign":"start","lineHeight":1.15,"fontRef":"YAGdS-jzDEo,0"}},
  {"characters":"solo chi viene assunto o confermato","formatting":{"fontSize":56,"fontWeight":"bold","color":"#ffd957", ...}}, ...],
 "locator_id":"PBcSvpgqKHZHtSwK-LBG2RBgJWsb54ffX"}
{"id":"LBxWDKrcbnwylgsP","top":1319.34,"left":375.99,"width":328,"height":100.2,"type":"rect","isLocked":true,
 "fill":{"media":{"type":"image","mediaId":"MAHECMARWWA","imageBox":{...}}},"locator_id":"PBcSvpgqKHZHtSwK-LBxWDKrcbnwylgsP"}
{"id":"LBkVDypT0ZVgMN63","type":"shape","rotation":-91.17,"paths":[{"d":"M0 0H64V64H0z","fill":{"color":{"type":"linear_gradient","stops":[{"color":"#000000","opacity":1,"position":0},{"color":"#000000","opacity":0,"position":1}],"rotation":90}}}]}
```

## D. Overflow di testo (pag 2 bonus, body 864px, 56px, lineHeight 1.15)
- replace_text con ~740 caratteri: la casella CRESCE verso il basso (height 450.8 -> 1474.8, oltre il bordo pagina 1440), il testo sborda sopra la lista in basso e il logo. Nessun auto-shrink, nessuna protezione.
- replace_text APPIATTISCE i run: tutto il testo prende la formattazione del primo run (qui #fafafa 56px normale): si perde il giallo/bold.
- format_text font_size:34 -> altezza torna 547.7 (auto-calcolata). format_text agisce su TUTTO l'elemento (nessun range/substring): color:#ffd957 ha colorato tutto il box di giallo. Quindi non si può fare "parola gialla" con format_text.
- resize_element width:600 (solo width per testi) -> riflusso, height 820.7. Funziona; la height è ricalcolata.
- find_and_replace_text: MANTIENE i run/colori. "precario" -> "disoccupato" è rimasto giallo, il resto bianco. Nota: il "\n" che apriva il run successivo è migrato in coda al run sostituito (visivamente identico). Va usato find_text esatto: può cambiare solo testo già presente nel run (il testo nuovo eredita lo stile del run dove sta find_text).
- Implicazione per testo bicolore: replace_text è distruttivo. Strategia: o find_and_replace_text per sostituire segmento per segmento (i segmenti gialli e bianchi sono run separati; si può sostituire il testo di ogni run mantenendone il colore), oppure replace_text sull'elemento e accettare monocolore, oppure aggiungere add_text separati per il giallo. Range-based formatting NON supportato.
- Shape con testo dentro (casella bianca bordata, pag 6): replace_text -> la SHAPE si adatta in altezza (262.8 -> 430.8) ma la shape sotto/sopra non si sposta: sovrapposizione con elementi vicini.
- Etichetta con marker giallo (text): replace_text con testo più lungo -> la larghezza resta fissa (240), il testo va a capo spezzando le parole ("CATEGO/RIA") e il marker (background del testo) segue le righe: non si adatta in larghezza. Serve resize_element width.
- Edit di un titolo con marker nero a righe (bonus cover, group con shape nere separate): le shape nere non si adattano al nuovo testo -> da evitare o ripristinare a mano (non testato in dettaglio).
- Ogni edit-design ritorna thumbnail dell'after (immagine) + document della pagina; status "edits_unverified": confrontare visivamente.
- Stima per il carosello: ~45-50 caratteri per riga a 56px su 864px; il body entra in ~450px solo con ~170 caratteri a 56px.

## E. Upload immagini
1. create-upload-url -> {uploadUrl:"https://www.canva.com/_blob/upload/ingress/upload/file/agent-tool?_sat=...",httpMethod:"POST",resultNote}. URL monouso, scade ~30 min (exp = iat+1800).
   curl --data-binary @test.png -H "Content-Type: application/octet-stream" -> BLOCCATO dal proxy sandbox: "curl: (56) CONNECT tunnel failed, response 403 / HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)". Host: www.canva.com. Serve allow-list di www.canva.com nell'ambiente (update_environment/create_environment, richiede approvazione utente). NON modificato (non autorizzato). File test: scratchpad/test-upload/test.png (1080x1440, 135KB).
   Anche il DOWNLOAD degli export/thumbnail (export-download.canva.com) è bloccato dal proxy (403) e WebFetch dà ENOTFOUND: servirebbe allow-list anche di export-download.canva.com (+ media.canva.com per i thumbnail URL).
2. upload-asset-from-url (HTTPS pubblico, Wikimedia) -> OK sincrono: {job:{id,status:"success",asset:{type:"image",id:"MAHcAddgGL8",name,import_status,thumbnail,metadata{width:1280,height:853,smart_tags}}}}. Funziona anche con hotlink Wikimedia. Per immagini di cronaca: servono URL pubblici stabili (o file ospitato altrove).

## F. Immagini nel design
- update_fill (locator del frame sfondo, asset_type image, asset_id, alt_text obbligatorio): OK. Auto "cover": imageBox calcolato (frame 1080x1440, foto 1280x853 -> box 2195x1463, left -557, top -11). Elemento mantiene la stessa posizione/z-order: i due gradienti scuri restano SOPRA la foto, testi e logo restano leggibili (verificato da thumbnail). Il frame con la foto originale può essere già "cover" quindi basta update_fill.
- crop_media (left, top, width, height = image box relativo al frame): OK. left:-700, top:0, w:2160, h:1440 -> imageBox esattamente quello (foto spostata). Per cover: h = altezza frame, w = h * w_img/h_img; left tra -(w-1080) e 0 per scegliere il soggetto.
- get-assets: restituisce metadata.width/height (+ thumbnail). OK.
- insert_fill (page_id, asset, left/top/width/height opzionali): crea un nuovo rect in cima allo z-order (davanti a tutto, anche al logo). Non viene ritagliato alla pagina (2160 largo estende fuori). Poi layer_element position:"back" lo porta dietro a tutto (anche dietro alle foto esistenti: sulla pag 6 era nascosto da altre foto, quindi su pagine con sfondo-frame usare update_fill sul frame). Su pagine senza foto: insert_fill + layer_element back + dimensione cover (crop_media se serve).
- Asset foreign/colleghi: nessun errore di permessi incontrato (asset del brand template riusati nei design copiati senza problemi).

## G. Commit ed export
- edit-design finalize:"commit" senza operations -> {status:"committed",transaction_id}. Verificato: read-design senza transazione PRIMA del commit mostra la versione originale (foto con donna/skyline, testo originale); DOPO il commit mostra foto formica -> la transazione è invisibile ai lettori fino al commit. updated_at/version incrementato (version 3 -> 4).
- export-design png {type:"png",pages:[1,2],width:1080} -> sincrono, restituisce urls[] (uno per pagina, S3 export-download.canva.com, ~15h di validità). Pre-commit ho esportato pagina 1: poiché export legge il design salvato, riflette solo il committato (non verificabile visivamente: download bloccato dal proxy; dedotto dal comportamento di read-design senza transazione).
- L'export post-commit ha restituito 2 URL ok; contenuto non scaricabile dalla sandbox (vedi E.1).
- Gli URL di thumbnail nelle risposte edit-design sono anch'essi su export-download.canva.com, ma le immagini vengono mostrate inline al modello.

## H. Altro
- Nessun errore di limite pagine incontrato (6 pagine ok; max 500 ops per merge ma 1 sola op ammessa).
- add_page: OK (OGM copy 2->3 pagine, pagina vuota 1080x1440 di default).  reorder_page non testato (serve id pagina; alternativa: merge-designs move_pages).
- update_title: OK, richiede page_index anche se non è per-pagina.
- Pagine "responsive" non incontrate; i designs da brand template sono type:"fixed", isEditable:true.
- Brand template NON toccati; usati solo create-design-from-brand-template e il read-only source nel merge (rifiutato).

## Sequenza consigliata
1. create-design-from-brand-template(btm, page_numbers=tutte quelle da usare) -> D_src (sincrono).
2. move-item-to-folder(D_src, FAHZ-Xyh_6Y) subito (e rinominare). Meglio creare il carosello con merge-designs create_new_design (title "…", 1 op insert_pages page_numbers [1,2,2,2,5]) per ripetere pagine; poi move in cartella.
3. upload-asset-from-url (foto da URL pubblico) -> asset_id; get-assets per dimensioni.
4. read-design(open_transaction:true, fields[design_content,thumbnails], page_indices 2 alla volta) per ottenere locator_id.
5. edit-design per pagina (keep_open): update_fill (+crop_media), find_and_replace_text per testi bicolore, replace_text per testi monocolore, format_text font_size per fit, resize_element width, replace_speaker_notes per pulire le note copiate. Controllare thumbnail dopo ogni pagina.
6. commit (finalize:"commit") solo dopo approvazione utente; poi export-design png width 1080.
Gotcha: allow-list proxy per www.canva.com (upload) ed export-download.canva.com (download export/preview); brand template id non accettato in merge; replace_text distrugge i run colorati; nessun auto-fit del testo; richiedere approvazione per merge.
