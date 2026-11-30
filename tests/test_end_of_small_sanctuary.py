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
    / "end-of-small-sanctuary"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 67,
    "Part 1": 120,
    "Part 2": 82,
    "Part 3": 72,
    "Outro": 48,
}

MARKERS = [
    (1, "Intro"),
    (9, "Part 1"),
    (17, "Part 2"),
    (25, "Part 3"),
    (33, "Outro"),
]

PATTERN_BARS = {
    "intro": 8,
    "part-1": 8,
    "part-2": 8,
    "part-3": 8,
    "outro": 6,
}

PATTERN_NOTES = {
    "intro": 67,
    "part-1": 120,
    "part-2": 82,
    "part-3": 72,
    "outro": 48,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 89
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 38
    assert len(expanded.notes) == 389
    assert len(expanded.markers) == 5
    assert duration_seconds(expanded) == pytest.approx(102.47, abs=0.01)

    assert expanded.notes[0].pitch == 47
    assert expanded.notes[-1].pitch == 58
    assert min(note.pitch for note in expanded.notes) == 47
    assert max(note.pitch for note in expanded.notes) == 75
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
    assert results[0].bars == 38
    assert results[0].notes == 389
    assert results[0].markers == 5

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
