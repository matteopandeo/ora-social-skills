---
name: "caroselli-canva-ora"
description: "Crea su Canva i caroselli Instagram di ORA! (3:4, 1080x1440) nello stile dei migliori caroselli del partito, partendo dal testo dell'utente (già diviso per slide o continuo) e dalle sue eventuali immagini. Sceglie per ogni funzione narrativa (copertina, contesto, dati, proposta, CTA) la pagina più adatta dai brand template ORA, le unisce in un unico design, scrive i testi mantenendo font, giallo #ffd957 e logo, e lascia tutto modificabile in Canva. Propone sempre 2 copertine (tema bianco, verdetto giallo enorme su immagine-metafora). Visual: immagini dell'utente, poi ricerca web libera da licenza (Unsplash, Pexels, Wikimedia), poi stock Canva, generate-image solo come ultima risorsa. Mai foto dei template. Usala SEMPRE per un carosello, slide Instagram o testo da trasformare in slide, anche senza nominare ORA o Canva. Per reel vale ora-canva, per miniature YouTube copertine-youtube-ora."
---

# ORA! Caroselli Canva

Questa skill trasforma un testo (e le eventuali immagini) dell'utente in un carosello Instagram ORA! su Canva, completamente modificabile. Il lavoro passa sempre da un **piano approvato** prima di toccare Canva.

Leggi i file di `references/` nei momenti indicati:
- `references/copertine-e-visual.md`: le copertine migliori, le 5 formule di copertina, come costruirle con i template, il metodo del concept visivo per ogni slide. **Prima** di scrivere il piano: è la parte creativa e non si salta.
- `references/ricerca-immagini-web.md`: dove e come cercare le immagini sul web, come sceglierle e importarle in Canva. **Prima** di cercare le immagini.
- `references/chiusura-cta.md`: la slide CTA finale (modello, cosa cambia, come costruirla). Va **sempre** aggiunta.
- `references/ricette-impaginazione.md`: tipi di layout per slide (testo alto/basso/centro, leggera, numero, confronti, elenco, card), ricette per i dati, ritmo, titoli dal testo continuo. **Prima** di scrivere la tabella del piano.
- `references/immagini-verificate.md`: foto e texture già provate. **Prima** di cercare immagini nuove.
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
| Modello **slide CTA** | `DAHbZG4u9gU` pagina 2 | ultima slide di **ogni** carosello; design normale, si usa come sorgente di `merge-designs`, non si modifica mai |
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
- **Foto di persone reali**: se il carosello ruota intorno a una persona (dichiarazione di un politico, citazione), chiedi la foto all'utente: non si cerca sul web e non si genera. Lo stesso per collage di screenshot (commenti, titoli di giornale).
- **Campagne o rubriche con identità propria** (marchio di campagna, formato diverso, serie con illustrazione ricorrente): chiedi se esiste già un modello della campagna; se sì, non applicare lo stile standard senza conferma.

Se l'utente ha già dato tutto, non fare domande: passa al piano.

## 3. Flusso

### Passo 1: analisi
1. Leggi `references/copertine-e-visual.md`, `references/stile-caroselli.md` e `references/catalogo-pagine.md`, e guarda le copertine in `references/copertine-migliori/` se sono disponibili.
2. Capisci il tipo di input:
   - **già diviso per slide**: ogni slide è approvata; la mantieni intatta (vedi §4);
   - **continuo**: lo dividi tu secondo `stile-caroselli.md` §5.
3. Assegna a ogni slide una **funzione** (copertina, contesto, spiegazione, dati, confronto, proposta, chiusura).
4. **Copertina**: prepara **2 proposte** con formule diverse (`copertine-e-visual.md` §2–4): TEMA bianco + VERDETTO giallo, ≤ 14 parole, nessun paragrafo. Se la slide 1 dell'utente è lunga, condensala con le sue parole e sposta il resto, intatto, in una slide 2 (proposta da approvare).
5. **Slide CTA finale: sempre**, anche se l'utente non l'ha scritta (`references/chiusura-cta.md`). Se l'ultima slide dell'utente è una sintesi breve, **diventa** la slide CTA (commento + slogan con le sue parole); altrimenti la CTA è una slide in più.
6. **Concept visivo** per ogni slide con immagine (`copertine-e-visual.md` §5–6): parola chiave → metafora/oggetto concreto → ricerche in inglese per il web. Se l'utente ha dato foto, parti dalle sue.

### Passo 2: piano (da far approvare)
Mostra prima le **2 proposte di copertina** (formula, testo TEMA/VERDETTO/riga secondaria, pagina template, concept + ricerche stock), poi **un'unica tabella** per le slide, poi aspetta l'approvazione:

