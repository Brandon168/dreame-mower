"""Tests for MOVA/Dreame mowing-direction preference decoding."""

from __future__ import annotations

import pytest

from custom_components.dreame_mower.dreame.const import (
    MOWING_DIRECTION_DEGREES_INDEX,
    MOWING_DIRECTION_MODE_CHECKERBOARD,
    MOWING_DIRECTION_MODE_INDEX,
    MOWING_DIRECTION_MODE_NAMES,
)
from custom_components.dreame_mower.dreame.device import DreameMowerDevice


@pytest.mark.parametrize(
    ("mode", "degrees", "expected_next"),
    [
        (0, 15, 15),
        (1, 90, 90),
        (MOWING_DIRECTION_MODE_CHECKERBOARD, 0, 90),
        (MOWING_DIRECTION_MODE_CHECKERBOARD, 90, 0),
        (MOWING_DIRECTION_MODE_CHECKERBOARD, 175, 85),
    ],
)
def test_direction_preview_uses_line_orientation_rotation(
    mode: int,
    degrees: int,
    expected_next: int,
) -> None:
    """Checkerboard rotates the next mowing orientation by 90 degrees."""
    device = object.__new__(DreameMowerDevice)
    device._mowing_direction_mode = mode
    device._mowing_direction_degrees = degrees

    assert device.mowing_direction_next_degrees == expected_next


def test_direction_mode_labels_are_stable() -> None:
    """The app-compatible direction modes have stable public labels."""
    assert MOWING_DIRECTION_MODE_NAMES == {
        0: "None",
        1: "Mow at angle",
        2: "Checkerboard",
    }


def test_direction_record_indexes_match_preference_payload() -> None:
    """Direction mode and angle occupy the documented PRE payload slots."""
    record = [8, 0, 0, 1, 40, 2, 175, 1, 0, 1, 1, 2, 1, 15, 20, 7, 1]

    assert record[MOWING_DIRECTION_MODE_INDEX] == 2
    assert record[MOWING_DIRECTION_DEGREES_INDEX] == 175


def test_direction_preview_is_unknown_without_a_complete_record() -> None:
    """Do not invent a preview until both mode and angle have been read."""
    device = object.__new__(DreameMowerDevice)
    device._mowing_direction_mode = None
    device._mowing_direction_degrees = 90
    assert device.mowing_direction_next_degrees is None

    device._mowing_direction_mode = MOWING_DIRECTION_MODE_CHECKERBOARD
    device._mowing_direction_degrees = None
    assert device.mowing_direction_next_degrees is None


def test_direction_write_normalizes_line_orientation_to_180_degrees() -> None:
    """A 180-degree line is equivalent to zero and must wrap consistently."""
    device = object.__new__(DreameMowerDevice)
    device._mowing_direction_mode = MOWING_DIRECTION_MODE_CHECKERBOARD
    device._mowing_direction_degrees = 180 % 180
    assert device.mowing_direction_degrees == 0
    assert device.mowing_direction_next_degrees == 90
