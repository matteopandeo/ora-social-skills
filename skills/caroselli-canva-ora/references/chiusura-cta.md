# Slide di chiusura con CTA

Indice: 1. Regola (fusa, sola, commento + slogan) · 2. Il modello · 3. Cosa cambia e cosa resta fisso · 4. Come scrivere commento e slogan · 5. Sfondo · 6. Come costruirla · Checklist finale

---

## 1. Regola

**Ogni carosello finisce con la CTA fissa, sempre**: anche se l'utente non l'ha scritta. La CTA si costruisce dal modello `DAHbZG4u9gU` p.2, oppure (variante `cta-fusa-proposte`) da **OGM p.6 com'è**, il cui gruppo CTA è identico a quello del modello. Mai da bonus p.6.

**Fusa, sola o con commento e slogan?** Nei pubblicati la CTA è **fusa** con l'ultima slide di contenuto in quasi tutti i casi, e in **6 su 6** dei caroselli più apprezzati (anche nella condanna della violenza politica); è **sola** dopo un elenco o un diagramma (Bonus mamme). **Nessun pubblicato ha commento e slogan scritti apposta.** Quindi:

| Ultima slide dell'utente | Chiusura | Layout |
|---|---|---|
| frase o sintesi breve (≤ ~120 caratteri, anche due frasi) | la frase diventa il commento, centrato, in grassetto, **senza slogan** | `cta-fusa` (frase breve) |
| testo medio (120–350 caratteri, titolo compreso) | il testo sta nella metà alta, la CTA sotto | `cta-fusa` (testo medio) |
| sintesi che si divide da sola in contesto + verdetto ("Alle risorse devono accompagnarsi le riforme. / CHE OGGI MANCANO COMPLETAMENTE") | contesto nel commento, verdetto nello slogan, nell'ordine dell'utente | `cta` con commento + slogan |
| titolo-domanda o frase-guida ("COSA DEVE FARE L'ITALIA?", "SERVONO") + proposte di 150–300 caratteri con parole gialle | **OGM p.6 com'è**: titolo bicolore + corpo con fino a 5 tratti gialli + il suo gruppo CTA; niente merge del modello | `cta-fusa-proposte` |
| testo lungo (> 350 caratteri), un `elenco-titoletti` o un diagramma | la slide resta com'è; dopo, la CTA **sola** (commento e slogan eliminati) | `cta` |
| **condanne e prese di posizione** (violenza politica, odio, antisemitismo) | CTA **fusa** con l'ultima tesi, come gli altri casi | `cta-fusa` |
| **lutti e tragedie con vittime** | la slide resta com'è; dopo, la CTA **sola**, che l'utente può togliere senza perdere contenuto | `cta` |
| **campagna con kit** (Il voto è tuo) | la chiusura del modello della campagna, non `DAHbZG4u9gU`: adesivo, sottotitolo, bottone, URL | kit §9 |
| **racconto evento** | CTA standard fusa sull'ultima foto; il prossimo appuntamento dell'utente nel commento | `racconto-evento.md` §9 |
| CTA specifica dell'utente (campagna, petizione, URL) | il suo testo nei due elementi CTA | come sopra |

- **Commento e slogan scritti da Claude**: solo se l'utente li chiede. Mai frasi inventate, mai un commento ricavato dalle parole di un elemento grafico (test v2: "THE FUTURE / NEXT EXIT" come slogan; come **immagine** di sfondo, invece, il cartello va bene), mai il nome di altre organizzazioni.
- Scrivi nel piano quale variante usi e perché.

## 2. Il modello

| Cosa | Valore |
|---|---|
| Design | `DAHbZG4u9gU` "ORA! \| Collaudo Autofill • Commento notizia" (design normale, non brand template) |
| Link | https://www.canva.com/design/DAHbZG4u9gU/aGjLJf6tN73Iop6EPqoGJA/edit |
| Pagina | **2** (la pagina 1 è una copertina "commento notizia": non serve) |
| Formato | 1080×1440 |

Elementi della pagina 2 (letti il 26/11/2026; gli ID cambiano a ogni copia, riconoscili da testo e posizione):

