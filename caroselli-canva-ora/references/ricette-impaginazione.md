# Ricette di impaginazione: layout, dati, ritmo, titoli

Indice: 1. Perché questo file · 2. Ogni slide ha un layout dichiarato · 3. Ricette per i dati · 4. Ricette per testo, elenchi e note · 5. Chiusura · 6. Ritmo · 7. Titoli dal testo continuo · 8. Elementi grafici ammessi · Checklist finale

---

## 1. Perché questo file

Nelle batterie di test (26 e 27/11/2026) le aree più deboli sono state **ritmo**, **famiglia visiva** e **dati**: gli esecutori impaginavano quasi tutto come paragrafi ancorati in alto, con i numeri dentro il corpo (Manovra: 7 slide uguali di fila, nessun numero fuori dal paragrafo). La v3 aggiunge i layout misurati sugli 8 caroselli pubblicati di settembre–novembre 2026 (slide a 1080×1440).

**"(da verificare)"** significa che la costruzione via API non è ancora stata provata: le misure vengono dai pubblicati, la pagina di partenza è la più vicina del catalogo. Dopo il primo uso riuscito togli la dicitura e annota le misure reali. Se una ricetta non riesce (miniatura sbagliata dopo due tentativi), usa il **ripiego** indicato e segnalalo nella consegna.

Le pagine di partenza sono tutte **visibili** nei template. **Mai OGM p.7–p.11** (nascoste nel template OGM: arrivano nascoste nel carosello; `catalogo-pagine.md`).

## 2. Ogni slide ha un layout dichiarato

Nella tabella del piano la colonna **Layout** indica per ogni slide uno di questi tipi.

**Testo**

| Tipo | Cosa contiene | Quando | Ricetta |
|---|---|---|---|
| `testo-alto` | titolo + corpo con il blocco in alto | spiegazione standard | §4 |
| `testo-basso` | titolo e corpo nella metà bassa, immagine libera sopra | spiegazione con foto di enfasi | §6 |
| `testo-centro` | blocco centrato verticalmente | spiegazione breve, sintesi | §6 |
| `corpo-tesi` | corpo regular in alto, poi la tesi heavy sotto ("sandwich") | contesto che si chiude con una svolta ("INTANTO…") | §4 |
| `tesi` | solo corpo, senza titolo, 58–64 px | la voce di ORA!: posizione, "Vogliamo…", conseguenza | §4 |
| `leggera` | una frase o un titolo grande, niente corpo | svolta del ragionamento, pausa (§6) | §6 |
| `serie` | 3–5 slide parallele con la stessa struttura | voci annunciate prima (contestazioni, pilastri) | §4 |

**Dati**

| Tipo | Cosa contiene | Quando | Ricetta |
|---|---|---|---|
| `numero` | tesi + numero gigante giallo + didascalia + conseguenza | un dato regge la slide | §3 |
| `numero-laterale` | numero di 1–3 cifre enorme a sinistra, didascalia a destra | "26 MILIARDI" | §3 |
| `numero-nel-titolo` | titolo heavy con solo il numero in giallo | il dato si legge come frase ("NEL 2024 SONO ESPATRIATI **141 MILA** CITTADINI") | §3 |
| `numero-elenco` | numero + 2–4 voci "•" | un dato che giustifica 2–4 misure | §3 |
| `soglia` | "da X a Y" su una riga | soglie, aumenti, tagli ("85.000 → 100.000 €") | §3 |
| `requisiti` | due condizioni affiancate in cifre grandi | chi ne ha diritto ("75+ anni", "<28.000 €") | §3 |
| `confronto-2` | due valori affiancati con etichette | Italia vs UE | §3 |
| `barre-3` | 2–3 barre proporzionali | tre anni, tre Paesi, Italia vs media | §3 |
| `righe-in-scala` | 3 righe, il valore cresce di corpo | tre Paesi dal più piccolo al più grande | §3 |
| `timeline` | 2–3 tappe impilate con freccia | misure che cambiano nel tempo (2026 → 2027) | §3 |

