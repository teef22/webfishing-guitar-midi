# Transcription notes — Kyne’s Peace

## Source

- Voryn’s piano sheet, 1 page.
- 56 bars of 4/4 at 60 BPM, key G minor.
- PDF SHA-256:
  `ae4300d36a2d8c11a181728aa86dbcf30ba8dca59729fdba040bf997777d8d16`.
- Raw PDF data is not redistributed.

## Conversion and rhythm

- The PDF was read with a first-pass OMR extraction and corrected against the
  score.
- The block chords, bass line and melody were checked bar by bar.
- Two out-of-bar duplicates were merged or dropped; every sounding attack is
  preserved.
- 8 notes are octave-displaced into MIDI 41–79; 3 sustains are clipped at
  same-string conflicts. The final arrangement has 352 attacks.
- Result: range 41–79, max six simultaneous notes, max fret 15.

## Tempo and form

- 56 bars of 4/4 at 60 BPM = 3:44.
- The official track is about 3:50; the difference is the recording’s slower
  pulse and fermatas.
- Key: G minor.
- Markers: bars 1, 17, 28, 41 and 49.

## Parts

| Part | Bars | Time at 60 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–16 | 0:00 | 71 |
| Theme 1 | 17–27 | 1:04 | 60 |
| Theme 2 | 28–40 | 1:48 | 67 |
| Theme 3 | 41–48 | 2:40 | 74 |
| Outro | 49–56 | 3:12 | 80 |

The source has no section markers. The labels follow the sheet’s phrase
structure.

## Decisions

- **Source:** use Voryn’s complete 56-bar piano sheet; the paid Isac Saleh
  guitar tab was not used.
- **Tempo:** keep the sheet’s 60 BPM; the official recording is slower, but the
  sheet is the written source.
- **Range:** fold the piano’s low bass and high melody into MIDI 41–79.
- **Voices:** keep the top melody, the bass and the essential chord tones; the
  opening block chords are strummed as sustained voicings.
- **Out-of-bar notes:** one late melody note was moved to the end of its bar;
  one duplicate bass note at a barline was dropped.
- **Source quality:** community piano arrangement, not an official score.

## Cross-check

- The official track is about 3:50; the arrangement is 3:44 at 60 BPM.
- The key is G minor, matching the sheet’s two-flat signature.
- The source is complete at 56 bars of 4/4.
- Max polyphony 6; max fret 15; no same-string overlaps remain.
- All 352 retained attacks are present; only note-offs are clipped.
- The opening chord progression and the melody’s top notes match the sheet.

## Verification

- `make verify`: 56 bars, 352 notes, 5 markers, max polyphony 6, 3:44.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 41–79; max fret 15.
