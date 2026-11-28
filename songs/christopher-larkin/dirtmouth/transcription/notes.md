# Transcription notes — Dirtmouth

## Source

- Songsterr solo nylon-guitar arrangement by `ElRusete`: 39 bars, 4/4, 88 BPM.
- Regular user transcription, not AI-generated.
- Source tuning: [64, 59, 55, 48, 43, 36] — low-C tuning with the bottom
  string at C2.
- Written range 36–76; max four notes per beat; max fret 13.
- No markers or repeats; the arrangement is continuous.
- Raw notes: 388.

## Extraction

- The eight notes below the game’s 40–79 range are raised one octave.
- The whole part is re-fingered into standard tuning; all 388 notes are
  preserved.
- Range 40–76; max four simultaneous notes; max fret 12.
- No same-string overlaps.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 88 BPM | Notes |
|---|---:|---:|---:|
| Part 1 | 1–8 | 0:00 | 81 |
| Part 2 | 9–16 | 0:22 | 77 |
| Part 3 | 17–24 | 0:44 | 84 |
| Part 4 | 25–32 | 1:05 | 80 |
| Outro | 33–39 | 1:27 | 66 |

The source has no markers. Part labels are structural 8-bar phrases, with a
7-bar outro.

## Decisions

- **Tempo:** 88 BPM, following the source.
- **Tuning:** the source’s low-C tuning is replaced with standard tuning. The
  eight notes below game range are raised one octave.
- **Scope:** solo fingerstyle guitar; the original piano and strings are
  omitted.
- **Fingering:** the whole arrangement is re-fingered to standard tuning; all
  388 notes fit within 15 frets.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 1:55; the arrangement is 1:46 at 88 BPM.
- The simpler 19-bar version confirms the melody; the alternate 39-bar solo
  uses the same low-C tuning but contains overlaps.
- The resulting range 40–76 is inside the game’s 40–79 range.

## Verification

- `make verify`: 39 bars, 388 notes, 5 markers, max polyphony 4, 1:46.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 40–76; no same-string overlaps.
