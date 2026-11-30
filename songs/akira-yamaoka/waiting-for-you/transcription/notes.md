# Transcription notes — Waiting for You

## Source

- MidiFind “Yamaoka Akira - Waiting for You.mid”, a community MIDI.
- Format 1, 8 tracks, 480 PPQ, 267 bars, 2/4, 337.3s, 95 BPM.
- Tracks: Intro + Solo + Outro (186 notes, 58–82), Vocal pad (200, 58–63),
  Bass (788, 30–42), Sing/vocal melody (248, 58–75), Guitar 1 (190, 46–68),
  Guitar 2 (28, 68–78), Guitar 3 rhythm (2668, 46–66), drums (1471).
- No section markers; the guitar tab uses E♭ tuning.
- SHA-256:
  `1079ace3f30ef089fbe1b6d6f00e41b4d6f83c4f2d7fdca28c1e2d65fba75972`.
- Raw MIDI data is not redistributed.

## Solo reduction

- Guitar 3 (main rhythm), Intro + Solo + Outro, Sing (vocal melody) and Bass are
  combined; the Vocal pad, Guitar 1/2 and drums are omitted.
- Exact duplicate attacks are removed, leaving 3,401 notes.
- Bass notes below MIDI 40 are raised an octave; lead notes above 79 are lowered.
- One seven-note overlap and 154 sustains are clipped at string conflicts; all
  3,401 retained attacks are preserved.
- Written for standard tuning, no capo; max fret 14.
- Result: range 42–78, max six simultaneous notes.

## Tempo and form

- Source tempo 95 BPM; 267 bars of 2/4 = 5:37. The full track is 6:20.
- Key D# minor (E♭ minor).
- Structural labels: a 27-bar intro, six 32-bar parts and a 48-bar outro.
- Markers: bars 1, 28, 60, 92, 124, 156, 188 and 220.

## Parts

| Part | Bars | Time at 95 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–27 | 0:00 | 329 |
| Part 1 | 28–59 | 0:34 | 70 |
| Part 2 | 60–91 | 1:14 | 315 |
| Part 3 | 92–123 | 1:54 | 420 |
| Part 4 | 124–155 | 2:35 | 437 |
| Part 5 | 156–187 | 3:15 | 500 |
| Part 6 | 188–219 | 3:56 | 608 |
| Outro | 220–267 | 4:36 | 722 |

The source has no section markers. The labels are structural, not lyric
labels.

## Decisions

- **Source:** use the full-band community MIDI; it contains the complete rhythm,
  lead, vocal melody and bass.
- **Reduction:** keep Guitar 3, Intro + Solo + Outro, Sing and Bass; omit the
  Vocal pad, Guitar 1/2 and drums.
- **Octaves:** raise bass notes below 40 and lower lead notes above 79.
- **Density:** clip one seven-note overlap and 154 sustains; preserve every
  retained attack.
- **Tuning:** reconstruct the E♭-tuned source in standard tuning, no capo.
- **Form:** use structural 27 + 32×6 + 48 bar labels because the source has no
  markers.
- **Source quality:** community MIDI, not an official score.

## Cross-check

- The full track is 6:20; the arrangement is 5:37.
- The source key (D# minor) matches the guitar tab.
- The main rhythm, lead, vocal melody and bass are all present.
- Max polyphony 6; max fret 14; no same-string overlaps remain.
- All 3,401 retained attacks are present; only note-offs are clipped.

## Verification

- `make verify`: 267 bars, 3,401 notes, 8 markers, max polyphony 6, 5:37.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 42–78; max fret 14.
