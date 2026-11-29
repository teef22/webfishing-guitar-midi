# Fields of Gold — Sting

Solo fingerstyle guitar transcription of the 1993 Sting song, derived from a community solo-guitar MIDI.

## At a glance

| | |
|---|---|
| Album | *Ten Summoner's Tales* (1993) |
| Original length | 3:42 |
| Arrangement length | 3:32 |
| Tempo | 104 BPM |
| Time signature | 4/4 |
| Key | B minor |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 43–74 |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`fields-of-gold.full.mid`](midi/fields-of-gold.full.mid) | 92 | 3:32 | 11 | 962 |

This song currently has one variant: the full arrangement.

## Sources

- **[MidiFind — Sting: Fields of Gold (3)](https://midifind.com/files/s/sting/sting_fields_of_gold_3/1744-1-0-57188)** — an anonymous community MIDI: one solo steel-guitar track, 92 bars, 4/4, 962 notes. It is not an official score and has no author metadata. Its 110 BPM is a fast playback tempo; the official recording and the MIDI onsets align at 104 BPM, which is used here.
- [Ultimate Guitar — Fields of Gold (Tab)](https://tabs.ultimate-guitar.com/tab/sting/fields_of_gold_tabs_84265) — full-song community tab by Luis Ferreira. Used to confirm the B-minor key and the strophic form; not used as note data.
- [Official music video](https://www.youtube.com/watch?v=KLVq0IAzh1A) — Sting, “Fields of Gold”. Used as the tempo reference; the album track is 3:42.

See [`sources/README.md`](sources/README.md) for details, the source checksum and the caveat.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `fields-of-gold.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the eleven markers for practice sections.
4. No capo or alternate tuning is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 58 |
| Part 1 | 9 | 0:18 | 85 |
| Part 2 | 17 | 0:36 | 87 |
| Part 3 | 25 | 0:55 | 86 |
| Part 4 | 33 | 1:13 | 84 |
| Part 5 | 41 | 1:32 | 81 |
| Part 6 | 49 | 1:50 | 83 |
| Part 7 | 57 | 2:09 | 99 |
| Part 8 | 65 | 2:27 | 87 |
| Part 9 | 73 | 2:46 | 91 |
| Outro | 81 | 3:04 | 121 |

The source MIDI has no section markers. The labels are structural 8-bar blocks, with the first 8 bars as Intro and the last 12 as Outro; they are not lyric labels.

## What is included

- The complete 92-bar solo fingerstyle arrangement.
- All 962 source notes; no notes were dropped, folded or transposed.
- Range 43–74; max five simultaneous notes; max fret 11.
- Standard tuning, no capo.

**Not included:** vocals, bass, drums and production. The source is a solo-guitar MIDI: the album track is 3:42, the arrangement is 3:32.

## Notes

- The source is an anonymous community MIDI, not an official tab or score. It was checked for range, polyphony, string conflicts and tempo before use.
- The MIDI has no string or fret data. The fingering was reconstructed for standard tuning, using open strings and low positions where possible; the highest fret is 11.
- The source marks 110 BPM, which is too fast. The official recording’s pulse is about 103.4 BPM, and the MIDI onsets align at 104 BPM; the MIDI uses 104.
- The source has no section markers. The 8-bar labels are structural, not lyric-verified; the song is strophic over Bm–G–D–A.
- The source MIDI is a dedicated solo steel-guitar arrangement; the original vocal, bass and drums are not included.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
fields-of-gold.full.mid: 92 bars, 962 notes, 11 markers, max polyphony 5, 3:32
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Fields of Gold* is written and performed by Sting. The source MIDI is an anonymous community upload on MidiFind.com. Not affiliated with or endorsed by Sting, A&M Records, or the source author. See the repository [`NOTICE.md`](../../../NOTICE.md).
