# Transcription notes — Gwyn, Lord of Cinder

## Source

- Ultimate Guitar tab 2135735, a solo arrangement by Isac Saleh.
- Open Cmaj9/E tuning: E–B–D–G–C–E, capo 5; 108 bars of 3/4.
- No tempo marking; 89 BPM matches the 3:38 reference track.
- Extracted tab text SHA-256:
  `0628ce6163200ae8e36a76edc3113edab2963be0704b60db01d99e4c21538012`.
- Raw tab data is not redistributed.

## Conversion and rhythm

- Sounding pitch = open-string pitch + capo 5 + written fret.
- Open strings, high to low: E4, C4, G3, D3, B2, E2.
- The tab’s six-slot bar grid is quantized to eighth notes in 3/4. On-beat
  notes are held one beat; off-beat notes half a beat.
- The sounding pitches are remapped to standard tuning with no capo.
- 879 attacks are preserved; 109 sustains are clipped at standard-tuning string
  conflicts.
- Result: range 45–79, max four simultaneous notes, max fret 15.

## Tempo and form

- 108 bars of 3/4 at 89 BPM = 3:38.4. The reference track is 3:38.
- Key A minor.
- Structural labels: nine 12-bar blocks.
- Markers: bars 1, 13, 25, 37, 49, 61, 73, 85 and 97.

## Parts

| Part | Bars | Time at 89 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–12 | 0:00 | 117 |
| Part 1 | 13–24 | 0:24 | 116 |
| Part 2 | 25–36 | 0:48 | 122 |
| Part 3 | 37–48 | 1:12 | 94 |
| Part 4 | 49–60 | 1:37 | 88 |
| Part 5 | 61–72 | 2:01 | 93 |
| Part 6 | 73–84 | 2:25 | 78 |
| Part 7 | 85–96 | 2:49 | 92 |
| Outro | 97–108 | 3:14 | 79 |

The source tab has no section markers. The labels are structural, not lyric
labels.

## Decisions

- **Source:** use Isac Saleh’s complete solo-guitar arrangement rather than a
  piano MIDI; it is already idiomatic for guitar.
- **Tuning:** convert the open Cmaj9/E sounding pitches to standard tuning; the
  game guitar cannot retune or capo.
- **Rhythm:** quantize the tab’s six-slot grid to eighth notes; hold on-beat
  notes one beat and off-beat notes half a beat.
- **Sustains:** clip 109 notes at standard-tuning string conflicts; preserve
  every attack.
- **Tempo:** 89 BPM, matching the 3:38 reference.
- **Form:** use structural 12-bar labels because the tab has no markers.
- **Source quality:** community solo arrangement, not an official score.

## Cross-check

- The reference track is 3:38; the arrangement is 3:38.
- The key is A minor, matching the published sheet music.
- The original tab is complete at 108 bars of 3/4.
- Max polyphony 4; max fret 15; no same-string overlaps remain.
- All 879 retained attacks are present; only note-offs are clipped.

## Verification

- `make verify`: 108 bars, 879 notes, 9 markers, max polyphony 4, 3:38.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 45–79; max fret 15.
