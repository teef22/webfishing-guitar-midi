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
    / "theme-of-laura"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 245,
    "Theme 1": 281,
    "Bridge 1": 48,
    "Bridge 2": 85,
    "Bridge 3": 288,
    "Theme 2": 684,
    "Theme 1 (reprise)": 522,
    "Outro": 48,
}

MARKERS = [
    (1, "Intro"),
    (10, "Theme 1"),
    (18, "Bridge 1"),
    (26, "Bridge 2"),
    (34, "Bridge 3"),
    (42, "Theme 2"),
    (60, "Theme 1 (reprise)"),
    (76, "Outro"),
]

PATTERN_BARS = {
    "intro": 9,
    "theme-1": 8,
    "bridge-1": 8,
    "bridge-2": 8,
    "bridge-3": 8,
    "theme-2": 18,
    "theme-1-reprise": 16,
    "outro": 8,
}

PATTERN_NOTES = {
    "intro": 245,
    "theme-1": 281,
    "bridge-1": 48,
    "bridge-2": 85,
    "bridge-3": 288,
    "theme-2": 684,
    "theme-1-reprise": 522,
    "outro": 48,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 102
    assert arrangement.song.time_signature == (4, 4)
    assert expanded.total_bars == 83
    assert len(expanded.notes) == 2201
    assert len(expanded.markers) == 8
    assert duration_seconds(expanded) == pytest.approx(195.29, abs=0.01)

    assert expanded.notes[0].pitch == 45
    assert expanded.notes[-1].pitch == 66
    assert min(note.pitch for note in expanded.notes) == 40
    assert max(note.pitch for note in expanded.notes) == 76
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
    assert results[0].bars == 83
    assert results[0].notes == 2201
    assert results[0].markers == 8

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
