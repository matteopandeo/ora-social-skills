# Changelog della skill "ORA! Caroselli Canva"

## v3.1 (in sviluppo)

In preparazione, a partire dalla batteria di test del team sulla v3.0 e dai caroselli scaricati con `strumenti/scraper-instagram`. Checkpoint per tornare indietro: `dist/versioni/caroselli-canva-ora-v3.0.zip` (commit `2897abd`).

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
