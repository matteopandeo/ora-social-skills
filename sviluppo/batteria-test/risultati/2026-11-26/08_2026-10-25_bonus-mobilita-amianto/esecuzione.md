# Esecuzione caso 08 - bonus mobilità vs amianto

**Carosello**: TEST – Bonus mobilità vs amianto – 2026-11-26 · ID `DAHcDc-9Fkg` · https://www.canva.com/d/wJhjfYLNFPJDBeC (edit) · cartella `FAHZ-Xyh_6Y` · 5 pagine, commit riuscito.

## Design di servizio (da cestinare)
- `DAHcDSyCQmQ` Copia di ddl_caccia · `DAHcDREkiZM` Copia di bonus_200_euro · `DAHcDQ659wg` Copia di OGM (tutti in `FAHZ-Xyh_6Y`).

## Immagini caricate (tutte Pexels, URL costruito dall'ID, autore non verificato)
| Asset | Pexels ID | Uso |
|---|---|---|
| MAHcDnx4hKE | 4045750 monopattino | copertina 1 + CTA (ritaglio diverso) - tenuta |
| MAHcDgNweMU | 8978550 aula b/n | copertina 2 - tenuta |
| MAHcDjaykM0 | 3010197 bici/auto b/n | slide 2 - tenuta |
| MAHcDtm346Y | 22741668 aula b/n | slide 3 - tenuta |
| MAHcDi2jm0o | 248762 bici su asfalto | scartata (mai usata) |

## Slide
1. Copertina 1 (formula K/A): ddl p.2. "hai" / "215 MILIONI" giallo 150 px / "che fai?" su box nero. Foto monopattino. Problemi: a 185 px "215 MILIONI" andava a capo (ridotto a 150); testo spostato in alto per non coprire il monopattino; la foto è a colori (verde acqua/ambra), non b/n.
2. Copertina 2 (formula B): bonus p.1. Serif "215 milioni di euro" 92 px / "BICI E MONOPATTINI PRIVATI" su nero / "O 430 SCUOLE SENZA AMIANTO" giallo 112 px su 2 barre nere riposizionate (gruppo sciolto con ungroup). Foto aula b/n scurita (rettangolo nero dietro + opacità 0.6). Problema: a 130 px il verdetto andava su 3 righe.
3. Slide 2: OGM p.2 (4 etichette a mano e foto di primo piano eliminate). 4 tratti gialli riempiti: giallo su "215 MILIONI DI EURO" e "BICICLETTE E MONOPATTINI". Foto bici/auto b/n, opacità 0.5 su nero. "Fonte: [da inserire]" con add_text 28 px bianco. Nella foto si legge parzialmente una targa (marginale).
4. Slide 3: OGM p.6 (CTA del template eliminata). Titolo scritto in 62 px: intro bianca + giallo "RIMUOVERE COMPLETAMENTE L'AMIANTO" + coda bianca; corpo con gialli "protegge per sempre" e "130.000 studenti e insegnanti". Foto aula b/n (velo del template 0.69). Fonte segnaposto. Testo ~290 car. entra bene.
5. CTA: DAHbZG4u9gU p.2, commento e slogan dell'utente (slide 4 intatta), foto monopattino ritagliata/zoomata + rettangolo nero, opacità 0.65. Slogan tutto bianco (limite tecnico, giallo da colorare a mano).

## Deviazioni dalla skill
- Famiglia visiva dichiarata "b/n" ma la foto del monopattino (copertina 1 e CTA) è a colori scuri: Pexels non offriva monopattino b/n verificabile; ho tenuto la foto per la metafora. Le altre tre sono b/n.
- Copertina 2 usa "O" non dell'utente (segnalato nel piano). Foto non verificate in apertura pagina (WebFetch bloccato): scelte da titoli della ricerca e valutate dopo l'import in miniatura.
- Pagina servizio con altre foto (bici asfalto 248762) importata ma non usata.
- Immagini guardate solo nelle miniature del carosello, non con get-assets.

## Punti ambigui / mancanti della skill
- Per find_and_replace con run di testo, "." e ", " sostituiscono tutte le occorrenze: serve ordine attento (la skill lo dice, ma manca un esempio per ridurre run: usare "" sui tratti in eccesso va bene).
- Un rettangolo scurente con insert_shape richiede due chiamate (layer back poi opacity): proponiamo una ricetta unica in catalogo; opacità consigliate 0.5-0.65.
- La skill non dice come costruire la "riga secondaria" in formula K senza box: ho usato l'etichetta nera.
- WebSearch non restituisce URL Pexels fotografici con affidabilità; manca un metodo per vedere le candidate prima dell'import (ho dovuto importare e guardare).
- Slide dati con più numeri: la regola "Fonte" va affiancata da un posto fisso nel catalogo (add_text richiede 2 chiamate: add + format_text).

## Tempo e chiamate
~45 min, ~40 chiamate (5 ricerche web, 5 upload, 9 Canva di assemblaggio, 12 read/edit, 1 commit).
