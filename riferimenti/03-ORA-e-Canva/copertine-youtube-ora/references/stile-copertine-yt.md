# Stile copertine YouTube ORA! — riferimento completo

Indice: 1. Requisiti di YouTube · 2. Identità visiva · 3. Regole di composizione · 4. Catalogo dei formati (template) · 5. Scrivere il titolo · 6. Nomi, ruoli e loghi esterni · 7. Checklist finale

Fonte: analisi delle 119 copertine di "ORA! COPERTINE YT" (`DAHWZvon-1s`) e lettura degli elementi del template `DAHbSIM3c6Y`. Le misure sono in pixel sulla pagina 1280×720.

---

## 1. Requisiti di YouTube

- Pagina **1280×720** (16:9). Esportazione in **JPG** (qualità 85–90) o PNG, **massimo 2 MB**.
- La miniatura viene vista quasi sempre **piccola**: nella colonna dei suggeriti è circa 168×94. Il titolo deve leggersi anche lì. Se una parola si legge solo in grande, è di troppo.
- In basso a destra YouTube sovrappone la **durata del video**. Nelle miniature piccole copre circa l'area **x 1010–1280, y 585–720**. Lì non vanno nomi, parole del titolo né il logo della trasmissione. `scripts/anteprima_youtube.py` la mostra in rosso.
- In alto a destra, sul computer, compaiono le icone "guarda più tardi" e "aggiungi alla coda" al passaggio del mouse. Il logo piccolo in alto a destra va bene, ma il testo è meglio di no.

## 2. Identità visiva

**Colori** (dalla pagina del brand, pagina 1 del template)

| Colore | Uso |
|---|---|
| `#ffd957` giallo ORA | parola chiave, cognomi, città; sfondi e cerchi del logo |
| `#fafafa` / `#ffffff` bianco | resto del titolo, nomi propri |
| `#000000` nero | logo su sfondi chiari |
| `#332e32` grigio scuro | colore di supporto |
| `#407282` blu petrolio | colore di supporto, poco usato |
| `#eeeeee` grigio chiaro | colore di supporto |

**Font**

- **Poppins Black** (`YAFdJjbTu24,1`, peso "heavy"), MAIUSCOLO. È il font di **tutti** i titoli e i nomi delle copertine recenti.
- La pagina del brand mostra anche Spline Sans (`YAGdS-jzDEo,0`) e due condensati (`YAEzv44m-7M,0`, `YAEp6dEg5M8,0`). Comparivano nelle copertine vecchie e oggi non si usano per i titoli.
- Interlinea **0,78** per i titoli e **0,9** per i nomi su una riga. Spaziatura tra lettere **0,021**.
- Le caselle di testo del template hanno già un'ombra morbida che stacca il testo dalla foto. L'API non sa crearla: per questo i testi si fanno sempre partendo dalle caselle esistenti.
- Le caselle mostrano il testo in maiuscolo anche se è scritto in minuscolo. Scrivilo comunque in maiuscolo, così il risultato non dipende dall'impostazione della casella.

**Loghi e grafiche ricorrenti**

| Asset | Cos'è | Dove si usa |
|---|---|---|
| `MAHYGQyMQlM` | ((ORA!)) bianco, 211×60 | sfondi scuri, in alto al centro (top ≈ 12–42) |
| `MAG0ko-mftk` | ((ORA!)) nero ("ora n.svg") | sfondi chiari, in alto al centro (95–177 px di larghezza) o in alto a destra |
| `MAHLzkqn5ic` | ((ORA!)) nel cerchio giallo | copertine TV, sopra il riquadro dell'ospite di ORA |
| `MAGfE3-9QQI` + `MAGdUZH6KIQ` | logo tondo con le persone + onde | pagina del brand; non usato nelle copertine recenti |
| `MAHCCOZlXB8` | "Blur Rectangle Box", ombra nera sfocata | dietro ai testi quando lo sfondo è chiaro (Pensieri del segretario) |
| `MAHXcsNhzIc` | spilla rossa 📍 | davanti al nome della città |

Alcuni asset appartengono a colleghi del team. Se `update_fill` con uno di questi ID dà un errore di permesso, copia una pagina che contiene già l'immagine.

## 3. Regole di composizione

