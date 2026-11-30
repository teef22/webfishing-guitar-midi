# Fallen Kingdom — TryHardNinja / CaptainSparklez

Solo guitar adaptation of the *Minecraft* parody song, built from the full-length community sequence and chord tab.

## At a glance

| | |
|---|---|
| Game | *Minecraft* (2012 fan music video) |
| Original length | 4:06 |
| Arrangement length | 4:05 |
| Tempo | 137 BPM |
| Time signature | 4/4 |
| Key | C# minor |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 41–79 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`fallen-kingdom.full.mid`](midi/fallen-kingdom.full.mid) | 140 | 4:05 | 12 | 848 |

This song currently has one variant: the full arrangement.

## Sources

- **[Online Sequencer — Fallen Kingdom](https://onlinesequencer.net/2195130)** — full-length community sequence; track 23 carries the vocal melody and its chord loop is C#–D#–G#–Fm.
- **[Ultimate Guitar — Fallen Kingdom chords](https://tabs.ultimate-guitar.com/tab/captainsparklez/fallen-kingdom-chords-2485680)** — capo 1, C–D–G–Em chord/lyric tab used to cross-check the form.
- [CaptainSparklez — Fallen Kingdom music video](https://www.youtube.com/watch?v=I-sH53vXP2A) — reference performance, 4:06.
- [Coldplay — Viva la Vida](https://www.youtube.com/watch?v=dvgZkm1xWPE) — the original song the parody is based on.

See [`sources/README.md`](sources/README.md) for the conversion details and caveats.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `fallen-kingdom.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the twelve markers for the intro, verses, choruses, interludes, instrumental and outro.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 22 |
| Verse 1 | 8 | 0:12 | 62 |
| Interlude 1 | 17 | 0:28 | 22 |
| Verse 2 | 24 | 0:40 | 68 |
| Chorus 1 | 33 | 0:56 | 88 |
| Chorus 1 (repeat) | 45 | 1:17 | 83 |
| Interlude 2 | 56 | 1:36 | 26 |
| Verse 3 | 64 | 1:50 | 123 |
| Chorus 2 | 80 | 2:18 | 123 |
| Instrumental | 96 | 2:46 | 56 |
| Chorus 3 | 113 | 3:16 | 117 |
| Outro | 128 | 3:42 | 58 |

The song is a fan music video, not official *Minecraft* game music. The section labels follow the parody’s full form.

## What is included

- The complete 140-bar solo guitar arrangement.
- 848 note attacks; 2 sustain clips at standard-tuning string conflicts, with no attacks dropped.
- Range 41–79; max five simultaneous notes; max fret 15.
- Standard tuning, no capo.

**Not included:** the original vocals, drums and bass. This is a solo-guitar reduction of a community sequence, not an official score. The arrangement uses the vocal melody and a four-bar chord loop; the percussion and full band are omitted.

## Notes

- The melody comes from track 23 of Online Sequencer sequence 2195130; the sequence runs at 140 BPM.
- 137 BPM gives 140 bars in 4:05, matching the 4:06 CaptainSparklez video.
- The chords follow the C#–D#–G#–Fm loop confirmed by the Ultimate Guitar tab (capo 1, C–D–G–Em).
- The melody is quantized to quarter-beat positions and re-barred to 4/4.
- 2 sustains are clipped at string conflicts; every attack is preserved.
- The parody is based on Coldplay’s “Viva la Vida”; this arrangement is of the Fallen Kingdom version.

See [`transcription/notes.md`](transcription/notes.md) for conversion details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
fallen-kingdom.full.mid: 140 bars, 848 notes, 12 markers, max polyphony 5, 4:05
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Fallen Kingdom* is a *Minecraft* parody by CaptainSparklez (Jordan Maron) and TryHardNinja, based on Coldplay’s “Viva la Vida”. The sequence is a community arrangement on Online Sequencer; the chord tab is by the Ultimate Guitar contributor. Not affiliated with or endorsed by Mojang, Microsoft, CaptainSparklez, TryHardNinja, Coldplay, Online Sequencer, or Ultimate Guitar. See the repository [`NOTICE.md`](../../../NOTICE.md).
