# Sources — House of Cards

Accessed 2026-11-29.

## Primary source

**[RPPFM — Radiohead MIDI](https://www.rppmf.com/radiohead.htm)**

- Full-band MIDI: `08-radiohead_2007-house_of_cards.mid`.
- Direct file:
  <https://www.rppmf.com/radiohead/2007-in_rainbow/cd1/08-radiohead_2007-house_of_cards.mid>.
- Format 1, 7 tracks, 480 PPQ, 148 bars, 4/4, 322.2s, 111.72 BPM.
- SHA-256: `d98730d50269e54f4160f289addc8764badd14509e644ba3dea0d3298f43a7b9`
- The MIDI text credits the sequence to a ProTab by **Rockettoalgeria**
  (<https://www.ultimate-guitar.com/u/rockettoalgeria>).
- Raw MIDI data is not redistributed.

### Track map

| Track | Role | Notes | Range | Program |
|---|---|---:|---:|---:|
| 0 | empty / conductor | 0 | — | — |
| 1 | Guitar 1 | 2508 | 43–67 | 26 |
| 2 | Bass | 354 | 29–41 | 34 |
| 3 | E-Bow | 48 | 45–75 | 22 |
| 4 | Choir | 55 | 62–72 | 52 |
| 5 | Melody | 198 | 53–63 | 65 |
| 6 | Percussions | 1802 | 36–42 | — |

The source has no section markers. The full-band arrangement is 5:22; the
album is 5:28.

## Solo reduction

- The arrangement uses Guitar 1 (main chord pattern), Melody (sparse top line)
  and E-Bow (high sustained line).
- Bass, Choir and Percussions are omitted; the guitar’s low notes already cover
  the bass register.
- Exact duplicate attacks are removed. Very short MIDI notes (0.025 beat) are
  lengthened to 0.1 beat so they sound on the guitar.
- Two melody notes at bars 56 and 103 conflict with the guitar chord and are
  omitted. All other attacks are preserved: 2,720 notes.
- 61 sustains are clipped at bar ends or where two parts competed for the same
  string.
- The result is range 43–75, max five simultaneous notes, max fret 11.

## Tuning and tempo

- The UG tab uses Drop D tuning with a capo at fret 3. The MIDI stores sounding
  pitches; the arrangement is reconstructed for standard tuning with no capo.
- The source tempo is 111.72 BPM; the MIDI uses 112 BPM. 148 bars = 5:17.
- The song is in F major.

## Cross-check

- The official video and album track are 5:28; the source MIDI is 5:22, and the
  arrangement is 5:17.
- The UG tab and published sheet music are in F major and use Drop D + capo 3;
  the MIDI’s sounding pitch range (43–75) is playable in standard tuning.
- The Guitar 1 chord pattern is continuous across all 148 bars.

## Caveat

The source is a community full-band MIDI, not an official score or a published
guitar tab. The ProTab credit comes from the MIDI’s text metadata. The solo
reduction and fingering are this repository’s work. It was checked for range,
polyphony, string conflicts and tempo before use.

## Credits and copyright

*House of Cards* is written and performed by Radiohead (Thom Yorke, Jonny
Greenwood, Ed O’Brien, Colin Greenwood, Philip Selway), from *In Rainbows*
(2007). The source MIDI sequence is credited to Rockettoalgeria. This repository
contains an unofficial, non-commercial fan adaptation for Webfishing; it is not
affiliated with or endorsed by Radiohead, XL Recordings, RPPFM, or the source
author. Source data is not redistributed.
