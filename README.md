# Skill del team comunicazione di ORA!

Qui trovi le **skill** che il team comunicazione di ORA! usa con gli assistenti AI (Claude, Claude Code, Codex, ChatGPT) per produrre i contenuti social nello stile del partito.

Una skill è una cartella di istruzioni che insegna all'assistente un lavoro preciso: come impaginare un carosello, quali template usare, quali errori evitare. La installi una volta, poi basta chiedere, per esempio "Crea un carosello con questo testo".

**Vuoi solo iniziare?** Scarica la skill che ti serve dalla tabella qui sotto e segui la [guida all'installazione](INSTALLAZIONE.md) per il tuo assistente. Bastano 5 minuti.

## Le skill

| Skill | Cosa fa | Cosa serve | Funziona con | Scarica |
|---|---|---|---|---|
| **[Caroselli Canva](skills/caroselli-canva-ora/)** (v3.2) | Trasforma un testo in un **carosello Instagram** 3:4 su Canva, con i brand template ORA!, giallo #ffd957, logo, due copertine tra cui scegliere e la CTA "Iscriviti e partecipa". Tutto resta modificabile in Canva. | il **connettore Canva** collegato a un account con accesso ai brand template di ORA! | Claude (app e web), Claude Code. Codex e ChatGPT: non testato | [caroselli-canva-ora.zip](scarica/caroselli-canva-ora.zip) |
| **[Single Card](skills/ora-single-card/)** (v3.2.1) | Crea una **card Instagram singola** 3:4. Include i ritratti ORA! e la verifica del logo ufficiale delle testate citate. Consegna un PNG. | Python con Pillow e, per la generazione o il ritocco, uno strumento immagini | Codex, ChatGPT, Claude Code, Claude con l'esecuzione di codice attiva | [Skill](scarica/ora-single-card.zip) · [Plugin ChatGPT](scarica/ora-single-card-plugin.zip) |

Per reel e miniature di YouTube il team ha altre skill (`ora-canva`, `copertine-youtube-ora`): le copie di riferimento sono in [`sviluppo/riferimenti/03-ORA-e-Canva/`](sviluppo/riferimenti/03-ORA-e-Canva/), ma non sono mantenute in questo repository.

## Come si usa, in breve

1. **Installa** la skill sul tuo assistente: [guida all'installazione](INSTALLAZIONE.md).
2. **Chiedi** in linguaggio naturale, incollando il tuo testo:
   - *"Crea un carosello con questo testo: …"* (Caroselli Canva);
   - *"Fammi una card per questa intervista: …"* (Single Card).
3. **Approva il piano.** Per i caroselli l'assistente ti mostra prima un piano: copertine, slide, colori, immagini. Costruisce su Canva solo dopo il tuo OK.
4. **Rifinisci su Canva.** Il carosello finisce nella cartella "post prodotti" del Canva di ORA!. Scegli una delle due copertine (pagine 1 e 2) ed elimina l'altra, controlla la vista griglia e pubblica.

## Versioni

Ogni versione delle skill viene congelata, così puoi sempre tornare a quella che funzionava.

| Skill | Ultima versione | Versioni precedenti | Novità |
|---|---|---|---|
| Caroselli Canva | v3.2 (07/12/2026) | [`scarica/versioni/`](scarica/versioni/): v3.0, v3.1, v3.2 | [CHANGELOG](skills/caroselli-canva-ora/CHANGELOG.md) |
| Single Card | v3.2.1 | [v1](scarica/versioni/ora-single-card-v1.zip) | Archivio dei ritratti ORA! e verifica obbligatoria del logo della testata |

Per tornare indietro: scarica lo zip della versione da `scarica/versioni/` e ricaricalo al posto di quello attuale. Le istruzioni sono nella [guida](INSTALLAZIONE.md#aggiornare-o-tornare-a-una-versione-precedente).

## Com'è organizzato il repository

| Cartella | Per chi | Contenuto |
|---|---|---|
| [`skills/`](skills/) | tutti | le skill, una cartella ciascuna, con il `SKILL.md` e i file di supporto |
| [`scarica/`](scarica/) | tutti | gli zip pronti da installare e le versioni precedenti |
| [`INSTALLAZIONE.md`](INSTALLAZIONE.md) | tutti | come installare le skill su Claude, Claude Code, Codex e ChatGPT |
| [`sviluppo/`](sviluppo/) | chi migliora le skill | batteria di test, analisi, riferimenti, strumenti (scraper di Instagram, creazione degli zip) |
| `.claude/skills/`, `.agents/skills/` | Claude Code e Codex | collegamenti alle cartelle di `skills/`: chi clona il repository e ci lavora dentro trova le skill già attive |

## Domande frequenti

- **Serve un account Canva?** Per i caroselli sì: l'account deve vedere i brand template di ORA! (OGM, ddl_caccia, bonus_200_euro) e il modello della slide CTA. Chiedi l'accesso al team comunicazione.
- **I testi politici li scrive l'AI?** No. Le skill impaginano il **tuo** testo senza riscriverlo. Correggono solo i refusi e segnalano ogni intervento nel piano.
- **Posso modificare una skill?** Sì: le istruzioni sono file di testo in `skills/`. Prima di pubblicare una modifica leggi [`sviluppo/README.md`](sviluppo/README.md): ogni modifica va provata con la batteria di test e registrata nel CHANGELOG.
