# Ricerca di immagini sul web

Indice: 1. Quando si usa · 2. Banche immagini ammesse · 3. Come cercare · 4. Come scegliere · 5. Da URL a slide · 6. Cosa non fare · Checklist finale

Se l'utente non fornisce immagini, **le trovi tu**: un carosello non si consegna mai con le foto dei template o dei caroselli di riferimento, né con slide "in attesa". Questo file spiega dove cercare, come scegliere e come portare l'immagine in Canva senza scaricarla in locale.

---

## 1. Quando si usa

Gerarchia dei visual (vale per ogni slide):
1. **Immagini dell'utente.**
2. **Ricerca sul web** nelle banche qui sotto. È il **livello predefinito** quando l'utente non ha dato immagini: la fai tu, senza chiedere.
3. **Stock Canva scelto dall'utente** nell'editor: solo se l'utente lo preferisce o se per una slide il web non ha dato niente di adatto.
4. **`generate-image` di Canva**: ultima risorsa (qualità bassa, consuma crediti).

Nessuna foto di template è ammessa, nemmeno nella slide di chiusura.

Si cercano sul web anche gli **sfondi neutri** delle slide di approfondimento: texture e astratti scuri della famiglia visiva del carosello (es. le famiglie usate nei caroselli pubblicati: **nero + oro** — *black gold texture*, *black concrete texture*, *gold brush strokes black*, *black folded paper* — oppure **gradiente con grana** — *grainy gradient dark amber teal*, *noise gradient texture* —; e ancora *black crumpled paper texture*, *dark concrete texture*, *black and white blurred banknotes macro*, *dark fabric texture*). Per due slide neutre consecutive scegli immagini della stessa serie (stesso autore o stessa ricerca) o la stessa immagine con ritagli diversi.

**Stock Canva in automatico: non disponibile** (verificato il 26/11/2026). Il connettore non ha la ricerca nello stock, e `create-design` **non** usa lo stock: genera immagini con l'AI (bassa risoluzione, ~564×1123, non a tutta pagina), consuma crediti AI come `generate-image` e, a crediti esauriti, risponde `quota_cooldown`. Non usarlo come scorciatoia per lo stock. Lo stock Canva resta solo quello scelto a mano dall'utente nell'editor (livello 3).

## 2. Banche immagini ammesse

