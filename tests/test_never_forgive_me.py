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
    / "akira-yamaoka"
    / "never-forgive-me-never-forget-me"
    / "transcription"
    / "arrangement.yaml"
)


@pytest.fixture(scope="module")
def arrangement():
    return load_arrangement(ARRANGEMENT)


def test_variant_structure(arrangement):
    expanded = expand_variant(arrangement, "full")

    assert arrangement.song.tempo_bpm == 70
    assert arrangement.song.time_signature == (4, 4)
    assert expanded.total_bars == 41
    assert len(expanded.notes) == 256
    assert len(expanded.markers) == 1
    assert duration_seconds(expanded) == pytest.approx(140.57, abs=0.01)

    assert expanded.notes[0].pitch == 50
    assert expanded.notes[-1].pitch == 62
    assert min(note.pitch for note in expanded.notes) == 43
    assert max(note.pitch for note in expanded.notes) == 79
    assert all(MIDI_MIN_PITCH <= note.pitch <= MIDI_MAX_PITCH for note in expanded.notes)
    assert not verify_expanded(expanded)


def test_pattern_and_marker(arrangement):
    expanded = expand_variant(arrangement, "full")
    assert [(marker.bar, marker.name) for marker in expanded.markers] == [
        (1, "Full reduction")
    ]
    assert list(arrangement.song.patterns) == ["full"]
    assert arrangement.song.patterns["full"].bars == 41
    assert len(arrangement.song.patterns["full"].notes) == 256


def test_generated_file_verifies(arrangement, tmp_path):
    built = build_all(arrangement, tmp_path)
    assert [expanded.key for _path, expanded in built] == ["full"]

    results = verify_all(arrangement, tmp_path)
    assert results[0].ok, results[0].errors
    assert results[0].max_polyphony == 3
    assert results[0].bars == 41
    assert results[0].notes == 256
    assert results[0].markers == 1

    path = built[0][0]
    assert path.is_file()
    assert path.stat().st_size < 3 * 1024 * 1024
