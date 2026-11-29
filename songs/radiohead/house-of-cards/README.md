# House of Cards — Radiohead

Solo fingerstyle guitar transcription of the 2007 *In Rainbows* song, reduced from a full-band MIDI.

## At a glance

| | |
|---|---|
| Album | *In Rainbows* (2007) |
| Original length | 5:28 |
| Arrangement length | 5:17 |
| Tempo | 112 BPM |
| Time signature | 4/4 |
| Key | F major |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 43–75 |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`house-of-cards.full.mid`](midi/house-of-cards.full.mid) | 148 | 5:17 | 10 | 2,720 |

This song currently has one variant: the full arrangement.

## Sources

- **[RPPFM — Radiohead MIDI](https://www.rppmf.com/radiohead.htm)** — full-band MIDI of “House of Cards”, 148 bars, 111.72 BPM. Its text credits the sequence to a ProTab by **Rockettoalgeria**. It is not an official score.
- [Official music video](https://www.youtube.com/watch?v=8nTFjVm9sTQ) — Radiohead, “House of Cards”. Used for the form and tempo reference.

See [`sources/README.md`](sources/README.md) for the track map, checksum and caveat.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `house-of-cards.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the ten markers for practice sections.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 147 |
| Part 1 | 9 | 0:17 | 241 |
| Part 2 | 25 | 0:51 | 335 |
| Part 3 | 41 | 1:25 | 310 |
| Part 4 | 57 | 2:00 | 271 |
| Part 5 | 73 | 2:34 | 333 |
| Part 6 | 89 | 3:08 | 309 |
| Part 7 | 105 | 3:42 | 285 |
| Part 8 | 121 | 4:17 | 280 |
| Outro | 137 | 4:51 | 209 |

The source MIDI has no section markers. The labels are structural: an 8-bar intro, eight 16-bar parts and a 12-bar outro.

## What is included

- The complete 148-bar solo fingerstyle arrangement.
- The MIDI’s Guitar 1 chord pattern plus the sparse Melody and E-Bow lines.
- 2,720 note attacks; all are preserved. 61 sustains are clipped at bar ends or where parts competed for the same string.
- Two melody notes at bars 56 and 103 are omitted where they conflict with the guitar chord.
- Range 43–75; max five simultaneous notes; max fret 11.
- Standard tuning, no capo.

**Not included:** vocals, bass, choir and percussion. The source is a full-band MIDI: the album is 5:28, the arrangement is 5:17.

## Notes

- The source is a community full-band MIDI, not an official tab or score. The Guitar 1 track carries the main chord pattern; the Melody and E-Bow tracks add sparse top lines.
- The source tab uses Drop D tuning with a capo at fret 3. The MIDI stores the sounding pitches, and this arrangement is reconstructed for standard tuning with no capo.
- Very short MIDI notes (0.025 beat) are lengthened to 0.1 beat so they sound on the guitar; all attacks remain.
- 61 sustains are clipped at bar ends or where two parts competed for the same string.
- The source tempo is 111.72 BPM; the MIDI uses 112 BPM. 148 bars = 5:17; the album is 5:28.
- Bass, choir and percussion are omitted; the guitar’s low notes cover the bass.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
house-of-cards.full.mid: 148 bars, 2,720 notes, 10 markers, max polyphony 5, 5:17
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *House of Cards* is written and performed by Radiohead (Thom Yorke, Jonny Greenwood, Ed O’Brien, Colin Greenwood, Philip Selway), from *In Rainbows* (2007). The source MIDI sequence is credited to Rockettoalgeria. Not affiliated with or endorsed by Radiohead, XL Recordings, or the source author. See the repository [`NOTICE.md`](../../../NOTICE.md).
