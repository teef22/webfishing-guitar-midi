# Transcription notes — Winner Takes All

## Source

- Songsterr tab by `Glitchz`: 76 bars, 138 BPM, 4/4.
- **AI-generated**; used as the structured source for guitar and bass.
- Standard tuning; no capo.
- The source guitar enters at bar 6; the bass starts at bar 2.

## Extraction

- Used source bars 6–75: 70 bars. The five-bar intro and one-bar outro are omitted.
- Guitar notes: 721; high notes folded down an octave where needed.
- Bass notes: 360 raw; raised +12; 338 used after merging duplicates and voicing.
- 1,058 notes after merging; one guitar note was dropped for a playable six-string voicing.
- Range 42–79; max four simultaneous notes; max fret 15.
- No same-string overlaps; durations clipped at bar ends.

## Parts

| Part | Bars | Time at 138 BPM | Notes |
|---|---:|---:|---:|
| 1 | 1–16 | 0:00 | 192 |
| 2 | 17–32 | 0:28 | 216 |
| 3 | 33–48 | 0:56 | 271 |
| 4 | 49–64 | 1:23 | 272 |
| 5 | 65–70 | 1:51 | 107 |

The source tab has no markers; part names are structural 16-bar blocks, with Part 5 at six bars.

## Decisions

- **Tempo:** 138 BPM, following the source tab.
- **Scope:** lead guitar and bass only; drums and vocals omitted.
- **Trimming:** the short intro/outro are omitted, so the MIDI starts with the theme.
- **Dynamics:** first beat of each bar accented (velocity 80); other notes 72.
- **Source quality:** the tab is AI-generated; treat the result as a starting point and verify against the original.

## Verification

- `make verify`: 70 bars, 1,058 notes, 5 markers, max polyphony 4, 2:02.
- `make test`: structure, marker, pitch-range and generated-file checks.
- All notes are within 42–79; no same-string overlaps.
