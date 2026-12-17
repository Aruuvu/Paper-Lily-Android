# v27 hold-to-repeat (staged, no build)

Videos compared 2026-12-17:
- Video 1 (Paper Lily v2.6): holding D-pad down in Load menu moves
  selection once then stops; holding A during bookshelf dialogue
  types at normal speed, one advance only.
- Video 2 (OMORI): holding A fast-advances dialogue pages
  repeatedly; holding D-pad in save menu scrolls/wraps continuously.

Cause: RPGM/VND has built-in key repeat while held. Our Java
overlay sent exactly one ACTION_DOWN per touch, no repeats, and
Godot menus/dialogue react to just-pressed events.

Staged fix in src/com/kiki/pad/OverlayAct.java (from v25 source):
repeat A (Z) + D-pad directions only, 400ms initial delay then
every 100ms (RPGM timing), ACTION_DOWN with increasing
repeatCount, stop on release/cancel/direction change.
B excluded (menu toggle flicker risk), X run is held-state,
Y special excluded.

Compile-checked against stubs (COMPILE_OK). NOT phone-verified:
Godot may treat repeatCount>0 as echo and game code may ignore
echo events. Decisive test in v27 build: hold A in dialogue
(should fast-advance) and hold D-pad in a long menu (should
scroll). If echo is ignored, fallback is down/up pulses.
