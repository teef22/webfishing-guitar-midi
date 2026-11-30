# Neon Lights — Demi Lovato

Solo fingerstyle guitar cover of the 2013 single, reduced from a full-length backing-track MIDI. The source includes the chorus lead synth and the complete chord/bass arrangement; its verse vocal line is not present.

## At a glance

| | |
|---|---|
| Album | *Demi* (2013) |
| Original length | 3:53 |
| Arrangement length | 3:50 |
| Tempo | 125 BPM |
| Time signature | 4/4 |
| Key | A major |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 40–78 |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`neon-lights.full.mid`](midi/neon-lights.full.mid) | 120 | 3:50 | 8 | 790 |

This song currently has one variant: the full arrangement.

## Sources

- **[MidisFree — Demi Lovato: Neon Lights.mid](https://midisfree.com/download/demi-lovato-neon-lights-mid/)** — a 120-bar backing-track MIDI at 125 BPM. Its text credits the programming to **rj acquin**. It is not an official score.
- [Official audio](https://www.youtube.com/watch?v=KgENp3WX11I) — Demi Lovato, “Neon Lights”, 3:53. Used for the form and tempo reference.

See [`sources/README.md`](sources/README.md) for the track map, checksum and caveat.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `neon-lights.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the eight markers for practice sections.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 44 |
| Part 1 | 11 | 0:19 | 74 |
| Part 2 | 27 | 0:50 | 179 |
| Part 3 | 43 | 1:21 | 90 |
| Part 4 | 59 | 1:51 | 110 |
| Part 5 | 75 | 2:22 | 140 |
| Part 6 | 91 | 2:53 | 69 |
| Outro | 107 | 3:24 | 84 |

The source MIDI has no section markers. The labels are structural: a 10-bar intro, six 16-bar parts and a 14-bar outro.

## What is included

- The complete 120-bar solo fingerstyle arrangement.
- The MIDI’s lead synth, piano harmony and bass combined onto one guitar.
- 790 note attacks; all are preserved. Four harmony notes are omitted at dense overlaps, and 19 sustains are clipped at bar ends or string conflicts.
- Range 40–78; max six simultaneous notes; max fret 14.
- Standard tuning, no capo.

**Not included:** vocals, drums and percussion. The source is a backing-track MIDI: the chorus lead synth is present, but the verse vocal melody is not.

## Notes

- The source is a community backing-track MIDI, not an official tab or score. Its lead synth enters at the chorus; the verse sections are chord-based.
- The MIDI has melody, harmony and bass tracks; the two channel-9 tracks are drums/percussion and are omitted.
- Melody notes above MIDI 79 are lowered an octave to fit the game range; harmony notes below 40 are raised an octave.
- Four harmony notes are omitted where seven notes overlapped; 19 sustains are clipped. Every retained attack is preserved.
- The source tempo is 125 BPM. 120 bars = 3:50; the single is 3:53.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
neon-lights.full.mid: 120 bars, 790 notes, 8 markers, max polyphony 6, 3:50
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Neon Lights* is performed by Demi Lovato, from *Demi* (2013); it was written by Demi Lovato, Ryan Tedder, Noel Zancanella, Mario Marchetti and Tiffany Vartanyan. The source MIDI is programmed by rj acquin. Not affiliated with or endorsed by Demi Lovato, Hollywood Records, or the source author. See the repository [`NOTICE.md`](../../../NOTICE.md).
