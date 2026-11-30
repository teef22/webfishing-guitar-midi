# Promise — Akira Yamaoka

Solo guitar adaptation of the *Silent Hill 2* track, reduced from a nine-track MIDI.

## At a glance

| | |
|---|---|
| Game | *Silent Hill 2* (2001) |
| Original length | 4:39 |
| Arrangement length | 4:30 |
| Tempo | 87 BPM, with a closing ritardando |
| Time signature | 4/4 |
| Key | A minor |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 40–76 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`promise.full.mid`](midi/promise.full.mid) | 95 | 4:30 | 11 | 1,351 |

This song currently has one variant: the full arrangement.

## Sources

- **[VGMusic — Promise](https://vgmusic.com/file/6bcb3ecc0fed167ed7c1c35087703549.html)** — nine-track MIDI sequenced by **fatalM4**, 95 bars, 87 BPM with a closing ritardando. It is not an official score.
- [Official audio](https://www.youtube.com/watch?v=7M_2aAIebwo) — Akira Yamaoka, “Promise”, 4:40.

See [`sources/README.md`](sources/README.md) for the track map, checksum and caveat.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `promise.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the eleven markers for the intro, nine parts and outro.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 129 |
| Part 1 | 13 | 0:33 | 123 |
| Part 2 | 21 | 0:55 | 142 |
| Part 3 | 29 | 1:17 | 96 |
| Part 4 | 37 | 1:39 | 123 |
| Part 5 | 45 | 2:01 | 142 |
| Part 6 | 53 | 2:23 | 84 |
| Part 7 | 61 | 2:45 | 162 |
| Part 8 | 69 | 3:07 | 182 |
| Part 9 | 77 | 3:29 | 94 |
| Outro | 85 | 3:51 | 74 |

The source MIDI has no section markers. The labels are structural: a 12-bar intro, nine 8-bar parts and an 11-bar outro.

## What is included

- The complete 95-bar solo guitar arrangement.
- The MIDI’s nylon guitar, verse lead and bass combined onto one guitar.
- 1,351 note attacks; all are preserved. 77 notes are clipped at bar ends and 96 sustains at string conflicts.
- Bass notes below MIDI 40 are raised an octave.
- Range 40–76; max five simultaneous notes; max fret 12.
- Standard tuning, no capo.

**Not included:** the doubled acoustic guitar, icy guitar, strings and drums. The closing ritardando is approximated with tempo changes at bars 93, 94 and 95.

## Notes

- The source is a community MIDI, not an official tab or score. It has several guitar layers; the arrangement keeps the nylon guitar, the verse lead and the bass.
- The doubled acoustic, icy guitar, strings and drums are omitted to keep a single playable guitar line.
- The bass is transposed up an octave where it falls below the game range.
- 77 notes are clipped at bar ends and 96 sustains at string conflicts; every retained attack is preserved.
- The source tempo is 87 BPM; the closing ritardando is approximated at bars 93–95. 95 bars = 4:30; the official track is 4:39.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
promise.full.mid: 95 bars, 1,351 notes, 11 markers, max polyphony 5, 4:30
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Promise* is composed by Akira Yamaoka for *Silent Hill 2* (Konami / Team Silent). The source MIDI is sequenced by fatalM4 on VGMusic. Not affiliated with or endorsed by Konami or the source author. See the repository [`NOTICE.md`](../../../NOTICE.md).
