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
    / "norihiko-hibino"
    / "snake-eater"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 8,
    "Verse 1": 76,
    "Chorus 1": 749,
    "Verse 2": 327,
    "Chorus 2": 691,
    "Outro": 22,
}

MARKERS = [
    (1, "Intro"),
    (6, "Verse 1"),
    (18, "Chorus 1"),
    (34, "Verse 2"),
    (43, "Chorus 2"),
    (59, "Outro"),
]

PATTERN_BARS = {
    "intro": 5,
    "verse-1": 12,
    "chorus-1": 16,
    "verse-2": 9,
    "chorus-2": 16,
    "outro": 6,
}

PATTERN_NOTES = {
    "intro": 8,
    "verse-1": 76,
    "chorus-1": 749,
    "verse-2": 327,
    "chorus-2": 691,
    "outro": 22,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 90
    assert arrangement.song.time_signature == (4, 4)
    assert expanded.total_bars == 64
    assert len(expanded.notes) == 1873
    assert len(expanded.markers) == 6
    assert duration_seconds(expanded) == pytest.approx(170.67, abs=0.01)

    assert expanded.notes[0].pitch == 47
    assert expanded.notes[-1].pitch == 66
    assert min(note.pitch for note in expanded.notes) == 42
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
    assert results[0].bars == 64
    assert results[0].notes == 1873
    assert results[0].markers == 6

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
