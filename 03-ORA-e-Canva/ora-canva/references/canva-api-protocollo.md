# Protocollo e limiti dell'API Canva (connettore MCP)

I nomi degli strumenti cambiano tra le versioni del connettore. Equivalenze:
- `start-editing-transaction` = `read-design` con `open_transaction: true`
- `perform-editing-operations` = `edit-design` con `finalize: "keep_open"`
- `commit-editing-transaction` = `edit-design` con `finalize: "commit"`
- `cancel-editing-transaction` = `edit-design` con `finalize: "cancel"`
- `get-design-content` / `get-design-thumbnail` = `read-design` con `fields`

## Risolvere un design
- Link breve `canva.link/...` → `resolve-shortlink` (funziona anche con le cartelle: restituisce `/folder/<ID>`).
- URL completo → l'ID è il segmento dopo `/design/`.
- ID che inizia con `D` → usalo direttamente, senza cercarlo.
- Nessun riferimento → chiedilo.

## Transazioni
1. Apri: `read-design` con `open_transaction: true` e `fields` che includano `thumbnails` e `design_content`. Salva `transaction_id`, gli ID degli elementi (`locator_id`) e i valori di `isEditable` e del tipo di pagina.
2. Operazioni: raggruppa più operazioni in una sola chiamata `edit-design` (`keep_open`, `page_index`).
3. Dopo ogni chiamata, confronta la miniatura e il documento restituito prima di fare altre correzioni.
4. Salva con `commit` (nessuna operazione nella stessa chiamata). Dopo il commit la transazione non è più valida.
5. Se apri una transazione solo per leggere, chiudila sempre con `cancel`.

**Approvazione.** Il commit è definitivo. Per modifiche ad-hoc mostra l'anteprima e chiedi un sì esplicito. Se l'utente ha già chiesto esplicitamente quel lavoro (es. "crea la slide") o ha approvato un piano di modifiche, la sua richiesta vale come approvazione: non chiedere di nuovo.

## Cosa si PUÒ fare (`edit-design`)
- Testo: `replace_text`, `find_and_replace_text`, `format_text` (dimensione, peso normal/bold, stile, colore, allineamento, interlinea, sottolineato, barrato, link, elenchi)
- Media: `update_fill` (sostituisce immagine o video e mantiene il livello), `insert_fill` (aggiunge in cima), `crop_media`, `flip_media`
- Layout: `position_element`, `resize_element` (per i testi solo la larghezza), `rotate_element`, `update_opacity`, `layer_element` (solo front/back), `group_elements`/`ungroup_elements`
- Forme: `insert_shape` (path SVG con comandi M/L/H/V/C/S/A/Z), `replace_shape`, `recolor_element`, `update_stroke_properties`
- Pagine: `add_page`, `reorder_page`; titolo con `update_title`; note relatore; campi autofill

Dopo `resize_element` su un'immagine, il riquadro interno dell'immagine **non** si adatta da solo: chiama `crop_media` con la nuova larghezza e altezza.

## Cosa NON si può fare
- **Scegliere il font** di un testo (si cambiano solo dimensione, peso e stile). `add_text` crea testo nel font predefinito.
- Creare l'effetto riempimento sotto il testo (etichette gialle) o le ombre dei testi.
- Ridimensionare una pagina esistente.
- Cancellare un design (si può solo spostarlo; il cestino è manuale).
- Cercare nelle foto stock o negli elementi di Canva.

**Soluzione per i font.** Si parte da pagine che hanno già le caselle giuste: si duplica una slide del template con `merge-designs` (`modify_existing_design`, `insert_pages` dalla stessa design o da un'altra), poi si cambia testo, dimensione e posizione. Se l'utente chiede di partire da una grafica in un altro formato, la si ricostruisce su una slide del template, portandoci dentro le sue immagini con `update_fill`.

## Gestione di pagine e design
- `copy-design` (anche solo alcune pagine) → nuovo design; l'originale resta intatto.
- `merge-designs`: **una sola operazione per chiamata**. Per unire molti design: crea il design con la prima `insert_pages`, poi aggiungi le altre con `modify_existing_design`, una alla volta. `delete_pages` è definitivo: chiedi conferma, salvo che l'utente l'abbia già approvato.
- `move-item-to-folder` per archiviare. `list-folder-items` per elencare.
- `create-design` genera un design nuovo a partire da una descrizione. Quando appare il widget non va interrogato il job: per ritrovare il design, aspetta e poi elenca la cartella principale ordinando per data di creazione. È anche il modo per ottenere foto di persone e sfondi quando l'utente non ne fornisce.
- `get-assets` mostra miniature e tag delle immagini (utile per capire quale immagine è lo sfondo e quale la persona scontornata).

## Leggere colori e font
La lettura con transazione restituisce `fontRef`, `fontWeight`, colori, interlinea e rotazioni dei testi, e path, colori e rotazioni delle forme. Font ORA: Poppins Black = `YAFdJjbTu24,1`, Spline Sans = `YAGdS-jzDEo,0`. La miniatura resta comunque il riferimento per il giudizio visivo.

## Pagine responsive
Se una pagina è `type: "responsive"`, sono ammessi solo `update_title`, `replace_text`, `update_fill`, `delete_element` e `find_and_replace_text`.
