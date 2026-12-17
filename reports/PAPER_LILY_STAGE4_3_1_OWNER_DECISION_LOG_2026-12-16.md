# Paper Lily — Stage 4.3.1 Owner Decision Log

**Date:** 2026-12-16
**Project:** Paper Lily
**Stage:** 4.3.1 — Universal Principles vs. Project-Specific Configuration Separation
**Status:** ACCEPTED — architectural recommendations approved; no implementation authorized

## Approved Decisions

### 1. Universal Principles
U1–U10 are approved as **universal principle candidates**. They are reusable candidates, not universally validated rules. Further validation across additional projects is required before any claim of universal validation.

### 2. E/P Intensity Framework
The E/P framework is approved as an **optional universal framework**. The conceptual separation between emotional intensity and profanity intensity may be reused.

- E0–E3 and P0–P3 are not mandatory.
- Tier counts may differ between projects.
- Definitions and linguistic anchors must be calibrated independently for each project.
- Paper Lily-specific Indonesian profanity mappings must never become universal defaults.

### 3. Module Integration Boundaries
The proposed architectural boundaries for Modules A–D are approved. Only properly de-localized universal principles may be considered for Modules A–D. Module E remains unchanged.

This approval does **not** authorize modifications to any module.

### 4. Project-Specific Configuration
Paper Lily character profiles, profanity calibration, terminology, examples, and regression data remain isolated within the Paper Lily configuration.

Future projects must establish their own configurations using their own source material and evidence. Paper Lily is the first implementation of a configurable system, not the universal standard for all projects.

### 5. Implementation Status
**No implementation is authorized by this decision.**

## Architectural Constraints

- Universal principles are reusable reasoning or QA principles, not universal wording prescriptions.
- Paper Lily-specific evidence and settings remain isolated within Paper Lily.
- Future projects must establish their own configuration from their own source material.
- Recommendations to integrate principles into Modules A–D do not authorize implementation.
- A universal principle must not carry Paper Lily character names, dialogue examples, terminology, or calibration values into the Master Translation System.
- A Paper Lily configuration change must not alter other projects unless an explicitly approved universal-system change is separately made.
- When a principle cannot be separated cleanly from a language- or project-specific assumption, it stays project-specific until further evidence supports generalization.

## Universal vs. Project-Specific Boundaries

**Universal candidates (U1–U10):** E/P intensity separation; no unsupported profanity addition; no erasure of meaningful profanity; contextual (not one-to-one) equivalence; attribution-confidence gating; observed ranges not absolute ceilings; function-first wording selection; flag-don't-guess; positive-control/frequency/regression QA logic; voice-consistency verification procedure.

**Paper Lily-only:** all character profiles and observed profanity ranges; sialan/brengsek/bajingan band assignments; FUCK→SIALAN convention; kau-shift behaviour; dialogue examples, positive controls, and regression samples; terminology; corpus-derived observations.

**Mixed (de-localize before any reuse):** E0–E3/P0–P3 scale shape, QA checklist structure, severity logic, integration points, regression design.

**Boundary rule:** if it contains a character name, a target-language word mapping, a corpus count, or a scene reference, it is project configuration — not a universal principle.

## Unresolved Matters

- ⏳ Validation of U1–U10 across additional projects (required before universal claims).
- ⏳ Any actual integration of de-localized principles into Modules A–D (separate review and explicit authorization required).
- ⏳ Paper Lily implementation: targeted profanity/idiom sweep scope and timing, FUCK-tier peak convention in practice, handling of uncertain-attribution lines in a sweep, and regression-test timing as an acceptance gate.
- ⏳ Level 5 freeze on Modules A–E remains in effect until the owner lifts it.

## Explicit Implementation Restrictions

Do not modify:
- Master Prompt
- Modules A–E (and do not create Module F)
- Paper Lily configuration
- Translation files

Do not perform translation sweeps or regression tests.

## Current Project Status

- Paper Lily Indonesian translation: complete and staged (8,872/8,872 entries), double-checked; no v2.6 APK built yet (pending owner approval; would combine translation + GALAT logo 124% + credit restore).
- Translation evaluation: Stage 1 baseline 8.04/10; Stage 2 idiomatic stress test 7.70/10 (hard samples); Stage 3 diagnosis — targeted system clarification required; Stage 4 improvement design approved in principle; Stage 4.1–4.3 profanity calibration framework established (character-differentiated, Option 3); Stage 4.3.1 separation accepted with the decisions above.
- Waiting for separate owner authorization before any implementation stage.