| Elemento | Testo nel modello | Stile | Casella (left/top, w×h) | Ruolo |
|---|---|---|---|---|
| Commento | "Test di compilazione dei campi per il modello ORA!." | 56 px regular bianco, interlinea 1.2, a sinistra | 108/167, 596×201 | **variabile** |
| Slogan | "Prova di impaginazione" | 74,7 px heavy bianco, interlinea 1.0, a sinistra | 108/528, 807×163 | **variabile** |
| CTA titolo | "Iscriviti e partecipa" | 67,5 px bold **giallo #ffd957** | 108/995, 616×81 | fisso |
| CTA corpo | "per approfondire e sostenere le nostre proposte." | 54,5 px regular bianco, 2 righe | 108/1068, 723×124 | fisso |
| Pillola | rettangolo solo bordo bianco 4 px, raggio 18 + testo "link in bio" 40 px (reso in maiuscolo) | — | 108/1207, 273×70 (gruppo) | fisso |
| Logo ((ORA!)) | immagine | — | 376/1319, 328×100 | fisso |
| Sfondo | foto a tutta pagina (forma con riempimento immagine, sostituibile) + 2 sfumature nere ruotate (sinistra e basso) | — | 0/0, 1081×1440 | **variabile** (foto) |

Il blocco CTA è allineato a sinistra a x 108, tra y ≈ 995 e 1277, come in tutti i caroselli pubblicati.

## 3. Cosa cambia e cosa resta fisso

- **Cambiano**: il commento, lo slogan, la foto di sfondo.
- **Restano identici**: "Iscriviti e partecipa", "per approfondire e sostenere le nostre proposte.", pillola LINK IN BIO (solo bordo, mai piena), logo, sfumature.
- Una CTA diversa (petizione, evento, programma sul sito) solo se l'utente la chiede espressamente: in quel caso cambia solo il testo dei due elementi CTA, il layout resta.
- Anche per i **temi delicati** la CTA si mette sempre: è l'utente a toglierla su Canva se ritiene il tema delicato. Nella consegna ricordaglielo in una riga quando il tema lo è.

## 4. Come scrivere commento e slogan

- **Le parole sono dell'utente**, intatte e nel suo ordine. Nel piano, accanto al testo, il conteggio dei caratteri ("commento 44/120").
- **Commento, variante frase breve**: fino a ~120 caratteri a 58–62 px bold centrato, casella larga 864, massimo 5–6 righe (fascia y 520–910). Se la frase ha un'introduzione ("Lo vediamo nelle notizie degli ultimi giorni:"), l'introduzione va prima della frase chiave dopo una riga vuota; il grassetto solo sulla frase chiave va messo a mano (il commento del modello è monocolore: segnalalo).
- **Commento, variante testo medio**: 50–56 px (minimo 48), casella 864 da top 140, fino a y 930.
- **Slogan** (solo nella variante commento + slogan): 74,7 px heavy nella casella da 807 px ≈ 17 caratteri per riga, quindi **al massimo ~34 caratteri in 2 righe**. **Non restringere mai la casella dello slogan** (test v2: ristretta a 640 px, 4 righe). Lo slogan è una frase **autonoma**, mai la seconda metà di una frase ("per tornare a crescere ORA!" separato dal resto: no), sempre in italiano.
- La casella dello slogan **rende tutto in maiuscolo**: se l'utente l'aveva scritto in minuscolo, segnalalo nelle Note. Il commento resta in minuscolo normale.
- **"È ORA! di …"**: se l'ultima frase dell'utente contiene "è ora di" o "è il momento di" seguito da un'azione, proponi nel piano (come proposta da approvare) la forma con il nome del partito: "**È ORA!** di farli finire.", "è **ORA!** di abolire il canone RAI" ("ORA!" maiuscolo, in grassetto, con il punto esclamativo, il resto invariato). È la firma di 3 pubblicati su 7 del lotto editoriale. Mai inventata se l'utente non ha scritto la frase.
- **Riga d'attacco**: una frase breve dell'utente ("Costruiamo un futuro di crescita per l'Italia") può stare regular ~50 px a x 108, subito sopra "Iscriviti e partecipa".
- **Varianti della `cta-fusa` nei più apprezzati**: tesi heavy ~66–75 px su 5 righe; titolo a mano + corpo centrato; commento su barre nere (`paragrafo-su-barre`).
- **Giallo**: nessun giallo sopra la CTA nella variante frase breve (il giallo della pagina è "Iscriviti e partecipa"). Nella variante commento + slogan, lo slogan del modello è tutto bianco (un solo tratto): via API si può solo renderlo tutto bianco o tutto giallo. Se l'utente vuole 2–3 parole gialle, vanno colorate a mano (oppure il team colora una volta l'ultima parola dello slogan nel modello: da lì in poi la skill sostituisce i tratti mantenendo il giallo).

