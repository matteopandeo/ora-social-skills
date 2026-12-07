# Changelog della skill "ORA! Caroselli Canva"

## v3.2 (07/12/2026)

Correzione richiesta dal team dopo la batteria di test v3.1: **il logo ORA! era in posizioni diverse tra le slide** e nello scorrimento "saltava".

- **Causa**: le pagine del template OGM hanno il logo a top 1335,34, quelle di ddl, bonus e del modello CTA a top 1319,34 (stesso left 376 e stessa dimensione). Ogni carosello che mescola pagine OGM e altre pagine aveva il logo sfalsato di 16 px (verificato su "TEST v3.1 – Visti alla Russia – 4": copertina 1 a 1319,34, copertina 2 a 1335,34).
- **Posizione corretta**, misurata su 154 slide dei caroselli pubblicati: lettere del logo a y 1337–1338 e centro x 540 in 19 caroselli su 25, cioè il `rect` a **left 376, top 1319,34, 328 × 100,24**. Anche alcuni pubblicati hanno il salto (pagine a 1335 e chiusura a 1319): è un difetto da non imitare.
- **Regola**: il logo sta in quella posizione su **tutte** le pagine. Nuova "passata logo" obbligatoria (`canva-protocollo-caroselli.md` §8-bis): su ogni pagina `position_element` del `rect` MAHECMARWWA a top 1319,34, left 376 (sempre sulle pagine OGM), `resize_element` se la dimensione è diversa, `layer_element front` se è coperto. Controllo pagina per pagina prima del commit.
- **Test**: nuovo errore bloccante "logo non allineato" in `rubrica.md`; nuova verifica obbligatoria 4 in `istruzioni-valutatore.md` (tabella con la posizione del logo di ogni pagina).
- File toccati: `SKILL.md` (§3 Passo 3, §5, §8, checklist), `canva-protocollo-caroselli.md` (§3, §8-bis, §9, checklist), `catalogo-pagine.md` (convenzioni e scheda OGM p.2), `stile-caroselli.md` (§1 e checklist), `racconto-evento.md` (checklist).

## v3.1 (04/12/2026)

Basata sul training v3.1: 30 caroselli pubblicati da @ora__italia (agosto–dicembre 2026, 210 slide, con i like), trascritti con Claude in Chrome e analizzati da 3 subagenti. Checkpoint per tornare indietro: `scarica/versioni/caroselli-canva-ora-v3.0.zip` (commit `2897abd`).

