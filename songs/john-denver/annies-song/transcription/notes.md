# Transcription notes — Annie's Song

## Source

- Songsterr solo steel-string guitar arrangement by `teyke`: 133 bars, 3/4.
- Regular user transcription, not AI-generated.
- Standard tuning, no capo; written range 40–69; max six notes per beat.
- Written in G major with G shapes; no markers or repeat marks.
- Raw notes: 902.

## Key and tempo

- The source tab is in G major. A capo at fret 7 raises the G shapes to the original D major; stored frets are unchanged.
- The tab metadata lists 120 BPM. Its note onsets align with the official recording at about 146 BPM, so the arrangement uses 146 BPM.
- Sounding range after capo 7: 47–76. Written frets remain 0–5.

## Extraction

- All 902 source notes are used; no notes were dropped, folded or transposed.
- Range 47–76 sounding; max six simultaneous notes; max written fret 5 (fret 12 with the capo).
- No same-string overlaps; durations were clipped at bar ends.
- Durations are eighth notes (0.5 beats), quarter notes (1 beat), and the final whole-bar chord (3 beats).
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 146 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–2 | 0:00 | 4 |
| Part 1 | 3–29 | 0:02 | 179 |
| Tag 1 | 30–33 | 0:36 | 37 |
| Turnaround 1 | 34 | 0:41 | 3 |
| Part 2 | 35–61 | 0:42 | 179 |
| Tag 2 | 62–65 | 1:15 | 37 |
| Turnaround 2 | 66 | 1:20 | 3 |
| Part 3 | 67–93 | 1:21 | 179 |
| Tag 3 | 94–97 | 1:55 | 37 |
| Turnaround 3 | 98 | 2:00 | 3 |
| Part 4 | 99–125 | 2:01 | 180 |
| Tag 4 | 126–129 | 2:34 | 37 |
| Final tag | 130–133 | 2:39 | 24 |

The source has no markers. Part labels are structural 27-bar blocks; tags are four bars and turnarounds one bar.

## Decisions

- **Tempo:** 146 BPM, corrected from the tab’s 120 BPM practice setting after checking the official recording.
- **Key:** capo 7, moving the source’s G-major shapes to the original D major.
- **Scope:** solo fingerstyle guitar; vocals, bass and drums omitted.
- **Form:** the source is a continuous 133-bar solo arrangement with no repeats. It is condensed relative to the 3:01 original; the arrangement is 2:44.
- **Source quality:** regular user transcription, not AI-generated; cross-checked against the full-band tab and official audio.

## Cross-check

- The full-band Songsterr tab is in D major and 3/4, with Intro, Chorus, Verse 1, Instrumental, Chorus and Outro markers; it confirms the key and overall form.
- The solo tab’s note onsets align with the official audio at about 146 BPM.
- The original track is 3:01; this condensed solo arrangement is 2:44.

## Verification

- `make verify`: 133 bars, 902 notes, 13 markers, max polyphony 6, 2:44.
- `make test`: structure, marker, pitch-range, time-signature and generated-file checks.
- All notes are within 47–76 sounding; no same-string overlaps.
