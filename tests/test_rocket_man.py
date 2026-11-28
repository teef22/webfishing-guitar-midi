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
    / "elton-john"
    / "rocket-man"
    / "transcription"
    / "arrangement.yaml"
)


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.capo == 3
    assert arrangement.song.tempo_bpm == 140
    assert expanded.total_bars == 130
    assert len(expanded.notes) == 1144
    assert len(expanded.markers) == 8
    assert duration_seconds(expanded) == pytest.approx(222.86, abs=0.01)

    assert expanded.notes[0].pitch == 43
    assert expanded.notes[-1].pitch == 62
    assert all(MIDI_MIN_PITCH <= note.pitch <= MIDI_MAX_PITCH for note in expanded.notes)
    assert max(note.velocity for note in expanded.notes) <= 127
    assert not verify_expanded(expanded)


def test_markers_and_parts(arrangement):
    expanded = expand_variant(arrangement, "full")
    expected = [
        (1, "Part 1"),
        (17, "Part 2"),
        (33, "Part 3"),
        (49, "Part 4"),
        (65, "Part 5"),
        (81, "Part 6"),
        (97, "Part 7"),
        (113, "Part 8"),
    ]
    assert [(marker.bar, marker.name) for marker in expanded.markers] == expected

    counts = Counter(note.section for note in expanded.notes)
    assert counts == {
        "Part 1": 110,
        "Part 2": 155,
        "Part 3": 159,
        "Part 4": 156,
        "Part 5": 116,
        "Part 6": 152,
        "Part 7": 159,
        "Part 8": 137,
    }


def test_patterns(arrangement):
    patterns = arrangement.song.patterns
    assert list(patterns) == [f"part-{i}" for i in range(1, 9)]
    assert [patterns[f"part-{i}"].bars for i in range(1, 8)] == [16] * 7
    assert patterns["part-8"].bars == 18


def test_generated_file_verifies(arrangement, tmp_path):
    built = build_all(arrangement, tmp_path)
    assert [expanded.key for _path, expanded in built] == ["full"]

    results = verify_all(arrangement, tmp_path)
    assert results[0].ok, results[0].errors
    assert results[0].max_polyphony == 6
    assert results[0].bars == 130
    assert results[0].notes == 1144
    assert results[0].markers == 8

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
