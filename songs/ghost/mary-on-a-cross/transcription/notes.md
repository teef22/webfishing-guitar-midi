# Transcription notes — Mary on a Cross

## Source

- Online Sequencer piano cover 5217491, 127 bars of 4/4 at 130 BPM.
- Track 41 carries the vocal melody; track 43 the broken-chord accompaniment.
- Chord reference: ChordLines/Ultimate Guitar, key G#m.
- Raw sequence data is not redistributed.

## Conversion and rhythm

- The sequence’s time units are sixteenth notes at 130 BPM.
- Both piano tracks were quantized to quarter-beat positions and re-barred to
  4/4.
- The melody and broken chords were merged into one guitar part.
- 1,862 guitar attacks; 49 notes are octave-displaced into MIDI 40–78; 5
  sustains are clipped at same-string conflicts. No attacks are dropped.
- Result: range 40–78, max five simultaneous notes, max fret 14.

## Tempo and form

- 127 bars of 4/4 at 130 BPM = 3:54.
- The official track is 4:05, with a longer intro/outro.
- Key: G# minor.
- Markers: bars 1, 9, 25, 41, 57, 73, 89 and 105.

## Parts

| Part | Bars | Time at 130 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–8 | 0:00 | 104 |
| Verse 1 | 9–24 | 0:15 | 258 |
| Chorus 1 | 25–40 | 0:44 | 252 |
| Verse 2 | 41–56 | 1:14 | 244 |
| Chorus 2 | 57–72 | 1:43 | 234 |
| Bridge | 73–88 | 2:13 | 240 |
| Chorus 3 | 89–104 | 2:42 | 196 |
| Outro | 105–127 | 3:12 | 334 |

The section labels follow the song form.

## Decisions

- **Source:** use the full-length Online Sequencer piano cover rather than a
  short piano arrangement; it contains the complete melody and accompaniment.
- **Melody:** track 41; keep it in the upper register and fold the highest
  notes into the guitar range.
- **Accompaniment:** track 43; keep the broken-chord figure on the lower
  strings.
- **Tempo:** keep the sequence’s 130 BPM; the official track is longer because
  of its intro/outro.
- **Texture:** merge the two piano tracks into one guitar part; the original
  vocals, drums and bass are omitted.
- **Source quality:** community piano sequence, not an official score.

## Cross-check

- The official track is 4:05; the arrangement is 3:54 at 130 BPM.
- The key is G# minor, matching the chord tab.
- The sequence is complete at 127 bars of 4/4.
- Max polyphony 5; max fret 14; no same-string overlaps remain.
- All 1,862 attacks are present; only note-offs are clipped.
- The chord progression matches G#m–B–F#–C#m–E–D#m.

## Verification

- `make verify`: 127 bars, 1862 notes, 8 markers, max polyphony 5, 3:54.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 40–78; max fret 14.
