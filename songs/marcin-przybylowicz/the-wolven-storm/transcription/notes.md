# Transcription notes — The Wolven Storm

## Source

- Songsterr solo classical/fingerstyle guitar arrangement by `Ikuinenonni`
  (`Ivan804`): 47 bars, 4/4, 76 BPM.
- Regular user transcription, not AI-generated.
- Standard tuning, no capo; range 45–72; max four notes per beat.
- No markers or repeat marks; the source is a continuous arrangement.
- Raw notes: 503.

## Extraction

- All 503 source notes are used; no notes were dropped, folded or transposed.
- Range 45–72; max four simultaneous notes; max fret 8.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.
- The source’s final bar (47) is empty, leaving a short tail after the last chord.

## Parts

| Part | Bars | Time at 76 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–8 | 0:00 | 90 |
| Verse 1 | 9–16 | 0:25 | 86 |
| Chorus 1 | 17–24 | 0:51 | 86 |
| Verse 2 | 25–32 | 1:16 | 90 |
| Chorus 2 | 33–40 | 1:41 | 92 |
| Outro | 41–47 | 2:06 | 59 |

The source has no markers. Part labels are structural 8-bar blocks; the outro is seven bars.

## Decisions

- **Tempo:** 76 BPM, following the source tab.
- **Scope:** solo classical/fingerstyle guitar; vocals, lute, orchestra and percussion omitted.
- **Form:** no repeats; the arrangement is continuous. Section labels follow the repeated 8-bar phrases and match the full-song reference’s Intro/Verse/Chorus/Verse/Chorus/Outro layout.
- **Source length:** the linked classical-guitar cover is 2:37 and the MIDI is 2:28 at the tab’s tempo; the original soundtrack track is 3:18.
- **Metadata spelling:** the pattern file uses the ASCII spelling `Przybylowicz` for the MIDI text, while the documentation uses the correct `Przybyłowicz`.
- **Source quality:** regular user transcription, not AI-generated; checked against the official audio and the full-song reference tab.

## Cross-check

- The full-song reference is in D standard and has Intro, Verse 1, Chorus, Verse 2, Chorus and Outro markers; its section order matches this arrangement.
- The source tab’s 8-bar phrases repeat at the expected points: bars 1–4 return at 5–8, and the verse/chorus blocks follow the same harmonic shape.
- The source range 45–72 is inside the game’s 40–79 range.

## Verification

- `make verify`: 47 bars, 503 notes, 6 markers, max polyphony 4, 2:28.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 45–72; no same-string overlaps.
