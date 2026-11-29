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
    / "radiohead"
    / "house-of-cards"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 147,
    "Part 1": 241,
    "Part 2": 335,
    "Part 3": 310,
    "Part 4": 271,
    "Part 5": 333,
    "Part 6": 309,
    "Part 7": 285,
    "Part 8": 280,
    "Outro": 209,
}

MARKERS = [
    (1, "Intro"),
    (9, "Part 1"),
    (25, "Part 2"),
    (41, "Part 3"),
    (57, "Part 4"),
    (73, "Part 5"),
    (89, "Part 6"),
    (105, "Part 7"),
    (121, "Part 8"),
    (137, "Outro"),
]

PATTERN_BARS = {
    "intro": 8,
    "part-1": 16,
    "part-2": 16,
    "part-3": 16,
    "part-4": 16,
    "part-5": 16,
    "part-6": 16,
    "part-7": 16,
    "part-8": 16,
    "outro": 12,
}

PATTERN_NOTES = {
    "intro": 147,
    "part-1": 241,
    "part-2": 335,
    "part-3": 310,
    "part-4": 271,
    "part-5": 333,
    "part-6": 309,
    "part-7": 285,
    "part-8": 280,
    "outro": 209,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 112
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 148
    assert len(expanded.notes) == 2720
    assert len(expanded.markers) == 10
    assert duration_seconds(expanded) == pytest.approx(317.14, abs=0.01)

    assert expanded.notes[0].pitch == 43
    assert expanded.notes[-1].pitch == 53
    assert min(note.pitch for note in expanded.notes) == 43
    assert max(note.pitch for note in expanded.notes) == 75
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
    assert results[0].max_polyphony == 5
    assert results[0].bars == 148
    assert results[0].notes == 2720
    assert results[0].markers == 10

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
