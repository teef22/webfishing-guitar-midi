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
    / "john-denver"
    / "annies-song"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 4,
    "Part 1": 179,
    "Tag 1": 37,
    "Turnaround 1": 3,
    "Part 2": 179,
    "Tag 2": 37,
    "Turnaround 2": 3,
    "Part 3": 179,
    "Tag 3": 37,
    "Turnaround 3": 3,
    "Part 4": 180,
    "Tag 4": 37,
    "Final tag": 24,
}

MARKERS = [
    (1, "Intro"),
    (3, "Part 1"),
    (30, "Tag 1"),
    (34, "Turnaround 1"),
    (35, "Part 2"),
    (62, "Tag 2"),
    (66, "Turnaround 2"),
    (67, "Part 3"),
    (94, "Tag 3"),
    (98, "Turnaround 3"),
    (99, "Part 4"),
    (126, "Tag 4"),
    (130, "Final tag"),
]

PATTERN_BARS = {
    "intro": 2,
    "part-1": 27,
    "tag-1": 4,
    "turnaround-1": 1,
    "part-2": 27,
    "tag-2": 4,
    "turnaround-2": 1,
    "part-3": 27,
    "tag-3": 4,
    "turnaround-3": 1,
    "part-4": 27,
    "tag-4": 4,
    "final-tag": 4,
}

PATTERN_NOTES = {
    "intro": 4,
    "part-1": 179,
    "tag-1": 37,
    "turnaround-1": 3,
    "part-2": 179,
    "tag-2": 37,
    "turnaround-2": 3,
    "part-3": 179,
    "tag-3": 37,
    "turnaround-3": 3,
    "part-4": 180,
    "tag-4": 37,
    "final-tag": 24,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 146
    assert arrangement.song.time_signature == (3, 4)
    assert arrangement.song.capo == 7
    assert expanded.beats_per_bar == 3.0
    assert expanded.ticks_per_bar == 1440

    assert expanded.total_bars == 133
    assert len(expanded.notes) == 902
    assert len(expanded.markers) == 13
    assert duration_seconds(expanded) == pytest.approx(163.97, abs=0.01)

    assert expanded.notes[0].pitch == 74
    assert expanded.notes[-1].pitch == 74
    assert min(note.pitch for note in expanded.notes) == 47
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
    assert results[0].max_polyphony == 6
    assert results[0].bars == 133
    assert results[0].notes == 902
    assert results[0].markers == 13

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
