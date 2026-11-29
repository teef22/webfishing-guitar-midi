# Transcription notes — The Sound of Silence

## Source

- Songsterr solo steel-guitar arrangement by `Andrew Francis`: 86 source bars,
  4/4.
- Regular user transcription, not AI-generated.
- Source tuning: drop D (DADGBE); written range 38–71; max six notes at once;
  max fret 8.
- No markers or repeats; the arrangement is continuous.
- Source tab tempo: 86 BPM; corrected to 107 BPM.
- The last three source bars are empty; bars 1–83 contain the music.
- Raw notes: 1,052.

## Key, tuning and tempo

- The source is in E minor with drop D. Capo 2 raises the low D to E2 (MIDI 40)
  and sounds in F# minor, the original key.
- The resulting sounding range is 40–73, inside the game’s 40–79 range.
- The source tab marks 86 BPM. The official recording and the full-band
  reference are at 107 BPM; 107 is used here.
- 83 bars at 107 BPM = 3:06. The official track is 3:05.

## Extraction

- All 1,052 source notes are used; no notes were dropped, folded or transposed.
- Range 40–73; max six simultaneous notes; max fret 8.
- No same-string overlaps; durations were clipped at bar ends.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 107 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–4 | 0:00 | 25 |
| Verse 1 | 5–20 | 0:09 | 150 |
| Verse 2 | 21–36 | 0:45 | 195 |
| Verse 3 | 37–52 | 1:21 | 226 |
| Verse 4 | 53–68 | 1:57 | 264 |
| Verse 5 | 69–83 | 2:33 | 192 |

The source has no markers. Part labels are structural: a 4-bar intro and five
verses, with the final verse running to bar 83.

## Decisions

- **Source:** use the dedicated solo fingerstyle arrangement; the full-band tab
  has 6/4 bars and a tempo change, so it is used only as a tempo/key reference.
- **Tempo:** 107 BPM, corrected from the tab’s 86 BPM.
- **Tuning:** keep the source’s drop-D fingering and add capo 2 so the sounding
  key is F# minor and the low D is inside the game range.
- **Form:** use bars 1–83; the source’s last three bars are empty.
- **Scope:** solo fingerstyle guitar; vocals and the second guitar are omitted.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The official track is 3:05; the arrangement is 3:06.
- The full-band reference confirms 107 BPM and the five-verse form.
- The sounding range 40–73 is inside the game’s 40–79 range.
- All 1,052 notes are preserved; no notes were dropped or folded.
- No same-string overlaps or bar-boundary crossings remain.

## Verification

- `make verify`: 83 bars, 1,052 notes, 6 markers, max polyphony 6, 3:06.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 40–73; max fret 8.
