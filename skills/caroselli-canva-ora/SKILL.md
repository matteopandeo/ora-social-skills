---
name: "caroselli-canva-ora"
description: "Crea su Canva i caroselli Instagram di ORA! (3:4, 1080x1440) nello stile dei caroselli pubblicati dal partito, partendo dal testo dell'utente (diviso per slide o continuo) e dalle sue eventuali immagini. Ripulisce il testo da asterischi e formattazione Markdown, sceglie per ogni slide un layout (testo, dati, elenco, nota, chiusura) e la pagina visibile più adatta dei brand template ORA, le unisce in un unico design, scrive i testi mantenendo font, giallo #ffd957 e logo, e lascia tutto modificabile. Costruisce sempre 2 copertine (pagine 1 e 2) tra cui scegliere. Gestisce anche campagne con un modello proprio e racconti di eventi con le foto dell'utente. Visual: immagini dell'utente, poi ricerca web libera da licenza (Unsplash, Pexels, Wikimedia), poi stock Canva, generate-image solo come ultima risorsa. Mai foto dei template. Usala SEMPRE per un carosello, slide Instagram o testo da trasformare in slide, anche senza nominare ORA o Canva. Per reel vale ora-canva, per miniature YouTube copertine-youtube-ora."
---

# ORA! Caroselli Canva (v3.2)

Questa skill trasforma un testo (e le eventuali immagini) dell'utente in un carosello Instagram ORA! su Canva, completamente modificabile. Il lavoro passa sempre da un **piano approvato** prima di toccare Canva. Le novità di ogni versione sono in `CHANGELOG.md`; la v3.0 resta disponibile come checkpoint (`scarica/versioni/` nel repository).

Leggi i file di `references/` nei momenti indicati:
- `references/stile-caroselli.md`: struttura, tipografia, **pulizia dell'input (Markdown, asterischi)**, giallo, dati e fonti, note. **Prima** di scrivere il piano.
- `references/copertine-e-visual.md`: le copertine migliori, le formule di copertina (A–R), come costruirle, il concept visivo e la famiglia visiva. **Prima** di scrivere il piano: è la parte creativa e non si salta.
- `references/ricette-impaginazione.md`: i tipi di layout (testo, dati, elenchi, note, chiusura) con le misure dei pubblicati, il ritmo, i titoli. **Prima** di scrivere la tabella del piano.
- `references/catalogo-pagine.md`: le pagine dei template, **quali sono nascoste**, cosa contiene ogni casella e quanto testo regge. **Prima** di scegliere le pagine.
- `references/chiusura-cta.md`: la chiusura (CTA fusa, sola, con commento e slogan). Va **sempre** aggiunta.
- `references/ricerca-immagini-web.md`: dove e come cercare le immagini. **Prima** di cercare le immagini.
- `references/immagini-verificate.md`: foto già provate e foto da evitare. **Prima** di cercare immagini nuove.
- `references/canva-protocollo-caroselli.md`: le chiamate Canva verificate, i limiti e i controlli prima del commit. **Prima** di toccare Canva.
- `references/riferimenti-storici.md`: i caroselli di riferimento e cosa imparare da ciascuno.
- `references/kit-campagna-il-voto-e-tuo.md`: solo in modalità campagna (§2-bis).
- `references/racconto-evento.md`: solo in modalità racconto evento (§2-bis).

## 1. Dove stanno le cose

| Cosa | ID | Note |
|---|---|---|
| Brand template **OGM** | `EAHbd1vsyAY` | 3:4, sorgente di pagine. **Pagine 7–11 nascoste: non usarle** |
| Brand template **ddl_caccia** | `EAHbd8v4cuQ` | 3:4, sorgente di pagine (p.3 incompleta) |
| Brand template **bonus_200_euro** | `EAHbd-RcYYo` | 3:4, sorgente di pagine (p.6 da non usare) |
| Brand template **Truffarellum** | `EAHbdyefWjQ` | 4:5: solo riferimento di stile, non sorgente di pagine |
| Modello **slide CTA** | `DAHbZG4u9gU` pagina 2 | ultima slide di **ogni** carosello; design normale, sorgente di `merge-designs`, non si modifica mai |
| Cartella **template** | `FAHZ-UWrjSk` | |
| Cartella **post prodotti** | `FAHZ-Xyh_6Y` | destinazione di **ogni** carosello e design di servizio, salvo che l'utente indichi altro |
| Brand kit "ORA!" | `kAHbc94Im5c` | serve solo a `create-design`, non ai template |
| Script upload/download | `scripts/canva_file.py` | `carica FILE --url URL` · `scarica URL --out FILE` |

