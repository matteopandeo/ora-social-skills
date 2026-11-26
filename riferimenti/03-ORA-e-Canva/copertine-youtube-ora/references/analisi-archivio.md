# Analisi dell'archivio "ORA! COPERTINE YT"

Design `DAHWZvon-1s`, 119 pagine da 1280×720, in ordine dalla più recente (pagina 2) alla più vecchia (pagina 119). La pagina 1 è la scheda del brand. Analisi del 18 novembre 2026: le pagine nuove si aggiungono in cima, quindi i numeri di pagina citati qui slittano nel tempo.

## Cosa c'è dentro (conteggi approssimativi)

| Tipo | Pagine | Quante |
|---|---|---|
| Ospite in TV (Rosso&Nero, Focus, A carte scoperte, L'aria che tira, Class CNBC, Omnibus, Ring…) | 14, 22–50 | circa 30 |
| Ospite in radio (Radio 24, Radio 24 Veneto, Radio Roma) | 27, 52–59 | circa 8 |
| Argomento con uno o più ospiti | 3–8, 12, 17–19, 60–61, 66, 68–69, 71–79, 88–90, 92, 95–96 | circa 30 |
| Eventi e territorio (panel, città con 📍, consigli comunali) | 2, 13, 15–16, 20, 62–65, 67, 91, 93–94, 116 | circa 15 |
| Pensieri del segretario | 9–11, 21, 70, 110 | 6 |
| Serie più vecchie (Alla buon'ORA!, È ORA! di parità, Drin Drin, Studio medico politico, Notizie da Treviso, Donne per la politica, Posizioni, Mezz'ORA!, Dove ci collochiamo? prima versione) | 80–86, 97–100, 106–109, 112, 117 | circa 20 |
| Annunci e campagne (Piazze dell'ovvio, Verso il 2026, 6 campagne…) | 101–105, 111, 119 | circa 7 |
| Pagine di lavoro, non copertine | 1 (brand), 51 (logo Focus), 115 (segnaposto), 118 (sfondo) | 4 |

## Come è cambiato lo stile

**Copertine recenti (≈ pagine 2–69): uno stile unico, già maturo.**
- Titoli in Poppins Black maiuscolo, bianchi con una parola chiave gialla `#ffd957`, interlinea stretta (0,78) e ombra morbida.
- Foto vere a tutta pagina e persone scontornate grandi, che escono dal bordo.
- Logo ((ORA!)) piccolo in alto al centro, bianco o nero a seconda dello sfondo.
- Nome bianco e cognome giallo.

**Copertine più vecchie (≈ pagine 70–119): tanti stili diversi.**
- Font condensati (quelli della pagina del brand), nomi scritti a mano con le frecce, sfondi a sfumature arcobaleno, cartigli gialli a parallelogramma, etichette "LIVE".
- Ogni serie aveva la sua grafica.

## Cose da migliorare

1. **Il brand dice una cosa, le copertine un'altra.** La pagina del brand indica Spline Sans e due condensati, ma da mesi le copertine usano Poppins Black. Conviene aggiornare la pagina del brand.
2. **Due versioni per "ospite".** Alcune copertine hanno "MICHELE BOLDRIN ospite a [logo]" su una riga (34–39, 43–49); altre il nome su due righe con "OSPITE" (24–25, 29–33, 40–42, 50). Conviene sceglierne una. La seconda si legge meglio in piccolo.
3. **Il logo ((ORA!)) cambia spesso.** Compare in alto al centro, in alto a destra, nel cerchio giallo, come adesivo, come etichetta in un angolo o in basso a destra. Lo standard di fatto è piccolo in alto al centro.
4. **Testi troppo piccoli.** I ruoli sotto i nomi (21 px) e alcune righe secondarie non si leggono sul telefono. Sotto i ~40 px è meglio non scrivere niente di importante.
5. **Zona della durata.** Alcuni loghi e alcune scritte stanno in basso a destra, dove YouTube mette la durata del video: per esempio i loghi delle trasmissioni (28, 46, 47, 49), il logo ORA (90, 116) e la data (94). Nelle miniature piccole spariscono.
6. **Copertine senza titolo.** Le pagine 14, 44, 54, 55, 59 e 65 sono fotogrammi o fotografie senza testo. Anche solo nome e trasmissione aumentano i clic.
7. **Archivio troppo grande per l'automazione.** Con 119 pagine il design non si può aprire in modifica via API. Per questo c'è il template compatto `DAHbSIM3c6Y`. Conviene anche dividere l'archivio per anno o per serie.

## Il template ricavato

"TEMPLATE copertine YouTube – formati ORA" (`DAHbSIM3c6Y`, nella cartella template `FAHZ-UWrjSk`): 10 pagine copiate dall'archivio, una per formato. Misure ed elementi sono descritti in `stile-copertine-yt.md` §4. Se in futuro nasce un formato nuovo, aggiungi la pagina al template e la sua scheda al catalogo.
