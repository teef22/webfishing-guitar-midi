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
    / "simon-and-garfunkel"
    / "the-sound-of-silence"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 25,
    "Verse 1": 150,
    "Verse 2": 195,
    "Verse 3": 226,
    "Verse 4": 264,
    "Verse 5": 192,
}

MARKERS = [
    (1, "Intro"),
    (5, "Verse 1"),
    (21, "Verse 2"),
    (37, "Verse 3"),
    (53, "Verse 4"),
    (69, "Verse 5"),
]

PATTERN_BARS = {
    "intro": 4,
    "verse-1": 16,
    "verse-2": 16,
    "verse-3": 16,
    "verse-4": 16,
    "verse-5": 15,
}

PATTERN_NOTES = {
    "intro": 25,
    "verse-1": 150,
    "verse-2": 195,
    "verse-3": 226,
    "verse-4": 264,
    "verse-5": 192,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 107
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.tuning == (64, 59, 55, 50, 45, 38)
    assert arrangement.song.capo == 2
    assert expanded.total_bars == 83
    assert len(expanded.notes) == 1052
    assert len(expanded.markers) == 6
    assert duration_seconds(expanded) == pytest.approx(186.17, abs=0.01)

    assert expanded.notes[0].pitch == 54
    assert expanded.notes[-1].pitch == 66
    assert min(note.pitch for note in expanded.notes) == 40
    assert max(note.pitch for note in expanded.notes) == 73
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
    assert results[0].notes == 1052
    assert results[0].markers == 6

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
