# Transcription notes — Neon Lights

## Source

- MidisFree “Demi Lovato - Neon Lights.mid”, a community backing-track MIDI.
- Format 1, 6 tracks, 480 PPQ, 120 bars, 4/4, 230.4s, 125 BPM.
- MIDI text credits the programming to rj acquin.
- Tracks: lead synth (351 notes, 52–85), piano harmony (389, 38–71), drums
  (616), bass (145, 42–56), percussion (1321).
- The lead synth enters at bar 27 (the chorus); the verse vocal line is not in
  the source.
- SHA-256:
  `00ec0e108ebb0cd6d188dbd71588d1e22962e23a5e974eb07d030bbba710ecfc`.
- Raw MIDI data is not redistributed.

## Solo reduction

- Tracks 1 (lead synth), 2 (piano harmony) and 4 (bass) are combined; the
  channel-9 percussion tracks are omitted.
- Exact duplicate attacks are removed. Melody notes above MIDI 79 are lowered
  an octave; harmony notes below 40 are raised an octave.
- The combined result is 794 notes. Four harmony notes are omitted where seven
  notes overlapped, leaving 790 notes.
- 19 sustains are clipped at bar ends or string conflicts; every retained attack
  is preserved.
- Written for standard tuning, no capo; max fret 14.
- Result: range 40–78, max six simultaneous notes.

## Tempo and form

- Source tempo 125 BPM; 120 bars = 3:50. The single is 3:53.
- Key A major; the progression is F#m–D–A–E–Bm–C#m.
- The arrangement uses structural labels: a 10-bar intro, six 16-bar parts and
  a 14-bar outro.
- Markers: bars 1, 11, 27, 43, 59, 75, 91 and 107.

## Parts

| Part | Bars | Time at 125 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–10 | 0:00 | 44 |
| Part 1 | 11–26 | 0:19 | 74 |
| Part 2 | 27–42 | 0:50 | 179 |
| Part 3 | 43–58 | 1:21 | 90 |
| Part 4 | 59–74 | 1:51 | 110 |
| Part 5 | 75–90 | 2:22 | 140 |
| Part 6 | 91–106 | 2:53 | 69 |
| Outro | 107–120 | 3:24 | 84 |

The source has no section markers. The labels are structural, not lyric
labels.

## Decisions

- **Source:** use the full-length backing-track MIDI; it provides 120 bars of
  harmony and bass plus the chorus lead synth.
- **Reduction:** combine lead synth, piano harmony and bass; omit both
  percussion tracks.
- **Octaves:** lower melody notes above MIDI 79 and raise harmony notes below 40
  to fit the game range.
- **Density:** remove four harmony notes at the few seven-note overlaps; clip 19
  sustains where parts compete for the same string.
- **Tuning:** standard tuning, no capo; max fret 14.
- **Form:** use structural 10 + 16×6 + 14 bar labels because the source has no
  markers.
- **Source quality:** community backing-track MIDI, not an official score.
- **Caveat:** the source’s lead synth enters at the chorus; the verse vocal
  melody is not present, so the verse sections are chord-based.

## Cross-check

- The single is 3:53; the arrangement is 3:50.
- The source key and progression (A major, F#m–D–A–E–Bm–C#m) match the UG chord
  chart, which uses capo 2 with Em/G/C/D/Am/Bm shapes.
- The lead synth enters at bar 27, matching the chorus.
- Max polyphony 6; max fret 14; no same-string overlaps remain.
- All 790 retained attacks are present; only four harmony attacks are omitted
  and 19 note-offs are clipped.

## Verification

- `make verify`: 120 bars, 790 notes, 8 markers, max polyphony 6, 3:50.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 40–78; max fret 14.