| Banca | Per cosa | Licenza | URL diretto dell'immagine |
|---|---|---|---|
| **Unsplash** (unsplash.com) | prima scelta: foto editoriali di qualità, oggetti, città, metafore, persone generiche | Unsplash License: uso gratuito anche commerciale, attribuzione non obbligatoria | `https://images.unsplash.com/photo-<id>?w=2160&q=85&fm=jpg` (l'indirizzo `images.unsplash.com/...` si trova nel codice della pagina della foto) |
| **Pexels** (pexels.com) | seconda scelta: stesso tipo di contenuti, buona varietà di persone e lavoro | Pexels License: uso gratuito anche commerciale, attribuzione non obbligatoria | `https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&cs=tinysrgb&w=2160` |
| **Wikimedia Commons** (commons.wikimedia.org) | luoghi e istituzioni reali: Parlamento, Palazzo Chigi, Bruxelles, monumenti, mappe | **varia per file**: usa solo *Public domain* o *CC0*; CC BY / CC BY-SA solo con attribuzione nelle note della slide e segnalandolo all'utente | `https://upload.wikimedia.org/wikipedia/commons/...` (link "Original file") |
| **Servizio audiovisivo della Commissione europea** (audiovisual.ec.europa.eu) | temi UE: istituzioni, bandiere, edifici | uso libero per informazione con credito "© European Union" nelle note | link di download della foto |

Non usare: Pixabay (qualità troppo variabile), Google Immagini, foto di giornali o agenzie (Ansa, Getty, Reuters…), social network, siti di altri partiti. Se una foto è fuori da queste banche, non usarla.

## 3. Come cercare

1. Parti dal **concept visivo** della slide (`copertine-e-visual.md` §5): un oggetto, una metafora, un gioco di parole, una scena.
2. Cerca **in inglese**: le banche rispondono molto meglio. Prova 2–3 varianti del concept, dalla più letterale alla più evocativa (es. "bucket under leaking ceiling" → "water leak ceiling drops" → "bucket dripping water dark").
3. Strumenti: ricerca web mirata alla banca (es. `site:unsplash.com bucket leaking ceiling`, `site:pexels.com coins frozen ice`), oppure le pagine di ricerca della banca (`unsplash.com/s/photos/<parole-con-trattini>`, `pexels.com/search/<parole>/`).
4. Apri la pagina della foto candidata e ricava l'**URL diretto** dell'immagine (§2), l'autore e la licenza.
   Verificato (26/11/2026):
   - **Pexels**: l'ID numerico è già nell'indirizzo della pagina (`pexels.com/photo/<descrizione>-<ID>/`), quindi l'URL diretto si costruisce **senza aprire la pagina**: `https://images.pexels.com/photos/<ID>/pexels-photo-<ID>.jpeg?auto=compress&cs=tinysrgb&w=2160`. Import riuscito.
   - **Unsplash**: il link `unsplash.com/photos/<id>/download` **non funziona** (Canva non segue i reindirizzamenti: "fetch_failed"). Serve l'indirizzo `https://images.unsplash.com/photo-<numero>-<codice>`, che si trova solo aprendo la pagina della foto (WebFetch). Se la pagina non si apre, usa Pexels.
   - Dagli ambienti cloud con rete limitata le banche non si raggiungono né con `curl` né con WebFetch (ENOTFOUND): funziona solo la ricerca web (WebSearch), che dà titoli e indirizzi delle pagine. In quel caso usa **Pexels** (URL costruito dall'ID) e scrivi "autore non verificato" nelle note; Unsplash richiede di aprire la pagina e lì non è utilizzabile.
6. **Mai mettere una foto senza averla vista.** Nei test le foto scelte dal solo titolo della ricerca hanno sbagliato soggetto (auto invece di bici), colore (passaporto a colori in una famiglia b/n) o tono (sedia in un piazzale invece che in spiaggia). Per ogni slide con foto importa **almeno 2 candidate** e guardale prima di sceglierne una.
   **Per vedere le candidate** (la ricerca dà solo titoli): importale con `upload-asset-from-url` e guarda la miniatura di `get-assets`, oppure mettile nella slide dentro la transazione e guarda la miniatura della pagina. Le candidate scartate restano nei caricamenti: elencale all'utente per il cestino.
5. Per ogni slide tieni **2–3 candidate**: se la prima rende male in slide, passi alla seconda.

Se dopo 3 ricerche il concept non dà risultati buoni, **cambia concept** prima di passare all'AI. I concept troppo letterali o composti ("un secchio sotto tante perdite", "un salvadanaio minuscolo davanti a una montagna di bollette") nelle banche gratuite **spesso non esistono**: funzionano meglio **soggetti singoli e semplici su fondo scuro** che portano lo stesso significato (un rubinetto che gocciola, mani tese nel buio, un salvadanaio solo). Pensa già nel piano a un concept "di riserva" più semplice. Esempi dalla prova: *coltellino svizzero* → coltello nero su nero; *banconote euro in bianco e nero* → monete euro su nero. Per le slide piene di testo preferisci soggetti in basso o piccoli: un soggetto al centro (es. cubetti di ghiaccio) finisce sotto il corpo del testo.

## 4. Come scegliere

Prima di cercare, controlla `immagini-verificate.md`: se una foto già provata fa al caso tuo, parti da lì.

**Se dopo 2–3 candidate nessuna rispetta concept e famiglia**, non tenere una foto fuori famiglia: ripiega su uno sfondo neutro della famiglia (nero pieno, texture) e dillo nella consegna. Una slide neutra coerente vale più di una foto sbagliata.

**Copertina**: il soggetto deve essere **grande** (almeno il 40% dell'altezza della pagina) e stare nella zona libera dal testo; niente soggetti piccoli o lontani.

**Foto della CTA**: della famiglia visiva (b/n o scurita), mai la foto a colori della copertina se la famiglia è scura.

Una foto va bene se:
- **rappresenta il concept**, non solo il tema generale (una lente su banconote per "quanto rende davvero", non una generica foto di soldi);
- ha **spazio per il testo**: zone scure, cielo, sfondo sfocato o uniforme dove andranno titolo e corpo;
- è **verticale o ritagliabile in 3:4** senza perdere il soggetto. Attenzione: una foto orizzontale ritagliata in 3:4 **ingrandisce** il soggetto; se il concept vuole un soggetto piccolo in uno spazio grande, cerca foto verticali;
- è **scura o in bianco e nero**: rende meglio delle foto chiare sotto le sfumature blu dei template;
- è **almeno 2000 px** sul lato lungo, nitida, senza filigrane;
- **non contiene loghi, marchi o scritte leggibili**, nemmeno sugli oggetti ("SAVE", "FUTURE" su un salvadanaio), né simboli di partito; per i soldi, **euro e non dollari**;
- **non ritrae politici o persone riconoscibili** in un contesto che le faccia sembrare sostenitrici di ORA!: preferisci persone di spalle, mani, figure lontane, silhouette;
- è **coerente** con le altre del carosello: realistica, editoriale, toni scuri o caldi; niente illustrazioni vettoriali o foto patinate da pubblicità.

Per la **copertina** scegli l'immagine più forte e più semplice: un soggetto, sfondo pulito.

**Istituzioni, leggi, sentenze**: cerca su Wikimedia Commons il **luogo reale** (Palazzo della Consulta, Montecitorio, Palazzo Madama, Palazzo Chigi, Berlaymont della Commissione europea), scurito, invece dei cliché (martelletto, statua della giustizia, colonnati generici: `immagini-verificate.md`, "Da evitare"). È la scelta dei caroselli pubblicati.

**Slide di dati e diagrammi**: niente foto dettagliata dietro; fondo pieno o texture neutra della famiglia (`copertine-e-visual.md` §5).

**Scarta sempre** le immagini con scritte inventate o storpiate (insegne, striscioni, nomi di istituzioni sbagliati: nel pubblicato "Europeismo pragmatico" compare "Euroness Commisle"), comprese quelle generate con l'AI.

**Fondi con grana** (caroselli argomentativi): *grainy gradient dark teal amber texture*, *noise gradient background dark blue*; **mappe** mute da Wikimedia Commons, solo se l'utente fornisce i valori da scriverci sopra.

## 5. Da URL a slide

1. `upload-asset-from-url(url, name)` con l'URL diretto e un nome tipo `ORA carosello <tema> – slide N – <concept>`. A scaricare è Canva, quindi funziona anche negli ambienti cloud con rete limitata. La risposta dà `asset.id` e le dimensioni.
2. Se l'import fallisce (URL non diretto, pagina HTML, immagine troppo grande), riprova con un'altra variante dell'URL (dimensione `w=` più piccola) o passa alla candidata successiva.
3. Metti l'immagine nella cornice di sfondo con `update_fill` e `crop_media` (protocollo §6). Le cornici dei template sono spesso **più grandi della pagina** e spostate: prima di `crop_media` portale a 1080×1440 in 0,0 (`resize_element` + `position_element`). Nelle pagine con la stessa foto in più cornici sovrapposte (OGM p.1, p.2, ddl p.2), metti la nuova immagine in tutte le cornici con lo stesso ritaglio, oppure elimina le cornici in primo piano.
4. **Leggibilità**: se la foto è chiara dietro il testo, scuriscila. Il fondo delle pagine è **bianco**, quindi abbassare l'opacità da sola schiarisce. Procedura verificata: `insert_shape` di un rettangolo nero 1080×1440 (path `M0 0 H100 V100 H0 Z`, viewBox 100×100, `color:#000000`) → `layer_element back` → `update_opacity` della foto 0.65–0.85. Oppure scegli un ritaglio con la zona scura sotto il testo.
   **Pagine bonus p.2–5** (verificato): lo sfocato blu/oro è anche **sfondo della pagina** e non si può né modificare né eliminare. Procedura: (a) riusa il rettangolo ruotato con la stessa immagine, in quest'ordine sullo stesso elemento: `rotate_element` 0 → `resize_element` 1080×1440 → `position_element` 0,0 → `update_fill` → `crop_media`; (b) `delete_element` delle sfumature nere (e del velo nero di OGM p.6): con il rettangolo nero sotto non servono; (c) `insert_shape` del rettangolo nero come ultima operazione della chiamata; (d) nella chiamata successiva `layer_element back` sul rettangolo (il suo `locator_id` arriva solo dalla risposta), poi `update_opacity` della foto.
   **Ritagli**: foto orizzontali 3:2 in 3:4 → `height` 1440, `width` = 1440 × proporzione (es. 2160), `left` negativo per centrare il soggetto; foto verticali 2:3 → `width` 1080, `height` 1620.
   **Opacità usate** nel carosello di prova: 0.7 per oggetti su nero, 0.5–0.55 se il soggetto sta dietro il corpo del testo, 0.9 per le texture.
5. **Guarda la miniatura**: soggetto visibile, testo leggibile, niente volti o oggetti tagliati male sotto il testo o il logo. Se non rende, prova la candidata successiva.
6. Nelle **note del relatore** della slide aggiungi la fonte: `Foto: <banca> – <autore> – <URL pagina>`, più la licenza se è Wikimedia o Commissione europea.

## 6. Cosa non fare

- Non riusare foto dei template, dei caroselli di riferimento o delle copie di servizio .
- Non scaricare le immagini in locale per poi ricaricarle su siti esterni.
- Non usare foto di cui non conosci la licenza.
- Non lasciare slide con la foto del template "in attesa": se non trovi niente, usa lo stock scelto dall'utente o l'AI, e dillo.

---

## Checklist finale

- [ ] Ogni slide con immagine ha una foto scelta sul suo concept (o dell'utente).
- [ ] Solo banche ammesse; licenza verificata; fonte nelle note del relatore.
- [ ] Nessuna foto di template residua, chiusura compresa.
- [ ] Testo leggibile su ogni slide (miniatura controllata).
- [ ] Nessun logo, marchio, politico o persona riconoscibile in contesto ambiguo.
