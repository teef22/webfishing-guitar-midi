# Full Circle — Half Moon Run

Solo acoustic-guitar transcription for the Webfishing guitar, made from the band's official free guitar tab.

![Game range](https://img.shields.io/badge/game%20range-MIDI%2040--79-blue) ![Tuning](https://img.shields.io/badge/tuning-EADGBE-lightgrey)

## At a glance

| | |
|---|---|
| Album | *Dark Eyes* (2012) |
| Length | 3:03 |
| Tempo | 178 BPM (PDF says 179) |
| Time signature | 4/4 |
| Tuning | EADGBE, standard |
| Key | F major / D minor |
| Game range | MIDI 40–79 (E2–G5) |
| Arrangement | Solo acoustic guitar |

## Files

| File | Bars | Length | Markers | Use |
|---|---:|---:|---:|---|
| [`full-circle.full.mid`](midi/full-circle.full.mid) | 127 | 2:51 + ring | 13 | Complete song form |
| [`full-circle.short.mid`](midi/full-circle.short.mid) | 56 | 1:16 | 7 | Official short/learning arrangement |
| [`full-circle.loop-verse.mid`](midi/full-circle.loop-verse.mid) | 8 | 0:11 | 1 | Seamless verse loop |
| [`full-circle.loop-chorus.mid`](midi/full-circle.loop-chorus.mid) | 8 | 0:11 | 1 | Seamless chorus loop |

The full file is 2:51 of guitar; the recording is 3:03. The difference is the reference's four-bar count-in and the final tail, which are omitted from the playable files.

## Sources

- **[Official guitar tab PDF](https://halfmoonrun.com/static/ed4f08892a4c878a183e4c10723a19b8/Full_Circle_Guitar_Tabs.pdf)** — primary note source. From the band's [sheet music page](https://halfmoonrun.com/sheet-music/). Not committed; run [`sources/download-official-tab.sh`](sources/download-official-tab.sh).
- [Ultimate Guitar Guitar Pro](https://tabs.ultimate-guitar.com/tab/half-moon-run/full-circle-guitar-pro-1506694) — confirms the 1:16 short form.
- [Ultimate Guitar chords](https://tabs.ultimate-guitar.com/tab/half-moon-run/full-circle-chords-1162513) — lyrics and section labels.
- [Songsterr reference](https://www.songsterr.com/a/wsa/half-moon-run-full-circle-tab-s195186) — full-song section map and note-level cross-check.
- [MuseScore guitar solo](https://musescore.com/user/5747596/scores/5024949) — 32-second solo; not included.

See [`sources/README.md`](sources/README.md) for access dates, checksums and credits.

## How to use

Setup: see the [Windows/Linux installation guide](../../../docs/installation.md).

**MIDI Player mod** (recommended):

1. Import the `.mid` from the `midi/` folder.
2. Keep **Fit the song to the guitar's range** enabled.
3. For loops, enable **Repeat**; for the full song, use the marker table below to follow sections.
4. Optional: enable **Keep playing when menu is closed**.

**MIDI Strummer:** route any MIDI player to the virtual MIDI port; the file works as a normal MIDI song. Only the in-game guitar range (40–79) is used, so no notes are dropped.

## Sections

| Marker | Bar | Section |
|---|---:|---|
| Intro | 1 | Intro (8 bars) |
| Verse 1 | 9 | Verse 1 |
| Chorus 1 | 17 | Chorus 1 |
| Verse 2 | 25 | Verse 2 |
| Chorus 2 | 33 | Chorus 2 |
| Interlude | 41 | Verse + chorus |
| Verse 3 | 57 | Verse 3 |
| Chorus 3 | 65 | Chorus ×2 |
| Verse 4 | 81 | Verse 4 |
| Chorus 4 | 89 | Chorus 4 |
| Interlude 2 | 97 | Chorus ×2 |
| Chorus 5 | 113 | Chorus + 6-bar tail |
| Outro | 127 | Final C3 |

## What is included

- The acoustic/rhythm guitar part, in standard tuning.
- Frets 0–3 only; every note is inside the game's range.
- Section markers and bar-number text events.

**Not included:** vocals, bass, drums, and the electric guitar solo. The game has one guitar; this is a solo-guitar arrangement, not a full-band MIDI.

## Transcription notes

The official PDF has 20 written bars:

- bars 1–2: two-bar intro figure, marked **3x**;
- bars 3–4: the 4th-time intro variation;
- bars 5–12: verse 1;
- bars 13–20: chorus 1.

The short file plays intro (8) + verse/chorus ×3 = 56 bars, matching the 1:16 reference. The full file follows the reference's song map: 127 guitar bars, ending on the final C3. Tempo is 178 BPM (the PDF's 179 is rounded); the count-in is omitted; velocities are approximate accents.

See [`transcription/notes.md`](transcription/notes.md) for the detailed mapping and decisions.

## Verification

The full pitch/timing sequence matches the full-song reference note-for-note (1009 notes). `make verify` also checks format, tempo, markers, pitch range, polyphony and size. Current output:

```text
full:        127 bars, 1009 notes, 13 markers, max polyphony 1
short:        56 bars,  448 notes,  7 markers, max polyphony 1
loop-verse:    8 bars,   64 notes,  1 marker,  max polyphony 1
loop-chorus:   8 bars,   64 notes,  1 marker,  max polyphony 1
```

## Credits and legal

Unofficial, fan-made transcription for personal, non-commercial use. *Full Circle* and the official tab are © Half Moon Run; reference tabs belong to their authors. Not affiliated with or endorsed by the band or Webfishing. See the repository [`NOTICE.md`](../../../NOTICE.md).
