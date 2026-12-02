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
    / "akira-yamaoka"
    / "not-tomorrow"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 16,
    "Theme 1": 90,
    "Theme 2": 106,
    "Bridge": 129,
    "Theme 3": 75,
    "Coda": 51,
}

MARKERS = [
    (1, "Intro"),
    (3, "Theme 1"),
    (11, "Theme 2"),
    (19, "Bridge"),
    (27, "Theme 3"),
    (33, "Coda"),
]

PATTERN_BARS = {
    "intro": 2,
    "theme-a": 8,
    "theme-b": 8,
    "bridge": 8,
    "theme-c": 6,
    "coda": 5,
}

PATTERN_NOTES = {
    "intro": 16,
    "theme-a": 90,
    "theme-b": 106,
    "bridge": 129,
    "theme-c": 75,
    "coda": 51,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 90
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 3
    assert expanded.total_bars == 37
    assert len(expanded.notes) == 467
    assert len(expanded.markers) == 6
    assert duration_seconds(expanded) == pytest.approx(98.67, abs=0.01)

    assert expanded.notes[0].pitch == 55
    assert expanded.notes[-1].pitch == 79
    assert min(note.pitch for note in expanded.notes) == 46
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
    assert results[0].bars == 37
    assert results[0].notes == 467
    assert results[0].markers == 6

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
