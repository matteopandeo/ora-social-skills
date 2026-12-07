# Batteria di test della skill `caroselli-canva-ora`

14 caroselli pubblicati da ORA! su Instagram (agosto–novembre 2026), raccolti il 26/11/2026, trasformati in casi di test: per ogni caso c'è il testo che un social media manager darebbe alla skill e il carosello che il team ha davvero pubblicato, da usare come riferimento.

## Struttura di un caso (`casi/NN_data_tema/`)

| File | Contenuto |
|---|---|
| `fonte.txt` | trascrizione del carosello pubblicato: descrizione, testo di ogni slide con `[giallo]` e `[box]`, una riga "Immagine:" per slide, like |
| `riferimento/slide-XX.jpg` | le slide pubblicate (ridotte a 810 px di larghezza) |
| `input-diviso.md` | il testo da dare alla skill, già diviso "Slide 1, Slide 2…", senza CTA standard né testo decorativo |
| `input-continuo.md` | lo stesso testo come testo continuo, per provare la divisione automatica |
| `input-markdown.md` | (casi 05 e 10) lo stesso testo con la formattazione Markdown di una trascrizione (`**…**`), per provare la pulizia dell'input. Anche gli input del caso 09 contengono un richiamo di nota `**` |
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

1. Scegli i casi da provare. Batteria rapida v3: **05 (markdown), 07, 08, 09, 11** (pulizia dell'input e richiamo di nota, commento con molti dati, due confronti molto performanti). Batteria completa: tutti i 14, metà con `input-diviso.md` e metà con `input-continuo.md`, più i due `input-markdown.md`.
2. Per ogni caso, in una sessione nuova, lancia la skill con il contenuto dell'input, **senza** mostrare `atteso.md` né le slide di riferimento (la skill non deve copiarle).
3. Approva il piano così com'è, salvo errori evidenti (annotali: contano nel punteggio "Piano").
4. Valuta il carosello prodotto con `rubrica.md` e registra il risultato in `risultati/`.
5. Dopo ogni modifica alla skill, rilancia almeno la batteria rapida e confronta i punteggi.

I caroselli prodotti dai test vanno nella cartella post prodotti con il titolo `TEST – <tema> – <data>` e poi nel cestino.

## Regole

- **Verifiche dei feedback del team** (dalla v3): in ogni valutazione il valutatore controlla esplicitamente pagine nascoste, due copertine, asterischi e Markdown (`istruzioni-valutatore.md`).
- **Casi contaminati**: la skill contiene caroselli pubblicati sullo stesso tema di alcuni casi. L'esecutore non deve guardarli e il valutatore non premia la somiglianza:
  - **03 DDL antisemitismo**: `skills/caroselli-canva-ora/references/caroselli-pubblicati/1795021541-ddl-antisemitismo-*.jpg` e `copertine-migliori/01-ddl-antisemitismo.webp` (nel test del 27/11 l'esecutore ha completato il testo copiandolo da lì: escluso dalla batteria rapida);
  - **07 Manovra**: `copertine-migliori/05-manovra-crescita.webp`;
  - tema "over 65" (non è un caso, ma è stato provato il 27/11): `copertine-migliori/03-poveri-over65.webp`.
- **Caso 07 non del tutto alla cieca**: la sua copertina pubblicata ("UN'ALTRA MANOVRA / SENZA UNA STRATEGIA PER CRESCERE") è anche in `skills/caroselli-canva-ora/references/copertine-migliori/05-manovra-crescita.webp`. Valuta la copertina del 07 sui suoi meriti, senza premiare la somiglianza.

- I testi e le immagini dei caroselli pubblicati sono materiale di valutazione: la skill **non** deve riusare queste immagini nei caroselli che produce.
- `fonte.txt` riporta i testi come pubblicati, senza correzioni né verifica dei dati.
