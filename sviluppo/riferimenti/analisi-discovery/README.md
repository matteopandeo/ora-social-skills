# Analisi della fase di discovery (26/11/2026)

Report grezzi prodotti durante la progettazione della skill `caroselli-canva-ora`. Servono come traccia delle scelte; le regole operative valide sono quelle nella skill.

| File | Contenuto |
|---|---|
| `brand-template.md` | i 4 brand template indicati dal team: pagine, identità visiva, limiti di lettura |
| `caroselli-storici.md` | gli 8 caroselli di riferimento: testo per pagina, funzioni, schemi ricorrenti |
| `capacita-mcp-canva.md` | mappa degli strumenti del connettore Canva |
| `skill-del-team.md` | convenzioni, regole e protocolli delle skill del team (cartella `../03-ORA-e-Canva/`) |
| `test-tecnico.md` | prova reale su copie usa-e-getta: unione pagine, testo, immagini, commit, export |
| `prova-carosello-patrimoniali.md` | primo carosello reale costruito con la skill (26/11/2026) e correzioni emerse |

Il catalogo delle pagine è stato spostato direttamente nella skill: `skills/caroselli-canva-ora/references/catalogo-pagine.md`.

Decisioni prese con il team in discovery:
- formato unico 3:4 (1080×1440);
- pagine solo dai brand template OGM, ddl_caccia, bonus_200_euro; Truffarellum (4:5) solo come riferimento di stile; niente template di sistema (`TEMPLATE_carosello_*`);
- visual: foto dell'utente → stock Canva scelto dall'utente su parole chiave → `generate-image` di Canva come ultima risorsa; niente API esterne;
- nessuna dicitura AI; mai persone reali riconoscibili o loghi di partiti generati con AI;
- testo: input diviso per slide o continuo; ammessi solo correzione refusi, scelta del giallo, copertina/CTA se mancano, accorciamento minimo segnalato;
- CTA standard adattabile; freccia su tutte le slide tranne l'ultima, nessun contatore; "Fonte:" obbligatoria sui numeri; 6–12 slide indicative, massimo 16;
- flusso: piano → approvazione → costruzione nella cartella post prodotti → anteprime e link; niente caption.
