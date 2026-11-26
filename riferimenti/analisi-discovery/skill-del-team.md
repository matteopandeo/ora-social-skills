# Analisi skill team ORA! — /home/user/ora-social-skills/03-ORA-e-Canva/

## 0. Inventario file
- ora-canva/: SKILL.md, references/{canva-api-protocollo.md, flussi-canva.md, stile-copertine-reel.md}
- copertine-youtube-ora/: SKILL.md, README.md, dati/persone.json (solo template vuoto), references/{analisi-archivio.md, canva-protocollo.md, stile-copertine-yt.md}, scripts/{_ambiente,anteprima_youtube,canva_file,controlla_ambiente,esporta_fotogramma,estrai_fotogrammi,trascrivi}.py (+ __pycache__)
- post/SKILL.md (1 KB, "in costruzione"), canva-cli/SKILL.md (frontmatter e basta), edit-design, brand-check, get-design-feedback, resize-for-social-media, implement-feedback, bulk-create (SKILL.md singoli, inglese).
- Nessun file/riferimento a un carosello in dettaglio (vedi §6).

## 1. CONVENZIONI

### Frontmatter
Team ORA (ora-canva, post): campi `name` (tra virgolette) e `description` (tra virgolette, una riga lunghissima). copertine-youtube-ora: `name`, `description` (senza virgolette), `compatibility` (campo extra: requisiti ambiente: "Claude Code con il connettore Canva. Sul computer servono ffmpeg e Python 3.9+...").
Generiche Canva: `name: canva-xxx` (prefisso canva-, kebab-case, es. canva-edit-design), `description` in inglese, senza virgolette, in forma "Use when the user asks '...'".

### Description style (ORA)
- Italiano. Una sola frase/paragrafo lungo (ora-canva ~700 caratteri; copertine-yt ~800).
- Struttura: (1) cosa fa, con specifiche tecniche tra parentesi (formato, font, hex, posizioni); (2) elenco dei flussi inclusi; (3) trigger imperativo: "Usala SEMPRE quando l'utente scrive /post, chiede un post, una copertina, ..., anche se non nomina ORA o le regole di stile." / "Usala SEMPRE quando l'utente chiede una copertina, una miniatura o una thumbnail per YouTube, indica un file o una cartella di video (mp4, mov, mkv…) o scrive 'copertina per questo video', anche senza nominare ORA, Canva o YouTube."
- Disambiguazione esplicita verso skill vicine: "Per le copertine verticali dei reel (1080x1920) vale invece il sistema delle copertine reel ORA."
- post: "Usare quando si chiede /post o di creare un nuovo post." (forma impersonale, breve, più vecchia).
- NOTA: ora-canva.description già cita "caroselli" ma il contenuto copre solo reel/post-da-template; la skill `post` cita "post e caroselli" ma è vuota. Rischio di conflitto di trigger con la nuova skill carosello: la description nuova deve indicare chiaramente "caroselli" e magari le skill esistenti vanno aggiornate/richiamate.

### Layout cartelle
`<nome-skill>/SKILL.md` + `references/*.md` (regole, protocolli, cataloghi) + `scripts/*.py` (solo copertine-yt, uso locale) + `dati/*.json` (stato persistente tipo persone ricorrenti) + `README.md` (solo copertine-yt, per umani: installazione, uso, "cosa c'è nella cartella"). Nome cartella skill = `name` in kebab-case italiano (`ora-canva`, `copertine-youtube-ora`). File riferimento in italiano, kebab-case: `stile-copertine-reel.md`, `stile-copertine-yt.md`, `canva-api-protocollo.md`, `canva-protocollo.md`, `flussi-canva.md`, `analisi-archivio.md`. Script in snake_case italiano (`estrai_fotogrammi.py`, `controlla_ambiente.py`); docstring italiano con "Uso:" ed esempi; solo stdlib dove possibile; helper `_ambiente.py` riavvia sul `.venv` della skill.

