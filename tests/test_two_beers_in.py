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
    / "free-throw"
    / "two-beers-in"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 81,
    "Intro Guitar": 48,
    "Verse 1": 134,
    "Chorus 1": 130,
    "Verse 2": 134,
    "Chorus 2": 130,
    "Post-Chorus": 137,
    "Outro": 164,
}

MARKERS = [
    (1, "Intro"),
    (9, "Intro Guitar"),
    (17, "Verse 1"),
    (33, "Chorus 1"),
    (41, "Verse 2"),
    (57, "Chorus 2"),
    (65, "Post-Chorus"),
    (73, "Outro"),
]

PATTERN_BARS = {
    "intro-bass": 8,
    "intro-guitar": 8,
    "verse-1": 16,
    "chorus-1": 8,
    "verse-2": 16,
    "chorus-2": 8,
    "post-chorus": 8,
    "outro": 14,
}

PATTERN_NOTES = {
    "intro-bass": 81,
    "intro-guitar": 48,
    "verse-1": 134,
    "chorus-1": 130,
    "verse-2": 134,
    "chorus-2": 130,
    "post-chorus": 137,
    "outro": 164,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 113
    assert arrangement.song.time_signature == (6, 8)
    assert expanded.beats_per_bar == 3.0
    assert expanded.ticks_per_bar == 1440

    assert expanded.total_bars == 86
    assert len(expanded.notes) == 958
    assert len(expanded.markers) == 8
    assert duration_seconds(expanded) == pytest.approx(136.99, abs=0.01)

    assert expanded.notes[0].pitch == 47
    assert expanded.notes[-1].pitch == 54
    assert min(note.pitch for note in expanded.notes) == 40
    assert max(note.pitch for note in expanded.notes) == 68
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
    assert results[0].bars == 86
    assert results[0].notes == 958
    assert results[0].markers == 8

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
