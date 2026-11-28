# Transcription notes — Die House

## Source

- Songsterr tab by `Aussie JarJar`: 66 bars, 160 BPM, 4/4.
- Regular user transcription, not AI-generated.
- Two guitar tracks: lead (271 notes) and rhythm (683 notes).
- Standard tuning, no capo; both tracks range 40–71.

## Extraction

- Used source bars 6–66: 61 bars. The five-bar intro is omitted.
- Lead guitar kept nearly complete; three lead notes were dropped for voicing.
- Rhythm guitar thinned to at most three notes per onset.
- 650 notes after merging; 59 accompaniment notes dropped in total.
- Range 40–71; max six simultaneous notes; max fret 10.
- No same-string overlaps; durations clipped at bar ends.

## Parts

| Part | Bars | Time at 160 BPM | Notes |
|---|---:|---:|---:|
| 1 | 1–16 | 0:00 | 148 |
| 2 | 17–32 | 0:24 | 243 |
| 3 | 33–48 | 0:48 | 139 |
| 4 | 49–61 | 1:12 | 120 |

The source tab has no markers; part names are structural 16-bar blocks, with Part 4 at 13 bars.

## Decisions

- **Tempo:** 160 BPM, following the source tab.
- **Scope:** lead and rhythm guitar; bass, drums and vocals omitted.
- **Trimming:** the five-bar intro is omitted, so the MIDI starts with the guitar.
- **Dynamics:** first beat of each bar accented (velocity 80); other notes 72.
- **Source quality:** regular user transcription; verify against the original.

## Verification

- `make verify`: 61 bars, 650 notes, 4 markers, max polyphony 6, 1:31.
- `make test`: structure, marker, pitch-range and generated-file checks.
- All notes are within 40–71; no same-string overlaps.
