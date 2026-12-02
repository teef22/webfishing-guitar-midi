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
    / "cradle-of-forest"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 48,
    "Verse 1": 113,
    "Pre-Chorus 1": 72,
    "Chorus 1": 62,
    "Interlude": 54,
    "Verse 2": 124,
    "Pre-Chorus 2": 72,
    "Chorus 2": 62,
    "Solo": 147,
    "Final Chorus": 124,
    "Outro": 34,
}

MARKERS = [
    (1, "Intro"),
    (9, "Verse 1"),
    (25, "Pre-Chorus 1"),
    (33, "Chorus 1"),
    (41, "Interlude"),
    (49, "Verse 2"),
    (65, "Pre-Chorus 2"),
    (73, "Chorus 2"),
    (81, "Solo"),
    (101, "Final Chorus"),
    (117, "Outro"),
]

PATTERN_BARS = {
    "intro": 8,
    "verse-a": 16,
    "pre": 8,
    "chorus": 8,
    "interlude": 8,
    "verse-b": 16,
    "solo": 20,
    "outro": 6,
}

PATTERN_NOTES = {
    "intro": 48,
    "verse-a": 113,
    "pre": 72,
    "chorus": 62,
    "interlude": 54,
    "verse-b": 124,
    "solo": 147,
    "outro": 34,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 75
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 122
    assert len(expanded.notes) == 912
    assert len(expanded.markers) == 11
    assert duration_seconds(expanded) == pytest.approx(390.4, abs=0.01)

    assert expanded.notes[0].pitch == 40
    assert expanded.notes[-1].pitch == 59
    assert min(note.pitch for note in expanded.notes) == 40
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
    assert results[0].bars == 122
    assert results[0].notes == 912
    assert results[0].markers == 11

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
