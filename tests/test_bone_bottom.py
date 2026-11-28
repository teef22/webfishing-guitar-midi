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
    / "bone-bottom"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 16,
    "Theme 1": 53,
    "Theme 2": 52,
    "Bridge": 88,
    "Theme 3": 83,
    "Ending": 32,
}

MARKERS = [
    (1, "Intro"),
    (5, "Theme 1"),
    (13, "Theme 2"),
    (21, "Bridge"),
    (29, "Theme 3"),
    (37, "Ending"),
]

PATTERN_BARS = {
    "intro": 4,
    "theme-1": 8,
    "theme-2": 8,
    "bridge": 8,
    "theme-3": 8,
    "ending": 5,
}

PATTERN_NOTES = {
    "intro": 16,
    "theme-1": 53,
    "theme-2": 52,
    "bridge": 88,
    "theme-3": 83,
    "ending": 32,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 60
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 3
    assert expanded.total_bars == 41
    assert len(expanded.notes) == 324
    assert len(expanded.markers) == 6
    assert duration_seconds(expanded) == pytest.approx(164.0, abs=0.01)

    assert expanded.notes[0].pitch == 48
    assert expanded.notes[-1].pitch == 63
    assert min(note.pitch for note in expanded.notes) == 43
    assert max(note.pitch for note in expanded.notes) == 70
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
    assert results[0].bars == 41
    assert results[0].notes == 324
    assert results[0].markers == 6

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