Regole fisse:
- **Formato unico 3:4 (1080×1440).** Il 4:5 solo su richiesta espressa dell'utente.
- **Le pagine si prendono solo dai 3 template sorgente**, dal modello CTA e, nelle modalità campagna ed evento, dai modelli indicati in `catalogo-pagine.md` ("Modelli delle modalità"). Non usare i template di sistema `TEMPLATE_carosello_*` e "commento notizia": sono vecchi. Il template di sistema "Il voto è tuo" si usa solo se il team conferma che è il modello attuale della campagna.
- **Pagine nascoste**: le pagine nascoste di un brand template arrivano **nascoste** nel carosello e l'API non lo mostra né lo corregge. Nel template OGM sono nascoste le **p.7–p.11** (verificato il 03/12/2026): non usarle mai. Dettagli in `catalogo-pagine.md`.
- **I template non si modificano mai.** Si lavora su design creati a partire da loro.
- Titolo del carosello: `Carosello – <tema> – AAAA-MM-GG`.

## 2. Cosa ti serve dall'utente

- **Testo**: già diviso per slide ("Slide 1: …") oppure continuo. Se manca, chiedilo: non inventare contenuti politici.
- **Testo completo**: se nel testo ci sono parti illeggibili, coperte, segnaposto ("[testo non leggibile]", "[…]", "DA INSERIRE") o valori mancanti, **chiedi le parti mancanti prima del piano**. Non ricostruirle dai caroselli di riferimento (sono riferimenti di stile, non fonti) e non costruire slide con segnaposto.
- **Immagini** (facoltative): file sul computer, link, oppure nessuna.
- Facoltativi: tema in due parole (per il titolo), CTA specifica, fonti dei dati, caption del post.
- **Foto di persone reali**: se il carosello ruota intorno a una persona, chiedi la foto all'utente: non si cerca sul web e non si genera. Lo stesso per collage di screenshot.
- **Campagne o rubriche con identità propria**: se il tema o l'utente richiamano una campagna con un kit in `references/` (oggi: "Il voto è tuo"), chiedi conferma e lavora in **modalità campagna**. Se il kit non c'è o manca l'ID del modello, chiedilo al team; senza modello proponi un carosello standard e dillo chiaramente.
- **Serie illustrata o gancio stagionale** (Halloween, Natale…): chiedi se il team ha già le illustrazioni; altrimenti proponi nel piano lo stile e il prompt unico per `generate-image` (`copertine-e-visual.md` §6).
- **Racconto di un evento**: servono le foto dell'utente, il luogo e il titolo o la domanda dell'incontro (`references/racconto-evento.md`).

Se l'utente ha già dato tutto, non fare domande: passa al piano.

## 2-bis. Tre modalità

Scrivi la modalità in testa al piano.
- **Standard** (predefinita): tutto questo file. In testa al piano scrivi anche il **tipo**: **argomentativo** (posizione, denuncia, spiegazione: dati come frasi, titoli a corpo costante, giallo scarso) o **di dati** (numeri grandi e grafici) (`stile-caroselli.md`, in testa).
- **Campagna**: il kit della campagna prevale sulle regole standard su formato, logo, palette, frecce, numerazione e chiusura (`kit-campagna-il-voto-e-tuo.md` §2); restano piano approvato, testo intatto, pulizia del Markdown, fonti, due copertine, controlli prima del commit.
- **Racconto evento**: foto dell'utente + luogo + titolo, 5–10 pagine, logo, CTA (`references/racconto-evento.md`). Mai foto del web o generate.

## 3. Flusso

