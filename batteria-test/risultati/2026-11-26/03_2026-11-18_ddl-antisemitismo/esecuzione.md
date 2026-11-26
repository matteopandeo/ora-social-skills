# Esecuzione – caso 03 ddl-antisemitismo (2026-11-26)

**Carosello**: TEST – DDL antisemitismo – 2026-11-26, ID `DAHcDcUefpQ`, 8 pagine, cartella `FAHZ-Xyh_6Y`, commit riuscito.
Link: https://www.canva.com/d/8yEf9CudYFNLwrj (edit) · view https://www.canva.com/d/VLYJTYBpEsvXJmx

## Da cestinare
Design di servizio: `DAHcDYdjOdo` (copia ddl_caccia), `DAHcDbGVmyA` (copia OGM), `DAHcDZd5Rv0` (copia bonus_200_euro).
Immagini caricate TENUTE: MAHcDrFrUWA (Pexels 24285680 carta nera), MAHcDjvIsho (Pexels 963071 bokeh oro), MAHcDouuAJw (Pexels 3311382 texture graffiata).
Immagini SCARTATE: MAHcDqLy6v8 (Pexels 14225929, onde colorate), MAHcDvm7buw (Pexels 8749077, carta grigia chiara).

## Slide
| Pag | Template | Immagine | Note/problemi |
|---|---|---|---|
| 1 cover A | ddl p.2 | bokeh oro 963071, opacità 0.42 su rettangolo nero | testo utente intatto; "DDL" e "ANTISEMITISMO" stessa dimensione (118 px), verdetto giallo 165 px su 2 righe. Prima prova a 190 px: "AMBIGUITÀ" andava a capo (font più largo della stima 0.42) |
| 2 cover B | ddl p.2 | graffiata 3311382 | "COMBATTERE L'ANTISEMITISMO / SENZA AUTOCENSURA" (mia proposta); verdetto 135 px andava a capo, ridotto a 116 |
| 3 | OGM p.6 | carta 24285680 | testo intatto. **Errore mio**: titolo scritto con `replace_text` -> appiattito, "VA COMBATTUTO" resta bianco (non giallo). Gialli nel corpo ok |
| 4 | OGM p.6 | bokeh 963071 (velo del template tenuto a 0.69) | titolo bicolore ok (find_and_replace), 1 giallo nel corpo |
| 5 | OGM p.6 | carta, ritaglio diverso | corpo ridotto a 48 px (~470 car.), 2 gialli |
| 6 | OGM p.6 | graffiata 3311382, velo 0.5 | titolo a 5 righe, giallo sulle ultime 3 |
| 7 | bonus p.4 | carta, ritaglio diverso | rotate 0 + resize + update_fill sul rettangolo ruotato; corpo a top 430 |
| 8 CTA | DAHbZG4u9gU p.2 | bokeh 963071 ritaglio diverso, 0.45 su nero | commento e slogan mie sintesi con parole utente; slogan bianco (limite tecnico) |
Fonti foto nelle note del relatore (autore non verificato). Nessuna "Fonte:" (nessun numero).

## Deviazioni dalla skill
- Ricerca immagini: WebSearch non restituisce pagine foto Pexels con ID se non per query molto specifiche; ho trovato 5 ID, 3 usabili. Nessuna foto con soggetto (tema delicato: solo texture). Unsplash non usabile (URL immagine non ottenibile).
- Famiglia "nero + oro" ottenuta con una sola texture oro (bokeh) + texture nere: meno ricca dei 5 sfondi del carosello pubblicato.
- Slide 3: titolo senza giallo (errore di procedura, correggibile a mano o rifacendo la pagina con find_and_replace).
- Non ho esportato PNG (rete cloud bloccata; non richiesto dal protocollo del test).
- Barra gialla verticale facoltativa non inserita.

## Punti della skill ambigui/mancanti
- Stime di capienza dei titoli heavy (0.42 x corpo) sono troppo ottimistiche: il font reale è ~0.6 x corpo (ANTISEMITISMO a 118 px ok, AMBIGUITÀ a 190 px no). Proposta: usare 0.6.
- Per il titolo bicolore "oggetto bianco / giudizio giallo" la skill dice di usare find_and_replace ma nel §8 non chiarisce che OGM p.6 (run "ITALIA") va usato così: con `replace_text` si perde il giallo. Proposta: scrivere in catalogo che OGM p.6 titolo = 2 run (bianco/giallo) e il giallo può contenere più righe.
- `edit-design` dopo `insert_shape` mostra miniatura nera finché non si fa `layer_element back` (corretto nel protocollo, ma conviene farlo nella stessa transazione in 2 chiamate: lo sapevo, ok).
- Slide utente lunghe nel §4: skill suggerisce 56 px, ma le slide con ~470 caratteri e titolo richiedono 48 px: aggiungere nel catalogo OGM p.6 "corpo 48 px fino a ~470 car. con titolo a 2 righe".
- Capienza find_and_replace su run vuoti: sostituire con "" funziona e lascia il "." finale bianco anche dopo un tratto giallo.

## Tempo e chiamate
Circa 50 minuti, ~45 chiamate (7 WebSearch, 5 upload, 4 merge, 3 create, 4 move, 12 edit-design, 4 read-design).
