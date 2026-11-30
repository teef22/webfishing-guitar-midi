# Gwyn, Lord of Cinder — Motoi Sakuraba

Solo guitar adaptation of the *Dark Souls* theme, reduced from Isac Saleh’s open-tuning arrangement.

## At a glance

| | |
|---|---|
| Game | *Dark Souls* (2011) |
| Original length | 3:38 |
| Arrangement length | 3:38 |
| Tempo | 89 BPM |
| Time signature | 3/4 |
| Key | A minor |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 45–79 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`gwyn-lord-of-cinder.full.mid`](midi/gwyn-lord-of-cinder.full.mid) | 108 | 3:38 | 9 | 879 |

This song currently has one variant: the full arrangement.

## Sources

- **[Ultimate Guitar — Gwyn, Lord of Cinder](https://tabs.ultimate-guitar.com/tab/misc-computer-games/dark-souls-gwyn-lord-of-cinder-tabs-2135735)** — solo arrangement by **Isac Saleh**, written in open Cmaj9/E tuning (EBDGCE) with capo 5, 108 bars of 3/4.
- [Reference audio](https://www.youtube.com/watch?v=3bqLGebDRIY) — Motoi Sakuraba, “Gwyn, Lord of Cinder”, 3:38.

See [`sources/README.md`](sources/README.md) for the conversion details, checksum and caveat.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `gwyn-lord-of-cinder.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the nine markers for the intro, seven parts and outro.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 117 |
| Part 1 | 13 | 0:24 | 116 |
| Part 2 | 25 | 0:48 | 122 |
| Part 3 | 37 | 1:12 | 94 |
| Part 4 | 49 | 1:37 | 88 |
| Part 5 | 61 | 2:01 | 93 |
| Part 6 | 73 | 2:25 | 78 |
| Part 7 | 85 | 2:49 | 92 |
| Outro | 97 | 3:14 | 79 |

The source tab has no section markers. The labels are structural 12-bar blocks.

## What is included

- The complete 108-bar solo guitar arrangement.
- 879 note attacks; all are preserved. 109 sustains are clipped at standard-tuning string conflicts.
- Range 45–79; max four simultaneous notes; max fret 15.
- Standard tuning, no capo.

**Not included:** the original piano and strings. This is a solo-guitar adaptation of Isac Saleh’s guitar arrangement, not a piano transcription.

## Notes

- The source tab is written in open Cmaj9/E tuning (EBDGCE) with capo 5. The MIDI uses the same sounding pitches, reconstructed for standard tuning with no capo.
- The tab’s six-slot grid is quantized to eighth notes; on-beat notes are held one beat, off-beat notes half a beat.
- 109 sustains are clipped at standard-tuning string conflicts; every attack is preserved.
- The tab has 108 bars of 3/4. At 89 BPM that is 3:38, matching the reference track.
- The song is in A minor.

See [`transcription/notes.md`](transcription/notes.md) for conversion details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
gwyn-lord-of-cinder.full.mid: 108 bars, 879 notes, 9 markers, max polyphony 4, 3:38
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Gwyn, Lord of Cinder* is composed by Motoi Sakuraba for *Dark Souls* (FromSoftware / Namco Bandai). The solo arrangement is by Isac Saleh. Not affiliated with or endorsed by FromSoftware, Namco Bandai, or the arranger. See the repository [`NOTICE.md`](../../../NOTICE.md).
