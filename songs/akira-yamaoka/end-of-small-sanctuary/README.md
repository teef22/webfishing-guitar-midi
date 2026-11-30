# End of Small Sanctuary — Akira Yamaoka

Solo guitar adaptation of the *Silent Hill 3* track, reduced from a six-track MIDI.

## At a glance

| | |
|---|---|
| Game | *Silent Hill 3* (2003) |
| Original length | 1:42 |
| Arrangement length | 1:42 |
| Tempo | 89 BPM |
| Time signature | 4/4 |
| Key | D# minor (E♭ minor) |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 47–75 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`end-of-small-sanctuary.full.mid`](midi/end-of-small-sanctuary.full.mid) | 38 | 1:42 | 5 | 389 |

This song currently has one variant: the full arrangement.

## Sources

- **[VGMusic — End of Small Sanctuary](https://vgmusic.com/file/7983535291cd97f1f5cfaa7e149a057c.html)** — six-track MIDI uploaded by **KioKi**, 38 bars, 89 BPM. It is not an official score.
- [Official audio](https://www.youtube.com/watch?v=cADH06lKVNA) — Akira Yamaoka, “End of Small Sanctuary”, 1:43.

See [`sources/README.md`](sources/README.md) for the track map, checksum and caveat.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `end-of-small-sanctuary.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the five markers for the intro, three parts and outro.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 67 |
| Part 1 | 9 | 0:21 | 120 |
| Part 2 | 17 | 0:43 | 82 |
| Part 3 | 25 | 1:04 | 72 |
| Outro | 33 | 1:26 | 48 |

The source MIDI has no section markers. The labels are structural 8-bar blocks, with a 6-bar outro.

## What is included

- The complete 38-bar solo guitar arrangement.
- The MIDI’s Guitar 1 rhythm part and Guitar 2 lead combined onto one guitar.
- The two guitar tracks combine to 397 notes; eight are omitted at bars 9, 11, 13 and 15 (four top chord notes and four low B2 notes), leaving 389.
- All 389 retained attacks are preserved; 71 sustains are clipped at string conflicts.
- Range 47–75; max five simultaneous notes; max fret 11.
- Standard tuning, no capo.

**Not included:** Guitar 3, drums and reverse cymbal. The source tab is written in E♭ tuning; the MIDI stores sounding pitches, and this arrangement is reconstructed for standard tuning.

## Notes

- The source is a community MIDI, not an official tab or score. Guitar 1 carries the rhythm; Guitar 2 carries the lead.
- Four top chord notes are omitted where the chord and lead exceeded the four available low strings.
- 71 sustains are clipped where two parts competed for the same string; every retained attack is preserved.
- The source tab uses E♭ tuning (down a semitone). The arrangement uses the same sounding pitches in standard tuning, so no retuning is needed in the game.
- The source tempo is 89 BPM; 38 bars = 1:42.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
end-of-small-sanctuary.full.mid: 38 bars, 389 notes, 5 markers, max polyphony 5, 1:42
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *End of Small Sanctuary* is composed by Akira Yamaoka for *Silent Hill 3* (Konami / Team Silent). The source MIDI is uploaded by KioKi on VGMusic. Not affiliated with or endorsed by Konami or the source author. See the repository [`NOTICE.md`](../../../NOTICE.md).
