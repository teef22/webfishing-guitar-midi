# Snake Eater — Norihiko Hibino

Solo guitar adaptation of the *Metal Gear Solid 3: Snake Eater* theme, combining the guitar part with the vocal melody.

## At a glance

| | |
|---|---|
| Game | *Metal Gear Solid 3: Snake Eater* (2004) |
| Original length | 2:57 |
| Arrangement length | 2:51 |
| Tempo | 90 BPM |
| Time signature | 4/4 |
| Tuning | EADGBE, standard |
| Game range | MIDI 42–76 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`snake-eater.full.mid`](midi/snake-eater.full.mid) | 64 | 2:51 | 6 | 1,873 |

This song currently has one variant: the full arrangement.

## Sources

- **[Songsterr — Snake Eater](https://www.songsterr.com/a/wsa/cynthia-harrell-snake-eater-metal-gear-solid-tab-s381874)** — primary multi-track tab by `Samuel Correns`. A regular user transcription, not AI-generated.
- [Official audio](https://www.youtube.com/watch?v=m2OR_JaXDaM) — Cynthia Harrell, “Snake Eater”, 2:57.
- AI guitar arrangements on Songsterr were checked but not used as note data.

See [`sources/README.md`](sources/README.md) for details and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `snake-eater.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the six markers for practice sections.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 8 |
| Verse 1 | 6 | 0:13 | 76 |
| Chorus 1 | 18 | 0:45 | 749 |
| Verse 2 | 34 | 1:28 | 327 |
| Chorus 2 | 43 | 1:52 | 691 |
| Outro | 59 | 2:35 | 22 |

The source markers are Intro, Verse 1, Chorus, Verse 2, Chorus and Outro; the two choruses are numbered here.

## What is included

- The complete 64-bar arrangement.
- The source’s overdriven guitar part plus the alto-sax vocal line.
- 1,873 notes after merging; range 42–76; max six simultaneous notes.
- Standard tuning, no capo.

**Not included:** bass, drums, orchestra, choir and piano. The multitrack source has 11 tracks; only the guitar and vocal lines are used.

## Notes

- The source has a five-bar intro at 103 BPM and the main body at 90 BPM. This arrangement uses 90 BPM throughout, so the intro is slightly slower than the original.
- Source bar 42 is in 2/4. It is represented as a 4/4 bar with the final vocal note held to fill the bar.
- The source’s guitar part is dense and doubled. The vocal melody is prioritised; 305 repeated inner guitar notes were omitted so the result stays within six strings.
- The primary Songsterr tab is a regular user transcription, not AI-generated. AI guitar arrangements were not used.
- The official track is 2:57; this arrangement is 2:51 at 90 BPM.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
snake-eater.full.mid: 64 bars, 1873 notes, 6 markers, max polyphony 6, 2:51
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Snake Eater* is written by Norihiko Hibino for *Metal Gear Solid 3: Snake Eater* (Konami) and performed by Cynthia Harrell; the game’s score is by Harry Gregson-Williams. The Songsterr tab is by `Samuel Correns`. Not affiliated with or endorsed by Konami or the source authors. See the repository [`NOTICE.md`](../../../NOTICE.md).
