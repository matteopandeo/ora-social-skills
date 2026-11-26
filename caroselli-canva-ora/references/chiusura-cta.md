# Slide di chiusura con CTA

Indice: 1. Regola · 2. Il modello · 3. Cosa cambia e cosa resta fisso · 4. Come scrivere commento e slogan · 5. Sfondo · 6. Come costruirla · Checklist finale

---

## 1. Regola

**Ogni carosello finisce con la slide CTA, sempre**: anche se l'utente non l'ha scritta nella struttura ("Slide 1, Slide 2…").

**Integrata o in più?** Il modello è già una slide "sintesi + CTA" (commento + slogan sopra, CTA sotto), ed è così che il team chiude quasi sempre (6 casi su 7 nella seconda metà della batteria di test):
- se l'**ultima slide dell'utente è una sintesi breve** che entra in commento (≤ ~60–75 caratteri) + slogan (≤ ~35 caratteri), quella slide **diventa** la slide CTA: le sue parole vanno nel commento e nello slogan, intatte, e il carosello non si allunga. È la scelta predefinita; scrivila nel piano;
- se l'ultima slide è lunga o è un argomento (non una sintesi), resta com'è e la CTA è una slide **in più** dopo di essa, con commento e slogan presi dalla tesi del carosello (segnalati come tuoi nel piano);
- se l'utente scrive una CTA specifica (campagna, petizione, URL), usa il suo testo nei due elementi CTA.

La slide si costruisce **sempre** dal modello indicato dal team, non da altre pagine dei template (bonus p.6 e OGM p.6 non si usano più come chiusura).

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

- **Commento** (≤ ~60 caratteri a 56 px nella casella originale da 596 px; fino a ~75 caratteri portando subito la casella a 720 px e il corpo a 52 px: verificato; massimo 3 righe): la frase che chiude il ragionamento, presa dal testo dell'utente se c'è (la sua ultima slide o la sua tesi), altrimenti scritta da te e segnalata nel piano. Es.: "Tassare i patrimoni ha senso solo se serve a ridurre le tasse sui redditi."
- **Slogan** (≤ ~30–35 caratteri, 2 righe, heavy): il verdetto finale, breve, nello stile dei verdetti di copertina. Es.: "Meno slogan, più serietà".
- **Ordine**: commento e slogan seguono l'**ordine delle parole dell'utente** (prima parte → commento, seconda → slogan). Mai invertirli; se nell'ordine giusto non entrano, la sintesi resta una slide a sé e la CTA è in più.
- La casella dello slogan **rende tutto in maiuscolo** (proprietà del font): se l'utente l'aveva scritto in minuscolo, scrivilo nelle Note del piano.
- **Ultima slide dell'utente troppo lunga** (oltre ~110 caratteri o più frasi): resta una slide normale (titolo + corpo, con il giallo secondo le regole), e la CTA in più prende commento e slogan dalla tesi del carosello con parole dell'utente, segnalati nel piano.
- Il team vuole **2–3 parole dello slogan in giallo**. Vincolo tecnico: nel modello lo slogan è tutto bianco (un solo tratto), quindi via API puoi solo renderlo **tutto bianco** o **tutto giallo** (`format_text`). Finché nel modello non c'è un tratto giallo, lascia lo slogan bianco e scrivi all'utente che le 2–3 parole gialle vanno colorate a mano nell'editor (oppure che basta colorare una volta di giallo l'ultima parola dello slogan nel modello `DAHbZG4u9gU`: da lì in poi la skill sostituisce i tratti con `find_and_replace_text` mantenendo il giallo).
- Se l'ultima slide dell'utente contiene già commento e verdetto, puoi spostarli nella CTA **solo come proposta** nel piano (l'utente decide se tenerli in entrambe le slide o solo nella CTA).

## 5. Sfondo

- La foto della CTA appartiene alla **famiglia visiva** del carosello (`copertine-e-visual.md` §5): la stessa serie degli sfondi neutri, oppure una foto a tema sfocata e scura. Soluzione frequente nei caroselli pubblicati: **riprendere l'immagine della copertina** (o della slide precedente) con un ritaglio diverso e più scura, così il carosello si chiude dove era cominciato. Cercala sul web come le altre (`ricerca-immagini-web.md`).
- Il testo sta a sinistra e in basso: la foto deve essere scura a sinistra e nella metà bassa (le sfumature del modello aiutano).
- **Non** si usa più la foto della folla dei template, né il segnaposto (cielo e colline) del modello.

## 6. Come costruirla

1. Nell'unione delle pagine (protocollo §2), l'ultimo blocco è: `merge-designs(type:"modify_existing_design", design_id:<carosello>, operations:[{type:"insert_pages", source:{type:"design", design_id:"DAHbZG4u9gU", page_numbers:[2]}}])`. È un design, quindi va bene come sorgente diretta; **non si modifica mai** (nessuna transazione di modifica su `DAHbZG4u9gU`).
2. Nella transazione del carosello, sull'ultima pagina:
   - `replace_text` sul commento e sullo slogan (caselle monocolore); se il commento supera ~60 caratteri, nella stessa chiamata `resize_element` width 720 e `format_text` font_size 52;
   - `update_fill` + `crop_media` sulla forma di sfondo (una sola forma 1081×1440 con riempimento immagine vuoto nel modello) con la foto scelta; se riusi la foto di un'altra slide, usa un ritaglio diverso; se serve, scurisci (rettangolo nero dietro + opacità, `ricerca-immagini-web.md` §5);
   - controlla che il commento non superi 3 righe e lo slogan 2 (`format_text font_size` −4/−8 se sfora di poco);
   - note del relatore: testo della slide + fonte della foto.
3. Le note del modello contengono istruzioni di compilazione (verificato): sostituiscile sempre con `replace_speaker_notes`.
4. Se aggiungi il rettangolo nero per scurire: `insert_shape` lo mette in cima, quindi serve una chiamata successiva con `layer_element back`.

---

## Checklist finale

- [ ] Ultima slide = pagina 2 di `DAHbZG4u9gU`, presente anche se l'utente non l'ha scritta.
- [ ] Commento ≤ 3 righe, slogan ≤ 2 righe; testo fisso CTA, pillola e logo intatti.
- [ ] Sfondo della famiglia visiva, scuro dietro il testo; niente folla dei template né segnaposto.
- [ ] Se lo slogan è rimasto tutto bianco, l'utente sa che le parole gialle vanno colorate a mano.
