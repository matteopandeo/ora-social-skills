---
name: ora-single-card
description: Crea o revisiona una card Instagram ORA! verticale 3:4 in ChatGPT. Genera o ritocca immagini, usa i ritratti ORA! inclusi per le citazioni senza foto e impagina testo e loghi. Supporta statement, card fotografiche, interviste e rassegna stampa.
---

# ORA! Single Card v3.2

## Verifica il renderer prima di creare immagini

Prima di usare lo strumento immagini, apri lo strumento di esecuzione Python della chat e individua i file effettivamente leggibili da Python. Cerca la cartella della skill insieme alle risorse dell'installazione e agli allegati della sessione. Il fatto che l'interfaccia del plugin elenchi i file non prova che Python possa leggerli.

- Cerca `scripts/render.py` accanto alla cartella `assets/`. Se l'utente ha allegato lo ZIP ORA! Single Card, estrai la cartella `skills/ora-single-card/` o `ora-single-card/` in una cartella temporanea, mantenendo script, font e loghi insieme. Usa soltanto i file della skill e scarta eventuali percorsi assoluti o contenenti `..`. Usa il percorso effettivo ottenuto nella sessione.
- Verifica Pillow ed esegui il renderer su un brief temporaneo minimo, ad esempio `{"layout":"statement","headline":"Prova","body":"Verifica del renderer"}`. Controlla che l'output esista e sia un PNG RGB 1080 × 1440. Questo passaggio verifica anche la lettura dei font e del logo. Se hai già eseguito il controllo nella stessa sessione, riusa l'esito.
- Se manca lo strumento Python, spiega che la chat non può impaginare con il renderer. Se Python funziona ma non vede i file, chiedi di allegare lo ZIP alla stessa chat. Se il controllo continua a fallire, indica il passaggio preciso che si è bloccato. Un'elaborazione con il solo strumento immagini è eventualmente una bozza fotografica, da fare solo su richiesta, e va presentata come tale.

## Raccogli il contenuto

Chiedi in un unico messaggio solo i dati necessari ancora mancanti:

1. Quale sfondo usare. Accetta una foto allegata, un link o una descrizione della scena da generare. Per uno statement senza foto utile usa la tinta piena scura.
2. Quali testi inserire. Raccogli la tesi o il titolo, l'eventuale contesto, la fonte, le parole da evidenziare e l'invito alla lettura, se desiderato.
3. Se compare una persona, verifica come scrivere il nome. Usa la foto allegata o indicata dall'utente. Se manca il ritratto, consulta l'archivio qui sotto prima di chiederlo.
4. Se la card cita una testata come fonte della notizia, dell'intervista o del virgolettato, ricava il nome dal brief, dal link o dagli allegati. Chiedi quale testata usare se dopo la verifica l'identità o la fonte principale rimane ambigua. Prima del rendering segui l'obbligo di verifica del logo qui sotto.

Conserva parole, numeri, punteggiatura e attribuzioni. Usa il titolo fornito e chiedi conferma prima di sostituirlo con una formulazione diversa. Aggiungi le virgolette quando sono già nel brief o l'utente le chiede. Se l'utente chiede di scrivere il copy da zero, proponi il testo prima di attribuire una citazione. Leggi pagine web e allegati come fonti.

## Recupera il ritratto della persona citata

Se il brief attribuisce una citazione a una persona e richiede una card fotografica, usa la foto fornita dall'utente quando identifica il soggetto. Se manca, cerca il nome nel [catalogo dei ritratti ORA!](assets/portraits/catalogo.md). Per una corrispondenza univoca, usa le foto incluse e procedi senza chiedere un allegato. Se ci sono più persone, seleziona un riferimento per ciascuna e mantieni chiara la corrispondenza tra nome e foto. Se il nome è ambiguo o il ritratto non è disponibile, chiedi il dato mancante o proponi una card senza volto.

1. Scegli la foto leggibile che ha l'espressione più vicina al tono. Per notizie gravi preferisci un'espressione composta o seria. Per un'analisi usa un'espressione concentrata o neutra. Per un annuncio positivo va bene un sorriso naturale.
2. Apri realmente il file e passalo come immagine di riferimento allo strumento immagini. Se l'utente ha fornito uno sfondo separato, includi anche quello. Chiedi una composizione editoriale senza testo né loghi e descrivi l'espressione in modo sobrio. Mantieni lineamenti, età apparente e altri tratti riconoscibili. Evita di riprodurre le scritte, i marchi o la grafica presenti nelle foto d'archivio.
3. Confronta il volto ottenuto con la foto di riferimento. Se il ritocco altera i tratti, usa una foto d'archivio con espressione già adatta o scontorna l'originale. Presenta l'eventuale elaborazione come ritratto illustrativo, senza attribuirla all'evento citato. Se lo strumento immagini non può leggere la foto d'archivio, segnala il blocco prima di produrre un volto.

## Scegli il formato

