import yaml


def load_config(config_path: str = "config/config.yaml") -> dict:
    """
    Loads YAML configuration from the provided config file path.

    Args:
        config_path: Path to the YAML configuration file.

    Returns:
        Configuration dictionary.
    """
    with open(config_path, "r", encoding="utf-8") as config_file:
        return yaml.safe_load(config_file)