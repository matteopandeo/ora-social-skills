# Canva MCP capabilities (mcp__Canva__*) - mapped 2026-11-26 from tool schemas + read-only calls

Legend: [C] confirmed from schema/call output, [U] uncertain / not verified (would need a write/credit call).

## 0. Tool inventory (actual names in this session)
autofill-design, comment-on-design, copy-design, create-design, create-design-from-brand-template, create-design-from-candidate (legacy), create-folder, create-upload-url, create-video, create-brand-template-draft, edit-design, export-design, get-export-formats, generate-design (legacy), generate-design-structured (legacy), generate-image, get-generate-image-job, get-assets, get-brand-template-dataset, get-design-dataset, get-create-design-async-job, help, import-design-from-url, list-brand-kits, list-comments, list-folder-items, list-replies, merge-designs, move-item-to-folder, publish-brand-template, read-design, remove-background, reply-to-comment, request-outline-review (legacy), resize-design, resolve-shortlink, search-brand-templates, search-designs, search-folders, separate-image-layers (+job poller), upload-asset-from-url, video tools.
NOT present: any stock photo/media search tool; any tool exposing GPT Images / external models by name; no "duplicate page" / "delete page" inside edit-design (those live in merge-designs).

## 1. Brand template -> design, autofill
- create-design-from-brand-template(brand_template_id, page_numbers?[1-based], user_intent). Creates a normal editable design (new design_id) containing selected pages (or all). NO data fill. [C] schema. Text/images stay native elements (editing them afterwards via edit-design) [C-ish: result is a regular design; editability is Canva's native behavior, not explicitly stated].
- autofill-design(brand_template_id XOR design_id, data{fieldName: {type:text,text} | {type:image,asset_id} | {type:video,asset_id} | {type:chart,chart_data{rows[{cells[{type,value}]}]}}}, title?, update_in_place? (only some accounts, destructive), user_intent). Returns design_id. [C]
  - Supports text, image, video, chart. Keys must exactly match dataset field names.
  - Page scope: schema has NO page_numbers param -> autofill operates on the whole template (all pages that carry fields). Cannot select pages in the same call. [C absence of param]; behavior for multi-page templates not tested [U].
  - Only works if template has tagged data fields. Check with get-brand-template-dataset(template_id) -> {dataset:{field:{type}}}; {} = not autofillable.
- LIVE DATASET RESULTS (this account):
  - EAHbd1vsyAY "Copia di OGM": {} (no fields)
  - EAHahRT7tD4 "Il voto e tuo - Template carosello ORA! 1080x1350": {} 
  - EAGpdCJr7LA "TEMPLATE_carosello_standard": {}
  - EAHZTIK8ef8 "ORA! - Template commento notizia": fields immagine_cerchio(image), sfondo_copertina(image), slogan(text), titolo(text), commento(text), sottotitolo(text), etichetta(text), sfondo_commento(image)
  => Most ORA! carousel templates are NOT autofillable as published. Fields can be added: create-brand-template-draft(brand_template_id) -> read-design(open_transaction:true) -> edit-design op update_autofill_field{locator_id, autofill_field_label} -> commit -> publish-brand-template(design_id). [C schemas, flow in tool description; not executed]. This modifies/republishes the template - needs user OK.
- Brand templates in account (search-brand-templates, 20 returned; design_types shows "custom"/"unknown"): ORA! carousel ones: EAGpdCJr7LA carosello_standard, EAGpdA1t4nQ carosello_BLU, EAGpdBGRCVA carosello_VERDE, EAGpdOb1vw0 carosello_MARRONE, EAHahRT7tD4 "Il voto e tuo", EAHZTIK8ef8 commento notizia, EAHbd1vsyAY OGM copy, EAHbd8v4cuQ ddl_caccia, EAHbdyefWjQ Truffarellum, EAHbd-RcYYo bonus_200_euro, EAG074JaLac Allucinazioni rubrica, EAGpdO89e2o Citazione, EAGpdOazW9M Foto_DrinDrin; plus reel covers, event templates. Thumbnails 640x800 / 600x800 (4:5 => 1080x1350).
- search-brand-templates params: query, limit, continuation, dataset("any"|"non_empty"), design_types (only "presentation"), brand_kit_id.
- Brand kits: list-brand-kits -> kAHbc94Im5c "ORA!" (and an unnamed kAGYzBGUDOY). Brand kit only needed for create-design (brand_kit_id); not needed for templates.

## 2. Page-level assembly
- merge-designs(type: create_new_design | modify_existing_design, design_id (for modify), title (required for new), operations[<=500], user_intent). [C]
  - insert_pages{source:{type:"design", design_id, page_numbers?[]}, after_page_number? (0=start, omit=append)}
  - move_pages{from_page_numbers[], to_after_page_number}
  - delete_pages{page_numbers[]} (permanent; modify only)
  - create_new_design accepts only insert_pages. Operations execute sequentially; page numbers refer to updated structure.
  - Source must be a DESIGN id (D...). Brand template ids (EAH...) are not accepted -> first materialize each template with create-design-from-brand-template(page_numbers=[..]) (or copy-design) to get design ids, then merge. [C from schema; EAH id rejection inferred]
  - Tool requires explicit user approval of the exact operations before each call (per description).
- copy-design(design_id, page_numbers?) -> new design with selected pages (single source).
- edit-design: add_page{width,height,background_color,title}, reorder_page{page_id,anchor_page_id,position before|after}. No delete_page / duplicate_page in edit-design.
- Brand template creation with page_numbers: create-design-from-brand-template(page_numbers) = pick pages from ONE template. 
- Cross-template pages in one design: confirmed via merge-designs; help tool says Canva UI allows it in Teams plan; limits: 500 pages per design, 20 "page types" in multi-design (help). Instagram carousel max 20 slides (not from Canva; general IG fact).
- Different page sizes in merged design: [U] (all ORA templates are 4:5 so fine).

## 3. edit-design
Transaction model [C]: read-design(design_id, open_transaction:true, filter.fields incl "thumbnails") -> transaction_id. edit-design(transaction_id, page_index, operations[], finalize:"keep_open"). Then edit-design(transaction_id, finalize:"commit") (permanent) or "cancel". commit/cancel cannot carry operations. One page per call (page_index required with operations) -> loop per page. Tool says: show preview + get user approval before commit.
Operations [C]: update_title; replace_text(locator_id,text); find_and_replace_text(locator_id,find_text,replace_text) (works on responsive pages); update_fill(locator_id,asset_type image|video,asset_id,alt_text<=250) replaces image in existing frame; insert_fill(page_id,asset_type,asset_id,alt_text,left/top/width/height/opacity/rotation); delete_element; position_element(top,left); resize_element(width/height, preserve_aspect_ratio; text: width only); format_text(color hex, font_size 1-800, font_weight normal|bold, font_style, decoration, line_height, text_align start|center|end, link, list_level, list_marker, strikethrough); add_text(page_id,text,left,top,width,opacity,rotation); insert_shape(svg path M/L/H/V/C/S/A/Z, fill color, stroke, corner_rounding); replace_shape; add_page; reorder_page; update_opacity; layer_element(front|back); recolor_element(hex); rotate_element; group_elements/ungroup_elements; flip_media; crop_media(left,top,width,height,rotation); replace_speaker_notes; update_text_anchoring; update_stroke_properties; update_line_properties; update_autofill_field(locator_id, autofill_field_label).
NOT available: font family change (only size/weight/style) [C absence], delete/duplicate page, per-element font picking, gradients, brand-kit font application. Colors only as hex.
Params: is_editable, is_responsive, is_empty (from read-design page flags; responsive pages (docs) only accept update_title, replace_text, update_fill, delete_element, find_and_replace_text).
Locator ids look like "PBxxx-LByyy" (page-element); read-design accepts trailing id too.

## 4. Images
- Local file: create-upload-url(user_intent) -> single-use upload_url; then HTTP POST raw bytes, header Content-Type: application/octet-stream (no multipart/base64) -> response has media/asset ids (mediaId). e.g. `curl -X POST -H 'Content-Type: application/octet-stream' --data-binary @file.png "$UPLOAD_URL"`. Sandbox network must allow the host [U]. Short expiry, one use per file. [C from description]
- Public URL: upload-asset-from-url(url, name) -> media_id. HTTPS public only.
- Generated image: generate-image(prompt, aspectRatio enum SQUARE_1_1|LANDSCAPE_16_9|4_3|3_2|5_4|2_1|PORTRAIT_9_16|4_5|3_4|2_3|1_2, imageReferences[{type:MEDIA,id}] for edit/restyle, user_intent). Returns jobId only. Poll get-generate-image-job(jobId) until SUCCESS/FAILURE (when widget shown, the widget polls). On SUCCESS returns image + media_id (used as asset_id in update_fill/insert_fill/autofill) + "Open generated image" link. No style param or model param. [C]. Costs AI credits.
- Stock images: NO search tool. help tool only says use editor photo search (UI). Workaround: none inside MCP; use create-design/generate-design with brief (Canva picks stock) [U], or upload own/URL images. Brand-kit logos via... no tool to list kit assets [C absence].
- GPT Images / external models: not exposed; generate-image is Canva's internal model (unnamed). [C absence]
- Place image: update_fill on an existing image element (keeps frame/crop), or insert_fill with explicit box; crop_media to reposition. get-assets(asset_ids) returns metadata+thumbnail for media in design.
- remove-background(sourceMedia{type:MEDIA,id}) -> new transparent image. separate-image-layers(asset_id,title) -> async job -> new editable design from flat PNG/JPG/WEBP (poll get-separate-image-layers-job).

## 5. read-design / get-design-dataset / QA
- read-design(design_id or share URL, filter{fields: design_metadata|page_metadata|design_content|thumbnails|presenter_notes, page_indices, thumbnail_pages, element_ids}, open_transaction, transaction_id). design_content gives structured per-page elements with locator ids, text, positions, asset ids, isEditable, type fixed|responsive (per edit-design param docs) [C partly; exact JSON shape not observed - U]. Thumbnails returned per requested page (image previews). Reading with transaction_id shows UNSAVED edits -> visual QA before commit.
- get-design-dataset(design_id): autofill fields of an existing design.
- export-design(design_id, format{type pdf|png|jpg|gif|pptx|mp4|csv, pages[], width, height (40-25000), quality (jpg 1-100), export_quality regular|pro, as_single_image, lossless, transparent_background, size (pdf)}). Returns download URL. get-export-formats(design_id) lists supported types+pages. Per-page PNG: type png + pages[n] [C]. Export only reflects COMMITTED design (not open transaction) [likely; U].
- QA options: thumbnails via read-design (works in-transaction), or export PNG then download URL and view.

## 6. Constraints
- Autofill needs tagged brand template fields (see above) and brand template availability depends on Canva plan (brand templates = Teams/Enterprise; this account has them). Merge across designs approved per-call.
- Async: create-design, generate-image, separate-image-layers, create-video are jobs with polling (polling_policy.wait_seconds; continuation_token for create-design). create-design-from-brand-template, autofill, merge, copy are synchronous returning design_id [C schema, not timed].
- Limits: 500 ops per merge; 500 pages/design; 25 etc. Rate limits: not documented in schemas [U]. Text elements: resize only by width. Font family not changeable.
- Edits to existing designs: commit is irreversible; copy before editing to preserve template-derived design (templates themselves are not touched by create-design-from-brand-template).
- User approval expected before commit and before merge-designs.
- generate-design/generate-design-structured/request-outline-review are legacy (create-design supersedes), create-design for presentations/social posts generates NEW layout, not from brand template (can take references[] of template/design ids, brand_kit_id) - not guaranteed to match template fidelity [U].

## 7. Recommended pipeline (4 templates -> one carousel)
1. Discover: search-brand-templates(query) -> ids. get-brand-template-dataset for each. Also read-design on a materialized copy to see slide purposes.
2. Materialize chosen pages: create-design-from-brand-template(templateId, page_numbers=[n..]) for each of the 4 templates (parallel) -> design ids D1..D4. (If the same page is needed twice, merge insert_pages can repeat page numbers [U], or copy-design.)
3. Assemble: merge-designs(type=create_new_design, title, operations=[insert_pages{D1,[p]}, insert_pages{D2,[p]}, ...]) in desired order (append by omitting after_page_number). Get user approval first. -> final design_id D.
   (Alt if all templates are autofillable: autofill each first, then merge.)
4. Upload images: user local file -> create-upload-url + curl POST; URL -> upload-asset-from-url; AI -> generate-image + poll. Collect asset_ids.
5. Read: read-design(D, open_transaction:true, fields[design_content,thumbnails]) -> transaction_id, locator ids per page, text per element, which are image frames.
6. Edit, per page: edit-design(transaction_id, page_index=i, finalize keep_open, operations[replace_text..., update_fill..., format_text for size/fit...]). Re-read with transaction_id + thumbnails to QA text overflow (text only resizable by width; shrink font_size via format_text).
7. Preview to user, get approval, edit-design(finalize:"commit").
8. QA export: export-design(D, {type:"png", pages:[1..n], width:1080, height:1350}) -> download URLs (or read-design thumbnails). Share design link (editable) + previews.
Fallback if a template lacks autofill: that is fine; replace_text/update_fill by locator_id replaces the need for autofill. Autofill only matters for non-interactive single-call filling and works on whole template.
Open questions to test with a throwaway design: (a) merge-designs accepting duplicate page inserts; (b) read-design design_content JSON shape; (c) whether sandbox can POST to upload_url; (d) export of in-transaction state; (e) rate limits.
