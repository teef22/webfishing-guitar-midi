# Kyne’s Peace — Jeremy Soule

Solo guitar reduction of the *Skyrim* meditation, adapted from Voryn’s piano sheet.

## At a glance

| | |
|---|---|
| Game | *The Elder Scrolls V: Skyrim* (2011) |
| Original length | 3:50 |
| Arrangement length | 3:44 |
| Tempo | 60 BPM |
| Time signature | 4/4 |
| Key | G minor |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 41–79 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`kynes-peace.full.mid`](midi/kynes-peace.full.mid) | 56 | 3:44 | 5 | 352 |

This song currently has one variant: the full arrangement.

## Sources

- **[Voryn — Kyne’s Peace piano sheet](https://drive.google.com/file/d/1hejPk8ajH2RsLFehvCeMDlpbGaClTLf-/view)** — 56 bars of 4/4 at 60 BPM, key G minor.
- [Official audio](https://www.youtube.com/watch?v=LbNMvsSRThw) — Jeremy Soule, “Kyne’s Peace”, 3:50.
- [Isac Saleh — Kyne’s Peace classical guitar](https://www.youtube.com/watch?v=qdQ9rig7kug) — a guitar texture and tempo reference; the paid tab was not used.

See [`sources/README.md`](sources/README.md) for the conversion details, checksum and caveats.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `kynes-peace.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the five markers for the intro, three theme sections and outro.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 71 |
| Theme 1 | 17 | 1:04 | 60 |
| Theme 2 | 28 | 1:48 | 67 |
| Theme 3 | 41 | 2:40 | 74 |
| Outro | 49 | 3:12 | 80 |

The source has no section markers. The labels follow the sheet’s phrase structure.

## What is included

- The complete 56-bar solo guitar arrangement.
- 352 note attacks; 8 octave displacements and 3 sustain clips at standard-tuning string conflicts, with no attacks dropped.
- Range 41–79; max six simultaneous notes; max fret 15.
- Standard tuning, no capo.

**Not included:** the original choir, strings and orchestration. This is a solo-guitar reduction of a community piano sheet, not an official score.

## Notes

- The sheet is 56 bars of 4/4 at 60 BPM in G minor.
- The opening is made of sustained block chords; later sections carry the melody in the top voice.
- The first-pass OMR extraction was checked bar by bar against the sheet; two out-of-bar duplicates were merged or dropped.
- 8 notes are octave-displaced into MIDI 41–79; 3 sustains are clipped at string conflicts.
- The official recording is about 3:50; the 60 BPM sheet yields 3:44.

See [`transcription/notes.md`](transcription/notes.md) for conversion details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
kynes-peace.full.mid: 56 bars, 352 notes, 5 markers, max polyphony 6, 3:44
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Kyne’s Peace* is composed by Jeremy Soule for *The Elder Scrolls V: Skyrim* (Bethesda Softworks). The piano sheet is arranged by Voryn; the guitar reference is by Isac Saleh. Not affiliated with or endorsed by Bethesda Softworks, Jeremy Soule, Voryn, or Isac Saleh. See the repository [`NOTICE.md`](../../../NOTICE.md).
