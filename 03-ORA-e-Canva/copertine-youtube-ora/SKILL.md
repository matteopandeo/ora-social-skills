---
name: copertine-youtube-ora
description: Crea le copertine (miniature 1280x720) dei video YouTube di ORA! su Canva partendo da un video sul computer. Estrae e valuta i fotogrammi, trascrive l'audio per proporre il titolo, sceglie il formato dal template ORA (argomento con ospiti, Pensieri del segretario, Dove ci collochiamo, ospite in TV o in radio, evento), monta la copertina in Canva con lo stile del canale ed esporta il JPG accanto al video. Usala SEMPRE quando l'utente chiede una copertina, una miniatura o una thumbnail per YouTube, indica un file o una cartella di video (mp4, mov, mkv…) o scrive "copertina per questo video", anche senza nominare ORA, Canva o YouTube. Per le copertine verticali dei reel (1080x1920) vale invece il sistema delle copertine reel ORA.
compatibility: Claude Code con il connettore Canva. Sul computer servono ffmpeg e Python 3.9+ con opencv-python, numpy e pillow; faster-whisper è facoltativo, per la trascrizione.
---

# Copertine YouTube ORA! da un video sul computer

Con questa skill trasformi un video che sta sul computer dell'utente in una copertina YouTube nello stile di ORA!. Il lavoro si divide così:
- **sul computer**, con gli script di `scripts/`: fotogrammi, trascrizione, file finale;
- **su Canva**, con il connettore: montaggio sul template, scontorno, esportazione.

Gli script stanno nella cartella `scripts/` accanto a questo file: chiamali sempre con il percorso completo. Le regole di stile, il catalogo dei formati e i limiti dell'API sono in `references/`. Leggi `references/stile-copertine-yt.md` **prima** di scegliere il formato e scrivere il titolo, e `references/canva-protocollo.md` prima di toccare Canva.

## 1. Dove stanno le cose su Canva

| Cosa | ID | Note |
|---|---|---|
| Template copertine YouTube (10 formati) | `DAHbSIM3c6Y` | si copia una pagina alla volta e non si modifica mai direttamente |
| Archivio "ORA! COPERTINE YT" (119 pagine) | `DAHWZvon-1s` | solo da consultare: è troppo grande per essere aperto in modifica |
| Cartella template | `FAHZ-UWrjSk` | contiene il template |
| Cartella post prodotti | `FAHZ-Xyh_6Y` | destinazione di **ogni** copertina, salvo che l'utente indichi altro |

## 2. Prima volta nella sessione: controlli

1. Esegui `python3 <skill>/scripts/controlla_ambiente.py`. Se manca qualcosa, mostra all'utente i comandi stampati dallo script e **chiedi prima di installare**: installare programmi sul suo computer è una sua decisione. Senza faster-whisper si può lavorare lo stesso: chiedi all'utente il tema del video.

   Le librerie Python della skill stanno di solito in un ambiente separato, `<skill>/.venv`, perché su macOS il Python di Homebrew non permette di installarle nel sistema. Gli script lo usano **da soli**: se `.venv` esiste, si riavviano con quel Python. Lanciali sempre con `python3`, senza attivare niente. Le librerie mancanti vanno installate con `<skill>/.venv/bin/python -m pip install …`, mai con `--break-system-packages`.
2. Verifica di avere gli strumenti Canva (`copy-design`, `read-design`, `edit-design`, `create-upload-url`, `export-design`…). Se mancano, l'utente deve collegare il connettore Canva in Claude Code, come spiega `README.md`. Fermati e diglielo.

## 3. Capire la richiesta

Dalla richiesta, dal nome del file e dal contenuto del video ricava:
- quale video (o quali video);
- il formato, se l'utente lo dice: "è un Pensieri del segretario", "ospitata a Rosso&Nero"…;
- chi compare e con quale ruolo;
- un titolo o una parola chiave, se l'utente l'ha già in mente.

I **nomi delle persone** li prendi solo da fonti scritte o dette: l'utente, il nome del file, un sottopancia visibile nel fotogramma, una presentazione nella trascrizione ("con noi c'è…"). **Non dedurre mai chi è una persona dal volto.** Se un nome serve e non lo trovi, chiedilo. Per il resto non fare domande che si possono risolvere guardando il video.

## 4. Analizzare il video

Crea la cartella di lavoro `<cartella del video>/<nome video>_copertina/`: gli script la usano in automatico. Avvia insieme le due analisi:

- **Trascrizione**: `python3 <skill>/scripts/trascrivi.py VIDEO`. Lanciala in background, perché richiede alcuni minuti. Con un video lungo e senza scheda video NVIDIA usa `--modello base`. Se ti serve solo il tema, `--max-minuti 15` basta.
- **Fotogrammi**: `python3 <skill>/scripts/estrai_fotogrammi.py VIDEO`. Poi **guarda `provino.jpg`** e apri i candidati più promettenti in `candidati/`.

Come scegliere i fotogrammi. Lo script li ordina per qualità tecnica; il giudizio finale è tuo.
- Volto nitido, occhi aperti, bocca chiusa o espressione viva. Niente smorfie a metà parola né palpebre a metà.
- Persona che guarda verso la camera o verso il centro della copertina.
- Per i formati TV (pagine 8–9): l'inquadratura con tutti i partecipanti e la grafica della trasmissione leggibile.
- Per lo scontorno: busto intero nell'inquadratura e niente oggetti davanti alla persona.
- Se nessun candidato va bene, rifai l'estrazione su un tratto preciso: `--inizio 12:00 --fine 14:00 --ogni 0.5`.

## 5. Proporre formato, titolo e fotogramma