### Lingua, tono, headings
- Tutto in italiano, seconda persona singolare/imperativo ("Leggi", "Controlla", "chiedi"), tono diretto, asciutto, operativo; niente emoji nei testi (solo 📍 nei titoli YT come elemento grafico).
- SKILL.md: H1 titolo ("# ORA! su Canva — metodo di lavoro unificato", "# Copertine YouTube ORA! da un video sul computer"); H2 numerati "## 1. Dove stanno le cose", "## 2. ...". Prima un paragrafo introduttivo che spiega cosa fa la skill e rimanda ai file `references/`.
- Primo H2 è sempre "Dove stanno le cose" con tabella `Cosa | Link/ID | Note` (ID Canva).
- references: H1 + riga "Indice: 1. ... · 2. ..." con separatore "·"; sezioni H2 numerate; separatori `---`; ultima sezione = "Checklist finale (prima del commit)" con `- [ ]`.
- Tabelle markdown per cataloghi (slide, formati, font, loghi), blocchi di codice ASCII per griglie/schemi, notazione per i titoli (`[etichetta]`, **MAIUSCOLO**, minuscolo).
- Grassetto per le regole chiave e i valori numerici; codice inline per ID Canva, nomi tool, campi.
- Flussi: passi numerati ("## 4. Flusso /post" → 1..6) con sotto-elenchi; sezione finale "Regole di comportamento" o "Errori frequenti" (copertine-yt §10, formato **"messaggio d'errore"**: causa+rimedio).
- Rimandi ad altri file: "Le regole complete ... sono in `references/stile-copertine-reel.md`. Leggilo **prima** di creare...", "Leggi X **prima** di ... e Y prima di toccare Canva", con § numerato ("§4", "§7"). Script chiamati con percorso `<skill>/scripts/x.py`.

### Checkpoint di conferma
- Regola uniforme: il **commit è definitivo** → approvazione. "Se l'utente ha chiesto esplicitamente di creare il post, quella richiesta vale come approvazione; per modifiche ad-hoc a design esistenti, chiedi conferma prima del commit." (ora-canva §4.5). Stesso in canva-protocollo YT §2 e canva-api-protocollo.
- Scelta template/formato: copertine-yt §5 propone formato + 2–3 titoli + fotogrammi in UN solo messaggio e aspetta, "Se l'utente ha già detto titolo e formato, o ti ha chiesto di fare tu, vai avanti senza chiedere."
- Multi-item: proposta in un'unica tabella da approvare in blocco, poi esecuzione una per una e riepilogo (copertine-yt §9).
- Commenti revisori: UNA sola approvazione sul piano, poi esegui tutto e commit senza richiedere.
- Bulk: conferma mapping colonne→campi; >50 righe avvisa e proponi prova su 3.
- Eliminazioni/`delete_pages`/`find_and_replace` ambigui: conferma scope.
- Se manca template adatto: "chiedi all'utente invece di inventarne uno". Installazioni sul computer: chiedere prima. Nomi persone: mai dedurli dal volto, chiedere.
- Finale: messaggio breve con link, cartella in cui si trova, copie di prova da cestinare a mano.

## 2. ORA-SPECIFICHE vs GENERICHE
**Team-authored ORA-specific (italiano, con ID e regole ORA):**
- `ora-canva` (SKILL.md + 3 references) — skill ombrello: reel 1080x1920, post da template, e riassume/fonde le generiche con adattamenti ORA (brand check con colori ORA, checklist copertine nel feedback, nota resize zona sicura).
- `copertine-youtube-ora` (miniature 1280x720 da video locale; script Python, README, dati).
- `post` — ORA-specifica ma embrionale: solo "Regola 1" (cartelle template/post prodotti) e "(in costruzione)". È la matrice che ora-canva ha assorbito.
**Generiche/Canva-provided (inglese, nessun ID ORA, nomi tool vecchi `Canva:start-editing-transaction`):** edit-design (canva-edit-design), get-design-feedback (canva-design-feedback), brand-check (canva-brand-check), implement-feedback (canva-implement-feedback), resize-for-social-media (canva-resize-for-social-media), bulk-create (canva-bulk-create), canva-cli (stub: solo frontmatter "Use the Canva CLI to use Canva's REST APIs."). Il loro contenuto è stato tradotto/riassunto in `ora-canva/references/flussi-canva.md`.
Nota: edit-design generica dice CANNOT "Add new text elements / reorder pages / group / opacity" mentre il protocollo ORA (connettore più nuovo) elenca come possibili add_page, reorder_page, group/ungroup, update_opacity, layer_element, insert_shape ecc. → il protocollo ORA è più aggiornato; ignorare le limitazioni dell'inglese.

## 3. IDENTITÀ VISIVA ORA

### Colori
- Giallo ORA **#ffd957** (parola chiave, etichette, cognomi, città, forme gialle, cerchio logo)
- Nero #000000 (testo sulle etichette gialle; logo su sfondi chiari)
- Bianco #ffffff / #fafafa (titolo YT) / **#f1f1f1** (frase d'attacco reel Spline Sans)
- Supporto (brand page YT): #332e32 grigio scuro, #407282 blu petrolio (poco usato), #eeeeee grigio chiaro
- Brand check ORA: "giallo #ffd957, nero, bianco/#f1f1f1, Poppins Black + Spline Sans, logo ((ORA!)) nella posizione fissa". Se brand kit non espone colori/font non inventare: usa quelli ORA o chiedi; "Non verificabile".

