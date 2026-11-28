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
    / "floral-fury"
    / "transcription"
    / "arrangement.yaml"
)

PART_COUNTS = {
    "Part 1": 49,
    "Part 2": 176,
    "Part 3": 65,
    "Part 4": 153,
    "Part 5": 197,
    "Part 6": 65,
    "Part 7": 16,
    "Part 8": 76,
    "Part 9": 166,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 151
    assert expanded.total_bars == 142
    assert len(expanded.notes) == 963
    assert len(expanded.markers) == 9
    assert duration_seconds(expanded) == pytest.approx(225.70, abs=0.01)

    assert expanded.notes[0].pitch == 74
    assert expanded.notes[-1].pitch == 79
    assert all(MIDI_MIN_PITCH <= note.pitch <= MIDI_MAX_PITCH for note in expanded.notes)
    assert max(note.velocity for note in expanded.notes) <= 127
    assert not verify_expanded(expanded)


def test_markers_and_parts(arrangement):
    expanded = expand_variant(arrangement, "full")
    expected = [
        (1, "Part 1"),
        (18, "Part 2"),
        (34, "Part 3"),
        (50, "Part 4"),
        (66, "Part 5"),
        (82, "Part 6"),
        (98, "Part 7"),
        (114, "Part 8"),
        (130, "Part 9"),
    ]
    assert [(marker.bar, marker.name) for marker in expanded.markers] == expected

    counts = Counter(note.section for note in expanded.notes)
    assert counts == PART_COUNTS


def test_patterns(arrangement):
    patterns = arrangement.song.patterns
    assert list(patterns) == ["intro"] + [f"part-{i}" for i in range(2, 10)]
    assert patterns["intro"].bars == 17
    assert all(patterns[f"part-{i}"].bars == 16 for i in range(2, 9))
    assert patterns["part-9"].bars == 13


def test_generated_file_verifies(arrangement, tmp_path):
    built = build_all(arrangement, tmp_path)
    assert [expanded.key for _path, expanded in built] == ["full"]

    results = verify_all(arrangement, tmp_path)
    assert results[0].ok, results[0].errors
    assert results[0].max_polyphony == 3
    assert results[0].bars == 142
    assert results[0].notes == 963
    assert results[0].markers == 9

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
