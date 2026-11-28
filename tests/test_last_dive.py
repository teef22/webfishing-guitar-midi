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
    / "last-dive"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 70,
    "Theme 1": 86,
    "Theme 2": 35,
    "Theme 3": 24,
    "Theme 4": 43,
    "Finale": 21,
}

MARKERS = [
    (1, "Intro"),
    (17, "Theme 1"),
    (25, "Theme 2"),
    (33, "Theme 3"),
    (41, "Theme 4"),
    (49, "Finale"),
]

PATTERN_BARS = {
    "intro": 16,
    "theme-1": 8,
    "theme-2": 8,
    "theme-3": 8,
    "theme-4": 8,
    "finale": 6,
}

PATTERN_NOTES = {
    "intro": 70,
    "theme-1": 86,
    "theme-2": 35,
    "theme-3": 24,
    "theme-4": 43,
    "finale": 21,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 70
    assert arrangement.song.tempo_changes == ((17, 75),)
    assert arrangement.song.time_signature == (3, 4)
    assert arrangement.song.capo == 3
    assert expanded.total_bars == 54
    assert len(expanded.notes) == 279
    assert len(expanded.markers) == 6
    assert duration_seconds(expanded) == pytest.approx(132.34, abs=0.01)

    assert expanded.notes[0].pitch == 43
    assert expanded.notes[-1].pitch == 60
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
    assert results[0].bars == 54
    assert results[0].notes == 279
    assert results[0].markers == 6

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