### Passo 1: analisi
1. Leggi `references/stile-caroselli.md`, `references/copertine-e-visual.md`, `references/ricette-impaginazione.md` e `references/catalogo-pagine.md`, e guarda le copertine in `references/copertine-migliori/` se sono disponibili.
2. **Ripulisci il testo** (`stile-caroselli.md` §7): togli asterischi, segni Markdown (`**`, `*`, `_`, `#`, `>`, trattini e numeri di elenco, backtick, `[testo](link)`) e richiami di nota. Le marcature `**…**` dell'utente indicano dove va l'enfasi; un `**` senza coppia è un richiamo di nota, e il paragrafo che lo riprende diventa una `nota-piè` o una `card-nota` (`stile-caroselli.md` §11). Nel piano il testo è già pulito.
3. Capisci il tipo di input:
   - **già diviso per slide**: ogni slide è approvata; la mantieni intatta (vedi §4);
   - **continuo**: lo dividi tu secondo `stile-caroselli.md` §5.
4. Decidi modalità e tipo (§2-bis). Assegna a ogni slide una **funzione** (copertina, fatto, premessa condivisa, contesto, dati, tesi, proposte, chiusura) e un **layout** (`ricette-impaginazione.md` §2). Ogni riga di soli dati esce dal paragrafo, con il layout adatto al tipo.
5. **Copertina**: prepara **2 proposte** con formule diverse (`copertine-e-visual.md` §2–4). Le costruirai **entrambe**, come pagine 1 e 2.
6. **Chiusura**: scegli la variante (`chiusura-cta.md` §1): di norma `cta-fusa` con l'ultima slide dell'utente (anche per condanne e prese di posizione); `cta-fusa-proposte` su OGM p.6 se l'ultima slide sono le proposte; `cta` sola dopo un testo lungo, un elenco o un diagramma, e per lutti e tragedie. Commento e slogan scritti da te solo se l'utente li chiede.
7. **Concept visivo** per ogni slide con immagine (`copertine-e-visual.md` §5–6) e **famiglia visiva** con i suoi 3 parametri. Se l'utente ha dato foto, parti dalle sue.

### Passo 2: piano (da far approvare)
Mostra prima le **2 proposte di copertina** (formula, testo TEMA/VERDETTO/riga secondaria, pagina template, concept + ricerche), poi la **famiglia visiva** e la **scala tipografica** (una riga ciascuna), poi **un'unica tabella** per le slide, poi aspetta l'approvazione:

| # | Funzione | Layout | Pagina template | Testo della slide (esatto, già pulito) | Giallo | Concept visivo (ricerca) | Note |
|---|---|---|---|---|---|---|---|
| 1–2 | Copertine | formula A · formula C | ddl p.2 · ddl p.2 | … | "TROPPE AMBIGUITÀ" | … | proposta 1 e 2, costruite entrambe |
| 3 | Dati | `numero` | ddl p.2 | tesi "…" · numero "26 MILIARDI" · didascalia "…" · conseguenza "…" | "26 MILIARDI" | fondo nero pieno | fonte: da chiedere |
| 4 | Dato + precisazione | `numero-nel-titolo` + `card-nota` + `nota-piè` | OGM p.6 + OGM p.4 | … | "141 MILA" | aeroporto di notte (*airport night departures*) | asterischi tolti; nota a piè: «Parte dell'aumento…» |
| … | | | | | | | |
| 9 | Chiusura | `cta-fusa` | `DAHbZG4u9gU` p.2 | "L'Italia ha bisogno di…" (98 car.) + CTA fissa | — | stessa foto della copertina, ritaglio diverso | — |

Le immagini le cerchi tu dopo l'approvazione del piano (`ricerca-immagini-web.md`); l'utente le vede già al loro posto nell'anteprima e può chiedere di cambiarle.

