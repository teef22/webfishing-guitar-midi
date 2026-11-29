# Transcription notes — A Letter to You, Honey

## Source

- Songsterr community fingerstyle arrangement by `henry`: 33 source bars, 4/4.
- Not AI-generated, but very new and unverified at the time of access.
- Only bars 1–21 contain notes; the last 12 bars are empty.
- 273 notes; range 45–74; max five notes at once; max fret 12.
- Source tab tempo: 64 BPM; corrected to 80 BPM.
- Markers: `[A] Section 1`, `[B] Section 2 [Repeat]`.
- Raw tab data is not redistributed.

## Tempo and form

- The tab marks 64 BPM, a practice tempo. The original audio aligns at 80 BPM.
- 21 bars at 80 BPM = 1:03; the original track is 1:05.
- The 12 empty trailing bars are trimmed.
- The source’s `[Repeat]` label has no repeat marker, so the MIDI plays
  Section 1 and Section 2 once each.

## Extraction

- All 273 notes are preserved.
- Range 45–74; max five simultaneous notes; max fret 12.
- No same-string overlaps; durations are clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 80 BPM | Notes |
|---|---:|---:|---:|
| Section 1 | 1–10 | 0:00 | 134 |
| Section 2 | 11–21 | 0:30 | 139 |

## Decisions

- **Source:** use the only available solo-guitar tab, with a verification
  caveat because it is new and unverified.
- **Tempo:** 80 BPM, corrected from the tab’s 64 BPM.
- **Form:** trim the 12 empty trailing bars; play the two sections once.
- **Scope:** solo fingerstyle guitar; the original piano and instrumentation
  are omitted.
- **Source quality:** community transcription, not AI-generated.

## Cross-check

- The original track is 1:05; the arrangement is 1:03.
- The tab’s note content was aligned against the original at 80 BPM.
- The range 45–74 is inside the game’s 40–79 range.
- All 273 notes are preserved.
- No same-string overlaps or bar-boundary crossings remain.

## Verification

- `make verify`: 21 bars, 273 notes, 2 markers, max polyphony 5, 1:03.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 45–74; max fret 12.
