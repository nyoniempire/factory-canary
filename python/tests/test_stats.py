import pytest

from canary.stats import mean, median


def test_mean() -> None:
    assert mean([1, 2, 3, 4]) == 2.5


def test_median_of_an_odd_count() -> None:
    assert median([5, 1, 3]) == 3


def test_nothing_has_no_mean_or_median() -> None:
    with pytest.raises(ValueError):
        mean([])
    with pytest.raises(ValueError):
        median([])
