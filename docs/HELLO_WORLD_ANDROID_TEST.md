# Hello-World Godot 3.5.3 Mono Android Test Build
Date: 2026-12-16. Personal test only. **This is NOT a Paper Lily APK** — no Paper Lily code/assets inside. Approved by Aru as spike step 1.

## Result: SUCCESS ✅
Minimal C# hello-world exported to a signed, installable arm64 APK using official Godot 3.5.3 Mono editor + official mono export templates.

- APK: `hello-world-android/build/HelloWorldAndroid.apk`
- Size: 22,338,393 bytes (21.3 MiB), 128 files
- SHA-256: `e036f256386e25938d6a499a16a5054f8ace4eb7e7a5d34acf2c0f934654676b`
- Package: `com.kiki.helloworldandroid`, versionCode 1, versionName 1.0
- minSdk 19, targetSdk 33, compileSdk 33 (Godot 3.5.3 template defaults)
- ABI: arm64-v8a only
- Signature: debug keystore (CN=Android Debug), apksigner verify **Verifies** (v1+v2+v3), zipalign check **successful**
- App shows a Label: "Hello World! / Godot 3.5.3 Mono Android test / Android" (text set from C# `_Ready()`, so a correct display proves Mono C# actually runs)

## Install instructions (Aru's phone)
1. Copy `HelloWorldAndroid.apk` to the phone (the `.idsig` sidecar file is NOT needed).
2. Tap it, allow "install unknown apps" for your file manager/browser if prompted.
3. Open **HelloWorldAndroid**. Expected: landscape screen with the hello-world text above.
4. If it crashes/blank, tell Kiki exactly what happens (crash on tap / black screen / text missing) — that distinguishes Mono boot vs rendering issues.
5. Uninstall anytime; it stores nothing.

## Toolchain used (all official sources)
- Godot editor: `Godot_v3.5.3-stable_mono_x11_64.zip` from github.com/godotengine/godot release 3.5.3-stable, SHA-256 `7ef4cf25895efec516137b0f9f2d218d589e64f0208b611202b00c0aada7b04d`; `--version` = `3.5.3.stable.mono.official.6c814135b`
- Export templates: `Godot_v3.5.3-stable_mono_export_templates.tpz`, same official release, SHA-256 `5984f7452187a00b3f606c7790d7470784663442a0ba9f73b0a9a2c84ef4d541`, installed to `~/.local/share/godot/templates/3.5.3.stable.mono/`
- JDK: Temurin 17 already in workspace (`~/workspace/jdk-17`) — worked for keytool/apksigner/zipalign despite Godot 3 docs recommending JDK 11
- Android SDK: existing build-tools 34.0.0 (apksigner/zipalign/aapt2) + platform-tools downloaded from dl.google.com (adb 37.0.3). Note: `sdkmanager` itself fails in this VM (Java chokes on the authenticated proxy URL), so components were fetched as official zips via curl instead.
- C# build: VM has no Mono/MSBuild and `apt-get update` hangs through the proxy, so .NET SDK 8.0.404 (official Microsoft tarball, SHA-256 `5bf340ba6acb314c703c2492a3a6e1530d7cdbfd3b5bf86788ee8b4afefd3573`) was used. Godot 3.5 Linux editor only offers the "MSBuild (Mono)" build tool and looks for an `msbuild` binary, so a 3-line adapter at `hello-world-android/tools/bin/msbuild` forwards to the real MSBuild engine in the .NET SDK (`dotnet msbuild`). The csproj is old-style (Godot 3.5 format, net472) + `Microsoft.NETFramework.ReferenceAssemblies` NuGet package for reference assemblies + an explicit netstandard facade reference (needed because GodotSharp targets netstandard2.0).
- Editor run under Xvfb (no display in VM); audio falls back to dummy driver, harmless.

## Verified APK layout (the point of the spike)
Godot 3.5 Mono Android does **not** use a `.pck` inside the APK. Project files are loose under `assets/`:
- `assets/project.binary` — compiled project settings (boot config)
- `assets/Main.tscn`, `assets/default_env.tres`, `assets/icon.png`, `assets/.import/...stex`
- `assets/Main.cs` — 1-byte stub (script source stripped; real code is in the assembly)
- `assets/_cl_` — command-line args (`--xr_mode_regular`, `--use_immersive`)
- `assets/.mono/metadata/scripts_metadata.debug`
- **`assets/.mono/assemblies/Debug/`** — 30 DLLs: game assembly `HelloWorldAndroid.dll` + pdb, `GodotSharp.dll`, `Mono.Android.dll`, `mscorlib.dll`, `netstandard.dll`, and the BCL subset Godot ships (System, System.Core, System.Xml, System.Data, I18N*, etc.). Debug export uses the `Debug` folder; a release export would use `Release`.
- `lib/arm64-v8a/` — `libgodot_android.so` (32 MB) + Mono runtime: `libmonosgen-2.0.so`, `libmono-native.so`, `libmono-btls-shared.so`, `libmono-ee-interp.so`, `libMonoPosixHelper.so`, `libMonoSupportW.so`, profilers, `libc++_shared.so`
- Standard Android parts: `classes.dex`, `AndroidManifest.xml`, `res/`, `resources.arsc`, kotlin builtins

## Implications for Paper Lily Route A
- Assembly placement is now known exactly: Lacie Engine.dll + dependencies would go in `assets/.mono/assemblies/Release/` alongside GodotSharp/BCL from the template.
- Boot project files (`project.binary`, Initializer scene) go loose in `assets/`; external `pack/*.pck` would presumably go in `assets/pack/` — but whether Lacie's runtime pack-loading code resolves that path on Android is still unproven (desktop-relative path risk remains the #1 unknown).
- Template targetSdk 33 / minSdk 19: sideloads fine on current Android; irrelevant for personal use.
- C# build pipeline in this VM is proven end-to-end (compile → export → sign → verify), including the msbuild adapter workaround.

## Not yet proven
- On-device run (needs Aru to install — see instructions above).
- Release (ExportRelease) export — same pipeline, not run to save time; debug APK is enough for the phone test.
- Anything Paper Lily-specific: pack loading, textures, touch, saves, performance.

## Files
- Project: `hello-world-android/project/` (project.godot, Main.cs, Main.tscn, csproj/sln, export_presets.cfg)
- APK + debug keystore: `hello-world-android/build/`
- Tools: `hello-world-android/tools/` (Godot editor, templates tpz, .NET SDK, android-sdk, msbuild adapter) — ~1.5 GB, deletable after the spike; templates also installed in `~/.local/share/godot/templates/`
