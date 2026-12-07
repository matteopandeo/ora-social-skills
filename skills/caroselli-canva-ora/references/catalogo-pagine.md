# Catalogo delle pagine dei brand template (3:4, 1080×1440)

Indice: Convenzioni · Template 1 OGM · Template 2 ddl_caccia · Template 3 bonus_200_euro · Catalogo per funzione · Slot con il giallo · Slot senza giallo · Avvertenze operative

Catalogo letto il 26/11/2026 (aggiornato per la v3 il 03/12/2026) da copie dei tre template sorgente (nessun template modificato). La numerazione è quella della **pagina del template** (1-based), la stessa che si ottiene creando il design di servizio senza `page_numbers`.

Come usarlo:
- Per scegliere la pagina, parti dalla tabella **Catalogo per funzione** in fondo, poi leggi la scheda della pagina per le capienze.
- Gli ID tra apici inversi (`-LB…`, `PB…`) sono quelli della lettura di riferimento: **cambiano a ogni copia**. Servono solo a capire di quale elemento si parla; nel design reale riconosci l'elemento da tipo, testo, posizione e dimensione.
- I testi citati qui possono differire leggermente da quelli reali (apostrofi tipografici ’, spazi, tratti): per `find_and_replace_text` copia sempre il testo dalle `textRegions` lette, mai da qui.
- Capienze corrette dalla prova reale: titolo heavy di OGM p.6 a 74,7 px ≈ **20 caratteri maiuscoli per riga** (non 24); elenco condensato di bonus p.2 a 85 px ≈ **21 caratteri per riga**. Posizione del logo: top 1319 su bonus p.1–5, 1335 su OGM, 1332 (271×83) su bonus p.6.
- **Sfondi**: nessuno sfondo dei template resta nel carosello (né foto né lo sfocato astratto di bonus p.2–5): le note "sfondo neutro, va bene per qualunque tema" qui sotto descrivono il template, non un permesso di riuso.
- Le capienze sono stime (±15%) calcolate da larghezza della casella e corpo del testo. Nel dubbio, sta' sotto la stima e controlla la miniatura.
- Quando una pagina si comporta in modo diverso da quanto scritto qui, correggi la scheda.

## Pagine nascoste nei template (verificato il 03/12/2026)