Regole del piano:
- **Pagina template**: dal `catalogo-pagine.md` (tabella per funzione: una pagina per funzione), per funzione **e** per capienza. Se il testo non entra, dividi su due slide. **Mai OGM p.7–p.11** (nascoste), **mai ddl p.3, bonus p.6**.
- **Layout** (`ricette-impaginazione.md`): ogni slide ha un tipo; i numeri chiave **non** restano dentro un paragrafo; mai più di 3 slide consecutive dello stesso tipo (salvo una `serie`); le proposte di 2–4 voci con titoletto vanno in `elenco-titoletti`.
- **Scala tipografica** (`stile-caroselli.md` §4): nei caroselli argomentativi titoli ~75 px su tutte le slide interne in colonna stretta; nei caroselli di dati 74–120 px secondo la lunghezza; corpo 48–64 px; titolo/corpo ≥ 1,3; uguale su tutte le slide.
- **Giallo** (`stile-caroselli.md` §9): un solo significato per carosello (la proposta, il gruppo del contrasto, il punch, le parole del conflitto), scritto nel piano; nei titoli oggetto bianco / giudizio giallo o 1–3 parole sparse; nel corpo 1–2 tratti, sulla chiusa del paragrafo; partendo dalle marcature `**` dell'utente; mai su note, cautele e fonti. Una slide senza giallo va bene.
- **Titoli**: con input continuo ogni slide densa ha un titolo ricavato dalle parole dell'utente (`ricette-impaginazione.md` §7); con input diviso una slide senza titolo resta senza titolo.
- **Maiuscole**: se trasformi in maiuscolo un testo che l'utente ha scritto in minuscolo, scrivilo nelle Note. Le minuscole volute ("tutti PARLANO di…") restano: scegli una casella che non forza il maiuscolo.
- **Il piano coincide con il risultato**: i testi scritti nel piano sono quelli che costruisci.
- **Concept visivo** per ogni slide: "foto utente <nome>", oppure **immagine di enfasi** (concept + ricerca in inglese), oppure **sfondo neutro o fondo pieno della famiglia** per le slide di approfondimento e per **tutte le slide di dati e diagrammi**. Mai foto generiche "a tema" se esiste una metafora migliore.
- **Note**: ogni intervento sul testo dell'utente (segni Markdown e richiami tolti, refuso corretto, testo scritto da te, accorciamento minimo con originale → nuova versione, slide divisa in due, nota impaginata a piè), ogni dato senza fonte (chiedila), ogni scelta di chiusura.
- Sotto la tabella: numero di pagine (2 copertine + slide + chiusura), template usati, e le domande aperte (solo quelle che bloccano: parti mancanti del testo, fonti, dati incoerenti).

Se l'utente ha chiesto esplicitamente di creare il carosello, l'approvazione del piano vale anche per le unioni di pagine (`merge-designs`) e per il salvataggio finale dei testi; per qualunque cambiamento successivo chiedi di nuovo.

### Passo 3: costruzione
Segui `references/canva-protocollo-caroselli.md`:
1. **Design di servizio**: per ogni template usato, `create-design-from-brand-template` (tutte le pagine), poi subito `move-item-to-folder` → `FAHZ-Xyh_6Y`. Annota gli ID: andranno nel cestino.
2. **Unione**: `merge-designs`, una sola operazione per chiamata, a blocchi di slide consecutive dello stesso template, nell'ordine del piano: **le due copertine come pagine 1 e 2**, poi le slide, poi la chiusura dal modello `DAHbZG4u9gU` p.2. Titolo `Carosello – <tema> – AAAA-MM-GG`. Poi subito `move-item-to-folder` → `FAHZ-Xyh_6Y`.
3. **Immagini**:
   - dell'utente: caricale (`upload-asset-from-url` per i link, `create-upload-url` + `scripts/canva_file.py carica` per i file);
   - per tutte le altre slide: cercale sul web seguendo `references/ricerca-immagini-web.md` (concept del piano, banche ammesse, 2–3 candidate per slide) e importale con `upload-asset-from-url`.
4. **Transazione**: `read-design` con `open_transaction:true`, 2 pagine alla volta. Poi, pagina per pagina, una chiamata `edit-design` con:
   - pulizia degli elementi del vecchio tema (testate, persone scontornate, etichette, scritte a mano, caselle in più con le loro forme di fondo);
   - testi: `replace_text` sulle caselle monocolore, `find_and_replace_text` tratto per tratto sulle caselle con il giallo; tratti del template non usati svuotati (protocollo §5.1);
   - dimensioni secondo la scala del piano (`format_text`); interlinea ≥ 1,05 nei titoli con maiuscole accentate dopo la prima riga;
   - elementi del layout: riga Fonte e nota a piè con `add_text`; barre, separatori, box, fondi pieni con `insert_shape` (`ricette-impaginazione.md` §8);
   - immagine: `update_fill` + `crop_media` (soggetto libero da testo e logo), scurita se serve; fonte della foto nelle note del relatore;
   - **logo**: `position_element` a top 1319.34, left 376 (e `resize_element` 328 × 100.24 se serve) sul `rect` MAHECMARWWA della pagina, nella stessa chiamata (protocollo §8-bis): obbligatorio sulle pagine OGM, da controllare su tutte;
   - note del relatore sostituite con il testo completo della slide e la fonte (sulle copertine: "COPERTINA – PROPOSTA 1/2, formula …: tieni questa oppure l'altra ed elimina quella che non usi").
   Dopo ogni chiamata **guarda la miniatura**: testo uscito dalla casella, sovrapposizioni, accenti che toccano la riga sopra, logo coperto, foto sbagliata. Correggi prima di passare alla pagina successiva.
