import pytest

from src.testing.test_framework import AmmeterTestFramework


def test_calculate_measurements_count_uses_total_duration_when_available():
    testing_config = {
        "measurements_count": 5,
        "total_duration_seconds": 10,
        "sampling_frequency_hz": 2,
    }

    result = AmmeterTestFramework._calculate_measurements_count(testing_config)

    assert result == 20


def test_calculate_measurements_count_falls_back_to_configured_count_without_duration():
    testing_config = {
        "measurements_count": 7,
        "sampling_frequency_hz": 1,
    }

    result = AmmeterTestFramework._calculate_measurements_count(testing_config)

    assert result == 7


@pytest.mark.parametrize(
    "testing_config, expected_error",
    [
        ({"measurements_count": 0, "sampling_frequency_hz": 1}, "measurements_count"),
        ({"measurements_count": 5, "sampling_frequency_hz": 0}, "sampling_frequency_hz"),
        ({"measurements_count": 5, "total_duration_seconds": 0, "sampling_frequency_hz": 1}, "total_duration_seconds"),
    ],
)
def test_calculate_measurements_count_validates_invalid_values(testing_config, expected_error):
    with pytest.raises(ValueError, match=expected_error):
        AmmeterTestFramework._calculate_measurements_count(testing_config)
