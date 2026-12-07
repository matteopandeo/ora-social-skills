# Esecuzione – caso 07 manovra senza strategia

**Carosello**: TEST – Manovra senza strategia – 2026-11-26 – ID `DAHcDSC1mg0` – https://www.canva.com/d/majnkY3p1TTJ9yU (edit: https://www.canva.com/d/p6XpH3t_nHnY3zp). Cartella `FAHZ-Xyh_6Y`. 10 pagine, commit eseguito. Export PNG non eseguito (host export-download bloccato).

## Design di servizio (da cestinare)
- `DAHcDTg-cEE` Copia di bonus_200_euro; `DAHcDXoDzig` Copia di OGM; `DAHcDVKOpgY` Copia di ddl_caccia (tutti in `FAHZ-Xyh_6Y`).

## Immagini caricate (tutte Pexels, autore non verificato; URL costruito dall'ID)
Tenute:
- `MAHcDubMYVE` compass (pexels 6593988) – pag. 1 e 10
- `MAHcDnIjIms` gears grayscale (221028) – pag. 2
- `MAHcDtVk_hY` gears black (3785934) – pag. 3
- `MAHcDo_COws` concrete (4115537) – pag. 4, 5, 6, 8 (4 ritagli)
- `MAHcDqMZiHk` graduates silhouette (8093046) – pag. 7
- `MAHcDrgPtLg` euro coins (210679) – pag. 9
Scartate: nessuna (nessuna candidata alternativa caricata; scelta alla cieca da titoli di ricerca).

## Pagine
| Pag. | Contenuto | Template | Immagine | Problemi |
|---|---|---|---|---|
| 1 | Copertina 1 (formula A) | ddl p.2 | bussola ottone, opacità 0.7 su nero | Testo prima andato a capo (TEMA 120 px troppo largo): spezzato a mano. Foto calda, non nero/oro puro. |
| 2 | Copertina 2 (domanda, giallo su 3 tratti) | OGM p.2 | ingranaggi b/n, 0.5 | 3 etichette a mano eliminate, una tenuta per "UN’ALTRA MANOVRA SENZA STRATEGIA" |
| 3 | Produttività | bonus p.3 | ingranaggi su nero (visibili a sinistra), 0.45 | — |
| 4 | Incentivi | bonus p.4 | cemento 0.4 | — |
| 5 | Concorrenza (intro + elenco) | bonus p.2 | cemento, ritaglio destro | Sostituire un tratto giallo con "" ha fuso i run e colorato tutta la lista in giallo: corretto con format_text bianco (elenco tutto bianco, giallo solo nell'intro) |
| 6 | Fisco | bonus p.5 | cemento ritaglio ingrandito | corpo senza giallo (solo grassetto) |
| 7 | Competenze, 31,6% vs 44,1% | OGM p.4 | sagome laureati, 0.6 | Titolo di 90 car. a 74 px usciva su 6 righe e copriva la card: ridotto a 62 px, riposizionate card/etichette |
| 8 | Formazione | bonus p.3 | cemento | — |
| 9 | Venture capital | bonus p.4 | monete su tavolo di legno grigio, 0.35 | La foto non è scura né nella famiglia (legno chiaro, banconota con scritte); la miniatura dopo il cambio di opacità sembra invariata, non verificato |
| 10 | CTA | `DAHbZG4u9gU` p.2 | bussola ritaglio ingrandito 0.55 su nero | slogan tutto bianco |

Fonti: ogni slide con numeri ha "Fonte: [da inserire]" (add_text 28 px bianco, top 1250; pag. 7 top 1275). Note del relatore sostituite su tutte le 10 pagine (testo + fonte foto).

## Deviazioni dalla skill
- Immagini scelte senza poterle vedere prima: WebSearch non dà anteprime e le banche sono bloccate; le ho viste solo in miniatura di pagina. Nessuna "2–3 candidate per slide".
- Famiglia visiva non omogenea: bussola calda (cop. 1/CTA), ingranaggi b/n, cemento scuro, sagome blu, monete su legno. Il cemento nero è coerente solo nelle slide 4–6–8.
- Nessun sfondo "nero + oro" cercato: i risultati utili erano pochissimi.
- Giallo: lista di pag. 5 senza giallo; pag. 6 senza giallo nel corpo (solo titolo).
- Slide 7: titolo + "Italia 31,6%" / "Unione europea 44,1%" spezzati tra etichetta e card; "12,5 punti di distanza" scritto in maiuscolo a mano.
- Il test non ha previsto export PNG per la rete.
- Ho letto per errore di sequenza `copertine-migliori/05-manovra-crescita.webp` (permesso dalla skill): coincide col tema di questo caso (targhe, stesso testo). Ho scelto un concept diverso (bussola, ingranaggi) per non copiarla; la coincidenza va tenuta presente dal valutatore.
- Testo intatto salvo: "(-rebbe)" e il frammento "Per aumentare competenze gestionali e verificando i risultati…" lasciati com'erano, segnalati. Punto finale mantenuto in tutte le frasi; apostrofi tipografici.

## Punti della skill ambigui, sbagliati o mancanti
1. `find_and_replace_text` con stringa vuota **fonde** il run vuoto con il vicino e il colore del vicino si propaga: la skill dice che sostituire con "" è sicuro. Correzione: lasciare almeno una parola nel run da svuotare o usare lo stesso numero di tratti.
2. Le pagine bonus p.2–5 hanno anche uno sfondo di pagina astratto che la skill dice di non lasciare: coprendolo con rect a 1080x1440 + nero + opacità 0.4–0.6 funziona (nessuna cancellazione necessaria), ma l'underlay nero va inserito con `insert_shape` e poi `layer_element back` in due chiamate.
3. `add_text` crea testo con font 16 px nero e serve una seconda chiamata per formattare: confermato; si può farlo solo dopo la lettura del locator.
4. Il catalogo non dice che le card di OGM p.4 si ridimensionano da sole in altezza quando si riduce il testo (da 263 a 177 px) e che la card 2 esce dal bordo destro (left 307 + 727 > 1034).
5. Nessuna regola per titoli di slide dati lunghi in OGM p.4 (≈ 90 car. a 74,7 px occupa 6 righe, non 4): capienza reale ~65 car.
6. La skill non dice come rendere uno sfondo scuro quando la foto è una texture grigia chiara: serve sempre il rect nero sotto, opacità 0.4.
7. Mancano ricerche di immagini che funzionino da WebSearch: la query "site:pexels.com" non restituisce Pexels; meglio `allowed_domains:["pexels.com"]` con descrizione in linguaggio naturale (ha restituito pagine foto con ID).

## Tempo e chiamate
Circa 75 chiamate tool (letture skill ~12, ricerca web 11, Canva ~50). Tempo stimato 40–50 minuti.
