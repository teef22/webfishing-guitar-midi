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
    / "nobuo-uematsu"
    / "to-zanarkand"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 76,
    "Theme A": 123,
    "Bridge": 97,
    "Theme B": 96,
    "Theme A (reprise)": 122,
    "Climax": 94,
    "Final Theme": 102,
    "Outro": 71,
}

MARKERS = [
    (1, "Intro"),
    (13, "Theme A"),
    (25, "Bridge"),
    (37, "Theme B"),
    (49, "Theme A (reprise)"),
    (61, "Climax"),
    (73, "Final Theme"),
    (85, "Outro"),
]

PATTERN_BARS = {
    "intro": 12,
    "theme-a": 12,
    "bridge": 12,
    "theme-b": 12,
    "theme-a-reprise": 12,
    "climax": 12,
    "final-theme": 12,
    "outro": 8,
}

PATTERN_NOTES = {
    "intro": 76,
    "theme-a": 123,
    "bridge": 97,
    "theme-b": 96,
    "theme-a-reprise": 122,
    "climax": 94,
    "final-theme": 102,
    "outro": 71,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 90
    assert arrangement.song.time_signature == (3, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 92
    assert len(expanded.notes) == 781
    assert len(expanded.markers) == 8
    assert duration_seconds(expanded) == pytest.approx(184.0, abs=0.01)

    assert expanded.notes[0].pitch == 64
    assert expanded.notes[-1].pitch == 76
    assert min(note.pitch for note in expanded.notes) == 42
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
    assert results[0].bars == 92
    assert results[0].notes == 781
    assert results[0].markers == 8

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
