# Transcription notes — House of Cards

## Source

- RPPFM full-band MIDI `08-radiohead_2007-house_of_cards.mid`.
- 148 bars, 4/4, 111.72 BPM, 322.2s; F major.
- MIDI text credits the sequence to a ProTab by Rockettoalgeria.
- Tracks: Guitar 1 (2508 notes, 43–67), Bass (354, 29–41), E-Bow (48, 45–75),
  Choir (55, 62–72), Melody (198, 53–63), Percussions (1802).
- No section markers.
- SHA-256:
  `d98730d50269e54f4160f289addc8764badd14509e644ba3dea0d3298f43a7b9`.
- Raw MIDI data is not redistributed.

## Solo reduction

- Guitar 1 supplies the main chord pattern; Melody and E-Bow add sparse top
  lines.
- Bass, Choir and Percussions are omitted; the guitar’s low notes cover the
  bass register.
- Exact duplicate attacks are removed. Very short MIDI notes (0.025 beat) are
  lengthened to 0.1 beat so they sound on the guitar.
- Two melody notes at bars 56 and 103 conflict with the guitar chord and are
  omitted. All other attacks are preserved: 2,720 notes.
- 61 sustains are clipped at bar ends or where two parts competed for the same
  string.
- Result: range 43–75, max five simultaneous notes, max fret 11.

## Tempo and form

- The source tempo is 111.72 BPM; the MIDI uses 112 BPM.
- 148 bars = 5:17; the album is 5:28.
- The arrangement uses structural labels: an 8-bar intro, eight 16-bar parts
  and a 12-bar outro.
- Markers: bars 1, 9, 25, 41, 57, 73, 89, 105, 121 and 137.

## Parts

| Part | Bars | Time at 112 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–8 | 0:00 | 147 |
| Part 1 | 9–24 | 0:17 | 241 |
| Part 2 | 25–40 | 0:51 | 335 |
| Part 3 | 41–56 | 1:25 | 310 |
| Part 4 | 57–72 | 2:00 | 271 |
| Part 5 | 73–88 | 2:34 | 333 |
| Part 6 | 89–104 | 3:08 | 309 |
| Part 7 | 105–120 | 3:42 | 285 |
| Part 8 | 121–136 | 4:17 | 280 |
| Outro | 137–148 | 4:51 | 209 |

The source has no section markers. The labels are structural, not lyric
labels.

## Decisions

- **Source:** use the full-band MIDI’s Guitar 1 track rather than the chord-only
  UG tab; it provides the complete 148-bar guitar pattern.
- **Reduction:** add the sparse Melody and E-Bow lines; omit Bass, Choir and
  Percussions.
- **Tempo:** 112 BPM, rounded from the source’s 111.72 BPM.
- **Tuning:** reconstruct for standard tuning with no capo; the source tab uses
  Drop D + capo 3, but the MIDI stores sounding pitches.
- **Short notes:** lengthen 0.025-beat notes to 0.1 beat so they sound on the
  game’s guitar.
- **Sustains:** clip at bar ends or string conflicts; preserve every attack
  except two conflicting melody notes.
- **Form:** use structural 8 + 8×16 + 12 bar labels because the source has no
  markers.
- **Source quality:** community full-band MIDI, not an official score.

## Cross-check

- The official track is 5:28; the source MIDI is 5:22; the arrangement is 5:17.
- The UG tab and published sheet music are in F major and use Drop D + capo 3;
  the MIDI’s sounding range is playable in standard tuning.
- The Guitar 1 pattern is continuous across all 148 bars.
- Max polyphony 5; max fret 11; no same-string overlaps remain.
- All 2,720 used attacks match the reduced source; only note-offs are clipped
  or lengthened.

## Verification

- `make verify`: 148 bars, 2,720 notes, 10 markers, max polyphony 5, 5:17.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 43–75; max fret 11.
