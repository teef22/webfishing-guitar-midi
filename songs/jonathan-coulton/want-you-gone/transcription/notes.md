# Transcription notes — Want You Gone

## Source

- Gametabs solo fingerstyle arrangement by Justin Lincoln (`@Kabukibear`):
  43 written bars, standard tuning, 4/4, 100 BPM.
- The tab uses first and second endings plus a D.S. al Coda. The performed
  form expands to 56 bars.
- Regular community arrangement, not an official or AI-generated tab.
- Official sheet music confirms A major, 4/4 and about 100 BPM.
- Raw notes: 656 after expanding the roadmap; no notes were added outside the
  source material.

## Extraction

- The ASCII tab was read bar by bar; each note’s start and duration come from
  the tab’s rhythm line (`W`, `H`, `Q`, `E`, `S` and dotted values).
- Tied notes (`L`) are re-articulated at the bar boundary where needed. The
  source ties often cross bars; storing one note per bar keeps the pattern data
  simple and prevents notes from crossing bar lines.
- Durations are clipped at the next note on the same string and at the bar end.
- Velocities: first beat of each bar 80; other notes 72.
- The source tab’s first/second endings and D.S. al Coda were expanded as
  follows: intro 2, verse 1 8, chorus 1 8, verse 2 8, chorus 2 8,
  verse 3 5 + D.S. continuation 5, chorus 3 7, outro 5.

## Parts

| Part | Bars | Time at 100 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–2 | 0:00 | 12 |
| Verse 1 | 3–10 | 0:04.8 | 96 |
| Chorus 1 | 11–18 | 0:24.0 | 91 |
| Verse 2 | 19–26 | 0:43.2 | 96 |
| Chorus 2 | 27–34 | 1:02.4 | 93 |
| Verse 3 | 35–39 | 1:21.6 | 46 |
| Verse 3 (cont.) | 40–44 | 1:33.6 | 61 |
| Chorus 3 | 45–51 | 1:45.6 | 87 |
| Outro | 52–56 | 2:02.4 | 74 |

## Decisions

- **Tempo:** 100 BPM, following the source tab and the official sheet music.
- **Key and tuning:** A major, standard tuning, no capo. The MIDI stores
  sounding pitches.
- **Form:** the source tab’s 43 written bars are a lead-sheet-style roadmap.
  The first/second endings and D.S. al Coda are expanded to 56 performed bars;
  this includes all three verses and all three choruses.
- **D.S. continuation:** after the first half of verse 3, the arrangement
  returns to the SEGNO at bar 5 and plays bars 5–9 before jumping to the coda.
  That continuation is marked “Verse 3 (cont.)” in the MIDI.
- **Scope:** solo fingerstyle guitar; vocals, bass, drums and percussion are
  omitted.
- **Source quality:** regular community transcription, not AI-generated. The
  chord/lyrics reference and the official audio were used only to confirm the
  form and timing.

## Cross-check

- The official track is 2:21; the 56-bar arrangement is 2:14.4 at 100 BPM.
  A chroma alignment against the official audio puts the section boundaries
  within about a second of the transcription; the record holds the final chord
  longer.
- The Ultimate Guitar full-song reference places the intro at 0:00–0:05 and
  verse 1 at 0:06, matching the two-bar intro.
- The verse/chorus chord progression matches the chord reference:
  A–D–A–D/E in the verses, F#–B–F#–B–D–E–A in the choruses.
- Range 40–70; max five simultaneous notes; max fret 9. All notes are inside
  the game’s 40–79 range.

## Verification

- `make build`: 56 bars, 656 notes, 9 markers.
- `make verify`: 56 bars, 656 notes, 9 markers, max polyphony 5, 2:14.
- `make test`: structure, marker, pitch-range, polyphony and generated-file
  checks.
- No same-string overlaps inside a pattern; tied source notes are re-articulated
  at bar boundaries.
