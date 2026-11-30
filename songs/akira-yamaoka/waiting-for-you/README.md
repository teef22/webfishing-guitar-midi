# Waiting for You — Akira Yamaoka

Solo guitar adaptation of the *Silent Hill 4: The Room* track, reduced from an eight-track MIDI.

## At a glance

| | |
|---|---|
| Game | *Silent Hill 4: The Room* (2004) |
| Original length | 6:20 |
| Arrangement length | 5:37 |
| Tempo | 95 BPM |
| Time signature | 2/4 |
| Key | D# minor (E♭ minor) |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 42–78 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`waiting-for-you.full.mid`](midi/waiting-for-you.full.mid) | 267 | 5:37 | 8 | 3,401 |

This song currently has one variant: the full arrangement.

## Sources

- **[MidiFind — Yamaoka Akira: Waiting for You](https://midifind.com/files/x/yamaoka_akira/yamaoka_akira_waiting_for_you/1932-1-0-63972)** — an eight-track community MIDI, 267 bars of 2/4 at 95 BPM. It is not an official score.
- [Reference audio](https://www.youtube.com/watch?v=XF3xCifQ290) — “Waiting for You”, 6:20, with vocals by Mary Elizabeth McGlynn.

See [`sources/README.md`](sources/README.md) for the track map, checksum and caveat.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `waiting-for-you.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the eight markers for the intro, six parts and outro.
4. Standard tuning, no capo is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 329 |
| Part 1 | 28 | 0:34 | 70 |
| Part 2 | 60 | 1:14 | 315 |
| Part 3 | 92 | 1:54 | 420 |
| Part 4 | 124 | 2:35 | 437 |
| Part 5 | 156 | 3:15 | 500 |
| Part 6 | 188 | 3:56 | 608 |
| Outro | 220 | 4:36 | 722 |

The source MIDI has no section markers. The labels are structural: a 27-bar intro, six 32-bar parts and a 48-bar outro.

## What is included

- The complete 267-bar solo guitar arrangement.
- The main Guitar 3 rhythm, the lead/solo line, the vocal melody and the bass combined onto one guitar.
- 3,401 note attacks; all are preserved. One seven-note overlap and 154 sustains are clipped at string conflicts.
- Bass notes below MIDI 40 are raised an octave; lead notes above 79 are lowered.
- Range 42–78; max six simultaneous notes; max fret 14.
- Standard tuning, no capo.

**Not included:** the Vocal pad, Guitar 1/2 and drums. The source tab is written in E♭ tuning; the MIDI stores sounding pitches, and this arrangement is reconstructed for standard tuning.

## Notes

- The source is a community MIDI, not an official tab or score. Guitar 3 carries the main rhythm; the Intro + Solo + Outro track carries the lead; Sing carries the vocal melody; Bass fills the low register.
- The Vocal pad, Guitar 1/2 and drums are omitted to keep one playable guitar line.
- One seven-note overlap and 154 sustains are clipped at string conflicts; every retained attack is preserved.
- The source tab uses E♭ tuning (down a semitone). The arrangement uses the same sounding pitches in standard tuning, so no retuning is needed in the game.
- The source tempo is 95 BPM; 267 bars of 2/4 = 5:37. The full track is 6:20.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
waiting-for-you.full.mid: 267 bars, 3,401 notes, 8 markers, max polyphony 6, 5:37
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Waiting for You* is composed by Akira Yamaoka for *Silent Hill 4: The Room* (Konami / Team Silent), with vocals by Mary Elizabeth McGlynn. The source MIDI is a community file on MidiFind. Not affiliated with or endorsed by Konami or the source author. See the repository [`NOTICE.md`](../../../NOTICE.md).
