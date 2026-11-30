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
    / "motoi-sakuraba"
    / "gwyn-lord-of-cinder"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 117,
    "Part 1": 116,
    "Part 2": 122,
    "Part 3": 94,
    "Part 4": 88,
    "Part 5": 93,
    "Part 6": 78,
    "Part 7": 92,
    "Outro": 79,
}

MARKERS = [
    (1, "Intro"),
    (13, "Part 1"),
    (25, "Part 2"),
    (37, "Part 3"),
    (49, "Part 4"),
    (61, "Part 5"),
    (73, "Part 6"),
    (85, "Part 7"),
    (97, "Outro"),
]

PATTERN_BARS = {
    "intro": 12,
    "part-1": 12,
    "part-2": 12,
    "part-3": 12,
    "part-4": 12,
    "part-5": 12,
    "part-6": 12,
    "part-7": 12,
    "outro": 12,
}

PATTERN_NOTES = {
    "intro": 117,
    "part-1": 116,
    "part-2": 122,
    "part-3": 94,
    "part-4": 88,
    "part-5": 93,
    "part-6": 78,
    "part-7": 92,
    "outro": 79,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 89
    assert arrangement.song.time_signature == (3, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 108
    assert len(expanded.notes) == 879
    assert len(expanded.markers) == 9
    assert duration_seconds(expanded) == pytest.approx(218.43, abs=0.01)

    assert expanded.notes[0].pitch == 45
    assert expanded.notes[-1].pitch == 60
    assert min(note.pitch for note in expanded.notes) == 45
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
    assert results[0].bars == 108
    assert results[0].notes == 879
    assert results[0].markers == 9

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
