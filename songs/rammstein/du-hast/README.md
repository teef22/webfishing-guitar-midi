# Du Hast — Rammstein

Solo fingerstyle guitar transcription of the 1997 Rammstein song, based on a condensed acoustic cover.

## At a glance

| | |
|---|---|
| Album | *Sehnsucht* (1997) |
| Original length | 3:54 |
| Arrangement length | 3:08 |
| Tempo | 120 BPM |
| Time signature | 4/4 |
| Key | E minor (source; original in D minor with drop-tuned guitars) |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 40–72 |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`du-hast.full.mid`](midi/du-hast.full.mid) | 94 | 3:08 | 12 | 1,240 |

This song currently has one variant: the full arrangement.

## Sources

- **[Songsterr — Du Hast (Fingerstyle)](https://www.songsterr.com/a/wsa/rammstein-du-hast-fingerstyle-tab-s456677)** — primary solo steel-guitar arrangement by `feuer`, 2019. A regular user transcription, not AI-generated.
- [Full-band reference](https://www.songsterr.com/a/wsa/rammstein-du-hast-tab-s13984) — community multi-track tab; used to confirm the tempo and form, not as note data.
- [Official audio](https://www.youtube.com/watch?v=KRRoQkkwuJE) — Rammstein, “Du hast”, 3:54.

See [`sources/README.md`](sources/README.md) for details and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `du-hast.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the 12 markers for the theme, verses, choruses, bridges and outro.
4. No capo or alternate tuning is needed in-game.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 144 |
| Guitar Theme 1 | 5 | 0:08 | 98 |
| Verse 1 | 13 | 0:24 | 152 |
| Guitar Theme 2 | 29 | 0:56 | 99 |
| Verse 2 | 37 | 1:12 | 89 |
| Chorus 1 | 45 | 1:28 | 137 |
| Post Chorus | 53 | 1:44 | 92 |
| Bridge 1 | 61 | 2:00 | 47 |
| Verse 3 | 69 | 2:16 | 89 |
| Bridge 2 | 77 | 2:32 | 136 |
| Chorus 2 | 85 | 2:48 | 137 |
| Outro | 93 | 3:04 | 20 |

The section names follow the source markers, with an added Intro marker for the unmarked opening.

## What is included

- The complete 94-bar solo fingerstyle arrangement.
- All 1,240 notes after expanding the first verse’s repeats.
- Range 40–72; max four simultaneous notes; max fret 9.
- Standard tuning, no capo.

**Not included:** the original distorted guitars, vocals, bass, drums and industrial production. This is a clean acoustic adaptation of the riff and song form.

## Notes

- The source tab is a condensed fingerstyle cover: 86 source bars, expanded to 94 with the first verse’s repeats. It runs 3:08 versus the 3:54 original.
- The source has two 4-bar phrases in the first verse, each marked repeat twice; the MIDI expands both.
- The source arrangement is in E minor, standard tuning. The original Rammstein recording uses drop-tuned distorted guitars and is in D minor.
- This is a riff-driven acoustic arrangement, not a timbre-faithful Rammstein transcription.
- The primary arrangement is a regular user transcription, not AI-generated.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
du-hast.full.mid: 94 bars, 1240 notes, 12 markers, max polyphony 4, 3:08
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Du Hast* is written and performed by Rammstein. The solo arrangement is by `feuer`; the full-band reference belongs to its contributors. Not affiliated with or endorsed by Rammstein or the source authors. See the repository [`NOTICE.md`](../../../NOTICE.md).
