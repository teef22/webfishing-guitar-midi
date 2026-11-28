# Transcription notes — Snake Eater

## Source

- Songsterr multi-track tab by `Samuel Correns`: 64 bars, 4/4 with one 2/4 bar.
- Regular user transcription, not AI-generated.
- Tempo: five-bar intro at 103 BPM, main body at 90 BPM.
- Markers: Intro (1), Verse 1 (6), Chorus (18), Verse 2 (34), Chorus (43), Outro (59).
- Tracks: 11 total; this arrangement uses the overdriven guitar and the alto-sax
  vocal line. Bass, drums, piano, brass, trombone, strings, violin and timpani
  are omitted.

## Extraction

- Combined the guitar and vocal tracks; the vocal line is prioritised.
- Merged duplicate same-pitch/same-onset events.
- 305 repeated inner guitar notes were omitted so the vocal line and guitar fit
  within six strings. The guitar’s harmony and bass notes remain.
- Range 42–76; max six simultaneous notes; standard tuning.
- No same-string overlaps.
- Velocities: first beat of each bar 80; other notes 72.

## Tempo and meter

- The source intro is at 103 BPM; the arrangement uses 90 BPM throughout.
- The source has one 2/4 bar at bar 42. It is represented as a 4/4 bar; the
  final vocal note is held to fill the bar.
- Resulting duration: 64 bars at 90 BPM = 2:51. The official track is 2:57.

## Parts

| Part | Bars | Time at 90 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–5 | 0:00 | 8 |
| Verse 1 | 6–17 | 0:13 | 76 |
| Chorus 1 | 18–33 | 0:45 | 749 |
| Verse 2 | 34–42 | 1:28 | 327 |
| Chorus 2 | 43–58 | 1:52 | 691 |
| Outro | 59–64 | 2:35 | 22 |

## Decisions

- **Tempo:** 90 BPM, the source’s main tempo. The 103 BPM intro is normalised to
  90 BPM rather than adding a mid-song tempo change.
- **Meter:** 4/4 throughout; the one 2/4 transition bar is padded to 4/4 by
  holding its final vocal note.
- **Scope:** solo guitar adaptation; only guitar and vocal are used.
- **Voicing:** the vocal melody is prioritised; repeated inner guitar notes are
  omitted when six strings are already occupied.
- **Source quality:** the primary tab is a regular user transcription, not
  AI-generated. AI guitar arrangements were not used.

## Cross-check

- The source’s marker layout is Intro, Verse 1, Chorus, Verse 2, Chorus, Outro;
  the arrangement keeps that order.
- The official track is 2:57; the arrangement is 2:51. The difference comes
  from normalising the intro tempo and padding the 2/4 bar.
- The source range 42–76 is inside the game’s 40–79 range.

## Verification

- `make verify`: 64 bars, 1,873 notes, 6 markers, max polyphony 6, 2:51.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 42–76; no same-string overlaps.
