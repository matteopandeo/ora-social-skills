# Rebuild report - DAHcAiR8yGc (11 pagine, commit OK)
Sorgenti: le copie DAHcAkDpB88 (bonus) e DAHcAoBEae4 (OGM) NON esistevano piu' ("not found"): create copie fresche.
Nuovi design di servizio da cestinare (tutti in FAHZ-Xyh_6Y): DAHcApO0B0w (ddl_caccia), DAHcAneKto0 (bonus), DAHcAhCxreU (OGM).
Ordine finale: 1 Cover A, 2 Cover B, 3 temi, 4-11 invariate (vecchie 2-9). Vecchia cover cancellata con delete_pages.
merge-designs supporta after_page_number (0 = inizio): inserimenti ddl[2] after 0, bonus[1] after 1, OGM[2] after 2, poi delete_pages [4].
Transazione aperta in lettura prima di merge: fare cancel prima di merge/delete.
## Cover A (ddl p2)
PATRIMONIALI 130px bianco, box 1000 @ left 40 top 570, lh 0.9; AMBIZIOSE? 160px #ffd957, 1000 @ left 40 top 678, lh 0.9 (una riga, nessun a capo; a 150px occupa ~900px, a 160 ~960px).
Label 56px (non 70.8): " non possiamo finanziare tutto " w 960 left 60 top 862; " con una tassa sola " w 640 left 220 top 945 (rot -0.5 mantenuta). Terza label cancellata, logo testata e kicker serif cancellati.
PROBLEMA: la cornice foto bassa (top 950) sta SOPRA le label: la seconda label spariva. Fix: layer_element front su titoli e label. Blocco finale 570-1015. Freccia + note ok.
## Cover B (bonus p1)
Serif italic 120 bianco, w 1000 left 40 top 140 (va su 2 righe, h 264). Label 60px " NON POSSIAMO FINANZIARE TUTTO " w 1000 left 40 top 760 (1 riga).
Headline "CON UNA\nTASSA SOLA" (a capo esplicito) 140px #ffd957 lh 0.95 w 1000 top 845.
Barre nere: ALLINEATE al primo tentativo. Dopo ungroup_elements i figli hanno coordinate di pagina assolute e locator "PB-LB" (senza id gruppo). Barra1 left 180 w 720 top 850 h 147; barra2 left 95 w 890 top 994 h 147 (h = 1.05 x font). Regola: barra top = riga top + ~5; centro barra = centro maiuscole della riga.
Cancellati: logo TODAY, Schlein, 2 "?". Freccia + note ok.
## Temi (OGM p2)
Etichette: "SANITA’,\nSCUOLA", WELFARE, "TRANSIZIONE\nECOLOGICA", "DRENAGGIO\nFISCALE…". PROBLEMA: il font handwritten NON ha la "À": "SANITÀ" rendeva "SANIT ,": usato "SANITA’" (come il template "SOSTENIBILITA’"). Anche "FISCALE…" collideva con la frase: frase spostata top 511->590, label DRENAGGIO top 375.
Frase: ordine find_and_replace: sfide, " per affrontare \nqueste ", strumenti concreti -> ""; " di " -> ")"; bisogno -> "molto costose"; " hanno " -> " (e soprattutto "; agricoltori -> "diverse"; "I nostri " -> "Sono tematiche molto ". Risultato 3 righe, gialli su diverse e molto costose. Foto serra invariate. Freccia + note ok.
## Correzioni alla skill
- Copie di servizio possono sparire tra sessioni: verificare con read-design e ricreare.
- merge-designs insert_pages ha after_page_number (0=inizio) e delete_pages/move_pages in modify_existing_design.
- Chiudere (cancel) la transazione di lettura prima di merge.
- §4 formula A: le label a 70.8px NON entrano ("non possiamo finanziare tutto" ~1100px): usare 56px, width 960. PATRIMONIALI 130 / AMBIZIOSE? 160 stanno in 1000px (heavy ~0.72em/char). Le caselle ddl p2 hanno top 494/567 originali.
- ddl p2: la cornice foto bassa (top 950) copre testi sotto y 950: layer_element front sui testi.
- bonus p1: ungroup -> barre con locator "PB-LB" e coordinate assolute; allineamento barre ok al 1o tentativo con "\n" esplicito nel titolo (non affidarsi al wrap).
- Font handwritten OGM p2 senza À/È accentate maiuscole: usare A' / ’.
- Lunghezza etichette handwritten: 2 righe ~11 car. ok a 85px in 533-594px.
- Dopo group_elements i figli mantengono coordinate; il gruppo ottiene nuovi id (usare quelli restituiti).
