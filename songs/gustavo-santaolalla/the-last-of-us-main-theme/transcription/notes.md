# Transcription notes — The Last of Us Main Theme

## Source

- Songsterr classical-guitar arrangement by `Ivan804`: 78 bars, 6/8.
- Regular user transcription, not AI-generated.
- Tempo changes: 74 BPM (bar 1), 72 BPM (bar 44), 75 BPM (bar 63), 70 BPM (bar 75).
- Meter changes: 1/4 at bars 43, 62 and 74; 2/4 at bar 73.
- No markers; the arrangement is continuous.
- Written range 40–74; max six notes per beat; max fret 16.
- Raw notes: 1,265.

## Extraction

- All 1,265 source notes are used; no notes were dropped.
- Twelve notes above fret 15 are re-fingered within 15 frets, preserving pitch.
- Three notes that crossed a bar line are clipped at the bar end.
- The source’s 1/4 and 2/4 transition bars are padded to 6/8 by holding their final chord.
- Range 40–74; max six simultaneous notes; standard tuning.
- No same-string overlaps remain.
- Velocities: first beat of each bar 80; other notes 72.

## Tempo and meter

- The source changes tempo and has short transition bars. The arrangement uses
  constant 6/8 at 76 BPM.
- 78 bars at 76 BPM = 184.7s (3:05), matching the official track.
- Short bars 43, 62, 73 and 74 are padded by holding their final chord.

## Parts

| Part | Bars | Time at 76 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–8 | 0:00 | 96 |
| Main Theme | 9–16 | 0:19 | 99 |
| Variation 1 | 17–26 | 0:38 | 111 |
| Variation 2 | 27–33 | 1:02 | 84 |
| Main Theme 2 | 34–42 | 1:18 | 106 |
| Bridge | 43–62 | 1:39 | 520 |
| Main Theme 3 | 63–72 | 2:27 | 125 |
| Outro | 73–78 | 2:51 | 124 |

The source has no markers. Part labels follow the repeated theme blocks.

## Decisions

- **Tempo:** 76 BPM constant, replacing the source’s 74/72/75/70 BPM changes;
  this keeps the overall 3:05 duration.
- **Meter:** constant 6/8; the source’s 1/4 and 2/4 transition bars are padded
  by holding their final chord.
- **Fingering:** twelve fret-16 notes are re-fingered within 15 frets.
- **Bar crossings:** three notes that crossed a bar line are clipped at the
  bar end rather than split into tied notes.
- **Scope:** solo classical/fingerstyle guitar; the score’s other instruments
  are omitted.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 3:05; the arrangement is 3:05 at 76 BPM.
- The alternate 75-bar arrangement by `Darr` confirms the theme’s overall shape
  and section order; it is a shorter 80 BPM version.
- The source range 40–74 is inside the game’s 40–79 range.

## Verification

- `make verify`: 78 bars, 1,265 notes, 8 markers, max polyphony 6, 3:05.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 40–74; no same-string overlaps.
