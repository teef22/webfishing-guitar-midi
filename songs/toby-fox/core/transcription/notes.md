# Transcription notes — CORE

## Source

- Songsterr multi-track community transcription by `yabadabadop`.
- 97 bars, 4/4, 141 BPM.
- Regular community transcription, not AI-generated.
- Tracks used: Guitar/lead synth (246 notes), Electric Bass (659), Strings
  (134).
- Tracks omitted: Piano, Synth, Overdriven Guitar, Drums, Contrabass,
  Vibraphone.
- Raw tab data is not redistributed.

## Reduction

- The lead synth is the melody; the bass is transposed up one octave; the
  strings supply accents.
- A greedy string assignment puts each note on a free string within frets 0–15.
- 5 string notes were omitted where no string was free; no lead or bass notes
  were dropped.
- Result: 995 notes, range 42–73, max four voices, max fret 15.
- 97 bars at 141 BPM = 2:45. The official track is 2:51.

## Extraction

- No notes cross bar boundaries; durations are clipped at bar ends.
- No same-string overlaps remain.
- Velocities: melody 90, bass 80, strings 72.

## Parts

| Part | Bars | Time at 141 BPM | Notes |
|---|---:|---:|---:|
| Part 1 | 1–16 | 0:00 | 89 |
| Part 2 | 17–32 | 0:27 | 180 |
| Part 3 | 33–48 | 0:54 | 184 |
| Part 4 | 49–64 | 1:22 | 170 |
| Part 5 | 65–80 | 1:49 | 208 |
| Part 6 | 81–97 | 2:16 | 164 |

The source has no markers. Part labels are structural 16-bar blocks, with a
final 17-bar part.

## Decisions

- **Source:** use the full multi-track transcription rather than the metal
  cover.
- **Reduction:** combine the lead synth, bass and strings onto one guitar.
- **Bass:** transpose up one octave to fit the game range.
- **Omissions:** 5 string notes omitted where the same string was needed by the
  lead or bass.
- **Scope:** solo fingerstyle guitar; overdriven guitar, piano, vibraphone,
  drums and secondary synth layers omitted.
- **Source quality:** regular community transcription, not AI-generated.

## Cross-check

- The official track is 2:51; the reduction is 2:45.
- The lead and bass lines are preserved in full.
- The range 42–73 is inside the game’s 40–79 range.
- Max polyphony 4; no same-string overlaps.
- 5 of 134 string notes are omitted due to string collisions.

## Verification

- `make verify`: 97 bars, 995 notes, 6 markers, max polyphony 4, 2:45.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 42–73; max fret 15.
