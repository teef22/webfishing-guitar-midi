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
    / "yoko-shimomura"
    / "dearly-beloved"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 28,
    "Theme 1": 73,
    "Theme 2": 86,
    "Theme 3": 42,
    "Outro": 24,
}

MARKERS = [
    (1, "Intro"),
    (5, "Theme 1"),
    (13, "Theme 2"),
    (21, "Theme 3"),
    (25, "Outro"),
]

PATTERN_BARS = {
    "intro": 4,
    "theme-1": 8,
    "theme-2": 8,
    "theme-3": 4,
    "outro": 4,
}

PATTERN_NOTES = {
    "intro": 28,
    "theme-1": 73,
    "theme-2": 86,
    "theme-3": 42,
    "outro": 24,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 57
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.tuning == (64, 59, 55, 50, 45, 38)
    assert arrangement.song.capo == 6
    assert expanded.total_bars == 28
    assert len(expanded.notes) == 253
    assert len(expanded.markers) == 5
    assert duration_seconds(expanded) == pytest.approx(117.89, abs=0.01)

    assert expanded.notes[0].pitch == 44
    assert expanded.notes[-1].pitch == 63
    assert min(note.pitch for note in expanded.notes) == 44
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
    assert results[0].max_polyphony == 4
    assert results[0].bars == 28
    assert results[0].notes == 253
    assert results[0].markers == 5

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
