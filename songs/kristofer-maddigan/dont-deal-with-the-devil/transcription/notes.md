# Transcription notes — Don’t Deal with the Devil

## Source

- Songsterr “Cuphead OST - Introduction” tab by `Glitchz`: 127 bars, 145 BPM, 4/4.
- **AI-generated** tab; used as the structured source for the lead guitar.
- MuseScore main-theme and opening-theme arrangements were used only as references.

## Extraction

- Only the lead guitar track is used; rhythm guitar, bass, vocals, horns and drums are omitted.
- The lead guitar spans source bars 5–120. The four-bar drum intro and seven-bar outro are omitted.
- 755 notes; standard tuning; no capo.
- Thirty notes above the game range are folded down one octave.
- Range 40–79; max five simultaneous notes; max fret 15.
- Duplicate same-pitch/same-time notes were removed; durations were clipped at bar ends.

## Parts

| Part | Bars | Time at 145 BPM | Notes |
|---|---:|---:|---:|
| 1 | 1–16 | 0:00 | 99 |
| 2 | 17–32 | 0:26 | 83 |
| 3 | 33–48 | 0:52 | 40 |
| 4 | 49–64 | 1:19 | 121 |
| 5 | 65–80 | 1:45 | 120 |
| 6 | 81–96 | 2:12 | 160 |
| 7 | 97–112 | 2:38 | 84 |
| 8 | 113–116 | 3:05 | 48 |

The source tab has no markers; part names are structural 16-bar blocks, with Part 8 at four bars.

## Decisions

- **Tempo:** 145 BPM, following the source tab.
- **Scope:** lead guitar only; this is the main theme, not a full-band reduction.
- **Trimming:** the drum intro and outro are omitted, so the MIDI starts with the theme.
- **Dynamics:** first beat of each bar accented (velocity 80); other notes 72.
- **Source quality:** the tab is AI-generated; treat the result as a starting point and verify against the original.

## Verification

- `make verify`: 116 bars, 755 notes, 8 markers, max polyphony 5, 3:12.
- `make test`: structure, marker, pitch-range and generated-file checks.
- All notes are within 40–79; no same-string overlaps.
