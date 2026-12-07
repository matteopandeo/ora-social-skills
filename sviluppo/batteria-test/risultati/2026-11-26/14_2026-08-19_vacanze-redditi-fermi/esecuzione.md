# Esecuzione caso 14 – TEST – Vacanze e redditi fermi – 2026-11-26

**Carosello**: ID `DAHcDVN7FNI` – https://www.canva.com/d/d8k8_65BkkiPcu- (edit) – cartella FAHZ-Xyh_6Y. **8 pagine** (2 copertine + 5 interne + CTA). Commit riuscito.

## Design di servizio (da cestinare)
- `DAHcDUgnY5Q` Copia di ddl_caccia (creato con page_numbers [2], 1 pagina)
- `DAHcDRoCSl4` Copia di bonus_200_euro (6 pagine)

## Immagini caricate (Pexels, URL costruito dall'ID; autore non verificato)
Tenute: MAHcDn32sHg (13071306, sedia pieghevole vuota: copertina A + CTA); MAHcDt5vMbg (2646521, valigia nera: copertina B); MAHcDq3Nc3c (6118810, sedia vuota sul molo: slide 3); MAHcDvItPLE (3122779, muro di cemento: slide 4-7).
Scartate (caricate e non usate): MAHcDksk5xo (17286704, sedie su spiaggia al tramonto).

## Slide
1. Copertina A: ddl p.2 -> TEMA "7 MILIONI / SENZA VACANZE" 120 px bianco + VERDETTO "REDDITI FERMI" 170 px giallo (va su 2 righe, accettato). Foto 13071306. Rimossi testata, kicker, 3 etichette, cornice bassa.
2. Copertina B: bonus p.1 -> serif "7 milioni di italiani / a casa" 100 px, etichetta "SENZA VACANZE", "PER REDDITI / FERMI" 170 px giallo. Foto 2646521. Eliminati cut-out, "?", logo TODAY, 2 barre nere (ungroup).
3. Slide 1 utente (Boldrin, intatta): bonus p.4 con find_and_replace sui run (gialli "casa senza vacanze", "Lavoratori pagati poco"). Foto 6118810 al 50% su rettangolo nero.
4. Slide 2 utente: bonus p.3, gialli "6,7 milioni" e "54%"; titolo del template eliminato. Fonti (Facile.it/EMG, Ipsos) restano come scritte dall'utente. Texture cemento.
5. Slide 3 utente: bonus p.4, gialli "REDDITI FERMI", "un lusso"; "Fonte: [da inserire]" aggiunta (add_text + format_text) per il 6,6%.
6. Slide 4 utente: bonus p.5 (titolo condensed con giallo "AMPIE ZONE GRIGIE E IRREGOLARI" + corpo con bold bianco finale).
7. Slide 5 utente: bonus p.4, gialli "chi possiede rendite", "ridurre in modo permanente i prelievi".
8. Slide 6 utente -> CTA (DAHbZG4u9gU p.2): commento "Da trent’anni l’Italia non cresce", slogan "E OGNI ESTATE AIUTA A CONFERMARLO" (bianco), foto della copertina A scurita (rettangolo nero + opacità 0.5).
Nessun problema di overflow. Note del relatore sostituite su tutte le pagine con testo originale e fonte foto.

## Deviazioni dalla skill
- ddl creato con `page_numbers:[2]` invece di tutte le pagine (numerazione del design = 1): scelta per risparmiare, ma contraddice §2.1 del protocollo.
- Autore delle foto non verificato (WebSearch + Pexels, niente WebFetch).
- Sfondi neutri: una sola texture (stessa immagine, ritagli diversi) per 4 slide; la slide 3 usa la foto di enfasi del molo.
- Copertina A: la foto è una sedia in un piazzale (non spiaggia): il concept è mantenuto ma non letterale.
- Slogan CTA scritto in maiuscolo (user: minuscolo "e ogni estate…"); virgolette “ ” senza spazio interno.
- Slogan CTA non giallo (vincolo tecnico noto). Non ho esportato PNG.
- Non ho mostrato anteprima a un utente: miniature controllate da me.

## Punti ambigui/mancanti nella skill
- `find_and_replace_text` con "." sostituisce tutte le occorrenze: la tecnica del segnaposto "@" funziona bene, andrebbe nel protocollo con un esempio completo (copiato qui: ordine R-lunga, poi ".", poi "@").
- Il protocollo non dice cosa fare quando le caselle hanno meno run gialli di quelli voluti o quando il testo nuovo ha più tratti: suggerisco di scrivere la regola "run vuoti con stringa vuota e il testo migliora spostato nel run bianco adiacente".
- Per pagine con un solo box testo e titolo del template non pertinente (bonus p.3) manca l'indicazione "elimina il titolo".
- Opacità foto + rettangolo nero richiede 3 chiamate (insert_shape, layer back): suggerire di farlo in una sola nelle pagine senza cornice.
- Slide 1 utente di tipo "citazione di persona senza foto": la formula N è esclusa ma il catalogo non dice che la citazione va su slide interna; ho scelto bonus p.4.

Tempo: ~25 min, ~45 chiamate.