5. **Nessuna immagine di template resta nel carosello**: né foto con soggetto né sfondi astratti (lo sfondo pagina di bonus p.2–5 va coperto al 100%). Ogni sfondo viene dalla famiglia visiva del carosello.
6. **Copertine**: costruiscile secondo le formule scelte (`copertine-e-visual.md` §4). Controlla le miniature con particolare cura: sono le slide che contano di più.
7. **Controlli prima del commit** (protocollo §9): logo nella stessa posizione su tutte le pagine (rileggi il `design_content` e confronta top e left del logo pagina per pagina); nessun segno Markdown o asterisco sulle slide; testo identico al piano carattere per carattere; layout effettivo vario; nessuna pagina da OGM p.7–p.11; nessun segnaposto salvo "Fonte: [da inserire]".
8. **Anteprima e salvataggio**: mostra le miniature di tutte le pagine (o descrivile una per una se non puoi mostrarle), poi `edit-design` `finalize:"commit"`. Non dire "salvato" prima del commit riuscito.

### Passo 4: revisione dei visual (solo se l'utente chiede cambi)
1. **Foto da cambiare**: prova la candidata successiva o una nuova ricerca sul web (cambiando concept se serve).
2. **L'utente preferisce scegliere dallo stock Canva**: manda concept e ricerche (italiano e inglese); l'utente trascina la foto **sopra la foto di sfondo** della slide e ti avvisa; tu rileggi la pagina, sistemi il ritaglio (`crop_media`) o sposti la foto nella cornice (`update_fill` con il suo `mediaId`) ed elimini l'elemento in più.
3. **Niente di adatto né sul web né nello stock**: ultima risorsa `generate-image` di Canva. Proponi prima il prompt all'utente (consuma crediti e la qualità è bassa), poi genera, inserisci, ritaglia.
4. Anteprima delle pagine cambiate → approvazione → commit.

### Passo 5: consegna
1. `export-design` PNG 1080 px di tutte le pagine; se l'ambiente lo permette scaricale con `scripts/canva_file.py scarica`.
2. Messaggio finale breve:
   - link al carosello e cartella in cui si trova (`FAHZ-Xyh_6Y` = post prodotti, salvo indicazione diversa);
   - **le due copertine**: "Le pagine 1 e 2 sono le due proposte di copertina: tieni quella che preferisci ed elimina l'altra prima di pubblicare";
   - **pagine nascoste**: "Prima di scaricare o pubblicare, apri il carosello in vista griglia e controlla che nessuna pagina abbia l'icona dell'occhio barrato; se c'è, clic destro sulla miniatura → Mostra pagina (e dimmi quale pagina era: la aggiungo al catalogo)";
   - interventi fatti sul testo (segni tolti, note, refusi), fonti ancora da inserire;
   - righe "Fonte" e note a piè nel font predefinito di Canva, se ce ne sono;
   - le ricette "(da verificare)" usate e se hanno funzionato;
   - **design di servizio da mettere nel cestino** (titolo e link): Canva non li cancella via API;
   - nei temi delicati: la CTA è su una slide a sé e si può togliere.
   - Niente caption: non è richiesta.

## 4. Il testo dell'utente

