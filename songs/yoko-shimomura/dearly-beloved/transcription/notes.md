# Transcription notes — Dearly Beloved

## Source

- Songsterr solo nylon-guitar arrangement by `Pog Champ`: 28 bars.
- Regular user transcription, not AI-generated.
- Mostly 4/4, with a 7/4 cadenza at bar 4.
- Drop D tuning with capo 6; written range 38–73, sounding range 44–79.
- Max four notes at once; max fret 9.
- Tempo events fluctuate around 56–59 BPM; 57 BPM is used here.
- Raw notes: 253.

## Meter normalization

- The source’s bar 4 is 7/4. To keep one time signature, it is normalized to
  4/4.
- The long ringing chord at beat 3.75 is shortened to the bar line.
- All 253 note events are preserved; only that one duration is shortened.
- 28 bars at 57 BPM = 1:58.

## Key and tuning

- The source uses drop D with capo 6; the sounding key is C minor.
- The MIDI stores sounding pitches, so no capo or alternate tuning is needed
  in-game.
- The original *Kingdom Hearts* track is 1:13; this is an extended 1:58 solo
  reading. The *Kingdom Hearts II* version is 4:19.

## Extraction

- All 253 source note events are used.
- Range 44–79; max four simultaneous notes; max fret 9.
- No same-string overlaps; the 7/4 cadenza note is clipped to the bar line.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 57 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–4 | 0:00 | 28 |
| Theme 1 | 5–12 | 0:17 | 73 |
| Theme 2 | 13–20 | 0:51 | 86 |
| Theme 3 | 21–24 | 1:24 | 42 |
| Outro | 25–28 | 1:41 | 24 |

The source has no markers. Part labels are structural: a 4-bar intro, three
theme blocks and a 4-bar outro.

## Decisions

- **Source:** use the 28-bar solo arrangement rather than the 16-bar
  melody-only alternate.
- **Meter:** normalize the source’s 7/4 cadenza to 4/4 and shorten the final
  ringing chord at the bar line.
- **Tempo:** 57 BPM, following the source’s slow tempo.
- **Key/tuning:** keep the source’s capo-6 drop-D voicing; MIDI stores sounding
  pitches in C minor.
- **Scope:** solo fingerstyle guitar; piano, strings and harp are omitted.
- **Source quality:** regular user transcription, not AI-generated.

## Cross-check

- The source arrangement is 28 bars; 28 bars at 57 BPM = 1:58.
- The original *Kingdom Hearts* track is 1:13; the *Kingdom Hearts II* version
  is 4:19. This is an extended solo reading.
- The sounding range 44–79 is inside the game’s 40–79 range.
- All 253 note events are preserved.
- No same-string overlaps or bar-boundary crossings remain.

## Verification

- `make verify`: 28 bars, 253 notes, 5 markers, max polyphony 4, 1:58.
- `make test`: structure, marker, pitch-range, time-signature and generated-file
  checks.
- All notes are within 44–79; max fret 9.