### Font
- **Poppins Black** fontRef `YAFdJjbTu24,1` (weight heavy): keyword MAIUSCOLO, bianca, 138–210 px, interlinea 0.8, spacing 0 (reel); titoli YT interlinea 0.78, nomi 0.9, spacing 0.021.
- **Spline Sans** `YAGdS-jzDEo,0` bold: frase d'attacco (#f1f1f1, 84–108 px, interlinea 0.84, spacing −0.02, minuscolo) ed etichette gialle (#000 su fill #ffd957, ~75–104 px, interlinea 1.2 una riga / 1.1 più righe).
- Condensati vecchi `YAEzv44m-7M,0`, `YAEp6dEg5M8,0`: non più usati per i titoli. Brand page indica ancora Spline Sans + 2 condensati mentre le copertine usano Poppins Black (incoerenza segnalata in analisi-archivio).
- Le caselle di testo del template hanno ombra morbida (non creabile via API).

### Logo ((ORA!))
- Reel: asset `MAG0kt1aasU`, top **1576.46**, left **428.08**, **216×66.01**; "Non si sposta e non si ridimensiona mai". Versioni locali (es. "ORA! Sardegna") solo se l'utente lo chiede.
- YT: `MAHYGQyMQlM` bianco 211×60 (sfondi scuri, alto centro, top 12–42); `MAG0ko-mftk` nero ("ora n.svg", 95–177 px largh., alto centro o alto destra); `MAHLzkqn5ic` nel cerchio giallo (TV, ~125 px); `MAGfE3-9QQI`+`MAGdUZH6KIQ` logo tondo con persone+onde (solo pagina brand). Uno solo per copertina, piccolo, in alto; bianco su scuro, nero su chiaro.
- Altri asset: `MAHCCOZlXB8` Blur Rectangle Box (ombra nera sfocata dietro testi su sfondi chiari), `MAHXcsNhzIc` spilla rossa 📍 (città), `MAHHB_bykz8` logo FdI.
- Reel: ombra titolo `MAGST1YpLwo` (Black Gradient Shadow, ~1150×1030, opacità 0.85, top ≈95–140); ombra persona/alone `MAG_O5VR_1I` (Round Soft Shadow 1150×1150, top 880, opacità 0.75; versione alone 1667.7×1667.7 top 644.77 left −293.85); sfumatura laterale `MAFvW5ALujQ` (2203.7×1229.5, rot −66.2°, opacità 0.86, top −61.8, left −801.6; opzionale in basso rot −165°/174°); `MAG-IX_smj4` ombra grande di alcune slide (se sopra la keyword va spostata in fondo, altrimenti keyword grigia).

### Formati/dimensioni
- Reel/Story/TikTok/Short 1080×1920; zona sicura griglia profilo IG 1080×1440 centrale (bande 0–240 e 1680–1920 vuote); metà y=960; titolo centro ≈ y600, fascia 240–960; persona a mezzo busto testa a y≈900–960; logo y 1576.
- YT 1280×720, JPG q85–90, max 2 MB, zona durata x 1010–1280 / y 585–720, leggibilità a 168×94; margini ≥~45 px (43–107 usati).
- Tabella resize: feed verticale 1080×1350; Story/Reel 1080×1920; link orizzontale 1200×627 (628 X, 630 FB); LinkedIn quadrato 1200×1200; Pinterest 1000×1500; YouTube video 1920×1080; quadrato 1080×1080. "Tutti i canali" = 1080×1350, 1080×1920, 1200×627, 1920×1080; "Tutti i formati" = 9:16, 4:5, 1:1, 16:9. Nota: reel ridimensionato a 1080×1440/1080×1350 deve tenere titolo in zona sicura.
- Margini laterali reel ≥~80 px (contenuto x 80–1000).

### Tono di voce (ricavato dagli esempi)
Titoli colloquiali, minuscoli, domande retoriche ("serve davvero?", "e la politica?", "E NOI?", "LA VOGLIAMO FARE O NO?"); keyword = parola che ferma lo scroll (nome, concetto, numero); temi politici/economici (affitti, legge elettorale, dazi, case popolari, pensioni, automotive); serie fisse: "PENSIERI DEL SEGRETARIO", "DOVE CI COLLOCHIAMO?" (nomi serie mai modificati). Apostrofo tipografico (L’ISLAM, D’ITALIA), accenti maiuscoli corretti (È, PERCHÉ, CITTÀ). Virgolette “ ” e & gialle. Nessun documento "tone of voice" esplicito oltre questo.

