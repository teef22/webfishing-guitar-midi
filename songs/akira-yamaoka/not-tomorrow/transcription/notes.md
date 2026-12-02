# Transcription notes — Not Tomorrow

## Source

- **Song:** *Not Tomorrow* (also known as “Blood Tears” / Lisa’s theme), composed
  by Akira Yamaoka for *Silent Hill* (Konami, 1999).
- **Primary note source:** Gametabs solo fingerstyle arrangement by NorthStar
  (`@N0Stars`), standard tuning with capo 3, 37 written bars on the first page.
- **References:** community piano score on MuseScore (58 measures, 1:56,
  Bb major / G minor) for key/form cross-check; official “Not Tomorrow 2”
  audio (1:39) for duration and timing.
- Regular community arrangement, not an official tab or score.

## Extraction

- The first page of the ASCII tab was read bar by bar. Note starts and durations
  come from the tab’s rhythm line (`E`, `S`, `Q`, dotted values).
- Notes are held until the next note on the same string or the bar end, giving
  the arpeggios a natural ring.
- Hammer-ons and pull-offs are reduced to their main notes; the fast ornaments
  are not reproduced literally.
- The coda’s natural harmonics are encoded as fret-12 notes. With capo 3 they
  sound G5, D5, Bb4 and G3 — a G minor chord.
- The tab’s second page is a variation of the same material and was not used;
  the first page is the complete 1:39 form.
- Velocities: first beat of each bar 80; other notes 72.

## Parts

| Part | Bars | Time at 90 BPM | Notes |
|---|---:|---:|---:|
| Intro | 1–2 | 0:00 | 16 |
| Theme 1 | 3–10 | 0:05.3 | 90 |
| Theme 2 | 11–18 | 0:26.7 | 106 |
| Bridge | 19–26 | 0:48.0 | 129 |
| Theme 3 | 27–32 | 1:09.3 | 75 |
| Coda | 33–37 | 1:25.3 | 51 |

## Decisions

- **Tempo:** 90 BPM. The official track is 1:39; 37 bars at 90 BPM is 98.7 s.
- **Key and tuning:** G minor / Bb major, standard tuning with capo 3. The MIDI
  stores sounding pitches.
- **Form:** the first page’s 37 bars are used as the complete form. The second
  page’s variation is not included.
- **Ornaments:** hammer-ons and pull-offs are simplified to the main note; the
  melodic shape is kept, but the fast grace-note figures are not literal.
- **Coda:** natural harmonics are written as fret-12 notes; they sound at the
  correct octave through the capo and remain inside the game range.
- **Scope:** solo fingerstyle guitar; the original piano, strings, bass and
  production are reduced to one guitar part.

## Cross-check

- Official track: 1:39 (99.0 s); the 37-bar arrangement is 98.7 s at 90 BPM.
- The MuseScore reference confirms the Bb major / G minor key and a form in the
  same length range.
- Range 46–79; max six simultaneous notes; max fret 12 (plus the coda
  harmonics). All notes are inside the game’s 40–79 range.
- The final G minor harmonic chord is the top of the game range (G5 = 79).

## Verification

- `make build`: 37 bars, 467 notes, 6 markers.
- `make verify`: 37 bars, 467 notes, 6 markers, max polyphony 6, 1:38.7.
- `make test`: structure, marker, pitch-range, polyphony and generated-file
  checks.
- No same-string overlaps inside a pattern.
