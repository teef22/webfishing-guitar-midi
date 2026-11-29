# Transcription notes — Tears in Heaven

## Source

- Songsterr solo steel-guitar arrangement by `Nick Bondarenko` / Redtabber:
  92 bars, 4/4.
- Regular user transcription, not AI-generated.
- Standard tuning, no capo; 1,261 notes; range 40–71; max four notes at once;
  max fret 7.
- Tempo: 80 BPM.
- No markers or repeats; the arrangement is continuous.
- Raw tab data is not redistributed.

## Extraction

- The source’s empty final bar is trimmed, leaving 91 bars.
- One note crossing bar 7 is clipped to the bar line.
- All 1,261 notes are preserved.
- Range 40–71; max four simultaneous notes; max fret 7.
- No same-string overlaps.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 80 BPM | Notes |
|---|---:|---:|---:|
| Part 1 | 1–8 | 0:00 | 112 |
| Part 2 | 9–16 | 0:24 | 127 |
| Part 3 | 17–24 | 0:48 | 118 |
| Part 4 | 25–32 | 1:12 | 106 |
| Part 5 | 33–40 | 1:36 | 113 |
| Part 6 | 41–48 | 2:00 | 109 |
| Part 7 | 49–56 | 2:24 | 107 |
| Part 8 | 57–64 | 2:48 | 102 |
| Part 9 | 65–72 | 3:12 | 122 |
| Part 10 | 73–80 | 3:36 | 106 |
| Part 11 | 81–88 | 4:00 | 108 |
| Part 12 | 89–91 | 4:24 | 31 |

The source has no markers. Part labels are structural 8-bar blocks, with a
final 3-bar part.

## Decisions

- **Source:** use the 92-bar steel-guitar arrangement rather than the shorter
  67-bar classical alternate.
- **Form:** trim the empty final bar, leaving 91 bars.
- **Bar crossing:** clip the one note that crosses bar 7.
- **Tempo/key:** 80 BPM, A major, standard tuning, no capo.
- **Scope:** solo fingerstyle guitar; vocals, bass, drums and the second guitar
  are omitted.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 4:36; the arrangement is 4:33.
- The 91-bar arrangement at 80 BPM = 4:33.
- The range 40–71 is inside the game’s 40–79 range.
- All 1,261 source notes are preserved.
- No same-string overlaps or bar-boundary crossings remain.

## Verification

- `make verify`: 91 bars, 1,261 notes, 12 markers, max polyphony 4, 4:33.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 40–71; max fret 7.
