# Floral Fury — Kristofer Maddigan

Solo-guitar reduction of Cagney Carnation's theme, built from the melody, guitar and bass lines.

## At a glance

| | |
|---|---|
| Game | *Cuphead* (2017) |
| Original length | 3:45 |
| Arrangement length | 3:46 |
| Tempo | 151 BPM |
| Time signature | 4/4 |
| Key | F major / D minor |
| Tuning | EADGBE, standard |
| Game range | MIDI 40–79 |
| Arrangement | Solo guitar (melody + guitar + bass) |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`floral-fury.full.mid`](midi/floral-fury.full.mid) | 142 | 3:46 | 9 | 963 |

This song currently has one variant: the full arrangement.

## Sources

- **[Songsterr full-band tab](https://www.songsterr.com/a/wsa/kristofer-maddigan-floral-fury-cuphead-tab-s2366988)** — primary note source: Wind C melody, Elec. Guitar, 4 Str. Bass, and Wind B intro.
- [MuseScore Final Version](https://musescore.com/coxev/scores/4755466) — 141-measure full-score reference; not used as note data.
- [Ultimate Guitar Guitar Pro](https://tabs.ultimate-guitar.com/tab/misc-computer-games/cuphead-floral-fury-guitar-pro-2200943) — 3:04 arrangement; shorter than the full track, not used.
- [Pianotify short MIDI](https://pianotify.com/midi-player/fdT2G6jb/floral-fury-cuphead) — 0:50 easy piano; not used.

See [`sources/README.md`](sources/README.md) for details and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `floral-fury.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar's range** enabled.
3. Use the nine markers to practise sections.
4. No Repeat is needed for normal play.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Part 1 | 1 | 0:00 | 49 |
| Part 2 | 18 | 0:27 | 176 |
| Part 3 | 34 | 0:52 | 65 |
| Part 4 | 50 | 1:18 | 153 |
| Part 5 | 66 | 1:43 | 197 |
| Part 6 | 82 | 2:09 | 65 |
| Part 7 | 98 | 2:34 | 16 |
| Part 8 | 114 | 3:00 | 76 |
| Part 9 | 130 | 3:25 | 166 |

Part 1 is the 17-bar intro; the other parts are structural 16-bar blocks, with Part 9 at 13 bars.

## What is included

- The complete 142-bar song.
- Cornet intro, Wind C melody, guitar and bass.
- Guitar chords thinned to three notes per onset; bass raised +12.
- All notes within MIDI 40–79; max three simultaneous notes.

**Not included:** full horn section, piano, drums and the big-band texture. This is a solo-guitar reduction, not a full-band transcription.

## Notes

- Tempo 151 BPM; the source tab and the 3:45 track agree.
- The source guitar track is tuned to Eb; the MIDI preserves sounding pitches and re-fingers them on standard tuning.
- The source tab has no markers; part names are structural, not official.
- No capo.
- A few notes were octave-folded or re-voiced to fit the game range; see [`transcription/notes.md`](transcription/notes.md).

## Verification

`make verify` and `make test` cover this file. Current result:

```text
floral-fury.full.mid: 142 bars, 963 notes, 9 markers, max polyphony 3, 3:46
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Floral Fury* is composed by Kristofer Maddigan for *Cuphead* (Studio MDHR). The Songsterr tab is by `dilesttf`; the MuseScore and Ultimate Guitar references belong to their authors. Not affiliated with or endorsed by Studio MDHR or the source authors. See the repository [`NOTICE.md`](../../../NOTICE.md).
