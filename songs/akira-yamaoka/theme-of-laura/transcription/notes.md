# Transcription notes — Theme of Laura

## Source

- Songsterr multi-track tab by `Arman Duiseyev`: 83 bars, 4/4, 102 BPM.
- Regular user transcription, not AI-generated.
- Markers: Intro (2), Theme 1 (10), Bridge 1 (18), Bridge 2 (26),
  Bridge 3 (34), Theme 2 (42), Theme 1 (60), Outro (76).
- Guitar tracks used: `Guitar 2` acoustic, `Guitar 3 (lead)` and `Guitar 1`
  jazz. Bass, drums, violin, synth, mandolin and the additional guitar layers
  are omitted.

## Extraction

- Combined the acoustic and lead tracks for the intro and themes, and the jazz
  and lead tracks for the bridges and outro.
- The lead melody is prioritised. 19 accompaniment notes and 2 lead notes were
  omitted where six strings were already occupied.
- Lead notes that crossed a bar line are clipped at the bar end.
- 2,201 notes remain; range 40–76; max six simultaneous notes.
- No same-string overlaps.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 102 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–9 | 0:00 | 245 |
| Theme 1 | 10–17 | 0:21 | 281 |
| Bridge 1 | 18–25 | 0:40 | 48 |
| Bridge 2 | 26–33 | 0:59 | 85 |
| Bridge 3 | 34–41 | 1:18 | 288 |
| Theme 2 | 42–59 | 1:36 | 684 |
| Theme 1 (reprise) | 60–75 | 2:19 | 522 |
| Outro | 76–83 | 2:56 | 48 |

The source marker at bar 2 is folded into the Intro at bar 1. The second
“Theme 1” marker is labelled **Theme 1 (reprise)** for a unique section name.

## Decisions

- **Tempo:** 102 BPM, following the source tab.
- **Scope:** solo guitar adaptation; bass, drums, synths and extra guitar layers
  omitted.
- **Track selection:** acoustic + lead for the main theme; jazz + lead for the
  bridges and outro; jazz for the outro. This covers the sections where the
  acoustic or lead tracks are silent.
- **Voicing:** the lead melody is prioritised; accompaniment notes that would
  exceed six strings are omitted.
- **Bar crossings:** lead notes that crossed a bar line are clipped at the bar
  end.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 3:24; the arrangement is 3:15 at 102 BPM.
- The source markers follow Intro, Theme 1, Bridge 1, Bridge 2, Bridge 3,
  Theme 2, Theme 1, Outro; the arrangement keeps that order.
- The solo-guitar cover reference (3:20) confirms the overall shape.
- The source range 40–76 is inside the game’s 40–79 range.

## Verification

- `make verify`: 83 bars, 2,201 notes, 8 markers, max polyphony 6, 3:15.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 40–76; no same-string overlaps.
