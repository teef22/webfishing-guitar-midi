"""Build Webfishing guitar MIDI files from pattern/arrangement YAML."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

import yaml
from mido import Message, MetaMessage, MidiFile, MidiTrack, bpm2tempo

MIDI_PPQ = 480
MIDI_MIN_PITCH = 40
MIDI_MAX_PITCH = 79
DEFAULT_COPYRIGHT = (
    "Fan-made transcription for personal use. Original song (c) Half Moon Run."
)
# Allow tiny differences from rounded YAML values (e.g. 0.666667 + 2.66667).
TIME_EPSILON = 1e-4


def bar_length_in_beats(time_signature: tuple[int, int]) -> float:
    """Return the bar length in quarter-note beats."""
    numerator, denominator = time_signature
    return numerator * 4 / denominator


class TranscriptionError(ValueError):
    """Raised when the transcription data is invalid."""


def _int(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TranscriptionError(f"{name} must be an integer, got {value!r}")
    return value


def _float(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TranscriptionError(f"{name} must be a number, got {value!r}")
    return float(value)


def _str(value: Any, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise TranscriptionError(f"{name} must be a non-empty string")
    return value.strip()


@dataclass(frozen=True)
class PatternNote:
    bar: int
    beat: float
    duration: float
    string: int
    fret: int
    velocity: int

    def pitch(self, tuning: tuple[int, ...], capo: int = 0) -> int:
        return tuning[self.string - 1] + self.fret + capo


@dataclass(frozen=True)
class Pattern:
    name: str
    bars: int
    notes: tuple[PatternNote, ...]


@dataclass(frozen=True)
class SongData:
    song: str
    artist: str
    slug: str
    tempo_bpm: int
    time_signature: tuple[int, int]
    ppq: int
    tuning: tuple[int, ...]
    patterns: dict[str, Pattern]
    capo: int = 0
    # (1-based bar, BPM) changes after the initial tempo.
    tempo_changes: tuple[tuple[int, int], ...] = ()
    copyright_text: str = DEFAULT_COPYRIGHT

    @property
    def beats_per_bar(self) -> float:
        return bar_length_in_beats(self.time_signature)

    @property
    def ticks_per_bar(self) -> int:
        return round(self.beats_per_bar * self.ppq)


@dataclass(frozen=True)
class Section:
    name: str
    patterns: tuple[str, ...]


@dataclass(frozen=True)
class Variant:
    key: str
    title: str
    description: str
    sections: tuple[Section, ...]


@dataclass(frozen=True)
class Arrangement:
    song: SongData
    variants: dict[str, Variant]
    source_path: Path


@dataclass(frozen=True)
class ExpandedNote:
    tick: int
    duration_ticks: int
    pitch: int
    velocity: int
    section: str
    pattern: str
    bar: int


@dataclass(frozen=True)
class Marker:
    tick: int
    name: str
    bar: int


@dataclass(frozen=True)
class ExpandedVariant:
    key: str
    title: str
    description: str
    notes: tuple[ExpandedNote, ...]
    markers: tuple[Marker, ...]
    total_bars: int
    ppq: int
    tempo_bpm: int
    time_signature: tuple[int, int]
    tempo_changes: tuple[tuple[int, int], ...] = ()

    @property
    def beats_per_bar(self) -> float:
        return bar_length_in_beats(self.time_signature)

    @property
    def ticks_per_bar(self) -> int:
        return round(self.beats_per_bar * self.ppq)


def load_song(patterns_path: Path) -> SongData:
    """Load and validate the pattern file."""
    raw = yaml.safe_load(patterns_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise TranscriptionError(f"{patterns_path}: top level must be a mapping")
    if raw.get("version") != 1:
        raise TranscriptionError(f"{patterns_path}: unsupported version {raw.get('version')!r}")

    song = _str(raw.get("song"), "song")
    artist = _str(raw.get("artist"), "artist")
    slug = _str(raw.get("slug"), "slug")
    tempo_bpm = _int(raw.get("tempo_bpm"), "tempo_bpm")
    if not 20 <= tempo_bpm <= 400:
        raise TranscriptionError(f"tempo_bpm out of range: {tempo_bpm}")

    tempo_changes_raw = raw.get("tempo_changes", [])
    if not isinstance(tempo_changes_raw, list):
        raise TranscriptionError("tempo_changes must be a list")
    tempo_changes: list[tuple[int, int]] = []
    for index, item in enumerate(tempo_changes_raw):
        what = f"tempo_changes item {index + 1}"
        if not isinstance(item, dict):
            raise TranscriptionError(f"{what}: expected a mapping with bar and bpm")
        bar = _int(item.get("bar"), f"{what} bar")
        bpm = _int(item.get("bpm"), f"{what} bpm")
        if bar < 2:
            raise TranscriptionError(f"{what}: bar must be 2 or later")
        if not 20 <= bpm <= 400:
            raise TranscriptionError(f"{what}: bpm out of range: {bpm}")
        if tempo_changes and bar <= tempo_changes[-1][0]:
            raise TranscriptionError(f"{what}: bars must be strictly increasing")
        tempo_changes.append((bar, bpm))

    ts = raw.get("time_signature")
    if not isinstance(ts, list) or len(ts) != 2:
        raise TranscriptionError("time_signature must be [numerator, denominator]")
    time_signature = (_int(ts[0], "time_signature numerator"), _int(ts[1], "time_signature denominator"))
    if time_signature[0] <= 0 or time_signature[1] not in (1, 2, 4, 8, 16, 32):
        raise TranscriptionError(f"unsupported time signature {time_signature[0]}/{time_signature[1]}")
    bar_beats = bar_length_in_beats(time_signature)

    tuning_raw = raw.get("tuning")
    if not isinstance(tuning_raw, list) or len(tuning_raw) != 6:
        raise TranscriptionError("tuning must be a list of six MIDI pitches")
    tuning = tuple(_int(v, "tuning pitch") for v in tuning_raw)
    if any(not 0 <= p <= 127 for p in tuning):
        raise TranscriptionError("tuning pitches must be valid MIDI notes")
    capo = _int(raw.get("capo", 0), "capo")
    if not 0 <= capo <= 12:
        raise TranscriptionError("capo must be 0..12")
    copyright_text = _str(raw.get("copyright", DEFAULT_COPYRIGHT), "copyright")

    patterns_raw = raw.get("patterns")
    if not isinstance(patterns_raw, dict) or not patterns_raw:
        raise TranscriptionError("patterns must be a non-empty mapping")

    patterns: dict[str, Pattern] = {}
    for name, pdata in patterns_raw.items():
        if not isinstance(name, str) or not name:
            raise TranscriptionError("pattern names must be non-empty strings")
        if not isinstance(pdata, dict):
            raise TranscriptionError(f"pattern {name!r} must be a mapping")
        bars = _int(pdata.get("bars"), f"pattern {name} bars")
        if bars <= 0:
            raise TranscriptionError(f"pattern {name} bars must be positive")
        notes_raw = pdata.get("notes")
        if not isinstance(notes_raw, list):
            raise TranscriptionError(f"pattern {name} notes must be a list")

        notes: list[PatternNote] = []
        for index, item in enumerate(notes_raw):
            what = f"pattern {name} note {index + 1}"
            if not isinstance(item, list) or len(item) not in (5, 6):
                raise TranscriptionError(f"{what}: expected [bar, beat, duration, string, fret, velocity?]")
            bar = _int(item[0], f"{what} bar")
            beat = _float(item[1], f"{what} beat")
            duration = _float(item[2], f"{what} duration")
            string = _int(item[3], f"{what} string")
            fret = _int(item[4], f"{what} fret")
            velocity = _int(item[5], f"{what} velocity") if len(item) == 6 else 72

            if not 0 <= bar < bars:
                raise TranscriptionError(f"{what}: bar {bar} outside 0..{bars - 1}")
            if not 0 <= beat < bar_beats:
                raise TranscriptionError(
                    f"{what}: beat {beat} outside one "
                    f"{time_signature[0]}/{time_signature[1]} bar"
                )
            if duration <= 0:
                raise TranscriptionError(f"{what}: duration must be positive")
            if beat + duration > bar_beats + TIME_EPSILON:
                raise TranscriptionError(f"{what}: note crosses the bar boundary")
            if not 1 <= string <= 6:
                raise TranscriptionError(f"{what}: string must be 1..6")
            if not 0 <= fret <= 15:
                raise TranscriptionError(f"{what}: fret must be 0..15")
            if not 0 <= velocity <= 127:
                raise TranscriptionError(f"{what}: velocity must be 0..127")

            pitch = tuning[string - 1] + fret + capo
            if not MIDI_MIN_PITCH <= pitch <= MIDI_MAX_PITCH:
                raise TranscriptionError(
                    f"{what}: pitch {pitch} outside Webfishing range "
                    f"{MIDI_MIN_PITCH}..{MIDI_MAX_PITCH}"
                )
            notes.append(PatternNote(bar, beat, duration, string, fret, velocity))

        # A string can only sound one note at a time. Check within the pattern.
        by_string: dict[int, list[PatternNote]] = {}
        for note in notes:
            by_string.setdefault(note.string, []).append(note)
        for string, string_notes in by_string.items():
            string_notes.sort(key=lambda n: (n.bar, n.beat))
            previous_end = -1.0
            for note in string_notes:
                start = note.bar * bar_beats + note.beat
                end = start + note.duration
                if start < previous_end - TIME_EPSILON:
                    raise TranscriptionError(
                        f"pattern {name}: notes overlap on string {string} "
                        f"at bar {note.bar + 1}, beat {note.beat:g}"
                    )
                previous_end = end

        patterns[name] = Pattern(name, bars, tuple(notes))

    return SongData(
        song=song,
        artist=artist,
        slug=slug,
        tempo_bpm=tempo_bpm,
        time_signature=time_signature,
        ppq=MIDI_PPQ,
        tuning=tuning,
        patterns=patterns,
        capo=capo,
        tempo_changes=tuple(tempo_changes),
        copyright_text=copyright_text,
    )


def load_arrangement(path: Path) -> Arrangement:
    """Load the arrangement and its referenced pattern file."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise TranscriptionError(f"{path}: top level must be a mapping")
    if raw.get("version") != 1:
        raise TranscriptionError(f"{path}: unsupported version {raw.get('version')!r}")

    patterns_file = _str(raw.get("patterns_file", "patterns.yaml"), "patterns_file")
    patterns_path = (path.parent / patterns_file).resolve()
    song = load_song(patterns_path)

    variants_raw = raw.get("variants")
    if not isinstance(variants_raw, dict) or not variants_raw:
        raise TranscriptionError("variants must be a non-empty mapping")

    variants: dict[str, Variant] = {}
    for key, vdata in variants_raw.items():
        if not isinstance(key, str) or not key:
            raise TranscriptionError("variant keys must be non-empty strings")
        if not isinstance(vdata, dict):
            raise TranscriptionError(f"variant {key!r} must be a mapping")
        title = _str(vdata.get("title", key), f"variant {key} title")
        description_value = vdata.get("description", "")
        if not isinstance(description_value, str):
            raise TranscriptionError(f"variant {key} description must be a string")
        description = description_value.strip()
        sections_raw = vdata.get("sections")
        if not isinstance(sections_raw, list) or not sections_raw:
            raise TranscriptionError(f"variant {key}: sections must be a non-empty list")

        sections: list[Section] = []
        seen_names: set[str] = set()
        for sdata in sections_raw:
            if not isinstance(sdata, dict):
                raise TranscriptionError(f"variant {key}: each section must be a mapping")
            name = _str(sdata.get("name"), f"variant {key} section name")
            if name in seen_names:
                raise TranscriptionError(f"variant {key}: duplicate section name {name!r}")
            seen_names.add(name)
            pats = sdata.get("patterns")
            if not isinstance(pats, list) or not pats:
                raise TranscriptionError(f"variant {key} section {name!r}: patterns must be a non-empty list")
            pattern_names: list[str] = []
            for pattern_name in pats:
                if not isinstance(pattern_name, str) or pattern_name not in song.patterns:
                    raise TranscriptionError(
                        f"variant {key} section {name!r}: unknown pattern {pattern_name!r}"
                    )
                pattern_names.append(pattern_name)
            sections.append(Section(name, tuple(pattern_names)))

        variants[key] = Variant(key, title, description, tuple(sections))

    return Arrangement(song, variants, path)


