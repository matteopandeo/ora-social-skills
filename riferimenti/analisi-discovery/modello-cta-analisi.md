# Analisi design Canva DAHbZG4u9gU (layout CTA corretto)

Titolo: "ORA! | Collaudo Autofill • Commento notizia". 2 pagine, 1080x1440 px (4:5), tipo "fixed", custom.
- Pagina 1 (id PBXbRymHbJ8XGM9J): COPERTINA (non CTA).
- Pagina 2 (id PBb1QCzd5PWqLG97): "COMMENTO" + CTA fissa in basso. **La CTA e' nella pagina 2.**
- Nota presenter p.2: "COMMENTO - sostituisci commento e slogan (2-3 parole in giallo #FFD957). Per lo sfondo trascina una foto sullo sfondo della pagina. La CTA "Iscriviti e partecipa / link in bio" resta fissa."
- Nota p.1: "COPERTINA - sostituisci titolo e sottotitolo. Per lo sfondo trascina una foto sullo sfondo della pagina: resta dietro la cornice scura semitrasparente."
- Non e' un brand template: e' un design normale (id D...). Usabile come sorgente di merge-designs: design_id DAHbZG4u9gU, pagina 2 (se serve solo la CTA). Ha campi autofill (dataFieldLabel) ma e' un design, non un brand template.

