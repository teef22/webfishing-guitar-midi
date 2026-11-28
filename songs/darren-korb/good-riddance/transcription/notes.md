# Transcription notes — Good Riddance

## Source

- Songsterr solo steel-string guitar tab by `Darr`: 73 written bars, 152 BPM, 4/4.
- Regular user transcription, not AI-generated.
- Standard tuning, no capo; written range 43–68; max four notes per beat.
- Markers: Intro (bar 1), Verse (bar 7), Variation (bar 13), Bridge (bar 35).
- Raw notes: 275.

## Repeat expansion

The source uses repeat marks, so the full arrangement has 110 bars:

| Source section | Written bars | Playback |
|---|---:|---|
| Intro / Verse / Variation | 1–30 | First pass, with Ending 1 at 27–30 |
| Intro / Verse / Variation | 1–26 | Repeat, skipping Ending 1 |
| Ending 2 | 31–34 | Second pass close |
| Bridge | 35–39 | Bars 35–37 + 38 three times; bars 35–37 + 39 once |
| Transition | 40–42 | Once |
| Final theme / variation / ending | 43–73 | Once |

This gives 110 bars: 30 + 30 + 16 + 34.

## Extraction

- All 275 written notes are used; no notes were dropped, folded or transposed.
- Repeats expand the note count to 422 events.
- Range 43–68; max four simultaneous notes; max fret 10.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 152 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–6 | 0:00 | 25 |
| Verse | 7–12 | 0:09 | 25 |
| Variation | 13–26 | 0:19 | 53 |
| Ending 1 | 27–30 | 0:41 | 10 |
| Intro 2 | 31–36 | 0:47 | 25 |
| Verse 2 | 37–42 | 0:57 | 25 |
| Variation 2 | 43–56 | 1:06 | 53 |
| Ending 2 | 57–60 | 1:28 | 14 |
| Bridge 1 | 61–64 | 1:35 | 16 |
| Bridge 2 | 65–68 | 1:41 | 16 |
| Bridge 3 | 69–72 | 1:47 | 16 |
| Bridge 4 | 73–76 | 1:54 | 16 |
| Transition | 77–79 | 2:00 | 9 |
| Final theme | 80–95 | 2:05 | 66 |
| Final variation | 96–105 | 2:30 | 36 |
| Ending | 106–110 | 2:46 | 17 |

The source has four official markers; the rest are structural labels for the repeat passes and final section.

## Decisions

- **Tempo:** 152 BPM, following the source tab and the official track.
- **Scope:** solo steel-string guitar; vocals, bass, drums and effects omitted.
- **Repeats:** expanded according to the source’s repeat and alternate-ending marks.
- **Intro/Verse:** the guitar figure is identical in both; the Verse marker follows the vocal entry.
- **Final theme:** reuses the six-bar main riff twice, then the four-bar final tag from source bars 55–58.
- **Source quality:** regular user transcription, not AI-generated; verified against the official-based Ultimate Guitar tab and the official track.

## Cross-check

- The official track is 3:00; the expanded arrangement is 2:54.
- The C-minor key and chord progression match the official-based tab.
- Section timings line up with the recording: verse at about 0:10, variation at about 0:19, bridge at about 1:35, transition at 2:00, final theme at about 2:05, final variation at 2:30, and the final ending at about 2:46.

## Verification

- `make verify`: 110 bars, 422 notes, 16 markers, max polyphony 4, 2:54.
- `make test`: structure, marker, pitch-range and generated-file checks.
- All notes are within 43–68; no same-string overlaps.
