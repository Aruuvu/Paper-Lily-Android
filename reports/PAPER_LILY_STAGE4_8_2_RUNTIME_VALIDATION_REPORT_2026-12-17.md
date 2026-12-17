# Paper Lily — Stage 4.8.2 Runtime Validation Report
Date: 2026-12-17 · Build: v2.6 (Option B) · Evidence review only; no files modified, no rebuild, Stage 4.8.3 not begun.

## Owner evidence available
- Installed v2.6 over v2.5; GALAT logo 124% and Bahasa Indonesia menu/GALAT143 credit: **PASS** (owner-confirmed).
- Full playthrough to True Ending, ~5 hours total: owner reported **no problem**; 120 FPS stable, no lag, no heat, normal battery drain.
- Screenshot evidence supplied: Lacie to-do note (text overflows paper edge — separate visual issue, not one of the seven targets) and a door-interaction video (confirmed original design: doors require action button).
- **No screenshot or recording of any of the seven target lines was supplied.** Implementation in the APK (Stage 4.6/4.7 verified) is not runtime proof, and a problem-free playthrough does not prove each line was encountered, especially optional/branch lines.

## Seven target lines

| ID | Expected location | Implemented wording | Runtime evidence | Verdict |
|---|---|---|---|---|
| PL45-V001 | `events_Ch1_Forest_Lakeside_Tent_Interior.po` — terrarium/caterpillar event (`event_take_caterpillar`), moth sibling | Diam kau. Habis kau, bajingan. | None direct; optional/branch-dependent interaction, encounter not confirmed | **UNVERIFIED** |
| PL45-V004 | `events_Ch1_MK_B2F_Cages.po` — using knife item on Sai (`item_knife_blk_on_sai`), Lacie internal | (Kena kau... aku memang nggak berteman.) | None direct; optional item interaction, encounter not confirmed | **UNVERIFIED** |
| PL45-V009 | `events_Prologue_Club_Occult.po` — Saki/prologue_girl1 to Kat | Minggat, Kat. Siniin itu! | Prologue is not playable in Chapter 1 build (no Prologue rooms/events; leftover text only) | **UNVERIFIED — unreachable in this build** |
| PL45-V011 | `events_Ch1_Forest_Lakeside_Tent_Interior.po` — caterpillar "Kill it here" choice branch, moth sibling | ...Sial. Itu tadi lumayan metal. | None direct; choice-branch line, encounter not confirmed | **UNVERIFIED** |
| PL45-V012 | `events_Ch1_Global.po` — `ch1_event_mk_first_enter`, Lacie | Kok... Kenapa kamu nggak pergi saja... | None direct; plausibly on main path and owner reported no problem, but no visual evidence of this line | **UNVERIFIED** |
| PL45-S008 | `events_Ch1_Global.po` — `ch1_event_sai_meet`, Sai | Gila, ini kejadian paling kocak minggu ini. | None direct; plausibly on main path and owner reported no problem, but no visual evidence of this line | **UNVERIFIED** |
| PL45-S010 | `events_Prologue_Club_Occult.po` — peer about Saki | Jangan pedulikan Saki. Aslinya dia nggak sebrengsek itu, cuma pura-pura. | Prologue unreachable in this build (as V009); longest line, wrap risk cannot be tested here | **UNVERIFIED — unreachable in this build** |

For every target: clipping, wrapping, glyph rendering, and dialogue advancement are therefore **not directly verified**; no FAIL is recorded because no defect in these lines was observed.

## Other runtime findings (not targets)
- Logo 124%, Indonesian menu, GALAT143 credit: PASS.
- Performance/thermal/battery over full clear: PASS (owner-reported).
- Lacie to-do note: text overflows the paper edge and is hard to read — **visual FAIL, flagged ⏳** for owner decision; shorter-wording proposals prepared, nothing applied.
- Door requiring A press: original design, not a bug.

## Conclusion
Stage 4.8.2 outcome: **build-level runtime validation PASS** (install-over, boot, language, credit, logo, full True Ending clear, performance), **seven target lines UNVERIFIED at runtime** (5 Chapter 1 lines without direct visual evidence, 2 prologue lines permanently unreachable in this build), **1 unrelated visual issue flagged** (note overflow). No modifications made; awaiting owner authorization for any next stage.
