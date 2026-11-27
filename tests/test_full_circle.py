from __future__ import annotations

from pathlib import Path

import pytest

from webfishing_midi.builder import (
    BEATS_PER_BAR,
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
    / "half-moon-run"
    / "full-circle"
    / "transcription"
    / "arrangement.yaml"
)


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


@pytest.mark.parametrize(
    ("key", "bars", "notes", "markers", "seconds", "first_pitch", "last_pitch"),
    [
        ("full", 127, 1009, 13, 171.24, 46, 48),
        ("short", 56, 448, 7, 75.51, 46, 50),
        ("loop-verse", 8, 64, 1, 10.79, 46, 57),
        ("loop-chorus", 8, 64, 1, 10.79, 50, 50),
    ],
)
def test_variant_structure(arrangement, key, bars, notes, markers, seconds, first_pitch, last_pitch):
    expanded = expand_variant(arrangement, key)

    assert expanded.total_bars == bars
    assert len(expanded.notes) == notes
    assert len(expanded.markers) == markers
    assert duration_seconds(expanded) == pytest.approx(seconds, abs=0.01)

    assert expanded.notes[0].pitch == first_pitch
    assert expanded.notes[-1].pitch == last_pitch
    assert all(MIDI_MIN_PITCH <= note.pitch <= MIDI_MAX_PITCH for note in expanded.notes)

    # The current arrangement is monophonic; all notes are eighth notes except
    # the final whole note.
    assert max(note.velocity for note in expanded.notes) <= 127
    assert not verify_expanded(expanded)


def test_markers(arrangement):
    expected = {
        "full": [
            (1, "Intro"),
            (9, "Verse 1"),
            (17, "Chorus 1"),
            (25, "Verse 2"),
            (33, "Chorus 2"),
            (41, "Interlude"),
            (57, "Verse 3"),
            (65, "Chorus 3"),
            (81, "Verse 4"),
            (89, "Chorus 4"),
            (97, "Interlude 2"),
            (113, "Chorus 5"),
            (127, "Outro"),
        ],
        "short": [
            (1, "Intro"),
            (9, "Verse 1"),
            (17, "Chorus 1"),
            (25, "Verse 2"),
            (33, "Chorus 2"),
            (41, "Verse 3"),
            (49, "Chorus 3"),
        ],
        "loop-verse": [(1, "Verse loop")],
        "loop-chorus": [(1, "Chorus loop")],
    }

    for key, rows in expected.items():
        expanded = expand_variant(arrangement, key)
        assert [(marker.bar, marker.name) for marker in expanded.markers] == rows
        for marker in expanded.markers:
            assert marker.tick % (BEATS_PER_BAR * arrangement.song.ppq) == 0


def test_pattern_source_alignment(arrangement):
    patterns = arrangement.song.patterns
    assert patterns["intro"].bars == 8
    assert patterns["verse"].bars == 8
    assert patterns["chorus"].bars == 8
    assert patterns["chorus-tail"].bars == 6
    assert patterns["final"].bars == 1

    # First note of the PDF intro: A string, fret 1 -> A#2 (46).
    assert patterns["intro"].notes[0].pitch(arrangement.song.tuning) == 46
    # Final note of the full song: A string, fret 3 -> C3 (48).
    assert patterns["final"].notes[0].pitch(arrangement.song.tuning) == 48


def test_generated_files_verify(arrangement, tmp_path):
    built = build_all(arrangement, tmp_path)
    assert {expanded.key for _path, expanded in built} == {
        "full",
        "short",
        "loop-verse",
        "loop-chorus",
    }

    results = verify_all(arrangement, tmp_path)
    assert all(result.ok for result in results), [
        (result.key, result.errors) for result in results if not result.ok
    ]

    for path, _expanded in built:
        assert path.is_file()
        assert path.stat().st_size < 3 * 1024 * 1024