| # | Funzione | Layout | Pagina template | Testo della slide (esatto) | Giallo | Concept visivo (ricerca) | Note |
|---|---|---|---|---|---|---|---|
| 2 | Dati | bonus p.3 | … | "tra 26 e 60 miliardi" | forbici che tagliano una banconota (*scissors cutting banknote*) | — |
| 3 | Spiegazione | OGM p.5 | … | — | monete nel ghiaccio (*coins frozen in ice*) | refuso corretto: "trà" → "tra" |
| … | | | | | | |
| 9 | Chiusura CTA | `DAHbZG4u9gU` p.2 | commento: "…" · slogan: "…" + CTA fissa | (slogan bianco) | carta nera stropicciata, stessa serie della slide 7 | aggiunta d'ufficio |

Le immagini le cerchi tu dopo l'approvazione del piano (`ricerca-immagini-web.md`); l'utente le vede già al loro posto nell'anteprima e può chiedere di cambiarle.

Regole del piano:
- **Pagina template**: scelta dal catalogo per funzione **e** per capienza. Il testo deve stare nella capienza della casella; se non ci sta, dividi su due slide. Copertine: pagina indicata dalla formula in `copertine-e-visual.md` §4 (ddl p.2, bonus p.1, OGM p.6, OGM p.2, OGM p.1). Slide interne, scelte di partenza: contesto OGM p.2, spiegazione OGM p.3/p.5, elenco bonus p.2, dati bonus p.3, confronto OGM p.4, proposta OGM p.6, chiusura bonus p.6. Mai ddl p.3 e OGM p.10 (incomplete).
- **Giallo**: nei titoli, di norma la **seconda riga** (il giudizio, 3–7 parole) in giallo e la prima (l'oggetto) in bianco; nel corpo 1–2 tratti di 3–9 parole per slide. Si ottiene in caselle che hanno già tratti gialli; oppure un'intera casella gialla con `format_text` (va bene per un verdetto o un titolo breve, non per il corpo).
- **Layout** (`ricette-impaginazione.md` §2): ogni slide ha un tipo (`testo-alto`, `testo-basso`, `testo-centro`, `leggera`, `numero`, `confronto-2`, `confronto-3`, `elenco`, `card`, `cta`). Mai 3 slide consecutive dello stesso tipo; i numeri chiave **non** restano dentro un paragrafo; dopo 3–4 slide dense una `leggera`.
- **Titoli**: con input continuo ogni slide densa ha un titolo ricavato dalle parole dell'utente (`ricette-impaginazione.md` §5).
- **Maiuscole**: se trasformi in maiuscolo un testo che l'utente ha scritto in minuscolo (titoli, slogan CTA: la casella dello slogan rende tutto maiuscolo da sola), scrivilo nelle Note. Le minuscole volute in copertina (es. "hai … che fai?") restano minuscole: scegli una casella che non forza il maiuscolo.
- **Il piano coincide con il risultato**: i testi di copertina e CTA scritti nel piano sono quelli che costruisci.
- **Famiglia visiva** (una riga sopra la tabella): tono, colore e trattamento comuni a tutto il carosello, decisi a partire dalla copertina (es. "foto scure quasi in bianco e nero, soggetti singoli, luce dura").
- **Concept visivo** per ogni slide: "foto utente <nome>", oppure **immagine di enfasi** (concept + ricerca in inglese), oppure **sfondo neutro della famiglia** (texture o astratto scuro, + ricerca) per le slide di solo approfondimento. Due slide neutre consecutive usano sfondi abbinati (stessa serie o stessa immagine con ritagli diversi). Mai foto generiche "a tema" se esiste una metafora migliore.
- **Note**: ogni intervento sul testo dell'utente (refuso corretto, testo scritto da te, accorciamento minimo con originale → nuova versione, slide divisa in due), ogni dato senza fonte (chiedila), ogni scelta di CTA diversa dalla standard.
- Sotto la tabella: numero di slide, template usati, e le domande aperte (solo quelle che bloccano).

Se l'utente ha chiesto esplicitamente di creare il carosello, l'approvazione del piano vale anche per le unioni di pagine (`merge-designs`) e per il salvataggio finale dei testi; per qualunque cambiamento successivo chiedi di nuovo.

### Passo 3: costruzione
Segui `references/canva-protocollo-caroselli.md`:
1. **Design di servizio**: per ogni template usato, `create-design-from-brand-template` (tutte le pagine), poi subito `move-item-to-folder` → `FAHZ-Xyh_6Y`. Annota gli ID: andranno nel cestino.
2. **Unione**: `merge-designs`, una sola operazione per chiamata, a blocchi di slide consecutive dello stesso template, nell'ordine del piano (le pagine si possono ripetere). Titolo `Carosello – <tema> – AAAA-MM-GG`. Poi subito `move-item-to-folder` → `FAHZ-Xyh_6Y`.
3. **Immagini**:
   - dell'utente: caricale (`upload-asset-from-url` per i link, `create-upload-url` + `scripts/canva_file.py carica` per i file);
   - per tutte le altre slide: cercale sul web seguendo `references/ricerca-immagini-web.md` (concept del piano, banche ammesse, 2–3 candidate per slide) e importale con `upload-asset-from-url`.
4. **Transazione**: `read-design` con `open_transaction:true`, 2 pagine alla volta. Poi, pagina per pagina, una chiamata `edit-design` con:
   - pulizia degli elementi del vecchio tema (testate, persone scontornate, etichette, caselle in più);
   - testi: `replace_text` sulle caselle monocolore, `find_and_replace_text` tratto per tratto sulle caselle con il giallo;
   - immagine (dell'utente o trovata sul web): `update_fill` + `crop_media` (soggetto libero da testo e logo), scurita se serve; fonte della foto nelle note del relatore. Se la miniatura non convince, prova la candidata successiva;
   - note del relatore sostituite con il testo completo della slide e la fonte.
   Dopo ogni chiamata **guarda la miniatura**: testo uscito dalla casella, sovrapposizioni, logo coperto, foto sbagliata. Correggi prima di passare alla pagina successiva.
5. **Nessuna immagine di template resta nel carosello**: né foto con soggetto né sfondi astratti (lo sfocato blu/oro di bonus p.2–5 compreso). Ogni sfondo viene dalla famiglia visiva del carosello (`copertine-e-visual.md` §5).
6. **Copertina**: costruiscila secondo la formula scelta (`copertine-e-visual.md` §4): elimina quello che non serve, ingrandisci e colora le caselle di TEMA e VERDETTO, interlinea stretta, blocco di testo dove l'immagine sarà scura. Controlla la miniatura con particolare cura: è la slide che conta di più.
7. **Anteprima e salvataggio**: mostra le miniature di tutte le pagine (o descrivile una per una se non puoi mostrarle), poi `edit-design` `finalize:"commit"`. Non dire "salvato" prima del commit riuscito.

### Passo 4: revisione dei visual (solo se l'utente chiede cambi)
1. **Foto da cambiare**: prova la candidata successiva o una nuova ricerca sul web (cambiando concept se serve).
2. **L'utente preferisce scegliere dallo stock Canva**: manda concept e ricerche (italiano e inglese); l'utente trascina la foto **sopra la foto di sfondo** della slide e ti avvisa; tu rileggi la pagina, sistemi il ritaglio (`crop_media`) o sposti la foto nella cornice (`update_fill` con il suo `mediaId`) ed elimini l'elemento in più.
3. **Niente di adatto né sul web né nello stock**: ultima risorsa `generate-image` di Canva. Proponi prima il prompt all'utente (consuma crediti e la qualità è bassa), poi genera, inserisci, ritaglia.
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
- **Nessuna freccia di avanzamento** e nessun contatore di pagina (decisione del team: nei caroselli pubblicati non ci sono). Le frecce disegnate a mano già presenti in alcune pagine dei template (OGM p.3, p.11) sono elementi editoriali e si possono tenere.
- Ultima slide: **sempre** la slide CTA dal modello `DAHbZG4u9gU` p.2 (commento + slogan variabili, "Iscriviti e partecipa / per approfondire e sostenere le nostre proposte." + LINK IN BIO fissi), anche se l'utente non l'ha scritta. Dettagli: `references/chiusura-cta.md`.
- Nessuna dicitura AI sulle slide.
- Riga "Fonte:": unica eccezione in cui si usa `add_text` (32 px, bianco, sopra il logo), perché i template non hanno una casella per la fonte.

## 6. Visual: gerarchia

1. **Immagini dell'utente**, fornite al lancio della skill.
2. **Ricerca sul web** (`references/ricerca-immagini-web.md`): se l'utente non ha dato immagini, le trovi tu, senza chiedere, in Unsplash, Pexels, Wikimedia Commons (solo licenze libere) e archivio della Commissione europea; le importi con `upload-asset-from-url`.
3. **Stock Canva** scelto dall'utente nell'editor, se lo preferisce o se il web non dà niente di adatto; tu posizioni e ritagli.
4. **`generate-image` di Canva**, solo come ultima risorsa (qualità bassa, consuma crediti).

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
- [ ] Tutte le slide nella stessa famiglia visiva: immagine di enfasi sul concept oppure sfondo neutro della famiglia (utente o web, fonte nelle note); slide consecutive abbinate; nessuna immagine di template.
- [ ] Testo dell'utente intatto salvo gli interventi segnalati nel piano.
- [ ] Ogni casella entro la sua capienza; nessuna sovrapposizione; logo scoperto.
- [ ] 1–2 parole gialle per slide; maiuscole accentate corrette; niente emoji.
- [ ] Ogni numero con "Fonte:".
- [ ] Nessun elemento residuo dei template (foto, testate, persone, etichette).
- [ ] Nessuna freccia di avanzamento né contatore.
- [ ] Ultima slide = CTA dal modello `DAHbZG4u9gU` p.2, con sfondo della famiglia visiva.
- [ ] Note del relatore aggiornate.
- [ ] Elenco dei design di servizio pronto per il cestino.
