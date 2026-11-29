# Transcription notes — Russians

## Source

- BitMidi “Russians.mid”, upload 78440: a community karaoke MIDI.
- Format 1, 6 tracks, 96 PPQ, 98 bars, 4/4, 3:59.8 at 98 BPM.
- The duplicate format-0 file credits the karaoke to Alexandre LE KIM.
- Tracks: melody (280 notes, 67–82), harmony (387, 55–80), melody duplicate
  (436, 55–82), bass (200, 36–68), fills (8, 72–74); no drums.
- Full lyrics are present, but there are no section markers.
- SHA-256:
  `c58fe0faf156db4776b2c0c4d9cc1de293c52c4c280d2e06e014a0a7cdad3448`.
- Raw MIDI data is not redistributed.

## Tempo and form

- The source is notated at 98 BPM. The 98-bar form runs 3:59.8, matching the
  3:58 single.
- The official recording’s pulse is about 58 BPM (half-time) / 117 BPM
  (double-time). The karaoke is a re-barred cover; 98 BPM preserves its complete
  form.
- The arrangement uses structural labels: a 2-bar intro, ten 8-bar parts and a
  16-bar outro. They are not lyric labels.
- Markers: bars 1, 3, 11, 19, 27, 35, 43, 51, 59, 67, 75 and 83.

## Solo reduction and fingering

- Tracks 1 (melody), 2 (harmony), 4 (bass) and 5 (fills) are combined; track 3
  duplicates and ornaments the melody and was not used.
- Exact duplicate attacks are removed, leaving 840 notes.
- The 14 low F2 bass notes (MIDI 41) are raised an octave to F3 (53) so they fit
  capo-3 shapes. Melody notes above MIDI 79 are lowered an octave.
- 93 sustains are clipped at bar ends or where two parts competed for the same
  string; all 840 attacks are preserved.
- Written shapes use capo 3 in A minor and sound in C minor; max written fret
  14. The game plays the sounding pitches in standard tuning.
- Velocities: 80 on the first beat of each bar, 72 elsewhere.

## Parts

| Part | Bars | Time at 98 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–2 | 0:00 | 9 |
| Part 1 | 3–10 | 0:04 | 90 |
| Part 2 | 11–18 | 0:24 | 82 |
| Part 3 | 19–26 | 0:44 | 80 |
| Part 4 | 27–34 | 1:03 | 82 |
| Part 5 | 35–42 | 1:23 | 59 |
| Part 6 | 43–50 | 1:42 | 57 |
| Part 7 | 51–58 | 2:02 | 80 |
| Part 8 | 59–66 | 2:22 | 79 |
| Part 9 | 67–74 | 2:41 | 40 |
| Part 10 | 75–82 | 3:01 | 76 |
| Outro | 83–98 | 3:20 | 106 |

The source has no section markers. The labels are structural, not lyric
labels, even though the source includes the full lyrics.

## Decisions

- **Source:** use the full-length karaoke MIDI rather than the shorter community
  cover; its 98-bar form and lyrics match the whole song.
- **Reduction:** combine melody, harmony, bass and fills; omit the duplicate
  melody/ornament track.
- **Tempo:** keep the source’s 98 BPM so the complete 98-bar form runs 4:00.
- **Octaves:** raise the 14 low F2 bass notes to F3; lower melody notes above
  MIDI 79 by an octave.
- **Capo:** write A-minor shapes with capo 3, sounding in C minor; no in-game
  capo is needed.
- **Sustains:** clip note-offs at bar ends or string conflicts; preserve every
  attack.
- **Form:** use structural 2 + 8×10 + 16 bar labels because the source has no
  markers.
- **Source quality:** community karaoke MIDI, not an official score.

## Cross-check

- The single is 3:58; the arrangement is 4:00.
- The official video is 3:54.5.
- The source key (C minor), lyrics and 98-bar form match the song.
- The range 43–79 is inside the game’s 40–79 range.
- Max polyphony 4 after clipping; max written fret 14.
- All 840 note attacks match the reduced source; only 93 note-offs are clipped.

## Verification

- `make verify`: 98 bars, 840 notes, 12 markers, max polyphony 4, 4:00.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 43–79; max written fret 14.
