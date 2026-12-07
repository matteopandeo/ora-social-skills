# Test foto STOCK Canva via create-design (report)

## Esito in breve
- create-design NON usa la libreria stock: le immagini sono GENERATE da AI (e consumano crediti AI). Prove:
  - nome asset "AaIaBtWMVhamusD_ybCFtw-....png" (nome auto-generato, non stock), tags vuoti, created_at = momento della generazione;
  - asset di proprieta' del nostro team (owner team_id oBXotcMxNGfsgiYGO06VSs), mediaId prefisso MAHc... (come un upload);
  - smart_tags AI ("illustration", "droplet"...) ; nessun marker Pro/watermark (url thumbnail "watermark:F");
  - 2a e 3a chiamata: failure `quota_cooldown` "Credit quota cooldown is active"; help Canva: il cooldown scatta dopo aver raggiunto l'allowance mensile di AI. Quindi e' consumo di crediti AI (quasi un generate-image mascherato).
- Riuso del media id in un altro design: FUNZIONA (get-assets ok, update_fill ok, commit ok, export png ok). Ma e' un asset AI, non stock.

## Tool call (concetto 1 - rubinetto)
1. create-design {brief:"Instagram portrait post. Main element: a full-bleed stock photo of a leaking faucet with a single water drop, black and white, dark background. Minimal text: \"Goccia\".", format:"Instagram Post (Portrait)", user_intent}
   - Risposta: job_id 72033cd9-a01c-484f-8823-cff6b3cf3ebb, status pending, polling_policy wait 15s. Nessun widget nel mio ambiente.
   - get-create-design-async-job: 1a poll dopo ~25s = in_progress (wait 10s), 2a poll dopo ~12s = completed. Tempo totale ~45-60s. QUINDI il polling FUNZIONA (la nota del team "non pollare" vale solo quando compare il widget).
   - NESSUN candidato / thumbnail di candidati: ritorna direttamente design {id DAHcDjbcPJk, url}. create-design-from-candidate e' legacy (solo con generate-design), non serve.
   - Nessun report di crediti nella risposta. Nessun parametro title (titolo auto: "Goccia Instagram portrait post").
   - Il parametro "format" funziona: pagina 1080x1440 (3:4).
2. move-item-to-folder DAHcDjbcPJk -> FAHZ-Xyh_6Y: ok.
3. read-design open_transaction true, fields design_metadata/design_content/thumbnails: transaction 2216294444928137235; poi edit-design finalize cancel: ok.
   - Elementi media: background pagina mediaId MAHcDsacKDA (1086x1448, quasi tutto nero, inutile) + rect LB3vkfm24HmbJ0PK (560x1117) con fill mediaId MAHcDmbOn_Y (564x1123, foto del rubinetto; smart_tags: aqua, faucet, illustration, droplet, metal...). Il design NON e' full-bleed: il rubinetto occupa solo meta' destra, il resto e' sfondo nero separato. Per usarlo serve il rect (MAHcDmbOn_Y), risoluzione bassa (564x1123 -> upscaling x1.9 su 1080x1440, qualita' scarsa).
4. get-assets [MAHcDsacKDA, MAHcDmbOn_Y]: funziona, nessun permission denied (sono nostri asset). Nome auto-generato, tags [], nessuna info stock.

## Concetti 2 e 3
Non eseguiti: create-design -> quota_cooldown (3 tentativi: 2 subito, 1 dopo ~5 min). Nessun design creato. Servono crediti AI.

## Giudizio art director (solo concetto 1)
- Aderenza al concept: ottima (rubinetto cromato, goccia singola, sfondo nero, B/N) - molto meglio dei pick alla cieca su Pexels.
- Ma: e' un'immagine AI (non una foto reale), per una comunicazione politica serve dichiararlo/valutarlo; risoluzione 564x1123 troppo bassa per 1080x1440 (sfocata ingrandendo), composizione col soggetto a destra in meta' pagina.
- Qualita' complessiva visiva alta ma risoluzione insufficiente.

## Test riuso
- create-design-from-brand-template EAHbd8v4cuQ page_numbers [2] -> design DAHcDjH2Jag ("Copia di ddl_caccia"), spostato in FAHZ-Xyh_6Y. Titolo cambiato con edit-design update_title "TEST STOCK riuso – da cestinare" (funziona).
- read-design open_transaction (txn 8671078613343787904). Nel template ci sono DUE rect con la foto del cacciatore (stesso media MAHNlPuPDR4): LBtBqrCWgNwRlt5r (full page, 1594x1986 a top -199) e LBTRCszJjFcycfPZ (inferiore, 1594x837). Ho modificato solo il primo.
- edit-design keep_open: update_fill {locator PBFG4NPzknTZXJlc-LBtBqrCWgNwRlt5r, asset_type image, asset_id MAHcDmbOn_Y, alt_text "Rubinetto che gocciola"} + resize_element 1080x1440 + position_element 0,0: applicato; l'imageBox viene scalato in modo sbagliato (1617x3227, top -620) -> serve crop_media.
- crop_media {left 0, top -700, width 1080, height 2150} (cover, proporzione asset 564:1123): ok. Thumbnail: la foto del rubinetto compare correttamente, nessun watermark; il secondo rect del cacciatore (non modificato) la copre in basso. Commit ok. read-design senza transaction conferma persistenza (thumbnail con rubinetto, updated_at cambiato).
- export-design {type png, width 1080, pages [1]} -> status success, url di download restituito. Nessun errore di watermark/licenza (come atteso: non e' contenuto Pro).
- Quindi il riuso di asset tra design e' tecnicamente OK (get-assets/update_fill accettano il mediaId, anche per asset non stock).

## Perche' non e' una via per le foto stock
create-design genera immagini AI e consuma crediti AI mensili (cooldown dopo l'esaurimento). Non cerca/inserisce foto dalla libreria stock. Il brief "stock photo" viene interpretato come richiesta di immagine; il risultato e' un PNG generato. Inoltre costa quanto generate-image (da evitare: la skill lo prevede solo come ultima risorsa). Resta ancora non verificato se una vera foto stock (mediaId di un design creato con foto stock da template/ricerca Canva UI) sia riusabile: nessun tool MCP di ricerca stock disponibile in questo test.

## Procedura raccomandata
Non adottare create-design come sorgente stock nella skill. Mantenere ordine: immagini utente > web libero (Unsplash/Pexels/Wikimedia via upload-asset-from-url) > generate-image ultima risorsa. Se si vuole comunque riusare un asset gia' presente su Canva: read-design (open_transaction, design_content) per il mediaId -> get-assets (verifica dimensioni) -> update_fill sul rect -> resize_element 1080x1440 + position 0,0 -> crop_media cover (imageBox width 1080, height = 1080*h/w, top negativo scelto per il soggetto) -> verifica thumbnail -> commit. Attenzione: resize_element scala l'imageBox, quindi crop_media va sempre dopo.

## Elementi da cestinare (cartella FAHZ-Xyh_6Y)
- Design DAHcDjbcPJk ("Goccia Instagram portrait post", generato da create-design) con asset MAHcDsacKDA e MAHcDmbOn_Y (asset AI generati nel team)
- Design DAHcDjH2Jag ("TEST STOCK riuso – da cestinare", copia di ddl_caccia, modificata)
- Export png URL temporaneo (nessun file da cestinare)
Nessun brand template o design preesistente modificato. generate-image mai chiamato.
