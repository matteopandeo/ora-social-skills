# Protocollo e limiti del connettore Canva

I nomi degli strumenti possono cambiare tra le versioni del connettore. Se non trovi uno strumento con il nome indicato, cerca quello con la funzione equivalente.

## 1. Riferimenti

- Link brevi `canva.link/...`: usa `resolve-shortlink`, che funziona anche con le cartelle.
- URL completo: l'ID del design è il pezzo dopo `/design/`. Se l'account collegato non ha accesso diretto, `read-design` accetta anche **l'URL completo di condivisione**, che a volte dà la sola lettura.
- Gli ID che iniziano con `D` sono design, `FA` cartelle, `MA` immagini, `PB` pagine, `LB` elementi.

## 2. Transazioni (modifiche)

1. **Apri**: `read-design` con `open_transaction: true` e `filter.fields` = `["thumbnails", "design_content"]`. Annota `transaction_id`, i `locator_id`, `isEditable` e il tipo della pagina.
2. **Modifica**: raggruppa più operazioni in una sola chiamata `edit-design` con `finalize: "keep_open"` e `page_index`.
3. Dopo ogni chiamata **confronta la miniatura** restituita con quella di partenza e controlla il documento prima di fare altre correzioni.
4. **Salva**: `edit-design` con `finalize: "commit"` e senza operazioni. Dopo il commit la transazione non vale più.
5. Una transazione aperta solo per leggere si chiude con `finalize: "cancel"`.
6. Non dire mai che una copertina è salvata prima che il commit sia andato a buon fine. Una transazione lasciata aperta perde le modifiche.

**Approvazione.** Il commit è definitivo. Se l'utente ha chiesto esplicitamente la copertina, la sua richiesta vale come approvazione. Se invece ha chiesto solo una proposta, o se modifichi un design che esisteva già, mostra l'anteprima e chiedi un sì prima del commit.

## 3. Limiti da conoscere (verificati sui design di ORA)

- **I design con troppe pagine non si aprono in modifica.** L'archivio da 119 pagine viene rifiutato. Copia le pagine che ti servono con `copy-design` e `page_numbers`, poi lavora sulla copia.
- **Non si può scegliere il font**: si cambiano solo dimensione, peso e stile, e `add_text` crea testo nel font predefinito. I testi si fanno **sempre** partendo dalle caselle già formattate delle pagine del template.
- Le **ombre del testo** non si creano via API: arrivano con le caselle del template.
- **Testo a due colori nella stessa casella** (bianco più parola chiave gialla): `replace_text` probabilmente rende tutto di un colore. Usa `find_and_replace_text` su ciascun pezzo. Per esempio, "Una visione per " diventa "Il futuro di " e "vicenza" diventa "Padova": così ogni pezzo tiene il suo colore. Controlla sempre la miniatura dopo.
- **Le caselle non si duplicano.** Se servono più caselle di quelle che ci sono, scegli un'altra pagina del template oppure copia una pagina che le ha.
- `format_text` vale per **tutta la casella** (dimensione, colore, interlinea, allineamento). Per i testi, `resize_element` cambia solo la larghezza.
- **Sfondo della pagina con foto**: in alcune pagine la foto non è un elemento ma lo sfondo della pagina (`background.media`). Per cambiarla inserisci la nuova immagine con `insert_fill` a 1280×720 (top 0, left 0), poi portala dietro a tutto con `layer_element` → `back`. Lo sfondo vecchio resta sotto, coperto.
- **Ordine dei livelli**: si cambia solo con `layer_element` front/back. Per ottenere un ordine preciso, porta davanti gli elementi uno alla volta, dal più basso al più alto.
- **Dopo `update_fill`** su un'immagine il riquadro non si adatta da solo. Imposta le proporzioni giuste con `resize_element` e poi chiama `crop_media` con la stessa larghezza e altezza, così l'immagine riempie il riquadro senza deformarsi. Le proporzioni dell'immagine si leggono con `get-assets` (metadata width/height).
- **Asset dei colleghi**: alcune immagini del template appartengono ad altri account del team, e `get-assets` può rispondere "permission denied". Si possono comunque lasciare dove sono. Per riusarle altrove copia la pagina che le contiene; se `update_fill` fallisce, carica di nuovo l'immagine.
- `merge-designs` fa **una sola operazione per chiamata**. `delete_pages` è definitivo.
- I design **non si cancellano** via API, si possono solo spostare. Le copie di prova vanno segnalate all'utente, che le mette nel cestino.
- Nelle pagine `type: "responsive"` sono ammessi solo `update_title`, `replace_text`, `update_fill`, `delete_element` e `find_and_replace_text`.

## 4. Caricare un file dal computer

1. Chiama `create-upload-url`: restituisce un indirizzo valido per **un solo** caricamento, che scade presto.
2. Carica con `python scripts/canva_file.py carica FILE --url "INDIRIZZO"`. Lo script fa una POST con i byte del file e `Content-Type: application/octet-stream`.
3. La risposta contiene gli ID della risorsa (l'asset `MA…`): usali in `update_fill`, `insert_fill` e `remove-background`.
4. Se fallisce, **chiedi un nuovo indirizzo**: non riusare mai quello vecchio.
5. Non caricare mai i file su siti esterni per ottenere un link pubblico.

## 5. Scontornare

- `remove-background` con `sourceMedia` = `{"type": "MEDIA", "id": "MA…"}` dell'immagine caricata. Restituisce una nuova immagine con lo sfondo trasparente e non ritaglia.
- Prima di scontornare carica il fotogramma **a piena risoluzione**, senza `--yt`: più pixel danno uno scontorno migliore.
- Controlla il risultato nella miniatura: capelli, spalle, microfoni e mani. I fotogrammi mossi o compressi danno bordi sporchi. In quel caso usa una foto della persona già scontornata (vedi `dati/persone.json`) o chiedine una all'utente.

## 6. Esportare e salvare in locale

1. `export-design` con `format`: `{"type": "jpg", "quality": 90, "width": 1280, "height": 720}`. In caso di dubbio controlla prima i formati con `get-export-formats`.
2. Scarica con `python scripts/canva_file.py scarica "URL" --out "<cartella del video>/<nome video>_copertina.jpg"`.
3. Se supera i 2 MB, riesporta con `quality` 80.

## 7. Cartelle e titoli

- Ogni copertina nuova va **subito** nella cartella post prodotti (`FAHZ-Xyh_6Y`) con `move-item-to-folder`, prima delle modifiche, salvo che l'utente indichi un'altra cartella.
- Titolo del design: `Copertina YT – <titolo> – <AAAA-MM-GG>`, con `update_title` nella prima chiamata `edit-design`.
- Il template `DAHbSIM3c6Y` non si modifica mai per fare una copertina: si copia la pagina. Si modifica solo se l'utente chiede di cambiare il template.
