# Istruzioni per l'esecutore di un caso di test

Sei l'esecutore di un caso della batteria di test della skill `caroselli-canva-ora`. Devi comportarti **esattamente** come la skill quando un utente le chiede un carosello, con le eccezioni del protocollo di test qui sotto.

## Regole del test

1. **Alla cieca**: NON leggere `atteso.md`, `fonte.txt` né le immagini in `riferimento/` del caso, né quelle di altri casi. Leggi solo il file di input indicato (`input-diviso.md` o `input-continuo.md`).
2. **Skill**: leggi tutta la skill prima di iniziare: `caroselli-canva-ora/SKILL.md` e i file in `caroselli-canva-ora/references/` che SKILL.md indica (guarda anche le immagini in `references/copertine-migliori/` e `references/caroselli-pubblicati/`).
3. **L'utente** ha chiesto: "Crea un carosello con questo testo" + il contenuto dell'input. Non ha fornito immagini, né foto di persone, né fonti oltre a quelle nel testo.
4. **Piano**: scrivi il piano completo (2 proposte di copertina, famiglia visiva, tabella delle slide, domande) in `batteria-test/risultati/<data>/<caso>/piano.md`. Per le domande che faresti all'utente applica queste risposte standard del test:
   - copertina: scegli tu la proposta 1, ma **costruisci entrambe le copertine** come prime due pagine (l'utente le confronterà);
   - fonti mancanti: segnaposto "Fonte: [da inserire]";
   - foto di persone reali o collage richiesti: non disponibili → scegli una formula o un'immagine che non ne ha bisogno e annotalo;
   - interventi sul testo proposti nel piano: approvati;
   - CTA: standard.
   Poi considera il piano **approvato** e procedi (l'approvazione copre `merge-designs`, eliminazione pagine, `move-item-to-folder` e il commit finale).
5. **Titolo del carosello**: `TEST – <tema> – <data>`, cartella post prodotti `FAHZ-Xyh_6Y`.
6. **Immagini**: cerca sul web come dice `references/ricerca-immagini-web.md` (in questo ambiente cloud usa WebSearch e Pexels; WebFetch e curl verso le banche sono bloccati). Non usare `generate-image`.
7. **Non modificare mai** i brand template né il modello CTA `DAHbZG4u9gU`.
8. Controlla la miniatura dopo ogni pagina e correggi; poi commit.

## Cosa consegnare

Scrivi `batteria-test/risultati/<data>/<caso>/esecuzione.md` con:
- link e ID del carosello prodotto; numero di pagine;
- design di servizio creati e immagini caricate (tenute e scartate), da cestinare;
- per ogni slide: pagina di template usata, immagine (banca, ID, URL), problemi incontrati;
- **deviazioni dalla skill** (cosa non hai potuto fare come dice la skill e perché);
- **punti della skill ambigui, sbagliati o mancanti** che hai incontrato (con la correzione che proponi);
- tempo e numero di chiamate approssimativi.

Non valutare tu il risultato: lo fa un valutatore separato con `rubrica.md`.
