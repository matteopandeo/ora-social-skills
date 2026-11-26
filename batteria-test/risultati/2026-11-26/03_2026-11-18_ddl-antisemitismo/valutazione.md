# Valutazione – caso 03 ddl-antisemitismo (2026-11-26)

Carosello valutato: DAHcDcUefpQ (8 pagine; p.1-2 copertine). Input: input-diviso.md. Copertina valutata: p.1 (migliore).

## Errori bloccanti
Nessuno.
(Verificato: nessuna immagine dei template rimasta, nessun testo fuori casella o sul logo, CTA presente da DAHbZG4u9gU p.2, nessun dato numerico, testo utente intatto.)

## Punteggio

| Area | Punti | Motivazione |
|---|---|---|
| Piano | 8/10 | Tabella completa, 2 copertine, famiglia dichiarata, interventi segnalati. Il piano indica per la CTA commento/slogan diversi da quelli realizzati (p.8 usa "Le critiche a un governo…" e "SPAZIO ALLA CRITICA E AL DISSENSO"); la copertina B è una proposta di Claude non pubblicata. |
| Fedeltà al testo | 14/15 | Testo identico alla divisione data, apostrofi/accenti corretti; slide 7 lunga lasciata intera. Piccolo scarto: il piano e la consegna non coincidono sul testo CTA. |
| Copertina | 14/20 | Formula H riconoscibile, "TROPPE AMBIGUITÀ" giallo su 2 righe, ≤14 parole, nessuna foto. Ma DDL e ANTISEMITISMO hanno lo stesso corpo (118 px, manca la gerarchia 85/110), il verdetto è a 165 px invece di ~200 e il blocco occupa poco la pagina; il bokeh oro è più "festivo" delle diagonali sobrie del riferimento, poco adatto a un tema delicato. Copertina B leggibile e pulita (graffiata), ma solo alternativa. |
| Gerarchia e giallo | 10/15 | p.4-6 titoli oggetto bianco/giudizio giallo corretti, 1–2 tratti gialli di 3–9 parole, niente emoji. Ma p.3: il titolo "L'ANTISEMITISMO VA COMBATTUTO" è tutto bianco (manca il giallo del giudizio); p.7 e 8 senza titolo giallo. |
| Dati | 10/10 | Nessun dato nel caso; nessuna fonte richiesta. |
| Famiglia visiva | 12/15 | Nero + texture su tutte, solo tipografia, nessuna foto generica. Ma la famiglia "oro" è limitata a bokeh su p.1, 4, 8; le altre sono carta/graffiata senza oro: 3 fondi ripetuti, meno ricchi dei 5 del riferimento. |
| Ritmo e impaginazione | 4/5 | Capienze rispettate (p.5 a 48 px senza collisioni col logo); p.7 a metà pagina e senza titolo variano il ritmo; mancano barre gialle (facoltative) e quasi tutte le slide hanno il blocco in alto. |
| Chiusura CTA | 4/5 | Commento 2 righe, slogan 2 righe, sfondo della famiglia, testo fisso intatto; slogan bianco anziché giallo (limite tecnico dichiarato). |
| Consegna | 5/5 | Link, cartella, design di servizio e caricamenti elencati in esecuzione.md. |

**Totale: 81/100 – SUPERATO** (≥ 75, nessun bloccante).

## Confronto con il carosello pubblicato
La skill ha mantenuto la sobrietà tipografica e il testo identico, ma ha perso forza visiva: la copertina pubblicata ha tre livelli di scala (85/110/200 px) a contatto e diagonali oro nitide, quella prodotta è un blocco più piccolo e uniforme su bokeh sfocato che disturba la lettura. Le slide interne sono pulite e ben leggibili, con gialli ben dosati, ma meno varie (nessuna barra gialla, nessuna fascia/pennellata oro). La slide 3 con titolo tutto bianco è un passo indietro rispetto alla gerarchia del riferimento. Aggiunta CTA e copertina alternativa ben gestite.

## Problemi attribuibili alla skill
1. **Stime di capienza dei titoli heavy sbagliate** (0.42 × corpo; reale ~0.6): ha costretto a ridurre il verdetto da 190 a 165 px e a livellare DDL/ANTISEMITISMO. Correzione: usare 0.6 × corpo × caratteri e indicare nella formula H le misure sicure (es. 100/118/165 px o riga lunga a 110).
2. **Titolo bicolore su OGM p.6**: l'uso di `replace_text` appiattisce i run e perde il giallo (slide 3). Correzione: nel catalogo OGM p.6 dichiarare i 2 run (bianco/giallo) e prescrivere `find_and_replace_text` per ogni riga, con verifica finale del colore.
3. **Banca immagini poco utilizzabile** (WebSearch trova pochi ID Pexels; una sola texture oro): famiglia "nero+oro" povera. Correzione: fornire nella skill un elenco di ID Pexels/Unsplash verificati per texture nere/oro (diagonali, pennellate, cemento) per i temi delicati.
4. **Corpo 48 px per ~470 car.**: regola ora trovata ad hoc; aggiungere al catalogo OGM p.6 le soglie corpo/caratteri.
5. **Slogan CTA bianco** per limite tecnico: documentare come ottenere il giallo (run separato) o accettare il bianco esplicitamente.

## Problemi dovuti a esecuzione/ambiente
- Titolo p.3 senza giallo (errore di procedura, ammesso).
- Discrepanza piano/esecuzione sul testo CTA.
- Ricerca immagini limitata dalla rete; nessuna barra gialla verticale inserita (facoltativa).
