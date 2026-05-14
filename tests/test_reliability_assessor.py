from src.analysis.reliability_assessor import ReliabilityAssessor


def test_assess_ranks_by_success_rate_first():
    results = {
        "greenlee": {
            "ammeter_name": "Greenlee",
            "analysis": {
                "success_rate": 100.0,
                "standard_deviation": 5.0,
                "coefficient_of_variation": 0.5,
            },
        },
        "entes": {
            "ammeter_name": "ENTES",
            "analysis": {
                "success_rate": 80.0,
                "standard_deviation": 1.0,
                "coefficient_of_variation": 0.1,
            },
        },
    }

    assessment = ReliabilityAssessor.assess(results)

    assert assessment["ranking"][0]["ammeter_name"] == "Greenlee"
    assert assessment["ranking"][0]["rank"] == 1
    assert assessment["most_reliable_ammeter"]["ammeter_name"] == "Greenlee"


def test_assess_uses_lowest_coefficient_of_variation_when_success_rate_is_equal():
    results = {
        "greenlee": {
            "ammeter_name": "Greenlee",
            "analysis": {
                "success_rate": 100.0,
                "standard_deviation": 5.0,
                "coefficient_of_variation": 0.5,
            },
        },
        "entes": {
            "ammeter_name": "ENTES",
            "analysis": {
                "success_rate": 100.0,
                "standard_deviation": 1.0,
                "coefficient_of_variation": 0.1,
            },
        },
    }

    assessment = ReliabilityAssessor.assess(results)

    assert assessment["ranking"][0]["ammeter_name"] == "ENTES"
    assert assessment["ranking"][0]["rank"] == 1
    assert assessment["ranking"][1]["ammeter_name"] == "Greenlee"
    assert assessment["ranking"][1]["rank"] == 2


def test_assess_handles_none_coefficient_of_variation_as_least_stable():
    results = {
        "greenlee": {
            "ammeter_name": "Greenlee",
            "analysis": {
                "success_rate": 100.0,
                "standard_deviation": 0.0,
                "coefficient_of_variation": None,
            },
        },
        "entes": {
            "ammeter_name": "ENTES",
            "analysis": {
                "success_rate": 100.0,
                "standard_deviation": 1.0,
                "coefficient_of_variation": 0.1,
            },
        },
    }

    assessment = ReliabilityAssessor.assess(results)

    assert assessment["ranking"][0]["ammeter_name"] == "ENTES"
    assert assessment["ranking"][1]["ammeter_name"] == "Greenlee"