1. **Una foto vera fa da sfondo a tutta la pagina.** Può essere un fotogramma del video o una foto di contesto: il luogo, l'oggetto del tema, la bandiera. Se è chiara o piena di dettagli, va scurita, sfocata o messa dietro l'ombra `MAHCCOZlXB8`.
2. **Le persone sono scontornate e grandi.** Il busto esce dal bordo inferiore e spesso anche dai lati. I volti non vanno mai coperti dal testo. Con più persone, quella più importante sta davanti ed è la più grande.
3. **Il titolo sta in un terzo libero della pagina:** in alto (top 80–200) quando le persone sono in basso, in basso (top 430–600) quando la parte alta serve alla foto. Va allineato a sinistra o al centro, come nella pagina di partenza.
4. **Lascia almeno ~45 px dai bordi** (le copertine usano 43–107 px). Rispetta la zona durata del §1.
5. **Il logo ((ORA!)) è piccolo** (95–211 px di larghezza) **e in alto**, di solito al centro. Va bianco sugli sfondi scuri e nero su quelli chiari. Uno solo per copertina.
6. **Il contrasto si controlla a 168 px.** Se il testo bianco non si legge sulla foto, cambia la foto, scuriscila o aggiungi l'ombra. Non rimpicciolire il titolo per farlo stare.

## 4. Catalogo dei formati — template `DAHbSIM3c6Y`

Si copia **una sola pagina** (`copy-design` con `page_numbers: [N]`) e si sostituiscono foto e testi. Gli ID degli elementi cambiano a ogni copia: riconosci gli elementi per tipo, testo e posizione, mai per ID.

**Pagina 1 — Brand.** Colori, font e loghi. Non è un formato: serve solo da riferimento.

**Pagina 2 — Evento / panel con relatori.** Da usare per le conferenze, i dibattiti dal vivo e le presentazioni sul territorio.
- Fotogramma dell'evento a tutta pagina: rettangolo 1313×720, left −33.
- Logo bianco `MAHYGQyMQlM` 211×60, top 12, centrato (left 534).
- Titolo: top 84, left 107, larghezza 1067, **76 px**, una riga. È **una casella con due colori**: bianco più la parola chiave gialla ("UNA VISIONE PER **VICENZA**").
- Nomi: 3 caselle a top 433 (left 72 / 526 / 973), **49 px**, su due righe: nome bianco, cognome giallo.
- Ruoli: 3 caselle a top 521, 21 px, bianchi e centrati sotto i nomi. Il ruolo si legge male in piccolo: tienilo corto o portalo a 26–30 px.
- I nomi vanno sotto ogni relatore. L'API non può duplicare le caselle di testo: con 2 relatori elimina la casella in più e sposta le altre; con 4 o più metti solo i nomi principali oppure scegli un'altra pagina.

**Pagina 3 — Tema con due persone ai lati.** Da usare quando il titolo è forte e corto (2–3 parole) e due persone si "fronteggiano".
- Foto di contesto a tutta pagina, come sfondo della pagina.
- Persona sinistra: 594×639, left −202, top 234. Persona destra: 672×1133, left 882, top 209, **specchiata** per guardare verso il centro.
- Titolo: top 0, left 38, larghezza 823, **126 px**, centrato, due righe. È una casella con due colori: riga 1 bianca, riga 2 gialla ("ORA! E / **L'ISLAM**").
- Nessun logo nella pagina originale: aggiungi `MAG0ko-mftk` o `MAHYGQyMQlM` piccolo in alto a destra se c'è spazio.

**Pagina 4 — Tema con ospiti in fila.** Da usare per approfondimenti e dibattiti con 2–3 ospiti in collegamento.
- Sfondo a tutta pagina: rettangolo 1294×720, con l'oggetto del tema a destra (qui la bilancia).
- Titolo **giallo** 90 px: top 80, left 43, una riga, allineato a sinistra.
- Sottotitolo **bianco** 63 px: top 169, left 43, una riga.
- Logo bianco 211×60: top 42, centrato.
- Persone in basso a sinistra, sovrapposte: 770×959 a left −258, 572×572 a left 73 e 870×1181 a left 139 (quella davanti).

