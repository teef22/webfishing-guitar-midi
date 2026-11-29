# Transcription notes — Fields of Gold

## Source

- MidiFind “Sting — Fields of Gold (3)”, an anonymous community MIDI.
- One solo steel-guitar track (program 25), 92 bars, 4/4.
- 962 notes; range 43–74; max five simultaneous voices.
- Source metadata: 110 BPM; page duration 3:20.
- No string/fret data, no author metadata and no section markers.
- File added 2018-01-28; SHA-256
  `1e13be9577ca3ef7b15c8312ff030eb49b754a37d122b2a6faae69de06c7096d`.
- Raw MIDI data is not redistributed.

## Tempo and form

- The source’s 110 BPM is a fast playback tempo. The official recording’s
  onset-envelope autocorrelation peaks at about 103.4 BPM, and the MIDI’s note
  onsets align with the official audio at 104 BPM.
- The MIDI uses 104 BPM. 92 bars = 3:32; the album track is 3:42.
- The source has no markers. The arrangement uses structural 8-bar blocks:
  Intro (bars 1–8), Parts 1–9 (bars 9–80), Outro (bars 81–92).
- These labels are structural, not lyric labels; the song is strophic over
  Bm–G–D–A.

## Fingering reconstruction

- The source MIDI stores sounding pitches only, so the string/fret assignment
  was reconstructed for standard tuning.
- The assignment prefers open strings and low positions, keeps one note per
  string at a time, and never exceeds fret 11.
- All 962 note-on and note-off events are preserved exactly; no notes are
  dropped, folded or transposed.
- No notes cross bar boundaries; no same-string overlaps remain.
- Velocities: 80 on the first beat of each bar, 72 elsewhere.

## Parts

| Part | Bars | Time at 104 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–8 | 0:00 | 58 |
| Part 1 | 9–16 | 0:18 | 85 |
| Part 2 | 17–24 | 0:36 | 87 |
| Part 3 | 25–32 | 0:55 | 86 |
| Part 4 | 33–40 | 1:13 | 84 |
| Part 5 | 41–48 | 1:32 | 81 |
| Part 6 | 49–56 | 1:50 | 83 |
| Part 7 | 57–64 | 2:09 | 99 |
| Part 8 | 65–72 | 2:27 | 87 |
| Part 9 | 73–80 | 2:46 | 91 |
| Outro | 81–92 | 3:04 | 121 |

The source has no section markers. The labels are structural 8-bar blocks,
with the first 8 bars as Intro and the last 12 as Outro.

## Decisions

- **Source:** use the dedicated solo-guitar MIDI rather than a full-band MIDI
  or a chord-only tab; it is already a single-guitar arrangement.
- **Tempo:** 104 BPM, corrected from the source’s 110 BPM.
- **Form:** keep the 92 written bars; do not invent repeats. Use structural
  8-bar labels because the source has no markers.
- **Fingering:** reconstruct standard-tuning positions, preferring open strings
  and low frets; max fret 11.
- **Scope:** solo fingerstyle guitar; vocals, bass, drums and production are
  omitted.
- **Source quality:** anonymous community MIDI; not an official score.

## Cross-check

- The album track is 3:42; the arrangement is 3:32.
- The range 43–74 is inside the game’s 40–79 range.
- Max polyphony 5; max fret 11.
- All 962 note-on and note-off events match the source exactly.
- No same-string overlaps or bar-boundary crossings.
- The source MIDI’s 110 BPM is a fast tempo; 104 BPM aligns with the official
  recording.
- The Ultimate Guitar full-song tab confirms the B-minor key and the
  verse/interlude/solo/outro form; its text was not used as note data.

## Verification

- `make verify`: 92 bars, 962 notes, 11 markers, max polyphony 5, 3:32.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 43–74; max fret 11.
