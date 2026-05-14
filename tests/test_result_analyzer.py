import pytest

from src.analysis.result_analyzer import ResultAnalyzer


def test_analyze_samples_calculates_basic_statistics():
    samples = [
        {"sample_index": 1, "value": 10.0, "status": "success"},
        {"sample_index": 2, "value": 20.0, "status": "success"},
        {"sample_index": 3, "value": 30.0, "status": "success"},
    ]

    result = ResultAnalyzer.analyze_samples(samples)

    assert result["total_samples"] == 3
    assert result["successful_samples"] == 3
    assert result["failed_samples"] == 0
    assert result["success_rate"] == 100.0
    assert result["failure_rate"] == 0.0
    assert result["mean"] == 20.0
    assert result["median"] == 20.0
    assert result["min"] == 10.0
    assert result["max"] == 30.0
    assert result["range"] == 20.0
    assert result["standard_deviation"] == pytest.approx(10.0)
    assert result["coefficient_of_variation"] == pytest.approx(0.5)


def test_analyze_samples_ignores_failed_samples_in_statistics():
    samples = [
        {"sample_index": 1, "value": 10.0, "status": "success"},
        {"sample_index": 2, "value": None, "status": "failed"},
        {"sample_index": 3, "value": 30.0, "status": "success"},
    ]

    result = ResultAnalyzer.analyze_samples(samples)

    assert result["total_samples"] == 3
    assert result["successful_samples"] == 2
    assert result["failed_samples"] == 1
    assert result["success_rate"] == pytest.approx(66.6666666667)
    assert result["failure_rate"] == pytest.approx(33.3333333333)
    assert result["mean"] == 20.0
    assert result["median"] == 20.0
    assert result["min"] == 10.0
    assert result["max"] == 30.0


def test_analyze_samples_handles_all_failed_samples():
    samples = [
        {"sample_index": 1, "value": None, "status": "failed"},
        {"sample_index": 2, "value": None, "status": "failed"},
    ]

    result = ResultAnalyzer.analyze_samples(samples)

    assert result["total_samples"] == 2
    assert result["successful_samples"] == 0
    assert result["failed_samples"] == 2
    assert result["success_rate"] == 0.0
    assert result["failure_rate"] == 100.0
    assert result["mean"] is None
    assert result["median"] is None
    assert result["standard_deviation"] is None
    assert result["min"] is None
    assert result["max"] is None
    assert result["range"] is None
    assert result["coefficient_of_variation"] is None
