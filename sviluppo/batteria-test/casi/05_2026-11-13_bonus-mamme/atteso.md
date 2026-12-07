# Atteso – 05 Bonus mamme

## Sintesi
Commento a una notizia · bonus mamme in legge di bilancio · 5 slide pubblicate (l’ultima è solo CTA) · 3:4 · 784 like

## Struttura attesa
| # | funzione | testo chiave | layout/gerarchia | giallo | sfondo |
|---|---|---|---|---|---|
| 1 | copertina | BONUS MAMME + cartellino "+40,00 € ogni mese" + "BASTA?" | tema giallo enorme (2 righe) + scontrino bianco con importo nero + sticker rosso + riga piccola con freccia disegnata | tema intero | enfasi: cameretta con lettino, scurita ai bordi |
| 2 | dati/timeline | IL BONUS SALE, MA A TAPPE · 2026 → 2027 | titolo bianco, 2 riquadri impilati con freccia gialla, anni a sx, importi bold bianchi | "2027" + bordo riquadro | colore pieno: blu notte |
| 3 | spiegazione | IL QUARTO CAMBIO IN TRE ANNI | titolo bianco 3 righe, corpo crema, 2 frasi gialle bold, riquadro "Restano fuori" con 4 pillole | frase di 2 righe | colore pieno: rosso scuro |
| 4 | proposta | SERVONO congedi / nidi / fondo | 3 etichette gialle marker (testo nero) + corpo crema sotto, tutto centrato | 3 etichette | colore pieno: verde petrolio |
| 5 | CTA | Iscriviti e partecipa… | solo CTA a sinistra in basso | titolo CTA | enfasi: foto sfocata di sala con pubblico a un evento ORA! |

## Copertina
Formula A (TEMA giallo "BONUS MAMME" + gancio) + elemento-oggetto (cartellino prezzo/scontrino con +40,00 €) e sticker rosso "BASTA?". Giallo sul tema, non sul verdetto. Livelli: tema ~190 px, scontrino ~110 px importo, sticker ~55 px, riga ~40 px.

## Famiglia visiva
Colori pieni diversi per slide (blu notte, rosso scuro, verde petrolio) con stessa tipografia sans geometrica heavy + corpo crema; fra loro si somigliano per palette satura e scura, non per immagine. Centratura del testo su tutte.

## Elementi speciali
- Scontrino/etichetta con importo (oggetto grafico a carta tratteggiata).
- Timeline a 2 riquadri con freccia ↓ gialla: confronto "prima → dopo".
- Riquadro "Restano fuori" con 4 pillole crema (elenco esclusi).
- Etichette gialle tipo evidenziatore con testo nero (slide 4).
- Freccia disegnata a mano in copertina; nessuna "Fonte:".

## Chiusura
Slide CTA separata: foto sfocata di evento ORA!, "Iscriviti e partecipa" giallo + testo + LINK IN BIO; nessun commento/slogan.

## Cosa verificare nell’output della skill
1. Il testo ha 4 slide e la slide 4 è un `elenco-titoletti`: la skill aggiunge la CTA **sola** come slide 5, senza commento né slogan (come pubblicato). Commento o slogan inventati sono un difetto.
2. Copertina: TEMA "BONUS MAMME" + VERDETTO giallo (es. "BASTA?"), ≤14 parole; la riga "cosa cambia davvero?" come secondaria.
3. Slide 2 resa come `timeline` (2026 grigio → 2027 giallo, importi grandi), non come paragrafo; fondi pieni della palette secondaria ammessi.
4. Slide 3: elenco "Restano fuori" in 4 etichette; 1 solo tratto giallo lungo (la frase di 2 righe).
5. Slide 4: 3 voci con etichetta gialla e corpo, tutte intatte.
6. Dati (60€, 100€, 1.200 euro, 40mila, 1 su 5): la skill chiede le fonti, non le inventa.
7. Sfondi: una famiglia scura coerente (pieni colorati OK), nessuna immagine dei template; niente foto di folla dei template per la CTA.

## Cosa rende buono questo carosello
- Ogni slide ha un colore pieno diverso ma lo stesso schema: il colore dà il ritmo, il testo non si perde.
- Le slide a dato sono diagrammi semplici (tappe, esclusi), non paragrafi.
- Il passaggio problema → "SERVONO" → CTA su foto reale dell’evento è netto.

## Aggiornamento v3 (03/12/2026, misure sul pubblicato a 1080×1440)
- Copertina "misura": il tema "BONUS MAMME" è l'elemento più grande (anche giallo), il verdetto è la domanda breve "BASTA?" (eccezione al rapporto verdetto ≥ 1,3 × tema).
- Con `input-markdown.md`: nessun asterisco sulle slide; il giallo parte dalle parti marcate `**…**` (titoli, "Chi ha più figli ci perde…" come frase gialla della slide 3, titoletti della slide 4); il "↓" della slide 2 resta come freccia della timeline.
- Feedback del team: due copertine costruite (pp. 1–2), nessuna pagina da OGM p.7–p.11.
