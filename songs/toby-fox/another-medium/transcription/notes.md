# Transcription notes — Another Medium

## Source

- Songsterr multi-track community transcription by `lookstothestars`.
- 77 bars, 4/4, 134 BPM.
- Regular community transcription, not AI-generated.
- Tracks used: Lead Synth (138 notes), Synth Bass (199), Arp Synth (816).
- Tracks omitted: Synth Voice, Piano, Drums.
- Raw tab data is not redistributed.

## Reduction

- Lead Synth is the melody; Synth Bass is transposed up two octaves; Arp Synth
  supplies the arpeggio texture.
- A greedy string assignment puts each note on a free string within frets 0–15.
- 44 arpeggio notes were omitted where no string was free; no melody or bass
  notes were dropped.
- Result: 1,104 notes, range 51–79, max five voices, max fret 15.
- 77 bars at 134 BPM = 2:18. The official track is 2:27.

## Extraction

- No notes cross bar boundaries; durations are clipped at bar ends.
- No same-string overlaps remain.
- Velocities: melody 90, bass 80, arpeggio 72.

## Parts

| Part | Bars | Time at 134 BPM | Notes |
|---|---:|---:|---:|
| Part 1 | 1–16 | 0:00 | 272 |
| Part 2 | 17–32 | 0:29 | 265 |
| Part 3 | 33–48 | 0:57 | 276 |
| Part 4 | 49–64 | 1:26 | 95 |
| Part 5 | 65–77 | 1:55 | 196 |

The source has no markers. Part labels are structural 16-bar blocks, with a
final 13-bar part.

## Decisions

- **Source:** use the full multi-track transcription rather than a distorted
  guitar cover.
- **Reduction:** combine the lead synth, bass and arp synth onto one guitar.
- **Bass:** transpose up two octaves to fit the game range.
- **High arpeggio notes:** fold down an octave above MIDI 79.
- **Omissions:** 44 arpeggio notes omitted where the same string was needed by
  the melody or bass.
- **Scope:** solo fingerstyle guitar; drums, piano and synth voice omitted.
- **Source quality:** regular community transcription, not AI-generated.

## Cross-check

- The official track is 2:27; the reduction is 2:18.
- The lead and bass lines are preserved in full.
- The range 51–79 is inside the game’s 40–79 range.
- Max polyphony 5; no same-string overlaps.
- 44 of 816 arpeggio notes are omitted due to string collisions.

## Verification

- `make verify`: 77 bars, 1,104 notes, 5 markers, max polyphony 5, 2:18.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 51–79; max fret 15.
