# Transcription notes — Dust in the Wind

## Source

- Songsterr solo steel-guitar arrangement by `Jim VP`, listed as a Kelly
  Valleau cover: 69 source bars, 4/4.
- Regular user transcription, not AI-generated.
- Standard tuning, no capo; range 42–70; max four notes at once; max fret 7.
- Markers: Intro, Verse, Chorus, Verse, Chorus, Solo, Verse, Chorus, Outro.
- Source tab tempo: 92 BPM; corrected to 94 BPM.
- Raw notes: 1,086 including one pass of the outro.

## Tempo and outro

- The official recording is 3:26 at about 94 BPM. The source tab marks 92 BPM;
  94 is used here.
- The source outro is a 2/4 bar repeated four times. To keep a single time
  signature, the 6-beat phrase (bar 67 + bar 68) is repeated four times and
  re-barred into six 4/4 bars, followed by the final chord.
- Repeating the outro four times adds 72 notes, for 1,158 total.
- 73 bars at 94 BPM = 3:06. The official track is 3:26; the remaining time is
  the final fade and the portion of the outro beyond the notated four passes.

## Extraction

- All source notes are preserved; the repeated outro adds three more passes.
- Range 42–70; max four simultaneous notes; max fret 7.
- No same-string overlaps; notes are clipped or split at bar boundaries where
  the re-barring requires it.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 94 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–8 | 0:00 | 127 |
| Verse 1 | 9–16 | 0:20 | 134 |
| Chorus 1 | 17–20 | 0:41 | 60 |
| Verse 2 | 21–28 | 0:51 | 134 |
| Chorus 2 | 29–35 | 1:11 | 106 |
| Solo | 36–51 | 1:29 | 258 |
| Verse 3 | 52–59 | 2:10 | 135 |
| Chorus 3 | 60–66 | 2:31 | 106 |
| Outro | 67–73 | 2:49 | 98 |

The section names and boundaries come from the source. The outro includes the
re-barred six-bar phrase plus the final chord.

## Decisions

- **Source:** use the marked 69-bar fingerstyle arrangement rather than the
  longer Sungha Jung alternate; it has clearer section boundaries and a
  simpler full-song form.
- **Tempo:** 94 BPM, corrected from the tab’s 92 BPM.
- **Meter:** 4/4; the source’s 2/4 outro bar is re-barred into 4/4 rather than
  introducing a mid-song time-signature change.
- **Outro:** follow the source’s four repeats and keep the final chord.
- **Scope:** solo fingerstyle guitar; vocals, violin, bass and drums are
  omitted.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 3:26; the arrangement is 3:06.
- The source markers cover the full song form: intro, three verses, three
  choruses, solo and outro.
- The reduced range 42–70 is inside the game’s 40–79 range.
- All source notes are preserved; only the repeated outro adds notes.
- No same-string overlaps or bar-boundary crossings remain.

## Verification

- `make verify`: 73 bars, 1,158 notes, 9 markers, max polyphony 4, 3:06.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 42–70; max fret 7.
