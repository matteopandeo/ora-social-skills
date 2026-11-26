# Batteria di test della skill `caroselli-canva-ora`

14 caroselli pubblicati da ORA! su Instagram (agosto–novembre 2026), raccolti il 26/11/2026, trasformati in casi di test: per ogni caso c'è il testo che un social media manager darebbe alla skill e il carosello che il team ha davvero pubblicato, da usare come riferimento.

## Struttura di un caso (`casi/NN_data_tema/`)

| File | Contenuto |
|---|---|
| `fonte.txt` | trascrizione del carosello pubblicato: descrizione, testo di ogni slide con `[giallo]` e `[box]`, una riga "Immagine:" per slide, like |
| `riferimento/slide-XX.jpg` | le slide pubblicate (ridotte a 810 px di larghezza) |
| `input-diviso.md` | il testo da dare alla skill, già diviso "Slide 1, Slide 2…", senza CTA standard né testo decorativo |
| `input-continuo.md` | lo stesso testo come testo continuo, per provare la divisione automatica |
| `atteso.md` | chiave di valutazione: struttura, copertina, famiglia visiva, elementi speciali, chiusura, cose da verificare |

## Casi

| # | Tema | Categoria | Slide | Like |
|---|---|---|---|---|
| 01 | misoginia e odio online | tema delicato | 6 | 1.614 |
| 02 | bonus sanità | commento a una notizia | 5 | 1.416 |
| 03 | DDL antisemitismo | tema delicato | 6 | 1.905 |
| 04 | capilista bloccati | spiegazione (4:5) | 6 | 1.338 |
| 05 | bonus mamme | commento a una notizia | 5 | 784 |
| 06 | incubi d'Italia | spiegazione | 9 | 3.754 |
| 07 | manovra senza strategia | commento a una notizia | 9 | 2.374 |
| 08 | bonus mobilità / amianto | confronto | 4 | 6.010 |
| 09 | emigrazione dei giovani | spiegazione | 5 | 3.017 |
| 10 | difesa europea | proposta | 6 | 2.491 |
| 11 | visti Russia–Europa | confronto | 4 | 6.230 |
| 12 | abolire il canone Rai | proposta | 5 | 3.024 |
| 13 | mercato bancario europeo | proposta | 3 | 1.687 |
| 14 | vacanze e redditi fermi | dati e numeri | 6 | 5.207 |

Manca un secondo e terzo caso "dati e numeri" (la raccolta si è fermata a 150 post): da aggiungere alla prossima raccolta.

## Come si usa

1. Scegli i casi da provare. Batteria rapida: 03, 07, 08, 11, 14 (tema delicato, commento con molti dati, due confronti molto performanti, dati). Batteria completa: tutti i 14, metà con `input-diviso.md` e metà con `input-continuo.md`.
2. Per ogni caso, in una sessione nuova, lancia la skill con il contenuto dell'input, **senza** mostrare `atteso.md` né le slide di riferimento (la skill non deve copiarle).
3. Approva il piano così com'è, salvo errori evidenti (annotali: contano nel punteggio "Piano").
4. Valuta il carosello prodotto con `rubrica.md` e registra il risultato in `risultati/`.
5. Dopo ogni modifica alla skill, rilancia almeno la batteria rapida e confronta i punteggi.

I caroselli prodotti dai test vanno nella cartella post prodotti con il titolo `TEST – <tema> – <data>` e poi nel cestino.

## Regole

- **Caso 07 non del tutto alla cieca**: la sua copertina pubblicata ("UN'ALTRA MANOVRA / SENZA UNA STRATEGIA PER CRESCERE") è anche in `caroselli-canva-ora/references/copertine-migliori/05-manovra-crescita.webp`. Valuta la copertina del 07 sui suoi meriti, senza premiare la somiglianza.

- I testi e le immagini dei caroselli pubblicati sono materiale di valutazione: la skill **non** deve riusare queste immagini nei caroselli che produce.
- `fonte.txt` riporta i testi come pubblicati, senza correzioni né verifica dei dati.
