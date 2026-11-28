# Transcription notes — Carnival Kerfuffle

## Sources

- Songsterr full-band tab: lead guitar (1,016 notes) and bass (795 notes), 208 bars, 210 BPM.
- MuseScore Guitar (Solo) arrangement: the inspiration for the transcription; its note data was not used.
- Official chart sample: used for tempo (Fast Swing h=105 = 210 BPM) and context only.

## Reduction

- Lead guitar melody plus bass line, combined into one guitar part.
- Bass notes raised +12 semitones; high lead notes folded down an octave where needed.
- A small number of notes were re-voiced to fit the six-string, 15-fret limit.
- 1,719 notes after merging duplicates; no notes dropped.
- Range 40–79; max four simultaneous notes; no same-string overlaps.
- 208 bars, 13 structural 16-bar parts.

## Parts

| Part | Bars | Time at 210 BPM | Notes |
|---|---:|---:|---:|
| 1 | 1–16 | 0:00 | 147 |
| 2 | 17–32 | 0:18 | 120 |
| 3 | 33–48 | 0:37 | 106 |
| 4 | 49–64 | 0:55 | 128 |
| 5 | 65–80 | 1:13 | 128 |
| 6 | 81–96 | 1:31 | 128 |
| 7 | 97–112 | 1:50 | 128 |
| 8 | 113–128 | 2:08 | 128 |
| 9 | 129–144 | 2:26 | 148 |
| 10 | 145–160 | 2:45 | 137 |
| 11 | 161–176 | 3:03 | 106 |
| 12 | 177–192 | 3:21 | 156 |
| 13 | 193–208 | 3:39 | 159 |

The source tab has no section markers, so the part names are structural.

## Decisions

- **Tempo:** 210 BPM (official chart's Fast Swing h=105).
- **Scope:** lead guitar and bass only; no horns, piano or drums.
- **Full only:** all 208 bars; no short or loop edition.
- **Dynamics:** first beat of each bar accented (velocity 80); other notes 72.
- **Voicing:** bass is placed on the low strings; high lead notes are folded into the game range. The result is playable but is not a literal copy of the MuseScore solo arrangement.

## Verification

- `make verify`: 208 bars, 1,719 notes, 13 markers, max polyphony 4, 3:58.
- `make test`: structure, marker, pitch-range and generated-file checks.
- All notes are within 40–79; no same-string overlaps.
