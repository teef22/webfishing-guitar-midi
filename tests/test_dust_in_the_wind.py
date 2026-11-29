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
    / "kansas"
    / "dust-in-the-wind"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 127,
    "Verse 1": 134,
    "Chorus 1": 60,
    "Verse 2": 134,
    "Chorus 2": 106,
    "Solo": 258,
    "Verse 3": 135,
    "Chorus 3": 106,
    "Outro": 98,
}

MARKERS = [
    (1, "Intro"),
    (9, "Verse 1"),
    (17, "Chorus 1"),
    (21, "Verse 2"),
    (29, "Chorus 2"),
    (36, "Solo"),
    (52, "Verse 3"),
    (60, "Chorus 3"),
    (67, "Outro"),
]

PATTERN_BARS = {
    "intro": 8,
    "verse-1": 8,
    "chorus-1": 4,
    "verse-2": 8,
    "chorus-2": 7,
    "solo": 16,
    "verse-3": 8,
    "chorus-3": 7,
    "outro": 6,
    "final": 1,
}

PATTERN_NOTES = {
    "intro": 127,
    "verse-1": 134,
    "chorus-1": 60,
    "verse-2": 134,
    "chorus-2": 106,
    "solo": 258,
    "verse-3": 135,
    "chorus-3": 106,
    "outro": 96,
    "final": 2,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 94
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 73
    assert len(expanded.notes) == 1158
    assert len(expanded.markers) == 9
    assert duration_seconds(expanded) == pytest.approx(186.38, abs=0.01)

    assert expanded.notes[0].pitch == 48
    assert expanded.notes[-1].pitch == 60
    assert min(note.pitch for note in expanded.notes) == 42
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
    assert results[0].max_polyphony == 4
    assert results[0].bars == 73
    assert results[0].notes == 1158
    assert results[0].markers == 9

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
