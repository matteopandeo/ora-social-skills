# Stile copertine reel ORA! — riferimento completo

Indice: 1. Griglia e zone · 2. Livelli · 3. Tipografia · 4. Schemi di titolo con esempi · 5. Forme gialle · 6. Elementi fissi · 7. Esempi costruiti nel template · 8. Checklist finale

Riferimento visivo: "MATRICE copertine reel ORA – definitive" (`DAHaQONCGZY`, 64 copertine dell'utente). Colore giallo ORA: **#ffd957**.

---

## 1. Griglia e zone (pagina 1080×1920)

```
y    0 ┌──────────────────────┐
       │  BANDA VUOTA (240)   │  ← tagliata dalla griglia profilo IG
y  240 ├──────────────────────┤ ┐
       │                      │ │
       │   ZONA TITOLO        │ │ metà alta del 1080×1440
       │   titolo centrato    │ │ (centro ≈ y 600)
       │                      │ │
y  960 ├──── metà ────────────┤ │ ← sommità della testa della persona
       │                      │ │
       │   PERSONA            │ │ metà bassa: mezzo busto
       │   (logo a y 1576)    │ │
y 1680 ├──────────────────────┤ ┘
       │  BANDA VUOTA (240)   │  ← tagliata dalla griglia profilo IG
y 1920 └──────────────────────┘
```

- Le bande 0–240 e 1680–1920 restano vuote di contenuti. Lo sfondo, la forma gialla e il corpo della persona possono proseguire sotto, ma testo e logo no.
- Il titolo è centrato verticalmente nella fascia 240–960 e orizzontalmente sulla pagina.
- La persona è a mezzo busto, con la sommità dei capelli intorno a y 900–960. L'ultima riga del titolo può essere coperta *di pochissimo* (10–20 px, solo il bordo della casella o il riempimento) per dare profondità, ma le lettere devono restare leggibili.

## 2. Ordine dei livelli (dal basso verso l'alto)

1. Foto di sfondo a tutta pagina: rect con fill immagine, ridimensionata e ritagliata per coprire 1080×1920.
2. Alone scuro radiale dietro la persona: asset `MAG_O5VR_1I`, 1667.7×1667.7, top 644.77, left −293.85.
3. Sfumatura laterale: asset `MAFvW5ALujQ`, 2203.7×1229.5, rotazione −66.2°, opacità 0.86, top −61.8, left −801.6.
4. Forma gialla (gruppo).
5. **Ombra circolare dietro al titolo**: asset `MAGST1YpLwo` ("Black Gradient Shadow", lo stesso usato dietro a "ELETTORALI" nella copertina di Boldrin), circa 1150×1030 centrata sul blocco del titolo, opacità 0.85. Serve soprattutto a staccare le etichette gialle dalla forma gialla sottostante, perché altrimenti si confondono, e a rendere leggibile il testo bianco sugli sfondi chiari.
6. **Ombra dietro alla persona**: asset `MAG_O5VR_1I` ("Round Soft Shadow"), circa 1150×1150 centrata su testa e spalle, opacità 0.75, *sopra* la forma gialla e *sotto* la persona, così la stacca dallo sfondo e dalla forma.
7. Frase d'attacco in Spline Sans (bianca), sopra le ombre (mai sotto un'ombra scura).
8. Etichette gialle (Spline Sans con riempimento).
9. **Keyword in Poppins Black.** Sta davanti alle scritte in Spline Sans, così la sua ombra sfuma sulla particella sopra e le toglie peso.
10. Persona scontornata, davanti al titolo, così le righe basse possono passarle leggermente dietro.
11. (Opzionale) sfumatura in basso: `MAFvW5ALujQ` ruotata di circa −165°/174°, opacità 0.86.
12. Logo ((ORA!)), sempre in cima.

Per riordinare con `layer_element`: inserisci prima le ombre (`insert_fill` le mette in cima), poi porta "front" gli elementi in quest'ordine: frase d'attacco → etichette → keyword → persona → logo.

## 3. Tipografia

