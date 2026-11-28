from __future__ import annotations

from collections import Counter
from pathlib import Path

import pytest

from webfishing_midi.builder import (
    MIDI_MAX_PITCH,
    MIDI_MIN_PITCH,
    build_all,
    duration_seconds,
    expand_variant,
    load_arrangement,
)
from webfishing_midi.verify import verify_all, verify_expanded

REPO_ROOT = Path(__file__).resolve().parents[1]
ARRANGEMENT = (
    REPO_ROOT
    / "songs"
    / "christopher-larkin"
    / "nyleth"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Part 1": 53,
    "Part 2": 42,
    "Part 3": 51,
    "Part 4": 63,
    "Part 5": 53,
    "Part 6": 67,
    "Outro": 38,
}

MARKERS = [
    (1, "Part 1"),
    (9, "Part 2"),
    (17, "Part 3"),
    (25, "Part 4"),
    (33, "Part 5"),
    (41, "Part 6"),
    (49, "Outro"),
]

PATTERN_BARS = {
    "part-1": 8,
    "part-2": 8,
    "part-3": 8,
    "part-4": 8,
    "part-5": 8,
    "part-6": 8,
    "outro": 7,
}

PATTERN_NOTES = {
    "part-1": 53,
    "part-2": 42,
    "part-3": 51,
    "part-4": 63,
    "part-5": 53,
    "part-6": 67,
    "outro": 38,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 85
    assert arrangement.song.time_signature == (4, 4)
    assert expanded.total_bars == 55
    assert len(expanded.notes) == 367
    assert len(expanded.markers) == 7
    assert duration_seconds(expanded) == pytest.approx(155.29, abs=0.01)

    assert expanded.notes[0].pitch == 40
    assert expanded.notes[-1].pitch == 57
    assert min(note.pitch for note in expanded.notes) == 40
    assert max(note.pitch for note in expanded.notes) == 74
    assert all(MIDI_MIN_PITCH <= note.pitch <= MIDI_MAX_PITCH for note in expanded.notes)
    assert max(note.velocity for note in expanded.notes) <= 127
    assert not verify_expanded(expanded)


def test_markers_and_sections(arrangement):
    expanded = expand_variant(arrangement, "full")
    assert [(marker.bar, marker.name) for marker in expanded.markers] == MARKERS

    counts = Counter(note.section for note in expanded.notes)
    assert counts == SECTION_COUNTS


def test_patterns(arrangement):
    patterns = arrangement.song.patterns
    assert list(patterns) == list(PATTERN_BARS)
    assert {name: pattern.bars for name, pattern in patterns.items()} == PATTERN_BARS
    assert {name: len(pattern.notes) for name, pattern in patterns.items()} == PATTERN_NOTES


def test_generated_file_verifies(arrangement, tmp_path):
    built = build_all(arrangement, tmp_path)
    assert [expanded.key for _path, expanded in built] == ["full"]

    results = verify_all(arrangement, tmp_path)
    assert results[0].ok, results[0].errors
    assert results[0].max_polyphony == 6
    assert results[0].bars == 55
    assert results[0].notes == 367
    assert results[0].markers == 7

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
