# Sources — Russians

Accessed 2026-11-29.

## Primary source

**[BitMidi — Russians.mid](https://bitmidi.com/russians-mid)**

- Community karaoke MIDI, upload 78440; direct file:
  <https://bitmidi.com/uploads/78440.mid>.
- Format 1, 6 tracks, 96 PPQ, 98 bars, 4/4, 3:59.8 at 98 BPM.
- SHA-256: `c58fe0faf156db4776b2c0c4d9cc1de293c52c4c280d2e06e014a0a7cdad3448`
- The duplicate format-0 file (upload 97254) contains the text
  “Karaoked by Alexandre LE KIM”; the format-1 file has no text metadata.
- Raw MIDI data is not redistributed.

### Track map

| Track | Role | Notes | Range | Program |
|---|---|---:|---:|---:|
| 0 | empty | 0 | — | — |
| 1 | melody | 280 | 67–82 | 40 |
| 2 | harmony / chords | 387 | 55–80 | 0 |
| 3 | melody duplicate / ornament | 436 | 55–82 | 0 |
| 4 | bass | 200 | 36–68 | 0 |
| 5 | fills | 8 | 72–74 | 0 |

There are no drums. The song is in C minor; the source has full lyrics but no
section markers.

## Tempo and form

- The source is notated at 98 BPM. Its 98-bar form runs 3:59.8, matching the
  3:58 single.
- The official recording’s onset autocorrelation peaks at about 58 BPM
  (half-time) / 117 BPM (double-time). The karaoke is a re-barred cover; 98 BPM
  is used to preserve its complete 98-bar form.
- Section labels in the arrangement are structural: a 2-bar intro, ten 8-bar
  parts and a 16-bar outro. They are not lyric labels.

## Solo reduction

- Tracks 1 (melody), 2 (harmony), 4 (bass) and 5 (fills) are combined; track 3
  is a duplicate/ornament of the melody and was not used.
- Exact duplicate attacks are removed. The result is 840 notes, range 43–79
  after the octave adjustments, max five simultaneous notes before clipping.
- The 14 low F2 bass notes (MIDI 41) are raised an octave to F3 (53) so they fit
  capo-3 shapes. Melody notes above MIDI 79 are lowered an octave.
- 93 sustains are clipped at bar ends or where two parts competed for the same
  string; all 840 attacks are preserved.
- Written shapes use capo 3 in A minor and sound in the original C minor; max
  written fret 14.

## Cross-check references

- [Musicnotes — Russians](https://www.musicnotes.com/sheetmusic/sting/russians/MN0068340)
  — published piano/vocal/guitar sheet music in C minor; used as a key
  reference, not as note data.
- [Ultimate Guitar — Russians Chords](https://tabs.ultimate-guitar.com/tab/sting/russians-chords-1498283)
  — community chord chart in Cm; used to confirm the key and form, not as note
  data.

## Cross-check

- The official video runs 3:54.5; the single is 3:58. The arrangement is 4:00.
- The source’s key (C minor), lyrics and 98-bar form match the official song.
- The official recording’s pulse is around 116 BPM (58 half-time); the karaoke
  is a slower, re-barred cover at 98 BPM. The arrangement keeps the source’s
  98 BPM so the complete form fits the single’s duration.

## Caveat

The source is an anonymous community karaoke MIDI, not an official score and
not a guitar arrangement. It has no guitar track; the solo reduction and
fingering are this repository’s work. The karaoke credit comes from the
duplicate format-0 file. It was checked for range, polyphony, string conflicts
and tempo before use.

## Credits and copyright

*Russians* is written and performed by Sting, from *The Dream of the Blue
Turtles* (1985). The karaoke MIDI is credited to Alexandre LE KIM. This
repository contains an unofficial, non-commercial fan adaptation for
Webfishing; it is not affiliated with or endorsed by Sting, A&M Records,
BitMidi, or the karaoke author. Source data is not redistributed.
