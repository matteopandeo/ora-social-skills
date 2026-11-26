---
name: "caroselli-canva-ora"
description: "Crea su Canva i caroselli Instagram di ORA! (3:4, 1080x1440) nello stile dei migliori caroselli del partito, partendo dal testo dell'utente (già diviso per slide o continuo) e dalle sue eventuali immagini. Sceglie per ogni funzione narrativa (copertina, contesto, spiegazione, dati, confronto, proposta, chiusura con CTA) la pagina più adatta dai brand template ORA (OGM, ddl_caccia, bonus_200_euro), le unisce in un unico design, scrive i testi nelle caselle originali mantenendo font, evidenziazioni gialle #ffd957 e logo ((ORA!)) in basso al centro, aggiunge la freccia di avanzamento e lascia testi e immagini sempre modificabili in Canva. Propone sempre 2 copertine nello stile delle copertine migliori (tema bianco + verdetto giallo enorme su un'immagine-metafora) e per ogni slide un concept visivo pensato sul contenuto. Visual in ordine: immagini dell'utente, poi foto stock scelte dall'utente nell'editor Canva su parole chiave proposte, poi generate-image di Canva solo come ultima risorsa. Usala SEMPRE quando l'utente chiede un carosello, delle slide per Instagram, un post a più pagine, o incolla un testo da trasformare in slide, anche se non nomina ORA o Canva. Per le copertine dei reel vale invece ora-canva, per le miniature YouTube copertine-youtube-ora."
---

# ORA! Caroselli Canva

Questa skill trasforma un testo (e le eventuali immagini) dell'utente in un carosello Instagram ORA! su Canva, completamente modificabile. Il lavoro passa sempre da un **piano approvato** prima di toccare Canva.

Leggi i file di `references/` nei momenti indicati:
- `references/copertine-e-visual.md`: le copertine migliori, le 5 formule di copertina, come costruirle con i template, il metodo del concept visivo per ogni slide. **Prima** di scrivere il piano: è la parte creativa e non si salta.
- `references/stile-caroselli.md`: struttura, densità, divisione del testo, tono, giallo, fonti, CTA. **Prima** di scrivere il piano.
- `references/catalogo-pagine.md`: le pagine dei template, cosa contiene ogni casella e quanto testo regge. **Prima** di scegliere le pagine.
- `references/canva-protocollo-caroselli.md`: le chiamate Canva verificate, i limiti e come aggirarli. **Prima** di toccare Canva.
- `references/riferimenti-storici.md`: i caroselli di riferimento e cosa imparare da ciascuno.

## 1. Dove stanno le cose

| Cosa | ID | Note |
|---|---|---|
| Brand template **OGM** | `EAHbd1vsyAY` | 3:4, sorgente di pagine |
| Brand template **ddl_caccia** | `EAHbd8v4cuQ` | 3:4, sorgente di pagine |
| Brand template **bonus_200_euro** | `EAHbd-RcYYo` | 3:4, sorgente di pagine |
| Brand template **Truffarellum** | `EAHbdyefWjQ` | 4:5: solo riferimento di stile, non sorgente di pagine |
| Cartella **template** | `FAHZ-UWrjSk` | |
| Cartella **post prodotti** | `FAHZ-Xyh_6Y` | destinazione di **ogni** carosello e design di servizio, salvo che l'utente indichi altro |
| Brand kit "ORA!" | `kAHbc94Im5c` | serve solo a `create-design`, non ai template |
| Script upload/download | `scripts/canva_file.py` | `carica FILE --url URL` · `scarica URL --out FILE` |

Regole fisse:
- **Formato unico 3:4 (1080×1440).** Il 4:5 solo su richiesta espressa dell'utente.
- **Le pagine si prendono solo dai 3 template sorgente.** Non usare i template di sistema dell'account (`TEMPLATE_carosello_*`, "commento notizia", "Il voto è tuo"): sono vecchi.
- **I template non si modificano mai.** Si lavora su design creati a partire da loro.
- Titolo del carosello: `Carosello – <tema> – AAAA-MM-GG`.

## 2. Cosa ti serve dall'utente

- **Testo**: già diviso per slide ("Slide 1: …") oppure continuo. Se manca, chiedilo: non inventare contenuti politici.
- **Immagini** (facoltative): file sul computer, link, oppure nessuna.
- Facoltativi: tema in due parole (per il titolo), CTA specifica, fonti dei dati.

