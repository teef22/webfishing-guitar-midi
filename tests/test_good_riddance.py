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
    / "darren-korb"
    / "good-riddance"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 25,
    "Verse": 25,
    "Variation": 53,
    "Ending 1": 10,
    "Intro 2": 25,
    "Verse 2": 25,
    "Variation 2": 53,
    "Ending 2": 14,
    "Bridge 1": 16,
    "Bridge 2": 16,
    "Bridge 3": 16,
    "Bridge 4": 16,
    "Transition": 9,
    "Final theme": 66,
    "Final variation": 36,
    "Ending": 17,
}

MARKERS = [
    (1, "Intro"),
    (7, "Verse"),
    (13, "Variation"),
    (27, "Ending 1"),
    (31, "Intro 2"),
    (37, "Verse 2"),
    (43, "Variation 2"),
    (57, "Ending 2"),
    (61, "Bridge 1"),
    (65, "Bridge 2"),
    (69, "Bridge 3"),
    (73, "Bridge 4"),
    (77, "Transition"),
    (80, "Final theme"),
    (96, "Final variation"),
    (106, "Ending"),
]

PATTERN_BARS = {
    "main-riff": 6,
    "variation": 14,
    "ending-1": 4,
    "ending-2": 4,
    "bridge-main": 3,
    "bridge-turn": 1,
    "bridge-last": 1,
    "transition": 3,
    "final-tag": 4,
    "final-variation": 10,
    "ending-final": 5,
}

PATTERN_NOTES = {
    "main-riff": 25,
    "variation": 53,
    "ending-1": 10,
    "ending-2": 14,
    "bridge-main": 12,
    "bridge-turn": 4,
    "bridge-last": 4,
    "transition": 9,
    "final-tag": 16,
    "final-variation": 36,
    "ending-final": 17,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 152
    assert expanded.total_bars == 110
    assert len(expanded.notes) == 422
    assert len(expanded.markers) == 16
    assert duration_seconds(expanded) == pytest.approx(173.68, abs=0.01)

    assert expanded.notes[0].pitch == 48
    assert expanded.notes[-1].pitch == 60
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
    assert results[0].bars == 110
    assert results[0].notes == 422
    assert results[0].markers == 16

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
