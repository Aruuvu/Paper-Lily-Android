# Paper Lily — Dead / Unused / Broken Code Deep Search
Date: 2026-12-16. **Report only — nothing built, modified, or deleted.**
Scope: Lacie Engine.dll (710 KB, Godot 3.5.3 Mono, Lacie Engine 1.5.4), 488 script stubs, recovered `_core00`/`_ch100` packs, definitions, 10 translation packs, and our Android overlay/build tree (v1.3–v1.9).
Personal/research only.

## TL;DR
The game itself is **clean**: no test/debug junk files, **0 broken non-script asset references**, all 49 definition JSON parse, no duplicate/fuzzy `.po` entries. The "dumb code" is mostly **designed seams that do nothing in this build** (achievements, Steam, platform, debug manager = Null objects), **debug/editor code gated but not stripped** (which is why Debug Room/FPS appeared in our debug-template APK), small leftovers (Project Kat/prologue/Ch2/Ch4, 6 space-named sprites, `chara2–4`, Polish duplicate `.po`), and a few real bugs (`Rightrames` typo, missing `flower_wilted` icon, untranslated achievements). The biggest dead weight is **ours**: ~5.92 GB of unsigned/aligned APK intermediates in `boot-test/build/`.

⚠️ Caveat: dialogue/events live in opaque `definitions/events/paperlilydemo-definitions.lsb` (2.9 MB, no readable strings) and code in the DLL. "Orphan/unreferenced in text" ≠ unused in game — busts/CGs/BGM/rooms load dynamically by name. Only items below marked **confirmed** are safe conclusions.

---

## 1. Lacie Engine.dll — seams that do nothing (confirmed)
764 types, 4,992 methods (4,599 with IL), 53 interfaces. AssemblyRefs only `netstandard, GodotSharp, Karambolo.PO, Newtonsoft.Json` — **no Steamworks/platform SDK**.

| System | Finding |
|---|---|
| Achievements | `NullAchievementManager` is the **only** impl: `Unlock` = pure `ret`, `IsValid` = true. Full chain StoryPlayer→`PAchievement.Unlock()`→no-op. `AchievementDTO` unused, achievements path constant never used. |
| Platform init | `NullPlatformInitializer.Init` = `ret`, only impl. |
| Debug manager | `IDebugManager` declares **0 methods**; `NullDebugManager` only a ctor. |
| Steam | Only `SteamBuild` bool (sole use: screenshot saving) + `SteamAppId` **loaded, never consumed**. No Steam type/ref. |
| itch.io | No URL/type/string. Only dead constants `system.menu.website.itchio` / `system.menu.website` (never used). Live path is generic `website_enabled/link/caption` → `OS.ShellOpen` (2 call sites total). This is the menu entry we removed via `website_enabled=0`. |
| Injector platform variants | `Injector` picks `[Injectable]` impls by `OS.HasFeature(condition)`, but **none of 22 impls sets a condition** — platform/Steam/debug variants were meant to come from an external assembly not in this build. |
| Logger | `BasicLogger` effectively dead (priority −1 vs `ProductionLogger` 0); `ProductionLogger.Warn/Debug/Trace` are no-ops. |
| Editor plugin | `IInspectorPlugin` has **0 implementations**. |

**Conclusion:** achievements/Steam/platform code in the DLL is a plugin seam for other builds (e.g. Steam). In the itch/Linux build — and our APK — it does literally nothing. Not removable safely (types are referenced), but explains dead menu/settings surface.