## 5. Sfondo

- La foto della CTA appartiene alla **famiglia visiva** del carosello (`copertine-e-visual.md` §5): la stessa serie degli sfondi neutri, oppure una foto a tema sfocata e scura. Soluzione frequente nei caroselli pubblicati: **riprendere l'immagine della copertina** (o della slide precedente) con un ritaglio diverso e più scura, così il carosello si chiude dove era cominciato. Cercala sul web come le altre (`ricerca-immagini-web.md`).
- Il testo sta a sinistra e in basso: la foto deve essere scura a sinistra e nella metà bassa (le sfumature del modello aiutano).
- **Non** si usa più la foto della folla dei template, né il segnaposto (cielo e colline) del modello.
- L'eco della copertina può essere anche la **texture** del suo oggetto, ingrandita (l'"effetto neve" della TV di "Canone RAI").
- **Foto di un evento ORA!** (pubblico sfocato in luce calda): è lo sfondo della CTA in 2 dei 6 caroselli più apprezzati (la stessa foto). Se il team la carica una volta in Canva e ne annota il `mediaId` in `immagini-verificate.md`, diventa lo sfondo predefinito della CTA quando il carosello non ha un'immagine migliore. Il divieto della "folla dei template" riguarda la foto di bonus p.6, non le foto degli eventi ORA!.
- Altre soluzioni dei pubblicati: **il luogo della risposta** (la Commissione europea per la difesa europea) e **un'immagine di ORA!** (bandiera, piazza, banchetto), solo se fornita dall'utente, anche sfocata. La chiusura può essere più luminosa del resto, ma il bianco deve avere contrasto ≥ 4,5:1: scurisci la foto.

## 6. Come costruirla

1. Nell'unione delle pagine (protocollo §2), l'ultimo blocco è: `merge-designs(type:"modify_existing_design", design_id:<carosello>, operations:[{type:"insert_pages", source:{type:"design", design_id:"DAHbZG4u9gU", page_numbers:[2]}}])`. È un design, quindi va bene come sorgente diretta; **non si modifica mai** (nessuna transazione di modifica su `DAHbZG4u9gU`).
2. Nella transazione del carosello, sull'ultima pagina:
   - variante `cta-fusa`: `replace_text` sul commento + `resize_element` 864 + `position_element` + `format_text` come in §4 e in `ricette-impaginazione.md` §5; slogan: `delete_element` (o `replace_text` con il titolo o il verdetto dell'utente, nella variante testo medio);
   - variante `cta` sola: commento e slogan `delete_element`;
   - variante commento + slogan: `replace_text` su entrambi; se il commento supera ~60 caratteri, `resize_element` 864 e `format_text` 52;
   - `update_fill` + `crop_media` sulla forma di sfondo (una sola forma 1081×1440 con riempimento immagine vuoto nel modello) con la foto scelta; se riusi la foto di un'altra slide, usa un ritaglio diverso; se serve, scurisci (rettangolo nero dietro + opacità, `ricerca-immagini-web.md` §5);
   - controlla che il contenuto non tocchi il blocco CTA (y 995) e che lo slogan non superi 2 righe;
   - note del relatore: testo della slide + fonte della foto.
3. Le note del modello contengono istruzioni di compilazione (verificato): sostituiscile sempre con `replace_speaker_notes`.
4. Se aggiungi il rettangolo nero per scurire: `insert_shape` lo mette in cima, quindi serve una chiamata successiva con `layer_element back`.

---

## Checklist finale

- [ ] CTA fissa presente, dalla pagina 2 di `DAHbZG4u9gU`, anche se l'utente non l'ha scritta.
- [ ] Variante scelta secondo la tabella del §1 e scritta nel piano; CTA sola solo dopo testi lunghi, elenchi, diagrammi e per lutti e tragedie.
- [ ] Commento e slogan solo con parole dell'utente (o richiesti da lui); slogan ≤ 34 caratteri, frase autonoma, in italiano; casella dello slogan mai ristretta.
- [ ] Testo fisso CTA, pillola e logo intatti; nessun contenuto sopra y 995 che tocchi la CTA.
- [ ] Sfondo della famiglia visiva, scuro dietro il testo; niente folla dei template né segnaposto.
- [ ] Se lo slogan è rimasto tutto bianco e l'utente vuole parole gialle, sa che vanno colorate a mano.
