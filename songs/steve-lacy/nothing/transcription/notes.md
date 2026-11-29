# Transcription notes — nothing

## Source

- Songsterr two-track community transcription by `67`: 74 bars, 3/4.
- Regular user transcription, not AI-generated.
- Acoustic Guitar (steel): 577 notes, range 43–64, max two voices.
- Vocal track: 166 notes, range 47–69.
- Tempo: 94 BPM.
- No markers or repeats; the arrangement is continuous.
- Raw tab data is not redistributed.

## Solo reduction

- The vocal melody is added to the acoustic-guitar track.
- 70 guitar notes were removed where they overlapped a melody note on the same
  string.
- All 166 vocal notes are preserved; 507 guitar notes remain.
- Result: 673 notes, range 43–69, max three voices, max fret 8.
- 74 bars in 3/4 at 94 BPM = 2:22. The official track is 2:30.

## Extraction

- No notes cross bar boundaries; durations are clipped at bar ends.
- No same-string overlaps remain.
- Velocities: melody 96; guitar 80 on the first beat of each bar, 72 elsewhere.

## Parts

| Part | Bars | Time at 94 BPM | Notes |
|---|---:|---:|---:|
| Part 1 | 1–8 | 0:00 | 64 |
| Part 2 | 9–16 | 0:15 | 72 |
| Part 3 | 17–24 | 0:31 | 71 |
| Part 4 | 25–32 | 0:46 | 88 |
| Part 5 | 33–40 | 1:01 | 86 |
| Part 6 | 41–48 | 1:17 | 76 |
| Part 7 | 49–56 | 1:32 | 73 |
| Part 8 | 57–64 | 1:47 | 72 |
| Part 9 | 65–72 | 2:03 | 69 |
| Part 10 | 73–74 | 2:18 | 2 |

The source has no markers. Part labels are structural 8-bar blocks, with a
final 2-bar part.

## Decisions

- **Source:** use the two-track guitar/vocal transcription rather than a
  single-line melody tab.
- **Reduction:** combine the acoustic guitar and vocal melody; keep the melody
  when the two compete for a string.
- **Omissions:** 70 guitar notes removed on same-string collisions; all vocal
  notes kept.
- **Tempo/key:** 94 BPM, A major, standard tuning.
- **Scope:** solo fingerstyle guitar; separate vocals, bass, drums and
  production are omitted.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 2:30; the arrangement is 2:22.
- The 166-note vocal melody is preserved in full.
- The range 43–69 is inside the game’s 40–79 range.
- Max polyphony 3; no same-string overlaps.
- 70 of 577 guitar notes are removed due to same-string collisions.

## Verification

- `make verify`: 74 bars, 673 notes, 10 markers, max polyphony 3, 2:22.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 43–69; max fret 8.
