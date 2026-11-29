# Transcription notes — Du Hast

## Source

- Songsterr solo steel-guitar arrangement by `feuer`: 86 source bars, 4/4.
- Regular user transcription, not AI-generated.
- Standard tuning, no capo; written range 40–72; max four notes at once; max
  fret 9.
- Source tempo: 120 BPM.
- Markers: Guitar Theme, Verse, Guitar Theme, Verse, Chorus, Post Chorus,
  Bridge, Verse, Bridge, Chorus, Outro.
- The first verse has two 4-bar phrases, each repeated twice.
- Raw notes: 1,164.

## Repeats and duration

- The first verse’s bars 13–16 and 17–20 are each marked repeat twice.
- The arrangement expands both repeats, adding 8 bars and 76 notes.
- Expanded: 94 bars, 1,240 notes, 3:08 at 120 BPM.
- The source is a condensed cover; the original Rammstein track is 3:54.

## Key and tuning

- The source arrangement is in E minor, standard tuning.
- The original recording uses drop-tuned distorted guitars and is in D minor.
- This transcription follows the standard-tuning cover; it does not reproduce
  the original guitar timbre.

## Extraction

- All 1,240 expanded notes are used; no notes were dropped or transposed.
- Range 40–72; max four simultaneous notes; max fret 9.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 120 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–4 | 0:00 | 144 |
| Guitar Theme 1 | 5–12 | 0:08 | 98 |
| Verse 1 | 13–28 | 0:24 | 152 |
| Guitar Theme 2 | 29–36 | 0:56 | 99 |
| Verse 2 | 37–44 | 1:12 | 89 |
| Chorus 1 | 45–52 | 1:28 | 137 |
| Post Chorus | 53–60 | 1:44 | 92 |
| Bridge 1 | 61–68 | 2:00 | 47 |
| Verse 3 | 69–76 | 2:16 | 89 |
| Bridge 2 | 77–84 | 2:32 | 136 |
| Chorus 2 | 85–92 | 2:48 | 137 |
| Outro | 93–94 | 3:04 | 20 |

The section names follow the source markers; Intro is added for the unmarked
opening.

## Decisions

- **Source:** use the dedicated standard-tuning fingerstyle cover rather than
  the distorted full-band tab.
- **Repeats:** expand the source’s two first-verse repeats, as marked.
- **Tempo:** 120 BPM, following the source and the original.
- **Key/tuning:** keep the source’s E-minor standard-tuning arrangement; the
  original is D minor with drop-tuned guitars.
- **Scope:** solo fingerstyle guitar; distorted guitars, vocals, bass, drums
  and production are omitted.
- **Source quality:** regular user transcription, not AI-generated.
- **Caveat:** this is a condensed, riff-driven acoustic cover, not a
  timbre-faithful Rammstein transcription.

## Cross-check

- The source is 86 bars; expanded to 94 bars with the marked repeats.
- 94 bars at 120 BPM = 3:08; the original is 3:54.
- The full-band reference confirms the 120 BPM tempo and the overall form.
- The sounding range 40–72 is inside the game’s 40–79 range.
- All 1,240 expanded notes are preserved.
- No same-string overlaps or bar-boundary crossings remain.

## Verification

- `make verify`: 94 bars, 1,240 notes, 12 markers, max polyphony 4, 3:08.
- `make test`: structure, marker, repeat-expansion, pitch-range, time-signature
  and generated-file checks.
- All notes are within 40–72; max fret 9.
