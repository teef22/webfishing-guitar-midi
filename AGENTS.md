# Project instructions

Webfishing guitar MIDI transcriptions: one acoustic-guitar track per song, sourced from official tabs, with full/short/loop variants and section markers.

## Commands

- `make setup` — create `.venv` and install dev dependencies.
- `make build` — regenerate `songs/*/*/midi/*.mid` and refresh `SHA256SUMS`.
- `make verify` — check format, tempo, markers, notes, range, polyphony and size.
- `make test` — run pytest.

## Rules

- Edit `transcription/patterns.yaml` and `arrangement.yaml`; never hand-edit `.mid` files.
- Keep notes in MIDI 40–79; one guitar track; one note per string; max six voices.
- Do not invent repeats; cross-check the full-song reference and document decisions in `transcription/notes.md`.
- Never commit official PDFs, reference-tab data, `.venv`, caches or personal paths.
- Link and credit sources; update the song `README.md` and `song.yaml` when data changes.
- Run build/verify/test before committing. Use conventional commits and show the proposed message and files first.
- For a new song, read `docs/transcription-workflow.md` and load the `webfishing-transcription` skill.
