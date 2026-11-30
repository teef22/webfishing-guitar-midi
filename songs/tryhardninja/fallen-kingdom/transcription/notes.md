# Transcription notes — Fallen Kingdom

## Source

- Online Sequencer community sequence 2195130, full length.
- Track 23 carries the vocal melody (393 notes, range 63–79).
- The chord loop C#–D#–G#–Fm comes from the sequence’s accompaniment.
- Ultimate Guitar chord tab (capo 1, C–D–G–Em) used for the form.
- Raw sequence/tab data is not redistributed.

## Conversion and rhythm

- The sequence runs at 140 BPM; its time units are sixteenth notes.
- The melody was quantized to quarter-beat positions and re-barred to 4/4.
- The chords use the four-bar loop C#–D#–G#–Fm, with one sustained chord per
  bar.
- 848 guitar attacks; 2 sustains are clipped at same-string conflicts. No
  attacks are dropped.
- Result: range 41–79, max five simultaneous notes, max fret 15.

## Tempo and form

- 140 bars of 4/4 at 137 BPM = 4:05, matching the 4:06 video.
- Key: C# minor.
- Markers: bars 1, 8, 17, 24, 33, 45, 56, 64, 80, 96, 113 and 128.

## Parts

| Part | Bars | Time at 137 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–7 | 0:00 | 22 |
| Verse 1 | 8–16 | 0:12 | 62 |
| Interlude 1 | 17–23 | 0:28 | 22 |
| Verse 2 | 24–32 | 0:40 | 68 |
| Chorus 1 | 33–44 | 0:56 | 88 |
| Chorus 1 (repeat) | 45–55 | 1:17 | 83 |
| Interlude 2 | 56–63 | 1:36 | 26 |
| Verse 3 | 64–79 | 1:50 | 123 |
| Chorus 2 | 80–95 | 2:18 | 123 |
| Instrumental | 96–112 | 2:46 | 56 |
| Chorus 3 | 113–127 | 3:16 | 117 |
| Outro | 128–140 | 3:42 | 58 |

The section labels follow the parody’s full form.

## Decisions

- **Source:** use the full-length Online Sequencer arrangement rather than a
  short piano arrangement; it contains the complete melody and form.
- **Melody:** use track 23, the monophonic vocal line; quantize to quarter-beat
  positions and re-bar to 4/4.
- **Chords:** use the sequence’s C#–D#–G#–Fm loop, cross-checked against the
  Ultimate Guitar tab. The loop repeats every four bars.
- **Tempo:** 137 BPM matches the 4:06 video; the sequence is at 140 BPM.
- **Texture:** one sustained chord per bar under the melody; the original
  vocals, drums and bass are omitted.
- **Source quality:** community sequence and chord tab, not an official score.

## Cross-check

- The video is 4:06; the arrangement is 4:05 at 137 BPM.
- The key is C# minor, matching the tab’s capo-1 Em shapes.
- The sequence is complete at 140 bars of 4/4.
- Max polyphony 5; max fret 15; no same-string overlaps remain.
- All 848 attacks are present; only note-offs are clipped.
- The chord loop matches the tab’s C–D–G–Em progression transposed up one
  semitone.

## Verification

- `make verify`: 140 bars, 848 notes, 12 markers, max polyphony 5, 4:05.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 41–79; max fret 15.
