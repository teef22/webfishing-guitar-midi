# Transcription notes — Full Circle

## Source alignment

The official PDF contains 20 written bars:

| PDF bars | Content | Reference bars | Pattern |
|---:|---|---:|---|
| 1–2 | Intro figure, marked **3x** | 5–6 | `intro` (repeated 3×) |
| 3–4 | 4th-time intro variation | 11–12 | `intro` (variation) |
| 5–12 | Verse 1 | 13–20 | `verse` |
| 13–20 | Chorus 1 | 21–28 | `chorus` |

The intro is therefore 8 bars: the 2-bar figure three times, then the 2-bar variation. The played short arrangement is:

```text
Intro (8) + Verse (8) + Chorus (8)
         + Verse (8) + Chorus (8)
         + Verse (8) + Chorus (8)
= 56 bars, about 1:16 at 178 BPM
```

That matches the 1:16 Ultimate Guitar Guitar Pro reference.

## Full-song form

The full arrangement follows the reference tab's section map. The four count-in bars at the start of the reference are omitted, so the MIDI starts with the guitar.

| Section | Reference bars | MIDI bars | Bars | Patterns |
|---|---:|---:|---:|---|
| Intro | 5–12 | 1–8 | 8 | `intro` |
| Verse 1 | 13–20 | 9–16 | 8 | `verse` |
| Chorus 1 | 21–28 | 17–24 | 8 | `chorus` |
| Verse 2 | 29–36 | 25–32 | 8 | `verse` |
| Chorus 2 | 37–44 | 33–40 | 8 | `chorus` |
| Interlude | 45–60 | 41–56 | 16 | `verse`, `chorus` |
| Verse 3 | 61–68 | 57–64 | 8 | `verse` |
| Chorus 3 | 69–84 | 65–80 | 16 | `chorus`, `chorus` |
| Verse 4 | 85–92 | 81–88 | 8 | `verse` |
| Chorus 4 | 93–100 | 89–96 | 8 | `chorus` |
| Interlude 2 | 101–116 | 97–112 | 16 | `chorus`, `chorus` |
| Chorus 5 | 117–130 | 113–126 | 14 | `chorus`, `chorus-tail` |
| Outro | 131 | 127 | 1 | `final` |

Total: 127 guitar bars, about 2:51 at 178 BPM, plus the final note's ring.

## Decisions

- **Tempo:** 178 BPM. The PDF says 179 BPM; 178 is the reference tab's synced tempo. The difference is under 1%, and the mod's speed control can adjust it.
- **Count-in:** omitted. The reference has four bars of rests before the intro; a playable Webfishing file should start immediately.
- **Final note:** C3 (A string, fret 3), held for a whole bar, matching the reference's final note.
- **Dynamics:** the first note of each bar is accented (velocity 80); the rest are 72; the final note is 88. These are approximate `p`/`mf` dynamics, not a literal transcription of every accent.
- **Scope:** solo acoustic guitar. Vocals, bass, drums and the electric solo are intentionally omitted. The official tab is the rhythm/acoustic guitar part; adding the solo would require a separate arrangement.
- **No literal MIDI comments:** section names are stored as marker events, with a text event for each marker's bar number. The `.mid` is binary; there are no blank lines.

## Verification

- The 20 written bars were checked against the reference tab's notes and string/fret positions.
- The short sequence matches reference measures 5–60 note-for-note (448 notes): intro, V1/C1, V2/C2, and the reference's verse+chorus interlude. This is the 1:16 short form.
- The expanded full sequence matches reference measures 5–131 note-for-note: 1009 notes, identical pitches, start times and durations (relative to the reference's intro start).
- `make verify` checks bars, note counts, pitch range, polyphony, tempo, markers and file size.
- The patterns are monophonic (one note at a time), so string collisions and the game's six-note limit are not an issue.
