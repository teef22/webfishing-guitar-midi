from __future__ import annotations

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
    / "toby-fox"
    / "fallen-down"
    / "transcription"
    / "arrangement.yaml"
)


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


@pytest.mark.parametrize(
    ("key", "bars", "notes", "markers", "seconds"),
    [
        ("full", 45, 455, 5, 90.0),
        ("short", 27, 273, 3, 54.0),
    ],
)
def test_variant_structure(arrangement, key, bars, notes, markers, seconds):
    expanded = expand_variant(arrangement, key)

    assert arrangement.song.tempo_bpm == 90
    assert arrangement.song.time_signature == (6, 8)
    assert arrangement.song.capo == 0
    assert expanded.total_bars == bars
    assert len(expanded.notes) == notes
    assert len(expanded.markers) == markers
    assert duration_seconds(expanded) == pytest.approx(seconds, abs=0.01)

    assert expanded.notes[0].pitch == 50
    assert expanded.notes[-1].pitch == 52
    assert min(note.pitch for note in expanded.notes) == 43
    assert max(note.pitch for note in expanded.notes) == 67
    assert all(MIDI_MIN_PITCH <= note.pitch <= MIDI_MAX_PITCH for note in expanded.notes)
    assert max(note.velocity for note in expanded.notes) <= 127
    assert not verify_expanded(expanded)


def test_markers(arrangement):
    expected = {
        "full": [
            (1, "Theme 1"),
            (10, "Theme 2"),
            (19, "Theme 3"),
            (28, "Theme 4"),
            (37, "Theme 5"),
        ],
        "short": [
            (1, "Theme 1"),
            (10, "Theme 2"),
            (19, "Theme 3"),
        ],
    }

    for key, rows in expected.items():
        expanded = expand_variant(arrangement, key)
        assert [(marker.bar, marker.name) for marker in expanded.markers] == rows


def test_pattern(arrangement):
    patterns = arrangement.song.patterns
    assert list(patterns) == ["theme"]
    assert patterns["theme"].bars == 9
    assert len(patterns["theme"].notes) == 91


def test_generated_files_verify(arrangement, tmp_path):
    built = build_all(arrangement, tmp_path)
    assert {expanded.key for _path, expanded in built} == {"full", "short"}

    results = verify_all(arrangement, tmp_path)
    assert all(result.ok for result in results), [
        (result.key, result.errors) for result in results if not result.ok
    ]
    assert all(result.max_polyphony == 2 for result in results)

    for path, _expanded in built:
        assert path.is_file()
        assert path.stat().st_size < 3 * 1024 * 1024