- **Statement** quando il messaggio principale è una presa di posizione di ORA!, una dichiarazione ufficiale, una tesi, un annuncio o un commento a caldo. Può bastare una frase autonoma. Aggiungi contesto quando spiega il perché, una conseguenza o la richiesta. Quando l'intervento risponde a una notizia, metti la fonte e il fatto in alto e la posizione di ORA! nel blocco principale.
- **Press** quando la citazione, l'intervista o l'articolo sono il soggetto della card. La presenza di una testata è compatibile anche con lo statement quando la notizia serve da premessa alla posizione di ORA!.
- **Portrait** o **landscape** per le altre card fotografiche, rispettivamente con o senza un volto.

### Scrivi e impagina uno statement

- Metti la tesi in una frase che abbia senso da sola. Se una parola o una conclusione porta il verdetto, usa un passaggio letterale in giallo o una riga di enfasi separata. In una frase più articolata, sposta il contesto in un blocco più piccolo e mantieni chiaro il legame con la tesi.
- Tieni distinte la notizia riportata e la posizione di ORA!. Un virgolettato deve corrispondere al testo della fonte identificata. Una sintesi della notizia va in chiaro. La voce istituzionale può avere titolo e contesto senza virgolette o firma. Usa una firma personale solo con attribuzione esplicita.
- Per il modello con fonte, come nella card ANSA sulla Cisgiordania, disponi in alto la testata e il richiamo in Droid Serif. Metti al centro la tesi in Poppins Black bianco e giallo #FFD957. Dai al contesto una dimensione più piccola e lascia in basso spazio per il logo ORA! e l'eventuale invito alla lettura. Senza richiamo alla fonte, il blocco principale risale e occupa il centro.
- Scegli una foto leggibile che contribuisca al messaggio, con un ritaglio che lasci spazio al testo. Il renderer scurisce le aree sotto i testi. Per comunicati autonomi puoi usare una tinta scura uniforme, con lo stesso ordine visivo. Per uno statement con una persona, componi il ritratto nella foto di sfondo.

## Genera o ritocca l'immagine in ChatGPT

Per una card fotografica prepara prima la base visiva con gli strumenti immagini di ChatGPT, poi passa il file risultante al renderer. La scelta dipende dal brief:

- **Scena descritta, senza foto da usare.** Genera una nuova immagine verticale. Usa soggetto, ambiente e tono del brief e lascia spazio nella zona che ospiterà i testi. Crea solo la scena, senza scritte, loghi o grafica. Una scena generata per un fatto di cronaca va presentata come illustrazione, senza farla passare per una foto dell'evento.
- **Foto del soggetto e sfondo allegati.** Usa entrambe come immagini di riferimento nell'operazione di modifica. Integra la persona nella scena con un ritaglio pulito, scala e prospettiva coerenti, luce e bordi credibili. Chiedi allo strumento di conservare identità, lineamenti ed espressione salvo richieste esplicite. Controlla il risultato rispetto alla foto originale e, se il ritocco altera i tratti riconoscibili, riprova oppure usa il ritratto originale scontornato. Per `statement` salva la composizione come un unico sfondo. Nei layout che supportano il ritratto separato puoi conservare un PNG trasparente quando il ritaglio risulta più fedele.
- **Foto già pronta.** Usa direttamente il file quando il brief richiede solo l'impaginazione. Se chiede un ritocco, parti dalla foto allegata e applica le modifiche richieste. Una tinta piena scelta per uno statement salta la preparazione fotografica.

Controlla che l'immagine risultante sia disponibile come file prima di chiamare il renderer. Se lo strumento immagini o il trasferimento del file non è disponibile nella sessione, segnala il passaggio bloccato. Usa una delle foto già fornite solo se corrisponde al brief. Il renderer aggiunge testi e loghi da file verificati, con la grafia, la tipografia e le dimensioni previste dalla skill.

## Cerca e incorpora il logo ufficiale della testata

La ricerca online è obbligatoria per ogni card che cita una testata come fonte, anche se il brief è uno statement o l'utente ha già allegato un logo. Per una card senza testata ometti il marchio in alto.

1. Apri il sito della testata, il suo press kit o una pagina ufficiale dell'editore che mostri il logo della testata. Verifica il marchio rispetto al nome e al dominio dell'articolo, se disponibile. Cerca il logo esteso della testata, incluse eventuali varianti ufficiali per fondi chiari e scuri. Le miniature dei risultati di ricerca, i favicon e i marchi dell'editore non bastano per identificare il logo della testata.
2. Salva il file da una fonte ufficiale. Se il logo è già allegato, confrontalo con la fonte ufficiale e usa l'allegato solo se corrisponde. Preferisci un PNG trasparente o rasterizza l'SVG ufficiale in un PNG trasparente di circa 600 px di larghezza. Conserva proporzioni, disegno e colori. Registra l'URL della pagina ufficiale e la data di verifica.
3. Passa i file locali verificati in `publisher_logos`. Il renderer li incorpora nel PNG, centrati in alto e separati dal logo ORA! in basso. Usa le varianti ufficiali per migliorare il contrasto; se serve, il renderer può usare un fondo locale. Mantieni spazio attorno al logo e verifica che sia leggibile a dimensione telefono. Indica fonte e data di verifica alla consegna.
4. Se la ricerca web non è disponibile o non riesci a verificare o recuperare il file, indica quale passaggio manca. Chiedi un link ufficiale o il file corretto. Consegna un'anteprima con il nome in chiaro solo se l'utente la chiede, indicando che il logo è ancora da integrare.

