# Transcription notes — Song of the Ancients

## Source

- Songsterr solo nylon-guitar tab of John Oeth's arrangement, transcribed by
  `Veronica Strickland`.
- **AI-generated.** It was checked against John Oeth's performance and the
  official audio; treat it as a starting point, not an authoritative score.
- 86 bars, 3/4, capo 3, standard tuning.
- Written range 40–67; sounding range 43–70; max four notes at once; max fret 5.
- No markers or repeats; the arrangement is continuous.
- Source tab tempo: 96 BPM; corrected to 92 BPM.
- Raw notes: 658.

## Tempo and key

- The tab marks 96 BPM. John Oeth's performance aligns at 92 BPM; 92 is used.
- 86 bars in 3/4 at 92 BPM = 2:48. Oeth's cover is 2:54; the official track is
  3:05.
- The source arrangement is in C minor with capo 3. The MIDI stores the
  sounding pitches, so no capo is needed in-game.

## Extraction

- All 658 source notes are used; no notes were dropped or folded.
- Range 43–70; max four simultaneous notes; max fret 5.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 92 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–4 | 0:00 | 27 |
| Part 1 | 5–20 | 0:08 | 119 |
| Part 2 | 21–36 | 0:39 | 119 |
| Part 3 | 37–52 | 1:10 | 136 |
| Part 4 | 53–68 | 1:42 | 134 |
| Part 5 | 69–84 | 2:13 | 115 |
| Outro | 85–86 | 2:44 | 8 |

The source has no markers. Part labels are structural 16-bar blocks, with a
4-bar intro and a 2-bar outro, matching the repeating phrases in the cover.

## Decisions

- **Source:** use the full John Oeth solo-guitar tab despite its AI-generated
  status; the non-AI accompaniment tab is incomplete and has overlaps.
- **AI caveat:** document the AI source clearly and verify against Oeth's
  performance.
- **Tempo:** 92 BPM, corrected from the tab's 96 BPM.
- **Key/tuning:** keep the source's capo-3 C-minor arrangement; MIDI stores
  sounding pitches.
- **Form:** structural 16-bar parts; the source has no markers.
- **Scope:** solo fingerstyle guitar; vocals, strings, bass and percussion are
  omitted.

## Cross-check

- The official track is 3:05; Oeth's cover is 2:54; the arrangement is 2:48.
- The tab's note content aligns with Oeth's performance at 92 BPM.
- The sounding range 43–70 is inside the game's 40–79 range.
- All 658 source notes are preserved.
- No same-string overlaps or bar-boundary crossings remain.

## Verification

- `make verify`: 86 bars, 658 notes, 7 markers, max polyphony 4, 2:48.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 43–70; max fret 5.
