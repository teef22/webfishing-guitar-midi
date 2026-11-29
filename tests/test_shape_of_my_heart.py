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
    / "sting"
    / "shape-of-my-heart"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 86,
    "Verse 1": 122,
    "Verse 2": 114,
    "Verse 3": 133,
    "Verse 4": 124,
    "Verse 5": 171,
    "Interlude": 187,
    "Verse 6": 114,
    "Verse 7": 112,
    "Verse 8": 235,
    "Outro": 71,
}

MARKERS = [
    (1, "Intro"),
    (9, "Verse 1"),
    (17, "Verse 2"),
    (25, "Verse 3"),
    (33, "Verse 4"),
    (41, "Verse 5"),
    (52, "Interlude"),
    (62, "Verse 6"),
    (70, "Verse 7"),
    (78, "Verse 8"),
    (91, "Outro"),
]

PATTERN_BARS = {
    "intro": 8,
    "verse-1": 8,
    "verse-2": 8,
    "verse-3": 8,
    "verse-4": 8,
    "verse-5": 11,
    "interlude": 10,
    "verse-6": 8,
    "verse-7": 8,
    "verse-8": 13,
    "outro": 6,
}

PATTERN_NOTES = {
    "intro": 86,
    "verse-1": 122,
    "verse-2": 114,
    "verse-3": 133,
    "verse-4": 124,
    "verse-5": 171,
    "interlude": 187,
    "verse-6": 114,
    "verse-7": 112,
    "verse-8": 235,
    "outro": 71,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 85
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 2
    assert expanded.total_bars == 96
    assert len(expanded.notes) == 1469
    assert len(expanded.markers) == 11
    assert duration_seconds(expanded) == pytest.approx(271.06, abs=0.01)

    assert expanded.notes[0].pitch == 69
    assert expanded.notes[-1].pitch == 66
    assert min(note.pitch for note in expanded.notes) == 42
    assert max(note.pitch for note in expanded.notes) == 74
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
    assert results[0].bars == 96
    assert results[0].notes == 1469
    assert results[0].markers == 11

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
