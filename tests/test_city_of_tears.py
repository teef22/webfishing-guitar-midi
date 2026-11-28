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
    / "city-of-tears"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Part 1": 101,
    "Part 2": 105,
    "Part 3": 104,
    "Part 4": 117,
    "Part 5": 121,
    "Part 6": 140,
    "Slow": 35,
    "Finale": 167,
    "Outro": 48,
}

MARKERS = [
    (1, "Part 1"),
    (17, "Part 2"),
    (33, "Part 3"),
    (49, "Part 4"),
    (65, "Part 5"),
    (81, "Part 6"),
    (101, "Slow"),
    (109, "Finale"),
    (129, "Outro"),
]

PATTERN_BARS = {
    "part-1": 16,
    "part-2": 16,
    "part-3": 16,
    "part-4": 16,
    "part-5": 16,
    "part-6": 20,
    "slow": 8,
    "finale": 20,
    "outro": 5,
}

PATTERN_NOTES = {
    "part-1": 101,
    "part-2": 105,
    "part-3": 104,
    "part-4": 117,
    "part-5": 121,
    "part-6": 140,
    "slow": 35,
    "finale": 167,
    "outro": 48,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 165
    assert arrangement.song.tempo_changes == ((101, 90),)
    assert arrangement.song.time_signature == (3, 4)
    assert expanded.total_bars == 133
    assert len(expanded.notes) == 938
    assert len(expanded.markers) == 9
    assert duration_seconds(expanded) == pytest.approx(175.09, abs=0.01)

    assert expanded.notes[0].pitch == 51
    assert expanded.notes[-1].pitch == 60
    assert min(note.pitch for note in expanded.notes) == 43
    assert max(note.pitch for note in expanded.notes) == 77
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
    assert results[0].bars == 133
    assert results[0].notes == 938
    assert results[0].markers == 9

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
