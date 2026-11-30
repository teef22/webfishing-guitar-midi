# Transcription notes — Promise

## Source

- VGMusic “Promise” MIDI, sequenced by fatalM4.
- Format 1, 96 PPQ, 95 bars, 4/4, 269.8s.
- Initial tempo 87 BPM, with a closing ritardando over bars 93–95.
- Tracks: nylon guitar (731 notes, 40–64), drums (1199), doubled acoustic
  (2594, 40–67), bass (444, 28–47), icy guitar (686, 40–79), strings (151,
  45–76), verse lead (279, 40–76).
- No section markers.
- SHA-256:
  `687f5d82866782502192053fe9e7dcba9166fe106ed2fb2795dbd5d69762b497`.
- Raw MIDI data is not redistributed.

## Solo reduction

- Nylon guitar (track 1), verse lead (track 8) and bass (track 5) are combined;
  the doubled acoustic, icy guitar, strings and drums are omitted.
- Exact duplicate attacks are removed. Bass notes below MIDI 40 are raised an
  octave.
- 77 notes are clipped at bar ends and 96 sustains at string conflicts; all
  1,351 retained attacks are preserved.
- Written for standard tuning, no capo; max fret 12.
- Result: range 40–76, max five simultaneous notes.

## Tempo and form

- Source starts at 87 BPM and slows over bars 93–95. The MIDI approximates the
  ritardando with tempo changes at bars 93 (75 BPM), 94 (50 BPM) and 95
  (29 BPM).
- 95 bars = 4:30; the official track is 4:39.
- Key A minor.
- Structural labels: a 12-bar intro, nine 8-bar parts and an 11-bar outro.
- Markers: bars 1, 13, 21, 29, 37, 45, 53, 61, 69, 77 and 85.

## Parts

| Part | Bars | Time at 87 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–12 | 0:00 | 129 |
| Part 1 | 13–20 | 0:33 | 123 |
| Part 2 | 21–28 | 0:55 | 142 |
| Part 3 | 29–36 | 1:17 | 96 |
| Part 4 | 37–44 | 1:39 | 123 |
| Part 5 | 45–52 | 2:01 | 142 |
| Part 6 | 53–60 | 2:23 | 84 |
| Part 7 | 61–68 | 2:45 | 162 |
| Part 8 | 69–76 | 3:07 | 182 |
| Part 9 | 77–84 | 3:29 | 94 |
| Outro | 85–95 | 3:51 | 74 |

The source has no section markers. The labels are structural, not lyric
labels.

## Decisions

- **Source:** use the nine-track VGMusic MIDI; it is a complete 95-bar
  transcription.
- **Reduction:** keep the nylon guitar, verse lead and bass; omit the doubled
  acoustic, icy guitar, strings and drums.
- **Bass:** raise notes below MIDI 40 by an octave.
- **Sustains:** clip 77 bar-end crossings and 96 string conflicts; preserve every
  attack.
- **Tempo:** 87 BPM with bar-boundary tempo changes at 93–95 to approximate the
  ritardando.
- **Form:** use structural 12 + 8×9 + 11 bar labels because the source has no
  markers.
- **Source quality:** community MIDI, not an official score.

## Cross-check

- The official track is 4:39; the arrangement is 4:30.
- The source key (A minor) matches the guitar tabs.
- The nylon guitar and verse lead cover the main melody and accompaniment; the
  bass fills the low register.
- Max polyphony 5; max fret 12; no same-string overlaps remain.
- All 1,351 retained attacks are present; only note-offs are clipped.

## Verification

- `make verify`: 95 bars, 1,351 notes, 11 markers, max polyphony 5, 4:30.
- `make test`: structure, marker, pitch-range, time-signature, tempo-change and
  generated-file checks.
- All notes are within 40–76; max fret 12.