| Ruolo | Font | Peso | Colore | Corpo tipico | Interlinea | Spaziatura | Note |
|---|---|---|---|---|---|---|---|
| **Keyword** | Poppins Black (`YAFdJjbTu24,1`) | heavy | #ffffff | 138–210 px, regolato per riempire quasi tutta la larghezza | **0.8** | 0 | MAIUSCOLO, 1–2 parole, è il cuore emotivo |
| **Frase d'attacco** | Spline Sans (`YAGdS-jzDEo,0`) | bold | #f1f1f1 | 84–108 px (mai sotto ~80: diventa illeggibile) | **0.84** | −0.02 | minuscolo, sopra (o sotto) la keyword |
| **Etichetta gialla** | Spline Sans | bold | #000000 su riempimento #ffd957 | ~75–104 px | 1.2 su una riga, **1.1 su più righe** | 0 | minuscolo; **spazio iniziale e finale** su ogni riga; **rotazione −0,5°**; più righe = **una sola casella** con a capo |

- **Mai due etichette gialle impilate in caselle separate**: il riempimento della casella sopra copre quella sotto. Usa una casella unica con a capo e interlinea 1.1 (es. " basta leggi elettorali \n su misura "). Etichette affiancate sulla stessa riga vanno bene solo se non si toccano.
- **Margini laterali: almeno ~80 px per lato.** Nessuna parola, etichetta o virgoletta deve toccare il bordo. Se la keyword è troppo larga, riduci il corpo (es. POPOLARI 209 → 180, PAGANO DI PIÙ 138 → 118, IMMOBILIARE 128 → 118). Le virgolette gialle stanno dentro il margine e non toccano le lettere.
- **Interlinea: sempre meno di quanto sembri giusto.** Le caselle di testo si sovrappongono di circa il 20–25% della loro altezza (es. frase d'attacco → keyword: circa −20 px; keyword → etichetta: circa −60 px). Il titolo deve leggersi come un unico blocco compatto.
- Allineamento: centrato.
- **Keyword su più righe con lettere accentate** (È TUO!, CITTÀ, PIÙ…): non usare un'unica casella con a capo, perché con interlinea 0.8 l'accento si fonde con la riga sopra. Usa **una casella Poppins per riga**, una sopra l'altra, e metti la riga con l'accento su un livello superiore, così la sua ombra la stacca dalla riga precedente. L'interlinea non cambia: top della riga n+1 = top della riga n + dimensione × 0.8 (a 210 px: +168). Per avere due caselle Poppins parti da una copertina che ne ha già due (es. Pagotto "GENERE"/"PROBLEMA", Graziani "GOVERNO MELONI"/"PIÙ IMPOSTE"). Le caselle che arrivano da un gruppo vanno prima separate con `ungroup_elements`. Ricorda anche di uniformare la spaziatura tra lettere, che non si può cambiare via API (es. PROBLEMA ha −0.05): scegli caselle con la stessa spaziatura oppure segnala la differenza.
- **La riga più alta del titolo non va troppo vicina alla banda superiore**: tienila almeno a y ≈ 340. Se il titolo è lungo, ingrandisci e compatta invece di salire. Meglio un titolo leggermente sotto il centro della fascia 240–960 che una riga piccola schiacciata in alto.
- Le virgolette “ ” (citazioni) e la & sono gialle.
- Mai creare titoli con `add_text`: il font sarebbe quello predefinito. Si parte sempre da caselle esistenti già formattate.

## 4. Schemi di titolo, con esempi reali

Notazione: `minuscolo` = frase d'attacco bianca, **MAIUSCOLO** = keyword Poppins, `[ ... ]` = etichetta gialla. Ogni riga dell'esempio corrisponde a un a capo reale. Si va a capo dove cambia il senso, in pezzi di 1–4 parole.

**A — attacco + KEYWORD + etichetta** (il più usato)
```
bisogna creare          vietare i             il settore
UNIVERSITÀ              SOCIAL                AUTOMOTIVE
[professionalizzanti]   [ai minori?]          [europeo]
                                              [sta morendo?]
matrimonio              bisogna parlare dei   lavorare di più
EGUALITARIO             PROBLEMI              NON CONVIENE
[le evidenze sono chiare] [concreti]          [il sistema penalizza le donne]
```
**B — etichetta + KEYWORD (+ coda)**
```
[aumentare i]     [rimpatri]     [superare la legge]   [valutare] gli
MILITARI          PANACEA?       BOSSI-FINI            INSEGNANTI
per le strade?
```
**C — KEYWORD + etichetta**
```
STRADE SICURE      BASTA          VOTO           CARO CARBURANTI
[serve davvero?]   [ipocrisia]    [sedicenni]    [il governo]
                                                 [ci casca ancora?]
```
**D — alternato (etichetta / KEYWORD / etichetta / KEYWORD)**
```
[con il]          [i due]               le quote di
GOVERNO MELONI    POLLAI                GENERE
[paghi]           [sono una] [presa in giro]   [nascondono] [il vero]
PIÙ IMPOSTE                             PROBLEMA
```
**E — domanda o sospeso**
```
[La Germania] [riforma]      sul
[le pensioni]                DEBITO COMUNE
E L'ITALIA?                  [sono tutti d'accordo]
                             MA…
```
**F — citazione** (virgolette gialle prima della keyword)
```
“IRAN
sospenderei gli aiuti militari a Israele
```

Regole di scrittura: la keyword è la parola che ferma lo scroll (nome, concetto, numero); il resto è minuscolo e colloquiale; le domande retoriche sono frequenti ("serve davvero?", "e la politica?").

## 5. Forme gialle (copiare, mai inventare)

Tutte sono un **gruppo** formato da una fascia in basso e da un elemento grande ruotato, colore #ffd957, senza bordo.

**Forma 1 — "a punte"** (usata in Ballicu, Bertonelli, slide 1 e 2 del template)
- fascia: path `M0 0H64V64H0z`, viewBox 64×64, 1671.67×391.12, top 1808.13, left −269.23, rotazione 0
- quadrato: path `M0 0H64V64H0z`, 1354.79×1354.79, top 1064.06, left −141.32, **rotazione 28.68°**
- variante (reel_tematici): quadrato a 22.17°, fascia e gruppo ruotati di −6.51°, gruppo top 892.6

**Forma 2 — "badge ondulato"** (Graziani, Savi, Batini, Famularo, Merigliano)
- fascia: 1671.67×391.12, top 1680, left −269.23
- badge a 24 punte: path `M32,0L38.9,6.3L48,4.3L50.8,13.2L59.7,16L57.7,25.1L64,32L57.7,38.9L59.7,48L50.8,50.8L48,59.7L38.9,57.7L32,64L25.1,57.7L16,59.7L13.2,50.8L4.3,48L6.3,38.9L0,32L6.3,25.1L4.3,16L13.2,13.2L16,4.3L25.1,6.3Z`, viewBox 64×64, **cornerRounding 76**, 1354.79×1281.06, top 935.93, left −141.32, **rotazione 13.14°**

Altre forme presenti nella matrice (stella a punte larghe, triangolo laterale, onda): prima di usarle, leggi la copertina corrispondente in sola lettura e copiane i parametri.

## 6. Elementi fissi

- **Logo** ((ORA!)): asset `MAG0kt1aasU`, top **1576.46**, left **428.08**, **216×66.01**. Non si sposta e non si ridimensiona mai.
- Le versioni locali del logo (es. "ORA! Sardegna") si usano solo se l'utente lo chiede.

## 7. Catalogo slide del template `DAHaQI4a_b8` (scegli da qui)

Per ogni nuovo post: scrivi il titolo, identifica la struttura, prendi la slide con la stessa struttura, copia **quella pagina** e sostituisci testi, foto e persona. La forma gialla viene con la slide (serve solo a variare il feed).

| # | Struttura del titolo | Esempio nel template | Lunghezza | Forma | Quando usarla |
|---|---|---|---|---|---|
| 1 | attacco bianco + KEYWORD + etichetta (1 riga) | il caro / **AFFITTI** / [svuota le università] | media | punte | schema base: tema + parola forte + conseguenza |
| 2 | attacco lungo + KEYWORD su 2 righe (2 caselle) + etichetta su 2 righe | legge di iniziativa popolare / **IL VOTO / È TUO!** / [basta leggi elettorali / su misura] | lunga | punte | slogan di 2–3 parole con contesto prima e dopo; keyword accentate |
| 3 | [etichetta] + KEYWORD enorme + coda bianca | [ridurre le] / **TASSE** / sul lavoro? | corta | ondulata | proposta o domanda breve con keyword di 1 parola corta |
| 4 | KEYWORD su 2 righe + etichetta-domanda | **CASE / POPOLARI** / [chi le costruisce?] | media | ondulata | keyword di 2 parole + domanda retorica |
| 5 | alternato [etichetta] / KEYWORD 2 righe / [etichetta] / KEYWORD | [con questa] / **LEGGE DI / BILANCIO** / [i giovani] / **PAGANO DI PIÙ** | lunga | ondulata | frase completa con soggetto e conseguenza entrambi forti |
| 6 | KEYWORD secca gigante + etichetta corta | **ZERO** / [crescita] | cortissima | nessuna | 2 parole, impatto massimo (variante senza forma) |
| 7 | [etichetta] + KEYWORD + etichetta su 2 righe | [i nuovi] / **DAZI** / [colpiscono / chi esporta] | media | stella | keyword corta seguita da una frase-conseguenza |
| 8 | etichetta su 2 righe + KEYWORD-domanda | [La Spagna cresce / del 3%] / **E NOI?** | media | punte (variante ruotata) | confronto: fatto altrui + domanda su di noi |
| 9 | prefisso bianco piccolo attaccato alla KEYWORD + etichetta | il **RISIKO** / [delle banche] | corta | stella | articolo/preposizione + parola chiave ("il", "la", "gli") |
| 10 | attacco + KEYWORD lunga (1 parola) + etichetta su 2 righe | il mercato / **IMMOBILIARE** / [italiano / è bloccato?] | lunga | ondulata | keyword di 9–12 lettere + domanda |
| 11 | KEYWORD + etichetta + citazione tra virgolette gialle | **GIOVANI** / [precari] / “**SENZA FUTURO**” | media | ottagono | definizione o etichetta citata, tono polemico |

Note di costruzione ricorrenti:
- Sfondo: casella a tutta pagina 1080×1920 (o 1440×1920 con left −180 per foto 3:4), `update_fill` + `crop_media`.
- Persona segnaposto: 860×1311 (left 110, top 915) oppure 1100.7×1391 (left −12, top 935), con la testa intorno a y 940–960.
- Ombra titolo `MAGST1YpLwo` 1150×1030 centrata sul titolo (top ≈ 95–140), opacità 0.85; ombra persona `MAG_O5VR_1I` 1150×1150, top 880, opacità 0.75.
- Dopo aver inserito le ombre, porta "front" in quest'ordine: attacco → etichette → keyword → persona → (sfumatura bassa) → logo.
- Se la slide di base ha un'ombra grande propria sopra la keyword (es. `MAG-IX_smj4`), spostala in fondo, altrimenti la keyword diventa grigia.

## 8. Checklist finale (prima del commit)

- [ ] Niente testo né logo nelle bande 0–240 e 1680–1920
- [ ] Titolo centrato tra 240 e 960, compatto, senza spazi vuoti tra le righe
- [ ] Keyword in Poppins Black e tutto il resto in Spline Sans (le caselle derivano da quelle del template)
- [ ] Etichette con spazi iniziali e finali e rotazione −0,5°
- [ ] Keyword davanti alle scritte Spline, persona davanti al titolo, logo in cima
- [ ] Testa intorno a y 960; eventuale sovrapposizione col titolo minima e leggibile
- [ ] Forma gialla copiata da una forma esistente
- [ ] Ombra circolare dietro al titolo: le etichette gialle non si confondono con la forma gialla
- [ ] Ombra morbida dietro alla persona, che si stacca da sfondo e forma
- [ ] Nessuna etichetta gialla impilata in caselle separate (più righe = una casella, interlinea 1.1)
- [ ] Margini laterali ≥ ~80 px per tutti i testi e le virgolette
- [ ] Nessun accento nascosto: le keyword accentate su più righe stanno in caselle separate
- [ ] Il design si trova nella cartella post prodotti (o in quella indicata dall'utente)
- [ ] Frase d'attacco non troppo in alto (top ≥ ~340) e abbastanza grande da leggersi
- [ ] Logo a 1576.46 / 428.08, 216×66.01
- [ ] Sfondo che copre tutta la pagina; se troppo chiaro o nitido, segnalalo (le copertine ORA hanno sfondi scuriti o sfocati)
