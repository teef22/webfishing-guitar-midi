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
    / "akira-yamaoka"
    / "waiting-for-you"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 329,
    "Part 1": 70,
    "Part 2": 315,
    "Part 3": 420,
    "Part 4": 437,
    "Part 5": 500,
    "Part 6": 608,
    "Outro": 722,
}

MARKERS = [
    (1, "Intro"),
    (28, "Part 1"),
    (60, "Part 2"),
    (92, "Part 3"),
    (124, "Part 4"),
    (156, "Part 5"),
    (188, "Part 6"),
    (220, "Outro"),
]

PATTERN_BARS = {
    "intro": 27,
    "part-1": 32,
    "part-2": 32,
    "part-3": 32,
    "part-4": 32,
    "part-5": 32,
    "part-6": 32,
    "outro": 48,
}

PATTERN_NOTES = {
    "intro": 329,
    "part-1": 70,
    "part-2": 315,
    "part-3": 420,
    "part-4": 437,
    "part-5": 500,
    "part-6": 608,
    "outro": 722,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 95
    assert arrangement.song.time_signature == (2, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 267
    assert len(expanded.notes) == 3401
    assert len(expanded.markers) == 8
    assert duration_seconds(expanded) == pytest.approx(337.26, abs=0.01)

    assert expanded.notes[0].pitch == 51
    assert expanded.notes[-1].pitch == 51
    assert min(note.pitch for note in expanded.notes) == 42
    assert max(note.pitch for note in expanded.notes) == 78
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
    assert results[0].bars == 267
    assert results[0].notes == 3401
    assert results[0].markers == 8

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