def expand_variant(arrangement: Arrangement, key: str) -> ExpandedVariant:
    """Expand a variant's sections and patterns into absolute notes and markers."""
    if key not in arrangement.variants:
        raise TranscriptionError(f"unknown variant {key!r}")
    song = arrangement.song
    variant = arrangement.variants[key]
    ppq = song.ppq

    notes: list[ExpandedNote] = []
    markers: list[Marker] = []
    start_bar = 0
    bar_ticks = song.ticks_per_bar

    for section in variant.sections:
        marker_tick = start_bar * bar_ticks
        markers.append(Marker(marker_tick, section.name, start_bar + 1))
        for pattern_name in section.patterns:
            pattern = song.patterns[pattern_name]
            for note in pattern.notes:
                absolute_bar = start_bar + note.bar
                start_tick = absolute_bar * bar_ticks + round(note.beat * ppq)
                duration_ticks = round(note.duration * ppq)
                notes.append(
                    ExpandedNote(
                        tick=start_tick,
                        duration_ticks=duration_ticks,
                        pitch=note.pitch(song.tuning, song.capo),
                        velocity=note.velocity,
                        section=section.name,
                        pattern=pattern_name,
                        bar=absolute_bar + 1,
                    )
                )
            start_bar += pattern.bars

    total_bars = start_bar
    total_ticks = total_bars * bar_ticks
    if total_bars <= 0:
        raise TranscriptionError(f"variant {key}: expansion produced no bars")
    for bar, _bpm in song.tempo_changes:
        if bar > total_bars:
            raise TranscriptionError(
                f"variant {key}: tempo change at bar {bar} is past the end ({total_bars})"
            )

    for note in notes:
        if note.tick < 0 or note.tick + note.duration_ticks > total_ticks + 1:
            raise TranscriptionError(
                f"variant {key}: note at bar {note.bar} extends past the end of the file"
            )
    for marker in markers:
        if marker.tick % bar_ticks != 0:
            raise TranscriptionError(f"variant {key}: marker {marker.name!r} is not on a bar boundary")

    notes.sort(key=lambda n: (n.tick, n.pitch, n.section, n.pattern))
    markers.sort(key=lambda m: m.tick)
    return ExpandedVariant(
        key=variant.key,
        title=variant.title,
        description=variant.description,
        notes=tuple(notes),
        markers=tuple(markers),
        total_bars=total_bars,
        ppq=ppq,
        tempo_bpm=song.tempo_bpm,
        time_signature=song.time_signature,
        tempo_changes=song.tempo_changes,
    )


