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
    / "jonathan-coulton"
    / "still-alive"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Verse 1": 81,
    "Verse 2": 91,
    "Chorus 1": 98,
    "Verse 3": 90,
    "Verse 4": 91,
    "Chorus 2": 106,
    "Verse 5": 90,
    "Verse 6": 91,
    "Chorus 3": 74,
    "Ending": 163,
}

MARKERS = [
    (1, "Verse 1"),
    (9, "Verse 2"),
    (17, "Chorus 1"),
    (27, "Verse 3"),
    (35, "Verse 4"),
    (43, "Chorus 2"),
    (53, "Verse 5"),
    (61, "Verse 6"),
    (69, "Chorus 3"),
    (76, "Ending"),
]

PATTERN_BARS = {
    "verse-1": 8,
    "verse-2": 8,
    "chorus-1": 10,
    "verse-3": 8,
    "verse-4": 8,
    "chorus-2": 10,
    "verse-5": 8,
    "verse-6": 8,
    "chorus-3": 7,
    "ending": 13,
}

PATTERN_NOTES = {
    "verse-1": 81,
    "verse-2": 91,
    "chorus-1": 98,
    "verse-3": 90,
    "verse-4": 91,
    "chorus-2": 106,
    "verse-5": 90,
    "verse-6": 91,
    "chorus-3": 74,
    "ending": 163,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 113
    assert arrangement.song.time_signature == (4, 4)
    assert expanded.total_bars == 88
    assert len(expanded.notes) == 975
    assert len(expanded.markers) == 10
    assert duration_seconds(expanded) == pytest.approx(186.90, abs=0.01)

    assert expanded.notes[0].pitch == 67
    assert expanded.notes[-1].pitch == 64
    assert min(note.pitch for note in expanded.notes) == 45
    assert max(note.pitch for note in expanded.notes) == 71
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
    assert results[0].bars == 88
    assert results[0].notes == 975
    assert results[0].markers == 10

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