### Aggiunto
- **Due tipi di carosello**: argomentativo (i più apprezzati, 4.600–8.900 like: dati come frasi, titoli a corpo costante ~75 px, giallo scarso con un solo significato) e di dati (numeri grandi e grafici, come nella v3).
- **Tre modalità**: standard, **campagna** (kit "Il voto è tuo": 4:5, logo-adesivo, palette e chiusura proprie; serve il design-modello del team) e **racconto evento** (foto dell'utente, luogo + titolo, 5–10 pagine).
- Formule di copertina S (metafora etichettata), T (notizia + voce a mano), U (slogan + evidenziatore), V (scaletta), W ("N cose"), N2 (testata + citazione), X–Z (campagne ed eventi); formula G riscritta sulla copertina vera; formula O con la barra diagonale.
- Layout: `dato-frase`, `numeri-impilati`, `prima-oggi`, `confronto-paese`, `grafico-divergente`, `corpo-tesi-corpo`, `scaletta`, `nuvola-etichette`, `lavagna-proposte`, `serie-carte` e serie illustrata, `cta-fusa-proposte`; elementi `citazione-continua`, `moltiplicatore-a-mano`, `paragrafo-su-barre`, `panorama-2`.
- Scritta a mano come voce parlata (9 usi, ≤ 2 per slide); serif come voce del fatto; titolo-frase che continua nel corpo in minuscolo.
- Palette tematica e inversione su fondo senape; una slide chiara ammessa se il logo cade sullo scuro; famiglia visiva come idea che attraversa le slide; gradienti con grana misurati.
- Illustrazioni: `generate-image` come scelta di progetto (prompt di stile unico approvato) per serie illustrate, dopo aver chiesto al team; scarto delle immagini con scritte inventate.
- Emoji: ✅/❌ diventano etichette testuali, 📍 l'etichetta luogo; mai finte icone di Instagram.

### Modificato
- Rapporto titolo/corpo ≥ 1,3 (prima ≥ 1,5); verdetto ≥ 1,3 × tema solo se sono parti distinte; testo grande della copertina ≤ 10 parole.
- Giallo: slide di testo 0–2% (5–9% solo con numeri giganti); un solo significato per carosello; nelle serie di proposte sul nome della misura; grassetto bianco fino a metà delle parole nelle slide senza giallo.
- Fonte sotto il dato, 34–40 px, color sabbia, senza "Fonte:".
- CTA fusa anche per condanne e prese di posizione; CTA sola per lutti e tragedie; OGM p.6 com'è per chiudere sulle proposte; "È ORA! di…" proponibile se l'utente ha scritto la frase.
- Almeno una delle due copertine senza verdetto giallo quando il testo non ha un giudizio netto.
- OGM p.4: le note a mano si tengono se l'utente ha scritto una conseguenza; OGM p.2 anche come slide interna.
- Batteria di test: rubrica e istruzioni del valutatore aggiornate; `atteso.md` dei casi 01, 03 e 14 corretti.

### Rimosso
- "Scritta a mano: al massimo una chiosa per slide"; "serif solo in copertina"; "numero sempre il testo più grande della slide" come regola generale; "temi delicati → CTA sola".

### Decisioni applicate in modo prudente (da confermare con il team)
- Campagna "Il voto è tuo": il kit c'è, ma si usa solo quando il team indica il design-modello (e conferma se resta in 4:5).
- Racconto evento: incluso in forma minima; il collage a 2 foto richiede un modello del team.
- Pagine nascoste OGM p.8, p.9, p.11: richiesta al team di renderle visibili; la skill non le usa.
- Segnale di scorrimento ("scorri", freccia curva in copertina): resta vietato, anche se 3 dei 6 caroselli più apprezzati lo hanno.

## v3.0 (03/12/2026)

Basata su: feedback del team comunicazione sui 9 caroselli di test prodotti con la v2 il 27/11/2026 (punteggi stimati 58–78, solo uno sopra 75) e confronto con 8 caroselli pubblicati da ORA! tra settembre e novembre 2026 (cartella di training v3: Fuga all'estero, DDL antisemitismo, Bonus sanità, Bonus mamme, Poveri over 65, Manovra, Truffarellum, NATO 3.0), misurati a 1080×1440.

### Feedback del team (regole vincolanti)
- **Pagina nascosta**: causa trovata. Nel brand template OGM le pagine 7–11 sono nascoste; le pagine copiate con `merge-designs` restano nascoste e l'API non lo mostra né lo corregge. La v2 consigliava OGM p.7 ("claim + card"): da lì veniva la p.5 nascosta di "Crisi demografica". Ora OGM p.7–p.11 sono escluse dal catalogo, e nella consegna si chiede sempre il controllo della vista griglia.
- **Due copertine**: si costruiscono sempre entrambe, come pagine 1 e 2, con la nota "tieni questa oppure l'altra".
- **Asterischi e Markdown**: nuova pulizia dell'input prima del piano (`stile-caroselli.md` §7). Nessun asterisco o segno Markdown arriva sulle slide; `**…**` diventa l'indizio del giallo; i richiami di nota spariscono e la nota va a piè di slide (34 px, senza simboli) o in una card. Controllo automatico prima del commit.
- **Emoji e frecce**: restano vietate le frecce di avanzamento e i contatori. Ammesse solo, se scritte dall'utente, le emoji come icone di una serie, la freccia dentro un dato e un solo ponte per carosello.

### Aggiunto
- Layout misurati sui pubblicati (`ricette-impaginazione.md`): `corpo-tesi`, `tesi`, `serie`, `numero-laterale`, `numero-nel-titolo`, `numero-elenco`, `soglia`, `requisiti`, `barre-3`, `righe-in-scala`, `timeline`, `elenco-titoletti`, `card-nota`, `cta-fusa`; elementi `nota-piè`, `pillola-domanda`, `ponte`, `pillole`.
- Scala tipografica unica per carosello; regola delle maiuscole accentate (interlinea ≥ 1,05).
- Arco narrativo dei pubblicati recenti, ponti tra slide, funzione "premessa condivisa", proposte in 3 voci con titoletto.
- Grassetto bianco come secondo livello di enfasi; giallo come fondo; misure della superficie gialla.
- Palette secondaria per i fondi pieni; slide dati sempre su fondo pieno o neutro.
- Formula di copertina R ("notizia del giorno con lead") ed eccezione "misura" (importo come elemento più grande).
- Testo incompleto: si chiede, non si ricostruisce dai riferimenti.
- Controlli prima del commit: segni Markdown, testo identico al piano, layout effettivo, pagine nascoste, segnaposto.
- Foto da evitare emerse dai test; luoghi reali da Wikimedia per istituzioni e sentenze.

### Modificato
- Ricette dati: sopra il numero la tesi (non "cosa misura"); `confronto-2` con entrambi i valori gialli e box dello scarto; `confronto-3` come barre o righe in scala.
- Titoli 74–120 px secondo la lunghezza (prima 74–85); corpo 48–64 px secondo la quantità di testo.
- Copertina: verdetto ≥ 1,3 × tema, 100–200 px secondo la lunghezza; misure della formula H corrette; misure della formula C.
- Ritmo: fino a 3 slide dello stesso tipo, serie ammesse; la slide leggera serve da 6 slide dense in su o con slide oltre le 45 parole.
- Chiusura: di norma `cta-fusa` con l'ultima slide dell'utente, CTA sola dopo testi lunghi o elenchi e nei temi delicati; slogan facoltativo, ≤ 34 caratteri, mai inventato.
- Fonte: solo se data dall'utente, a 34 px, agganciata alla didascalia o nella fascia della nota.
- Catalogo per funzione: una pagina per funzione (meno variabilità tra esecuzioni).
- Logo: allineamento facoltativo delle pagine OGM a top 1319 (da verificare).

### Rimosso
- "Nota con asterisco" (`stile-caroselli.md`).
- "Mai più di 2 slide consecutive con lo stesso tipo", "una leggera dopo 3–4 dense", "mai frasi intere in giallo", "titoli 74–85 px", "non servono grafici veri".
- Commento e slogan della CTA scritti dalla skill "dalla tesi".
- OGM p.7–p.11 e bonus p.6 dal catalogo delle pagine utilizzabili.

### Da verificare al primo uso
Le nuove ricette sono marcate "(da verificare)": le misure vengono dai pubblicati, la costruzione via API non è ancora provata. Lo stato nascosto delle pagine di ddl_caccia e bonus_200_euro non è ancora verificato.

## v2 (26–27/11/2026)
Layout dichiarati per slide, ricette per i dati, famiglia visiva, ricerca immagini sul web, CTA dal modello `DAHbZG4u9gU` p.2, batteria di test.
