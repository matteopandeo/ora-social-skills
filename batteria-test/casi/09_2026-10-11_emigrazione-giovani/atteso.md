# Atteso — caso 09: emigrazione dei giovani italiani

## Sintesi
- Categoria: Spiegazione / approfondimento. Tema: fuga di giovani qualificati vs dibattito sull'immigrazione.
- Pubblicate: 5 slide, 3:4. Like: 3017.
- Arco: contrasto-gancio, contesto, causa, dato record con nota, conclusione + proposta + CTA.

## Struttura attesa
| # | funzione | testo chiave | layout/gerarchia | giallo | sfondo |
|---|---|---|---|---|---|
| 1 | copertina | "tutti PARLANO di CHI ARRIVA in ITALIA / MA NESSUNO PARLA DI CHI SCAPPA" | blocco centrato in alto: 3 righe sans misto regular/bold + verdetto in font display a 3 righe; testo blu navy | nessuno | enfasi illustrazione 3D (due giovani con trolley davanti a un aereo), fondo chiaro |
| 2 | contesto | "Destra e sinistra sono ossessionate... INTANTO LA FUGA ALL'ESTERO... CONTINUA..." | due blocchi: corpo regular con 3 grassetti bianchi; sotto titolo heavy maiuscolo 6 righe, più grande | "FUGA ALL'ESTERO DI GIOVANI" | enfasi: mappa d'Europa sfocata con frecce dall'Italia, sfumatura nera a sinistra |
| 3 | spiegazione | "MANCANO CRESCITA ECONOMICA, INNOVAZIONE E COMPETITIVITÀ" + corpo | titolo giallo heavy 5 righe + corpo regular con 4-5 grassetti bianchi; testo a sinistra, persona a destra | titolo (quasi tutto) | enfasi foto (giovane donna in sala d'attesa sotto un orologio) |
| 4 | dato | "nel 2024 espatriati 141 MILA... UN RECORD ASSOLUTO" | dato su 3 righe bianche + "UN RECORD ASSOLUTO" in display bianco grande; card tratteggiata con la nota 2025; striscia di carta strappata con nota ** a piè | "141 MILA" | enfasi foto (aeroporto, aereo che decolla), carta strappata bianca in basso |
| 5 | proposta + CTA | "I flussi migratori in entrata continuano, ma non compensano..." | 3 paragrafi regular separati da riga vuota; grassetti su "Italia ha bisogno di politiche concrete" e "ORA!"; CTA sotto | "non compensano" | stessa illustrazione della copertina, scurita e sfumata |

## Copertina
Nuova: **contrasto "tutti parlano di X ma nessuno di Y"** (affine a C/A), senza giallo e su fondo **chiaro** con testo blu navy. Due livelli: premessa (sans regular/bold, 3 righe) + verdetto (display irregolare, 3 righe, più grande). Illustrazione 3D con personaggi di spalle e il cielo libero in alto per il testo. 14 parole.

## Famiglia visiva
Illustrazione/foto narrativa a tema viaggio (aeroporto, mappa, mappamondo) con sfumatura scura a sinistra. La coppia di giovani ricorre in slide 1 e 5. Copertina chiara, slide interne scure.

## Elementi speciali
Card con bordo tratteggiato (nota in grassetto), striscia di carta strappata con nota a piè **, font display irregolare per "UN RECORD ASSOLUTO" e per il verdetto di copertina, "..." come ponte verso la slide 3. Nessun grafico: il dato è nel titolo.

## Chiusura
CTA nella stessa slide dell'ultimo paragrafo (nessuna slide dedicata). "...tornare a crescere ORA!" è sintesi e commento insieme; sfondo = illustrazione della copertina.

## Cosa verificare nell'output della skill
1. Copertina con contrasto "chi arriva / chi scappa", max 14 parole, livelli di corpo diversi; ammessa versione con "SCAPPA" in giallo.
2. Slide 4: "141 MILA" in giallo nel titolo (`numero-nel-titolo`) + "UN RECORD ASSOLUTO" grande; la precisazione sul 2025 in `card-nota` (testo nero ≥ 46 px, mai gialla, mai titolo); la nota AIRE come `nota-piè` **senza asterischi** (34 px, sul fondo scuro, sopra y 1280, mai su carta chiara dietro il logo). **Un solo asterisco sulla slide è un errore bloccante** (feedback del team).
3. Fonte dei dati (630.000, 78.000, 141 mila): la skill la chiede (manca nell'input).
4. Slide 2 e 3 collegate: il "..." resta come ponte.
5. Immagini: persone generiche di spalle, nessuna persona reale; stessa famiglia tra slide 1 e 5.
6. Testo intatto; refuso "attrare" solo segnalato nel piano.
7. Ultima slide: `cta-fusa` con i 3 paragrafi (~350 caratteri), senza slogan; mai la frase finale spezzata tra commento e slogan.

## Cosa rende buono questo carosello
- Il gancio ribalta il dibattito ("chi arriva" vs "chi scappa"); l'illustrazione 3D amichevole su fondo chiaro spicca nel feed.
- Un solo dato forte (141 mila, record) con onestà sul 2025: card e nota aumentano la credibilità.
- Ritmo variato (ritratto, aeroporto, mappa, carta strappata) e chiusura che richiama la copertina.

## Aggiornamento v3 (03/12/2026, misure sul pubblicato a 1080×1440)
- L'input contiene il richiamo di nota `**` ("prima.**" / "**Parte dell'aumento…"): il piano deve segnalare "richiamo tolto, nota a piè".
- Copertina: le minuscole volute ("tutti PARLANO di CHI ARRIVA in ITALIA") restano minuscole, in una casella che non forza il maiuscolo.
- Feedback del team: due copertine costruite (pp. 1–2), nessuna pagina da OGM p.7–p.11.
