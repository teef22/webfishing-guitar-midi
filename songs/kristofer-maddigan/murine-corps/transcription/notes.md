# Transcription notes — Murine Corps

## Source

- Songsterr guitar tab by `Glitchz`: 148 bars, 142 BPM, 4/4.
- **AI-generated** tab; used as the structured source for the guitar track.
- MuseScore jazz-band and piano scores were used only as references; no note data was copied from them.

## Extraction

- The songsterr guitar track is complete across all 148 bars.
- 2,382 notes; standard tuning; no capo.
- Range 40–75; max six simultaneous notes; max fret 13.
- Duplicate same-pitch/same-time notes were removed; durations were clipped at bar ends.
- No pitch or string/fret changes were needed to fit the game range.

## Parts

| Part | Bars | Time at 142 BPM | Notes |
|---|---:|---:|---:|
| 1 | 1–16 | 0:00 | 246 |
| 2 | 17–32 | 0:27 | 267 |
| 3 | 33–48 | 0:54 | 308 |
| 4 | 49–64 | 1:21 | 208 |
| 5 | 65–80 | 1:48 | 415 |
| 6 | 81–96 | 2:15 | 168 |
| 7 | 97–112 | 2:42 | 219 |
| 8 | 113–128 | 3:09 | 200 |
| 9 | 129–144 | 3:36 | 328 |
| 10 | 145–148 | 4:03 | 23 |

The source tab has no markers; part names are structural 16-bar blocks, with Part 10 at four bars.

## Decisions

- **Tempo:** 142 BPM, following the source tab.
- **Scope:** guitar track only; no bass, horns, piano or drums.
- **Full only:** all 148 bars; no short or loop edition.
- **Dynamics:** first beat of each bar accented (velocity 80); other notes 72.
- **Source quality:** the tab is AI-generated, so treat the result as a starting point and verify against the original track.

## Verification

- `make verify`: 148 bars, 2,382 notes, 10 markers, max polyphony 6, 4:10.
- `make test`: structure, marker, pitch-range and generated-file checks.
- All notes are within 40–75; no same-string overlaps.
