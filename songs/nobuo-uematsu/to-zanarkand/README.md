# To Zanarkand — Nobuo Uematsu

Solo guitar reduction of the *Final Fantasy X* theme, adapted from a complete piano MIDI.

## At a glance

| | |
|---|---|
| Game | *Final Fantasy X* (2001) |
| Original length | 3:05 |
| Arrangement length | 3:04 |
| Tempo | 90 BPM |
| Time signature | 3/4 |
| Key | E minor |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 42–79 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`to-zanarkand.full.mid`](midi/to-zanarkand.full.mid) | 92 | 3:04 | 8 | 781 |

This song currently has one variant: the full arrangement.

## Sources

- **[VGMusic — To Zanarkand](https://vgmusic.com/file/a7cc943db694449de4cdeeb5c608273b.html)** — piano MIDI sequenced by **MysticFirelizard** from [Ichigo's Sheet Music](http://ichigos.com/sheets/fi), 92 bars of 3/4, 808 notes. The MIDI is fixed at 80 BPM.
- [Official audio](https://www.youtube.com/watch?v=QQq0zv_JXEk) — Square Enix Music Channel, “Zanarkand (FINAL FANTASY X Original Soundtrack)”, 3:05.

See [`sources/README.md`](sources/README.md) for the conversion details, checksum and caveats.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `to-zanarkand.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the eight markers for the intro, themes, bridge, climax and outro.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 76 |
| Theme A | 13 | 0:24 | 123 |
| Bridge | 25 | 0:48 | 97 |
| Theme B | 37 | 1:12 | 96 |
| Theme A (reprise) | 49 | 1:36 | 122 |
| Climax | 61 | 2:00 | 94 |
| Final Theme | 73 | 2:24 | 102 |
| Outro | 85 | 2:48 | 71 |

The source has no section markers. The labels follow its repeated theme: intro, theme A, bridge, theme B, a reprise, climax, final theme and outro.

## What is included

- The complete 92-bar solo guitar arrangement.
- 781 note attacks; 27 unison duplicates are merged from the 808 source notes, and no attacks are dropped.
- 89 sustains are clipped at standard-tuning string conflicts.
- Range 42–79; max five simultaneous notes; max fret 15.
- Standard tuning, no capo.

**Not included:** the original piano and orchestration. This is a solo-guitar reduction of a community piano MIDI, not an official score. The source repeats the theme a third time with a fade-out; the MIDI ends on the final chord instead of fading.

## Notes

- The source is 92 bars of 3/4 with 808 piano notes, range 35–91.
- 87 source notes outside MIDI 40–79 are octave-folded into range; 12 more are displaced an octave to resolve string conflicts.
- 89 sustains are clipped at standard-tuning string conflicts; every attack is preserved.
- The source MIDI is fixed at 80 BPM. At 90 BPM, 92 bars of 3/4 last 3:04, matching the 3:05 official track.
- The song is in E minor.
- The source is a community transcription made from sheet music, not an official score.

See [`transcription/notes.md`](transcription/notes.md) for conversion details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
to-zanarkand.full.mid: 92 bars, 781 notes, 8 markers, max polyphony 5, 3:04
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *To Zanarkand* is composed by Nobuo Uematsu for *Final Fantasy X* (Square Enix). The piano MIDI is sequenced by MysticFirelizard from sheet music by Ichigo's Sheet Music. Not affiliated with or endorsed by Square Enix, Nobuo Uematsu, MysticFirelizard, or Ichigo's Sheet Music. See the repository [`NOTICE.md`](../../../NOTICE.md).