- Slide già approvate: **intatte**. Nessuna riformulazione, nessuno spostamento di frasi.
- **Sempre**, segnalato nel piano: togliere asterischi, segni Markdown e richiami di nota; nessun segno di formattazione arriva sulle slide (`stile-caroselli.md` §7). Una nota dell'utente va a piè di slide (34 px, senza simboli, mai gialla) o in una card se fa parte del ragionamento (`stile-caroselli.md` §11).
- Ammessi, sempre **segnalati nel piano**:
  - correggere refusi, accenti e apostrofi (non le correzioni ironiche come "(-REBBE)" né le minuscole volute);
  - scegliere dove va il giallo, partendo dalle marcature dell'utente;
  - proporre la copertina (le frasi scritte da te marcate "proposta di Claude");
  - accorciare il **minimo indispensabile** un testo che non entra (altrimenti dividerlo su un'altra slide).
- **Parti mancanti**: si chiedono, non si ricostruiscono. Nessun segnaposto sulle slide, salvo "Fonte: [da inserire]".
- Ogni numero ha una fonte data dall'utente; se manca, chiedila e usa "Fonte: [da inserire]". Mai fonti scritte a memoria.
- Tutto il resto (riscrivere, aggiungere argomenti o dati, commento e slogan inventati) solo su richiesta esplicita.

## 5. Elementi fissi

- **Logo ((ORA!)) in una sola posizione su tutte le pagine: left 376, top 1319,34, 328 × 100,24**, in primo piano. Le pagine OGM lo hanno a top 1335,34: vanno sempre corrette, altrimenti nello scorrimento il logo salta di 16 px (`canva-protocollo-caroselli.md` §8-bis). Non si sostituisce e non si copre; niente testo né forme sotto y 1280.
- **Nessuna freccia di avanzamento** e nessun contatore di pagina (decisione del team, confermata il 03/12/2026). Ammesse solo, se le ha scritte l'utente, la freccia dentro un dato ("85.000 → 100.000 €") e un solo `ponte` per carosello; le frecce disegnate a mano dei template si possono tenere accanto a un dato.
- **Emoji**: solo come icone di una `serie` scritte dall'utente; altrove si tolgono e si segnalano.
- Chiusura: **sempre** il blocco CTA del modello `DAHbZG4u9gU` p.2 ("Iscriviti e partecipa / per approfondire e sostenere le nostre proposte." + LINK IN BIO), fuso con l'ultima slide o da solo (`references/chiusura-cta.md`).
- Nessuna dicitura AI sulle slide.
- In modalità campagna valgono gli elementi fissi del kit: logo-adesivo al posto del logo ORA!, freccia e quadratini del modello, chiusura della campagna.
- `add_text` solo per la riga "Fonte:" e la nota a piè (34 px, sopra il logo); `insert_shape` solo per gli elementi grafici elencati in `ricette-impaginazione.md` §8.

## 6. Visual: gerarchia

1. **Immagini dell'utente**, fornite al lancio della skill.
2. **Ricerca sul web** (`references/ricerca-immagini-web.md`): se l'utente non ha dato immagini, le trovi tu, senza chiedere, in Unsplash, Pexels, Wikimedia Commons (solo licenze libere) e archivio della Commissione europea; le importi con `upload-asset-from-url`.
3. **Stock Canva** scelto dall'utente nell'editor, se lo preferisce o se il web non dà niente di adatto; tu posizioni e ritagli.
4. **`generate-image` di Canva**, solo come ultima risorsa per le foto (qualità bassa, consuma crediti). Eccezione: per le **illustrazioni** (serie illustrate, personaggi, carte reinventate), che non esistono in stock, è una scelta di progetto da proporre nel piano con prompt di stile unico e costo, dopo aver chiesto all'utente se il team le ha già.

Mai:
- riciclare le foto dei template o dei caroselli di riferimento;
- consegnare foto "provvisorie" fuori tema (meglio lo sfondo neutro della famiglia);
- generare con l'AI persone reali riconoscibili o loghi di partiti;
- dedurre l'identità di una persona da una foto (se serve il nome, chiedilo);
- caricare file su siti esterni per ottenere un link.

## 7. Regole di comportamento

- Una sola tabella di piano, approvata in blocco; poi costruisci senza fermarti a ogni slide.
- Se nessuna pagina del catalogo va bene per una slide, dillo nel piano e proponi l'alternativa più vicina; le ricette "(da verificare)" si provano, e se non riescono si usa il ripiego indicato.
- Se una transazione resta aperta senza commit, dillo all'utente: le modifiche non salvate si perdono.
- Se lavori da un ambiente cloud e l'upload o il download falliscono per la rete, spiega che servono gli host `www.canva.com` ed `export-download.canva.com` (vedi protocollo §10) oppure i link pubblici delle immagini.
- Quando l'utente corregge a mano una slide prodotta, o segnala una pagina nascosta, rileggila e aggiungi la correzione come regola in `references/stile-caroselli.md` o nel catalogo.

## 8. Errori frequenti

- **Pagina nascosta nel carosello**: è stata presa da una pagina nascosta del template (OGM p.7–p.11). L'API non la vede: l'utente la rende visibile dall'editor; tu aggiorna il catalogo e non usare più quella pagina.
- **Asterischi o segni Markdown sulla slide** («prima.**», «**Parte…»): l'input non è stato ripulito o i segni sono rimasti ai bordi dei tratti. Toglili prima del commit.
- **"Only a single operation per merge request is supported"**: `merge-designs` accetta una sola operazione per chiamata.
- **"Invalid at operations[0].source.design_id"**: hai passato un brand template a `merge-designs`; crea prima il design di servizio.
- **Testo diventato tutto bianco o tutto giallo**: `replace_text` o `format_text` su una casella bicolore. Prima del commit: `cancel` e rifai con `find_and_replace_text`.
- **Grassetti o corsivi non voluti**: tratti del template riempiti con il testo dell'utente; svuotali (protocollo §5.1).
- **Accento che tocca la riga sopra**: interlinea del titolo < 1,05 con una maiuscola accentata dopo la prima riga.
- **Logo che "salta" tra le slide**: una o più pagine OGM con il logo a top 1335,34 invece di 1319,34. Passata logo del protocollo §8-bis su tutte le pagine prima del commit.
- **Casella che scende sul logo**: testo oltre la capienza. Riduci di poco la dimensione o dividi la slide.
- **Foto davanti al testo**: `insert_fill` senza `layer_element back`; sulle pagine con cornice usa `update_fill`.
- **Upload 403**: rete dell'ambiente cloud (protocollo §10).

## Checklist finale (prima del commit)

- [ ] Piano approvato con modalità e tipo scritti; carosello 1080×1440 (1080×1350 in modalità campagna) nella cartella giusta, con il titolo convenzionale; in modalità campagna, checklist del kit superata.
- [ ] **Due copertine costruite**, pagine 1 e 2, secondo le formule approvate; verdetto ≥ 1,3 × tema (salvo copertina "misura"), ≤ 14 parole (formula R ≤ 33), testo su zona scura.
- [ ] **Nessuna pagina da OGM p.7–p.11** (pagine nascoste), né ddl p.3 o bonus p.6.
- [ ] **Nessun asterisco, segno Markdown o simbolo di richiamo** sulle slide; note a piè senza simboli.
- [ ] Testo dell'utente intatto salvo gli interventi segnalati nel piano; nessuna parte ricostruita; nessun segnaposto salvo "Fonte: [da inserire]".
- [ ] Layout dichiarato ed effettivo per ogni slide; numeri chiave fuori dai paragrafi; mai più di 3 slide uguali di fila (salvo `serie`).
- [ ] **Logo identico su tutte le pagine: left 376, top 1319,34, 328 × 100,24**, in primo piano e scoperto.
- [ ] Scala tipografica unica; accenti che non toccano la riga sopra; ogni casella entro la sua capienza.
- [ ] Giallo sul giudizio e sui dati, nei limiti; mai su note, cautele, fonti.
- [ ] Ogni numero con la fonte dell'utente (sotto il dato, senza "Fonte:") o "Fonte: [da inserire]".
- [ ] Nessuna immagine con scritte inventate o storpiate; illustrazioni AI solo con prompt approvato.
- [ ] Tutte le slide nella stessa famiglia visiva; slide dati su fondo pieno o neutro; nessuna immagine di template.
- [ ] Nessuna freccia di avanzamento né contatore; emoji solo come icone di una serie dell'utente.
- [ ] Chiusura con il blocco CTA del modello `DAHbZG4u9gU` p.2, nella variante scelta.
- [ ] Note del relatore aggiornate (copertine comprese).
- [ ] Messaggio di consegna con: scelta della copertina, controllo delle pagine nascoste, design di servizio per il cestino.
