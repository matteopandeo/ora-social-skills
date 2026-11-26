# Build report - Carosello Patrimoniali ambiziose

Carousel: DAHcAiR8yGc  edit: https://www.canva.com/d/St0wDJCO80-eowc  (view https://www.canva.com/d/BUUTCGPAYI2T9-F). 9 pages, in folder FAHZ-Xyh_6Y, committed.
Service designs (to trash): DAHcAoBEae4 "Copia di OGM" (https://www.canva.com/d/06ZZsLS2xka8Z3H), DAHcAkDpB88 "Copia di bonus_200_euro" (https://www.canva.com/d/LcDGTyzrhtCqqCg). Not renamed.
Export PNG pages 1-9 obtained (URLs on export-download.canva.com, not downloaded).

## Per slide
1. OGM p6: headline PATRIMONIALI / AMBIZIOSE(yellow)? at 110px; headline box had to be widened to 864 (at 794 "PATRIMONIALI" wrapped, the "I" fell on a 2nd line). Body moved to top 389 (headline bottom 348 + 40). Body 2 yellow runs, bold-white run emptied. CTA group deleted. Photo kept (hands/branch, to replace).
2. bonus p5: title + body ok; "soluzione universale" yellow (template yellow run is NOT bold), "ridurre le tasse sui redditi" bold white. Trailing "\n" runs remain (invisible).
3. bonus p3: heading 3 lines, body 2 yellow runs. ok.
4. bonus p4: ok; "Fonte: [da inserire]" add_text then format 28/#fff/start; top 1250, height 33 -> bottom 1283, clear of logo (1319).
5. OGM p6: headline wraps to 3 lines (SLOGAN on 3rd line, box 794 too narrow for "CONTA PIU DELLO SLOGAN"); body moved to top 383. 2 yellow runs used, the other yellow runs emptied. CTA deleted.
6. bonus p3: ok. Needed a placeholder trick for the "." run (see corrections).
7. bonus p2: intro 8 lines at 56px ends ~y 623, would touch list at 615 -> list moved to top 660 (no font change). "riorganizzazioni patrimoniali" wraps on 2 lines in the 85px condensed list (5 visual lines total, ends ~1116). Only "elusione fiscale" yellow.
8. OGM p11: both cards ok, check mark deleted, curved arrow + DNA photo kept. White arrow readable on the photo.
9. bonus p6: claim replaced (3 lines, yellow), CTA and crowd photo untouched.
All slides: speaker notes replaced (slide 4 with "Fonte: da inserire"; slide 9 with claim + CTA text). Advance arrow grouped on slides 1-8. Logo never touched.

## Arrow variant that worked (outline)
insert_shape page, left 952, top 1331, 76x76, view_box 100x100, path "M50 4 A46 46 0 1 1 49.99 4 Z", stroke_color #ffffff, stroke_weight 5, NO color -> renders as hollow ring (correct).
insert_shape same box, path "M26 45 H56 V32 L76 50 L56 68 V55 H26 Z", color #ffffff.
group_elements with the two returned locator ids (needs a second call, ids are only known after insert). Filled variant not needed.

## Visual check notes
All 9 thumbnails checked after each edit; no overflow, no logo overlap. Remaining: slides 1, 5, 8 still carry template photos (hands/branch, DNA/greenhouse) pending user stock; slides 2,3,4,6,7 abstract bokeh (allowed), slide 9 crowd (fixed rule).

## Correzioni alla skill
1. **find_and_replace_text replaces ALL occurrences** of find_text in the box (not just the first). The protocol says "find_text deve essere esatto e univoco": it must be unique at the moment of the call, including text already inserted by earlier ops in the same batch. I hit it with ", " on slide 1 (it turned every comma of the newly written text into ")"). Rule: replace short/ambiguous runs (", ", ".", " e ") FIRST while unique, or empty the other occurrences first; never search a string that your own earlier replacements introduced. Also substring collisions: "non chi e " is contained in "non chi e gia ".
2. Technique not in protocol: to change a run whose text is a lone "." (non unique), first replace the other occurrences with a placeholder like "@" (no dot), replace ".", then replace "@" back. Works, formatting kept.
3. Empty replacement ("") IS accepted by find_and_replace_text and removes the run (also yellow ones). Document it in protocol 5.1 (currently "o accorpali").
4. Catalog texts are stale/wrong versus the real template copies: apostrophes are typographic (’) not ' ("COSA DEVE \nFARE L’" and "l’anno", "L’Italia"); OGM p6 body runs are 13 runs with 5 yellow + 1 bold-white (matches), but the run text " in campo e per l'iscrizione ..." uses a straight apostrophe; bonus p3 yellow run is "700 milioni l’anno: abbastanza per circa 270 mila beneficiari"; bonus p2 intro 2nd paragraph is ".\n\nQuindi non tutti gli under 35..." (so the intro is shorter than the catalog's ~230 chars); bonus p3 heading is "C’è ANCHE IL PROBLEMA DELLE RISORSE". Tell the skill to ALWAYS copy find_text from the read-design textRegions, never from the catalog.
5. Bonus p5 (page 2 of slide 2): title yellow run "non è distribuire" is weight normal (condensed font), not bold; catalog says "giallo bold" for body gialli only - fine, but the "Meno spesa..." paragraph uses color #fffffa and trailing "\n" runs that cannot be removed (harmless).
6. add_text default is 16px, #000000, font YACgEZ1cb1Q,0, line height 1.4 and the box is 18.8px tall until format_text; the protocol says only "28 px, bianco": it must say add_text then a SECOND call format_text font_size 28, color #ffffff, text_align start (locator id known only after add_text). Result box 864x33 at top 1250 -> bottom 1283, safe above logo 1319. Note the OGM logo sits at top 1335 and bonus p6 logo at 1332 (271x83), bonus p2-5 logo at 1319.
7. Arrow: protocol §7 "Non verificato" can now be verified: the outline-circle variant works (renders hollow). Fill in the exact params above and add that group_elements needs a separate call after insert (locator ids only returned after insert). Also in a batch the thumbnail status is "edits_unverified": always inspect the returned document.
8. Headline width: OGM p6 headline box is 794 wide. At 110px "PATRIMONIALI" wraps; resize_element width 864 fixes it. At 74.7px a 22-char second line ("CONTA PIU DELLO SLOGAN") wraps too: catalog capacity "~24 car/riga" for OGM p6 headline is optimistic (real ~20 with heavy caps). After changing a headline, move the body with position_element to headline_top + height + ~40 (height is returned in the document).
9. Text boxes keep trailing "\n" runs; when you empty runs the box height shrinks automatically (height in returned document is reliable for overlap checks), but the thumbnail is the real check.
10. bonus p2 list at 85px condensed: ~21 chars/line, "riorganizzazioni patrimoniali" (29 chars) wraps; the catalog says "~21-24"; plan lists with lines <= 22 chars.
11. SKILL.md §3 step 4 "2 pagine alla volta" read: confirmed read-design returns 2 pages per call; a continuation call needs transaction_id with filter page_indices. After committing, merge page order was verified (page 1 OGM p6, 2 bonus p5, 3 bonus p3, 4 bonus p4, 5 OGM p6, 6 bonus p3, 7 bonus p2, 8 OGM p11, 9 bonus p6).
12. Merge: right after merge the page ids/thumbnails are available at once in read-design with open_transaction (page 2 thumbnail missing but design_content fine). Each merge-designs call succeeded without extra approval prompts in this run.
