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
    / "marcin-przybylowicz"
    / "the-wolven-storm"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 90,
    "Verse 1": 86,
    "Chorus 1": 86,
    "Verse 2": 90,
    "Chorus 2": 92,
    "Outro": 59,
}

MARKERS = [
    (1, "Intro"),
    (9, "Verse 1"),
    (17, "Chorus 1"),
    (25, "Verse 2"),
    (33, "Chorus 2"),
    (41, "Outro"),
]

PATTERN_BARS = {
    "intro": 8,
    "verse-1": 8,
    "chorus-1": 8,
    "verse-2": 8,
    "chorus-2": 8,
    "outro": 7,
}

PATTERN_NOTES = {
    "intro": 90,
    "verse-1": 86,
    "chorus-1": 86,
    "verse-2": 90,
    "chorus-2": 92,
    "outro": 59,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 76
    assert arrangement.song.time_signature == (4, 4)
    assert expanded.total_bars == 47
    assert len(expanded.notes) == 503
    assert len(expanded.markers) == 6
    assert duration_seconds(expanded) == pytest.approx(148.42, abs=0.01)

    assert expanded.notes[0].pitch == 50
    assert expanded.notes[-1].pitch == 62
    assert min(note.pitch for note in expanded.notes) == 45
    assert max(note.pitch for note in expanded.notes) == 72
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
    assert results[0].bars == 47
    assert results[0].notes == 503
    assert results[0].markers == 6

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
