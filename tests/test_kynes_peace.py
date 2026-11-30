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
    / "jeremy-soule"
    / "kynes-peace"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 71,
    "Theme 1": 60,
    "Theme 2": 67,
    "Theme 3": 74,
    "Outro": 80,
}

MARKERS = [
    (1, "Intro"),
    (17, "Theme 1"),
    (28, "Theme 2"),
    (41, "Theme 3"),
    (49, "Outro"),
]

PATTERN_BARS = {
    "intro": 16,
    "theme-1": 11,
    "theme-2": 13,
    "theme-3": 8,
    "outro": 8,
}

PATTERN_NOTES = {
    "intro": 71,
    "theme-1": 60,
    "theme-2": 67,
    "theme-3": 74,
    "outro": 80,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 60
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 56
    assert len(expanded.notes) == 352
    assert len(expanded.markers) == 5
    assert duration_seconds(expanded) == pytest.approx(224.0, abs=0.01)

    assert expanded.notes[0].pitch == 43
    assert expanded.notes[-1].pitch == 43
    assert min(note.pitch for note in expanded.notes) == 41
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
    assert results[0].max_polyphony == 6
    assert results[0].bars == 56
    assert results[0].notes == 352
    assert results[0].markers == 5

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
