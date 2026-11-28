# Two Beers In — Free Throw

Single-guitar adaptation of the 2014 emo-punk track, combining the acoustic and overdriven guitar parts with the vocal line.

## At a glance

| | |
|---|---|
| Album | *Those Days Are Gone* (2014) |
| Original length | 2:16 |
| Arrangement length | 2:17 |
| Tempo | 113 BPM |
| Time signature | 6/8 |
| Tuning | Eb4 Bb3 Gb3 B2 Ab2 Eb2 (source tab) |
| Game range | MIDI 40–68 |
| Arrangement | Solo guitar adaptation |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`two-beers-in.full.mid`](midi/two-beers-in.full.mid) | 86 | 2:17 | 8 | 958 |

This song currently has one variant: the full arrangement.

## Sources

- **[Songsterr — Two Beers In](https://www.songsterr.com/a/wsa/free-throw-two-beers-in-tab-s525886)** — primary multi-track tab by `Alex Robinson`. A regular user transcription, not AI-generated.
- [Songsterr — AI alternate](https://www.songsterr.com/a/wsa/free-throw-two-beers-in-ai-new-structure-tab-s755839) — AI-generated alternate structure by `Pavel558`; checked as a reference, not used as note data.
- [Official audio](https://www.youtube.com/watch?v=WftssJYhtqA) — timing and tempo reference.

See [`sources/README.md`](sources/README.md) for details and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `two-beers-in.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the eight markers for practice sections.
4. The MIDI stores sounding pitches; the source tab’s low string tuning is not required in-game.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 81 |
| Intro Guitar | 9 | 0:13 | 48 |
| Verse 1 | 17 | 0:25 | 134 |
| Chorus 1 | 33 | 0:51 | 130 |
| Verse 2 | 41 | 1:04 | 134 |
| Chorus 2 | 57 | 1:29 | 130 |
| Post-Chorus | 65 | 1:42 | 137 |
| Outro | 73 | 1:55 | 164 |

The source has Intro, Verse 1, Chorus, Verse 2, Chorus, Post-Chorus and Outro markers. **Intro Guitar** is added where the acoustic guitar enters.

## What is included

- The complete 86-bar arrangement.
- The source’s acoustic guitar for the intro and verses, and its overdriven lead for the choruses, post-chorus and outro; both play through the game’s acoustic-guitar program.
- The vocal line on top of the guitar part.
- 958 notes; range 40–68; max five simultaneous notes; max fret 8.
- Source tuning: Eb4 Bb3 Gb3 B2 Ab2 Eb2.

**Not included:** the original bass, drums and doubled guitar layers. The first eight bars have no guitar in the source; the bass riff is raised one octave (+12) and used as the guitar intro.

## Notes

- The source is a multi-guitar tab. This arrangement uses the acoustic guitar track for the intro and verses, the overdriven lead guitar for the choruses, post-chorus and outro, and the tab’s **Voice Oohs** track as the vocal top line.
- The source’s first eight bars are bass and drums only. The bass riff is raised +12 so the arrangement starts with a guitar intro instead of silence.
- The source tuning is not standard Eb: its fourth string is tuned to B. The MIDI stores the resulting sounding pitches, so the game guitar does not need that tuning.
- The primary Songsterr tab is a regular user transcription, not AI-generated. The separate AI “new structure” tab was checked but not used.
- No notes were dropped; duplicate notes at the same onset were merged, and the six-string limit is respected.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
two-beers-in.full.mid: 86 bars, 958 notes, 8 markers, max polyphony 5, 2:17
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Two Beers In* is by Free Throw. The Songsterr tab is by `Alex Robinson`; the AI alternate is by `Pavel558`. Not affiliated with or endorsed by Free Throw or the source authors. See the repository [`NOTICE.md`](../../../NOTICE.md).