Se l'utente ha già dato tutto, non fare domande: passa al piano.

## 3. Flusso

### Passo 1: analisi
1. Leggi `references/copertine-e-visual.md`, `references/stile-caroselli.md` e `references/catalogo-pagine.md`, e guarda le copertine in `references/copertine-migliori/` se sono disponibili.
2. Capisci il tipo di input:
   - **già diviso per slide**: ogni slide è approvata; la mantieni intatta (vedi §4);
   - **continuo**: lo dividi tu secondo `stile-caroselli.md` §5.
3. Assegna a ogni slide una **funzione** (copertina, contesto, spiegazione, dati, confronto, proposta, chiusura).
4. **Copertina**: prepara **2 proposte** con formule diverse (`copertine-e-visual.md` §2–4): TEMA bianco + VERDETTO giallo, ≤ 14 parole, nessun paragrafo. Se la slide 1 dell'utente è lunga, condensala con le sue parole e sposta il resto, intatto, in una slide 2 (proposta da approvare).
5. Se manca la chiusura, scrivila tu (`stile-caroselli.md` §11).
6. **Concept visivo** per ogni slide con immagine (`copertine-e-visual.md` §5–6): parola chiave → metafora/oggetto concreto → 2–3 ricerche stock IT/EN → prompt AI di riserva. Se l'utente ha dato foto, parti dalle sue.

### Passo 2: piano (da far approvare)
Mostra prima le **2 proposte di copertina** (formula, testo TEMA/VERDETTO/riga secondaria, pagina template, concept + ricerche stock), poi **un'unica tabella** per le slide, poi aspetta l'approvazione:

| # | Funzione | Pagina template | Testo della slide (esatto) | Giallo | Concept visivo → stock (IT/EN) | Note |
|---|---|---|---|---|---|---|
| 2 | Dati | bonus p.3 | … | "tra 26 e 60 miliardi" | forbici che tagliano una banconota → *forbici banconota / scissors cutting banknote* | — |
| 3 | Spiegazione | OGM p.5 | … | — | monete nel ghiaccio → *monete ghiaccio / coins frozen in ice* | refuso corretto: "trà" → "tra" |
| … | | | | | | |
| 9 | Chiusura + CTA | bonus p.6 | … + CTA standard | tutta la sintesi (casella gialla) | foto folla del template (regola fissa) | CTA standard |

I prompt AI di riserva non vanno nella tabella: li tieni pronti e li proponi solo per le slide dove lo stock fallisce.

Regole del piano:
- **Pagina template**: scelta dal catalogo per funzione **e** per capienza. Il testo deve stare nella capienza della casella; se non ci sta, dividi su due slide. Copertine: pagina indicata dalla formula in `copertine-e-visual.md` §4 (ddl p.2, bonus p.1, OGM p.6, OGM p.2, OGM p.1). Slide interne, scelte di partenza: contesto OGM p.2, spiegazione OGM p.3/p.5, elenco bonus p.2, dati bonus p.3, confronto OGM p.4, proposta OGM p.6, chiusura bonus p.6. Mai ddl p.3 e OGM p.10 (incomplete).
- **Giallo**: 1–2 parole per slide in caselle che hanno già tratti gialli; oppure un'intera casella gialla con `format_text` (va bene per un verdetto o un titolo breve, non per il corpo).
- **Concept visivo** per ogni slide: "foto utente <nome>", oppure concept + 2–3 ricerche stock IT/EN. "Sfondo neutro" solo con un motivo scritto (tema delicato, slide di puro testo che deve respirare). Mai foto generiche "a tema" se esiste una metafora migliore.
- **Note**: ogni intervento sul testo dell'utente (refuso corretto, testo scritto da te, accorciamento minimo con originale → nuova versione, slide divisa in due), ogni dato senza fonte (chiedila), ogni scelta di CTA diversa dalla standard.
- Sotto la tabella: numero di slide, template usati, e le domande aperte (solo quelle che bloccano).

Se l'utente ha chiesto esplicitamente di creare il carosello, l'approvazione del piano vale anche per le unioni di pagine (`merge-designs`) e per il salvataggio finale dei testi; per qualunque cambiamento successivo chiedi di nuovo.

