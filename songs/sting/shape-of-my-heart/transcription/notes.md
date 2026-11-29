# Transcription notes — Shape of My Heart

## Source

- Songsterr tab 88531, a 96-bar solo nylon-guitar arrangement listed under
  *Fingerstyle Covers*.
- About 150k views; regular user transcription, not AI-generated.
- 4/4 with two 2/4 transition bars at source bars 49 and 88.
- Standard tuning, capo 2; written E-minor shapes sound in F# minor.
- 1,469 notes; written range 40–72, sounding range 42–74.
- Max six simultaneous voices; max written fret 10 (fret 12 with the capo).
- No repeat markers; the form is written out.
- Raw tab data is not redistributed.

## Tempo and meter

- The tab metadata lists 80 BPM. This appears to be an editor default; the
  official recording’s onset-envelope autocorrelation peaks at about 84.7 BPM.
- The MIDI uses 85 BPM. The written note values are unchanged.
- The two 2/4 bars are padded to 4/4 by holding their final notes for two extra
  beats. This adds four beats in total and keeps a single 4/4 meter.
- 96 bars at 85 BPM = 4:31. The album track is 4:38.
- Marker bars are unchanged by the padding.

## Extraction and normalization

- All 1,469 note attacks are preserved; no notes are dropped, folded or
  transposed.
- 10 same-string overlaps are clipped: the earlier note ends at the next onset.
  These are ringing open strings and melody notes, not separate attacks.
- No notes cross bar boundaries; no duplicate events were found.
- Velocities: 80 on the first beat of each bar, 72 elsewhere.
- The capo is stored as 2; the builder adds it to the sounding pitch.

## Parts

| Part | Bars | Time at 85 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–8 | 0:00 | 86 |
| Verse 1 | 9–16 | 0:22 | 122 |
| Verse 2 | 17–24 | 0:45 | 114 |
| Verse 3 | 25–32 | 1:07 | 133 |
| Verse 4 | 33–40 | 1:30 | 124 |
| Verse 5 | 41–51 | 1:52 | 171 |
| Interlude | 52–61 | 2:24 | 187 |
| Verse 6 | 62–69 | 2:52 | 114 |
| Verse 7 | 70–77 | 3:14 | 112 |
| Verse 8 | 78–90 | 3:37 | 235 |
| Outro | 91–96 | 4:14 | 71 |

The labels and boundaries come from the source tab. Verse 5 includes source
bar 49 and Verse 8 includes source bar 88, the two padded 2/4 bars.

## Decisions

- **Source:** use the 150k-view solo fingerstyle arrangement rather than a
  multi-track band tab; it is already a single-guitar reduction.
- **Tempo:** 85 BPM, corrected from the tab’s 80 BPM editor default.
- **Meter:** normalize the two 2/4 bars to 4/4 by holding their final notes,
  following the repository’s treatment of short transition bars.
- **Capo:** keep the source’s capo-2 shapes and store the sounding pitches;
  no in-game capo is needed.
- **Overlaps:** clip the earlier note at the next onset on the same string;
  preserve every attack.
- **Scope:** solo fingerstyle guitar; vocals, bass, drums and production are
  omitted.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The album track is 4:38; the arrangement is 4:31.
- The range 42–74 is inside the game’s 40–79 range.
- Max polyphony 6; max written fret 10 (12 with the capo).
- No same-string overlaps or bar-boundary crossings remain.
- All 1,469 attacks are preserved; 10 sustain lengths were clipped.

## Verification

- `make verify`: 96 bars, 1,469 notes, 11 markers, max polyphony 6, 4:31.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 42–74; max written fret 10.
