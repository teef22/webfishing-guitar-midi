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
    / "choral-chambers"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Part 1": 115,
    "Part 2": 110,
    "Part 3": 89,
    "Part 4": 106,
    "Part 5": 83,
    "Outro": 19,
}

MARKERS = [
    (1, "Part 1"),
    (17, "Part 2"),
    (33, "Part 3"),
    (49, "Part 4"),
    (65, "Part 5"),
    (81, "Outro"),
]

PATTERN_BARS = {
    "part-1": 16,
    "part-2": 16,
    "part-3": 16,
    "part-4": 16,
    "part-5": 16,
    "outro": 4,
}

PATTERN_NOTES = {
    "part-1": 115,
    "part-2": 110,
    "part-3": 89,
    "part-4": 106,
    "part-5": 83,
    "outro": 19,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 115
    assert arrangement.song.time_signature == (3, 4)
    assert arrangement.song.capo == 3
    assert expanded.total_bars == 84
    assert len(expanded.notes) == 522
    assert len(expanded.markers) == 6
    assert duration_seconds(expanded) == pytest.approx(131.48, abs=0.01)

    assert expanded.notes[0].pitch == 51
    assert expanded.notes[-1].pitch == 51
    assert min(note.pitch for note in expanded.notes) == 43
    assert max(note.pitch for note in expanded.notes) == 79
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
    assert results[0].bars == 84
    assert results[0].notes == 522
    assert results[0].markers == 6

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
