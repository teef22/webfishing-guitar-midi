# Transcription notes — Yesterday

## Source

- Songsterr solo nylon-guitar arrangement by `MARTiAN88`: 48 bars, 4/4.
- Regular user transcription, not AI-generated.
- Standard tuning, no capo; range 40–67; max three notes at once; max fret 4.
- No markers or repeats; the arrangement is continuous.
- Source tab tempo: 90 BPM; corrected to 96 BPM (see below).
- Source key: G major; the original recording is in F major.
- Raw notes: 454.

## Tempo and key

- The official lead sheet is in 4/4, F major, at quarter = 96. The official
  recording is also about 96 BPM.
- The source tab’s 90 BPM would place the final note at about 2:08, after the
  2:05 recording. 96 BPM gives a 2:00 arrangement, with the remaining time
  being the final chord and fade.
- The source is a G-major arrangement. Transposing its pitches down two
  semitones aligns it with the F-major recording, confirming that it is the
  same song a whole step higher. The transcription keeps the source’s
  G-major fingerings and sounding pitches.

## Extraction

- All 454 source notes are used; no notes were dropped, folded or transposed.
- Range 40–67; max three simultaneous notes; max fret 4.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 96 BPM | Notes |
|---|---:|---:|---:|
| Part 1 | 1–8 | 0:00 | 77 |
| Part 2 | 9–16 | 0:20 | 75 |
| Part 3 | 17–24 | 0:40 | 79 |
| Part 4 | 25–32 | 1:00 | 76 |
| Part 5 | 33–40 | 1:20 | 78 |
| Part 6 | 41–48 | 1:40 | 69 |

The source has no markers. Part labels are structural 8-bar blocks, not lyric
markers.

## Decisions

- **Tempo:** 96 BPM, corrected from the tab’s 90 BPM after checking the official
  lead sheet and aligning the arrangement with the recording.
- **Key:** the source’s G-major arrangement is kept; the original recording is
  a whole step lower in F major.
- **Meter:** 4/4 throughout.
- **Tuning/capo:** standard tuning, no capo.
- **Scope:** solo fingerstyle guitar; the original vocals, strings, bass and
  drums are omitted.
- **Form:** continuous 48 bars, no repeats.
- **Source quality:** regular user transcription, not AI-generated.
- **Alternate check:** the Yuri Volkov arrangement is a shorter 31-bar version
  and was not used; the classical version is also shorter.

## Cross-check

- The official recording is 2:05; the arrangement is 2:00.
- The official lead sheet is 4/4, F major, quarter = 96.
- The source G-major notes align with the F-major recording when transposed
  down two semitones.
- The source range 40–67 is inside the game’s 40–79 range.
- No notes were dropped or folded.

## Verification

- `make verify`: 48 bars, 454 notes, 6 markers, max polyphony 3, 2:00.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 40–67; no same-string overlaps.