**Elenchi, card, chiusura**

| Tipo | Cosa contiene | Quando | Ricetta |
|---|---|---|---|
| `elenco` | 3–5 voci brevi | cause, effetti, esclusi | §4 |
| `elenco-titoletti` | frase-guida + 3 voci con titoletto e dettaglio | **proposte**, problemi | §4 |
| `card` | due card (tesi → conseguenza, A/B) | confronto, conclusione | §4 |
| `card-nota` | titolo o dato + una card tratteggiata con testo nero | precisazione, scenario concreto, cautela | §4 |
| `cta-fusa` | ultima slide di contenuto + blocco CTA nella stessa pagina | chiusura predefinita | §5 |
| `cta` | solo blocco CTA (modello p.2) | chiusura dopo un elenco o un diagramma, temi delicati | §5 |

**Elementi** che si aggiungono a un tipo (non sono tipi): `nota-piè`, `pillola-domanda`, `ponte`, `pillole` (§4).

Regole:
- **Ogni slide con un numero importante** usa un tipo dati: **vietato lasciare i numeri dentro un paragrafo** se il numero è il punto della slide. Nell'input diviso, ogni riga che contiene solo un valore o un confronto è un dato impaginato dall'utente (`stile-caroselli.md` §5).
- **Ritmo**: §6.

## 3. Ricette per i dati

Ossatura comune, verificata sui pubblicati (Manovra, Truffarellum, Bonus sanità, Bonus mamme), dall'alto:
1. **tesi** a due righe (oggetto bianco + giudizio giallo): mai "cosa misura" al posto del titolo;
2. **numero** heavy #ffd957 (o il diagramma);
3. **unità** sotto, in giallo, se c'è;
4. **didascalia** "cosa misura, periodo · Fonte: …" a 32–42 px, sotto il numero o a fianco;
5. **una frase di conseguenza** a 50–58 px in fondo, che finisce sopra y 1280.

**Corpo del numero**: obiettivo **larghezza 650–880 px su una riga** (larghezza ≈ caratteri × 0,6 × corpo, ±25%). Indicativamente: 2 cifre → 360–380 px (`numero-laterale`); 4–5 caratteri ("+3–8%") → ~200 px; 7 caratteri ("450.000") → ~165 px; "da… a…" di 18 caratteri → ~112 px. Distanze: titolo → numero 45–130 px; numero → didascalia 20–30 px; didascalia → corpo 90–180 px. Il numero è sempre il testo più grande della slide (≥ 120 px): se non lo è, rifai la slide.

Con due numeri nella stessa slide, il gigante giallo va su quello che impressiona (il totale, lo scarto); l'altro resta nel titolo bianco ("6.000 FIRME PER COLLEGIO" → **450.000 TOTALI**).

Le slide dati stanno su **fondo pieno o neutro** (nero pieno, texture scurissima, colore della palette secondaria), mai su una foto dettagliata.

### `numero` (da verificare)
Pagina di partenza: **ddl p.2** (6 caselle).
- "una riforma" (heavy 84 px) + "senza basi" (heavy 106 px) → **tesi** su due righe: oggetto bianco, giudizio giallo (`format_text color #ffd957` sulla seconda casella), 95–120 px.
- Prima etichetta su nero → **numero**: `format_text` color #ffd957, `font_weight heavy` se disponibile (altrimenti bold), corpo dalla tabella sopra, `resize_element` 900, centrato. L'evidenziatore nero delle etichette si vede solo su fondo chiaro: su fondo nero pieno sparisce.
- Seconda etichetta → **didascalia** (36–40 px, `font_weight normal`); terza → **conseguenza** (52–56 px) o `delete_element`.
- Kicker serif e logo della testata: `delete_element`. Il kicker serif regge solo una didascalia ≤ 60 caratteri: se c'è un corpo lungo, usa OGM p.6 (titolo heavy portato a 180–230 px con il tratto giallo sul valore, corpo grotesque 48–56 px).
- Ripiego: `numero-nel-titolo`.