**Pagina 5 — Tema con una persona.** Da usare per le spiegazioni di un singolo esperto.
- Foto di contesto come sfondo della pagina (cielo e bandiera UE).
- Persona: 823×1117, left −243, top 108, a sinistra.
- Logo nero piccolo 102×31: top 56, centrato.
- Titolo in basso a destra: top 431, left 517, larghezza 763, **105 px**, allineato a sinistra, 2–3 righe. È una casella con due colori: righe bianche e ultima parola gialla ("MERCATO / DEI CAPITALI / **EUROPEO**").
- Attenzione: l'ultima riga arriva vicino alla zona durata. Con titoli lunghi riduci a 95 px o alza la casella.

**Pagina 6 — Pensieri del segretario** (serie). Da usare per i video in webcam del segretario.
- Sfondo della pagina: lo stesso fotogramma sfocato.
- Fotogramma nitido: 1164×655, left 288, top 72. Esce a destra e in basso.
- Ombra `MAHCCOZlXB8`: 977×518, left −237, top 121, dietro ai testi.
- Titolo della serie "PENSIERI DEL / SEGRETARIO": **giallo 96 px**, top 181, left 53, larghezza 760. Non si cambia.
- Argomento: **bianco 75 px**, top 346, left 53, larghezza 724, fino a 3 righe di 1–3 parole ("RACCOLTA FIRME / TESSERAMENTO / ALLEANZE").
- Logo nero 95×29: top 58, centrato.

**Pagina 7 — Dove ci collochiamo? [città]** (serie). Da usare per gli incontri sul territorio.
- Foto della città come sfondo della pagina.
- Persona: 644×918, left −169, top 117, a sinistra.
- "DOVE CI COLLOCHIAMO?": **bianco 75 px**, interlinea 0,9, top 497, left 153, larghezza 984.
- Spilla `MAHXcsNhzIc`: 44×94, left 461, top 566.
- Città: **gialla 75 px**, top 571, left 483. Il testo inizia con **due spazi** per lasciare posto alla spilla ("  TRIESTE"): mantienili.
- Logo nero 136×41: top 76, left 1069 (in alto a destra).

**Pagina 8 — Ospite in TV, nome su una riga.** Da usare per un'ospitata in cui basta il nome.
- Fotogramma della trasmissione a tutta pagina: rettangolo 1286×720, left −6.
- Nome: **giallo 64 px**, top 605, left 93, una riga ("MICHELE BOLDRIN").
- "OSPITE  A": bianco 56 px, top 610, left 722 (due spazi interni).
- Logo della trasmissione: 129×81, top 610, left 1015. **È nella zona durata.** Preferisci spostare la riga in alto (top ≈ 40) oppure usare la pagina 9.

**Pagina 9 — Ospite in TV, nome su due righe e loghi dei partiti.** Da usare per i dibattiti con ospiti di altri partiti.
- Fotogramma della trasmissione a tutta pagina (1285×720).
- Nome **bianco 64 px**: top 480, left 177. Cognome **giallo 72 px**: top 542, left 177. "OSPITE  ": bianco 64 px, top 547, left 674.
- Logo della trasmissione: 171×160, left 932, top 463.
- Logo ORA nel cerchio giallo `MAHLzkqn5ic`: ~125 px, sopra il riquadro dell'ospite di ORA.
- Logo di partito (~124 px) sopra ogni altro ospite. Qui c'è quello di FdI, `MAHHB_bykz8`.

**Pagina 10 — Radio.** Da usare per i collegamenti audio senza immagini utili.
- Sfondo della pagina: sfumatura da `#ffd957` a `#ffffff` (orizzontale).
- Logo nero 177×54: top 45, centrato.
- Logo della radio: 379×173, left 72, top 154.
- Persona: 894×1287, left 646, top −18, a destra.
- Nome **bianco 94 px**: top 360, left 31. Cognome **giallo 107 px**: top 452, left 31.

**Come scegliere il formato**

| Il video è… | Pagina |
|---|---|
| il segretario in webcam che parla da solo | 6 |
| un incontro in una città o una tappa del tour | 7 (oppure 2 se contano i relatori) |
| una conferenza o un panel dal vivo con 3 relatori | 2 |
| un approfondimento con 2–3 ospiti su un tema | 4 |
| la spiegazione di un tema da parte di una persona | 5 |
| un tema "contro" o "e" (A e B, ORA! e X) con due volti | 3 |
| un'ospitata in TV | 9 (se ci sono altri partiti), altrimenti 8 |
| un'intervista in radio | 10 |

