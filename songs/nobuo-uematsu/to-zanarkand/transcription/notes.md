# Transcription notes — To Zanarkand

## Source

- VGMusic piano MIDI, “To Zanarkand”, sequenced by MysticFirelizard.
- Based on sheet music from Ichigo's Sheet Music.
- MD5: `a7cc943db694449de4cdeeb5c608273b`.
- 92 bars of 3/4, 808 notes, range 35–91, fixed at 80 BPM.
- The source repeats the melody and ends with a fade-out effect.
- Raw MIDI data is not redistributed.

## Conversion and rhythm

- The source is a single piano track. Its texture is reduced to a solo guitar.
- Notes above MIDI 79 or below 40 are folded by octaves into the guitar range;
  87 source notes are affected.
- 27 unison duplicates are merged, leaving 781 attacks.
- A further 12 notes are displaced by an octave to resolve string conflicts.
- The arrangement uses standard tuning, no capo. 89 sustains are clipped at
  same-string conflicts; every attack is preserved.
- Durations are kept from the source where possible. Notes that cross a 3/4
  barline are clipped at the barline.
- Result: range 42–79, max five simultaneous notes, max fret 15.

## Tempo and form

- The source MIDI is fixed at 80 BPM and lasts 3:28.
- 92 bars of 3/4 at 90 BPM last 3:04, matching the 3:05 official track.
- Key: E minor.
- The source repeats the theme a third time with a fade-out; the arrangement
  follows that form and ends on the final chord.
- Markers: bars 1, 13, 25, 37, 49, 61, 73 and 85.

## Parts

| Part | Bars | Time at 90 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–12 | 0:00 | 76 |
| Theme A | 13–24 | 0:24 | 123 |
| Bridge | 25–36 | 0:48 | 97 |
| Theme B | 37–48 | 1:12 | 96 |
| Theme A (reprise) | 49–60 | 1:36 | 122 |
| Climax | 61–72 | 2:00 | 94 |
| Final Theme | 73–84 | 2:24 | 102 |
| Outro | 85–92 | 2:48 | 71 |

The source has no section markers. The labels follow its repeated theme.

## Decisions

- **Source:** use the complete 92-bar VGMusic piano MIDI rather than the
  shorter 80-bar transcription; it follows the official 3:05 form.
- **Tempo:** the source is fixed at 80 BPM; 90 BPM matches the official track
  length and keeps the piece flowing.
- **Range:** fold the piano’s high descant and low bass into MIDI 40–79 so the
  part is playable on the Webfishing guitar.
- **Voices:** merge unison duplicates and clip sustains at string conflicts;
  preserve every attack.
- **Form:** follow the source’s repeated theme, including its final statement;
  end on the last chord instead of a fade-out.
- **Source quality:** community piano transcription, not an official score.

## Cross-check

- The official track is 3:05; the arrangement is 3:04 at 90 BPM.
- The key is E minor, matching the published sheet music.
- The source is complete at 92 bars of 3/4.
- Max polyphony 5; max fret 15; no same-string overlaps remain.
- All 781 retained attacks are present; only note-offs are clipped.
- 27 source notes are unison duplicates, not lost attacks.

## Verification

- `make verify`: 92 bars, 781 notes, 8 markers, max polyphony 5, 3:04.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 42–79; max fret 15.
