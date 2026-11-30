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
    / "tryhardninja"
    / "fallen-kingdom"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 22,
    "Verse 1": 62,
    "Interlude 1": 22,
    "Verse 2": 68,
    "Chorus 1": 88,
    "Chorus 1 (repeat)": 83,
    "Interlude 2": 26,
    "Verse 3": 123,
    "Chorus 2": 123,
    "Instrumental": 56,
    "Chorus 3": 117,
    "Outro": 58,
}

MARKERS = [
    (1, "Intro"),
    (8, "Verse 1"),
    (17, "Interlude 1"),
    (24, "Verse 2"),
    (33, "Chorus 1"),
    (45, "Chorus 1 (repeat)"),
    (56, "Interlude 2"),
    (64, "Verse 3"),
    (80, "Chorus 2"),
    (96, "Instrumental"),
    (113, "Chorus 3"),
    (128, "Outro"),
]

PATTERN_BARS = {
    "intro": 7,
    "verse-1": 9,
    "interlude-1": 7,
    "verse-2": 9,
    "chorus-1": 12,
    "chorus-1-repeat": 11,
    "interlude-2": 8,
    "verse-3": 16,
    "chorus-2": 16,
    "instrumental": 17,
    "chorus-3": 15,
    "outro": 13,
}

PATTERN_NOTES = {
    "intro": 22,
    "verse-1": 62,
    "interlude-1": 22,
    "verse-2": 68,
    "chorus-1": 88,
    "chorus-1-repeat": 83,
    "interlude-2": 26,
    "verse-3": 123,
    "chorus-2": 123,
    "instrumental": 56,
    "chorus-3": 117,
    "outro": 58,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 137
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 140
    assert len(expanded.notes) == 848
    assert len(expanded.markers) == 12
    assert duration_seconds(expanded) == pytest.approx(245.26, abs=0.01)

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
    assert results[0].max_polyphony == 5
    assert results[0].bars == 140
    assert results[0].notes == 848
    assert results[0].markers == 12

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
