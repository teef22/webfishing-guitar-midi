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
    / "savlonic"
    / "epoch-tlt-remix"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 30,
    "Verse 1": 68,
    "Chorus 1": 81,
    "Interlude": 79,
    "Verse 2": 64,
    "Bridge": 66,
    "Believe": 60,
    "Chorus 2": 80,
    "Outro": 73,
}

MARKERS = [
    (1, "Intro"),
    (6, "Verse 1"),
    (14, "Chorus 1"),
    (22, "Interlude"),
    (30, "Verse 2"),
    (38, "Bridge"),
    (46, "Believe"),
    (54, "Chorus 2"),
    (62, "Outro"),
]

PATTERN_BARS = {
    "intro": 5,
    "verse-a": 8,
    "chorus-a": 8,
    "interlude": 8,
    "verse-b": 8,
    "bridge": 8,
    "believe": 8,
    "chorus-b": 8,
    "outro": 9,
}

PATTERN_NOTES = {
    "intro": 30,
    "verse-a": 68,
    "chorus-a": 81,
    "interlude": 79,
    "verse-b": 64,
    "bridge": 66,
    "believe": 60,
    "chorus-b": 80,
    "outro": 73,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 88
    assert arrangement.song.time_signature == (4, 4)
    assert expanded.total_bars == 70
    assert len(expanded.notes) == 601
    assert len(expanded.markers) == 9
    assert duration_seconds(expanded) == pytest.approx(190.91, abs=0.01)

    assert expanded.notes[0].pitch == 50
    assert expanded.notes[-1].pitch == 65
    assert min(note.pitch for note in expanded.notes) == 41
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
    assert results[0].bars == 70
    assert results[0].notes == 601
    assert results[0].markers == 9

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
