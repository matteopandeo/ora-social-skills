# Kit campagna "IL VOTO È TUO!"

Indice: 1. Quando si usa · 2. Cosa prevale sulle regole standard · 3. Il modello Canva · 4. Formato e griglia · 5. Colori · 6. Font e scala · 7. Elementi fissi · 8. Le pagine-tipo · 9. Chiusura e CTA · 10. Visual · 11. Errori da evitare · Checklist

> Stato: **in attesa del design-modello del team** (§3). Finché l'ID non è qui, la skill non imita la campagna: fa un carosello standard e lo dice.

Fonte: 4 caroselli ufficiali della campagna (novembre–dicembre 2026), misurati a 1080 px di larghezza. Riferimento principale: "Il voto è tuo! o almeno dovrebbe" (post fissato, 2.157 like). Controesempio: "La partita elettorale non è alla pari" (680 like, fuori sistema).

## 1. Quando si usa
- L'utente nomina la campagna ("Il voto è tuo", legge di iniziativa popolare sulla legge elettorale, raccolta firme), oppure il testo parla di capilista bloccati, liste bloccate, firme per presentare le liste o controllo preventivo della Corte sulla legge elettorale.
- Nel piano chiedi conferma: "È un carosello della campagna Il voto è tuo? Lo faccio con il kit della campagna (4:5, senza logo ORA!)."
- **Serve il design-modello della campagna** (§3). Se l'ID non è ancora in questo file, chiedilo al team prima del piano. Senza modello **non** si imita la campagna con le pagine standard: proponi un carosello ORA! standard e dillo chiaramente.

## 2. Cosa prevale sulle regole standard
In modalità campagna valgono le regole di questo kit al posto di quelle standard su questi punti:

| Tema | Standard v3 | Campagna |
|---|---|---|
| Formato | 3:4 (1080×1440) | **4:5 (1080×1350)**, come il modello |
| Logo | (((ORA!))) in basso al centro | **logo-adesivo "IL VOTO è TUO!"**; il logo ORA! non compare |
| Fondo e testo | testo bianco su foto o fondo scuro | **testo nero #231F1E su bianco**; copertine e chiusura su **giallo pieno** |
| Giallo | accento del testo (titoli, tratti) | **fondo** (copertina, chiusura) e **quadratini**; mai testo giallo su bianco |
| Palette | giallo unico accento | giallo + **corallo #FF8C7A** (fasce, bottoni) + nero caldo |
| Frecce | vietate | **freccia → del modello** in basso a destra sulle slide interne; → in fine riga nella fascia di copertina |
| Numerazione | nessun contatore | **quadratino giallo numerato** = numero della proposta o del passaggio (mai il numero di pagina) |
| Chiusura | blocco CTA `DAHbZG4u9gU` p.2 | **chiusura della campagna** (adesivo + bottone corallo + URL) |
| Link | solo nelle note del relatore | **`ora-italia.it/ilvotoetuo`** sulla chiusura; link istituzionali (`firmereferendum.giustizia.it`) nei tutorial |

Restano invariate: piano approvato, testo dell'utente intatto, pulizia del Markdown, fonti per ogni numero, niente segnaposto, due copertine (pagine 1 e 2), controllo delle miniature, pagine nascoste, design di servizio da mettere nel cestino.

## 3. Il modello Canva
- Design "Modello campagna – Il voto è tuo" (design normale, non brand template): **ID: [da chiedere al team]**. Si usa come sorgente di `merge-designs`, come il modello CTA, e non si modifica mai.
- Pagine che deve contenere (il team le prende dai caroselli pubblicati):
  1. copertina "sagoma" (giallo, adesivo grande, testo su sagoma con ombra diagonale, fascia corallo);
  2. copertina "foto/illustrazione" (adesivo in alto, parola su strappo di carta, etichetta ruotata);
  3. proposta numerata (bianco, quadratino, titolo su 2 righe, corpo);
  4. tutorial A (titolo su 1 riga, testo a sinistra, una cornice screenshot a destra);
  5. tutorial B (testo sopra, due cornici screenshot affiancate);
  6. riepilogo a 5 voci con filetti;
  7. chiusura (adesivo grande, sottotitolo, bottone corallo, URL).
  Facoltativa: problema/soluzione, solo se il team la ridisegna dentro il sistema (§8.6).
