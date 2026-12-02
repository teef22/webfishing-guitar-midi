# Not Tomorrow — Akira Yamaoka

Solo fingerstyle guitar arrangement of the *Silent Hill* theme, with capo 3.

## At a glance

| | |
|---|---|
| Game | *Silent Hill* (1999) |
| Original length | 1:39 |
| Arrangement length | 1:39 |
| Tempo | 90 BPM |
| Time signature | 4/4 |
| Key | G minor / Bb major |
| Tuning | EADGBE (standard), capo 3 |
| Game range | MIDI 46–79 |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`not-tomorrow.full.mid`](midi/not-tomorrow.full.mid) | 37 | 1:39 | 6 | 467 |

This song currently has one variant: the full arrangement.

## Sources

- **[Gametabs — Not Tomorrow](https://gametabs.net/tabs/silent-hill/not-tomorrow-4)** — primary note source. Solo fingerstyle arrangement by NorthStar (`@N0Stars`), standard tuning with capo 3, 37 written bars.
- [MuseScore reference](https://musescore.com/user/12441371/scores/3067121) — community piano arrangement, 58 measures, 1:56, Bb major / G minor. Used for key/form cross-check.
- [Official audio](https://www.youtube.com/watch?v=a__RPWzjU04) — “Not Tomorrow 2”, 1:39.
- [MusicBrainz](https://musicbrainz.org/release/0ceb624b-5325-4478-9f51-290dfb57fa0f) — soundtrack track listing.

See [`sources/README.md`](sources/README.md) for checksums and details.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Tune to standard and place a capo on the 3rd fret.
2. Import `not-tomorrow.full.mid` into MIDI Player.
3. Keep **Fit the song to the guitar’s range** enabled.
4. Use the six markers for practice sections.

The MIDI stores sounding pitches, so it plays correctly with or without the
capo; the capo is the source arrangement’s fingering.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 16 |
| Theme 1 | 3 | 0:05.3 | 90 |
| Theme 2 | 11 | 0:26.7 | 106 |
| Bridge | 19 | 0:48.0 | 129 |
| Theme 3 | 27 | 1:09.3 | 75 |
| Coda | 33 | 1:25.3 | 51 |

## What is included

- The complete 37-bar solo fingerstyle arrangement from the source tab’s first
  page.
- The main theme, bridge, reprise and coda.
- The coda’s natural-harmonic G minor chord, encoded at the correct sounding
  pitches.
- Range 46–79; max six simultaneous notes; max fret 12.

**Not included:** the original piano, strings, bass and production. The second
page of the source tab is a variation and was not used.

## Notes

- Capo 3 is part of the source fingering. The MIDI stores sounding pitches, so
  no retuning is needed.
- Hammer-ons and pull-offs are simplified to their main notes; the fast
  ornaments are not reproduced literally.
- The final chord uses natural harmonics at the 12th fret: G5, D5, Bb4 and G3.
- The arrangement is written at 90 BPM; the official track is 1:39, and the
  37-bar MIDI is 98.7 s.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
not-tomorrow.full.mid: 37 bars, 467 notes, 6 markers, max polyphony 6, 1:39
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Not
Tomorrow* is composed by Akira Yamaoka for *Silent Hill* (Konami, 1999). The
solo fingerstyle arrangement is by NorthStar (`@N0Stars`), posted on Gametabs.
Not affiliated with or endorsed by Konami, Akira Yamaoka, Gametabs or the
source arranger. See the repository [`NOTICE.md`](../../../NOTICE.md).
