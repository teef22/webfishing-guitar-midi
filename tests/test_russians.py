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
    / "russians"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 9,
    "Part 1": 90,
    "Part 2": 82,
    "Part 3": 80,
    "Part 4": 82,
    "Part 5": 59,
    "Part 6": 57,
    "Part 7": 80,
    "Part 8": 79,
    "Part 9": 40,
    "Part 10": 76,
    "Outro": 106,
}

MARKERS = [
    (1, "Intro"),
    (3, "Part 1"),
    (11, "Part 2"),
    (19, "Part 3"),
    (27, "Part 4"),
    (35, "Part 5"),
    (43, "Part 6"),
    (51, "Part 7"),
    (59, "Part 8"),
    (67, "Part 9"),
    (75, "Part 10"),
    (83, "Outro"),
]

PATTERN_BARS = {
    "intro": 2,
    "part-1": 8,
    "part-2": 8,
    "part-3": 8,
    "part-4": 8,
    "part-5": 8,
    "part-6": 8,
    "part-7": 8,
    "part-8": 8,
    "part-9": 8,
    "part-10": 8,
    "outro": 16,
}

PATTERN_NOTES = {
    "intro": 9,
    "part-1": 90,
    "part-2": 82,
    "part-3": 80,
    "part-4": 82,
    "part-5": 59,
    "part-6": 57,
    "part-7": 80,
    "part-8": 79,
    "part-9": 40,
    "part-10": 76,
    "outro": 106,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 98
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 3
    assert expanded.total_bars == 98
    assert len(expanded.notes) == 840
    assert len(expanded.markers) == 12
    assert duration_seconds(expanded) == pytest.approx(240.0, abs=0.01)

    assert expanded.notes[0].pitch == 43
    assert expanded.notes[-1].pitch == 62
    assert min(note.pitch for note in expanded.notes) == 43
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
    assert results[0].bars == 98
    assert results[0].notes == 840
    assert results[0].markers == 12

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
