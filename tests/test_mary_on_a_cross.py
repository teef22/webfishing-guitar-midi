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
    / "ghost"
    / "mary-on-a-cross"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 104,
    "Verse 1": 258,
    "Chorus 1": 252,
    "Verse 2": 244,
    "Chorus 2": 234,
    "Bridge": 240,
    "Chorus 3": 196,
    "Outro": 334,
}

MARKERS = [
    (1, "Intro"),
    (9, "Verse 1"),
    (25, "Chorus 1"),
    (41, "Verse 2"),
    (57, "Chorus 2"),
    (73, "Bridge"),
    (89, "Chorus 3"),
    (105, "Outro"),
]

PATTERN_BARS = {
    "intro": 8,
    "verse-1": 16,
    "chorus-1": 16,
    "verse-2": 16,
    "chorus-2": 16,
    "bridge": 16,
    "chorus-3": 16,
    "outro": 23,
}

PATTERN_NOTES = {
    "intro": 104,
    "verse-1": 258,
    "chorus-1": 252,
    "verse-2": 244,
    "chorus-2": 234,
    "bridge": 240,
    "chorus-3": 196,
    "outro": 334,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 130
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 127
    assert len(expanded.notes) == 1862
    assert len(expanded.markers) == 8
    assert duration_seconds(expanded) == pytest.approx(234.46, abs=0.01)

    assert min(note.pitch for note in expanded.notes) == 40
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
    assert results[0].max_polyphony == 5
    assert results[0].bars == 127
    assert results[0].notes == 1862
    assert results[0].markers == 8

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