## Sfondo (pagina 2)
- background.color solido #ffffff, isMediaReplaceable true.
- Il thumbnail mostra un'immagine segnaposto (cielo grigio-azzurro, nuvola, colline verdi), NON una foto di folla/volontari. E' lo shape LByKX4xGM6M5st86 (rettangolo 1080.77x1440 a 0,0, fill media sostituibile `isMediaReplaceable:true`, isLocked false). Il fill e' immagine segnaposto sostituibile: la foto va trascinata li'/sullo sfondo.
- Sopra: due shape rettangolari con gradiente lineare nero (opacita' 1 -> 0, rotation 90) ruotati, non sostituibili, non bloccati: scurimento diagonale (angolo sup-sx scuro, sinistra/basso scuri) per leggibilita':
  - LBPtf62yYSf617nf: top 84.4, left -272.7, 1378.5x1724, rot -65.45
  - LBT433fbdXbWNnmd: top -205.0, left -381.9, 1515.8x1850, rot 15.62
- Nessun elemento isLocked: tutti isLocked false. Non ci sono bordi strappati (torn paper), frecce o foto separate: l'unico "pill" e' un rettangolo arrotondato con bordo.

## Elementi pagina 2 (z-order dal basso)
Font: fontRef YAGdS-jzDEo,0 (testo regolare/bold/medium - probabilmente Poppins/famiglia corpo), YAFdJjbTu24,1 (heavy, slogan). letterSpacing -0.02 salvo diversa indicazione.

| # | Ruolo | Tipo | locator_id | left/top/w/h | Note |
|---|---|---|---|---|---|
| 1 | Foto sfondo | shape (fill sostituibile) | PBb1QCzd5PWqLG97-LByKX4xGM6M5st86 | 0/0/1080.77/1440 | variabile |
| 2-3 | Gradienti scuri | shape | ...-LBPtf62yYSf617nf, ...-LBT433fbdXbWNnmd | vedi sopra | fissi |
| 4 | CTA riga 2 | text | ...-LBGchqB86jMz6P8r | 108/1068.4/723.1/123.7 | fisso |
| 5 | CTA titolo | text | ...-LB2pnCZvgSBnPP6c | 108/994.7/615.7/80.7 | fisso |
| 6 | Pill LINK IN BIO | group | ...-LBmt6fzgWs2Zb6VS | 108/1207.0/272.8/70 | fisso |
| 6a | contorno pill | shape rect | ...-LBmt6fzgWs2Zb6VS-LB6TyjTH2pMHN8Wb | 108/1207.0/272.8/70 | no fill, stroke 4px #ffffff, cornerRounding 18 |
| 6b | testo pill | text | ...-LBmt6fzgWs2Zb6VS-LB79bK7p5fqLtmLD | 125.16/1218.5/238.5/47 | "link in bio" |
| 7 | Logo ORA! | rect con fill immagine (mediaId MAHECMARWWA) | PBb1QCzd5PWqLG97-LBYdZRVkmQ8rwxBx | 376.0/1319.3/328.0/100.2 | centrato orizzontalmente (376+164=540), fill sostituibile ma da lasciare fisso |
| 8 | SLOGAN | text | ...-LB5Y9Ty85Z6WdmPH | 108/527.5/807.2/162.9 | variabile, dataFieldLabel "slogan" |
| 9 | COMMENTO | text | ...-LBQBgQLw5PfH6clt | 108/166.7/596.0/201 | variabile, dataFieldLabel "commento" |

### Testi (verbatim)
- CTA titolo: "Iscriviti e partecipa" - 67.45px, bold, **#ffd957 (giallo)**, start, lineHeight 1.1, ls -0.02, YAGdS-jzDEo,0. Una riga (box 615.7 px).
- CTA corpo: "per approfondire e sostenere le nostre proposte." - 54.47px, normal, #ffffff, start, lh 1.1, box 723x123.7 (va a capo su 2 righe: "per approfondire e sostenere / le nostre proposte.").
- Pill: "link in bio" - 39.95px, weight medium, #ffffff, center, lh 1.2, ls +0.02, scritto minuscolo (resa a schermo "LINK IN BIO" in maiuscolo nel thumbnail: probabile transform uppercase non esposto dall'API). Contorno 4px bianco, raggio 18, senza riempimento.
- Slogan: "Prova di impaginazione" - 74.67px, weight heavy, #ffffff, start, lh 1.0, ls -0.02, fontRef YAFdJjbTu24,1 (maiuscolo a schermo), box 807x163 (2 righe).
- Commento: "Test di compilazione dei campi per il modello ORA!." - 56px, normal, #ffffff, start, lh 1.2, box 596x201 (3 righe).
- Nessuna rotazione sui testi (rotation 0), nessun run colorato multiplo: l'indicazione "2-3 parole in giallo #FFD957" per lo slogan nelle note NON e' realizzata nel placeholder (slogan tutto bianco); il giallo e' usato solo in "Iscriviti e partecipa".

## Fisso vs variabile
- Variabile per carosello: foto di sfondo (fill sostituibile), commento (campo "commento"), slogan (campo "slogan", 2-3 parole in giallo secondo note).
- Fisso: gradienti, "Iscriviti e partecipa" + "per approfondire e sostenere le nostre proposte.", pill "link in bio", logo ORA!.

## Capacita' stimata slot variabili
- Slogan: box 807 px a 74.7px heavy maiuscolo: ~16-18 caratteri per riga, 2 righe (altezza 163 = 2 righe a lh 1.0) -> ~30-35 caratteri max. Per questo "2-3 parole".
- Commento: box 596 px, 56px: ~24-26 car./riga, 3 righe (201 px) -> ~70-75 caratteri (esempio 51 car. su 3 righe). Con box invariato oltre 3 righe collide con lo slogan (top 527; il commento finisce a 368).
- Attenzione: gap fra commento (fine 368) e slogan (527).

## Estratto JSON (testi)
```json
{"id":"LB5Y9Ty85Z6WdmPH","type":"text","left":108,"top":527.53,"width":807.18,"height":162.93,"dataFieldLabel":"slogan","textRegions":[{"characters":"Prova di impaginazione","formatting":{"fontSize":74.6667,"fontWeight":"heavy","color":"#ffffff","textAlign":"start","lineHeight":1,"letterSpacing":-0.02,"fontRef":"YAFdJjbTu24,1"}}]}
{"id":"LB2pnCZvgSBnPP6c","type":"text","left":108,"top":994.71,"width":615.74,"height":80.68,"textRegions":[{"characters":"Iscriviti e partecipa","formatting":{"fontSize":67.45,"fontWeight":"bold","color":"#ffd957","textAlign":"start","lineHeight":1.1,"fontRef":"YAGdS-jzDEo,0"}}]}
{"id":"LB79bK7p5fqLtmLD","type":"text (in group LBmt6fzgWs2Zb6VS)","left":125.16,"top":1218.54,"width":238.51,"height":47,"textRegions":[{"characters":"link in bio","formatting":{"fontSize":39.95,"fontWeight":"medium","color":"#ffffff","textAlign":"center","lineHeight":1.2,"letterSpacing":0.02}}]}
```
