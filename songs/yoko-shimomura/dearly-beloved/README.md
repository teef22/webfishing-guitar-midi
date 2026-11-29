# Dearly Beloved — Yoko Shimomura

Solo fingerstyle guitar transcription of the *Kingdom Hearts* theme.

## At a glance

| | |
|---|---|
| Game | *Kingdom Hearts* (2002) |
| Original length | 1:13 |
| Arrangement length | 1:58 |
| Tempo | 57 BPM |
| Time signature | 4/4 |
| Key | C minor |
| Tuning | Drop D (DADGBE) + capo 6 |
| Game range | MIDI 44–79 sounding |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`dearly-beloved.full.mid`](midi/dearly-beloved.full.mid) | 28 | 1:58 | 5 | 253 |

This song currently has one variant: the full arrangement.

## Sources

- **[Songsterr — Dearly Beloved Sourpls](https://www.songsterr.com/a/wsa/yoko-shimomura-dearly-beloved-sourpls-acoustic-guitar-tab-s404156)** — primary 28-bar nylon-guitar arrangement by `Pog Champ`. A regular user transcription, not AI-generated.
- [William Saffier Geesdorf alternate](https://www.songsterr.com/a/wsa/william-saffier-geesdorf-dearly-beloved-kingdom-hearts-tab-s489629) — 16-bar melody-only arrangement; checked but not used.
- [Official audio](https://www.youtube.com/watch?v=sihC5l_gIak) — Yoko Shimomura, “Dearly Beloved” (Kingdom Hearts II version), 4:19.

See [`sources/README.md`](sources/README.md) for details and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `dearly-beloved.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the five markers for the intro, three theme blocks and outro.
4. The MIDI already includes the capo-6 transposition; no capo or alternate tuning is needed in-game.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 28 |
| Theme 1 | 5 | 0:17 | 73 |
| Theme 2 | 13 | 0:51 | 86 |
| Theme 3 | 21 | 1:24 | 42 |
| Outro | 25 | 1:41 | 24 |

The source has no markers. Section labels are structural: a 4-bar intro, three theme blocks and a 4-bar outro.

## What is included

- The complete 28-bar solo fingerstyle arrangement.
- All 253 source notes; no notes were dropped or folded.
- Range 44–79; max four simultaneous notes; max fret 9.
- Source drop-D tuning with capo 6, stored as sounding pitches in C minor.

**Not included:** the original piano, strings and harp. This is a solo-guitar adaptation.

## Notes

- The source has a 7/4 cadenza bar. It is normalized to 4/4, and the final ringing chord is shortened at the bar line so the MIDI keeps one meter.
- Tempo is 57 BPM, following the source’s slow tempo.
- The original *Kingdom Hearts* track is 1:13; this is an extended 1:58 solo reading. The *Kingdom Hearts II* version is 4:19.
- The William Saffier Geesdorf alternate is a melody-only 16-bar arrangement and was not used.
- The primary arrangement is a regular user transcription, not AI-generated.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
dearly-beloved.full.mid: 28 bars, 253 notes, 5 markers, max polyphony 4, 1:58
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Dearly Beloved* is composed by Yoko Shimomura for *Kingdom Hearts* (Square Enix). The solo arrangement is by `Pog Champ`; the William Saffier Geesdorf alternate belongs to its author. Not affiliated with or endorsed by Square Enix, Yoko Shimomura, or the source authors. See the repository [`NOTICE.md`](../../../NOTICE.md).