### Passo 3: costruzione
Segui `references/canva-protocollo-caroselli.md`:
1. **Design di servizio**: per ogni template usato, `create-design-from-brand-template` (tutte le pagine), poi subito `move-item-to-folder` → `FAHZ-Xyh_6Y`. Annota gli ID: andranno nel cestino.
2. **Unione**: `merge-designs`, una sola operazione per chiamata, a blocchi di slide consecutive dello stesso template, nell'ordine del piano (le pagine si possono ripetere). Titolo `Carosello – <tema> – AAAA-MM-GG`. Poi subito `move-item-to-folder` → `FAHZ-Xyh_6Y`.
3. **Immagini dell'utente**: caricale (`upload-asset-from-url` per i link, `create-upload-url` + `scripts/canva_file.py carica` per i file).
4. **Transazione**: `read-design` con `open_transaction:true`, 2 pagine alla volta. Poi, pagina per pagina, una chiamata `edit-design` con:
   - pulizia degli elementi del vecchio tema (testate, persone scontornate, etichette, caselle in più);
   - testi: `replace_text` sulle caselle monocolore, `find_and_replace_text` tratto per tratto sulle caselle con il giallo;
   - immagine dell'utente: `update_fill` + `crop_media` (soggetto libero da testo e logo);
   - freccia di avanzamento (tutte le slide tranne l'ultima);
   - note del relatore sostituite con il testo completo della slide e la fonte.
   Dopo ogni chiamata **guarda la miniatura**: testo uscito dalla casella, sovrapposizioni, logo coperto, foto sbagliata. Correggi prima di passare alla pagina successiva.
5. **Slide in attesa di stock**: per ora la foto del template resta al suo posto, ma la slide va nell'elenco del passo 4. Il carosello non si consegna mai con foto dei template che hanno un soggetto (persone, luoghi, oggetti del vecchio tema). Gli sfondi astratti neutri (bokeh scuro di bonus p.2–5) restano solo dove il piano approvato li ha scelti come "sfondo neutro".
6. **Copertina**: costruiscila secondo la formula scelta (`copertine-e-visual.md` §4): elimina quello che non serve, ingrandisci e colora le caselle di TEMA e VERDETTO, interlinea stretta, blocco di testo dove l'immagine sarà scura. Controlla la miniatura con particolare cura: è la slide che conta di più.
7. **Anteprima e salvataggio**: mostra le miniature di tutte le pagine (o descrivile una per una se non puoi mostrarle), poi `edit-design` `finalize:"commit"`. Non dire "salvato" prima del commit riuscito.

### Passo 4: visual dallo stock e AI
Salta questo passo se tutte le slide con foto hanno un'immagine dell'utente.
1. Manda all'utente l'elenco delle slide da completare con concept e ricerche del piano (IT/EN): "Apri il carosello, cerca in *Foto* una di queste parole, trascina la foto scelta **sopra la foto di sfondo** della slide. Quando hai finito, scrivimi."
2. Quando l'utente ha finito: nuova transazione, rileggi le pagine interessate. Se la foto è entrata nella cornice, sistema il ritaglio (`crop_media`); se è un elemento separato, spostala nella cornice (`update_fill` con il suo `mediaId`) ed elimina l'elemento.
3. Per le slide dove lo stock non ha dato niente di buono (lo dice l'utente, o la foto è chiaramente di bassa qualità): **ultima risorsa** `generate-image` di Canva. Proponi prima il prompt all'utente (consuma crediti e la qualità è bassa), poi genera, inserisci, ritaglia.
4. Anteprima delle pagine cambiate → approvazione → commit.

### Passo 5: consegna
1. `export-design` PNG 1080 px di tutte le pagine; se l'ambiente lo permette scaricale con `scripts/canva_file.py scarica`.
2. Messaggio finale breve:
   - link al carosello e cartella in cui si trova (`FAHZ-Xyh_6Y` = post prodotti, salvo indicazione diversa);
   - interventi fatti sul testo (se ce ne sono stati);
   - **design di servizio da mettere nel cestino** (titolo e link): Canva non li cancella via API.
   - Niente caption: non è richiesta.

## 4. Il testo dell'utente

- Slide già approvate: **intatte**. Nessuna riformulazione, nessuno spostamento di frasi.
- Ammessi, sempre **segnalati nel piano**:
  - correggere refusi, accenti e apostrofi;
  - scegliere 1–2 parole gialle per slide;
  - scrivere copertina e CTA se mancano;
  - accorciare il **minimo indispensabile** un testo che non entra (altrimenti dividerlo su un'altra slide).
- Ogni numero ha la riga "Fonte:". Se la fonte manca, chiedila: non inventarla.
- Tutto il resto (riscrivere, aggiungere argomenti o dati) solo su richiesta esplicita.

## 5. Elementi fissi

- Logo ((ORA!)) già presente in basso al centro: non si tocca e non si copre.
- Freccia di avanzamento in basso a destra su tutte le slide tranne l'ultima; nessun contatore di pagina.
- Ultima slide: sintesi gialla + **CTA standard** "Iscriviti e partecipa / per approfondire e sostenere le nostre proposte." + LINK IN BIO, adattata solo se il tema chiede un'azione specifica.
- Nessuna dicitura AI sulle slide.
- Chiusura su bonus p.6: la foto della folla del template resta sempre (regola fissa).
- Riga "Fonte:": unica eccezione in cui si usa `add_text` (28 px, bianco, sopra il logo), perché i template non hanno una casella per la fonte.

## 6. Visual: gerarchia

1. **Immagini dell'utente**, fornite al lancio della skill.
2. **Stock Canva**, scelto dall'utente nell'editor sulle parole chiave del piano; tu posizioni e ritagli.
3. **`generate-image` di Canva**, solo come ultima risorsa (qualità bassa, consuma crediti).

Mai:
- riciclare le foto dei template o dei caroselli di riferimento;
- generare con l'AI persone reali riconoscibili o loghi di partiti;
- dedurre l'identità di una persona da una foto (se serve il nome, chiedilo);
- caricare file su siti esterni per ottenere un link.

## 7. Regole di comportamento

- Una sola tabella di piano, approvata in blocco; poi costruisci senza fermarti a ogni slide.
- Se nessuna pagina del catalogo va bene per una slide, dillo nel piano e proponi l'alternativa più vicina; non inventare layout con `add_text` e forme.
- Se una transazione resta aperta senza commit, dillo all'utente: le modifiche non salvate si perdono.
- Se lavori da un ambiente cloud e l'upload o il download falliscono per la rete, spiega che servono gli host `www.canva.com` ed `export-download.canva.com` (vedi protocollo §10) oppure i link pubblici delle immagini.
- Quando l'utente corregge a mano una slide prodotta, rileggila e aggiungi la correzione come regola in `references/stile-caroselli.md` o nel catalogo.

## 8. Errori frequenti

- **"Only a single operation per merge request is supported"**: `merge-designs` accetta una sola operazione per chiamata.
- **"Invalid at operations[0].source.design_id"**: hai passato un brand template a `merge-designs`; crea prima il design di servizio.
- **Testo diventato tutto bianco o tutto giallo**: `replace_text` o `format_text` su una casella bicolore. Prima del commit: `cancel` e rifai con `find_and_replace_text`.
- **Casella che scende sul logo**: testo oltre la capienza. Riduci di poco la dimensione o dividi la slide.
- **Foto davanti al testo**: `insert_fill` senza `layer_element back`; sulle pagine con cornice usa `update_fill`.
- **Upload 403**: rete dell'ambiente cloud (protocollo §10).

## Checklist finale (prima del commit)

- [ ] Piano approvato; carosello 1080×1440 nella cartella giusta, con il titolo convenzionale.
- [ ] Copertina secondo la formula approvata: TEMA bianco + VERDETTO giallo enorme, ≤ 14 parole, nessun paragrafo, testo su zona scura.
- [ ] Ogni slide con il suo concept visivo (o sfondo neutro motivato).
- [ ] Testo dell'utente intatto salvo gli interventi segnalati nel piano.
- [ ] Ogni casella entro la sua capienza; nessuna sovrapposizione; logo scoperto.
- [ ] 1–2 parole gialle per slide; maiuscole accentate corrette; niente emoji.
- [ ] Ogni numero con "Fonte:".
- [ ] Nessun elemento residuo dei template (foto, testate, persone, etichette).
- [ ] Freccia su tutte le slide tranne l'ultima; ultima slide con CTA e LINK IN BIO.
- [ ] Note del relatore aggiornate.
- [ ] Elenco dei design di servizio pronto per il cestino.
