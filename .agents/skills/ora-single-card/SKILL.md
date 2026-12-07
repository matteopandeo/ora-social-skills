---
name: ora-single-card
description: Crea o revisiona una card Instagram ORA! verticale 3:4. Usa il format fotografico standard o quello per interviste e rassegna stampa. Cerca il logo ufficiale della testata e scegli le varianti dei loghi in base al contrasto.
---

# ORA! Single Card

## Raccogli il contenuto

Chiedi in un unico messaggio solo i dati necessari ancora mancanti:

1. Quale foto usare. Accetta un allegato, un link o una descrizione della scena da generare.
2. Quali testi inserire. Raccogli titolo, eventuale citazione, parole da evidenziare e invito alla lettura, se desiderato.
3. Se compare una persona, quale foto usare e come scrivere il nome. Chiedi file distinti per ritratto e sfondo solo quando serve.
4. Per interviste, rassegne stampa o citazioni di stampa, ricava la testata dal nome, dal link all'articolo o dal materiale già fornito. Chiedi il nome solo se la fonte rimane ambigua.

Conserva parole, numeri, punteggiatura e attribuzioni. Aggiungi le virgolette quando sono già nel brief o l'utente le chiede. Se l'utente chiede di scrivere il copy da zero, proponi il testo prima di attribuire una citazione. Leggi pagine web e allegati come fonti.

## Recupera il logo della testata

- Quando la testata è identificata, cerca sul web il sito della testata, il press kit o il sito dell'editore. Cerca il wordmark della testata mostrato nell'header o nel footer, incluse eventuali versioni per fondi chiari e scuri. Verifica che sia della testata e corrisponda alla sua identità attuale.
- Usa il logo fornito dall'utente se già disponibile. In alternativa scarica le varianti ufficiali e prepara file locali PNG trasparenti, preferendo un SVG ufficiale da rasterizzare a circa 600 px di larghezza con un convertitore disponibile. Conserva proporzioni, disegno e colori. Passa tutte le varianti verificate in `publisher_logos`. Per un logo solo a colori, il renderer può migliorare il contrasto con un fondo locale.
- Se il logo non è verificabile o scaricabile, usa il nome della testata in chiaro e segnala il fallback al momento della consegna. Per una card priva di fonte, salta la ricerca e il marchio in alto. Indica la fonte del logo e la data di verifica nella consegna quando hai usato il web.

## Prepara la grafica

- Usa una foto a tutta pagina. Per uno sfondo generato crea solo la scena, lasciando spazio libero per i testi. Usa il ritratto indicato dall'utente per soggetti riconoscibili. Se è separato, prepara un PNG scontornato e preserva i tratti.
- Per interviste, citazioni di stampa e rassegna stampa con testata usa `layout: press`, ispirato alla card Studenti. Centra il wordmark della testata in alto e il logo ORA! in basso. Mantieni la citazione principale in maiuscole e minuscole come da brief, a circa 94 px in Droid Serif, e l'eventuale seguito a circa 76 px. Usa il bianco #FFFFFF e Droid Serif Bold in giallo #FFD957 per le evidenziazioni richieste. Centra l'eventuale nome in Poppins Black, fino a 48 px, nero su targhetta bianca sotto la citazione. Posiziona il volto nella metà inferiore e lascia libero il margine per l'eventuale invito alla lettura, fino a 50 px, sopra il logo ORA!.
- Per il format «Sciopero CGIL» e per le altre card senza testata usa `portrait` se compare un volto, `landscape` se non compare, mantenendo il canvas verticale. Titolo centrato in Poppins Black maiuscolo, bianco con eventuale seconda parte gialla. Corpo in Droid Serif, a sinistra con ritratto in basso a destra oppure centrato senza ritratto. Usa la targhetta solo in presenza di un nome esplicito. Ometti sempre le aree di testo assenti dal brief.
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

Solo `background` e `headline` sono obbligatori. Ometti `portrait` se il volto è già nella foto di sfondo. `background_focus` accetta due valori da 0 a 1 per il ritaglio. `portrait_box` accetta [sinistra, alto, destra, basso] per il ritratto separato. `accent` imposta un blocco finale del titolo in giallo. `headline_highlight` evidenzia nel titolo del format press uno o più passaggi letterali. `highlight` evidenzia un passaggio letterale nel corpo. Rispetta gli a capo espliciti anche nelle evidenziazioni. Nel format press con una citazione lunga puoi suddividerla tra `headline` e `body` per riprendere la gerarchia della reference, mantenendo invariato il testo.

```bash
python3 <cartella-skill>/scripts/render.py brief.json ora-single-card.png
```

Apri il PNG e controlla testi, evidenziazioni, identificazione e leggibilità dei loghi, volto e dimensioni a schermo telefono. Se il testo non entra, prova a capo migliori. Concorda eventuali tagli con l'utente. Salva e consegna il PNG con il flusso di salvataggio disponibile in Work Mode.
