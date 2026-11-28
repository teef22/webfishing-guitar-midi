# Transcription notes — City of Tears

## Source

- Songsterr solo nylon-guitar arrangement: 133 bars, 3/4.
- **AI-generated** by the Songsterr AI tool; verify against the original.
- Tempo 165 BPM, slowing to 90 BPM at bar 101.
- Written range 43–77; max six notes per beat; max fret 15.
- No markers or repeats; the arrangement is continuous.
- Raw notes: 938.

## Extraction

- All 938 source notes are used; no notes were dropped, folded or transposed.
- Range 43–77; max six simultaneous notes; max fret 15.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Tempo and meter

- 3/4 throughout.
- Tempo 165 BPM for bars 1–100, then 90 BPM from bar 101.
- The tempo change is stored as a bar-boundary MIDI tempo event.
- Resulting duration: 2:55. The official track is 2:58.

## Parts

| Part | Bars | Time | Notes |
|---|---:|---:|---:|
| Part 1 | 1–16 | 0:00 | 101 |
| Part 2 | 17–32 | 0:17 | 105 |
| Part 3 | 33–48 | 0:35 | 104 |
| Part 4 | 49–64 | 0:52 | 117 |
| Part 5 | 65–80 | 1:10 | 121 |
| Part 6 | 81–100 | 1:27 | 140 |
| Slow | 101–108 | 1:49 | 35 |
| Finale | 109–128 | 2:05 | 167 |
| Outro | 129–133 | 2:45 | 48 |

The source has no markers. Part labels are structural 16-bar blocks, with the
last main block at 20 bars and a short Slow/Finale/Outro.

## Decisions

- **Tempo:** preserve the source’s 165→90 BPM change at bar 101.
- **Meter:** 3/4 throughout.
- **Scope:** solo fingerstyle guitar; original piano, strings, choir and vocals
  omitted.
- **Form:** continuous 133 bars, no repeats.
- **Source quality:** AI-generated. It is the only complete solo-guitar
  arrangement available; verify against the recording.

## Cross-check

- The official track is 2:58; the arrangement is 2:55.
- The melody-only alternate confirms the main theme but is too sparse.
- The 12/8 alternate is dense and contains same-string overlaps.
- The source range 43–77 is inside the game’s 40–79 range.

## Verification

- `make verify`: 133 bars, 938 notes, 9 markers, max polyphony 6, 2:55.
- `make test`: structure, marker, pitch-range, tempo-change and generated-file checks.
- All notes are within 43–77; no same-string overlaps.
