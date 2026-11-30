# Secunda — Jeremy Soule

Solo guitar reduction of the *Skyrim* night theme, adapted from Joyce Leong’s piano transcription.

## At a glance

| | |
|---|---|
| Game | *The Elder Scrolls V: Skyrim* (2011) |
| Original length | 2:03 |
| Arrangement length | 1:48 |
| Tempo | 90 BPM |
| Time signature | 3/4 |
| Key | G minor |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 40–79 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`secunda.full.mid`](midi/secunda.full.mid) | 54 | 1:48 | 4 | 446 |

This song currently has one variant: the full arrangement.

## Sources

- **[Joyce Leong — Skyrim: Secunda piano transcription](https://joycemusic1.com/wp-content/uploads/2012/07/skyrim-secunda-piano-transcription.pdf)** — 52 bars of 3/4 at 90 BPM, key G minor, with a one-bar pickup.
- [Official audio](https://www.youtube.com/watch?v=VPgZFgOvJDE) — Jeremy Soule, “Secunda”, 2:03.

See [`sources/README.md`](sources/README.md) for the conversion details, checksum and caveats.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `secunda.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the four markers for the intro, two theme sections and coda.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 61 |
| Theme A | 10 | 0:18 | 188 |
| Theme B | 26 | 0:50 | 143 |
| Coda | 42 | 1:22 | 54 |

The first bar is a one-beat pickup; the MIDI places it at the end of bar 1 so the themes stay on the written barlines.

## What is included

- The complete 54-bar solo guitar arrangement.
- 446 note attacks; 15 octave displacements and 14 sustain clips at standard-tuning string conflicts, with no attacks dropped.
- Range 40–79; max five simultaneous notes; max fret 15.
- Standard tuning, no capo.

**Not included:** the original piano and ambient tail. The official track is 2:03; the arrangement follows the 52-bar piano sheet and is 1:48. The source is a community transcription, not an official score.

## Notes

- The sheet is 52 bars of 3/4 at 90 BPM in G minor, plus a one-beat pickup.
- The first eight bars of the melody were transposed up an octave to match the written register after OMR extraction.
- 15 notes are octave-displaced into MIDI 40–79; 14 sustains are clipped at string conflicts.
- The arrangement keeps the melody, bass and essential chord tones; inner piano figuration is thinned to six guitar voices.
- The official recording’s final ambient decay is omitted.

See [`transcription/notes.md`](transcription/notes.md) for conversion details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
secunda.full.mid: 54 bars, 446 notes, 4 markers, max polyphony 5, 1:48
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Secunda* is composed by Jeremy Soule for *The Elder Scrolls V: Skyrim* (Bethesda Softworks). The piano transcription is by Joyce Leong. Not affiliated with or endorsed by Bethesda Softworks, Jeremy Soule, or Joyce Leong. See the repository [`NOTICE.md`](../../../NOTICE.md).
