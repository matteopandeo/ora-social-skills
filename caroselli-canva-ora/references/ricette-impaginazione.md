# Ricette di impaginazione: dati, ritmo, titoli

Indice: 1. Perché questo file · 2. Ogni slide ha un layout dichiarato · 3. Ricette per i dati · 4. Ricette per il ritmo · 5. Titoli dal testo continuo · Checklist finale

---

## 1. Perché questo file

Nella prima batteria di test (26/11/2026, 5 casi) le aree più deboli sono state **ritmo** (60%), **famiglia visiva** (61%) e **dati** (66%). Le regole c'erano, ma restavano principi astratti: gli esecutori hanno impaginato quasi tutto come paragrafi ancorati in alto, con i numeri dentro il corpo. Questo file traduce quelle regole in procedure con le caselle dei template. Le ricette contrassegnate "(da verificare)" non sono ancora state provate: dopo il primo uso riuscito, togli la dicitura e annota le misure.

## 2. Ogni slide ha un layout dichiarato

Nella tabella del piano, la colonna **Layout** indica per ogni slide uno di questi tipi:

| Tipo | Cosa contiene | Quando |
|---|---|---|
| `testo-alto` | titolo + corpo con il blocco in alto | spiegazione standard |
| `testo-basso` | corpo (e titolo) spostati nella metà bassa, immagine libera sopra | spiegazione con foto di enfasi |
| `testo-centro` | blocco centrato verticalmente | spiegazione breve, tesi |
| `leggera` | una sola frase o titolo grande, niente corpo | pausa dopo 3–4 slide dense, svolta del ragionamento |
| `numero` | un numero gigante + didascalia + fonte | un dato che regge la slide |
| `confronto-2` | due valori affiancati con etichette | Italia vs UE, prima vs dopo |
| `confronto-3` | tre valori in righe o barre | tre Paesi, tre anni |
| `elenco` | 3–5 voci brevi | cause, proposte, effetti |
| `card` | due card (tesi → conseguenza) | conclusione, "il risultato?" |
| `cta` | modello `DAHbZG4u9gU` p.2 | chiusura |

Regole:
- **Mai più di 2 slide consecutive con lo stesso tipo** (e mai più di 2 consecutive con lo stesso sfondo neutro).
- **Ogni slide che contiene un numero importante** usa `numero`, `confronto-2` o `confronto-3`: **vietato lasciare i numeri dentro un paragrafo** se il numero è il punto della slide. Il resto del testo della slide diventa la didascalia o un corpo breve sotto.
- Dopo 3–4 slide dense, una `leggera`.

## 3. Ricette per i dati

### `numero` (da verificare)
Pagina di partenza: **ddl p.2**.
- "senza basi" (heavy 106 px) → il **numero** ("26 MILIARDI", "+0,3%"): `format_text` color #ffd957, font_size 170–220 (calcola la larghezza: caratteri × 0,62 × corpo ≤ 1000), `resize_element` width 1000, left 40, testo centrato.
- "una riforma" (heavy 84 px) → **cosa misura**, sopra il numero ("PRODUTTIVITÀ DEL LAVORO"), bianco 70–84 px.
- 3 etichette su nero → **didascalia** (1–2 righe: anno, unità, confronto) e **fonte** (ultima etichetta, 36–40 px); elimina quelle in più.
- Titolo serif e logo della testata: `delete_element` (o il serif diventa la domanda/tesi della slide).

### `confronto-2` (da verificare)
Pagina di partenza: **ddl p.2**.
- "una riforma" → **valore A** (es. "31,6%") e "senza basi" → **valore B** (es. "44,1%"): stessa dimensione (120–150 px), `resize_element` width 480, `position_element` A a left 50, B a left 550, stessa top. A bianco (Italia), B giallo (riferimento), oppure entrambi gialli.
- Etichette su nero → sotto ciascun valore il nome ("ITALIA", "UE"), poi una riga di didascalia e la fonte.
- Lo scarto ("12,5 PUNTI DI DISTANZA") va in un'etichetta (box) a parte, se c'è.

### `confronto-3` (da verificare)
Pagina di partenza: **bonus p.2** (elenco condensato con 5 tratti gialli).
- Una riga per valore: tratto giallo = valore, tratto bianco = etichetta ("0,07% ITALIA", "0,15% GERMANIA", "0,22% FRANCIA"); svuota i tratti in più (vedi protocollo §5.1).
- Il riquadro introduttivo sopra → cosa si misura + anno; fonte con `add_text` (stile §9).

### Fonte
- Riga "Fonte: …" a **32 px** (non 28: nei test risultava troppo piccola), bianca o bianco 80%, sotto il blocco dati, mai sotto y 1290.

## 4. Ricette per il ritmo

- **Spostare il blocco**: per `testo-basso` e `testo-centro` calcola l'altezza del blocco (titolo + corpo, dalle altezze nel documento) e `position_element` di tutte le caselle dello stesso offset verso il basso; il blocco deve finire sopra y 1260.
- **Slide `leggera`**: usa **OGM p.1** (titolo 148 px) o la casella del titolo di **bonus p.5** a 85–100 px, eliminando il corpo; oppure una sola frase grande su **OGM p.6** con il corpo eliminato.
- **Alternare gli sfondi**: con 3+ slide di testo di fila, alterna neutro → foto di enfasi → neutro; due neutri consecutivi uguali solo con ritagli molto diversi.

## 5. Titoli dal testo continuo

Con l'input continuo, **ogni slide densa ha un titolo**, preso dalle parole dell'utente:
1. se il paragrafo inizia con una frase breve (≤ ~45 caratteri) che enuncia il punto, quella frase diventa il titolo: prima parte bianca (l'oggetto), seconda parte gialla (il giudizio);
2. altrimenti usa come titolo la parte della prima frase che contiene il punto, **senza cambiare parole né ordine**, e lascia il resto nel corpo;
3. segnala nel piano ogni titolo ricavato così ("titolo ricavato dalla prima frase").
Mai inventare titoli con parole che l'utente non ha scritto, salvo copertina e CTA (regole proprie).

---

## Checklist finale

- [ ] Colonna Layout compilata; mai 3 slide consecutive dello stesso tipo o con lo stesso sfondo neutro.
- [ ] Ogni numero chiave impaginato come `numero` / `confronto-2` / `confronto-3`, con fonte a 32 px.
- [ ] Almeno una slide `leggera` se le slide dense sono 4 o più.
- [ ] Ogni slide densa ha un titolo (dalle parole dell'utente).
