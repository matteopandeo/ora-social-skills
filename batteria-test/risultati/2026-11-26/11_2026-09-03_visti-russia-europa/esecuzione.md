# Esecuzione – caso 11 Visti Russia/Europa (2026-11-26)

**Carosello**: https://www.canva.com/d/sBoSA-pFqzuFYOV (view) / edit https://www.canva.com/d/7XoP5xtBygPSmbX – ID `DAHcDcOLxMg`, titolo "TEST – Visti Russia Europa – 2026-11-26", cartella FAHZ-Xyh_6Y, **7 pagine**, commit riuscito.

## Design di servizio (da cestinare)
- `DAHcDek5tHQ` Copia di ddl_caccia (solo p.2)
- `DAHcDRkEiG0` Copia di bonus_200_euro (6 pagine)
- `DAHcDZJLdmA` Copia di OGM (11 pagine)

## Immagini caricate (Pexels, autore non verificato)
Tenute: MAHcDo4gJgc (346793 passaporto su tavolo, cop.1 e CTA), MAHcDozHIxU (6621854 porta nel buio, cop.2), MAHcDlxEdK8 (13535912 silhouette b/n, s.3), MAHcDryWoMs (4132661 porta socchiusa, s.4), MAHcDhrAiKE (17291879 catene b/n, s.5 e 6).
Scartate: MAHcDjbjxv8 (8061942 passaporti: erano passaporti ucraini, fuorviante in un post su visti ai russi). Fallito import: 17449998 (cancello nebbia, fetch_failed).

## Slide
| # | Template | Immagine | Note/problemi |
|---|---|---|---|
| 1 cop. A | ddl p.2 (design servizio con solo quella pagina) | 346793, opacità 0.4 su rettangolo nero | foto troppo chiara/colorata (cappello, aereo giocattolo): scurita; verdetto a 150 px andava a 3 righe, ridotto a 125. "Italia: record di visti" su etichetta nera |
| 2 cop. B | bonus p.1 | 6621854 | barre nere e label eliminate, gradiente blu/nero eliminati; foto molto scura, porta poco leggibile; riga serif + "i patrioti spalancano" + verdetto "LA PORTA AL CREMLINO" |
| 3 | bonus p.4 | 13535912 | 2 gialli; testo intatto; ok |
| 4 | bonus p.4 | 4132661 | 2 gialli; testo intatto |
| 5 | bonus p.5 | 17291879 | titolo condensed, giallo "rischio praticamente inesistente"; sfondo grigio piatto (b/n scurito su nero a 0.45) |
| 6 | OGM p.5 | 17291879 ritaglio diverso | nessun giallo possibile: grassetto bianco su "solo per fare propaganda" e "sicurezza"; font 76 |
| 7 CTA | `DAHbZG4u9gU` p.2 | 346793 ritaglio diverso | commento e slogan miei; slogan tutto bianco |

## Deviazioni
- Design di servizio ddl creato con `page_numbers:[2]` invece di tutte le pagine (numerazione quindi p.1).
- Nessuna foto adatta per "barriera di confine" né passaporto scuro: ripiego su catene, porte e passaporto. Famiglia visiva (scuro, b/n) rispettata solo in parte: le cop. 1 e CTA hanno foto a colori scurite, sfondi 5-6 sono grigi.
- Autore/licenza delle foto Pexels non verificati (WebFetch bloccato). Note sull'autore non presenti.
- Ultima slide utente (113 car.) non entra in commento+slogan: tenuta come slide 6 e CTA aggiunta.
- Esportazione PNG e download non eseguiti.

## Punti ambigui/mancanti della skill
- Niente foto/oggetti simbolo in banca per molti concept politici; la skill propone solo ripiego "soggetti semplici": utile aggiungere elenco di ID Pexels già verificati per concept ricorrenti (porta, catena, passaporto, confine).
- WebSearch dà solo pagine di categoria Pexels: difficile ottenere ID di foto specifiche; servirebbe una query standard.
- Il rettangolo nero + `layer_element back` richiede due chiamate per pagina: potrebbe essere un'operazione unica se `insert_shape` accettasse la posizione.
- Il protocollo non dice che `find_and_replace_text` per "." può essere aggirato con un segnaposto "§": funziona (usato nelle slide 3-4).
- Per le caselle con run rimossi restano "\n" che allungano la casella (slide 5): innocuo ma da dire.
- Foto con elementi riconoscibili (passaporti ucraini) vanno controllate: aggiungere regola "verifica nazionalità/simboli".

## Tempo e chiamate
Circa 45 chiamate di strumenti, ~1 ora.
