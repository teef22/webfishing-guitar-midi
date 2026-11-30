# Transcription notes — The Dragonborn Comes

## Source

- Poppiano piano sheet of Malukah’s version, 35 bars of 5/4.
- Marked 80 BPM, key C# minor, with the complete English verse lyrics.
- Preview image SHA-256:
  `403b5265fc6c1d7578f0a3a347d5b9f1de83620e76c367e85e4904d0a72a75a0`.
- The full PDF is members-only; raw sheet data is not redistributed.

## Conversion and rhythm

- The free preview image was read with a first-pass OMR extraction and
  corrected against the sheet.
- The melody is kept in the lower octave; the piano’s doubled upper octave is
  folded down and merged.
- The melody, bass and essential chord tones are kept; the texture is reduced
  to at most three guitar voices.
- 5 sustains are clipped at same-string conflicts. All 251 attacks are
  preserved.
- Result: range 47–78, max three simultaneous notes, max fret 14.

## Tempo and form

- The sheet is marked 80 BPM; 87 BPM gives 35 bars in 2:01, matching the
  Malukah video.
- Key: C# minor.
- Markers: bars 1, 6, 13, 21 and 29.

## Parts

| Part | Bars | Time at 87 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–5 | 0:00 | 27 |
| Verse 1 | 6–12 | 0:17 | 49 |
| Verse 2 | 13–20 | 0:41 | 63 |
| Verse 3 | 21–28 | 1:09 | 58 |
| Verse 4 | 29–35 | 1:37 | 54 |

The source has no section markers. The labels follow the four English verses.

## Decisions

- **Source:** use the Poppiano sheet of Malukah’s version rather than the
  shorter guitar accompaniments; it includes the complete vocal melody and
  lyrics.
- **Tempo:** use 87 BPM to match the 2:01 video; the sheet is marked 80 BPM.
- **Range:** keep the melody in the lower octave; fold the piano’s doubled
  upper octave down.
- **Voices:** keep the melody, bass and essential chord tones; the source is
  sparse enough that no inner voices need to be dropped.
- **Form:** cover the complete English verse section; the separate Dovahkiin /
  Sons of Skyrim medley is not part of this 2:01 song.
- **Source quality:** community piano sheet, not an official score.

## Cross-check

- The Malukah video is 2:01; the arrangement is 2:01 at 87 BPM.
- The key is C# minor, matching the sheet’s four-sharp signature.
- The source is complete at 35 bars of 5/4 with the four English verses.
- Max polyphony 3; max fret 14; no same-string overlaps remain.
- All 251 attacks are present; only note-offs are clipped.
- The verse melody matches the sheet’s lower octave; the upper octave was a
  piano doubling, not a separate voice.

## Verification

- `make verify`: 35 bars, 251 notes, 5 markers, max polyphony 3, 2:01.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 47–78; max fret 14.
