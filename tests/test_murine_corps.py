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
    / "kristofer-maddigan"
    / "murine-corps"
    / "transcription"
    / "arrangement.yaml"
)

PART_COUNTS = {
    "Part 1": 246,
    "Part 2": 267,
    "Part 3": 308,
    "Part 4": 208,
    "Part 5": 415,
    "Part 6": 168,
    "Part 7": 219,
    "Part 8": 200,
    "Part 9": 328,
    "Part 10": 23,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 142
    assert expanded.total_bars == 148
    assert len(expanded.notes) == 2382
    assert len(expanded.markers) == 10
    assert duration_seconds(expanded) == pytest.approx(250.14, abs=0.01)

    assert expanded.notes[0].pitch == 57
    assert expanded.notes[-1].pitch == 74
    assert all(MIDI_MIN_PITCH <= note.pitch <= MIDI_MAX_PITCH for note in expanded.notes)
    assert max(note.velocity for note in expanded.notes) <= 127
    assert not verify_expanded(expanded)


def test_markers_and_parts(arrangement):
    expanded = expand_variant(arrangement, "full")
    expected = [(1 + 16 * index, f"Part {index + 1}") for index in range(10)]
    assert [(marker.bar, marker.name) for marker in expanded.markers] == expected

    counts = Counter(note.section for note in expanded.notes)
    assert counts == PART_COUNTS


def test_patterns(arrangement):
    patterns = arrangement.song.patterns
    assert list(patterns) == [f"part-{i}" for i in range(1, 11)]
    assert all(patterns[f"part-{i}"].bars == 16 for i in range(1, 10))
    assert patterns["part-10"].bars == 4


def test_generated_file_verifies(arrangement, tmp_path):
    built = build_all(arrangement, tmp_path)
    assert [expanded.key for _path, expanded in built] == ["full"]

    results = verify_all(arrangement, tmp_path)
    assert results[0].ok, results[0].errors
    assert results[0].max_polyphony == 6
    assert results[0].bars == 148
    assert results[0].notes == 2382
    assert results[0].markers == 10

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
