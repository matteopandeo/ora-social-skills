# Report test immagini web – design DAHcAiR8yGc, pagine 1-3 (committed)

## Problemi di ambiente
- WebFetch NON utilizzabile: unsplash.com e www.pexels.com non risolvono dall'ambiente (ENOTFOUND). Impossibile aprire pagine foto: niente URL images.unsplash.com, niente nome autore, niente dimensioni dalla pagina.
- Unsplash quindi scartato in blocco; solo Pexels (ID dall'URL, URL diretto costruito).
- WebSearch restituisce solo titoli/URL e un riassunto: non si vede l'immagine. L'unico modo di "vedere" le candidate e' importarle in Canva (upload-asset-from-url, ~1 s, tutti gli import riusciti con w=2160) e guardare la miniatura di get-assets (mostra l'immagine).
- Autori non verificabili: nelle note c'e' "autore non verificato".
- Il secchio sotto perdita NON e' emerso in nessuna ricerca Pexels (10+ varianti): risultati = rubinetti, tubi, video.

## Query usate
P1: "water dripping into bucket leak dark", "bucket catching water leaking roof ceiling", "leaking roof bucket", "red bucket catching water drops from ceiling", "empty bucket under dripping water indoor dark room", "galvanized metal bucket rain water dripping moody dark", "overflowing bucket water spilling", "buckets water dripping from ceiling in abandoned room".
P2: "piggy bank pile of bills", "pexels piggy bank stack of papers documents", "piggy bank dark moody low key black background coins", "small piggy bank on stack of paper bills invoices desk".
P3: "many hands reaching for coin", "crowd hands raised up reaching dark", "pexels hands reaching toward coin from many people", "hands reaching up from darkness group of hands", "many hands reaching for money cash grabbing".

## Candidate
P1
- Pexels 12271457 faucet drip grayscale (2160x2160, asset MAHcAgvi9OE): SCELTA. Scuro a sinistra, goccia forte, bianco e nero; concept ridotto a "una perdita" (non secchio).
- 18302377 stanza abbandonata con acqua (MAHcAs9zbUM): scartata, chiara, nessun soggetto.
- 3562689 secchio+scopa in stanza in ristrutturazione (MAHcAtovyiQ): scartata, il secchio e' un dettaglio minuscolo, tono chiaro.
- 6192934 soffitto danneggiato (MAHcAmR8R8U): scartata, nessun secchio/perdita.
- 3964796 grondaia (MAHcAuVFKC8), 4406597 tubo arrugginito (MAHcAjEz8Io): scartate, off-concept/verdi/chiare.
P2
- 6781340 maialino nero su euro con bitcoin (2160x3240, MAHcAg3M5cw): provata e RIFIUTATA: scritta "FUTURE" gessata sul maialino (testo leggibile), bitcoin = crypto, maialino coperto dal gradiente blu del template, non si riconosce.
- 11624823 maialino rosa su dollari (MAHcAgwAmAQ): provata e RIFIUTATA: dollari USA, pig enorme (non "minuscolo") a qualunque ritaglio 3:4 perche' landscape, fango rosa dopo opacita'.
- 12955822 maialino dorato con monete (2160x1440, MAHcAgkQApU): SCELTA (soluzione di ripiego): moody a opacita' 0.65 su nero, testi leggibili; ma maialino grande e sfocato, concept "piccolo davanti a pila di bollette" NON reso.
- 12956000 (mano + salvadanaio dorato su bianco, MAHcAvxPbsk): non provata, fondo bianco/chiaro.
- 34383953 maialino su euro verdi (MAHcAhFXJKQ): scartata, scritta "SAVE", verde fluo.
P3
- 12660640 studio shot di mani che si alzano su nero (2160x3240, MAHcAh8sdw8): SCELTA. Parte alta nera (etichette bianche leggibili), mani in basso.
- 11162883 mani/scultura folla (MAHcAqnsFho): non provata in slide; troppo fitta/chiara per testo.
- 11684302 pattern di mani (MAHcAkCk9zQ): scartata, illustrazione/pattern "horror".

