# Transcription workflow

1. **Find an authoritative source.** Prefer an official tab or sheet-music PDF from the artist. Record the URL, access date and checksum in the song's `sources/README.md`. For community and general MIDI libraries, see [MIDI sources](midi-sources.md).
2. **Map the song form.** Identify intro, verses, choruses, interludes and outro. Use lyrics/section labels and a full-song reference to confirm bar counts and repeats. Do not guess a repeat that is not supported by the recording or a reference.
3. **Transcribe the written bars into patterns.** Store notes as `[bar, beat, duration, string, fret, velocity]` in `transcription/patterns.yaml`. Use standard tuning: string 1 = high E, string 6 = low E.
4. **Build the arrangement.** Put the section order and repeat counts in `transcription/arrangement.yaml`. Variants can concatenate patterns.
5. **Build and verify.** Run `make build` and `make verify`. Investigate every error; do not silence checks.
6. **Cross-check.** Compare the patterns against the source PDF and the reference tab. Document any difference or arrangement decision in `transcription/notes.md`.
7. **Document the song.** Fill in `README.md`, `song.yaml` and the source credits. State what is included and what is omitted.
8. **Respect copyright.** Do not commit the official PDF or reference tab data. The code is MIT; the transcriptions are fan-made and non-commercial.
