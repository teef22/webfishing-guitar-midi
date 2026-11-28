# Transcription notes — Bone Bottom

## Source

- Songsterr solo steel-guitar arrangement credited to Harley Guio: 41 bars,
  4/4, 60 BPM.
- Regular user transcription, not AI-generated.
- Capo 3; written range 40–67, sounding range 43–70.
- Max three notes per beat; max fret 5.
- No markers or repeats; the arrangement is continuous.
- Raw notes: 324.

## Extraction

- All 324 source notes are used; no notes were dropped, folded or transposed.
- Range 43–70; max three simultaneous notes; max fret 5.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 60 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–4 | 0:00 | 16 |
| Theme 1 | 5–12 | 0:16 | 53 |
| Theme 2 | 13–20 | 0:48 | 52 |
| Bridge | 21–28 | 1:20 | 88 |
| Theme 3 | 29–36 | 1:52 | 83 |
| Ending | 37–41 | 2:24 | 32 |

The source has no markers. Part labels are structural: a 4-bar intro, three
8-bar theme/bridge blocks and a 5-bar ending.

## Decisions

- **Tempo:** 60 BPM, following the source.
- **Meter:** 4/4 throughout.
- **Capo:** source capo 3; the MIDI stores sounding pitches.
- **Scope:** solo fingerstyle guitar; the original choir and orchestra are
  omitted.
- **Form:** continuous 41 bars, no repeats.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 3:04; the arrangement is 2:44 at 60 BPM.
- The alternate sample version is a shorter 34-bar, no-capo arrangement.
- The source range 43–70 is inside the game’s 40–79 range.

## Verification

- `make verify`: 41 bars, 324 notes, 6 markers, max polyphony 3, 2:44.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 43–70; no same-string overlaps.
