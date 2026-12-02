# MIDI conventions

## Naming

```text
<song-slug>.<variant>.mid
```

Examples: `full-circle.full.mid`, `full-circle.loop-verse.mid`.

Variants:

- `full` — complete song form, with section markers.
- `short` — official/condensed arrangement.
- `loop-verse` — seamless 8-bar loop.
- `loop-chorus` — seamless 8-bar loop.

## File format

- Standard MIDI File, format 1, one track.
- 480 PPQ.
- Time signature stored per song; 4/4, 3/4, 6/8 and other simple or compound meters are supported.
- Tempo stored in the file; song-specific. Optional bar-boundary tempo changes are supported.
- Optional `copyright` in `patterns.yaml` sets the MIDI copyright meta event.
- Channel 0, program 25 (acoustic steel guitar) for general MIDI playback.
- 3 MB maximum (the Webfishing MIDI Player limit).

## Notes

- Single acoustic-guitar arrangement; no drums, vocals or bass.
- Pitches stay within MIDI 40–79 (E2–G5), the game's range.
- Max six simultaneous notes; chords must stay within the six strings.
- Durations follow the source; an eighth note is 0.5 quarter-note beats. The final note is held.
- Optional `capo: N` in `patterns.yaml` adds N semitones to the sounding pitch; stored frets remain the source-tab positions.
- Velocity is approximate: accented first note of each bar, softer following notes.

## Markers and comments

MIDI has no literal comments or blank lines. Section names are stored as **marker meta events**; each marker is followed by a text event with its bar number. A DAW shows markers on the timeline; the Webfishing mods ignore them.

## Verification

`make verify` checks format, tempo, time signature, markers, exact note-on/off events, pitch range, polyphony, length and file size.
