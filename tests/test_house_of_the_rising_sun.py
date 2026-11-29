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
    / "the-animals"
    / "house-of-the-rising-sun"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 62,
    "Verse A": 132,
    "Interlude A": 53,
    "Verse B": 124,
    "Interlude B": 61,
    "Verse C": 127,
    "Interlude C": 60,
    "Solo": 437,
    "Verse D": 129,
    "Interlude D": 55,
    "Verse E": 248,
    "Interlude E": 162,
    "Verse F": 247,
    "Outro": 183,
}

MARKERS = [
    (1, "Intro"),
    (9, "Verse A"),
    (24, "Interlude A"),
    (31, "Verse B"),
    (45, "Interlude B"),
    (53, "Verse C"),
    (67, "Interlude C"),
    (75, "Solo"),
    (97, "Verse D"),
    (112, "Interlude D"),
    (119, "Verse E"),
    (133, "Interlude E"),
    (141, "Verse F"),
    (155, "Outro"),
]

PATTERN_BARS = {
    "intro": 8,
    "a-verse": 15,
    "a-interlude": 7,
    "b-verse": 14,
    "b-interlude": 8,
    "c-verse": 14,
    "c-interlude": 8,
    "solo": 22,
    "d-verse": 15,
    "d-interlude": 7,
    "e-verse": 14,
    "e-interlude": 8,
    "f-verse": 14,
    "outro": 20,
}

PATTERN_NOTES = {
    "intro": 62,
    "a-verse": 132,
    "a-interlude": 53,
    "b-verse": 124,
    "b-interlude": 61,
    "c-verse": 127,
    "c-interlude": 60,
    "solo": 437,
    "d-verse": 129,
    "d-interlude": 55,
    "e-verse": 248,
    "e-interlude": 162,
    "f-verse": 247,
    "outro": 183,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 118
    assert arrangement.song.time_signature == (6, 8)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 174
    assert len(expanded.notes) == 2080
    assert len(expanded.markers) == 14
    assert duration_seconds(expanded) == pytest.approx(265.42, abs=0.01)

    assert expanded.notes[0].pitch == 45
    assert expanded.notes[-1].pitch == 71
    assert min(note.pitch for note in expanded.notes) == 40
    assert max(note.pitch for note in expanded.notes) == 71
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
    assert results[0].bars == 174
    assert results[0].notes == 2080
    assert results[0].markers == 14

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
