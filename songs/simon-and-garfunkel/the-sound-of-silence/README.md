# The Sound of Silence — Simon & Garfunkel

Solo fingerstyle guitar transcription of the 1965 Simon & Garfunkel song.

## At a glance

| | |
|---|---|
| Album | *Sounds of Silence* (1966) |
| Original length | 3:05 |
| Arrangement length | 3:06 |
| Tempo | 107 BPM |
| Time signature | 4/4 |
| Key | F# minor (source in E minor, capo 2) |
| Tuning | Drop D (DADGBE) + capo 2 |
| Game range | MIDI 40–73 sounding |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`the-sound-of-silence.full.mid`](midi/the-sound-of-silence.full.mid) | 83 | 3:06 | 6 | 1,052 |

This song currently has one variant: the full arrangement.

## Sources

- **[Songsterr — The Sound Of Silence Fingerstyle](https://www.songsterr.com/a/wsa/andrew-francis-the-sound-of-silence-simon-and-garfunkel-fingerstyle-tab-s484165)** — primary solo steel-guitar arrangement by `Andrew Francis`. A regular user transcription, not AI-generated.
- [Full-band reference](https://www.songsterr.com/a/wsa/simon-and-garfunkel-sound-of-silence-tab-s79618) — community multi-track tab; used to confirm the 107 BPM tempo and the five-verse form.
- [Official audio](https://www.youtube.com/watch?v=9O9DaZUS_EU) — Simon & Garfunkel, “The Sound of Silence”, 3:05.

See [`sources/README.md`](sources/README.md) for details and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `the-sound-of-silence.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the six markers for the intro and five verses.
4. The MIDI already includes the capo-2 transposition; no capo or alternate tuning is needed in-game.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 25 |
| Verse 1 | 5 | 0:09 | 150 |
| Verse 2 | 21 | 0:45 | 195 |
| Verse 3 | 37 | 1:21 | 226 |
| Verse 4 | 53 | 1:57 | 264 |
| Verse 5 | 69 | 2:33 | 192 |

The source has no markers. Section labels are structural: a 4-bar intro and five verses, with the final verse running to bar 83.

## What is included

- The complete 83-bar solo fingerstyle arrangement.
- All 1,052 source notes; no notes were dropped or folded.
- Range 40–73; max six simultaneous notes; max fret 8.
- Source drop-D tuning with capo 2, stored as sounding pitches in F# minor.

**Not included:** the original vocals and the second guitar. This is a solo-guitar adaptation.

## Notes

- The source tab marks 86 BPM. The official recording and full-band reference are at **107 BPM**, which is used here.
- The source uses drop D. Capo 2 raises the low D to E2 (MIDI 40), keeps every note inside the game range, and sounds in the original F# minor key.
- The source has 86 bars, but the last three are empty; the arrangement uses the 83 bars with music.
- The official track is 3:05; the arrangement is 3:06.
- The primary arrangement is a regular user transcription, not AI-generated.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
the-sound-of-silence.full.mid: 83 bars, 1052 notes, 6 markers, max polyphony 6, 3:06
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *The Sound of Silence* is written by Paul Simon and performed by Simon & Garfunkel. The solo arrangement is by `Andrew Francis`; the full-band reference and official recording belong to their authors. Not affiliated with or endorsed by Simon & Garfunkel, Paul Simon, or the source authors. See the repository [`NOTICE.md`](../../../NOTICE.md).
