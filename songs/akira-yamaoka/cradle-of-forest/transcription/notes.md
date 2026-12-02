# Transcription notes — Cradle of Forest

## Source

- **Song:** *Cradle of Forest*, composed by Akira Yamaoka for *Silent Hill 4:
  The Room* (Konami, 2004); lyrics by Hiroyuki Owaku and Joe Romersa, lead
  vocals by Joe Romersa with backing vocals by Mary Elizabeth McGlynn.
- **Chords/form:** Ultimate Guitar chord chart and rhythm tab; cross-checked
  against the 10-page MusicNotesLib rhythm-guitar transcription.
- **Lead/melody:** 6-page MusicNotesLib lead-guitar transcription and an
  isolated vocal stem (Demucs 4.1.0, `htdemucs`).
- **Tempo/key:** 75 BPM, 4/4, E minor / G major.
- **Length:** 122 bars, 390.4 s, matching the 6:30 official track.
- This is a solo fingerstyle **reduction**, not a note-for-note copy of a
  published tab. Vocals, lead guitar, bass, drums and production are reduced
  into one guitar part.

## Extraction

- Chord map: intro Em–G–C–B7; verses Em–G–D–C; pre-chorus D–C; chorus
  Em–G–D–Am / G–C–B7–Em; solo over Em–G–C–B7 and Em–G–D–C; outro
  Em–G–C–B7–Em–G.
- The rhythm pattern is a Travis-picking reduction: bass notes on beats 1 and
  3, chord-tone arpeggios on the offbeats. It follows the source guitar charts
  but is simplified for one guitar.
- The vocal melody was pitch-tracked from the isolated stem and quantized to
  eighth notes. Low notes below G3 were moved up an octave so the melody stays
  on the top strings.
- The solo section uses the vocal/lead contour over the solo chord changes.
- The 10-page source tab has 115 written bars; the 122-bar form adds the
  repeats needed to match the 6:30 track.
- Durations are clipped at bar ends and at the next note on the same string.

## Parts

| Part | Bars | Time at 75 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–8 | 0:00 | 48 |
| Verse 1 | 9–24 | 0:25.6 | 113 |
| Pre-Chorus 1 | 25–32 | 1:16.8 | 72 |
| Chorus 1 | 33–40 | 1:42.4 | 62 |
| Interlude | 41–48 | 2:08.0 | 54 |
| Verse 2 | 49–64 | 2:33.6 | 124 |
| Pre-Chorus 2 | 65–72 | 3:24.8 | 72 |
| Chorus 2 | 73–80 | 3:50.4 | 62 |
| Solo | 81–100 | 4:16.0 | 147 |
| Final Chorus | 101–116 | 5:20.0 | 124 |
| Outro | 117–122 | 6:11.2 | 34 |

## Decisions

- **Tempo:** 75 BPM, following the source charts and the official track.
- **Key and tuning:** E minor / G major, standard tuning, no capo.
- **Form:** 122 bars. The source chord charts and lyric timings define the
  intro, two verse/pre-chorus/chorus cycles, interlude, solo, final chorus
  and outro. The final chorus repeats the chorus pattern twice.
- **Rhythm guitar:** a generic Travis-picking pattern is used for each chord
  instead of copying every arpeggio from the 10-page tab. This keeps the
  transcription playable and consistent.
- **Melody:** the vocal line is the primary melodic source. The solo section
  keeps the lead contour over the solo changes.
- **Scope:** solo fingerstyle guitar; vocals, lead guitar, bass, drums and
  production are omitted or folded into the guitar part.

## Cross-check

- Official track: 6:30.3; the 122-bar arrangement is 390.4 s at 75 BPM.
- Lyric timings place verse 1 at 0:25, chorus 1 around 1:44, verse 2 at 2:35
  and the final chorus around 5:20; the section markers are within a bar or two.
- A chroma comparison against the official audio gives a mean similarity of
  about 0.83 after DTW alignment.
- Range 40–72; max four simultaneous notes; max fret 15. All notes are inside
  the game’s 40–79 range.

## Verification

- `make build`: 122 bars, 912 notes, 11 markers.
- `make verify`: 122 bars, 912 notes, 11 markers, max polyphony 4, 6:30.4.
- `make test`: structure, marker, pitch-range, polyphony and generated-file
  checks.
- No same-string overlaps inside a pattern.
