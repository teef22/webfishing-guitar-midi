# Transcription notes — Fallen Down

## Source

- Songsterr solo nylon-guitar arrangement by `Oleg Kalbenko`: 9 bars, 6/8.
- Regular user transcription, not AI-generated.
- Standard tuning, no capo; 91 notes; range 43–67; max two notes at once;
  max fret 4.
- Tempo: 90 BPM.
- The source repeats the 9-bar theme five times.
- Raw tab data is not redistributed.

## Variants

- **Full** — five passes, 45 bars, 455 notes, 1:30.
- **Short** — three passes, 27 bars, 273 notes, 0:54.
- The original *Undertale* track is 0:58; the short version is the closest
  match. The full version follows the source’s five-repeat structure.

## Extraction

- All 91 notes of the theme are preserved in each pass.
- Range 43–67; max two simultaneous notes; max fret 4.
- No same-string overlaps; durations are clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

### Full

| Part | Bars | Time at 90 BPM | Notes |
|---|---:|---:|---:|
| Theme 1 | 1–9 | 0:00 | 91 |
| Theme 2 | 10–18 | 0:18 | 91 |
| Theme 3 | 19–27 | 0:36 | 91 |
| Theme 4 | 28–36 | 0:54 | 91 |
| Theme 5 | 37–45 | 1:12 | 91 |

### Short

| Part | Bars | Time at 90 BPM | Notes |
|---|---:|---:|---:|
| Theme 1 | 1–9 | 0:00 | 91 |
| Theme 2 | 10–18 | 0:18 | 91 |
| Theme 3 | 19–27 | 0:36 | 91 |

The source has no markers; each pass is marked as a theme.

## Decisions

- **Source:** use the 9-bar fingerstyle loop rather than the longer extended
  arrangements; it is the cleanest match to the original theme.
- **Variants:** provide the source’s five-pass full version and a three-pass
  short version close to the 0:58 original.
- **Tempo/key:** 90 BPM, F# minor, standard tuning, no capo.
- **Scope:** solo fingerstyle guitar; the original piano and instrumentation
  are omitted.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The 9-bar theme has 91 notes and is repeated five times in the source.
- Full: 45 bars, 455 notes, 1:30.
- Short: 27 bars, 273 notes, 0:54.
- The original *Undertale* track is 0:58.
- The range 43–67 is inside the game’s 40–79 range.
- No same-string overlaps or bar-boundary crossings remain.

## Verification

- `make verify`: full (45 bars, 455 notes, 5 markers, 1:30) and short (27 bars,
  273 notes, 3 markers, 0:54).
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- Both variants are within 43–67; max fret 4.
