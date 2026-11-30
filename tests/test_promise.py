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
    / "akira-yamaoka"
    / "promise"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 129,
    "Part 1": 123,
    "Part 2": 142,
    "Part 3": 96,
    "Part 4": 123,
    "Part 5": 142,
    "Part 6": 84,
    "Part 7": 162,
    "Part 8": 182,
    "Part 9": 94,
    "Outro": 74,
}

MARKERS = [
    (1, "Intro"),
    (13, "Part 1"),
    (21, "Part 2"),
    (29, "Part 3"),
    (37, "Part 4"),
    (45, "Part 5"),
    (53, "Part 6"),
    (61, "Part 7"),
    (69, "Part 8"),
    (77, "Part 9"),
    (85, "Outro"),
]

PATTERN_BARS = {
    "intro": 12,
    "part-1": 8,
    "part-2": 8,
    "part-3": 8,
    "part-4": 8,
    "part-5": 8,
    "part-6": 8,
    "part-7": 8,
    "part-8": 8,
    "part-9": 8,
    "outro": 11,
}

PATTERN_NOTES = {
    "intro": 129,
    "part-1": 123,
    "part-2": 142,
    "part-3": 96,
    "part-4": 123,
    "part-5": 142,
    "part-6": 84,
    "part-7": 162,
    "part-8": 182,
    "part-9": 94,
    "outro": 74,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 87
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert arrangement.song.tempo_changes == ((93, 75), (94, 50), (95, 29))
    assert expanded.total_bars == 95
    assert len(expanded.notes) == 1351
    assert len(expanded.markers) == 11
    assert duration_seconds(expanded) == pytest.approx(270.07, abs=0.01)

    assert expanded.notes[0].pitch == 45
    assert expanded.notes[-1].pitch == 64
    assert min(note.pitch for note in expanded.notes) == 40
    assert max(note.pitch for note in expanded.notes) == 76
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
    assert results[0].bars == 95
    assert results[0].notes == 1351
    assert results[0].markers == 11

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
