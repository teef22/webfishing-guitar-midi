# Fallen Down — Toby Fox

Solo fingerstyle guitar transcription of the *Undertale* theme.

## At a glance

| | |
|---|---|
| Game | *Undertale* (2015) |
| Original length | 0:58 |
| Arrangement length | 1:30 full / 0:54 short |
| Tempo | 90 BPM |
| Time signature | 6/8 |
| Key | F# minor |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 43–67 |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`fallen-down.full.mid`](midi/fallen-down.full.mid) | 45 | 1:30 | 5 | 455 |
| [`fallen-down.short.mid`](midi/fallen-down.short.mid) | 27 | 0:54 | 3 | 273 |

The full version follows the source’s five passes; the short version uses three passes, close to the 0:58 original.

## Sources

- **[Songsterr — Undertale - Fallen Down (Finger style)](https://www.songsterr.com/a/wsa/toby-fox-undertale-fallen-down-finger-style-tab-s509538)** — primary 9-bar nylon-guitar arrangement by `Oleg Kalbenko`. A regular user transcription, not AI-generated.
- [Longer 68-bar alternate](https://www.songsterr.com/a/wsa/toby-fox-fallen-down-undertale-tab-s585029) — checked but not used because it is an extended arrangement with a different repeat structure.
- [Official audio](https://www.youtube.com/watch?v=qH5hM1ILuFQ) — Toby Fox, “Fallen Down”, 0:58.

See [`sources/README.md`](sources/README.md) for details and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `fallen-down.full.mid` for the extended version, or `fallen-down.short.mid` for the original-length version.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the markers to jump between passes.
4. No capo or repeat setting is needed.

## Parts

### Full

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Theme 1 | 1 | 0:00 | 91 |
| Theme 2 | 10 | 0:18 | 91 |
| Theme 3 | 19 | 0:36 | 91 |
| Theme 4 | 28 | 0:54 | 91 |
| Theme 5 | 37 | 1:12 | 91 |

### Short

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Theme 1 | 1 | 0:00 | 91 |
| Theme 2 | 10 | 0:18 | 91 |
| Theme 3 | 19 | 0:36 | 91 |

The source has no markers; each pass is marked as a theme.

## What is included

- The 9-bar fingerstyle theme: 91 notes per pass.
- Full: five passes, 455 notes. Short: three passes, 273 notes.
- Range 43–67; max two simultaneous notes; max fret 4.
- Standard tuning, no capo.

**Not included:** the original piano and instrumentation. This is a solo-guitar adaptation.

## Notes

- The source repeats the 9-bar theme five times; the full variant follows that structure.
- The short variant uses three passes (0:54), close to the 0:58 original track.
- The longer 68-bar alternate was checked but not used; its repeat structure and extended form differ from the original theme.
- The primary arrangement is a regular user transcription, not AI-generated.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover both files. Current results:

```text
fallen-down.full.mid: 45 bars, 455 notes, 5 markers, max polyphony 2, 1:30
fallen-down.short.mid: 27 bars, 273 notes, 3 markers, max polyphony 2, 0:54
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Fallen Down* is composed by Toby Fox for *Undertale*. The solo arrangement is by `Oleg Kalbenko`; the longer alternate belongs to its author. Not affiliated with or endorsed by Toby Fox or the *Undertale* team. See the repository [`NOTICE.md`](../../../NOTICE.md).
