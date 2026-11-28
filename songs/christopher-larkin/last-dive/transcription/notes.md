# Transcription notes — Last Dive

## Source

- Songsterr solo steel-guitar arrangement by `nemyr42`: 54 bars, 3/4, capo 3.
- Regular user transcription, not AI-generated.
- Written range 40–76, sounding range 43–79.
- Max five notes at once; max written fret 12.
- No markers or repeats; the arrangement is continuous.
- Raw notes: 279.

## Tempo correction

- The tab has tempo events at 70 BPM and, from bar 17, 90 BPM.
- The 90 BPM value does not match the official track: it would end the
  arrangement at about 1:57 and leave the final 15 seconds of the recording
  unaccounted for.
- The bar-17 transition in the audio is at about 0:41, which matches 16 bars
  at 70 BPM in 3/4. Aligning the final chord and the last bars with the
  recording gives 75 BPM for the second section.
- The corrected map is 70 BPM for bars 1–16 and 75 BPM from bar 17. The
  arrangement is 2:12; the official track is 2:22, with the extra time being
  the ambient tail after the final chord.

## Extraction

- All 279 source notes are used; no notes were dropped, folded or transposed.
- Range 43–79; max five simultaneous notes; max written fret 12.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time (70/75 BPM) | Notes |
|---|---:|---:|---:|
| Intro | 1–16 | 0:00 | 70 |
| Theme 1 | 17–24 | 0:41 | 86 |
| Theme 2 | 25–32 | 1:00 | 35 |
| Theme 3 | 33–40 | 1:20 | 24 |
| Theme 4 | 41–48 | 1:39 | 43 |
| Finale | 49–54 | 1:58 | 21 |

The source has no markers. Part labels are structural: a 16-bar intro, four
8-bar theme blocks and a 6-bar finale.

## Decisions

- **Tempo:** 70 BPM for the intro, 75 BPM from bar 17, corrected from the
  tab’s 70→90 marking after aligning the arrangement with the official track.
- **Meter:** 3/4 throughout, following the source and the official score.
- **Capo:** source capo 3; the MIDI stores sounding pitches.
- **Scope:** solo fingerstyle guitar; the original orchestra, choir, harp and
  production are omitted.
- **Form:** continuous 54 bars, no repeats.
- **Source quality:** regular user transcription, not AI-generated.
- **Alternate check:** the 5hubee copy (55 bars, 6/8) repeats the 90 BPM
  marking and adds one bar; it was checked but not used.

## Cross-check

- The official track is 2:22; the arrangement is 2:12.
- The official Sheet Music Boss edition is in 3/4, B♭ major, quarter = 60;
  the guitar tab uses capo 3 and sounds in the same key (B♭ major / G minor).
- The source range 43–79 is inside the game’s 40–79 range.
- No notes were dropped or folded.
- The final chord lands at about 2:10, matching the last strong onset of the
  recording before the ambient tail.

## Verification

- `make verify`: 54 bars, 279 notes, 6 markers, max polyphony 5, 2:12.
- `make test`: structure, marker, tempo-change, pitch-range, time-signature
  and generated-file checks.
- All notes are within 43–79; no same-string overlaps.
