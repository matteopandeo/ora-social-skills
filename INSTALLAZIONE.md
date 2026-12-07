# Installare le skill di ORA!

Scegli il tuo assistente:
- [Claude (app desktop, web, mobile)](#claude-app-desktop-web)
- [Claude Code](#claude-code)
- [Codex](#codex)
- [ChatGPT](#chatgpt)

In ogni caso ti serve lo **zip della skill**, dalla cartella [`scarica/`](scarica/):
- [caroselli-canva-ora.zip](scarica/caroselli-canva-ora.zip): caroselli Instagram su Canva;
- [ora-single-card.zip](scarica/ora-single-card.zip): card Instagram singola.

Su GitHub apri il file e clicca **"Download raw file"** (l'icona con la freccia in basso). Se il repository è privato devi aver fatto l'accesso a GitHub con un account che lo vede.

I menu delle app cambiano spesso nome. Se non trovi una voce, cerca "Skill" o "Competenze" nelle impostazioni.

---

## Claude (app desktop, web)

1. Apri Claude e vai in **Impostazioni → Funzionalità** (o "Capabilities"). Controlla che **l'esecuzione di codice e la creazione di file** siano attive: le skill ne hanno bisogno.
2. Apri **Plugin** nella barra laterale (in alcune versioni: **Impostazioni → Funzionalità → Skill**), clicca **Aggiungi** o **Carica skill** e scegli lo zip scaricato. La skill compare come "Di tua creazione".
3. Attiva l'interruttore accanto alla skill.
4. **Solo per Caroselli Canva:** in **Impostazioni → Connettori** collega **Canva** con l'account che vede i brand template di ORA!.
5. Apri una **nuova conversazione** (le skill si caricano all'inizio) e prova: *"Crea un carosello con questo testo: …"*.

Nei piani Team ed Enterprise l'amministratore può pubblicare la skill per tutta l'organizzazione: così non deve installarla ognuno.

**Aggiornare:** carica lo zip della nuova versione al posto del vecchio (o come nuova versione, se l'app lo propone) e disattiva la versione precedente, così non ne restano attive due con lo stesso compito.

## Claude Code

**Il modo più semplice: lavorare dentro il repository.** Clona il repository e avvia Claude Code nella sua cartella: le skill sono già collegate in `.claude/skills/` e si attivano da sole.

```bash
git clone https://github.com/matteopandeo/ora-social-skills.git
```

```bash
cd ora-social-skills
```

```bash
claude
```

**Per averle in tutti i progetti**, collegale nella cartella personale delle skill. Con il collegamento, un `git pull` nel repository aggiorna anche le skill:

```bash
mkdir -p ~/.claude/skills
```

```bash
ln -s "$PWD/skills/caroselli-canva-ora" ~/.claude/skills/caroselli-canva-ora
```

```bash
ln -s "$PWD/skills/ora-single-card" ~/.claude/skills/ora-single-card
```

(Su Windows, invece del collegamento, copia le cartelle da `skills/` a `%USERPROFILE%\.claude\skills\`.)

Riavvia Claude Code. Per i caroselli serve anche il server MCP di Canva configurato in Claude Code.

## Codex

**Dentro il repository:** clona il repository e avvia Codex nella sua cartella. Le skill sono già collegate in `.agents/skills/`, la cartella che Codex legge nei progetti.

**Per averle in tutti i progetti:** collegale nella cartella personale delle skill di Codex (dal repository clonato):

```bash
mkdir -p ~/.agents/skills
```

```bash
ln -s "$PWD/skills/ora-single-card" ~/.agents/skills/ora-single-card
```

Riavvia Codex. Se la skill non compare, controlla nella [documentazione di Codex](https://developers.openai.com/codex/skills) la cartella personale corretta per la tua versione: alcune guide indicano `~/.codex/skills/`.

Si richiama per nome, per esempio `$ora-single-card`, oppure basta chiedere *"Fammi una card per…"*. Caroselli Canva su Codex non è ancora stato provato: serve un connettore Canva con gli stessi strumenti di Claude.

## ChatGPT

1. In ChatGPT apri **Skill** (a volte sotto **Plugin → Skill**), clicca **Crea** e poi **Carica dal computer**.
2. Carica la **cartella** della skill: scarica il repository come zip da GitHub (**Code → Download ZIP**), estrailo e scegli la cartella `skills/ora-single-card`. ChatGPT vuole la cartella intera, non solo il `SKILL.md`.
3. Attendi la verifica di ChatGPT, poi attiva la skill e provala in una nuova chat.

Se usi la schermata di importazione dei **plugin**, carica [ora-single-card-plugin.zip](scarica/ora-single-card-plugin.zip).

Le skill in ChatGPT dipendono dal piano e dalle impostazioni dello spazio di lavoro: se non vedi la voce, chiedi all'amministratore. **Single Card** è pensata anche per ChatGPT. **Caroselli Canva** su ChatGPT non è stata provata: richiede il connettore Canva con gli strumenti di modifica dei design.

---

## Aggiornare o tornare a una versione precedente

- L'ultima versione di ogni skill è sempre in [`scarica/`](scarica/); le versioni precedenti sono in [`scarica/versioni/`](scarica/versioni/) (per esempio `caroselli-canva-ora-v3.0.zip`).
- Per tornare indietro: carica lo zip della versione che vuoi al posto di quello attuale (Claude, ChatGPT), oppure in Claude Code e Codex `git checkout` del commit indicato nella tabella delle versioni del [README](README.md).
- Cosa cambia tra le versioni: [CHANGELOG di Caroselli Canva](skills/caroselli-canva-ora/CHANGELOG.md).

## Problemi frequenti

| Problema | Soluzione |
|---|---|
| L'assistente non usa la skill | Apri una conversazione nuova; controlla che la skill sia attiva; nomina il compito in modo esplicito ("crea un carosello Instagram…"). |
| Due versioni attive insieme | Disattiva la vecchia: con due skill simili l'assistente ne sceglie una a caso. |
| "Non riesco ad accedere ai template" | Il connettore Canva è collegato a un account che non vede i brand template di ORA!: chiedi l'accesso al team comunicazione. |
| La card non viene generata (Single Card) | Serve l'esecuzione di codice Python con Pillow: attivala nelle impostazioni dell'assistente. |
