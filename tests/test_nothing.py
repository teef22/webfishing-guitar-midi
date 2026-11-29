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
    / "steve-lacy"
    / "nothing"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Part 1": 64,
    "Part 2": 72,
    "Part 3": 71,
    "Part 4": 88,
    "Part 5": 86,
    "Part 6": 76,
    "Part 7": 73,
    "Part 8": 72,
    "Part 9": 69,
    "Part 10": 2,
}

MARKERS = [
    (1, "Part 1"),
    (9, "Part 2"),
    (17, "Part 3"),
    (25, "Part 4"),
    (33, "Part 5"),
    (41, "Part 6"),
    (49, "Part 7"),
    (57, "Part 8"),
    (65, "Part 9"),
    (73, "Part 10"),
]

PATTERN_BARS = {
    "part-1": 8,
    "part-2": 8,
    "part-3": 8,
    "part-4": 8,
    "part-5": 8,
    "part-6": 8,
    "part-7": 8,
    "part-8": 8,
    "part-9": 8,
    "part-10": 2,
}

PATTERN_NOTES = {
    "part-1": 64,
    "part-2": 72,
    "part-3": 71,
    "part-4": 88,
    "part-5": 86,
    "part-6": 76,
    "part-7": 73,
    "part-8": 72,
    "part-9": 69,
    "part-10": 2,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 94
    assert arrangement.song.time_signature == (3, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 74
    assert len(expanded.notes) == 673
    assert len(expanded.markers) == 10
    assert duration_seconds(expanded) == pytest.approx(141.70, abs=0.01)

    assert expanded.notes[0].pitch == 50
    assert expanded.notes[-1].pitch == 57
    assert min(note.pitch for note in expanded.notes) == 43
    assert max(note.pitch for note in expanded.notes) == 69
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
    assert results[0].max_polyphony == 3
    assert results[0].bars == 74
    assert results[0].notes == 673
    assert results[0].markers == 10

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
