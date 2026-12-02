from __future__ import annotations

from collections import Counter
from pathlib import Path

import pytest
from mido import MidiFile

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
    / "jonathan-coulton"
    / "want-you-gone"
    / "transcription"
    / "arrangement.yaml"
)

SECTION_COUNTS = {
    "Intro": 12,
    "Verse 1": 96,
    "Chorus 1": 91,
    "Verse 2": 96,
    "Chorus 2": 93,
    "Verse 3": 46,
    "Verse 3 (cont.)": 61,
    "Chorus 3": 87,
    "Outro": 74,
}

MARKERS = [
    (1, "Intro"),
    (3, "Verse 1"),
    (11, "Chorus 1"),
    (19, "Verse 2"),
    (27, "Chorus 2"),
    (35, "Verse 3"),
    (40, "Verse 3 (cont.)"),
    (45, "Chorus 3"),
    (52, "Outro"),
]

PATTERN_BARS = {
    "intro": 2,
    "verse-a": 2,
    "verse-b": 2,
    "verse-c": 2,
    "verse-d1": 1,
    "verse-d2": 1,
    "chorus-a": 2,
    "chorus-b": 2,
    "chorus-c": 2,
    "chorus-d": 2,
    "bridge": 1,
    "chorus-2a": 1,
    "chorus-2b": 2,
    "chorus-2c": 2,
    "chorus-2d": 2,
    "verse-3a": 2,
    "verse-3b": 2,
    "verse-3c": 1,
    "chorus-3a": 1,
    "tag": 2,
    "outro": 1,
}

PATTERN_NOTES = {
    "intro": 12,
    "verse-a": 23,
    "verse-b": 26,
    "verse-c": 23,
    "verse-d1": 12,
    "verse-d2": 12,
    "chorus-a": 21,
    "chorus-b": 19,
    "chorus-c": 24,
    "chorus-d": 27,
    "bridge": 6,
    "chorus-2a": 9,
    "chorus-2b": 24,
    "chorus-2c": 23,
    "chorus-2d": 31,
    "verse-3a": 16,
    "verse-3b": 18,
    "verse-3c": 12,
    "chorus-3a": 9,
    "tag": 35,
    "outro": 4,
}


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 100
    assert arrangement.song.time_signature == (4, 4)
    assert expanded.total_bars == 56
    assert len(expanded.notes) == 656
    assert len(expanded.markers) == 9
    assert duration_seconds(expanded) == pytest.approx(134.4, abs=0.01)

    assert expanded.notes[0].pitch == 45
    assert expanded.notes[-1].pitch == 61
    assert min(note.pitch for note in expanded.notes) == 40
    assert max(note.pitch for note in expanded.notes) == 70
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
    assert results[0].bars == 56
    assert results[0].notes == 656
    assert results[0].markers == 9

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024

    mid = MidiFile(path)
    copyright_texts = [msg.text for msg in mid.tracks[0] if msg.type == "copyright"]
    assert copyright_texts == [
        "Fan-made transcription for personal use. Want You Gone (c) Jonathan Coulton / Valve."
    ]
