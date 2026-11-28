# Transcription notes — Floral Fury

## Sources

- Songsterr full-band tab by `dilesttf`: 142 bars, 151 BPM.
- Tracks used: Wind C melody (227 notes), Elec. Guitar (415 raw), 4 Str. Bass (341 raw), Wind B (Cornet, 49 intro notes).
- MuseScore Final Version: 141-measure reference; its note data was not used.
- Ultimate Guitar Guitar Pro: 3:04 arrangement; shorter than the full track, not used.

## Reduction

- Guitar chords are thinned to at most three notes per onset.
- Melody takes the top Wind C note per onset; intro uses the cornet track.
- Bass is raised +12 semitones; high notes are folded down an octave where needed.
- 354 guitar notes, 333 bass notes, 227 melody notes, 49 intro notes after selection.
- 963 notes after merging duplicates; no notes dropped.
- Range 40–79; max three simultaneous notes; no same-string overlaps.
- 142 bars; intro is 17 bars, followed by eight 16-bar parts and a 13-bar final part.

## Parts

| Part | Bars | Time at 151 BPM | Notes |
|---|---:|---:|---:|
| 1 | 1–17 | 0:00 | 49 |
| 2 | 18–33 | 0:27 | 176 |
| 3 | 34–49 | 0:52 | 65 |
| 4 | 50–65 | 1:18 | 153 |
| 5 | 66–81 | 1:43 | 197 |
| 6 | 82–97 | 2:09 | 65 |
| 7 | 98–113 | 2:34 | 16 |
| 8 | 114–129 | 3:00 | 76 |
| 9 | 130–142 | 3:25 | 166 |

The source tab has no markers; part names are structural.

## Decisions

- **Tempo:** 151 BPM, matching the full 3:45 track.
- **Scope:** melody, guitar and bass; no horns, piano or drums.
- **Intro:** the first 17 bars use the cornet track because the guitar/bass/melody tracks enter at bar 18.
- **Tuning:** the source guitar track is in Eb; sounding pitches are re-fingered on standard tuning.
- **Dynamics:** first beat of each bar accented (velocity 80); other notes 72.
- **Full only:** all 142 bars; no short or loop edition.

## Verification

- `make verify`: 142 bars, 963 notes, 9 markers, max polyphony 3, 3:46.
- `make test`: structure, marker, pitch-range and generated-file checks.
- All notes are within 40–79; no same-string overlaps.
