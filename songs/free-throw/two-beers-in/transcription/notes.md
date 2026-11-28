# Transcription notes — Two Beers In

## Source

- Songsterr multi-track tab by `Alex Robinson`: 86 bars, 6/8, 113 BPM.
- Regular user transcription, not AI-generated.
- Nine tracks: six guitars, bass, `Voice Oohs` and drums.
- Guitar tuning: Eb4 Bb3 Gb3 B2 Ab2 Eb2 (fourth string tuned to B).
- Markers: Intro (1), Verse 1 (17), Chorus (33), Verse 2 (41), Chorus (57), Post-Chorus (65), Outro (73).

## Track selection

- **Intro and verses:** acoustic guitar track (track 1). It enters at source bar 9.
- **Choruses, post-chorus and outro:** overdriven lead guitar (track 6).
- **Top line:** `Voice Oohs` track, used as the vocal melody.
- **Intro bars 1–8:** the source has no guitar; the bass riff is raised one octave (+12) and used as the guitar intro.
- The other distortion/clean/jazz guitar tracks are doubled layers and were not used.

## Extraction

- Selected source events: 1,036.
- Duplicate same-pitch/same-onset events were merged (78 duplicates), leaving 958 notes.
- Range 40–68; max five simultaneous notes; max fret 8.
- No notes were dropped; only duplicate doubled notes were merged.
- Durations were clipped at bar ends; no same-string overlaps remain.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 113 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–8 | 0:00 | 81 |
| Intro Guitar | 9–16 | 0:13 | 48 |
| Verse 1 | 17–32 | 0:25 | 134 |
| Chorus 1 | 33–40 | 0:51 | 130 |
| Verse 2 | 41–56 | 1:04 | 134 |
| Chorus 2 | 57–64 | 1:29 | 130 |
| Post-Chorus | 65–72 | 1:42 | 137 |
| Outro | 73–86 | 1:55 | 164 |

The source’s Intro marker covers bars 1–16; **Intro Guitar** marks the acoustic entry at bar 9.

## Decisions

- **Tempo:** 113 BPM, following the source and the 2:16 official track.
- **Meter:** 6/8; the MIDI uses three quarter-note beats per bar.
- **Scope:** single guitar adaptation; bass, drums and doubled guitar layers omitted.
- **Intro:** the first eight source bars have no guitar, so the bass riff is raised +12 for a guitar intro instead of starting with silence.
- **Verses/choruses:** the source’s acoustic guitar for the verses and overdriven lead for the choruses and outro; the vocal line is added on top. The MIDI uses the game’s acoustic-guitar program for both.
- **Tuning:** the source tuning is preserved in the pattern data, but the MIDI stores sounding pitches. The source’s low open string is not used; range is 40–68.
- **Source quality:** regular user transcription, not AI-generated. The separate AI “new structure” tab was not used.

## Cross-check

- The original track is 2:16; the arrangement is 2:17 at 113 BPM.
- The source markers and bar counts match the 86-bar tab.
- The first eight bars are the source’s guitar-free intro; the adapted bass riff fills them.
- The AI alternate tab was checked only for structure; its notes and tuning were not used.

## Verification

- `make verify`: 86 bars, 958 notes, 8 markers, max polyphony 5, 2:17.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 40–68; no same-string overlaps.
