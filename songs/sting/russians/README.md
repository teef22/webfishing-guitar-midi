# Russians — Sting

Solo fingerstyle guitar transcription of Sting’s 1985 anti-nuclear-war song, reduced from a full-length karaoke MIDI.

## At a glance

| | |
|---|---|
| Album | *The Dream of the Blue Turtles* (1985) |
| Original length | 3:58 |
| Arrangement length | 4:00 |
| Tempo | 98 BPM |
| Time signature | 4/4 |
| Key | C minor (written A minor, capo 3) |
| Tuning | EADGBE, standard |
| Capo | 3 (written shapes) |
| Game range | MIDI 43–79 sounding |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`russians.full.mid`](midi/russians.full.mid) | 98 | 4:00 | 12 | 840 |

This song currently has one variant: the full arrangement.

## Sources

- **[BitMidi — Russians.mid](https://bitmidi.com/russians-mid)** — a 98-bar community karaoke MIDI with melody, harmony and bass tracks. The duplicate format-0 file credits the karaoke to **Alexandre LE KIM**. It is not an official score and has no guitar track.
- [Official music video](https://www.youtube.com/watch?v=wHylQRVN2Qs) — Sting, “Russians”. Used for the form and tempo reference; the single is 3:58.

See [`sources/README.md`](sources/README.md) for the reduction details, checksum and caveat.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `russians.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the twelve markers for practice sections.
4. The MIDI already sounds in C minor; no in-game capo is needed. The written shapes use capo 3 with A-minor forms.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 9 |
| Part 1 | 3 | 0:04 | 90 |
| Part 2 | 11 | 0:24 | 82 |
| Part 3 | 19 | 0:44 | 80 |
| Part 4 | 27 | 1:03 | 82 |
| Part 5 | 35 | 1:23 | 59 |
| Part 6 | 43 | 1:42 | 57 |
| Part 7 | 51 | 2:02 | 80 |
| Part 8 | 59 | 2:22 | 79 |
| Part 9 | 67 | 2:41 | 40 |
| Part 10 | 75 | 3:01 | 76 |
| Outro | 83 | 3:20 | 106 |

The source has no section markers. The labels are structural: a 2-bar intro, ten 8-bar parts and a 16-bar outro. They are not lyric labels, although the source MIDI includes the full lyrics.

## What is included

- The complete 98-bar solo fingerstyle arrangement.
- Melody, harmony, bass and fills combined onto one guitar.
- 840 note attacks; all are preserved. 93 sustains are clipped at bar ends or where two parts competed for the same string.
- Range 43–79; max four simultaneous notes after clipping; max written fret 14.
- Written with A-minor shapes and capo 3, sounding in the original C minor.

**Not included:** vocals, drums and production. The source is a karaoke MIDI: the single is 3:58, the arrangement is 4:00.

## Notes

- The source is a community karaoke MIDI, not an official tab or score. It has no guitar track; the solo reduction combines its melody, harmony, bass and fills.
- Track 3 of the source duplicates and ornaments the melody, so it was not used; track 1 carries the melody, track 2 the harmony, track 4 the bass and track 5 the fills.
- The 14 low F2 bass notes are raised an octave to F3 for capo-3 playability. Melody notes above MIDI 79 are lowered an octave to fit the game range.
- 93 sustained notes are clipped at bar ends or where two parts competed for the same string. Every attack is preserved.
- The source is notated at 98 BPM; its 98-bar form runs 4:00, close to the 3:58 single. The official recording’s pulse is around 116 BPM (58 half-time), but the karaoke is a re-barred cover, and 98 BPM preserves its complete form.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
russians.full.mid: 98 bars, 840 notes, 12 markers, max polyphony 4, 4:00
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Russians* is written and performed by Sting, from *The Dream of the Blue Turtles* (1985). The karaoke MIDI is credited to Alexandre LE KIM. Not affiliated with or endorsed by Sting, A&M Records, or the karaoke author. See the repository [`NOTICE.md`](../../../NOTICE.md).
