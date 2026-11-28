# Transcription notes — Nyleth

## Source

- Songsterr solo nylon-guitar arrangement by `Amogus`: 55 bars, 4/4.
- Regular user transcription, not AI-generated.
- Standard tuning, no capo; range 40–74; max six notes per beat; max fret 10.
- No markers or repeats; the arrangement is continuous.
- Tab metadata says 120 BPM; onset alignment with the official track gives
  about 85 BPM.
- Raw notes: 367.

## Extraction

- All 367 source notes are used; no notes were dropped, folded or transposed.
- Range 40–74; max six simultaneous notes; max fret 10.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Tempo

- The source tab metadata says 120 BPM, but its note onsets align with the
  official track at about 85 BPM. 85 BPM is used.
- 55 bars at 85 BPM = 2:35. The official track is 2:43.

## Parts

| Part | Bars | Time at 85 BPM | Notes |
|---|---:|---:|---:|
| Part 1 | 1–8 | 0:00 | 53 |
| Part 2 | 9–16 | 0:23 | 42 |
| Part 3 | 17–24 | 0:45 | 51 |
| Part 4 | 25–32 | 1:08 | 63 |
| Part 5 | 33–40 | 1:30 | 53 |
| Part 6 | 41–48 | 1:53 | 67 |
| Outro | 49–55 | 2:16 | 38 |

The source has no markers. Part labels are structural 8-bar blocks, with a
7-bar outro.

## Decisions

- **Tempo:** 85 BPM, corrected from the tab’s 120 BPM metadata after aligning
  the note onsets with the official track.
- **Scope:** solo fingerstyle guitar; the original piano, strings and choir are
  omitted.
- **Form:** continuous 55 bars, no repeats.
- **Source quality:** regular user transcription, not AI-generated.
- **Cross-checks:** the MuseScore piano reduction and Shy Guy Guitar cover were
  used for the form/key and solo-guitar shape, not as note data.

## Cross-check

- The official track is 2:43; the arrangement is 2:35.
- The MuseScore piano score is in B♭ major / G minor; the guitar arrangement
  matches the key.
- The source range 40–74 is inside the game’s 40–79 range.

## Verification

- `make verify`: 55 bars, 367 notes, 7 markers, max polyphony 6, 2:35.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 40–74; no same-string overlaps.
