# Transcription notes — Choral Chambers

## Source

- Songsterr solo nylon-guitar arrangement by `nemyr42`: 84 bars, 3/4, 115 BPM.
- Regular user transcription, not AI-generated.
- Capo 3; written range 40–77, sounding range 43–80.
- Max five notes per beat; max fret 13.
- No markers or repeats; the arrangement is continuous.
- Raw notes: 522.

## Extraction

- Five source notes at pitch 80 are folded down an octave to 68, staying inside
  the game range. All 522 notes are preserved.
- Range 43–79; max five simultaneous notes; max fret 13.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 115 BPM | Notes |
|---|---:|---:|---:|
| Part 1 | 1–16 | 0:00 | 115 |
| Part 2 | 17–32 | 0:25 | 110 |
| Part 3 | 33–48 | 0:50 | 89 |
| Part 4 | 49–64 | 1:15 | 106 |
| Part 5 | 65–80 | 1:40 | 83 |
| Outro | 81–84 | 2:05 | 19 |

The source has no markers. Part labels are structural 16-bar blocks, with a
4-bar outro.

## Decisions

- **Tempo:** 115 BPM, following the source.
- **Meter:** 3/4 throughout.
- **Capo:** source capo 3; the MIDI stores sounding pitches.
- **High notes:** the five notes at pitch 80 are folded down an octave.
- **Scope:** solo fingerstyle guitar; the original choir and orchestra are
  omitted.
- **Form:** continuous 84 bars, no repeats.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 2:43; the arrangement is 2:11 at 115 BPM.
- The shorter 46-bar version covers the same opening material and adds a
  ritardando ending; the 4/4 fingerstyle version is a different arrangement.
- The source range 43–79 is inside the game’s 40–79 range.

## Verification

- `make verify`: 84 bars, 522 notes, 6 markers, max polyphony 5, 2:11.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 43–79; no same-string overlaps.
