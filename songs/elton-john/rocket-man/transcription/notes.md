# Transcription notes — Rocket Man

## Source

- Nicolás Olivero's solo fingerstyle arrangement on Songsterr.
- 130 bars, 4/4, 140 BPM, standard tuning with capo 3.
- Source video: 3:50; the encoded arrangement is 3:43.

## Extraction

- All 130 bars were encoded from the fingerstyle tab, not a loop or excerpt.
- Original frets 0–10; the tab's capo 3 is stored separately and added to the sounding pitch.
- 1,144 notes; written range 40–69; sounding range 43–72.
- Maximum chord size 6.
- No same-string overlaps and no notes crossing a bar line.

## Full sequence

Eight structural 16-bar parts; Part 8 is 18 bars.

| Part | Bars | Time at 140 BPM | Notes |
|---|---:|---:|---:|
| 1 | 1–16 | 0:00 | 110 |
| 2 | 17–32 | 0:27 | 155 |
| 3 | 33–48 | 0:55 | 159 |
| 4 | 49–64 | 1:22 | 156 |
| 5 | 65–80 | 1:50 | 116 |
| 6 | 81–96 | 2:17 | 152 |
| 7 | 97–112 | 2:45 | 159 |
| 8 | 113–130 | 3:12 | 137 |

The source tab has no markers, so the part names are structural, not lyric labels. The full arrangement is 130 bars / 3:43, shorter than the 4:41 studio track.

## Decisions

- **Capo:** 3 semitones are added to the MIDI pitches so the game guitar, which has no capo, sounds in the intended key. The stored frets remain the original tab positions.
- **Tempo:** 140 BPM, following the source arrangement.
- **Dynamics:** first beat of each bar is accented (velocity 80); other notes are 72.
- **Scope:** solo fingerstyle guitar; no vocals, bass, drums or piano.
- **Variants:** full only. The arrangement has no short/loop editions.

## Verification

- `make verify`: 130 bars, 1,144 notes, 8 markers, max polyphony 6, 3:43.
- `make test`: structure, marker, pitch-range and generated-file checks.
- All notes are within 43–72; the game range is 40–79.
