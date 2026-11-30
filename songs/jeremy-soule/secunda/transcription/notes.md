# Transcription notes — Secunda

## Source

- Joyce Leong’s piano transcription, 2 pages.
- 52 bars of 3/4 at 90 BPM, key G minor, with a one-beat pickup.
- PDF SHA-256:
  `53dc5d7f50b4941e1976a5cc9ea5e3604346133da9dab3eb52a2e25b143d0922`.
- Raw PDF data is not redistributed.

## Conversion and rhythm

- The PDF was read with a first-pass OMR extraction and corrected against the
  score.
- The first eight bars of the melody were transposed up an octave to match the
  written register.
- The melody, bass and essential chord tones are kept; inner piano figuration
  is thinned to at most five guitar voices.
- 15 notes are octave-displaced into MIDI 40–79; 14 sustains are clipped at
  same-string conflicts. All 446 attacks are preserved.
- The one-beat pickup is placed at the end of bar 1 so the themes stay on the
  written barlines.
- Result: range 40–79, max five simultaneous notes, max fret 15.

## Tempo and form

- 54 bars of 3/4 at 90 BPM = 1:48.
- The official track is 2:03; the extra time is the ambient tail, which is not
  reproduced.
- Key: G minor.
- Markers: bars 1, 10, 26 and 42.

## Parts

| Part | Bars | Time at 90 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–9 | 0:00 | 61 |
| Theme A | 10–25 | 0:18 | 188 |
| Theme B | 26–41 | 0:50 | 143 |
| Coda | 42–54 | 1:22 | 54 |

The first bar contains the pickup; the first full bar is bar 2.

## Decisions

- **Source:** use Joyce Leong’s complete 52-bar piano transcription rather than
  the shorter 34-bar MIDI.
- **Tempo:** keep the sheet’s 90 BPM; the official track’s extra time is an
  ambient tail.
- **Range:** fold the piano’s high and low extremes into MIDI 40–79.
- **Voices:** keep the melody, bass and essential chord tones; thin the inner
  figuration to five voices.
- **Pickup:** place the one-beat pickup at the end of bar 1.
- **Source quality:** community piano transcription, not an official score.

## Cross-check

- The official track is 2:03; the arrangement is 1:48 at 90 BPM.
- The key is G minor, matching the sheet’s two-flat signature.
- The source is complete at 52 bars of 3/4 plus a pickup.
- Max polyphony 5; max fret 15; no same-string overlaps remain.
- All 446 attacks are present; only note-offs are clipped.
- The first eight bars’ melody matches the written register after the octave
  correction.

## Verification

- `make verify`: 54 bars, 446 notes, 4 markers, max polyphony 5, 1:48.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 40–79; max fret 15.
