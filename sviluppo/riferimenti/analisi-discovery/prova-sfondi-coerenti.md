# Report sfondi pagine 4-10 – design DAHcAiR8yGc (committed, pagine 1-3 e 11 non toccate)

Tutte le foto: Pexels, autore non verificato (WebFetch bloccato). URL diretto = images.pexels.com/photos/<ID>/pexels-photo-<ID>.jpeg?auto=compress&cs=tinysrgb&w=2160

| Pag | Pexels ID | Pagina | Asset | Crop (imageBox) / opacita' |
|---|---|---|---|---|
| 4 | 5081694 (coltello tattico nero su nero) | https://www.pexels.com/photo/close-up-of-a-silver-knife-on-black-background-5081694/ | MAHcAxHGk8o | 0,0 1080x1620; op 0.7 |
| 5 | 16399858 (monete euro su nero) | https://www.pexels.com/photo/euro-coins-on-black-background-16399858/ | MAHcA4bNGUk | left -700 top 0 2560x1440; op 0.5 |
| 6 | 6655146 (forbici dorate su nero) | https://www.pexels.com/photo/photo-of-a-steel-scissors-with-black-background-6655146/ | MAHcA0iRYI4 | 0,-150 1080x1953; op 0.7 |
| 7 | 24285680 (carta nera stropicciata) | https://www.pexels.com/photo/black-wrinkled-paper-texture-background-24285680/ | MAHcA-FjxgU | -420,0 1920x1440; op 0.9 |
| 8 | 10526895 (ghiaccio su marmo nero, B/N) | https://www.pexels.com/photo/ice-cubes-on-marble-surface-10526895/ | MAHcA2rLWVk | 0,-100 1080x1620; op 0.55 |
| 9 | 24285680 (stessa carta, altro ritaglio) | idem p7 | MAHcA-FjxgU | -1500,-600 2880x2160; op 0.9 |
| 10 | 3973919 (goccia/onde B/N) | https://www.pexels.com/photo/water-drop-in-grayscale-photography-3973919/ | MAHcA9nczQA | -540,0 2160x1440; op 0.7 |

Su ogni pagina: rettangolo nero 1080x1440 (path M0 0 H100 V100 H0 Z) mandato in fondo; foto sopra con opacita'; testi, logo, freccia, "Fonte" invariati e sopra. Note del relatore: testo originale + "Foto: Pexels – autore non verificato – <URL>".

## Cosa e' stato rimosso
- p4, p6, p8, p9: rettangolo immagine ruotato (163 / 163 / 32 / 97 gradi) con blur blu/oro: riportato a rotazione 0, 1080x1440 @0,0 e fill sostituito (stesso elemento riusato).
- p5: idem (rotazione 32) + gradiente nero (LBXCtf...) eliminato.
- p8, p9: gradiente nero eliminato.
- p7: foto mani-con-ramo sostituita, velo nero 0.69 (1096x1456) eliminato.
- p10: foto DNA/serra sostituita (stesso rettangolo a pagina intera). Freccia curva (immagine MAFI4mveudc ruotata) e carte non toccate.
- Sfondo pagina bonus (blur blu/oro MAGIb1GOecI su p5, p8, p9): NON rimovibile con le operazioni disponibili (update_fill non agisce sul background, nessun delete); e' coperto interamente dal rettangolo nero opaco in fondo. In lettura il background media risulta ancora presente (p5, p8, p9) ma invisibile.

## Problemi / compromessi
- Nessuna banconota euro in B/N su Pexels: tutte le candidate (15965061, 4201343, 7904953 dollari) sono colorate/dollari. p5 usa monete euro scure (tono bronzo, quasi monocromatico), concept "macro di soldi" ma non banconote.
- p4: nessun vero coltellino svizzero trovato; usato coltello tattico multiuso nero (resa forte, concept "strumento tuttofare" approssimato).
- p6: forbici con manico dorato (non B/N puro), ma scure e coerenti; lama in basso a destra.
- p8: i cubetti di ghiaccio finiscono dietro al corpo testo (blob chiaro dietro "senza corrispondere"/"possono avere"); testo leggibile ma il soggetto e' poco leggibile. Possibile miglioria: foto verticale con ghiaccio in basso.
- Le miniature post-commit potrebbero essere in cache; le ultime due modifiche di opacita' (p8 0.55, p10 0.7) sono nel documento ma la miniatura le mostra poco diverse.

## Asset caricati (tutti "ORA patrimoniali bg – ...") — da cestinare i RIFIUTATI
Tenuti: MAHcAxHGk8o (p4 coltello 5081694), MAHcA4bNGUk (p5 monete 16399858), MAHcA0iRYI4 (p6 forbici 6655146), MAHcA-FjxgU (p7/p9 carta 24285680), MAHcA2rLWVk (p8 ghiaccio 10526895), MAHcA9nczQA (p10 goccia 3973919).
Rifiutati (cestino):
- MAHcA6T_1xo p4 coltello arancio 20425232 (colorato, riflesso)
- MAHcA42WspA p5 dollari 7904953 (dollari, colorato)
- MAHcA1el09g p5 euro close 15965061 (colorato)
- MAHcAzxwK8k p5 euro banknotes 4201343 (colorato, fitto)
- MAHcA8wDtAo p6 forbici 803929 (chiara, filo e libro)
- MAHcA9FQ1ec p8 ghiaccio grayscale 7254236 (bicchiere, poco leggibile)
- MAHcA_aW3lc p10 goccia 3989915 (blu-grigio, soggetto piccolo)

## Correzioni alla skill
1. Pagine bonus: il background media (blur blu/oro) non e' modificabile ne' eliminabile con edit-design; l'unico modo e' coprirlo con un rettangolo nero 1080x1440 mandato in fondo (insert_shape + layer_element back). Anche il rettangolo ruotato va riusato: rotate_element 0 -> resize 1080x1440 -> position 0,0 -> update_fill -> crop_media (ordine verificato, funziona sullo stesso elemento).
2. insert_shape inserisce in cima e restituisce il locator solo nella risposta: servono due chiamate (insert, poi layer_element back con l'id nuovo). Con un'unica chiamata si puo' fare tutto il resto (rotate/resize/fill/crop/opacity/delete) e l'insert per ultimo; layer back + replace_speaker_notes nella chiamata seguente.
3. Gradienti neri (bonus p2-p5) e veli (OGM p6, 69% nero) vanno eliminati con delete_element: con il rettangolo nero sotto non servono.
4. La ricerca web non trova "swiss army knife" B/N ne' banconote euro in B/N su Pexels: tenere concept di riserva (coltello nero, monete euro su nero) nel piano.
5. Per le foto landscape (2160x1440) in 3:4 usare crop width = 1440*aspect (es. 2160 o 2560) con left negativo per centrare il soggetto; per le verticali 2:3 usare width 1080 height 1620.
6. Testo su soggetti centrali (ghiaccio p8): preferire foto con soggetto in basso o piccolo, oppure opacita' <=0.5.
7. Dopo il commit le miniature di read-design sono disponibili subito e riflettono le modifiche.
