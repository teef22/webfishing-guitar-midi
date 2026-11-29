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
    / "rammstein"
    / "du-hast"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 144,
    "Guitar Theme 1": 98,
    "Verse 1": 152,
    "Guitar Theme 2": 99,
    "Verse 2": 89,
    "Chorus 1": 137,
    "Post Chorus": 92,
    "Bridge 1": 47,
    "Verse 3": 89,
    "Bridge 2": 136,
    "Chorus 2": 137,
    "Outro": 20,
}

MARKERS = [
    (1, "Intro"),
    (5, "Guitar Theme 1"),
    (13, "Verse 1"),
    (29, "Guitar Theme 2"),
    (37, "Verse 2"),
    (45, "Chorus 1"),
    (53, "Post Chorus"),
    (61, "Bridge 1"),
    (69, "Verse 3"),
    (77, "Bridge 2"),
    (85, "Chorus 2"),
    (93, "Outro"),
]

PATTERN_BARS = {
    "intro": 4,
    "guitar-theme-1": 8,
    "verse-1a": 4,
    "verse-1b": 4,
    "guitar-theme-2": 8,
    "verse-2": 8,
    "chorus-1": 8,
    "post-chorus": 8,
    "bridge-1": 8,
    "verse-3": 8,
    "bridge-2": 8,
    "chorus-2": 8,
    "outro": 2,
}

PATTERN_NOTES = {
    "intro": 144,
    "guitar-theme-1": 98,
    "verse-1a": 38,
    "verse-1b": 38,
    "guitar-theme-2": 99,
    "verse-2": 89,
    "chorus-1": 137,
    "post-chorus": 92,
    "bridge-1": 47,
    "verse-3": 89,
    "bridge-2": 136,
    "chorus-2": 137,
    "outro": 20,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 120
    assert arrangement.song.time_signature == (4, 4)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == 94
    assert len(expanded.notes) == 1240
    assert len(expanded.markers) == 12
    assert duration_seconds(expanded) == pytest.approx(188.0, abs=0.01)

    assert expanded.notes[0].pitch == 64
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
    assert counts["Verse 1"] == 152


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
    assert results[0].bars == 94
    assert results[0].notes == 1240
    assert results[0].markers == 12

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
