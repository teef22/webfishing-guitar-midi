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
    / "the-dragonborn-comes"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 27,
    "Verse 1": 49,
    "Verse 2": 63,
    "Verse 3": 58,
    "Verse 4": 54,
}

MARKERS = [
    (1, "Intro"),
    (6, "Verse 1"),
    (13, "Verse 2"),
    (21, "Verse 3"),
    (29, "Verse 4"),
]

PATTERN_BARS = {
    "intro": 5,
    "verse-1": 7,
    "verse-2": 8,
    "verse-3": 8,
    "verse-4": 7,
}

PATTERN_NOTES = {
    "intro": 27,
    "verse-1": 49,
    "verse-2": 63,
    "verse-3": 58,
    "verse-4": 54,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 87
    assert arrangement.song.time_signature == (5, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 35
    assert len(expanded.notes) == 251
    assert len(expanded.markers) == 5
    assert duration_seconds(expanded) == pytest.approx(120.69, abs=0.01)

    assert expanded.notes[0].pitch == 49
    assert expanded.notes[-1].pitch == 56
    assert min(note.pitch for note in expanded.notes) == 47
    assert max(note.pitch for note in expanded.notes) == 78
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
    assert results[0].bars == 35
    assert results[0].notes == 251
    assert results[0].markers == 5

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