1. Scegli il formato con la tabella "Come scegliere il formato" in `references/stile-copertine-yt.md` §4.
2. Scrivi **2 o 3 titoli** secondo il §5: 2–6 parole, una parola chiave gialla, con le parole forti prese dalla trascrizione. Per ogni titolo indica quale parola va in giallo.
3. Mostra all'utente, in un solo messaggio:
   - il formato e il motivo della scelta;
   - i titoli;
   - i fotogrammi scelti (numero e minuto del provino);
   - i nomi che compariranno.

   Poi aspetta la risposta. Se l'utente ha già detto titolo e formato, o ti ha chiesto di fare tu, vai avanti senza chiedere.

## 6. Preparare le immagini

1. Esporta i fotogrammi scelti a piena risoluzione: `python3 <skill>/scripts/esporta_fotogramma.py VIDEO --t 12:34.5`.
   - Per uno **sfondo a tutta pagina** (formati 2, 8, 9) aggiungi `--yt`: ottieni un 1280×720 già tagliato e centrato sul volto.
   - Per una **persona da scontornare** non usare `--yt`: più pixel danno uno scontorno migliore.
2. Carica ogni file su Canva: chiama `create-upload-url`, poi `python3 <skill>/scripts/canva_file.py carica FILE --url "INDIRIZZO"`. Leggi l'ID dell'asset nella risposta. Usa un indirizzo nuovo per ogni file e per ogni nuovo tentativo.
3. Per le persone scontornate usa `remove-background` sull'asset caricato e controlla i bordi nella miniatura. Se il fotogramma dà uno scontorno sporco (mosso, compresso, microfono davanti), usa una foto già scontornata da `dati/persone.json` oppure chiedine una all'utente.
4. Quando l'utente conferma chi è una persona e lo scontorno è buono, **aggiungi la persona a `dati/persone.json`**: così la volta dopo è già pronta.

## 7. Montare la copertina su Canva

Segui `references/canva-protocollo.md`. In sintesi:

1. `copy-design` del template `DAHbSIM3c6Y` con `page_numbers: [N]`, dove N è la pagina del formato. **Subito dopo**, `move-item-to-folder` verso `FAHZ-Xyh_6Y`: così, se il lavoro si interrompe, il file è già al suo posto.
2. `read-design` sulla copia con `open_transaction: true` e i campi `thumbnails` e `design_content`. Riconosci gli elementi per tipo, testo e posizione: gli ID cambiano a ogni copia.
3. Applica tutte le operazioni in un'unica chiamata `edit-design` (`keep_open`, `page_index: 1`):
   - `update_title`: `Copertina YT – <titolo> – <AAAA-MM-GG>`;
   - foto: `update_fill` sul rettangolo dello sfondo o della persona, poi `resize_element` e `crop_media` per le proporzioni giuste. Se la foto è lo sfondo della pagina, usa `insert_fill` più `layer_element` → `back`;
   - testi: `find_and_replace_text` pezzo per pezzo nelle caselle a due colori (bianco più parola chiave gialla), `replace_text` in quelle di un colore solo. Scrivi in maiuscolo;
   - elementi in più (nomi o ruoli non necessari): `delete_element`;
   - se un titolo è troppo lungo, riduci la dimensione con `format_text` o allarga la casella con `resize_element`. Non uscire dai margini e non entrare nella zona durata.
4. Guarda la miniatura restituita e passa la checklist del §7 di `stile-copertine-yt.md`. Correggi con altre chiamate `keep_open`.
5. **Commit.** Se l'utente ha chiesto la copertina, la richiesta vale come approvazione. Se ha chiesto solo una proposta, mostra l'anteprima e aspetta il sì.

## 8. Esportare e controllare

1. `export-design` con `{"type": "jpg", "quality": 90, "width": 1280, "height": 720}`.
2. `python3 <skill>/scripts/canva_file.py scarica "URL" --out "<cartella del video>/<nome video>_copertina.jpg"`.
3. `python3 <skill>/scripts/anteprima_youtube.py "<…>_copertina.jpg"` e **guarda l'anteprima**. Il titolo deve leggersi a 168 px e niente di importante deve stare sotto la durata. Se qualcosa non va, torna al passo 7 con una nuova transazione sulla stessa copia, poi riesporta.
4. Messaggio finale, breve:
   - link della copertina e cartella in cui si trova;
   - percorso del JPG sul computer;
   - titolo YouTube suggerito, se l'hai pensato;
   - cosa conviene guardare a occhio (di solito i bordi dello scontorno);
   - eventuali copie di prova da cestinare a mano.

## 9. Più video insieme

Analizza prima tutti i video, con le trascrizioni in background una dopo l'altra. Poi proponi formati, titoli e fotogrammi **in un'unica tabella** da approvare in blocco. Infine monta le copertine una alla volta e chiudi con un riepilogo: video, titolo, link Canva, file JPG.

## 10. Errori frequenti

- **"Editing a design with N pages is not supported"**: stai aprendo l'archivio o un design troppo grande. Copia le pagine che servono e lavora sulla copia.
- **"Not allowed to access/edit"**: l'account Canva collegato non ha i permessi su quel design o asset. Usa la copia nel tuo account oppure ricarica l'immagine.
- **Testo diventato tutto di un colore**: hai usato `replace_text` su una casella a due colori. Annulla la transazione (`cancel`) e rifai con `find_and_replace_text`.
- **Font sbagliato**: hai creato il testo con `add_text`. Cancellalo e usa una casella del template.
- **Lo script dei fotogrammi trova pochi candidati**: il video è molto statico. Aumenta `--quanti` o riduci `--ogni` sul tratto che interessa.
- **La trascrizione è lenta**: usa `--modello base` o `--max-minuti`. Il primo avvio scarica il modello e richiede connessione.
