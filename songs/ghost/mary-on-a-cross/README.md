# Mary on a Cross — Ghost

Solo guitar adaptation of the 2019 Ghost single, built from a full-length piano sequence.

## At a glance

| | |
|---|---|
| Artist | Ghost |
| Album | *Seven Inches of Satanic Panic* (2019) |
| Original length | 4:05 |
| Arrangement length | 3:54 |
| Tempo | 130 BPM |
| Time signature | 4/4 |
| Key | G# minor |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 40–78 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`mary-on-a-cross.full.mid`](midi/mary-on-a-cross.full.mid) | 127 | 3:54 | 8 | 1,862 |

This song currently has one variant: the full arrangement.

## Sources

- **[Online Sequencer — Mary On A Cross (Piano)](https://onlinesequencer.net/5217491)** — 127-bar piano cover; track 41 carries the vocal melody and track 43 the broken-chord accompaniment.
- **[ChordLines — Mary on a Cross chords](https://www.chordlines.com/ghost/mary-on-a-cross)** — G#m, B, F#, C#m, E and D#m, used to cross-check the harmony.
- [Ghost — Mary On A Cross official audio](https://www.youtube.com/watch?v=k5mX3NkA7jM) — reference, 4:05.

See [`sources/README.md`](sources/README.md) for the conversion details and caveats.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `mary-on-a-cross.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the eight markers for the intro, verses, choruses, bridge and outro.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 104 |
| Verse 1 | 9 | 0:15 | 258 |
| Chorus 1 | 25 | 0:44 | 252 |
| Verse 2 | 41 | 1:14 | 244 |
| Chorus 2 | 57 | 1:43 | 234 |
| Bridge | 73 | 2:13 | 240 |
| Chorus 3 | 89 | 2:42 | 196 |
| Outro | 105 | 3:12 | 334 |

The section labels follow the song form.

## What is included

- The complete 127-bar solo guitar arrangement.
- 1,862 note attacks; 49 octave displacements and 5 sustain clips at standard-tuning string conflicts, with no attacks dropped.
- Range 40–78; max five simultaneous notes; max fret 14.
- Standard tuning, no capo.

**Not included:** the original vocals, drums and bass. This is a solo-guitar reduction of a community piano sequence, not an official score. The melody and broken-chord accompaniment are kept; the full band is omitted.

## Notes

- The source sequence is a 127-bar piano cover at 130 BPM; its two piano tracks were merged into one guitar part.
- 130 BPM gives 3:54; the official track is 4:05, with a longer intro/outro.
- The key is G# minor; the chord tab uses G#m, B, F#, C#m, E and D#m.
- 49 notes are octave-displaced into MIDI 40–78; 5 sustains are clipped at string conflicts.
- The melody is kept in the upper register; the broken chords are distributed across the lower strings.

See [`transcription/notes.md`](transcription/notes.md) for conversion details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
mary-on-a-cross.full.mid: 127 bars, 1862 notes, 8 markers, max polyphony 5, 3:54
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Mary on a Cross* is by Ghost, written by A Ghoul Writer, Salem Al Fakir and Vincent Pontare. The source is a community piano sequence on Online Sequencer; the chord reference is by ChordLines/Ultimate Guitar. Not affiliated with or endorsed by Ghost, Universal Music, Online Sequencer, ChordLines or Ultimate Guitar. See the repository [`NOTICE.md`](../../../NOTICE.md).
