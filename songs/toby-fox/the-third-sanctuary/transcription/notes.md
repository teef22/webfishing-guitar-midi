# Transcription notes — The Third Sanctuary

## Source

- Songsterr multi-track community transcription by `Ne0`.
- 128 source bars, 23 tracks, 711.5 source beats, 170 BPM.
- Mixed meters: 18/8, 11/8, 12/8, 5/4 and 4/8.
- The reduction uses the main **Lead Guitar 2** track: 1,111 notes, range
  47–75, max four notes at once, no same-string overlaps.
- One source note uses fret 16; it is re-fingered on string 1.
- Regular community transcription, not AI-generated.
- Raw tab data is not redistributed.

## Re-barring

- The mixed-meter timeline is concatenated and re-barred into 178 bars of 4/4.
- 711.5 source beats / 4 = 177.875 bars; the final bar is padded to 4/4.
- 178 bars at 170 BPM = 4:11. The official track is 4:07.
- Source markers are rounded to the nearest 4/4 bar: Intro 1, Intro 2,
  Section 1–6, Bridge and Outro.

## Bridge

- All guitar tracks are silent in the Bridge.
- The choir lead melody supplies 17 notes there.
- Notes above MIDI 79 are folded down an octave; the melody is played on
  string 1.
- Sixteen notes fall in the Bridge pattern; the final pickup is included at the
  start of Section 6.
- Total note count: 1,111 main guitar + 17 bridge melody = 1,128.

## Extraction

- Range 47–77; max four simultaneous notes; max fret 14.
- No same-string overlaps; note durations are clipped at 4/4 bar boundaries.
- Velocities: main guitar 80 on the first beat of each bar, 72 elsewhere;
  bridge melody 90.

## Parts

| Part | Bars | Time at 170 BPM | Notes |
|---|---:|---:|---:|
| Intro 1 | 1–9 | 0:00 | 36 |
| Intro 2 | 10–18 | 0:13 | 36 |
| Section 1 | 19–46 | 0:25 | 194 |
| Section 2 | 47–76 | 1:05 | 240 |
| Section 3 | 77–87 | 1:47 | 73 |
| Section 4 | 88–109 | 2:03 | 150 |
| Section 5 | 110–129 | 2:34 | 160 |
| Bridge | 130–139 | 3:02 | 18 |
| Section 6 | 140–168 | 3:16 | 185 |
| Outro | 169–178 | 3:57 | 36 |

## Decisions

- **Source:** use the full multi-track guitar layer rather than the monophonic
  solo lead tab.
- **Meters:** re-bar the mixed-meter source into 4/4 so the MIDI has one time
  signature.
- **Bridge:** use the choir lead melody because every guitar track is silent
  there.
- **High note:** re-finger the single fret-16 note on string 1.
- **Markers:** keep the source section names, rounded to the nearest 4/4 bar.
- **Scope:** main guitar layer plus bridge melody; drums, synth bass, strings,
  choir elsewhere and other guitar layers are omitted.
- **Source quality:** regular community multi-track transcription, not
  AI-generated.

## Cross-check

- The official track is 4:07; the arrangement is 4:11.
- The main guitar layer has no same-string overlaps.
- The bridge melody is folded into the game range and played on the top string.
- The resulting range 47–77 is inside the game’s 40–79 range.
- All 1,111 main guitar notes and 17 bridge melody notes are preserved.
- No same-string overlaps or bar-boundary crossings remain.

## Verification

- `make verify`: 178 bars, 1,128 notes, 10 markers, max polyphony 4, 4:11.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 47–77; max fret 14.
