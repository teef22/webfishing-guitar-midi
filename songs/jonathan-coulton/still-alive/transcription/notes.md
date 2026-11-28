# Transcription notes — Still Alive

## Source

- Songsterr solo fingerstyle arrangement by `Anthony Ventura`: 88 bars, 4/4,
  113 BPM.
- Regular user transcription, not AI-generated.
- Tuning: E B Gb D A E — the third string is tuned down a semitone.
- Range 45–71; max three notes per beat; max fret 7.
- Markers: Verse 1 (1), Verse 2 (9), Chorus 1 (17), Verse 3 (27),
  Verse 4 (35), Chorus 2 (43), Verse 5 (53), Verse 6 (61), Chorus 3 (69),
  Ending (76).
- Raw notes: 975.

## Extraction

- All 975 source notes are used; no notes were dropped, folded or transposed.
- Range 45–71; max three simultaneous notes; max fret 7.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 113 BPM | Notes |
|---|---:|---:|---:|
| Verse 1 | 1–8 | 0:00 | 81 |
| Verse 2 | 9–16 | 0:17 | 91 |
| Chorus 1 | 17–26 | 0:34 | 98 |
| Verse 3 | 27–34 | 0:55 | 90 |
| Verse 4 | 35–42 | 1:12 | 91 |
| Chorus 2 | 43–52 | 1:29 | 106 |
| Verse 5 | 53–60 | 1:50 | 90 |
| Verse 6 | 61–68 | 2:07 | 91 |
| Chorus 3 | 69–75 | 2:24 | 74 |
| Ending | 76–88 | 2:39 | 163 |

The markers are the source tab’s own section labels.

## Decisions

- **Tempo:** 113 BPM, following the source tab.
- **Tuning:** the source’s third-string scordatura (Gb) is preserved in the
  pattern data; the MIDI stores sounding pitches.
- **Scope:** solo fingerstyle guitar; vocals, bass, drums and percussion omitted.
- **Standard-tuning alternative:** a derivative version has the same form and
  note count but differs in four notes near the ending; the original source was
  used.
- **Form:** continuous 88 bars; no repeats.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 3:05; the arrangement is 3:07 at 113 BPM.
- The standard-tuning derivative has the same 88-bar marker layout and 975
  notes; its four note differences are at bars 51, 52 and 88.
- The source range 45–71 is inside the game’s 40–79 range.

## Verification

- `make verify`: 88 bars, 975 notes, 10 markers, max polyphony 3, 3:07.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 45–71; no same-string overlaps.
