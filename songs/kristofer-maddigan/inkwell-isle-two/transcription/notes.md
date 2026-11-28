# Transcription notes — Inkwell Isle Two

## Source

- Songsterr acoustic-guitar tab by `Glitchz`: 152 bars, 160 BPM.
- Songsterr metadata indicates AI-assisted creation; used as the structured source.
- Standard tuning, no capo.
- The first bar is a 6/8 pickup; the rest is 4/4.

## Extraction

- The complete guitar track is used: 601 notes.
- Range 40–79; max five simultaneous notes; max fret 15.
- No octave folding was needed.
- Duplicate same-pitch/same-time notes were removed; durations were clipped at bar ends.
- The 6/8 pickup is represented as a 4/4 bar with a one-beat rest.

## Parts

| Part | Bars | Time at 160 BPM | Notes |
|---|---:|---:|---:|
| 1 | 1–16 | 0:00 | 69 |
| 2 | 17–32 | 0:24 | 68 |
| 3 | 33–48 | 0:48 | 65 |
| 4 | 49–64 | 1:12 | 58 |
| 5 | 65–80 | 1:36 | 65 |
| 6 | 81–96 | 2:00 | 66 |
| 7 | 97–112 | 2:24 | 60 |
| 8 | 113–128 | 2:48 | 57 |
| 9 | 129–144 | 3:12 | 67 |
| 10 | 145–152 | 3:36 | 26 |

The source tab has no markers; part names are structural 16-bar blocks, with Part 10 at eight bars.

## Decisions

- **Tempo:** 160 BPM, following the source tab.
- **Scope:** acoustic guitar only; bass and drums omitted.
- **Pickup:** the 6/8 first bar is padded to 4/4 with a one-beat rest.
- **Dynamics:** first beat of each bar accented (velocity 80); other notes 72.
- **Full only:** all 152 bars; no short or loop edition.
- **Source quality:** AI-assisted metadata; treat the result as a starting point and verify against the original.

## Verification

- `make verify`: 152 bars, 601 notes, 10 markers, max polyphony 5, 3:48.
- `make test`: structure, marker, pitch-range and generated-file checks.
- All notes are within 40–79; no same-string overlaps.