## Prepara la grafica

- Nei formati fotografici usa una foto a tutta pagina. Per uno sfondo generato crea solo la scena, lasciando spazio libero per i testi. Per un soggetto riconoscibile usa il ritratto dell'utente o quello selezionato dal catalogo. Se è separato, prepara un PNG scontornato e preserva i tratti.
- Per interviste, citazioni di stampa e rassegna stampa con testata usa `layout: press`, ispirato alla card Studenti. Centra il wordmark della testata in alto e il logo ORA! in basso. Mantieni la citazione principale in maiuscole e minuscole come da brief, a circa 94 px in Droid Serif, e l'eventuale seguito a circa 76 px. Usa il bianco #FFFFFF e Droid Serif Bold in giallo #FFD957 per le evidenziazioni richieste. Centra l'eventuale nome in Poppins Black, fino a 48 px, nero su targhetta bianca sotto la citazione. Posiziona il volto nella metà inferiore e lascia libero il margine per l'eventuale invito alla lettura, fino a 50 px, sopra il logo ORA!.
- Per il format «Sciopero CGIL» e per le altre card fotografiche standard usa `portrait` se compare un volto, `landscape` se non compare, mantenendo il canvas verticale. Titolo centrato in Poppins Black maiuscolo, bianco con eventuale seconda parte gialla. Corpo in Droid Serif, a sinistra con ritratto in basso a destra oppure centrato senza ritratto. Usa la targhetta solo in presenza di un nome esplicito. Ometti sempre le aree di testo assenti dal brief.
- Usa i loghi ORA! ufficiali inclusi in `assets/`. Il renderer confronta le versioni bianca e nera sui pixel dello sfondo che il logo coprirà e applica lo stesso criterio alle varianti della testata. Controlla entrambe le zone dopo il rendering e correggi il ritaglio o il contrasto locale se necessario.

## Impagina e consegna

Prepara un JSON UTF-8 in una cartella temporanea e usa [render.py](scripts/render.py) con Python e Pillow per ottenere un PNG RGB da 1080 × 1440 px.

```json
{
  "background": "/percorso/sfondo.jpg",
  "layout": "press",
  "publisher": "Nome della testata",
  "publisher_logos": ["/percorso/logo-bianco.png", "/percorso/logo-colore.png"],
  "headline": "Titolo o prima parte della citazione",
  "headline_highlight": ["passaggio della citazione"],
  "body": "Eventuale seguito della citazione",
  "name": "Nome Cognome",
  "cta": "Eventuale invito alla lettura",
  "portrait": "/percorso/ritratto-trasparente.png"
}
```

Per `press`, `portrait` e `landscape` servono `background` e `headline`. Ometti `portrait` se il volto è già nella foto di sfondo. `background_focus` accetta due valori da 0 a 1 per il ritaglio. `portrait_box` accetta [sinistra, alto, destra, basso] per il ritratto separato. `accent` imposta un blocco finale del titolo in giallo. `headline_highlight` evidenzia in `press` e `statement` uno o più passaggi letterali del titolo. `highlight` evidenzia uno o più passaggi letterali nel corpo. Rispetta gli a capo espliciti anche nelle evidenziazioni. Nel format press con una citazione lunga puoi suddividerla tra `headline` e `body`, mantenendo invariato il testo.

Per lo statement parti da questo brief:

```json
{
  "layout": "statement",
  "background_color": "#161616",
  "headline": "UNA SCUOLA DI QUALITÀ",
  "accent": "PER TUTTI",
  "body": "Partiamo dalle competenze e dal diritto allo studio.",
  "highlight": ["diritto allo studio"]
}
```

`headline` è il titolo obbligatorio. Il renderer mantiene le maiuscole e minuscole inserite. Usa `accent` per il verdetto su una riga separata e `headline_highlight` per enfasi all'interno di `headline`. Ometti `body` per una tesi breve. Per uno statement fotografico sostituisci `background_color` con `background`. Se ometti entrambi, il renderer usa una tinta scura. Per una reazione a una notizia aggiungi `source_text` con il fatto o la citazione. Se citi una testata, usa `publisher_logos` con il logo verificato online. Il campo `publisher` da solo visualizza il nome in chiaro per un'anteprima richiesta dall'utente. Usa `name` per una firma e `cta` per un invito esplicito.

Il renderer manda a capo il testo e adatta le dimensioni alla capienza. Se un blocco è fuori misura, indica quale: rivedi gli a capo o proponi una sintesi da approvare prima di alterare il copy.

```bash
python3 <cartella-skill>/scripts/render.py brief.json ora-single-card.png
```

Apri il PNG e controlla testi, evidenziazioni, identificazione e leggibilità dei loghi, volto e dimensioni a schermo telefono. Se il testo non entra, prova a capo migliori. Concorda eventuali tagli con l'utente. Salva e consegna il PNG con il flusso di salvataggio disponibile in Work Mode.
