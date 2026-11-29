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
    / "fields-of-gold"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 58,
    "Part 1": 85,
    "Part 2": 87,
    "Part 3": 86,
    "Part 4": 84,
    "Part 5": 81,
    "Part 6": 83,
    "Part 7": 99,
    "Part 8": 87,
    "Part 9": 91,
    "Outro": 121,
}

MARKERS = [
    (1, "Intro"),
    (9, "Part 1"),
    (17, "Part 2"),
    (25, "Part 3"),
    (33, "Part 4"),
    (41, "Part 5"),
    (49, "Part 6"),
    (57, "Part 7"),
    (65, "Part 8"),
    (73, "Part 9"),
    (81, "Outro"),
]

PATTERN_BARS = {
    "intro": 8,
    "part-1": 8,
    "part-2": 8,
    "part-3": 8,
    "part-4": 8,
    "part-5": 8,
    "part-6": 8,
    "part-7": 8,
    "part-8": 8,
    "part-9": 8,
    "outro": 12,
}

PATTERN_NOTES = {
    "intro": 58,
    "part-1": 85,
    "part-2": 87,
    "part-3": 86,
    "part-4": 84,
    "part-5": 81,
    "part-6": 83,
    "part-7": 99,
    "part-8": 87,
    "part-9": 91,
    "outro": 121,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 104
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 92
    assert len(expanded.notes) == 962
    assert len(expanded.markers) == 11
    assert duration_seconds(expanded) == pytest.approx(212.31, abs=0.01)

    assert expanded.notes[0].pitch == 47
    assert expanded.notes[-1].pitch == 74
    assert min(note.pitch for note in expanded.notes) == 43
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
    assert results[0].max_polyphony == 5
    assert results[0].bars == 92
    assert results[0].notes == 962
    assert results[0].markers == 11

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
