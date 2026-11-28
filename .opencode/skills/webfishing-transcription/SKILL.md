---
name: Webfishing Transcription
description: Add or update a Webfishing guitar MIDI transcription. Use for new songs, pattern/arrangement edits, MIDI regeneration, source documentation, or verification.
---

# Webfishing Transcription

From the repo root, read `AGENTS.md`, `docs/transcription-workflow.md` and `docs/midi-conventions.md`. Use `songs/half-moon-run/full-circle/` as the worked example.

## Workflow

1. **Source** — prefer an official tab or sheet music. Record URL, access date and SHA-256 in `sources/README.md`; keep the PDF out of git.
2. **Form** — map intro/verse/chorus/interlude/outro, bar counts and repeats. Cross-check against a full-song reference; do not guess.
3. **Patterns** — encode `[bar, beat, duration, string, fret, velocity]` in `transcription/patterns.yaml`. String 1 = high E, string 6 = low E. If the source uses a capo, add `capo: N` at the top.
4. **Arrangement** — define sections and variants in `arrangement.yaml`; put markers at section starts.
5. **Build** — `make build` (also refreshes `SHA256SUMS`).
6. **Verify** — `make verify` and `make test`; fix every error.
7. **Document** — update the song `README.md`, `song.yaml`, `sources/README.md` and `transcription/notes.md`; state included and omitted parts.
8. **Legal** — no official PDFs or reference-tab data committed; link and credit.

## Done when

- All variants build and verify; tests pass.
- Markers and bar counts match the section map.
- Notes are within 40–79; max polyphony is 6 or less; no same-string overlaps.
- `SHA256SUMS` is current.
- README, `song.yaml` and transcription notes are accurate.
- `git status` contains no PDFs, reference JSON, `.venv`, caches or personal paths.
