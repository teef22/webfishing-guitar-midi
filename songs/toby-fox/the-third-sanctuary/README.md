# The Third Sanctuary — Toby Fox

Solo fingerstyle guitar reduction of the *DELTARUNE* Chapters 3+4 track.

## At a glance

| | |
|---|---|
| Game | *DELTARUNE* Chapters 3+4 (2025) |
| Original length | 4:07 |
| Arrangement length | 4:11 |
| Tempo | 170 BPM |
| Time signature | 4/4 (re-barred from mixed meters) |
| Key | F# major (source guitar track) |
| Tuning | EADGBE, standard |
| Capo | none |
| Game range | MIDI 47–77 |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`the-third-sanctuary.full.mid`](midi/the-third-sanctuary.full.mid) | 178 | 4:11 | 10 | 1,128 |

This song currently has one variant: the full reduction.

## Sources

- **[Songsterr — The Third Sanctuary](https://www.songsterr.com/a/wsa/toby-fox-the-third-sanctuary-tab-s1656329)** — full multi-track community transcription by `Ne0`. The solo reduction uses its main Lead Guitar 2 track and the choir lead for the Bridge. Not AI-generated.
- [Solo lead tab](https://www.songsterr.com/a/wsa/toby-fox-third-sanctuary-tab-s2458002) — a monophonic lead-line transcription; checked but not used because it has no accompaniment.
- [Official audio](https://www.youtube.com/watch?v=62uqsJB1BVU) — Toby Fox, “The Third Sanctuary”, 4:07.

See [`sources/README.md`](sources/README.md) for details and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `the-third-sanctuary.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the ten markers for the two intros, six sections, bridge and outro.
4. No capo or alternate tuning is needed.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro 1 | 1 | 0:00 | 36 |
| Intro 2 | 10 | 0:13 | 36 |
| Section 1 | 19 | 0:25 | 194 |
| Section 2 | 47 | 1:05 | 240 |
| Section 3 | 77 | 1:47 | 73 |
| Section 4 | 88 | 2:03 | 150 |
| Section 5 | 110 | 2:34 | 160 |
| Bridge | 130 | 3:02 | 18 |
| Section 6 | 140 | 3:16 | 185 |
| Outro | 169 | 3:57 | 36 |

The source uses 18/8, 11/8, 12/8, 5/4 and 4/8. It is re-barred into 4/4, so the markers are rounded to the nearest 4/4 bar.

## What is included

- The complete main guitar layer plus the Bridge melody.
- All 1,111 main guitar notes and 17 bridge melody notes.
- Range 47–77; max four simultaneous notes; max fret 14.
- Standard tuning, no capo.

**Not included:** drums, synth bass, strings, choir (except the Bridge melody), and the other guitar layers. This is a single-guitar reduction, not the full mix.

## Notes

- The source is a 128-bar multi-track transcription in mixed meters. It is re-barred into 178 bars of 4/4.
- The guitar tracks are silent in the Bridge; the choir lead melody is folded into range and played on the top string there.
- One fret-16 note is re-fingered on string 1.
- The source markers are rounded to the nearest 4/4 bar; the Bridge marker is approximate.
- The original track is 4:07; this arrangement is 4:11.
- The primary transcription is a regular community multi-track tab, not AI-generated.

See [`transcription/notes.md`](transcription/notes.md) for the reduction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
the-third-sanctuary.full.mid: 178 bars, 1128 notes, 10 markers, max polyphony 4, 4:11
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *The Third Sanctuary* is composed by Toby Fox for *DELTARUNE* Chapters 3+4. The multi-track transcription is by `Ne0`; the solo lead tab belongs to its author. Not affiliated with or endorsed by Toby Fox or the *DELTARUNE* team. See the repository [`NOTICE.md`](../../../NOTICE.md).