## Scelte finali
| Pag | Banca | Autore | Pagina | URL diretto | Asset | Resa |
|---|---|---|---|---|---|---|
| 1 | Pexels | n.v. | https://www.pexels.com/photo/faucet-with-dripping-water-in-grayscale-photography-12271457/ | https://images.pexels.com/photos/12271457/pexels-photo-12271457.jpeg?auto=compress&cs=tinysrgb&w=2160 | MAHcAgvi9OE | cornice resa 1080x1440 @0,0; crop imageBox 1700x1700 left -250 top -60; opacita' 0.85 su rettangolo nero 1080x1440 mandato indietro; eliminata la cornice bassa (top 950) |
| 2 | Pexels | n.v. | https://www.pexels.com/photo/gold-and-silver-coins-scattered-near-gold-coin-bank-12955822/ | .../photos/12955822/pexels-photo-12955822.jpeg?auto=compress&cs=tinysrgb&w=2160 | MAHcAgkQApU | crop 2160x1440 left -400 top 0; opacita' 0.65 su rettangolo nero in fondo |
| 3 | Pexels | n.v. | https://www.pexels.com/photo/studio-shot-of-hands-reaching-on-black-background-12660640/ | .../photos/12660640/pexels-photo-12660640.jpeg?auto=compress&cs=tinysrgb&w=2160 | MAHcAh8sdw8 | cornice resa 1080x1440 @0,0; crop 1080x1620 left 0 top 0; eliminata la cornice bassa serra |

Valutazione art director: P3 forte, concept ok (mani verso una luce). P1 d'impatto e leggibile ma e' una goccia, non "tante perdite / un secchio". P2 debole: leggibile e moody, ma il concept non si legge; da rifare se si trova una foto scura di maialino piccolo su pila di carte (Unsplash richiederebbe WebFetch).
Testo, logo, freccia restano sopra (nessun layer da correggere). Note del relatore: testo originale + "Foto: Pexels – autore non verificato – URL". Pagine 4-11 non toccate.

## Correzioni alla skill (ricerca-immagini-web.md)
1. §3.4: WebFetch puo' essere bloccato (unsplash.com e pexels.com ENOTFOUND): in quel caso Unsplash e' inutilizzabile e l'autore non si ricava; scrivere "autore non verificato" nelle note.
2. §3: WebSearch non mostra le immagini. Per valutarle: `upload-asset-from-url` poi `get-assets` (la miniatura appare). Procedura veloce: caricare 3-4 candidate in parallelo e guardarle prima di metterle in slide.
3. §3: l'ID Pexels si ricava dall'URL del risultato; query tipo "pexels <soggetto> dark background" non dicono nulla sul tono: la ricerca letterale del concept (secchio sotto perdita) spesso non esiste su Pexels. Cercare concept piu' semplici (un oggetto su fondo scuro: rubinetto, mani su nero) o cambiare concept dopo 3 tentativi, come gia' scritto.
4. §4: aggiungere "niente scritte leggibili nemmeno sugli oggetti (es. 'FUTURE', 'SAVE')" e "valuta euro, non dollari" per temi italiani.
5. §5.3/5.4: le cornici dei template sono spesso piu' grandi della pagina (es. 1594x1986 a top -199): prima di `crop_media` fare `resize_element` 1080x1440 + `position_element` 0,0, poi crop con imageBox relativo alla pagina (verificato: left/top negativi, width/height = dimensioni dell'immagine scalata).
6. §5.4: le foto landscape ritagliate in 3:4 ingrandiscono il soggetto (maialino 2160x1440 -> 1440 alto = soggetto enorme): per soggetti "piccoli" servono foto verticali o con molto spazio intorno.
7. §5.4: per scurire una foto chiara serve prima un `insert_shape` nero 1080x1440 (path "M0 0H100V100H0z", viewbox 100x100) e `layer_element back` (inserito finisce in cima e copre tutto), poi `update_opacity` 0.5-0.85 sulla foto; i fondi pagina del template sono bianchi.
8. Le foto scure/monocromatiche (bianco e nero, nero con mani) rendono molto meglio dei gradienti blu del template: P2 ha un gradiente blu #193267 sopra la foto che vira i colori.
