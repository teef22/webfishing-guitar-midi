# Transcription notes — Never Forgive Me, Never Forget Me

## Source

- **Song:** *Never Forgive Me, Never Forget Me*, composed by Akira Yamaoka for
  *Silent Hill 3* (Konami, 2003).
- **Chords:** ChordU analysis; Dm, D, F, F#, Gm, about 70 BPM.
- **Sheet reference:** community piano arrangement, 33 measures, 2:19,
  A minor/C major.
- **Audio:** official 2:19 track.
- No free full guitar tab was available, so this is a solo reduction.

## Extraction

- The piece is built on a D-minor arpeggio. The opening is the arpeggio alone;
  the high melody enters in the second half.
- The arpeggio uses the Dm shape on strings 4–1: D3, A3, D4, F4.
- The high melody notes are placed on the high E string: F5, G5, F#5, E5 and
  D#5.
- Chord colours Bb, Gm and A are used at the phrase changes.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 70 BPM | Notes |
|---|---:|---:|---:|
| Full reduction | 1–41 | 0:00 | 256 |

## Decisions

- **Tempo:** 70 BPM, matching the official track and the chord reference.
- **Key and tuning:** D minor, standard tuning, no capo.
- **Form:** 41 bars, 2:20. The piano score’s 33 measures are expanded to match
  the recording’s timing and repeats.
- **Texture:** a continuous Dm arpeggio with a sparse high melody. The original
  piano’s sustain and reverb are not reproduced.
- **Scope:** solo guitar; the original piano, strings and production are
  reduced to one part.

## Cross-check

- Official track: 2:19; the arrangement is 140.6 s (2:20) at 70 BPM.
- Range 43–79; max three simultaneous notes; max fret 15. All notes are inside
  the game’s 40–79 range.
- The high melody matches the register of the source piano line; the lower
  arpeggio follows the Dm harmony.

## Verification

- `make build`: 41 bars, 256 notes, 1 marker.
- `make verify`: 41 bars, 256 notes, 1 marker, max polyphony 3, 2:20.
- `make test`: structure, pitch-range, polyphony and generated-file checks.
