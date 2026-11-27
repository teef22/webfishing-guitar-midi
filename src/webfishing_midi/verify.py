"""Verification helpers for the generated MIDI files."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

from mido import MidiFile, tempo2bpm

from .builder import (
    BEATS_PER_BAR,
    MIDI_MAX_PITCH,
    MIDI_MIN_PITCH,
    Arrangement,
    ExpandedVariant,
    SongData,
    duration_seconds,
    expand_variant,
)

MAX_FILE_BYTES = 3 * 1024 * 1024
MAX_POLYPHONY = 6


@dataclass
class VerificationResult:
    key: str
    path: Path
    bars: int
    notes: int
    duration: float
    markers: int
    max_polyphony: int
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def _absolute_messages(mid: MidiFile):
    tick = 0
    for message in mid.tracks[0]:
        tick += message.time
        yield tick, message


def verify_expanded(expanded: ExpandedVariant) -> list[str]:
    """Data-level checks before/after writing a MIDI file."""
    errors: list[str] = []
    total_ticks = expanded.total_bars * BEATS_PER_BAR * expanded.ppq

    if expanded.total_bars <= 0:
        errors.append("variant has no bars")
    if not expanded.notes:
        errors.append("variant has no notes")
    if not expanded.markers:
        errors.append("variant has no markers")
    if expanded.markers and expanded.markers[0].tick != 0:
        errors.append("first marker is not at tick 0")

    for marker in expanded.markers:
        if marker.tick % (BEATS_PER_BAR * expanded.ppq) != 0:
            errors.append(f"marker {marker.name!r} is not on a bar boundary")
        if not 0 <= marker.tick < total_ticks:
            errors.append(f"marker {marker.name!r} is outside the file")

    # Sweep line for maximum polyphony.
    events: list[tuple[int, int]] = []
    for note in expanded.notes:
        if not MIDI_MIN_PITCH <= note.pitch <= MIDI_MAX_PITCH:
            errors.append(f"note pitch {note.pitch} outside {MIDI_MIN_PITCH}..{MIDI_MAX_PITCH}")
        if note.duration_ticks <= 0:
            errors.append(f"note at bar {note.bar} has zero duration")
        if note.tick < 0 or note.tick + note.duration_ticks > total_ticks:
            errors.append(f"note at bar {note.bar} extends outside the file")
        events.append((note.tick, 1))
        events.append((note.tick + note.duration_ticks, -1))

    active = 0
    maximum = 0
    for _tick, delta in sorted(events, key=lambda item: (item[0], item[1])):
        active += delta
        maximum = max(maximum, active)
    if maximum > MAX_POLYPHONY:
        errors.append(f"max polyphony {maximum} exceeds {MAX_POLYPHONY}")

    return errors


def verify_midi(path: Path, expanded: ExpandedVariant, song: SongData) -> tuple[list[str], list[str], int]:
    """Verify a written MIDI file against its expanded data.

    Returns (errors, warnings, max_polyphony).
    """
    errors: list[str] = []
    warnings: list[str] = []

    if not path.is_file():
        return [f"missing file: {path}"], warnings, 0
    if path.stat().st_size > MAX_FILE_BYTES:
        errors.append(f"file is larger than {MAX_FILE_BYTES} bytes: {path.stat().st_size}")

    try:
        mid = MidiFile(path)
    except Exception as exc:  # noqa: BLE001 - report parse errors as verification failures
        return [f"cannot parse {path}: {exc}"], warnings, 0

    if mid.type != 1:
        errors.append(f"expected format 1, got format {mid.type}")
    if mid.ticks_per_beat != song.ppq:
        errors.append(f"expected {song.ppq} PPQ, got {mid.ticks_per_beat}")
    if len(mid.tracks) != 1:
        errors.append(f"expected one track, got {len(mid.tracks)}")

    messages = list(_absolute_messages(mid))
    if not messages:
        return ["MIDI file has no messages"], warnings, 0

    total_ticks = expanded.total_bars * BEATS_PER_BAR * song.ppq

    # Tempo and time signature.
    tempos = [msg for _tick, msg in messages if msg.type == "set_tempo"]
    if not tempos:
        errors.append("no tempo event")
    else:
        bpm = tempo2bpm(tempos[0].tempo)
        if abs(bpm - song.tempo_bpm) > 0.01:
            errors.append(f"tempo is {bpm:.3f} BPM, expected {song.tempo_bpm}")

    time_signatures = [msg for _tick, msg in messages if msg.type == "time_signature"]
    if not time_signatures:
        errors.append("no time signature event")
    elif (time_signatures[0].numerator, time_signatures[0].denominator) != song.time_signature:
        errors.append(
            "time signature is "
            f"{time_signatures[0].numerator}/{time_signatures[0].denominator}, "
            f"expected {song.time_signature[0]}/{song.time_signature[1]}"
        )

    # Markers.
    expected_markers = [(marker.tick, marker.name) for marker in expanded.markers]
    actual_markers = [(tick, msg.text) for tick, msg in messages if msg.type == "marker"]
    if actual_markers != expected_markers:
        errors.append(f"markers differ: expected {expected_markers}, got {actual_markers}")

    for tick, text in actual_markers:
        if tick % (BEATS_PER_BAR * song.ppq) != 0:
            errors.append(f"marker {text!r} is not on a bar boundary")

    # Note events: compare exact multisets to the expanded data.
    expected_on = Counter((note.tick, note.pitch, note.velocity) for note in expanded.notes)
    expected_off = Counter(
        (note.tick + note.duration_ticks, note.pitch) for note in expanded.notes
    )
    actual_on = Counter(
        (tick, msg.note, msg.velocity)
        for tick, msg in messages
        if msg.type == "note_on" and msg.velocity > 0
    )
    actual_off = Counter(
        (tick, msg.note)
        for tick, msg in messages
        if msg.type == "note_off" or (msg.type == "note_on" and msg.velocity == 0)
    )

    if actual_on != expected_on:
        missing = expected_on - actual_on
        extra = actual_on - expected_on
        errors.append(f"note-on events differ (missing={sum(missing.values())}, extra={sum(extra.values())})")
    if actual_off != expected_off:
        missing = expected_off - actual_off
        extra = actual_off - expected_off
        errors.append(f"note-off events differ (missing={sum(missing.values())}, extra={sum(extra.values())})")

    pitches = [note.pitch for note in expanded.notes]
    if pitches and (min(pitches) < MIDI_MIN_PITCH or max(pitches) > MIDI_MAX_PITCH):
        errors.append(f"pitch range {min(pitches)}..{max(pitches)} is outside the game range")

    # Polyphony and stuck notes.
    active: Counter[int] = Counter()
    maximum = 0
    for _tick, msg in messages:
        if msg.type == "note_on" and msg.velocity > 0:
            active[msg.note] += 1
            maximum = max(maximum, sum(active.values()))
        elif msg.type == "note_off" or (msg.type == "note_on" and msg.velocity == 0):
            if active[msg.note] > 0:
                active[msg.note] -= 1
                if active[msg.note] == 0:
                    del active[msg.note]
            else:
                errors.append(f"note-off without note-on for pitch {msg.note}")
    if active:
        errors.append(f"stuck notes at end: {sorted(active)}")
    if maximum > MAX_POLYPHONY:
        errors.append(f"max polyphony {maximum} exceeds {MAX_POLYPHONY}")

    # Length.
    last_tick = messages[-1][0]
    if last_tick != total_ticks:
        errors.append(f"last event at tick {last_tick}, expected {total_ticks}")
    expected_seconds = duration_seconds(expanded)
    if abs(mid.length - expected_seconds) > 0.05:
        warnings.append(
            f"length {mid.length:.3f}s differs from expected {expected_seconds:.3f}s"
        )

    return errors, warnings, maximum


def verify_variant(
    arrangement: Arrangement,
    key: str,
    output_dir: Path,
) -> VerificationResult:
    expanded = expand_variant(arrangement, key)
    path = output_dir / f"{arrangement.song.slug}.{key}.mid"

    errors = verify_expanded(expanded)
    midi_errors, warnings, max_polyphony = verify_midi(path, expanded, arrangement.song)
    errors.extend(midi_errors)

    return VerificationResult(
        key=key,
        path=path,
        bars=expanded.total_bars,
        notes=len(expanded.notes),
        duration=duration_seconds(expanded),
        markers=len(expanded.markers),
        max_polyphony=max_polyphony,
        errors=errors,
        warnings=warnings,
    )


def verify_all(
    arrangement: Arrangement,
    output_dir: Path,
    variants: Iterable[str] | None = None,
) -> list[VerificationResult]:
    keys = list(variants) if variants is not None else list(arrangement.variants)
    return [verify_variant(arrangement, key, output_dir) for key in keys]