Nel brand template **OGM le pagine 7, 8, 9, 10 e 11 sono nascoste** (icona dell'occhio barrato nel pannello pagine dell'editor; visibili solo le pagine 1–6). `create-design-from-brand-template` e `merge-designs` copiano la pagina **con il suo stato nascosto**, e l'API non mostra né cambia questo stato: una slide presa da OGM p.7–p.11 arriva **nascosta** nel carosello (è la "pagina nascosta" segnalata dal team nel carosello "Crisi demografica", p.5 = OGM p.7). Quindi:
- **non usare mai OGM p.7, p.8, p.9, p.10, p.11**, nemmeno su richiesta (se l'utente le vuole, deve prima renderle visibili lui nel brand template);
- ddl_caccia e bonus_200_euro: stato non ancora verificato. Nella consegna chiedi sempre all'utente di controllare la vista griglia (`SKILL.md`, Passo 5); se compare una pagina nascosta, annota qui il template e la pagina.
- Se il team rende visibili le pagine nel brand template, aggiorna questa sezione e le schede: tornano utilizzabili.
- Cosa sono (training v3.1): le 6 slide del carosello pubblicato "NGT: basta ideologia" (09/09/2026) sono OGM p.1–p.6, identiche; le p.7–p.11 sono **varianti scartate** dal designer. Tre coprono forme che le pagine visibili non sanno fare e che compaiono in altri pubblicati: **p.8** (foto in alto + foglio strappato con testo nero), **p.9** (due foglietti = elenco a 2 voci), **p.11** (card bianca → card gialla: problema → soluzione). **Richiesta al team**: rendere visibili p.8, p.9 e p.11. Finché non lo sono: `foglio-strappato` → serve pagina modello; elenco a 2 foglietti → `elenco-titoletti`; card con esito → OGM p.4 (2 card bianche).

## Convenzioni comuni a tutti i template
- Logo ORA! ((( ORA! ))): rect con immagine mediaId MAHECMARWWA, 328x100, left 376, top 1319 (ddl, bonus) o 1335 (OGM). `isMediaReplaceable:true`; su alcune pagine bonus e' `isLocked:true`. Sempre presente: non si sostituisce, non si copre. **Posizione standard unica su tutte le pagine: left 376, top 1319,34, 328 × 100,24** (v3.2, `canva-protocollo-caroselli.md` §8-bis): sulle pagine OGM (top 1335,34) va sempre riportato a 1319,34, altrimenti sfogliando il carosello il logo salta di 16 px (difetto visto in tutti i test v3.1). Zona sicura: tutto il contenuto deve finire sopra y 1280.
- Locator id = `<PageId>-<ElementId>`; gli ID pagina/elemento NON sono stabili tra copie diverse del template: rileggere sempre con read-design dopo create-design-from-brand-template.
- Font (fontRef): `YAFdJjbTu24,1` = sans heavy **geometrico largo**, non condensato (titoli maiuscoli; ~0,6 em per carattere, piu' largo dell'heavy delle slide pubblicate, ~0,54), `YAGdS-jzDEo,0` = sans grotesque (body, bold per enfasi), `YACgEdYQidM,0` = serif (kicker/titoli serif), `YACgEcYqQ-A,0` = condensed bold (titoli tipo "NON CHI E' PRECARIO"), `YAEtW56nQTQ,0` = handwritten (etichette a mano).
- Giallo accento ORA!: `#ffd957`. Testo chiaro: `#ffffff` / `#fafafa` / `#fffffa`. Marker neri: shape nera `#000000` dietro testo bianco.
- Stima capacita': carattere medio ~0.50 x fontSize (grotesque), **~0.62 x fontSize per il heavy dei titoli e dei verdetti (`YAFdJjbTu24,1`, maiuscolo)** — verificato nella batteria di test, la vecchia stima 0.42 era sbagliata e faceva andare a capo i verdetti —, ~0.42 x fontSize solo per il condensed (`YACgEcYqQ-A,0`, elenco di bonus p.2), ~0.45 x (serif). Sono stime a +/-15%.
- Tratti del template da non riempire: ogni tratto che non userai per il giallo va svuotato o assorbito nel tratto bianco vicino. Trappole note: OGM p4 titolo con il tratto "NGT" in corsivo giallo; bonus p5 corpo con 3 grassetti bianchi e bianchi misti #fafafa/#fffffa; OGM p3 e p5 grassetti bianchi nel corpo. Dopo la scrittura nel corpo devono restare solo regular bianco, bold bianco voluto e bold #ffd957; nei titoli solo heavy bianco e giallo; nessun corsivo fuori dal serif.
- Regola per il giallo: `format_text` non colora sottostringhe. Solo `find_and_replace_text` su box che hanno GIA' run gialli preserva la formattazione del run in cui cade `find_text`. Quindi: il testo di sostituzione va messo DENTRO il run giallo (find_text = intero run giallo esistente, es. "precario") e il testo bianco nei run bianchi. Il numero e la posizione dei run gialli e' fissa: non si puo' aggiungerne.

---------------------------------------------------------------------
# TEMPLATE 1: OGM (EAHbd1vsyAY) - 11 pagine, tema NGT/OGM

Sfondi: foto verdi/agricole piene (rect immagine, `isMediaReplaceable:true`) + overlay scuri (altre rect con immagine sfocata/ruotata mediaId MAFvW5ALujQ / MAGd4J4g53s, spesso ruotate) che scuriscono. Tutti i titoli di pagina hanno nome (titolo, perche', cosa sono, cosa fare).

## OGM p1 "titolo" - cover-slogan (id PBdT2gSlbfPCn3zv)
- Verdetto: CLEAN riusabile (cover tipografica con germoglio).
- Sfondo: rect `-LBSMz6BHBbjPb91v` 1338x2172 (top -406, left -129), flipX, replaceable (mediaId MAHUuBRGg90, foto terra/muschio). Altre due rect con lo stesso mediaId ritagliate (`-LBkh2qKH8548pj58` 1338x1189 top 576; `-LBmmYsz7gH6T2V5x` 532x469 top 576 left -129) = parti di primo piano (terra) che stanno SOPRA il germoglio per effetto di profondita'. Replaceable ma sono tagli della stessa foto: cambiare lo sfondo rompe l'effetto (vanno sostituite tutte e tre con la stessa immagine ritagliata uguale, oppure cancellate le due di primo piano).
- Elemento immagine: germoglio `-LBX15WTFYtpg3HN5` 996x996 (top 175, left 45), NON replaceable (isMediaReplaceable:false); `-LBt0RvLSffV1N717` 1044x1044 (replaceable, probabile alone/bokeh); `-LBK9v8DdM9L5WWRJ` 598x598 non replaceable (top 964, terra/radici). Per un nuovo tema il germoglio resta -> p1 e' riusabile SOLO per temi agricoli/crescita, altrimenti cancellare germoglio (elemento non sostituibile = `delete_element`).
- Testi:
  - Headline `-LBRzkHXJQJVvvJ3C`: "BASTA\nIDEOLOGIA", 147.8px heavy, #fcf6ff, center, box 1080x303.5 @ (0,376), lineHeight 0.86. 2 righe forzate con \n. Capacita': ~12-13 caratteri per riga (1080/(0.42*148)=17 max, ma consigliato <=13), 2 righe. Nessun run giallo.
  - Sottotitolo `-LB0C2y8qTTjXY0Hf`: "L'Italia deve **puntare** su \n**nuove tecniche agricole**", 74.7px, regular + bold, bianco (nessun giallo), center, box 1080x171 @ (0,829), lineHeight 1.1. Nella thumbnail e' su due righe dentro marker neri (vedi sotto). Capacita' ~28 caratteri/riga, 2 righe. Il run "  L'Italia deve " ha spazi iniziali; i marker neri NON esistono come shape: l'effetto "label su nero" nella thumbnail deriva da... (nessuna shape nera nel JSON: il testo ha highlight/sfondo nativo non esposto). Attenzione: cambiando il testo il box nero segue il testo (e' highlight del testo).
- Altri: logo ORA! a top 1335,34 come in tutte le pagine OGM: da riportare a 1319,34 (§8-bis del protocollo).
- Da cambiare per riuso: cambiare titolo+sottotitolo; sostituire foto (con le 2 rect primo piano) o accettare germoglio. Bold nel sottotitolo = run, preservato con find_and_replace_text sui run "puntare"/"nuove tecniche agricole".

## OGM p2 "perche'" - problema/elenco sfide (cover-meme-ish, list) (id PB0fvrsbNc5nD4Bd)
- Verdetto: CLEAN (variante a "nuvola di etichette" + frase chiave).
- Sfondo: rect `-LBMTfLFcLFpHCg9d` 1213x1824 (top -158, left -89) replaceable, cielo blu + serra; in basso `-LBKg01hddKtJYjhz` 1184x619 (top 914) replaceable = serra in primo piano (stessa foto ritagliata).
- Testi:
  - 4 etichette handwritten (font YAEtW56nQTQ) bianche, 85.3px, lineHeight 0.77, leggermente ruotate: "CLIMA\nINSTABILE" (rot -1.8, 533x167 @ (5,99)), "CONCORRENZA GLOBALE" (rot 1.75, 594x167 @ (432,84)), "OBIETTIVI di\nSOSTENIBILITA'" (rot -2.5, 594x167 @ (107,287)), "NUOVI\nPATOGENI" (rot 4.5, 533x167 @ (546,391)). Capacita': ~11-13 caratteri per riga, 2 righe max. Sono slot di "sfide": 4 elementi indipendenti, si puo' cancellare con delete_element se servono meno di 4. Nessun giallo.
  - Frase chiave `-LBc2TsqbT6s0s7Yt`: "I nostri **agricoltori** hanno **bisogno** di **strumenti concreti** per affrontare \nqueste **sfide**", 74.7px heavy, bianco + 4 run gialli #ffd957 (agricoltori, bisogno, strumenti concreti, sfide), left-aligned, box 794x533 @ (120,512), lineHeight 1. Capacita': ~24-26 caratteri/riga, max ~5 righe (~115 caratteri totali). Slot BICOLORE (4 run gialli).
- Da cambiare: foto serra (e' specifica); etichette; riscrivere 4 run gialli mantenendo la struttura.

## OGM p3 "cosa sono" - explanation (kicker serif + spiegazione + freccia) (id PBvN4SFnq0CX7WjP)
- Verdetto: CLEAN (con freccia a mano non rimovibile salvo delete).
- Sfondo: rect `-LBbCqJ2fXVHcX91l` 2248x1495 (top -28, left -583) replaceable, piante/caffe' scuro; sopra altre rect scure ruotate (-LB3QKlh2rHZHdnzT, -LB5Dj9z1Slh2PFCh, -LBXXZMnHLRcxT2fw) = overlay scuro.
- Testi:
  - Kicker serif `-LBdVtczD1VWVwlDG`: "NGT-1: \nl'**Europa apre alle** \n\nper le piante" (serif 85.3px, parte regular parte bold; tutto bianco), center, box 1120x357 @ (-20,108), lineHeight 1. Il riga centrale ("NUOVE TECNICHE GENOMICHE") e' un box SEPARATO handwritten:
  - Handwritten `-LBrKGc5jddKcpjr6`: "NUOVE TECNICHE GENOMICHE", 97.7px, YAEtW56nQTQ, bianco, center, 1413x117 @ (-166,260), lineHeight 0.78, letterSpacing -0.07. Capacita' ~25 caratteri, 1 riga. Sta tra le righe 2 e 4 del kicker (che ha una riga vuota apposta!). Se si cambia il numero di righe del kicker, riallineare.
  - Body `-LBcZtYmVktcVrwc4`: "Le NGT sono tecniche che permettono di **migliorare le piante in modo mirato e veloce**, ottenendo risultati del tutto simili a quelli della selezione naturale e tradizionale **senza dover aspettare anni**.", 56px, bianco, bold run per enfasi (NESSUN giallo), left, box 596x616 @ (108,548), lineHeight 1.1. Capacita': ~21 caratteri/riga, ~10 righe (~200 caratteri). Box stretto di proposito (596) per lasciare spazio alla freccia.
- Altri: freccia bianca disegnata a mano `-LBCh6nq292b6RPm8` 289x516 @ (715,462), rot -139.8, flipY, NOT replaceable (grafica; recolor bianco #fffffa). Puo' essere cancellata o riposizionata (position_element).
- Da cambiare: kicker + riga handwritten (insieme), body; freccia ok se serve (punta al body).

## OGM p4 "nel nuovo regolamento" - comparison 2-cards (id PBLZkljW6nfctlq4)
- Verdetto: CLEAN (ottima per confronto A/B, 2 card tratteggiate/nere).
- Sfondo: rect `-LBqGgq5McQS7xFsj` 1373x1830 (top -348) replaceable (bandiera UE + piante); overlay `-LBMK2bq4MJgzfX8w` ruotata 172.
- Testi:
  - Headline `-LB494Stc9XB5RBGh`: "Nel nuovo Regolamento UE \nle **NGT** sono state divise in **due categorie**:", 74.7px heavy, bianco + run giallo #ffd957 su "NGT" (corsivo) e su "due categorie", left, box 794x385 @ (108,101), lineHeight 1. Capacita' ~24 car/riga, 4 righe (~90 caratteri). Bicolore (2 run gialli, il primo italic).
  - Card 1 (shape con testo, bordo nero 5px, fill #fffffa, cornerRounding 35) `-LB9dMJtkMwnc6T9D`: "Modifiche equivalenti a quelle ottenibili con selezione e mutazioni convenzionali, secondo i criteri del regolamento", 56px regular #000, center, 827x263 @ (75,542). Capacita' ~28 car/riga x 4 righe (~110 caratteri). Il bordo e' tratteggiato nella thumbnail (stroke dash non esposto). Testo DENTRO la shape (replace_text/find_and_replace sull'elemento shape).
  - Card 2 `-LBpsyF4qRJGBmQ96`: "modifiche piu' complesse, non rientrano in NGT-1", 56px, 727x151 @ (307,970). Capacita' ~26 car/riga x 2-3 righe (~55 caratteri; oltre i 70 traborda nella card).
  - Etichette giallo-bold su box neri/gialli: "NGT-1" `-LBwKC6Z1c9GtJWsZ` (rot 2.1, 240x68 @ (691,490)) e "NGT-2" `-LB9Slf9HPzp88Nfs` (rot -4.9, 290x68 @ (85,1022)): 57.3px heavy #000, lineHeight 1.2; lo sfondo giallo e' highlight nativo del testo (non c'e' shape separata). Capacita' ~7-9 caratteri (con spazi iniziali/finali " NGT-1 " che formano il padding dell'highlight: mantenerli!).
  - Handwritten `-LBqqGV30THw11KV3`: "(iter piu' semplice)", 81.6px, rot 2.6, bianco, 534x98 @ (4,793). ~20 caratteri, 1 riga.
  - Handwritten `-LBfJ3cG9389xLflv`: "RESTANO SOGGETTE A NORMATIVA OGM \n(anche se non sono OGM)", 56px, rot 2.6, 589x153 @ (376,1116). ~28 car/riga, 2-3 righe.
- Da cambiare: tutto e' tematico; riscrivere le 2 card + 2 label + 2 handwritten (o cancellare gli handwritten).

## OGM p5 "perche'" - explanation lunga solo testo (id PB22pPbVBgWtkC50)
- Verdetto: CLEAN (solo testo su sfondo foto scura), visibile nel template. Corpo con 2 grassetti bianchi, nessun giallo: va bene per `tesi` con solo grassetto.
- Sfondo: rect `-LBt3D46HrGWBfbHL` 2282x1518 (top -39, left -517) replaceable (foglie verdi); 2 overlay scuri ruotati (-LBxBwfC79cMhJlkX, -LBdlXh6GSHmCj6HB).
- Testo `-LBGTv2JhKSD8rTHp`: 3 paragrafi 56px bianco, bold su "millenni" e "come farlo meglio" (NESSUN giallo), left, box 691x1165 @ (108,108), lineHeight 1.1. Capacita' ~25 car/riga, ~17 righe utili (~380-420 caratteri totali, paragrafi con riga vuota inclusi). Box largo solo 691: lascia spazio a destra.
- Da cambiare: foto di sfondo + testo.

## OGM p6 "cosa fare" - proposta + CTA (id PBvFFnWLpXw6bzRF)
- Verdetto: CLEAN. E' la pagina di chiusura con CTA "Iscriviti e partecipa / LINK IN BIO".
- Sfondo: rect `-LBZrVqjlqYL4V6Y8` 1080x1440 replaceable (mani/innesto), + shape nera `-LB19cdGgqbBQw3Gd` 1096x1456 opacita' 0.69 (velo scuro uniforme, shape, NON replaceable).
- Testi:
  - Headline `-LBrKt0zbfms8tz28`: "COSA DEVE \nFARE L'**ITALIA**?", 74.7px heavy, bianco + "ITALIA" giallo, left, box 794x163 @ (108,106), lineHeight 1. ~24 car/riga, 2 righe. Bicolore (1 run giallo).
  - Body `-LB3rfTDMmxFYZvbG`: "Investire nella **sperimentazione pratica** delle NGT, con **procedure rapide**, **trasparenti** e basate su **criteri scientifici**. \nServe un sistema efficiente per la **sperimentazione** in campo e per l'iscrizione ai registri varietali, passaggio necessario alla **commercializzazione**.", 56px, bianco, bold run; GIALLI #ffd957+bold su: "procedure rapide", "trasparenti", "criteri scientifici", "sperimentazione" (2a), "commercializzazione"; bold bianco su "sperimentazione pratica". Left, box 747x677 @ (108,292), lineHeight 1.1. ~27 car/riga, ~12 righe (~300 caratteri). Slot bicolore con 5 run gialli.
  - Gruppo CTA `-LBGVWVFnzxB1TFFP` @ (108,995) 723x375 (gruppo!): "Iscriviti e partecipa" (67.5px bold #ffd957, 616x81), "per approfondire e sostenere le nostre proposte." (54.5px bianco, 723x301, box con 3 \n finali), pillola LINK IN BIO = shape stroke bianco 4px, cornerRounding 18, 273x70 @ (108,1207) senza fill + testo "link in bio" 40px medium bianco 239x47 (centrato nella pillola, i figli sono nel gruppo: editare con locator completo `...-LBGVWVFnzxB1TFFP-LB...`). Il testo "Iscriviti e partecipa" e' tutto giallo (un run): sostituibile con find_and_replace mantenendo giallo.
- Da cambiare: headline, body, foto; CTA di solito invariata.

## OGM p7 "le NGT non vendono miracoli" - claim/takeaway + card (id PB4TWrBBWR2t13xq)
- **NASCOSTA nel template: NON USARE** (arriva nascosta nel carosello). Per claim + card usa OGM p4 (`card-nota`).
- Verdetto (scheda storica): CLEAN (claim a 2 colori + card dashed). Funzione: closing-ish / sintesi con cut tipografico.
- Sfondo: rect `-LBw9tRmwZyWk3JzQ` 1080x1440 replaceable (piantine in serra), nessun overlay separato (la foto e' scura in basso). I label neri della thumbnail sono highlight nativo del testo.
- Testi:
  - Claim `-LBctvgvTc345FC6p`: "Le **NGT** non vendono miracoli ma offrono sTRUMENTi \nper ridurre vulnerabilita' \ne perdite produttive." 56.6px heavy, center, box 935x335 @ (73,236), lineHeight 1.2. Alternanza di run: GIALLO su "Le ", BIANCO su "NGT ", GIALLO su "non vendono miracoli ma ", BIANCO su "offrono sTRUMENTi ", GIALLO su "\nper ridurre vulnerabilita' \ne perdite produttive." (4 run alternati; sul render giallo non appare perche' sono su highlight nero: in realta' "Le NGT non vendono miracoli" ha sfondo nero e testo bianco/giallo). Attenzione: "sTRUMENTi" ha maiuscole anomale nel template (da correggere). Capacita' ~34 car/riga, 4 righe (~130 caratteri).
  - Card dashed `-LBhYd50qTVjKCL2T` (shape, bordo nero 5px, fill #fffffa, radius 35) 863x310 @ (124,589): 46.7px #000 center, 2 paragrafi (~150 caratteri; capacita' ~40 car/riga x 5 righe = ~190). Testo DENTRO la shape.
- Da cambiare: foto, claim (struttura 4 run), card.

## OGM p8 "valutazioni EFSA" - explanation su carta strappata (id PB2M3DVn9jjsP36X)
- **NASCOSTA nel template: NON USARE.**
- Verdetto: CLEAN (variante "foglio di carta" con foto in alto).
- Sfondo: rect `-LBQh015rmyNB1ywG` 1080x1440 @ top -460 (mani che innestano) replaceable; sopra `-LBxZYFJ0Ybn9dryD` 1493x1295 @ (-249, 477) replaceable = carta strappata (mediaId MAHAc2rZrFM, non cambiare).
- Testo `-LBGDxQp1pB0hLBgQ`: 47.9px regular #000, center, box 981x684 @ (49,762), lineHeight 1.2, nessun giallo. Capacita' ~40 car/riga x ~13 righe (~330 caratteri totali con paragrafi, box esce a 1446: attenzione, logo a 1335 -> usare max ~9-10 righe visibili).
- Da cambiare: foto superiore (aspetto "mani"), testo.

## OGM p9 "miglioramento genetico non e' una moda" - 2 card carta su sfondo vintage (id PBgBLbPYM8yQrm4z)
- **NASCOSTA nel template: NON USARE.**
- Verdetto: CLEAN (2 paragrafi su due foglietti strappati). Funzione: explanation / due punti (storico).
- Sfondo: rect `-LBZsZV5QMgwg92y2` 1229x1638 (replaceable, erbario) + overlay shape giallo #ffd957 opacita' 0.44 (NON replaceable). Foglietti = rect immagine `-LB6DKXS5X24WhSCZ` (972x539 @ (54,66)) e `-LBm0qNPD0v6FrbQc` (1200x606 @ (-33,653)), replaceable ma sono la carta (non cambiare).
- Testi:
  - Testo 1 `-LByNmlHGGpplngjq`: 45.7px bold #000 center, 813x270 @ (145,281), lineHeight 1.2, ~35 car/riga x 5 righe (~170 caratteri). Nessun giallo.
  - Testo 2 `-LBv6MGqXkJ7dZCVG`: 41.2px bold #000 center, 961x244 @ (87,834), ~45 car/riga x 5 righe (~220). Nessun giallo.
- Da cambiare: contenuto; sfondo tematico (erbario).

## OGM p10 "un nuovo strumento..." - testo centrato su bianco (id PBHL0QVsxwDDZ2y9)
- **NASCOSTA nel template: NON USARE.**
- Verdetto: INCOMPLETA/VARIANTE: sfondo bianco, nessuna immagine, nessun logo ORA! (non presente nel JSON: nessun rect MAHECMARWWA). Da NON usare tal quale. Riutilizzabile solo aggiungendo sfondo e logo (impossibile senza upload) -> sconsigliata. Duplica il contenuto di p5.
- Elementi: pillola nera con bordo bianco `-LBktL67w7wqdvvSL` (884x227 @ (93,110), radius 35) con testo 48px bianco + bold; body `-LBL3swtlBv2Z7wB2` 50.3px #000 center, 741x830 @ (136,365), lineHeight 1.4.

## OGM p11 - con DNA: 2 card (bianca + gialla) + check (id PBmRWTc7sR9VH1vZ)
- **NASCOSTA nel template: NON USARE.** La spunta verde e la card gialla non hanno sostituti visibili: ripiego `card` su OGM p4.
- Verdetto: CLEAN (variante a 2 card "tesi -> risultato" con freccia curva e spunta verde).
- Sfondo: rect `-LB6l3R9rDblyTqjK` 1080x1440 replaceable (DNA + serra).
- Testi:
  - Card 1 (bianca, bordo nero 5px) shape `-LBdJg9lCDLdb8VT8` 849x407 @ (120,215) rot -1: 45.3px bold #000 center, ~38 car/riga x 5 righe (~170).
  - Card 2 (gialla #ffd957, bordo nero) shape `-LBXNZDjQw3xjTDKd` 864x308 @ (126,855) rot 4.2: 45.3px bold #000 center, ~38 car/riga x 4 righe (~140). Il giallo e' del FILL, non del testo.
  - Elementi: freccia bianca curva (la freccia nella thumbnail) = rect immagine `-LBCM9vZZhCRXX2fV` 266x310 rot -45 replaceable; spunta verde `-LBzb9Sr0XNYj5453` 124x124 @ (872,1104) replaceable.
- Da cambiare: foto, due card, eventuale spunta (check = esito positivo).

---------------------------------------------------------------------
# TEMPLATE 2: ddl_caccia (EAHbd8v4cuQ) - 3 pagine

## ddl p1 - cover-meme "PENSIONI" (id PBmLtvfjngSlZwSC)
- Verdetto: CLEAN come cover meme concettuale (sfondo mare + sasso + persona su sdraio), MA e' una cover di un altro tema (pensioni): serve che il nuovo tema abbia immagini analoghe. Riutilizzabile solo ritagli/riempimenti: tutte le foto sono rect replaceable.
- Sfondo: rect `-LBFYHfKnmMbrYq1k` 1320x1474 (left -105) replaceable (mare/cielo) + rect multipli di profondita' (acqua `-LBTRNcNymDy6XTYF`, `-LBDcr96cxhT6wqqX` opacita' 0.41, `-LBVxFKBBXwNkZJlr`), sasso `-LBV2DnyK0L8SSmNL` 1160x769 rot -5.6 replaceable, persona su sdraio `-LBYWGmGBLXQ3Dk5x` 669x446 @ (249,209) replaceable, omino sotto il sasso (nell'acqua `-LBVxFKBBXwNkZJlr`/rect). 2 shape gradiente blu scuro (-LBXFffjVxXsx7h7C, -LBQ1F4H3hfDjtBnn, ruotate 90) = velo scuro in basso, NON replaceable.
- Testi:
  - Titolo `-LBKL6mczhnN9KR2W`: "PENSIONI", 157.3px heavy, bianco, center, 783x253 @ (149,82), lineHeight 1, letterSpacing -0.02. ~12 caratteri max a 157px (783/(0.42*157)=11.9). Nessun giallo.
  - Label su nero `-LB7p4Dk40rjKg18d`: " lavoratori italiani ", 64px bold bianco, rot -2.1, 635x77 @ (222,1042); il box nero e' highlight nativo; ~20 caratteri (spazi iniziali/finali = padding).
  - Freccia bianca `-LBnzNLqVpGpYC20r` 65x132 @ (508,1080), recolor nero->bianco, NON replaceable.
- Da cambiare: tutto il collage (se il concetto non e' "peso sopra i lavoratori", non usare). Funzione meme-concettuale: ottimo per "chi sta sopra / chi sotto".

## ddl p2 - cover-news con outlet + kicker serif + "tre senza" (id PBFG4NPzknTZXJlc)
- Verdetto: CLEAN. E' la cover-news canonica: logo testata (Il Sole 24 ORE) + titolo serif + slogan.
- Sfondo: rect `-LBtBqrCWgNwRlt5r` 1595x1986 (top -199) replaceable (cacciatore al tramonto), rect `-LBTRCszJjFcycfPZ` (stessa foto tagliata in basso 1595x837 @ top 950; replaceable), gradiente nero `-LBWtptfg52VgPp64` rot 90 (velo in alto, NON replaceable).
- Testi:
  - Logo testata `-LBT9S0qcWLmDgZHC`: immagine 251x55 @ (397,59) replaceable = "Il Sole 24 ORE" (mediaId MAHNlLPBfZ8) -> DA SOSTITUIRE/CANCELLARE (cancellare con delete_element se la fonte e' diversa).
  - Kicker serif `-LBCd2DDFTx84ljLT`: "Caccia, via libera del Senato al Ddl", 86.3px serif bold #f6e5d5 (crema), center, 1080x188 @ (0,142), lineHeight 1, letterSpacing -0.02. ~26 caratteri/riga, 2 righe (~50 caratteri totali).
  - "una riforma" `-LBVt8Wg7jCvnqNh3`: 83.6px heavy bianco, 694x100 @ (193,494). ~17 car., 1 riga.
  - "senza basi" `-LB9FlNs7HpgtXZGL`: 106.8px heavy bianco, 887x128 @ (96,568). ~18 car., 1 riga. Titolo su 2 box separati (headline-1, headline-2).
  - 3 label su nero, 70.8px bold bianco, rot -0.5: " senza dati " (437x84 @ (321,698)), " senza trasparenza " (651x84 @ (215,797)), " senza garanzie " (651x84 @ (215,898)). Il nero e' highlight nativo del testo; ~14-18 caratteri ciascuno (spazi di padding). Anafora in 3 voci, ognuna un box separato (si puo' cancellare 1).
  - Nessun giallo in questa pagina.
- Altri: logo ORA! standard.
- Da cambiare: logo testata (sostituire o cancellare), foto, tutti i testi.

## ddl p3 - INCOMPLETA/VARIANTE (id PBVBfV2wtb2LyQdf)
- Verdetto: INCOMPLETA. Sfondo bianco, foto cacciatore `-LBnt9LSGMS8FjqBx` (1080x720 @ (376,446): left 376 la sposta fuori pagina, sembra un tentativo di animazione/split), testo bianco su bianco "senza dati / senza trasparenza / senza garanzie" (3 righe in un unico box `-LB38dT5GMpPQngCV` 653x271 @ (248,204), 75.5px bold bianco, lineHeight 1.2, center). Non riusare. E' la versione "transizione" di p2 senza box neri e con foto spostata.

---------------------------------------------------------------------
# TEMPLATE 3: bonus_200_euro (EAHbd-RcYYo) - 6 pagine

Le note presentatore (notes) di p1 contengono il testo di 4 slide (comodo come esempio di copy).

## bonus p1 - cover-news con persona ritagliata + outlet + domanda (id PBD5CT1nhkTtmGq7)
- Verdetto: CLEAN come struttura (cover con outlet), ma contiene cut-out di Schlein.
- Sfondo: rect `-LB0rRfmg0c0btNWB` 1080x1440 (immagine 2043x1440 spostata -186) replaceable (foto sfocata Parlamento/politica); 2 shape gradiente (nero `-LB3TfF4NrhxWHBw7` ruotato -91; blu #193267 `-LBg1xzySqVPjGbDN`) NON replaceable.
- Elementi:
  - Logo testata `-LBS7SWj947ZcVPf2`: immagine 167x51 @ (457,57) replaceable = logo TODAY -> sostituire/cancellare.
  - Cut-out persona (Schlein) `-LB6JpS4B4Xz67xmX`: 754x477 @ (146,963), replaceable (immagine ritagliata PNG con trasparenza, mediaId MAHLnTLVcJA) -> se cambia il soggetto: cancellare o sostituire con un altro cut-out (consigliato: cancellare).
  - Due scarabocchi "?" bianchi `-LBpmgJNWwWpn6cvW` (125x205 @ (623,887)) e `-LB2C7RkvlPNSgpbz` (129x209 @ (293,880), rot -22), NOT replaceable (recolor bianco) = icone grafiche a mano (punti interrogativi). Eliminabili.
- Testi:
  - Titolo serif `-LBt9TqpkRRq8CThS`: "Schlein vuole dare 200 euro al mese ai "giovani" che lavorano", 74.7px serif bold bianco, center, 935x237 @ (73,125), lineHeight 1, letterSpacing -0.02. ~24-26 car/riga, 3 righe (~70-75 caratteri). Nessun giallo.
  - Gruppo `-LBTq5vKc8D1jsf2n` 941x428 @ (73,497): 2 shape nere (marker bar; `-LB4mHg7nqLqXl2fx` 567x85 @ (326,746), `-LBjhp9TbrcTZk1pz` 402x85 @ (116,833)) dietro il testo = i box neri su "TRATTENERE I" / "GIOVANI" -> marker NERI SEPARATI nel gruppo, posizione fissa: se cambia la lunghezza delle righe vanno riposizionate/ridimensionate manualmente; + testo etichetta " ma il punto e' " `-LB5CL3sqpwQ0Q1s4` 54.4px bold bianco rot -0.5 (736x65 @ (172,500)), highlight nero nativo; + headline `-LBxF0d9yPZbGTl4C` "basta aumentare un po' lo stipendio per trattenere i giovani in Italia?" 85.3px heavy bianco, center, 941x357 @ (73,568), lineHeight 1, 4 righe, ~21 car/riga (~85 caratteri). Nessun giallo (l'enfasi e' data dai marker neri, non da run gialli).
- Capacita' titolo: se il titolo supera 4 righe invade il cut-out/y 925.
- Da cambiare: logo TODAY, titolo, cut-out+punti interrogativi, marker neri (riposizionare), foto sfondo.

## bonus p2 - elenco anaforico "non chi..." (list/anaphora) con body gialli (id PBwVBx77QQtC3Clg)
- Verdetto: CLEAN. Pagina migliore per elenco anaforico con evidenziazioni gialle.
- Sfondo: background pagina immagine (MAGIb1GOecI, scuro astratto bokeh, replaceable) + rect ruotata `-LBnV0Dl18T8D62R9` 2224x2006 rot 97 (stessa immagine) + shape gradiente nero. Sfondo astratto/neutro: perfetto per qualunque tema (blu/nero bokeh). Tutta la serie bonus p2,3,4,5 usa quest'immagine astratta.
- Testi:
  - Intro `-LBLvBWmb31mdVShf`: 56px YAGdS #fafafa left, box 864x451 @ (108,108), lineHeight 1.15. Testo: "Partiamo dal dire che la misura principale riguarda **solo chi viene assunto o confermato** con contratto **subordinato a tempo indeterminato**.\n\nQuindi non tutti gli under 35..." RUN GIALLI #ffd957 bold: "solo chi viene assunto o confermato", "subordinato a tempo indeterminato". ~30 car/riga (864/(0.5*56)=31), 8-9 righe (~230 caratteri incl. riga vuota).
  - Elenco `-LBFLF7nk4fyFZ3t1`: 85.3px condensed (YACgEcYqQ), lineHeight 1.08, left, box 905x654 @ (108,615), bianco + gialli: "non chi e' **precario**\nnon chi fa gli **stage**\nnon chi lavora con **finte partite iva**\n\nnon chi e' gia' **fuori** dal perimetro del **posto fisso**". 5 run gialli. Capacita' ~21 car/riga (condensed ~0.4*85=34/riga? sul render ~22-24 caratteri/riga; il testo e' maiuscolo da rendering "all caps" del font). 8 righe totali con riga vuota (~150 caratteri). Pattern: 3 voci + riga vuota + 1 voce a 2 colori.
- Da cambiare: tutto il testo. Sfondo OK se si vuole mantenere neutro.

## bonus p3 - dati/numeri (data) (id PBbVV9fSYC65723T)
- Verdetto: CLEAN. Heading + body con numeri evidenziati in giallo.
- Sfondo: stesso bokeh astratto (rect ruotata 32 `-LBlc0Zc9wFLJQlb3` replaceable) + shape gradiente nero.
- Testi:
  - Heading `-LBZm0HrJNr8QnWLS`: "C'e' ANCHE IL PROBLEMA DELLE RISORSE", 85.3px condensed bianco, left, 495x286 @ (108,108), lineHeight 1.08. ~17-18 car/riga, 3 righe (~50 caratteri). Nessun giallo. Box stretto (495).
  - Body `-LB7nVQTmDKqm2ZVS`: 56px #fafafa, left, 788x707 @ (108,430), lineHeight 1.15. 3 paragrafi: "La proposta stanzia **700 milioni l'anno: abbastanza per circa 270 mila beneficiari**." / "Ma i giovani tra 25 e 34 anni in Italia sono **oltre 6 milioni**." / "E il numero cresce ancora...". GIALLI bold: "700 milioni l'anno: abbastanza per circa 270 mila beneficiari", "oltre 6 milioni". ~28 car/riga, ~16 righe (~330 caratteri).
- Da cambiare: testo.

## bonus p4 - explanation/rischio con 2 giallo (id PB4d8fkYR70chWLM)
- Verdetto: CLEAN (solo testo lungo). Funzione: problema/argomentazione.
- Sfondo: bokeh (rect ruotata 163 `-LBBTlcmHg45yH4pV` replaceable), nessun gradiente.
- Testo `-LByDx7WrhXg0BBCk`: 56px #fafafa left, box 864x1027 @ (108,107), lineHeight 1.15. 3 paragrafi. GIALLI bold: " chi ha gia' un contratto stabile", "quanti riescono davvero ad accedere a un lavoro stabile e produttivo". ~31 car/riga, ~17 righe (~480 caratteri).
- Logo locked.

## bonus p5 - proposta/sfida con titolo condensed + body (id PBWWkk10JhkmB2WQ)
- Verdetto: CLEAN. Funzione: proposta / "la vera sfida" (titolo grande + 2 paragrafi).
- Sfondo: bokeh blu/dorato (rect ruotata 163 `-LB9VZP35jgR6C73r` replaceable, immagine MAHLnSITFlo).
- Testo unico `-LBCnnXj9jrtr5Cn9`: 864x1066 @ (108,108); parte 1 titolo 85.3px condensed bianco "La vera sfida **non e' distribuire** altri bonus." (giallo #ffd957 su "non e' distribuire", il titolo e' ~3 righe: ~22 car/riga); 1 riga vuota; parte 2 56px: "E' **liberare risorse** per investire in innovazione, tecnologia, ricerca e formazione, rendendo l'Italia un Paese dove creare valore conviene.\n\n**Meno spesa assistenziale improduttiva**, piu' attenzione alla sostenibilita' del sistema pensionistico e un **fisco piu' equo e trasparente.**" Grassetti BIANCHI (non gialli) su "liberare risorse", "Meno spesa assistenziale improduttiva", "fisco piu' equo e trasparente."; unico giallo = "non e' distribuire" nel titolo. Un solo box con 2 corpi di font diversi (85 e 56): l'altezza totale e' ~1066, quindi capacita' complessiva: titolo ~50 car + corpo ~340 car.
- Da cambiare: testo.

## bonus p6 - closing + CTA (id PB0s3bC2NlvQQDJg)
- Verdetto: **NON USARE** (v3). Non è più la chiusura (la CTA si fa sempre dal modello `DAHbZG4u9gU` p.2) e ha un logo ORA! diverso e bloccato (271x83 a top 1332) che stona con le altre pagine; il claim e' un unico tratto giallo (frase intera gialla). Per una sintesi finale usa la `cta-fusa` o OGM p2.
- Sfondo: shape (non rect) con riempimento immagine `-LBsXHklRcqNH9mM0` 3286x1688 (left -1399) replaceable (folla/palazzetto, mediaId MAGknDn8pYw), bg pagina #2d312e; shape gradiente nero `-LBWq8NJYKlWH6TM4` ruotata -65 (velo scuro verso il basso).
- Logo ORA! diverso e locked: `-LBhw3CZlnD4WFpB3` 271x83 @ (404,1332), mediaId MAHBaDDvgXk.
- Testi:
  - Claim `-LBF6CT0FFQ6SqhX3`: "I giovani non restano per 200 euro in piu'. Restano dove vedono un futuro.", 64px heavy #ffd957 (TUTTO giallo, un solo run), center, 762x325 @ (159,513), lineHeight 0.97, letterSpacing -0.04. ~30 car/riga, 4 righe (~110 caratteri). Sostituibile con find_and_replace mantenendo giallo (run unico).
  - Gruppo CTA `-LBXrP6ZtmFgk25dJ` @ (108,950) 723x375: "Iscriviti e partecipa" (67.5px bold #ffd957, 616x81 @ (108,950)), "per approfondire e sostenere le nostre proposte." (54.5px bianco, 723x301 @ (108,1024)), pillola LINK IN BIO (shape stroke bianco 4px r18, 273x70 @ (108,1163)) + testo "link in bio" 40px medium bianco (239x47 @ (125,1174)). I figli del gruppo si editano con locator composto.
- Differenza con OGM p6: bonus p6 ha il claim giallo grande centrato; OGM p6 ha il body strutturato "cosa deve fare".

---------------------------------------------------------------------
# CATALOGO PER FUNZIONE

Una pagina di partenza per funzione (nei test v2 le "seconde scelte" producevano caroselli diversi a ogni esecuzione: usa la seconda solo se la prima non regge il testo). Il layout corrispondente è in `ricette-impaginazione.md`.

| Funzione / layout | Pagina | Seconda scelta | Note |
|---|---|---|---|
| Copertina formula A, C, H, K | ddl p2 | OGM p6 | `copertine-e-visual.md` §4 |
| Copertina formula B, R (serif) | bonus p1 | ddl p2 | |
| Copertina formula D | OGM p2 | - | |
| Copertina formula E, slide `leggera` | OGM p1 | bonus p5 (solo titolo) | germoglio da eliminare |
| Contesto, `testo-alto`, `corpo-tesi`, `serie` | OGM p6 (gruppo CTA eliminato) | bonus p5 | |
| Spiegazione con kicker e freccia | OGM p3 | - | |
| `tesi`, spiegazione lunga solo testo | bonus p4 (2 gialli) | OGM p5 (solo grassetto) | |
| `elenco`, anafora | bonus p2 | ddl p2 (3 etichette) | |
| `elenco-titoletti` (proposte) | OGM p6 | bonus p5 (titoletti in grassetto) | |
| `numero`, `numero-laterale`, `soglia`, `requisiti`, `confronto-2` | ddl p2 | OGM p6 (numero nel titolo) | slide su fondo pieno o neutro |
| `numero-nel-titolo`, `numero-elenco` | OGM p6 | - | |
| `confronto-3` a righe, `barre-3` (testi) | bonus p2 | ddl p2 | barre con `insert_shape` |
| `card` (A/B), `card-nota`, `timeline` | OGM p4 | - | scritte a mano eliminate |
| Dati dentro un testo (ripiego) | bonus p3 | - | solo se il numero non è il punto della slide |
| `nuvola-etichette` (cause, sfide) | OGM p2 (com'è, come slide interna) | - | etichette a mano senza maiuscole accentate |
| `dato-frase` | bonus p3 | OGM p5 | |
| `numeri-impilati` | ddl p2 | - | |
| `prima-oggi`, `confronto-paese`, `scaletta`, copertine V e W | OGM p4 | - | note a mano tenute se il piano le usa |
| `grafico-divergente` | ddl p2 + bonus p2 (testi) | - | barre con `insert_shape`; serve pagina modello |
| `lavagna-proposte` | OGM p6 | + OGM p3 per il titolo a mano | foto della lavagna dal web |
| `paragrafo-su-barre`, `serie-carte`, copertina U | OGM p1 | - | evidenziatore nativo del sottotitolo |
| `corpo-tesi-corpo`, copertina G | OGM p6 | - | |
| Copertine S, N2 / T, O | ddl p2, bonus p1 / OGM p2 | - | `copertine-e-visual.md` §4 |
| Chiusura | modello `DAHbZG4u9gU` p2 | OGM p6 com'è (`cta-fusa-proposte`) | `chiusura-cta.md` |

# MODELLI DELLE MODALITÀ (design normali, sorgenti di `merge-designs`)

| Modello | ID | Formato | Pagine | Stato |
|---|---|---|---|---|
| Campagna "Il voto è tuo" | [da indicare dal team] | 4:5 | copertina sagoma, copertina foto, proposta numerata, tutorial A e B, riepilogo, chiusura (`kit-campagna-il-voto-e-tuo.md` §3) | da creare o confermare (il template di sistema "Il voto è tuo" dell'account è il modello attuale?) |
| Racconto evento | [da indicare dal team] | 3:4 | copertina luogo + domanda, doppio luogo, collage 2 foto, foto singola, frase su foto, chiusura | da creare |
| Ripiego evento senza modello | `DAHbZG4u9gU` p.2 | 3:4 | foto singola (commento, slogan e CTA eliminati) e chiusura | da verificare |

Pagine da non usare:
- **OGM p7, p8, p9, p10, p11**: nascoste nel template (sezione in testa a questo file);
- **ddl p3**: incompleta (bianco su bianco, foto fuori pagina);
- **bonus p6**: logo diverso e bloccato, chiusura superata.

## Slot che supportano giallo bicolore (find_and_replace_text sui run gialli esistenti)
- OGM p2 `-LBc2TsqbT6s0s7Yt`: 4 run gialli (agricoltori / bisogno / strumenti concreti / sfide).
- OGM p4 `-LB494Stc9XB5RBGh`: 2 run gialli ("NGT" in italic, "due categorie").
- OGM p6 `-LBrKt0zbfms8tz28`: 1 (ITALIA). OGM p6 `-LB3rfTDMmxFYZvbG`: 5 (procedure rapide, trasparenti, criteri scientifici, sperimentazione, commercializzazione). "Iscriviti e partecipa" tutto giallo.
- (OGM p7: pagina nascosta, non usare.)
- bonus p2 `-LBLvBWmb31mdVShf`: 2 run; `-LBFLF7nk4fyFZ3t1`: 5 run.
- bonus p3 `-LB7nVQTmDKqm2ZVS`: 2 run; bonus p4 `-LByDx7WrhXg0BBCk`: 2 run; bonus p5 `-LBCnnXj9jrtr5Cn9`: 1 run nel titolo.
- OGM p6 "Iscriviti e partecipa": giallo bold (un run). (bonus p6: non usare.)
- Giallo come FILL (non testo): OGM p4 label NGT-1/NGT-2 (highlight giallo del testo, non modificabile come colore di run): servono per titoletti, anni della `timeline`, etichette. (OGM p9 e p11: nascoste.)

## Slot SENZA giallo (solo bianco/nero/bold)
- OGM p1, p3 (body), p5, p8, p9, p10, ddl p1/p2, bonus p1: usano solo bianco/bold/nero/highlight nero; per ottenere giallo servirebbe cambiare altro template. Non usare format_text per colorare sottostringhe.

## Avvertenze operative
- find_and_replace_text: find_text deve coincidere ESATTAMENTE con il testo del run (compresi spazi/accapo, vedi " ma il punto e' " con spazi di padding). Per box con highlight nativo (label su nero) mantenere gli spazi iniziali/finali.
- Elementi group: usare il locator completo del figlio (`PageId-GroupId-ChildId`).
- Per cambiare la lunghezza del testo nei box con `lineHeight` basso il testo cresce verso il basso (ancoraggio start): verificare la collisione con elementi sotto e con il logo (top ~1319-1335).
