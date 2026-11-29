# Transcription notes — Weight of the World

## Source

- Songsterr solo steel-guitar arrangement by `Jeffrey Yu`: 32 bars, 4/4.
- Regular user transcription, not AI-generated.
- Standard tuning, no capo; 442 notes; range 40–69; max six notes at once;
  max fret 6.
- Tempo: 75 BPM.
- The source repeats the 32-bar arrangement twice.
- Raw tab data is not redistributed.

## Expansion

- The repeat is expanded into 64 bars.
- 442 notes × 2 = 884 notes.
- 64 bars at 75 BPM = 3:25.
- The official English version is 5:45; this is a condensed solo arrangement.

## Extraction

- All 884 expanded notes are used; no notes were dropped or folded.
- Range 40–69; max six simultaneous notes; max fret 6.
- No same-string overlaps; durations are clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 75 BPM | Notes |
|---|---:|---:|---:|
| Part 1 | 1–8 | 0:00 | 105 |
| Part 2 | 9–16 | 0:26 | 121 |
| Part 3 | 17–24 | 0:51 | 129 |
| Part 4 | 25–32 | 1:17 | 87 |
| Part 5 | 33–40 | 1:42 | 105 |
| Part 6 | 41–48 | 2:08 | 121 |
| Part 7 | 49–56 | 2:34 | 129 |
| Part 8 | 57–64 | 2:59 | 87 |

The source has no markers. Part labels are structural: four 8-bar parts,
repeated for the second pass.

## Decisions

- **Source:** use the non-AI 32-bar arrangement rather than the AI-generated
  classical-guitar solo, which is longer and exceeds the game range.
- **Repeat:** expand the source’s repeat into 64 bars.
- **Tempo/key:** 75 BPM, C major (source arrangement), standard tuning.
- **Scope:** solo fingerstyle guitar; vocals, strings, piano and drums are
  omitted.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The source is 32 bars; expanded to 64 bars.
- 64 bars at 75 BPM = 3:25; the official English version is 5:45.
- The range 40–69 is inside the game’s 40–79 range.
- All 884 expanded notes are preserved.
- No same-string overlaps or bar-boundary crossings remain.

## Verification

- `make verify`: 64 bars, 884 notes, 8 markers, max polyphony 6, 3:25.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 40–69; max fret 6.
