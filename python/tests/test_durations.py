import pytest

from canary.durations import parse_duration


def test_hours_minutes_and_seconds() -> None:
    assert parse_duration("2h5m10s") == 7510


def test_hours_and_minutes() -> None:
    assert parse_duration("1h30m") == 5400


def test_seconds_only() -> None:
    assert parse_duration("45s") == 45


def test_hours_only() -> None:
    assert parse_duration("2h") == 7200


def test_surrounding_spaces_are_ignored() -> None:
    assert parse_duration("  1h30m  ") == 5400


def test_invalid_durations_raise_value_error() -> None:
    with pytest.raises(ValueError):
        parse_duration("")
    with pytest.raises(ValueError):
        parse_duration("45")
    with pytest.raises(ValueError):
        parse_duration("1d")
    with pytest.raises(ValueError):
        parse_duration("30m1h")
    with pytest.raises(ValueError):
        parse_duration("1h1h")
    with pytest.raises(ValueError):
        parse_duration("1h 30m")
