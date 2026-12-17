# Paper Lily folder rename — 2026-12-17

Owner request: change `boot-test/...` to `project3/build/...`.

- Old: `~/workspace/game-porting/paper-lily/boot-test/` (2,745 files, 6,400,575,966 bytes)
- New: `~/workspace/game-porting/paper-lily/project3/build/` (same contents, moved atomically on same filesystem)
- APKs are therefore at `project3/build/build/*.apk` (the old inner `build/` subfolder was preserved unchanged).
- Compatibility/rollback symlink kept: `boot-test -> project3/build`, so old links and historical report paths still resolve. Remove it only when no longer wanted.
- References updated: 24 text files (build/stage scripts, staging notes, `translation-full-id/wire_qa.py`, `LANG_CONVENTIONS.md`) — `boot-test` → `project3/build`. Historical reports were left as written; their old paths resolve via the symlink.
- Hash verification: 1,706 binary/staged files (APK/STEX/RES/PNG/JSON/PO) hashed before and after — all match. Manifest: `RENAME_HASH_MANIFEST.sha256` in this folder.
  - PaperLily-1.1.6-v27.apk SHA-256 `cf7b5686c96e5a4a2065e68738e790b594a91e57d4f90b7b34ee733c48b96bb3`
  - PaperLily-v2.6.apk SHA-256 `3c9fd0f9ca81290c303b456034606a3f3f9c74f297f4c2c15a06bc248ba90c9b`
- Updated scripts compile-checked (py_compile OK). No APK rebuilt, nothing installed, installed game/saves unaffected.

Rollback: remove the `boot-test` symlink, then `mv project3/build boot-test` (and optionally revert the 24 reference edits).

## Flatten addendum — 2026-12-17 (double-build fix)

Owner request: APK path should be `project3/build/PaperLily-1.1.6-v28.apk`, not `project3/build/build/...`.

- All `*.apk` and `*.apk.idsig` files moved from `project3/build/build/` up to `project3/build/` (same filesystem, atomic renames).
- Compatibility: per-file symlinks remain at the old `project3/build/build/<name>.apk` paths pointing to `../<name>.apk`, so old links/scripts still resolve to the same inode. (A directory symlink `build -> .` was deliberately avoided to prevent recursive traversal.)
- Non-APK build assets (keystore, AndroidManifest.xml, resources.arsc) remain in the inner `build/` folder.
- Script/note APK references updated to `project3/build/*.apk`; manifest/arsc references unchanged.
- Hash verification: every moved file SHA-256 verified identical before/after; manifest `APK_FLATTEN_MANIFEST.sha256` in this folder.
- Rollback: remove the compat symlinks in `project3/build/build/`, then move `project3/build/*.apk*` back into `project3/build/build/`.