## 2. Debug / editor code — gated, not stripped (confirmed)
- Debug Room + quickstart: settings `lacie_engine/debug/debug_room`, `debug/quickstart/{enabled,room,point}`; menu entries + quickstart only when `OS.IsDebugBuild()` (12 call sites incl. TitleMenu, QuitMenu, TitleScreen " Debug" suffix, ScreenManager FPS label). **This is exactly why our debug-template APK showed Debug Room, FPS, and " Debug"** — the code was always there, just gated.
- Debug keys (`debug_logger/fps/key/openevent/console/save/load`) bound in `Inputs.Init`, only registered in debug. Cheat handling in `BoxPuzzle/AlphanumericInput/TimingBar._Input` has no in-method check — relies on action never registering in release.
- Editor: 145 `[Tool]` types, 58 `Engine.EditorHint` call sites, `EditorOnlyVisibility` in 108 scenes, `IEditorArea` ×10 impls. All dead weight on Android, harmless.
- `Ch1ForestLockedSite.DebugPrintTensionLevel/Timer` string-registered actions.

## 3. Truly dead / broken in DLL (small)
- **Best dead-method candidate:** `VariableActionCall.ExecuteComparison` (134 B) — private, no caller, no name-string. Of 4,992 methods, 2,445 have no IL reference but almost all are scene/signal/virtual/reflection-reached; only 65 private non-virtual unreferenced, 58 are `[Export]` setters (live), leaving ~7 (4× `PauseChaser` copies in Artist/Mk rooms with no registration found + ExecuteComparison).
- **No-op suspicious:** `Ch1PncWardrobe.CurtainsOpen/CurtainsClose` (public, pure `ret`); setting `Apply` no-ops in `DeadzoneSetting`, `ShowSkipOnDeathSetting`, `TranslationExtraEnabledSetting`. 44 pure-`ret` methods total, rest are intentional virtual/interface defaults.
- **Throws:** `LsbEventProvider.LoadEventFromPath` unconditionally throws `NotImplementedException` ("should not be called from plugin!"); 4 switch-default throws (incl. typo'd `WrongInpupt` async method).
- **42 string constants never used in DLL** (website/achievements paths, `Paths.VoidRoom/GlobalEvents/MinigameSprites`, `.lsf/.pot` extensions, several caption keys).
- **Stub mismatch:** 488 script stubs are all **1-byte placeholders** (real code is DLL-only). 2 stubs have no DLL type at all (`InputProfileSetting.cs`, `LsfParserTutorial.cs` — renamed/removed); 29 DLL types have no stub. Scenes reference 187 unique script paths.
- Zero TODO/FIXME/Hack/Deprecated identifiers. No test types.
- Versioned duplicates (may still be scene-used, cannot call dead): `Chair/ChairV2`, `SimpleAnimatedSprite/V2/V3`, `LegacyFrame/MenuFrame2/3`, `CreditsScreen1/2/3`.

## 4. Project Kat / prologue / future-chapter leftovers
- `Subgame.ProjectKat` = 1 type (`FinalNoteScreen`, deletes `retrysave`), scene-instantiated only. Prologue: no code, only legacy-save check (room starting "Prologue" → obsolete/corrupted) + `ch2_intro_from_demo`/`ch2_maze` strings in CreditsScreen3.
- Assets: `title_logo_projectkat.png`, `kat.png`, prologue save thumbnails, `save/ch2_maze.png`, 3 prologue BGM, `img/cg/prologue/letter.png`, `captions/prologue.csv`, `items/items_prologue.json`.
- `resources/nodes/rooms/Ch4_Home_2F_Bedroom_B.tscn` referenced by nothing (rooms load by name — suspicious, not proof). `Ch2_Cafe` is **used** (instanced by Ch1 cutscene). `Void.tscn` in both packs, likely fallback.
- "Demo" naming (`paper_lily_demo/` 7 scenes, `paperlilydemo-definitions.lsb`) is legacy naming for live title/logo/credits flow — **not unused**.

## 5. Scenes / assets — clean (confirmed)
- Census: core 951 files/4 scenes; ch100 12,675 files, 283 scenes, 133 resources, 2,736 textures, 207 audio. No zero-byte files. **Zero** test/debug/unused/placeholder/backup filenames.
- **Broken refs: 0 non-script** in both packs (5,256 ext_resource refs checked, incl. case). Only missing targets are C# scripts (expected — code outside packs). `.import` integrity 100%.
- Duplicates core↔ch100: 94 common paths, 93 identical (ch100 carries its own shared-UI copy). 28 duplicate sprite pairs within ch100.
- Orphans by text-reference: core 225/227, ch100 824/2,945 (223 MB) — **explained by dynamic loading** (all 435 busts, CG/BGM/SFX from `.lsb`, item icons/character sprites from JSON). **Do not delete.**
- Only plausibly-dead assets: 6 space-named sprites (`floor_paper .png` trailing space, `wall dirt_1..5.png`), `stamp_council.png`, `Ammys Handwriting.ttf` (may load by name).

## 6. Definitions / translations — narrow defects
- All 49 JSON parse; 10 input profiles map all 9 actions. WASD profile lacks letter cancel/menu (Esc only) — likely intentional asymmetry.
- **Broken:** `lacie.json` fall state `Rightrames` typo (no right-direction fall frames); `ch1.aoi_flower` icon `flower_wilted` PNG missing (only missing Ch1 icon); Aoi trio possibly cut content.
- **Dead candidates:** `chara2/3/4.json` (empty name, no sprites/dir, zero references). `chara1` is referenced.
- **Achievements untranslated in all 10 languages** — no `achievements.po`, 21 descriptions English-only everywhere.
- Translation tiers: vi/ja full+context (143 files/8,872 entries — correct Indonesian template); bg/uk/zh_TW/pl full files, no context (7,986); ru/zh_CN/pt_BR/pt_PT **Ch1-only** (114 files, Prologue falls back to English).
- 18 empty `msgstr` total (13 Japanese canvas choices). No duplicates/fuzzy/obsolete.
- **Polish dead duplicate:** `events_Ch1_Forest_Lakeside_2 .po` (space before `.po`, older Poedit copy, even has wrong placeholder) shipped beside the real file; Polish also has 2 manifests. Stray 0-byte `.lock-gen-new` in 5 packs.
- Captions: 265 entries (not 290 lines), 1 harmless cross-file duplicate.

## 7. Our Android overlay/build — biggest dead weight
- **LB/RB clean in v1.7–v1.9** (code+assets gone, build asserts). Residue only in v13–v15 history.
- **Traps on disk:** broken v1.4 Cecil DLL ×2 copies (black-menu build), `gamepad-v15/build_v14.py` (rebuilds broken v1.4), `white-v17/` (wrong theme ID `0x0103000b`=Light, same output path as real v17). `v17/build_v17.py` not rerunnable (`/tmp/galatproj` gone) but v1.7 signed APK is a live input to v1.9.
- v19 overlay dead bits: unused vars, no-op `decor.post(...)`, stale comment. Duplicate Debug+Release DLL copies inside every APK (~1.55 MB, test before removing).
- `assemble.py` superseded v1.0-only footgun. 6 duplicate stub trees; `orig.dex` ×4 identical (11.2 MB excess); empty `v17/dex/`.
- **Sizes:** `boot-test/build/` 9.06 GB — unsigned+aligned intermediates **5.92 GB pure dead**, signed v1.0–v1.9 3.12 GB (keep v1.7/v1.8/v1.9 as build inputs; v1.0/v1.1 never even installed). hello-world toolchain archives 946.7 MB re-downloadable.
- Clearly reclaimable without losing current build path: **~5.95 GB**; ~9 GB if old signed APKs + toolchain archives archived. **None deleted — Aru decision.**

## Recommendations (no action taken)
1. Don't strip game code/assets — dynamic loading makes orphan analysis unsafe; DLL seams are referenced types.
2. Keep gating approach already used (website_enabled=0, IL debug check) rather than deleting debug/itch code.
3. Indonesian template = vi/ja structure; expect achievement text English fallback.
4. Cleanup only our build intermediates/traps, after Aru approval; keep v1.7–v1.9 signed + v19 sources + keystore.
5. Next build items already queued (adjusted GALAT logo, pad balance, version gap, "Bahasa Indonesia - by GALAT143", package `id.galatpro.paperlily`) are separate from dead-code cleanup.
