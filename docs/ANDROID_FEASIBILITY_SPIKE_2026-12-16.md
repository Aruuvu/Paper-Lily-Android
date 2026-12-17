# Paper Lily Chapter 1 — Android Feasibility Spike
Date: 2026-12-16. Research/personal only. **No APK built, no untrusted APK downloaded, nothing distributed.**

## Verdict
**CONDITIONAL GO for a time-boxed technical spike; NO-GO for promising a playable Android port yet.**
Godot 3 Mono *does* support Android C# export (since 3.2, JIT, all ABIs), and crucially the game assembly is recoverable. The blocker is not engine support — it is reconstructing a bootable project + touch input without source, then proving it on-device.

## Local evidence (inspected 2026-12-16)
- v1.1.6 Linux build, Godot **3.5.3.stable.mono**, Lacie Engine 1.5.4. Packs unencrypted: `_core00.pck` 2.7MB, `_ch100.pck` 263MB, 10 translation packs.
- **Assembly recovered:** `translation-id-test/exe_extract/.mono/assemblies/Release/Lacie Engine.dll` (710KB) + GodotSharp.dll, Karambolo.PO, Newtonsoft.Json, full Mono BCL (~30MB). 488 C# script paths exist but as 1-byte stubs — real code is only in the DLL (decompilable via ILSpy/dnSpy/GDRETools `--csharp-assembly`).
- Embedded boot project in exe: `project.binary`, `Initializer.tscn`, splash/icon. External `pack/*.pck` are loaded by Lacie code at runtime (custom packer: recovered project.godot name = "Lacie Packer", no main scene in packs).
- Input: keyboard + built-in gamepad profiles (data-driven JSON). No touch code found; InputManager exists only inside DLL.
- Size ~459MB extracted; 2D pixel art, GLES3-class. Phone-capable in principle; FPS/heat untested.

## Routes

### A. Template-swap / reconstructed Mono export (main route)
Create minimal Godot 3.5.3 Mono project whose export produces an Android APK shell (official mono export templates, target API 33 in 3.5.3), then place: boot project data (project.binary/Initializer), `.mono/assemblies/Release/*` incl. Lacie Engine.dll, and `pack/*.pck` in assets where GodotSharpDirs expects them; or reconstruct project in editor (GDRE recovery + decompiled C#) and export normally.
- Pros: native arm64, real Godot Android runtime, gamepad should work, translation_id.pck drops in.
- Risks: exact assets layout for mono assemblies in 3.5 APK must be reverse-verified from a hello-world export; Lacie boot code may assume desktop paths (`pack/` relative to exe, writable save dir, OS checks, Steam/achievement NullPlatformInitializer); texture format (PC S3TC .stex vs ETC2) may render black/wrong on some GPUs; GLES3 shader compile; JIT Mono startup/RAM; API33 template on newer Android (sideload OK, Play irrelevant).
- Effort: spike 1–3 days to first boot/title attempt; playable+stable unknown, possibly weeks of path/input fixes via DLL patching (Mono.Cecil) or decompile-rebuild.

### B. Decompile-and-rebuild Lacie Engine
ILSpy-decompile Lacie Engine.dll to C#, merge with recovered scenes/resources, fix compile errors, add touch overlay in code, export Android from editor.
- Pros: full control (touch, paths, saves), maintainable.
- Risks: 488 classes, decompiler artifacts, binary resources (.res converted), hundreds of maps; large effort (weeks), legal sensitivity — personal only, never distribute source/assets.
- Effort: high; only if Route A boots but needs code fixes.

### C. Winlator/Wine+Box64 (Windows build on phone)
Run official Windows build inside Winlator (open-source, official GitHub releases only) with on-screen controls/gamepad.
- Pros: no porting, fastest phone-play test, translation pack works as on PC.
- Risks: performance/heat, GLES/OpenGL translation, Mono-in-Wine, setup friction, not a real APK port, device-dependent (Snapdragon/Adreno best).
- Effort: hours to test. Good fallback for Aru personally.

### D. Ask Leef 6010
Devs said no phone version planned; not accepting new fan translations at last devlog. Asking permission/source is cleanest legally but low probability. Personal research use of free itch build remains the basis; **never distribute** any build/assets/translation pack publicly without permission.

### Rejected
- Unofficial "Paper Lily APK" sites (appshub etc.): untrusted, do not download/install.
- Godot 4 migration: devs themselves say maps incompatible; not viable.
- PCK-only with standard (non-mono) template: C# logic won't run.

## Touch / gamepad
- Physical gamepad: likely works under Route A/C (built-in profiles).
- Touch: no native support. Options: (1) Android overlay layer injecting key/joy events (custom shell activity) — medium effort, works without game code; (2) code-level TouchScreenButtons via Route B; (3) Winlator built-in on-screen controls (Route C, free).
- Minimum viable: D-pad + confirm/cancel/run/menu buttons mapped to existing input actions.

## Key risks ranked
1. Boot path/pack loading assumptions (desktop relative paths) — spike must prove title screen.
2. Texture compression format on mobile GPU.
3. Mono JIT + 263MB pack memory/startup on phone.
4. Save/config writable path (user:// mapping).
5. Performance/heat in maps with shaders/rain effects; flashing-light scenes fine.
6. Legal: personal/research only; no distribution, no public translation release without dev permission.

## Recommended spike plan (needs Aru approval before any APK build)
1. Hello-world Godot 3.5.3 Mono Android export; inspect APK assets layout for assemblies/pck. (builds a test APK — approval needed)
2. Assemble Route A candidate with boot data + assemblies + packs; install on Aru's phone only; logcat capture. (approval needed)
3. Success criteria: boots to title, loads _ch100, new game reaches first room, gamepad + save work. Then estimate touch overlay.
4. Parallel fallback: Winlator test with Windows build + Indonesian pack.
Stop/go decision after step 3. Translation work is independent and already proven on PC.