### `numero-laterale` (da verificare)
Numero di 1–3 cifre con unità ("26 MILIARDI") e una precisazione ≤ 90 caratteri.
- Titolo in due righe in alto (y ≈ 160–360).
- Numero heavy #ffd957 360–380 px, a sinistra (x ≈ 96, top ≈ 480, largo ≈ 380); unità sotto, stesso giallo, regular ~100 px.
- Didascalia a destra: bianco regular 40–42 px, 3–4 righe, x 518–900, centrata in verticale sul numero.
- Corpo sotto (top ≈ 920): 54–58 px a sinistra, ≤ 5 righe.
- Pagina: **ddl p.2**: "senza basi" → numero; "una riforma" → giudizio giallo; etichetta 1 → oggetto bianco; etichetta 2 → unità; kicker serif → didascalia (40 px, `text_align start`); etichetta 3 → corpo. Logo della testata: `delete_element`.

### `numero-nel-titolo` (da verificare)
Titolo heavy 74–90 px su 2–3 righe con **solo il numero e l'unità** in giallo ("IN TUTTO, NEL 2024 SONO ESPATRIATI **141 MILA** CITTADINI ITALIANI"). Sotto, facoltativi: un verdetto breve (2–3 parole, 110–130 px, bianco: "UN RECORD ASSOLUTO") e una `card-nota` con la cautela.
- Pagina: **OGM p.6**, titolo con 1 tratto giallo: bianco – giallo – bianco. Corpo → verdetto breve (`format_text` 110 px, `font_weight bold`) o `delete_element`; gruppo CTA: `delete_element`.

