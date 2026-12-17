# Paper Lily — Double-check audit before/after (183 fixes)

Date: 2026-12-16. No APK built. Current = Indonesian before the audit self-fix; Proposed = after, already in the staged .po files. Alternative for every item = revert to Current — just say the item #.

## How this was reconstructed (read first)
- The audit fix script (`apply_audit_fixes.py`) overwrote the before-text in place, so before-text was reconstructed by reversing its exact rules, selecting changed entries using the audit reports' pre-fix counts/locations (AUDIT_LINGUISTIC.md, AUDIT_TERMINOLOGY.md).
- Verification: re-applying `apply_audit_fixes.py`'s fix function to every reconstructed Current reproduces the staged Proposed exactly, 183/183 entries, and the total matches the reported 183 changed entries.
- Entry references are `file#index`, index 0-based within the file excluding the header (same as the audit reports).
- Context shows the neighbouring entries (EN + staged ID) before/after each line in the same file.

## ✅ Side effects found while reconstructing — ALL FIXED 2026-12-16
Fixed in staged + batch results by `apply_side_effect_fixes.py` (idempotent,
rerun = 0); `apply_audit_fixes.py` hardened (word-boundary berkah regex,
thanks-to “Berkat idemu” protected, capital-D Daftar tugas and Tidak×5 rules)
so re-running it changes 0 entries and cannot re-break these.
1. #39 events_Ch1_Forest_Center.po#36 — “Berkah idemu” → reverted “Berkat idemu, kita berhasil keluar!!”
2. #40 / #45 — “berkaha-kata” / “berkaha jujur” → reverted “berkata-kata” / “berkata jujur”.
3. #145 events_Ch1_Global.po#833 — “Nggaknggaknggaktidaktidak” → “Nggaknggaknggaknggaknggak” (Nggak×5).
4. Not in the 183, now also fixed: events_Ch1_Global.po#1028 “Daftar tugas sebelum kamu... mati?”
   → “Daftar Keinginan sebelum kamu... mati?”; #1047 “Daftar tugasmu? ...Sebelum kamu mati?”
   → “Daftar Keinginanmu? ...Sebelum kamu mati?”
- QA after fix: 8,872 reparsed, missing/empty/placeholder_bad 0, identical 515,
  newline_bad 1 (pre-existing core.po#121). No berkaha / Berkah idemu / daftar
  tugas remnants; 14 legit berkah entries intact. Zip rebuilt (148 entries,
  testzip OK) SHA-256 a9ad7f575fcda2a7e2f3aa75f32cc85886ca9df662887725bb3b84571631987c.
- No APK built.

## Counts by category

- 1. Critical meaning fixes: 12
- 2. Terminology unification: 80
- 3. Register / voice unification: 37
- 4. Calque / naturalness fixes: 41
- 5. System / UI labels: 13

## Parts (phone-readable, 24 items each)
- [PART01.md](PART01.md) — #1–#24
- [PART02.md](PART02.md) — #25–#48
- [PART03.md](PART03.md) — #49–#72
- [PART04.md](PART04.md) — #73–#96
- [PART05.md](PART05.md) — #97–#120
- [PART06.md](PART06.md) — #121–#144
- [PART07.md](PART07.md) — #145–#168
- [PART08.md](PART08.md) — #169–#183
