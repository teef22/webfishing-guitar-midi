# Transcription notes — Epoch (The Living Tombstone Remix)

## Source

- **Song:** *Epoch*, written and performed by Savlonic; this is The Living
  Tombstone’s 2016 remix from *Neon: Remixes*.
- **Chords/form:** Ultimate Guitar chord chart by `Quite_`, cross-checked
  against the official audio and the video’s English captions.
- **Melody:** transcribed from an isolated vocal stem (Demucs 4.1.0,
  `htdemucs`) and quantized to eighth notes.
- **Tempo/key:** D minor, 88 BPM half-time (176 BPM double-time pulse), 4/4.
- **Length:** 70 bars, 190.9 s, matching the 3:11 official track.
- This is a solo fingerstyle **reduction**, not a note-for-note copy of a
  published guitar tab. Synth leads, drums, bass timbre and production are
  omitted or folded into the guitar part.

## Extraction

- The chord chart supplies the harmonic vocabulary:
  Dm–F–Bb–Am–Gm in the verses and intro, Bb–Gm–Dm–F in the choruses, and
  Bb–Am–Dm–F in the outro.
- The form was aligned to the 88 BPM grid using the caption timings:
  first vocal at 0:14.9, chorus 1 at 0:36.9, verse 2 at 1:20.5, bridge at
  1:42.0, “believe” at 2:02.3, chorus 2 at 2:25.9, outro at 2:47.6.
- The vocal stem was pitch-tracked with `librosa.pyin` (C3–C5) and reduced to
  one note per eighth-note slot. Notes below G3 were moved up an octave so the
  melody stays on the top three strings.
- Accompaniment uses playable chord shapes: bass notes on beats 1 and 3,
  chord-tone arpeggios on the offbeats. The melody has priority on strings 1–3;
  an accompaniment note is dropped when it would collide.
- The intro is chord arpeggios only. The interlude keeps the instrumental lead
  line as a guitar melody.
- Durations are clipped at bar ends and at the next note on the same string.

## Parts

| Part | Bars | Time at 88 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–5 | 0:00 | 30 |
| Verse 1 | 6–13 | 0:13.6 | 68 |
| Chorus 1 | 14–21 | 0:35.5 | 81 |
| Interlude | 22–29 | 0:57.3 | 79 |
| Verse 2 | 30–37 | 1:19.1 | 64 |
| Bridge | 38–45 | 1:40.9 | 66 |
| Believe | 46–53 | 2:02.7 | 60 |
| Chorus 2 | 54–61 | 2:24.5 | 80 |
| Outro | 62–70 | 2:46.4 | 73 |

## Decisions

- **Tempo:** 88 BPM. The production’s pulse is 176 BPM, but the vocal phrases
  are written over half-time bars; this keeps the MIDI readable and matches
  the 3:11 duration.
- **Key:** D minor / F major, standard tuning, no capo.
- **Form:** 70 bars. The 5-bar intro follows the five-chord chart; the outro is
  nine bars because the final “I know we can make it better” phrase is held
  into the last chord.
- **Harmony:** the chord chart’s simplified guitar-friendly progression is used
  throughout. The original synth voicings and inversions are not reproduced.
- **Melody:** the vocal line is the primary melodic source. The interlude lead
  is kept; the high intro figure was not reliable enough to transcribe and is
  replaced by the chord arpeggios.
- **Scope:** one acoustic guitar; vocals, synth leads, drums, bass and
  production are omitted. The result is a standalone chord-melody reduction.

## Cross-check

- Official track: 3:11. The 70-bar arrangement is 190.9 s at 88 BPM.
- Caption timings line up with the section markers within one bar; the first
  vocal phrase is a pickup into bar 6.
- A chroma comparison against the official audio gives a mean similarity of
  about 0.82 after DTW alignment.
- Range 41–72; max four simultaneous notes; max fret 12. All notes are inside
  the game’s 40–79 range.
- No same-string overlaps inside a pattern; the melody is monophonic.

## Verification

- `make build`: 70 bars, 601 notes, 9 markers.
- `make verify`: 70 bars, 601 notes, 9 markers, max polyphony 4, 3:10.9.
- `make test`: structure, marker, pitch-range, polyphony and generated-file
  checks.
- The solo reduction is intentionally sparse in the verses; the chorus and
  interlude carry the fuller arpeggio writing.
