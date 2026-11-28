# Last Dive — Christopher Larkin

Solo fingerstyle guitar transcription of the *Hollow Knight: Silksong* track.

## At a glance

| | |
|---|---|
| Game | *Hollow Knight: Silksong* (2025) |
| Original length | 2:22 |
| Arrangement length | 2:12 |
| Tempo | 70 BPM → 75 BPM at bar 17 |
| Time signature | 3/4 |
| Tuning | EADGBE, standard |
| Capo | 3 (source arrangement) |
| Game range | MIDI 43–79 sounding |
| Arrangement | Solo fingerstyle guitar |

## Files

| File | Bars | Length | Markers | Notes |
|---|---:|---:|---:|---:|
| [`last-dive.full.mid`](midi/last-dive.full.mid) | 54 | 2:12 | 6 | 279 |

This song currently has one variant: the full arrangement.

## Sources

- **[Songsterr — Last Dive](https://www.songsterr.com/a/wsa/hollow-knight-silksong-christopher-larkin-last-dive-tab-s5157512)** — primary solo steel-guitar arrangement by `nemyr42`. A regular user transcription, not AI-generated.
- [5hubee alternate](https://www.songsterr.com/a/wsa/5hubee-last-dive-tab-s6838794) — 55-bar, 6/8 copy with an extra bar; checked but not used.
- [Official sheet music](https://www.musicnotes.com/sheetmusic/sheet-music-boss/last-dive/MN0305677) — Sheet Music Boss / Andrew Wrangell, 3/4, B♭ major, quarter = 60. Paid; used only as a key and meter reference.
- [Official audio](https://christopherlarkin.bandcamp.com/album/hollow-knight-silksong-original-soundtrack) — Christopher Larkin, “Last Dive”, 2:22.

See [`sources/README.md`](sources/README.md) for details and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

1. Import `last-dive.full.mid` into MIDI Player.
2. Keep **Fit the song to the guitar’s range** enabled.
3. Use the six markers for practice sections.
4. The MIDI already includes the capo-3 transposition; no capo setting is needed in-game.

## Parts

| Marker | Bar | Time | Notes |
|---|---:|---:|---:|
| Intro | 1 | 0:00 | 70 |
| Theme 1 | 17 | 0:41 | 86 |
| Theme 2 | 25 | 1:00 | 35 |
| Theme 3 | 33 | 1:20 | 24 |
| Theme 4 | 41 | 1:39 | 43 |
| Finale | 49 | 1:58 | 21 |

The source has no markers. Section labels are structural: a 16-bar intro, four 8-bar theme blocks and a 6-bar finale.

## What is included

- The complete 54-bar solo fingerstyle arrangement.
- All 279 source notes; no notes were dropped or folded.
- Range 43–79 sounding; max five simultaneous notes; max written fret 12.
- Source capo 3, stored as sounding pitches.
- The tempo change at bar 17 is preserved as a MIDI tempo event.

**Not included:** the original orchestra, choir, harp and production. This is a solo-guitar adaptation.

## Notes

- The Songsterr tab marks 70 BPM, then 90 BPM at bar 17. The 90 marking would finish the arrangement at 1:57 and leave the last 15 seconds of the official track unaccounted for. Aligning the bar-17 transition and final chord with the recording gives **75 BPM** for the second section; the arrangement is 2:12.
- The official track is 2:22; the extra time is the ambient tail after the final chord.
- The 5hubee alternate repeats the 90 BPM marking and adds an extra bar. It was checked but not used.
- The source is a continuous 54-bar arrangement with no repeats.
- The official score is in B♭ major / G minor and 3/4; the guitar tab uses capo 3 and sounds in the same key.
- The primary arrangement is a regular user transcription, not AI-generated.

See [`transcription/notes.md`](transcription/notes.md) for extraction details.

## Verification

`make verify` and `make test` cover this file. Current result:

```text
last-dive.full.mid: 54 bars, 279 notes, 6 markers, max polyphony 5, 2:12
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Last Dive* is composed by Christopher Larkin for *Hollow Knight: Silksong* (Team Cherry). The solo arrangement is by `nemyr42`; the 5hubee copy and the Sheet Music Boss edition belong to their authors. Not affiliated with or endorsed by Team Cherry or the source authors. See the repository [`NOTICE.md`](../../../NOTICE.md).