def write_midi(expanded: ExpandedVariant, song: SongData, output_path: Path) -> Path:
    """Write a format-1 MIDI file with one guitar track and section markers."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    mid = MidiFile(type=1, ticks_per_beat=song.ppq)
    track = MidiTrack()
    mid.tracks.append(track)

    events: list[tuple[int, int, int, Message | MetaMessage]] = []
    sequence = 0

    def add(tick: int, priority: int, message: Message | MetaMessage) -> None:
        nonlocal sequence
        events.append((int(tick), priority, sequence, message))
        sequence += 1

    # Priority order at the same tick: meta/text/marker, program, note-off, note-on.
    add(0, 0, MetaMessage("track_name", name=f"{song.song} - {song.artist} (guitar)"))
    add(0, 0, MetaMessage("set_tempo", tempo=bpm2tempo(song.tempo_bpm)))
    for bar, bpm in expanded.tempo_changes:
        add((bar - 1) * expanded.ticks_per_bar, 0, MetaMessage("set_tempo", tempo=bpm2tempo(bpm)))
    add(
        0,
        0,
        MetaMessage(
            "time_signature",
            numerator=song.time_signature[0],
            denominator=song.time_signature[1],
            clocks_per_click=24,
            notated_32nd_notes_per_beat=8,
        ),
    )
    add(
        0,
        0,
        MetaMessage(
            "copyright",
            text=song.copyright_text,
        ),
    )
    add(
        0,
        0,
        MetaMessage(
            "text",
            text=f"Webfishing guitar | {expanded.title} | {expanded.description}",
        ),
    )
    add(0, 1, Message("program_change", channel=0, program=25))  # acoustic steel guitar

    for marker in expanded.markers:
        add(marker.tick, 0, MetaMessage("marker", text=marker.name))
        add(marker.tick, 0, MetaMessage("text", text=f"Bar {marker.bar}"))

    for note in expanded.notes:
        add(note.tick, 2, Message("note_on", channel=0, note=note.pitch, velocity=note.velocity))
        add(
            note.tick + note.duration_ticks,
            1,
            Message("note_off", channel=0, note=note.pitch, velocity=0),
        )

    total_ticks = expanded.total_bars * expanded.ticks_per_bar
    add(total_ticks, 9, MetaMessage("end_of_track"))

    events.sort(key=lambda item: (item[0], item[1], item[2]))
    previous_tick = 0
    for tick, _priority, _sequence, message in events:
        message.time = tick - previous_tick
        previous_tick = tick
        track.append(message)

    mid.save(output_path)
    return output_path


def build_variant(
    arrangement: Arrangement, key: str, output_dir: Path
) -> tuple[Path, ExpandedVariant]:
    expanded = expand_variant(arrangement, key)
    output_path = output_dir / f"{arrangement.song.slug}.{key}.mid"
    write_midi(expanded, arrangement.song, output_path)
    return output_path, expanded


def build_all(
    arrangement: Arrangement,
    output_dir: Path,
    variants: Iterable[str] | None = None,
) -> list[tuple[Path, ExpandedVariant]]:
    keys = list(variants) if variants is not None else list(arrangement.variants)
    results: list[tuple[Path, ExpandedVariant]] = []
    for key in keys:
        results.append(build_variant(arrangement, key, output_dir))
    return results


def duration_seconds(expanded: ExpandedVariant) -> float:
    if not expanded.tempo_changes:
        return expanded.total_bars * expanded.beats_per_bar * 60.0 / expanded.tempo_bpm

    total = 0.0
    change_index = 0
    tempo = expanded.tempo_bpm
    for bar in range(1, expanded.total_bars + 1):
        while (
            change_index < len(expanded.tempo_changes)
            and expanded.tempo_changes[change_index][0] <= bar
        ):
            tempo = expanded.tempo_changes[change_index][1]
            change_index += 1
        total += expanded.beats_per_bar * 60.0 / tempo
    return total