### Cartelle/ID Canva
- Cartella template `FAHZ-UWrjSk` (https://canva.link/la46d2bi1qsywh9)
- Cartella post prodotti `FAHZ-Xyh_6Y` (https://canva.link/3ev01ups7gplgf7)
- Cartella copertine reel (archivio storico) `FAHDixkmoQ8` (https://canva.link/5wz8tbj94adz0nu)
- Template "TEMPLATE copertine reel – forme gialle" `DAHaQI4a_b8` (11 slide catalogate)
- "MATRICE copertine reel ORA – definitive" `DAHaQONCGZY` (64 copertine, riferimento visivo)
- Template copertine YT (10 formati) `DAHbSIM3c6Y`; archivio "ORA! COPERTINE YT" `DAHWZvon-1s` (119 pagine, solo consultazione, non apribile in modifica)
- Prefissi ID: D design, FA cartelle, MA immagini, PB pagine, LB elementi.
- Brand kit ID: NON presente in nessun file (si usa `list-brand-kits`; potrebbe non esporre hex/font).
- Titolo design YT: `Copertina YT – <titolo> – <AAAA-MM-GG>`. Nessuna convenzione di titolo per reel/post.

### Forme gialle (reel)
Gruppo = fascia in basso + elemento grande ruotato, #ffd957, senza bordo. Forma 1 "a punte": fascia path `M0 0H64V64H0z` 1671.67×391.12 top 1808.13 left −269.23; quadrato 1354.79×1354.79 top 1064.06 left −141.32 rot 28.68° (variante reel_tematici: 22.17°, fascia/gruppo −6.51°, gruppo top 892.6). Forma 2 "badge ondulato" 24 punte (path completo nel file, cornerRounding 76) 1354.79×1281.06 top 935.93 left −141.32 rot 13.14°, fascia top 1680. Altre (stella, triangolo, onda, ottagono): leggere la copertina in sola lettura e copiare i parametri. "Non si inventa".

## 4. PROTOCOLLI CANVA MCP (documentati dal team)

### Equivalenze nomi tool
start-editing-transaction = `read-design` con `open_transaction:true`; perform-editing-operations = `edit-design` `finalize:"keep_open"`; commit = `edit-design` `finalize:"commit"` (senza operazioni); cancel = `finalize:"cancel"`; get-design-content/thumbnail = `read-design` con `fields`.

### Risolvere riferimenti
`canva.link/...` → `resolve-shortlink` (funziona anche per cartelle: `/folder/<ID>`); URL → ID dopo `/design/`; ID che inizia con D usare diretto senza cercare; senza riferimento chiedere. Se account senza accesso, `read-design` accetta l'URL completo di condivisione (a volte sola lettura).

### Transazione
1. `read-design` open_transaction true, fields thumbnails + design_content; salva transaction_id, locator_id, isEditable, tipo pagina. 2. operazioni raggruppate in un'unica `edit-design` keep_open con page_index. 3. dopo ogni chiamata confronta miniatura+documento. 4. commit senza operazioni (transazione poi invalida). 5. sola lettura → sempre `cancel`. "Non dire mai che è salvato prima del commit riuscito"; transazione aperta senza commit = bozza persa, dirlo all'utente. Gli ID elementi cambiano a ogni copia: riconoscere per tipo, testo, posizione, mai per ID.

### Operazioni possibili
replace_text, find_and_replace_text, format_text (dim, peso normal/bold, stile, colore, allineamento, interlinea, sottolineato, barrato, link, elenchi; vale per tutta la casella); update_fill, insert_fill (aggiunge in cima), crop_media, flip_media; position_element, resize_element (testi: solo larghezza), rotate_element, update_opacity, layer_element (solo front/back), group/ungroup; insert_shape (path SVG M/L/H/V/C/S/A/Z), replace_shape, recolor_element, update_stroke_properties; add_page, reorder_page; update_title; note relatore; campi autofill.
### NON possibili
scegliere il font (solo dim/peso/stile; `add_text` = font predefinito); effetto riempimento sotto testo (etichette gialle) e ombre testo; ridimensionare pagina esistente; cancellare design (solo spostare; cestino manuale); cercare foto stock/elementi Canva; duplicare caselle di testo (YT: "Le caselle non si duplicano").

### Pitfalls e workaround
- Font: partire SEMPRE da caselle già formattate; duplicare una slide del template con `merge-designs` (`modify_existing_design`, `insert_pages`) poi cambiare testo/dim/posizione. "Mai `add_text` per i titoli".
- Dopo `resize_element` su immagine o dopo `update_fill`: il riquadro interno non si adatta → chiamare `crop_media` con nuova larghezza/altezza; proporzioni da `get-assets` (metadata width/height).
- Ordine livelli: solo front/back; portare in primo piano uno alla volta dal più basso al più alto. `insert_fill` mette in cima.
- `merge-designs`: UNA sola operazione per chiamata; per unire molti design: crea con la prima `insert_pages`, poi `modify_existing_design` una alla volta. `delete_pages` definitivo → confermare.
- Cambio formato: non si ridimensiona la pagina; si ricostruisce su una slide del template o `resize-design` (crea nuovo design, originale intatto).
- Design con troppe pagine (119): errore "Editing a design with N pages is not supported" → `copy-design` con `page_numbers` e lavorare sulla copia.
- "Not allowed to access/edit": asset/design di colleghi; usare copia nel proprio account o ricaricare l'immagine; `get-assets` può rispondere "permission denied" ma si possono lasciare dove sono; per riusarli copiare la pagina che li contiene.
- Testo a due colori nella stessa casella: `replace_text` rende tutto di un colore → usare `find_and_replace_text` pezzo per pezzo (es. "Una visione per " → "Il futuro di ", "vicenza" → "Padova"); se già rovinato: cancel e rifare.
- Sfondo pagina come `background.media` (non elemento): `insert_fill` 1280×720 top0 left0 + `layer_element` back (il vecchio resta sotto coperto).
- Pagine `type:"responsive"`: solo update_title, replace_text, update_fill, delete_element, find_and_replace_text.
- Gruppi: separare con `ungroup_elements` prima di usare caselle di un gruppo.
- Spaziatura tra lettere non modificabile via API: scegliere caselle con la stessa spaziatura o segnalare.
- `create-design` (generazione): quando appare il widget non interrogare il job; aspettare e poi `list-folder-items` della cartella principale ordinando per data di creazione; è il modo per ottenere foto di persone/sfondi se l'utente non ne fornisce.
- Design di servizio (tele vuote, copie di prova) non cancellabili: segnalarli all'utente per il cestino.
- Colori/font leggibili solo con lettura in transazione (fontRef, fontWeight, colori, interlinea, rotazioni, path forme); la miniatura resta riferimento visivo.

### Immagini
- Stock: nessuna ricerca nelle foto stock Canva. Alternative: foto già nei design dell'utente, fornite dall'utente, o `create-design` (generato) da cui recuperare immagini. (Nel connettore ci sono ora `generate-image`, `upload-asset-from-url`, ecc. ma non documentati dal team.)
- Upload da PC: `create-upload-url` (valido per UN solo upload, scade presto) → `scripts/canva_file.py carica FILE --url ...` (POST octet-stream) → leggere ID asset `MA...` nella risposta; nuovo URL per ogni file/tentativo; "non caricare mai i file su siti esterni per ottenere un link pubblico".
- Scontorno: `remove-background` con `sourceMedia {"type":"MEDIA","id":"MA…"}`; caricare a piena risoluzione (no --yt); controllare capelli/spalle/microfoni/mani; fotogrammi mossi → usare foto già scontornata (`dati/persone.json`) o chiederla. Persone ricorrenti in `dati/persone.json` (schema: nome, cognome, ruolo, asset_scontornato, pagina_template, note) solo dopo conferma utente.
- `get-assets` per vedere miniature/tag (capire sfondo vs persona).
- Sfondi reel: casella 1080×1920 (o 1440×1920 left −180 per foto 3:4) con `update_fill` + `crop_media`; sfondi scuriti o sfocati; segnalare se troppo chiari/nitidi. Persona segnaposto 860×1311 (left 110, top 915) o 1100.7×1391 (left −12, top 935).
- Export: `export-design` `{"type":"jpg","quality":90,"width":1280,"height":720}` (prima `get-export-formats` se dubbi); se >2 MB quality 80; download con `canva_file.py scarica URL --out ...`.

### Cartelle, naming, destinazione
- Regola fissa: ogni post/copertina creato su richiesta va SEMPRE in `FAHZ-Xyh_6Y`, salvo cartella indicata espressamente. `move-item-to-folder` SUBITO dopo `copy-design`/`create-design`, prima di modificare. Le copie iniziano nella cartella principale: non lasciarcele. Nel messaggio finale dire sempre la cartella.
- Template mai modificati (si lavora su `copy-design`, anche di una sola pagina con `page_numbers`), salvo richiesta esplicita di costruire/correggere il template. Design originali dell'utente non si toccano: lettura con transazione sola lettura + cancel.
- Prima di creare, elencare la cartella template (`list-folder-items`).
- Quando l'utente corregge a mano una slide del template, rileggerla e trattare le correzioni come nuove regole.

## 5. COPYWRITING / STILE

### Reel (stile-copertine-reel.md)
- Titolo = keyword (1–2 parole, MAIUSCOLO, Poppins Black bianca, "il cuore emotivo", la parola che ferma lo scroll: nome, concetto, numero) + frase d'attacco minuscola colloquiale + etichetta/e gialle; domande retoriche frequenti. A capo "dove cambia il senso, in pezzi di 1–4 parole".
- Schemi: A attacco+KEYWORD+etichetta (il più usato); B etichetta+KEYWORD(+coda); C KEYWORD+etichetta; D alternato; E domanda/sospeso (…); F citazione con virgolette gialle “ . Esempi: "bisogna creare / UNIVERSITÀ / [professionalizzanti]", "vietare i / SOCIAL / [ai minori?]", "il settore AUTOMOTIVE [europeo] [sta morendo?]", "lavorare di più NON CONVIENE", "STRADE SICURE [serve davvero?]", "BASTA [ipocrisia]", "VOTO [sedicenni]", "[La Germania] [riforma] [le pensioni] E L'ITALIA?", "“IRAN sospenderei gli aiuti militari a Israele".
- Catalogo 11 slide template DAHaQI4a_b8 (struttura → slide): 1 attacco+KEYWORD+etichetta; 2 attacco lungo+KEYWORD 2 righe+etichetta 2 righe; 3 [etichetta]+KEYWORD enorme+coda; 4 KEYWORD 2 righe+etichetta-domanda; 5 alternato lungo; 6 KEYWORD secca gigante (ZERO [crescita], cortissima, senza forma); 7 [i nuovi]/DAZI/[…] (stella); 8 [La Spagna cresce del 3%]/E NOI?; 9 prefisso+KEYWORD (il RISIKO [delle banche]); 10 mercato/IMMOBILIARE/[…]; 11 KEYWORD+[etichetta]+“citazione” (ottagono). Scelta slide DAL TITOLO, non dal resto.
- Misure: gap interlinea/overlap 20–25% altezza casella (attacco→keyword ≈ −20 px; keyword→etichetta ≈ −60 px); keyword larghe ridotte (POPOLARI 209→180, PAGANO DI PIÙ 138→118, IMMOBILIARE 128→118); riga più alta top ≥ ~340; attacco ≥ ~80 px; accenti su più righe: caselle separate, top n+1 = top n + dimensione×0.8 (210 → +168).
- Slide: se titolo ha meno pezzi, eliminare caselle in eccesso; se più, scegliere altra slide.

### YouTube (stile-copertine-yt.md §5-6)
- 2–6 parole, max 3 righe da 1–3 parole, niente frasi complete soggetto-verbo-complemento; 1 parola chiave gialla (max 2): luogo, numero, nome, concetto (VICENZA, 2027, EUROPEO, L'ISLAM, FIAMME); domande funzionano; nomi serie immutabili; non ripete il titolo del video ma lo completa (proporre i due insieme); parole prese dalla trascrizione; 2–3 proposte con parola gialla indicata. Maiuscolo scritto esplicitamente.
- Nomi: nome bianco, cognome giallo, sempre (una riga o due); ruolo corto sotto ("SEGRETARIO ORA!", "SINDACO DI VICENZA", "GIORNALISTA"), ≥ ~26–40 px (sotto 40 non scrivere cose importanti); mai dedurre identità dal volto; loghi partito solo se indicato nel video/utente.
- Composizione: foto vera a tutta pagina (scurita/sfocata/ombra se chiara), persone scontornate grandi che escono dal bordo, volti mai coperti, titolo in terzo libero (top 80–200 o 430–600), contrasto controllato a 168 px.
- 10 formati catalogo (pag. 2–10 + brand pag.1) con misure e tabella "Come scegliere il formato"; se nessuno corrisponde: pagina con struttura più simile e dirlo; "Non inventare un formato nuovo senza chiederlo".

### analisi-archivio.md (metodo di analisi)
Analisi qualitativa/strutturale, NON metriche di performance: nessun dato di view/like/CTR. Metodo: scorrere le 119 pagine in ordine cronologico (più recente = pag. 2), classificare per tipo in tabella (Tipo | Pagine | Quante, conteggi approssimativi: TV ~30, radio ~8, argomento con ospiti ~30, eventi ~15, Pensieri segretario 6, serie vecchie ~20, annunci ~7, pagine di lavoro 4), descrivere evoluzione stile (recenti ≈ pag. 2–69 uniformi; vecchie 70–119 stili vari), elenco "Cose da migliorare" (7 punti) e ricavo del template. Data analisi: 18 novembre 2026; avvertenza: i numeri di pagina slittano. Può servire come modello per un'analisi dell'archivio dei caroselli, ma attenzione: "Il brand dice una cosa, le copertine un'altra".

## 6. CAROSELLI — cosa esiste
- Solo menzioni nominali: ora-canva.description ("creare post, caroselli e soprattutto copertine dei reel") e post.description ("post e caroselli social"). Nessuna regola specifica: niente formato, numero slide, struttura cover/slide/CTA, niente template carosello nel catalogo, nessun ID cartella/template carosello, nessuna regola di copy.
- Elementi riusabili per un carosello:
  - Cartelle template/post prodotti, regola copia-su-template + move subito.
  - Sistema visivo (Poppins Black + Spline Sans, #ffd957, etichette gialle −0,5°, forme gialle, ombre, logo).
  - Feed verticale IG 1080×1350 (4:5) dalla tabella resize; 1080×1080 quadrato; 1080×1920 solo per reel/story.
  - Il connettore consente `add_page`, `reorder_page`, `merge-designs` (insert_pages, una operazione per chiamata), `copy-design` con `page_numbers`, `resize-design`, `bulk-create/autofill` (una riga=un design; richiede Enterprise) → i caroselli si costruiscono con pagine multiple del template, duplicando slide con merge-designs.
  - Limite: design con troppe pagine non si apre in modifica (YT: 119 pag. rifiutato; i caroselli sono tipicamente ≤10 slide, OK).
  - Logo reel in posizione fissa 1576.46/428.08: non valido per 1080×1350, serve una posizione definita per il carosello.
  - Export: `export-design` per pagine (jpg/png); per Instagram in locale `canva_file.py scarica`.
  - Template-slide-by-title: la logica "scegli la slide dal titolo/struttura" si può replicare con catalogo slide (copertina, contenuto, CTA).
- Lacune da decidere nella nuova skill: ID template carosello, dimensioni (1080×1350 probabile), margini/zona sicura, posizione logo, numero slide, hook sulla prima slide, CTA finale, numerazione/swipe, caption, destinazione cartella (default `FAHZ-Xyh_6Y`), titolo del design.

## 7. REGOLE VINCOLANTI (citazioni verbatim)

### ora-canva/SKILL.md
- "**Destinazione dei post: regola fissa.** Ogni post o copertina creato su richiesta dell'utente finisce **sempre** nella cartella post prodotti (`FAHZ-Xyh_6Y`), **a meno che l'utente non indichi espressamente un'altra cartella**."
- "Fai lo spostamento con `move-item-to-folder` subito dopo la creazione, prima di modificarlo"
- "Nel messaggio finale scrivi sempre in quale cartella si trova."
- "Se non c'è un template adatto, chiedi all'utente invece di inventarne uno."
- "I template non si modificano mai direttamente quando si produce un post: si lavora sempre su una **copia** (`copy-design`)."
- "I design originali dell'utente non si toccano: per leggerli usa transazioni in sola lettura e chiudile con `cancel`."
- "Va **sempre** in questo punto esatto." (logo)
- "**Mai due caselle con riempimento impilate una sull'altra**"
- "Nessun testo deve arrivare ai bordi: lascia almeno **~80 px per lato**"
- "Mai `add_text` per i titoli."
- "Non dichiarare mai salvato qualcosa prima che il commit sia andato a buon fine."
- "Se una transazione resta aperta senza commit, dillo all'utente: le bozze non salvate si perdono."
- "Leggilo **prima** di creare o modificare qualsiasi copertina."
- "Quando l'utente corregge a mano una slide del template, rileggila e tratta le sue correzioni come regole nuove."
- "Mai due etichette..." (stile-reel) "Mai due etichette gialle impilate in caselle separate: il riempimento della casella sopra copre quella sotto."
- "Interlinea: sempre meno di quanto sembri giusto."
- "Mai creare titoli con `add_text`: il font sarebbe quello predefinito. Si parte sempre da caselle esistenti già formattate."
- "Le bande 0–240 e 1680–1920 restano vuote di contenuti."
- "Forma gialla. Non si inventa: si copia da quelle già usate."
- "Il logo ... Non si sposta e non si ridimensiona mai."
- "Frase d'attacco ... mai sotto ~80: diventa illeggibile"; "(mai sotto un'ombra scura)".
- "Non rimpicciolire il titolo per farlo stare." (YT §3.6)

### copertine-youtube-ora
- "Non dedurre mai chi è una persona dal volto." (ripetuto in SKILL §3, stile §6, persone.json)
- "Se un nome serve e non lo trovi, chiedilo."
- "**chiedi prima di installare**: installare programmi sul suo computer è una sua decisione."
- Librerie: "mai con `--break-system-packages`."
- "Il template `DAHbSIM3c6Y` non si modifica mai per fare una copertina: si copia la pagina."
- "Non inventare un formato nuovo senza chiederlo."
- "Usa un indirizzo nuovo per ogni file e per ogni nuovo tentativo." / "non riusare mai quello vecchio." / "Non caricare mai i file su siti esterni per ottenere un link pubblico."
- "Nome bianco e cognome giallo, sempre."
- "Uno solo per copertina" (logo); "Non uscire dai margini e non entrare nella zona durata."
- "Non dire mai che una copertina è salvata prima che il commit sia andato a buon fine."
- "Se sull'archivio: è troppo grande per essere aperto in modifica", "solo da consultare".
- Template non rinominare/cancellare (README): "**Non rinominarlo e non cancellarlo**: la skill lo trova tramite il suo ID."

### flussi-canva.md
- "Non modificare mai nulla." (feedback, sola lettura)
- "Se il brand kit non espone colori e font, non inventarli"
- Canva CLI: "Non leggere né copiare mai il token."; "Non tirare a indovinare i comandi"; "Prima delle operazioni che modificano qualcosa, usa `--dry-run`."; installazione solo se l'utente approva.
- Commenti: "chiedi **una sola** approvazione"; poi "senza chiedere di nuovo".
- Resize: "Elimina i formati doppi, mostra in anticipo quali formati creerai, esegui senza chiedere conferme intermedie"
- Bulk: "Un `autofill-design` per riga, **in sequenza**... Se una riga fallisce, continua con le altre." ">50 righe avvisa"; richiede Enterprise.
- Feedback: "ogni punto con gravità **High/Med/Low** e una correzione concreta"; per le copertine ORA "aggiungi sempre la checklist di `stile-copertine-reel.md`".

### post/SKILL.md
- "I template non si modificano mai direttamente: si lavora sempre su una copia."
- "Ogni post creato partendo da un template va spostato in questa cartella."
- "Se la cartella dei template è vuota o non contiene un template adatto, chiedi all'utente quale usare invece di inventarne uno."
- "Le regole vengono aggiunte un po' alla volta." / "(in costruzione)" — filosofia: skill che cresce per regole incrementali.

## 8. Raccomandazioni per la nuova skill "ORA! Caroselli Canva"
- Cartella: `ora-caroselli-canva/` (kebab-case italiano) con SKILL.md + `references/` (es. `stile-caroselli.md`, `canva-protocollo-caroselli.md` o rimando a `ora-canva/references/canva-api-protocollo.md`) + eventualmente `dati/`.
- Frontmatter: `name: "ora-caroselli-canva"` (o simile), `description` italiano lungo con specifiche tecniche, elenco flussi e "Usala SEMPRE quando l'utente chiede un carosello, slide per Instagram/LinkedIn, ... anche se non nomina ORA o Canva"; disambiguare da ora-canva (reel) e copertine-youtube-ora; considerare di aggiornare ora-canva/post per rimandare alla nuova skill.
- SKILL.md: H1, intro che cita i references, "## 1. Dove stanno le cose" (tabella ID: cartella template `FAHZ-UWrjSk`, post prodotti `FAHZ-Xyh_6Y`, ID template carosello da definire), flusso a passi numerati con checkpoint (proposta struttura slide + testi → approvazione → creazione → anteprima → commit), regole di comportamento, errori frequenti, checklist finale con `- [ ]`.
- Riutilizzare i protocolli Canva già documentati (non riscriverli): transazioni, no add_text, crop_media dopo update_fill, merge-designs una operazione per chiamata, move subito, template mai modificati, messaggio finale con cartella e copie di prova da cestinare.