Se nessuno corrisponde, prendi la pagina con la **struttura del titolo** più simile e dillo all'utente. Non inventare un formato nuovo senza chiederlo.

## 5. Scrivere il titolo

- **Da 2 a 6 parole**, al massimo 3 righe da 1–3 parole. Nessuna frase completa con soggetto, verbo e complemento.
- **Una parola chiave in giallo**: il luogo, il numero, il nome proprio, il concetto che ferma lo scroll (VICENZA, 2027, EUROPEO, L'ISLAM, FIAMME). Al massimo due parole gialle.
- Le domande funzionano: "DOVE CI COLLOCHIAMO?", "QUALI RIFORME?", "LA VOGLIAMO FARE O NO?".
- I nomi delle serie non cambiano mai: "PENSIERI DEL SEGRETARIO", "DOVE CI COLLOCHIAMO?".
- Usa l'apostrofo tipografico (L’ISLAM, D’ITALIA) e gli accenti maiuscoli corretti (È, PERCHÉ, CITTÀ).
- Il titolo della copertina **non ripete** il titolo del video su YouTube: lo completa. Proponi i due insieme.
- Prendi le parole dalla trascrizione: le espressioni forti dette nel video sono spesso il titolo migliore.

Esempi reali dall'archivio, divisi per formato:
- Tema: "LEGGE DI BILANCIO 2027 / ANDIAMO NEL DETTAGLIO", "MERCATO DEI CAPITALI **EUROPEO**", "PIAZZE D'ITALIA E D'EUROPA IN **FIAMME**", "TASSA **EU** SU CARBONIO (ETS) / QUALI RIFORME?", "IL CROLLO DEL MERCATO / AUTOMOTIVE EUROPEO"
- Serie: "**PENSIERI DEL SEGRETARIO** / AGGIORNAMENTI DI NOVEMBRE", "DOVE CI COLLOCHIAMO? / 📍**BARI**"
- Evento: "UNA VISIONE PER **VICENZA**", "**PANEL** / LEGGE ELETTORALE", "GIOVANI LAVORO UNIVERSITÀ / 📍**LECCE**"
- Domanda: "L'ALTERNATIVA LA VOGLIAMO **FARE O NO?**", "DOVE VA **PADOVA**?"

## 6. Nomi, ruoli e loghi esterni

- Nome bianco e cognome giallo, sempre. Su una riga ("MICHELE **BOLDRIN**") o su due.
- Il ruolo va sotto il nome, corto: "SEGRETARIO ORA!", "SINDACO DI VICENZA", "GIORNALISTA".
- I nomi delle persone **li fornisce l'utente** o si leggono nel video: un sottopancia, un cartello, il nome del file, la presentazione nella trascrizione. **Non dedurre mai chi è una persona dal volto.** Se non sai il nome, chiedilo.
- Loghi di trasmissioni e partiti: usa quelli già presenti nell'archivio o nel fotogramma. Se non ci sono, chiedi all'utente di caricarli. Il logo di un partito si mette sopra la persona che lo rappresenta solo se è indicato nel video (sottopancia) o se lo dice l'utente.

## 7. Checklist finale (prima del commit)

- [ ] Pagina 1280×720, un solo logo ((ORA!)), piccolo e in alto
- [ ] Titolo di 2–6 parole in Poppins Black maiuscolo, bianco con 1–2 parole gialle, preso da una casella del template
- [ ] Il titolo si legge nella miniatura da 168 px (`anteprima_youtube.py`)
- [ ] Niente testo o loghi nella zona durata (x > 1010 e y > 585)
- [ ] Nessun volto coperto da testo o loghi; le persone scontornate non hanno aloni o pezzi mancanti
- [ ] Margini di almeno ~45 px; niente testo tagliato dal bordo
- [ ] Nomi corretti (nome bianco, cognome giallo) e verificati con l'utente
- [ ] Contrasto sufficiente: sfondi chiari scuriti o con l'ombra dietro al testo
- [ ] Il design sta nella cartella post prodotti (o in quella indicata dall'utente) e ha un titolo riconoscibile
- [ ] JPG esportato sotto i 2 MB e salvato accanto al video
