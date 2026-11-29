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
    / "toby-fox"
    / "the-third-sanctuary"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro 1": 36,
    "Intro 2": 36,
    "Section 1": 194,
    "Section 2": 240,
    "Section 3": 73,
    "Section 4": 150,
    "Section 5": 160,
    "Bridge": 18,
    "Section 6": 185,
    "Outro": 36,
}

MARKERS = [
    (1, "Intro 1"),
    (10, "Intro 2"),
    (19, "Section 1"),
    (47, "Section 2"),
    (77, "Section 3"),
    (88, "Section 4"),
    (110, "Section 5"),
    (130, "Bridge"),
    (140, "Section 6"),
    (169, "Outro"),
]

PATTERN_BARS = {
    "intro-1": 9,
    "intro-2": 9,
    "section-1": 28,
    "section-2": 30,
    "section-3": 11,
    "section-4": 22,
    "section-5": 20,
    "bridge": 10,
    "section-6": 29,
    "outro": 10,
}

PATTERN_NOTES = {
    "intro-1": 36,
    "intro-2": 36,
    "section-1": 194,
    "section-2": 240,
    "section-3": 73,
    "section-4": 150,
    "section-5": 160,
    "bridge": 18,
    "section-6": 185,
    "outro": 36,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 170
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 178
    assert len(expanded.notes) == 1128
    assert len(expanded.markers) == 10
    assert duration_seconds(expanded) == pytest.approx(251.29, abs=0.01)

    assert expanded.notes[0].pitch == 66
    assert expanded.notes[-1].pitch == 70
    assert min(note.pitch for note in expanded.notes) == 47
    assert max(note.pitch for note in expanded.notes) == 77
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
    assert results[0].bars == 178
    assert results[0].notes == 1128
    assert results[0].markers == 10

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
