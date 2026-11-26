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

Unica foto di template ammessa: la folla della slide di chiusura (bonus p.6), regola fissa decisa dal team.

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
   - Dagli ambienti cloud con rete limitata le banche non si raggiungono con `curl`, ma la ricerca web (WebSearch) funziona e l'import lo fa Canva.
5. Per ogni slide tieni **2–3 candidate**: se la prima rende male in slide, passi alla seconda.

Se dopo 3 ricerche il concept non dà risultati buoni, **cambia concept** (più semplice o più generico ma sempre pertinente) prima di passare all'AI.

## 4. Come scegliere

Una foto va bene se:
- **rappresenta il concept**, non solo il tema generale (una lente su banconote per "quanto rende davvero", non una generica foto di soldi);
- ha **spazio per il testo**: zone scure, cielo, sfondo sfocato o uniforme dove andranno titolo e corpo;
- è **verticale o ritagliabile in 3:4** senza perdere il soggetto (per foto orizzontali: soggetto concentrato in una parte);
- è **almeno 2000 px** sul lato lungo, nitida, senza filigrane;
- **non contiene loghi o marchi** riconoscibili, testi leggibili in altre lingue, simboli di partito;
- **non ritrae politici o persone riconoscibili** in un contesto che le faccia sembrare sostenitrici di ORA!: preferisci persone di spalle, mani, figure lontane, silhouette;
- è **coerente** con le altre del carosello: realistica, editoriale, toni scuri o caldi; niente illustrazioni vettoriali o foto patinate da pubblicità.

Per la **copertina** scegli l'immagine più forte e più semplice: un soggetto, sfondo pulito.

## 5. Da URL a slide

1. `upload-asset-from-url(url, name)` con l'URL diretto e un nome tipo `ORA carosello <tema> – slide N – <concept>`. A scaricare è Canva, quindi funziona anche negli ambienti cloud con rete limitata. La risposta dà `asset.id` e le dimensioni.
2. Se l'import fallisce (URL non diretto, pagina HTML, immagine troppo grande), riprova con un'altra variante dell'URL (dimensione `w=` più piccola) o passa alla candidata successiva.
3. Metti l'immagine nella cornice di sfondo con `update_fill` e `crop_media` (protocollo §6). Nelle pagine con la stessa foto in più cornici sovrapposte (OGM p.1, p.2, ddl p.2), metti la nuova immagine in tutte le cornici con lo stesso ritaglio, oppure elimina le cornici in primo piano.
4. **Leggibilità**: se la foto è chiara dietro il testo, scuriscila. Le pagine con sfumature scure le hanno già; dove mancano, abbassa l'opacità della foto (`update_opacity` 0.45–0.6) su fondo pagina scuro, oppure scegli un ritaglio con la zona scura sotto il testo.
5. **Guarda la miniatura**: soggetto visibile, testo leggibile, niente volti o oggetti tagliati male sotto il testo o il logo. Se non rende, prova la candidata successiva.
6. Nelle **note del relatore** della slide aggiungi la fonte: `Foto: <banca> – <autore> – <URL pagina>`, più la licenza se è Wikimedia o Commissione europea.

## 6. Cosa non fare

- Non riusare foto dei template, dei caroselli di riferimento o delle copie di servizio (eccezione: folla della chiusura).
- Non scaricare le immagini in locale per poi ricaricarle su siti esterni.
- Non usare foto di cui non conosci la licenza.
- Non lasciare slide con la foto del template "in attesa": se non trovi niente, usa lo stock scelto dall'utente o l'AI, e dillo.

---

## Checklist finale

- [ ] Ogni slide con immagine ha una foto scelta sul suo concept (o dell'utente).
- [ ] Solo banche ammesse; licenza verificata; fonte nelle note del relatore.
- [ ] Nessuna foto di template residua (salvo la folla della chiusura).
- [ ] Testo leggibile su ogni slide (miniatura controllata).
- [ ] Nessun logo, marchio, politico o persona riconoscibile in contesto ambiguo.
