# Transcription notes — Hollow Knight Main Theme

## Source

- Songsterr solo fingerstyle arrangement by `Lukasz Kapuscinski`: 27 bars,
  3/4, 55 BPM.
- Regular user transcription, not AI-generated.
- Capo 3; written range 41–74, sounding range 44–77.
- Max five notes per beat; max fret 10.
- No markers or repeats; the arrangement is continuous.
- Raw notes: 291.

## Extraction

- All 291 source notes are used; no notes were dropped, folded or transposed.
- Range 44–77 sounding; max five simultaneous notes; max fret 10.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 55 BPM | Notes |
|---|---:|---:|---:|
| Theme 1 | 1–8 | 0:00 | 51 |
| Theme 2 | 9–16 | 0:26 | 65 |
| Arpeggio | 17–24 | 0:52 | 160 |
| Outro | 25–27 | 1:19 | 15 |

The source has no markers. Part labels follow the arrangement’s 8-bar phrases
and 3-bar outro.

## Decisions

- **Tempo:** 55 BPM, following the source.
- **Meter:** 3/4, matching the waltz feel of the theme. The popular 4/4
  arrangement was not used.
- **Capo:** source capo 3; the MIDI stores sounding pitches.
- **Scope:** solo fingerstyle guitar; the original piano/strings are omitted.
- **Form:** continuous 27 bars, no repeats.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 1:36; the arrangement is 1:28 at 55 BPM.
- A simpler 3/4 version has the same 27-bar form but fewer harmony notes; it
  confirms the structure and melody.
- The source range 44–77 is inside the game’s 40–79 range.

## Verification

- `make verify`: 27 bars, 291 notes, 4 markers, max polyphony 5, 1:28.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 44–77; no same-string overlaps.