- L'adesivo, la sagoma con ombra diagonale e lo strappo di carta **non si costruiscono via API**: si prendono solo dalle pagine del modello. La skill sostituisce testi e immagini nelle caselle.
- Nota storica: il template di sistema "Il voto è tuo" dell'account era segnato come vecchio. Usalo solo se il team conferma che è il modello attuale.

## 4. Formato e griglia (1080×1350)
- Margini del corpo: x 140 → 940 (colonna ≈ 800). Titoli centrati, larghi fino a x 147–937.
- Quadratino del numero: 75×75, centrato (x 502–577), y 76–151.
- Titolo: da y ≈ 186; corpo subito sotto (stacco ≈ 45 px), da y ≈ 450.
- Adesivo piccolo: 115×108, centrato (x 482–597, y 1176–1284). Niente testo sotto y 1150.
- Freccia: 29×27, x 916–945, y 1260–1287.
- Riepilogo: unica pagina con testo a x 70–1010.

## 5. Colori (stimati sui pubblicati)
| Uso | Colore |
|---|---|
| Giallo dei fondi e dei quadratini | #FFD957 (giallo ORA!; misurato #FFD959–#FFDB60) |
| Nero di testo, sagome e adesivo | **#231F1E** (nero caldo, non #000000) |
| Bianco dei fondi delle slide interne | #FFFFFF |
| Corallo di fasce e bottoni | **#FF8C7A** |
| Testo secondario su giallo o corallo ("CAMPAGNA PER UNA LEGGE…") | nero al 55–60% (≈ #8C7A3A su giallo, ≈ #92534F su corallo) |
| Filetti del riepilogo | #DDDDDD |
| Solo copertine con illustrazione | sfumatura oro-oliva #675724 → #C9A73A; etichetta rosso corallo #FF575D |
Vietati nella campagna: il rosso #E50714, le emoji colorate, il blu #193267 e la palette secondaria v3.

## 6. Font e scala
- **Titoli, numeri, etichette, testo dei bottoni**: condensed heavy maiuscolo nero (probabilmente il condensed della casa `YACgEcYqQ-A`; da verificare sul modello).
- **Corpo, sottotitoli, URL**: grotesque **esteso** semibold o bold, nero. È diverso dal grotesque standard: va preso dal modello.
- **Testo su sagoma** (copertina): heavy esteso maiuscolo bianco con contorno nero.

| Elemento | Corpo | Interlinea |
|---|---|---|
| Titolo della proposta (2 righe) | ≈ 130 px | 0,9–0,95 |
| Titolo del tutorial (1 riga) | ≈ 115 px | — |
| Numero nel quadratino | ≈ 80 px | — |
| Corpo | ≈ 56 px (52–58) | ≈ 1,28 |
| Riepilogo: titoletto / dettaglio | ≈ 55 / 42 px | 1,2 |
| Sottotitolo di chiusura | ≈ 50 px, centrato | 1,25 |
| URL di chiusura | ≈ 56 px, sottolineato | — |
- Capienza: 40–55 parole di corpo per slide (≤ 330 caratteri); titolo ≤ 2 righe, ≤ 22 caratteri per riga.

## 7. Elementi fissi
- **Adesivo "IL VOTO è TUO!"**: lettere condensed bianche, "è" minuscola, contorno nero spesso e ombra estrusa nera verso il basso. È un'immagine del modello: non si ridisegna, non si ridimensiona sulle pagine interne, non si ricolora.
- **Quadratino numerato**: giallo pieno, numero condensed nero. Numera le **proposte** (1–5) o i **passaggi** di un tutorial (1–N). La copertina non si numera. Una slide che non è una proposta o un passaggio (per esempio il riepilogo) non ha quadratino.
- **Freccia →**: piccola, nera, in basso a destra, su tutte le slide interne tranne l'ultima prima della chiusura. È un elemento della pagina del modello: non si digita e non si aggiunge alle copertine.
- **Fascia corallo di copertina**: a sinistra "CAMPAGNA PER UNA LEGGE / DI INIZIATIVA POPOLARE" (fisso), a destra l'invito ("scopri le **5 PROPOSTE** →", "COME FIRMARE ONLINE →"), al massimo 30 caratteri, con il numero in grassetto.

## 8. Le pagine-tipo
1. **Copertina "sagoma"** (formula X, `copertine-e-visual.md` §3): adesivo grande e riga ironica breve accanto ("o almeno dovrebbe."); al centro un imperativo ("FIRMA ORA!", ≤ 3 parole) oppure una tesi breve (≤ 20 parole; il pubblicato ne ha 30 ed è al limite); fascia corallo con l'invito.
2. **Copertina "foto/illustrazione"** (parola su strappo di carta + etichetta ruotata): parola-chiave su strappo di carta ("BLOCCATI") sotto una parola grotesque bianca ("Capilista"), etichetta ruotata con il perché (≤ 45 caratteri). Immagine dell'utente o illustrazione senza persone reali riconoscibili.
3. **Proposta numerata**: quadratino + titolo-slogan in 2 righe ("NO ALLE LEGGI / ELETTORALI SU MISURA") + corpo con la misura e il beneficio. Una proposta per slide, tutte uguali (`serie`).
4. **Tutorial**: quadratino del passaggio + titolo-azione su 1 riga ("ACCEDI AL PORTALE", "SPID O CIE") + istruzione breve; screenshot **dell'utente**, con i dati personali sfocati; i pulsanti da premere vanno tra « » ("seleziona «ACCEDI»").
5. **Riepilogo**: titolo-domanda + 5 voci (quadratino, titoletto ≤ 28 caratteri, dettaglio ≤ 70) separate da filetti.
6. **Problema/soluzione**: solo con una pagina ridisegnata nel sistema (fondo bianco, adesivo in basso, condensed + esteso). Etichette "IL PROBLEMA" / "LA NOSTRA SOLUZIONE" su quadratino o pillola corallo/gialla, **senza emoji**.
7. **Chiusura**: §9.

Arco tipico: copertina → (contesto) → 3–6 slide in serie → (riepilogo) → chiusura. Da 6 a 10 slide.

## 9. Chiusura e CTA
- Si usa la pagina di chiusura del modello, non `DAHbZG4u9gU`.
- Testi fissi: adesivo, sottotitolo "E devono esserlo anche le sue regole." (cambia solo se l'utente lo chiede), URL `ora-italia.it/ilvotoetuo`.
- Bottone: "SOSTIENI L'INIZIATIVA" (carosello di proposte o tutorial) oppure "SCOPRI LA CAMPAGNA E COME SOSTENERLA" (carosello introduttivo). Un altro testo solo se lo dà l'utente.
- "DAL LINK IN BIO" al posto dell'URL solo se l'utente lo chiede.

## 10. Visual
- Le slide interne non hanno foto: fondo bianco e solo tipografia.
- Copertina con immagine: foto dell'utente, oppure un'illustrazione senza persone reali riconoscibili. Mai giudici, politici o elettori "verosimili" generati con l'AI.
- Screenshot: solo quelli forniti dall'utente, interi (mai tagliati a metà di un elemento), con i dati personali sfocati.

## 11. Errori da evitare (visti nei pubblicati)
- Usare il quadratino come contatore di pagina (in "Capilista bloccati" la copertina conta come 1).
- Numerare come passaggio una slide che non lo è ("7 · COSA CHIEDE L'INIZIATIVA?" dopo 6 passaggi).
- Uscire dal sistema: font condensed light, emoji ❌✅, adesivo in alto, scontornati che escono dal bordo, rosso vivo ("La partita elettorale non è alla pari").
- Apostrofi dritti; metà pagina vuota in più slide di fila (con meno di 25 parole, sposta il blocco verso il centro ottico).
- Proposte con dettagli diversi tra un carosello e l'altro: segnalale nel piano tra le domande bloccanti.

## Checklist
- [ ] Modalità campagna confermata dall'utente; ID del modello presente; formato 4:5.
- [ ] Nessun logo ORA!, adesivo del modello su ogni pagina; freccia solo dove la mette il modello.
- [ ] Quadratini = proposte o passaggi; copertina e riepilogo senza numero.
- [ ] Testo nero su bianco o giallo; nessun testo giallo; corallo solo su fasce e bottoni.
- [ ] Nessuna emoji; apostrofi e virgolette tipografici.
- [ ] Chiusura della campagna con bottone e URL corretti.
