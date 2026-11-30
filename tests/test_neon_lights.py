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
    / "demi-lovato"
    / "neon-lights"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 44,
    "Part 1": 74,
    "Part 2": 179,
    "Part 3": 90,
    "Part 4": 110,
    "Part 5": 140,
    "Part 6": 69,
    "Outro": 84,
}

MARKERS = [
    (1, "Intro"),
    (11, "Part 1"),
    (27, "Part 2"),
    (43, "Part 3"),
    (59, "Part 4"),
    (75, "Part 5"),
    (91, "Part 6"),
    (107, "Outro"),
]

PATTERN_BARS = {
    "intro": 10,
    "part-1": 16,
    "part-2": 16,
    "part-3": 16,
    "part-4": 16,
    "part-5": 16,
    "part-6": 16,
    "outro": 14,
}

PATTERN_NOTES = {
    "intro": 44,
    "part-1": 74,
    "part-2": 179,
    "part-3": 90,
    "part-4": 110,
    "part-5": 140,
    "part-6": 69,
    "outro": 84,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 125
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 120
    assert len(expanded.notes) == 790
    assert len(expanded.markers) == 8
    assert duration_seconds(expanded) == pytest.approx(230.4, abs=0.01)

    assert expanded.notes[0].pitch == 42
    assert expanded.notes[-1].pitch == 69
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
    assert results[0].max_polyphony == 6
    assert results[0].bars == 120
    assert results[0].notes == 790
    assert results[0].markers == 8

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
