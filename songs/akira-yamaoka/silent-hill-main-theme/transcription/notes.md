# Transcription notes — Silent Hill (Main Theme)

## Source

- **Song:** *Silent Hill (Main Theme)*, composed by Akira Yamaoka for *Silent
  Hill* (Konami, 1999).
- **Melody:** Ultimate Guitar tab by `krachmak3r` (version 4), based on the
  in-game mandolin line.
- **Chords:** Ultimate Guitar two-guitar tab by `steampunkalien`; Em9, D,
  Cadd9, Asus2, B7, Dm/A, F and C.
- **Audio:** official soundtrack version (2:51) and in-game cinematic version.
- The original sound is a sampled mandolin patch, not a live instrument.

## Extraction

- The melody is written on the high E string as repeated eighth notes to
  imitate the mandolin tremolo.
- Chords are arpeggiated on the lower strings; the melody has priority on the
  high E string.
- The 48-bar form cycles the main motifs:
  - theme A over Em9–D–Cadd9–Asus2 (3 cycles, 12 bars);
  - theme B over Em9–D (4 cycles, 16 bars);
  - theme C over Dm/A–F–C–Dm/A (4 cycles, 16 bars);
  - closing theme B over Em9–D (4 bars).
- The highest source notes are kept within the game range by using the high E
  string and reducing any note above MIDI 79 by an octave.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 70 BPM | Notes |
|---|---:|---:|---:|
| Theme | 1–48 | 0:00 | 624 |

## Decisions

- **Tempo:** 70 BPM, following the slow, tremolo-based feel.
- **Key and tuning:** E minor / G major, standard tuning, no capo.
- **Form:** 48 bars, 2:44. The original is 2:51; the reduction omits some of
  the long fades and repeats.
- **Texture:** melody on the high E string, chords on the lower strings. The
  mandolin tremolo is represented by repeated eighths rather than a literal
  tremolo.
- **Scope:** solo guitar; the original percussion, bass, strings and sound
  design are omitted.

## Cross-check

- Official track: 2:51; the arrangement is 164.6 s (2:44) at 70 BPM.
- The melody contour follows the source tab; the chord loop follows the
  Em9–D–Cadd9–Asus2 / Dm/A–F–C harmony.
- Range 40–77; max three simultaneous notes; max fret 15. All notes are inside
  the game’s 40–79 range.

## Verification

- `make build`: 48 bars, 624 notes, 1 marker.
- `make verify`: 48 bars, 624 notes, 1 marker, max polyphony 3, 2:44.
- `make test`: structure, pitch-range, polyphony and generated-file checks.
