# Transcription notes — End of Small Sanctuary

## Source

- VGMusic “End Of Small Sanctuary” MIDI, uploaded by KioKi.
- Format 1, 480 PPQ, 38 bars, 4/4, 102.5s, 89 BPM.
- Track map: Guitar 1 (302 notes, 47–61), Guitar 2 (95, 56–75), Guitar 3
  (40, 47–61), drums (320), reverse cymbal (128).
- No section markers; the source tab uses E♭ tuning.
- SHA-256:
  `8c02db88cf5eb364a024f31a96215541806bb7405ca9f427ce00fd60666370e8`.
- Raw MIDI data is not redistributed.

## Solo reduction

- Guitar 1 (rhythm) and Guitar 2 (lead) are combined; Guitar 3, drums and the
  reverse cymbal are omitted.
- Exact duplicate attacks are removed, leaving 397 notes.
- Eight notes are omitted at bars 9, 11, 13 and 15: four top chord notes (A#3)
  and four low B2 notes, where the chord and lead exceeded the available
  strings. Result: 389 notes.
- 71 sustains are clipped at string conflicts; all retained attacks are
  preserved.
- Written for standard tuning, no capo; max fret 11.
- Result: range 47–75, max five simultaneous notes.

## Tempo and form

- Source tempo 89 BPM; 38 bars = 1:42.5. The official track is 1:42.
- Key D# minor (E♭ minor).
- Structural labels: an 8-bar intro, three 8-bar parts and a 6-bar outro.
- Markers: bars 1, 9, 17, 25 and 33.

## Parts

| Part | Bars | Time at 89 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–8 | 0:00 | 67 |
| Part 1 | 9–16 | 0:21 | 120 |
| Part 2 | 17–24 | 0:43 | 82 |
| Part 3 | 25–32 | 1:04 | 72 |
| Outro | 33–38 | 1:26 | 48 |

The source has no section markers. The labels are structural, not lyric
labels.

## Decisions

- **Source:** use the six-track VGMusic MIDI; it is a complete 38-bar
  transcription.
- **Reduction:** Guitar 1 and Guitar 2 only; omit Guitar 3, drums and cymbal.
- **Conflict:** drop four top chord notes where the chord and lead require more
  than the four low strings.
- **Sustains:** clip 71 note-offs at string conflicts; preserve every attack.
- **Tuning:** reconstruct the E♭-tuned source in standard tuning, no capo.
- **Form:** use structural 8 + 8×3 + 6 bar labels because the source has no
  markers.
- **Source quality:** community MIDI, not an official score.

## Cross-check

- The official track is 1:42; the arrangement is 1:42.
- The source key (D# minor) matches the guitar tab.
- The source tab is in E♭ tuning; the MIDI’s sounding pitches are playable in
  standard tuning, max fret 11.
- Max polyphony 5; no same-string overlaps remain.
- All 389 retained attacks are present; four chord attacks are omitted and 71
  note-offs are clipped.

## Verification

- `make verify`: 38 bars, 389 notes, 5 markers, max polyphony 5, 1:42.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 47–75; max fret 11.