### `numero-elenco` (da verificare)
Un dato che giustifica 2–4 misure.
- Titolo (oggetto ~95 px, giudizio heavy giallo ~118 px); numero heavy giallo ~200 px centrato, largo 750–800; corpo centrato 2–3 righe ~56 px; elenco 2–4 voci "•" a sinistra (~48 px) con **una parola-chiave gialla per voce**.
- Pagina: **OGM p.6**: titolo bicolore → titolo; corpo con 5 tratti gialli → elenco (`format_text list_marker`, un tratto giallo per voce, gli altri svuotati dall'ultimo); "Iscriviti e partecipa" (gruppo CTA: `ungroup_elements`) → numero (`format_text` 200, centrato); "per approfondire…" → corpo centrato; pillola: `delete_element`.

### `soglia` (da verificare)
Un passaggio "da X a Y".
- Titolo 2 + 2 righe (oggetto ~120 px, giudizio heavy giallo ~120 px).
- Riga-soglia heavy #ffd957 ~110–115 px, **una sola riga** larga 860–880 px, top ≈ 580, con "→" nello stesso font e spazio prima di "€".
- Didascalia bianca 40–42 px centrata 30 px sotto; poi ~180 px d'aria e il corpo 56–58 px.
- Pagina: **ddl p.2** come `numero`, con "senza basi" → soglia (`format_text` 112, `resize_element` 880, left 100).

### `requisiti` (da verificare)
Due condizioni (chi ne ha diritto), non un confronto: due cifre ~180 px affiancate (bianche o gialle) con didascalia bold ~40 px sotto ciascuna ("**75+** anni", "**<28.000 €** pensioni e trattamenti assistenziali lordi"). Mai nel font a mano.
- Pagina: **ddl p.2**: "una riforma" e "senza basi" → le due cifre (`resize_element` 480, `position_element` left 50 e 550, stessa top); etichette su nero → didascalie; kicker → titolo o `delete_element`.

### `confronto-2` (da verificare)
Verificata sui pubblicati Manovra s6–s7.
- **Valori entrambi gialli**, heavy ~150 px, in due colonne centrate a x ≈ 290 e ≈ 765.
- Etichette **sopra** in regular bianco ~46 px ("Italia", "Unione europea") oppure **sotto** in heavy bianco maiuscolo ~55 px ("ITALIA", "MEDIA OCSE").
- Separatore facoltativo: linea gialla verticale 3 px a x ≈ 538, alta ~210 px (`insert_shape`, §8).
- Variante **in scala**: il valore più alto ha un corpo maggiore (35% a 133 px contro 25% a 101).
- Didascalia "chi, cosa, anno" 32–36 px centrata sotto (con la fonte).
- **Scarto**: box giallo pieno ≈ 614×142 centrato, 45 px sotto la didascalia, numero nero heavy ~120 px + etichetta nera ~55 px su 2 righe ("PUNTI DI / DISTANZA"): `insert_shape` #ffd957 + una casella ricolorata in nero portata davanti (`layer_element front`).
- Corpo 2–3 righe ~52 px centrato in fondo.
- Pagina: **ddl p.2**: "una riforma" → valore A, "senza basi" → valore B (stesso corpo, `resize_element` 480, `position_element` left 50 / 550); etichette su nero → nomi e didascalia. Le etichette con evidenziatore nero non vanno sopra il box giallo.

### `barre-3` (da verificare)
2–3 valori nella stessa unità (pubblicati: Manovra s2, Bonus sanità s3).
- In alto la riga con unità e base ("Infermieri ogni 1.000 abitanti", 32–40 px).
- Barre larghe 125–150 px, **base comune**, altezza = H_max × valore / valore_max con H_max 220–300 px, **sempre da zero e proporzionali**. Linea di base bianca 3 px.
- Valore sopra la barra 58–70 px nel colore della barra; etichetta sotto ≥ 30 px bianca.
- Colori: tutte gialle (serie nel tempo), oppure Italia bianca e riferimento giallo.
- Fondo nero o pieno; corpo 40–56 px sotto.
- Costruzione: barre e linea con `insert_shape` (§8); testi dalle caselle di **ddl p.2** (2 valori + 3 etichette) o di bonus p.2. Con 3 valori e 3 etichette le caselle di una pagina non bastano: ripiego `righe-in-scala` o `confronto-3` a righe (sotto), segnalato nel piano.

### `righe-in-scala` (da verificare)
3 voci dal valore più piccolo al più grande (Manovra s8): una riga per voce, nome a x 108, valore giallo heavy a destra, **corpo del valore crescente** (~85 / 160 / 205 px). Didascalia bold 40 px sotto il titolo; corpo centrato ~52 px in fondo. Bandiere solo come immagini da Wikimedia (`insert_fill`).
- Pagina: tre caselle separate con tre `format_text` di corpo diverso (le 3 etichette di **ddl p.2**).

### `confronto-3` a righe (ripiego)
Pagina: **bonus p.2** (elenco condensato con 5 tratti gialli): una riga per valore, tratto giallo = valore, tratto bianco = etichetta ("0,07% ITALIA"); svuota i tratti in più dall'ultimo. Il riquadro introduttivo sopra → cosa si misura + anno + fonte.

### `timeline` (da verificare)
Misure del pubblicato "Bonus mamme" s2, fondo pieno.
- Titolo heavy ~95 px centrato, 2 righe (y 165–325).
- Colonna degli anni a sinistra (x 225–400, heavy ~75 px): tappa passata o attuale in **grigio #C8C8C0**, tappa futura o di arrivo in **giallo**.
- Colonna dei riquadri a destra (x 430–900, larghezza ~470, raggio ~16, bordo 3 px: grigio per la prima tappa, giallo per l'ultima). Nel riquadro: importo heavy ~90 px + unità regular ~40 px ("**60 €** al mese"), sotto 1–2 righe ~40 px.
- Tra i riquadri una freccia ↓ gialla ~40 px (è un elemento del diagramma, non una freccia di avanzamento).
- Sotto, la condizione o la platea in corpo 56 px centrato.
- Massimo 3 tappe.
- Pagina: **OGM p.4**: etichette evidenziatore gialle "NGT-1/NGT-2" (testo nero, ≤ 7–9 caratteri, tieni gli spazi di padding) → gli anni; card 1 e card 2 → le tappe; titolo con 2 tratti gialli → "IL BONUS SALE, / MA **A TAPPE**"; scritte a mano: `delete_element`. Ripiego: due paragrafi con l'anno in giallo all'inizio.

### Fonte
Agganciata alla didascalia del dato (stesso corpo, "· Fonte: …"). Se la slide non ha didascalia: riga "Fonte: …" a **34 px**, bianco ~75%, a sinistra (x 108) anche nelle slide centrate, nella fascia della nota a piè, sopra y 1280. Costruzione: protocollo §1 (eccezione `add_text`).

## 4. Ricette per testo, elenchi e note

### `testo-alto`
Titolo heavy (scala in `stile-caroselli.md` §4) + corpo. Pagine: **OGM p.6** (titolo bicolore + corpo con 5 tratti gialli; gruppo CTA: `delete_element`), **OGM p.3** (kicker serif + corpo + freccia), **bonus p.5** (titolo condensed + corpo con grassetti bianchi), **bonus p.3**.

### `corpo-tesi` (da verificare)
Corpo regular 56–60 px (fino a ~230 caratteri, 2–4 tratti in grassetto bianco) da y ≈ 180; sotto, a ~60 px, la tesi heavy maiuscola 80–90 px, 4–7 righe, con il giallo solo sulla parte che porta la svolta ("INTANTO LA **FUGA ALL'ESTERO DI GIOVANI**, … CONTINUA…"). Tesi/corpo ≥ 1,3.
- Pagina: **OGM p.6** con le caselle scambiate: corpo `position_element` top 160; titolo `position_element` top = fine del corpo + 60, `format_text` 80–90 px; gruppo CTA: `delete_element`.

### `tesi` (da verificare)
Nessun titolo. Corpo 58–64 px, 8–12 righe; a sinistra per un'argomentazione, centrato per una proposta; blocco centrato in verticale o in alto (top ≈ 200). Enfasi: un tratto giallo per richiesta o per paragrafo (massimo 3–4), oppure solo grassetto bianco.
- Pagine: **bonus p.4** (2 tratti gialli, ~480 caratteri), OGM p.6 senza titolo e senza CTA, OGM p.5 (solo grassetto).

### `serie` (da verificare)
3–5 slide consecutive che sviluppano le voci annunciate prima. Stessa struttura su tutte: titolo-voce heavy bianco ~85 px (2–4 righe, a sinistra, top ≈ 200, colonna ≤ 760 px) + corpo 60–64 px a sinistra, 7–9 righe, **1 solo tratto giallo** (2–5 parole). Titolo e corpo a 30–45 px.
- Variante `serie-numero` per la voce che contiene un dato: titolo centrato con il dato unitario, numero derivato giallo heavy ~165 px su 2 righe ("450.000 / TOTALI"), didascalia ~62 px, corpo ~44 px.
- Icona: l'emoji che l'utente ha scritto, una diversa per voce, come prima parola del titolo (`stile-caroselli.md` §7); altrimenti nessuna.
- Sfondi: alterna texture e foto; la stessa texture torna a distanza di una slide con ritaglio diverso.
- Pagina: **OGM p.6** senza gruppo CTA: titolo → `replace_text` (diventa tutto bianco), `format_text` 85, `resize_element` 760; corpo → `find_and_replace_text` con un tratto giallo, `format_text` 60–64 se ≤ 260 caratteri.

### `elenco`
3–5 voci brevi. Pagine: **bonus p.2** (elenco condensato con tratti gialli, ~150 caratteri), ddl p.2 (3 etichette su nero, anafora). Le voci dell'utente scritte con "- " o "1." perdono il segno (`stile-caroselli.md` §7).

### `elenco-titoletti` (da verificare)
Frase-guida (1 parola o 1 riga: "SERVONO", "LE PROPOSTE", "PER AVERE PIÙ CAPACITÀ DI CURA PER TUTTI BISOGNA") + **3 voci**; ogni voce = titoletto di 2–5 parole (≤ 30 caratteri) + dettaglio di 8–20 parole (≤ 120 caratteri). Totale ≤ ~480 caratteri. Il giallo sta **solo sui titoletti**. Fondo pieno o neutro. Voci distribuite a intervalli uguali.
- **a) etichette**: tutto centrato; titoletto bold nero 56–60 px su rettangolo giallo alto ~80 px; dettaglio regular 56 px bianco o crema; ~90 px tra le voci.
- **b) numerato**: quadratino giallo 60×60 con numero nero heavy ~50 px a x 78–138, linea gialla verticale 3–4 px che unisce i quadratini (`insert_shape`, §8); titoletto heavy bianco 80–90 px da x 150; dettaglio 46–56 px sotto.
- **c) card a zig-zag**: frase-guida bold ~62 px centrata; titoletti gialli allineati sx / dx / sx; sotto ogni titoletto una card bianca tratteggiata (testo nero ≥ 40 px).
- Pagina: **OGM p.6**: titolo → frase-guida ("COSA DEVE FARE L'**ITALIA**?" → "**SERVONO**", `format_text` 95 px); corpo con 5 tratti gialli → 3 tratti diventano i titoletti, ognuno seguito da "\n" + dettaglio nel tratto bianco successivo (svuota i tratti in più dall'ultimo, protocollo §5.1); gruppo CTA: `delete_element`. Variante con titoletti in grassetto bianco: **bonus p.5**.

### `card` (due card)
**OGM p.4** (2 card tratteggiate A/B + etichette NGT-1/NGT-2): card 1 ~110 caratteri, card 2 ~55; scritte a mano: `delete_element` per impostazione predefinita (il tratto "NGT" del titolo è in corsivo: svuotalo o riempilo con una parola che regge il corsivo).

### `card-nota` (da verificare)
Una card bianca, bordo nero tratteggiato, testo **nero** 46–50 px (bold per una cautela, regular per uno scenario), centrato, 3–4 righe, ~120–190 caratteri, subito sotto il titolo o il dato. Mai giallo dentro la card, mai sotto i 40 px.
- Quando: la precisazione fa parte del ragionamento (`stile-caroselli.md` §11) oppure uno scenario concreto ("Un anziano torna a casa dall'ospedale…").
- Pagina: **OGM p.4**: titolo bicolore → titolo o dato; card 1 (827×263, 56 px, ~110 caratteri; con `format_text` 46 px ~170) → la precisazione; card 2, etichette e scritte a mano: `delete_element`.

### `nota-piè` (elemento, da verificare)
Regole in `stile-caroselli.md` §11: 34 px regular, bianco ~75% (#C8C8C8), sopra y 1280, ≤ 4 righe, senza simboli, una per slide.
- Costruzione: `add_text(page_id, testo, left:108, top:<1270 − altezza>, width:864)` poi `format_text(font_size:34, color:"#C8C8C8", text_align:"start" o "center", line_height:1.1)`. Rileggi l'altezza restituita e risali se il fondo supera y 1280.
- Esempio (caso 09, slide 4): `numero-nel-titolo` "IN TUTTO, NEL 2024 SONO ESPATRIATI **141 MILA** CITTADINI ITALIANI" + "UN RECORD ASSOLUTO"; `card-nota` "Nel 2025 gli espatri sono stati 109 mila. Questo però non significa…" (senza `**`); `nota-piè` "Parte dell'aumento del 2024 è probabilmente dovuto alle nuove sanzioni…" (senza `**`, senza "Nota:" perché nomina già il suo oggetto).

### `pillola-domanda` (elemento, da verificare)
Domanda-ponte di ≤ 25 caratteri in fondo alla slide, risolta dalla slide successiva ("CHI PASSA A MEDICARLO?"): rettangolo pieno nero o verde petrolio, raggio ~40, largo ~880, alto ~150; testo bianco heavy 80–95 px centrato; finisce entro y 1280.
- Pagina: un'etichetta su nero di **ddl p.2** (70,8 px bold, evidenziatore nero nativo) con `resize_element` 880.

### `ponte` (elemento, da verificare)
Annuncio di una `serie` di ≥ 3 slide, in basso a destra nella slide che la precede: heavy giallo 44–48 px, maiuscolo, 2 righe, allineato a destra (fine testo x ≈ 935, top ≈ 1180), seguito da "→". **Uno per carosello**, mai in copertina, solo se l'utente l'ha scritto.
- Pagina: "Iscriviti e partecipa" di OGM p.6 → `replace_text` "COSA VIENE\nCONTESTATO →", `format_text` 44, `text_align end`, `resize_element` 420, `position_element` left 560 top 1180; resto del gruppo CTA: `delete_element`.

### `pillole` (elemento)
3 categorie brevi (1–3 parole: esclusi, beneficiari): le 3 etichette su nero di **ddl p.2**, con una piccola etichetta sopra ("Restano fuori", ~30 px).

### Altri layout dei pubblicati (solo su richiesta o con materiale dell'utente)
- `domanda-etichette`: domanda a due alternative su etichette gialle con testo nero, parole-ponte a mano (NATO s3). Pagina: OGM p.4 (etichette NGT → alternative; scritte a mano → "RISCHIAMO di", "MA").
- `elenco-strisce`: 2 obiettivi su strisce di carta strappata con testo nero (NATO s4). OGM p.8 e p.9 sono nascoste: ripiego `elenco-titoletti`.
- `ritratto`: persona scontornata in basso + titolo e citazione: **solo con la foto dell'utente** (`remove-background` + `insert_fill`), fondo pieno scurito finché il bianco ha contrasto ≥ 4,5:1.

## 5. Chiusura

Regole complete in `chiusura-cta.md`.

### `cta-fusa`
Ultima slide di contenuto + blocco CTA nella stessa pagina, costruita sul modello `DAHbZG4u9gU` p.2.
- **Frase breve** (≤ ~120 caratteri, anche due frasi): commento → `replace_text`, `resize_element` 864, `position_element` left 108 top ≈ 540, `format_text` 58–62 px, `text_align center`, `font_weight bold`, `line_height` 1.1, massimo 5–6 righe (fascia y 520–910); slogan → `delete_element`. Se la frase ha un'introduzione ("Lo vediamo nelle notizie degli ultimi giorni:"), introduzione e frase chiave restano nella stessa casella (il grassetto parziale va fatto a mano: segnalalo).
- **Testo medio** (120–350 caratteri, titolo compreso): commento `resize_element` 864, `position_element` top 140, `format_text` 50–56 px (minimo 48); lo slogan prende il titolo o il verdetto dell'utente (spostato in alto) oppure si elimina. Il contenuto finisce sopra y 930.
- Blocco CTA invariato (y 995–1277). Se il contenuto non entra, il gruppo CTA può scendere all'~80% e salire a top ≈ 950. Mai testo che invade la CTA.
- Senza titolo se l'ultima slide è una sintesi.

### `cta`
Solo il blocco CTA: modello p.2 con commento e slogan eliminati (`delete_element`), oppure con commento + slogan dell'utente quando la sua sintesi si divide da sola in contesto + verdetto (formula J). Sfondo della famiglia visiva o foto di un evento ORA! fornita dall'utente.

## 6. Ritmo

- **Mai più di 3 slide consecutive dello stesso tipo**; la terza solo se cambiano lo sfondo e la lunghezza del titolo. Eccezione: una `serie` di 3–5 slide parallele (il ritmo lo danno lo sfondo alternato e la prima voce in variante).
- **Slide dense consecutive** sono ammesse senza una `leggera` se ognuna ha ≤ 45 parole e un layout diverso dalla precedente (Manovra pubblicata: 7 slide dati di 28–38 parole, 7 layout). Una `leggera` serve quando le slide dense superano le 45 parole o ripetono il layout, e comunque da **6 slide dense in su**.
- **Caroselli costruiti con una sola pagina di template** (es. 5 × OGM p.6): alterna almeno tre impaginazioni (`testo-alto` con barra gialla; `testo-centro` con fondo diverso; sintesi senza titolo a metà pagina).
- **Spostare il blocco**: per `testo-basso` e `testo-centro` calcola l'altezza del blocco (titolo + corpo) e `position_element` di tutte le caselle dello stesso offset; il blocco finisce sopra y 1260.
- **Slide `leggera`**: **OGM p.1** (titolo 148 px; germoglio: `delete_element`) oppure la casella del titolo di **bonus p.5** a 85–100 px con il corpo eliminato, oppure una sola frase grande su **OGM p.6** con il corpo eliminato.
- **Alternare gli sfondi**: con 3+ slide di testo di fila, alterna neutro → foto di enfasi → neutro (o fondi pieni diversi). La stessa pagina di template non va usata due volte di fila se il blocco di testo non cambia posizione.
- **Controllo dopo la costruzione**: scrivi il **layout effettivo** di ogni pagina guardando le miniature, non quello del piano. Se 3 consecutive risultano uguali, cambia quella di mezzo prima del commit.

## 7. Titoli dal testo continuo

Con l'**input continuo**, ogni slide densa ha un titolo preso dalle parole dell'utente:
1. se il paragrafo inizia con una frase breve (≤ ~45 caratteri) che enuncia il punto, quella frase diventa il titolo: prima parte bianca (l'oggetto), seconda parte gialla (il giudizio);
2. altrimenti usa come titolo la parte della prima frase che contiene il punto, **senza cambiare parole né ordine**, e lascia il resto nel corpo;
3. segnala nel piano ogni titolo ricavato così.

Eccezioni: le slide `tesi` (la nostra posizione, la proposta "Vogliamo…", la conseguenza finale) e la sintesi finale restano senza titolo.

Con l'**input diviso** una slide senza titolo resta senza titolo (`stile-caroselli.md` §5).

Mai inventare titoli con parole che l'utente non ha scritto, salvo la copertina proposta (regole proprie).

## 8. Elementi grafici ammessi

La skill non inventa layout con forme e testi liberi: scrive nelle caselle dei template. Eccezioni ammesse (piccole, misurabili, sempre segnalate nel piano):
- `add_text`: solo la riga **Fonte** e la **nota a piè** (protocollo §1);
- `insert_shape`: barra gialla verticale (~8 px a x ≈ 56), velo nero dietro il testo, **barre e linea di base dei grafici**, **separatore** dei confronti, **box giallo** dello scarto, **quadratini numerati** di `elenco-titoletti`, **fondo pieno** a tutta pagina (`layer_element back`, sopra la cornice foto o al suo posto). Tutte "(da verificare)", tranne barra gialla e velo.

Per i layout che queste eccezioni non coprono bene (tre barre con etichette, timeline a 3 tappe, pillole), il team può creare un design **"Modello pagine v3"** con le pagine già pronte, da usare come sorgente di `merge-designs` come il modello CTA (`SKILL.md` §1). Finché non esiste, si usano le ricette sopra o il ripiego.

---

## Checklist finale

- [ ] Colonna Layout compilata; mai più di 3 slide consecutive dello stesso tipo (salvo `serie`); layout effettivo controllato sulle miniature.
- [ ] Ogni numero chiave impaginato con un tipo dati, come testo più grande della slide, con didascalia e fonte; slide dati su fondo pieno o neutro.
- [ ] Proposte in `elenco-titoletti` quando sono 2–4 voci con titoletto.
- [ ] Note e precisazioni in `card-nota` o `nota-piè`, senza simboli e senza giallo.
- [ ] Nessuna pagina OGM p.7–p.11.
- [ ] Con input continuo, ogni slide densa ha un titolo dalle parole dell'utente (salvo `tesi` e sintesi finale).
