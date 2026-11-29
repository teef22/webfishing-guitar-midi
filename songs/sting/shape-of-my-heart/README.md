# Shape of My Heart — Sting

Solo fingerstyle guitar transcription of the 1993 Sting song, based on the 150k-view Songsterr arrangement.

## At a glance

| | |
|---|---|
| Album | *Ten Summoner's Tales* (1993) |
| Original length | 4:38 |
| Arrangement length | 4:31 |
| Tempo | 85 BPM |
| Time signature | 4/4 (source has two 2/4 bars) |
| Key | F# minor |
| Tuning | EADGBE, standard |
| Capo | 2 (source shapes) |
| Game range | MIDI 42–74 sounding |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`shape-of-my-heart.full.mid`](midi/shape-of-my-heart.full.mid) | 96 | 4:31 | 11 | 1,469 |

This song currently has one variant: the full arrangement.

## Sources

- **[Songsterr — Shape Of My Heart](https://www.songsterr.com/a/wsa/fingerstyle-covers-sting-shape-of-my-heart-tab-s88531)** — a 96-bar solo nylon-guitar arrangement listed under *Fingerstyle Covers*. A regular user transcription, not AI-generated. Its metadata lists 80 BPM; the official recording runs at about 85 BPM, which is used here.
- [Official music video](https://www.youtube.com/watch?v=NlwIDxCjL-8) — Sting, “Shape of My Heart”. Used as the tempo reference; the album track is 4:38.

See [`sources/README.md`](sources/README.md) for details and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `shape-of-my-heart.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the eleven markers for practice sections.
4. The MIDI already sounds in F# minor at capo-2 pitch; no in-game capo or retuning is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 86 |
| Verse 1 | 9 | 0:22 | 122 |
| Verse 2 | 17 | 0:45 | 114 |
| Verse 3 | 25 | 1:07 | 133 |
| Verse 4 | 33 | 1:30 | 124 |
| Verse 5 | 41 | 1:52 | 171 |
| Interlude | 52 | 2:24 | 187 |
| Verse 6 | 62 | 2:52 | 114 |
| Verse 7 | 70 | 3:14 | 112 |
| Verse 8 | 78 | 3:37 | 235 |
| Outro | 91 | 4:14 | 71 |

The section names and boundaries come from the source tab. The two 2/4 transition bars (source bars 49 and 88) are padded to 4/4; the marker bars are unchanged.

## What is included

- The complete 96-bar solo fingerstyle arrangement.
- Melody and accompaniment in one guitar part.
- All 1,469 source notes; 10 same-string overlaps are clipped, with no notes dropped, folded or transposed.
- Range 42–74 sounding; max six simultaneous notes; max written fret 10 (fret 12 with the capo).
- Standard tuning with capo-2 shapes, sounding in the original F# minor.

**Not included:** vocals, bass, drums and production. The source is a solo arrangement: the album track is 4:38, the arrangement is 4:31.

## Notes

- The source tab is written with capo 2 and E-minor shapes. The stored frets are unchanged; the MIDI includes the capo transposition and sounds in F# minor.
- The tab marks 80 BPM, which appears to be an editor default. The official recording’s pulse is about 84.7 BPM, so the MIDI uses 85.
- The source has two 2/4 transition bars (49 and 88). To keep a single 4/4 meter, their final notes are held for two extra beats. This adds four beats and makes the arrangement 4:31.
- The source has 10 same-string overlaps, mostly ringing open strings and melody notes. The earlier note is clipped at the next onset; all 1,469 attacks are preserved.
- The Songsterr tab is a regular user transcription, not AI-generated.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
shape-of-my-heart.full.mid: 96 bars, 1,469 notes, 11 markers, max polyphony 6, 4:31
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Shape of My Heart* is written by Sting (Gordon Sumner) and Dominic Miller and performed by Sting. The solo arrangement is listed under *Fingerstyle Covers*. Not affiliated with or endorsed by Sting, Dominic Miller, A&M Records, or the source author. See the repository [`NOTICE.md`](../../../NOTICE.md).
