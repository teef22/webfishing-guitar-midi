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
    / "gustavo-santaolalla"
    / "the-last-of-us-main-theme"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 96,
    "Main Theme": 99,
    "Variation 1": 111,
    "Variation 2": 84,
    "Main Theme 2": 106,
    "Bridge": 520,
    "Main Theme 3": 125,
    "Outro": 124,
}

MARKERS = [
    (1, "Intro"),
    (9, "Main Theme"),
    (17, "Variation 1"),
    (27, "Variation 2"),
    (34, "Main Theme 2"),
    (43, "Bridge"),
    (63, "Main Theme 3"),
    (73, "Outro"),
]

PATTERN_BARS = {
    "intro": 8,
    "main-theme": 8,
    "variation-1": 10,
    "variation-2": 7,
    "main-theme-2": 9,
    "bridge": 20,
    "main-theme-3": 10,
    "outro": 6,
}

PATTERN_NOTES = {
    "intro": 96,
    "main-theme": 99,
    "variation-1": 111,
    "variation-2": 84,
    "main-theme-2": 106,
    "bridge": 520,
    "main-theme-3": 125,
    "outro": 124,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 76
    assert arrangement.song.time_signature == (6, 8)
    assert expanded.beats_per_bar == 3.0
    assert expanded.ticks_per_bar == 1440

    assert expanded.total_bars == 78
    assert len(expanded.notes) == 1265
    assert len(expanded.markers) == 8
    assert duration_seconds(expanded) == pytest.approx(184.74, abs=0.01)

    assert expanded.notes[0].pitch == 67
    assert expanded.notes[-1].pitch == 64
    assert min(note.pitch for note in expanded.notes) == 40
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
    assert results[0].max_polyphony == 6
    assert results[0].bars == 78
    assert results[0].notes == 1265
    assert results[0].markers == 8

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
