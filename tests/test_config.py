from src.utils.config import load_config


def test_config_contains_required_sections():
    config = load_config("config/config.yaml")

    assert "ammeters" in config
    assert "testing" in config
    assert "result_management" in config


def test_config_contains_all_required_ammeters():
    config = load_config("config/config.yaml")

    assert "greenlee" in config["ammeters"]
    assert "entes" in config["ammeters"]
    assert "circutor" in config["ammeters"]


def test_testing_config_contains_sampling_settings():
    config = load_config("config/config.yaml")
    testing_config = config["testing"]

    assert testing_config["startup_delay_seconds"] > 0
    assert testing_config["measurements_count"] > 0
    assert testing_config["total_duration_seconds"] > 0
    assert testing_config["sampling_frequency_hz"] > 0
