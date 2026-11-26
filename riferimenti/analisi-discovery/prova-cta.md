# CTA applicata a DAHcAiR8yGc (committed)

- merge insert_pages DAHbZG4u9gU p2 in coda (12 pagine), poi delete_pages [11] (vecchia chiusura folla, verificata da miniatura): 11 pagine, p11 = nuova CTA.
- p11: commento "Tassare i patrimoni ha senso solo se serve a ridurre le tasse sui redditi." (a 56px/596px di larghezza andava a 4 righe -> font 52 + larghezza 720: 3 righe); slogan "Non per fare più spesa" (2 righe, bianco); sfondo carta 24285680 (MAHcA-FjxgU) crop left -900 top -200 2400x1800, opacita' 0.9 + rettangolo nero 1080x1440 in fondo; note sostituite.
- Frecce rimosse dalle p1-10 (delete_element sul gruppo); nient'altro cambiato.

## Correzioni alla skill (chiusura-cta.md)
1. Nel modello la "forma di sfondo" e' un `shape` 1080.77x1440 con fill vuoto (isMediaReplaceable), primo elemento (in fondo); update_fill + crop_media + update_opacity funzionano sullo stesso elemento. Sotto: 2 gradienti neri ruotati (-65 e +15.6 gradi) senza nome.
2. Commento: 596 px di larghezza e 56px => il testo di ~73 caratteri fa 4 righe (altezza 268). Soluzione: font 52 + resize_element width 720 (3 righe, altezza 186). Riportare il limite a ~60 caratteri a 596 px o prevedere subito 52px/720px.
3. Slogan: un solo tratto bianco, replace_text OK; "Non per fare più spesa" occupa 2 righe.
4. Le note del modello contengono istruzioni di compilazione ("COMMENTO – sostituisci commento e slogan (2-3 parole in giallo #FFD957)..."): sostituite.
5. Il modello usa il logo come rect con immagine a 376/1319; la pillola e' un gruppo (rettangolo bordo + testo "link in bio"). Nessuna freccia nel modello.
6. insert_shape (rettangolo nero) va in cima: serve layer_element back in una chiamata successiva; con carta nera e sfondo gia' scuro la miniatura risulta scura a sinistra e in basso: ok.
7. Le frecce nei caroselli vecchi: gruppo di 2 forme a 952/1331 76x76, delete_element sul gruppo funziona (locator PBxxx-LByyy del gruppo).
8. Le chiamate edit-design in parallelo su pagine diverse nella stessa transazione funzionano.
