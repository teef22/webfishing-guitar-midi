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
    / "secunda"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 61,
    "Theme A": 188,
    "Theme B": 143,
    "Coda": 54,
}

MARKERS = [
    (1, "Intro"),
    (10, "Theme A"),
    (26, "Theme B"),
    (42, "Coda"),
]

PATTERN_BARS = {
    "intro": 9,
    "theme-a": 16,
    "theme-b": 16,
    "coda": 13,
}

PATTERN_NOTES = {
    "intro": 61,
    "theme-a": 188,
    "theme-b": 143,
    "coda": 54,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 90
    assert arrangement.song.time_signature == (3, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 54
    assert len(expanded.notes) == 446
    assert len(expanded.markers) == 4
    assert duration_seconds(expanded) == pytest.approx(108.0, abs=0.01)

    assert expanded.notes[0].pitch == 74
    assert expanded.notes[-1].pitch == 55
    assert min(note.pitch for note in expanded.notes) == 40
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
    assert results[0].notes == 446
    assert results[0].markers == 4

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
