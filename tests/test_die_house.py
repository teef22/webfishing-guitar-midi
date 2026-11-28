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
    / "die-house"
    / "transcription"
    / "arrangement.yaml"
)

PART_COUNTS = {
    "Part 1": 148,
    "Part 2": 243,
    "Part 3": 139,
    "Part 4": 120,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 160
    assert expanded.total_bars == 61
    assert len(expanded.notes) == 650
    assert len(expanded.markers) == 4
    assert duration_seconds(expanded) == pytest.approx(91.5, abs=0.01)

    assert expanded.notes[0].pitch == 52
    assert expanded.notes[-1].pitch == 59
    assert all(MIDI_MIN_PITCH <= note.pitch <= MIDI_MAX_PITCH for note in expanded.notes)
    assert max(note.velocity for note in expanded.notes) <= 127
    assert not verify_expanded(expanded)


def test_markers_and_parts(arrangement):
    expanded = expand_variant(arrangement, "full")
    expected = [(1 + 16 * index, f"Part {index + 1}") for index in range(4)]
    assert [(marker.bar, marker.name) for marker in expanded.markers] == expected

    counts = Counter(note.section for note in expanded.notes)
    assert counts == PART_COUNTS


def test_patterns(arrangement):
    patterns = arrangement.song.patterns
    assert list(patterns) == [f"part-{i}" for i in range(1, 5)]
    assert all(patterns[f"part-{i}"].bars == 16 for i in range(1, 4))
    assert patterns["part-4"].bars == 13


def test_generated_file_verifies(arrangement, tmp_path):
    built = build_all(arrangement, tmp_path)
    assert [expanded.key for _path, expanded in built] == ["full"]

    results = verify_all(arrangement, tmp_path)
    assert results[0].ok, results[0].errors
    assert results[0].max_polyphony == 6
    assert results[0].bars == 61
    assert results[0].notes == 650
    assert results[0].markers == 4

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
