import time
from datetime import datetime
from typing import Dict

from Ammeters.client import request_current_from_ammeter
from src.analysis.result_analyzer import ResultAnalyzer
from src.utils.config import load_config


class AmmeterTestFramework:
    """
    A testing framework for collecting current measurements from multiple ammeter emulators.

    This class provides a unified interface for running tests against different ammeter types
    using configuration-driven ports, commands, sampling count, total duration, and sampling frequency.
    """

    def __init__(self, config_path: str = "config/config.yaml"):
        """
        Initializes the framework by loading the YAML configuration file.

        Args:
            config_path: Path to the configuration file.
        """
        self.config_path = config_path
        self.config = load_config(config_path)

    @staticmethod
    def _calculate_measurements_count(testing_config: Dict) -> int:
        """
        Calculates the effective number of measurements to collect.

        Priority:
        1. If total_duration_seconds is configured, calculate the number of samples using:
           total_duration_seconds * sampling_frequency_hz.
        2. Otherwise, use measurements_count directly.

        This keeps backward compatibility with the original configuration while also supporting
        the assignment requirement for total test duration.
        """
        sampling_frequency_hz = testing_config["sampling_frequency_hz"]
        total_duration_seconds = testing_config.get("total_duration_seconds")
        configured_measurements_count = testing_config["measurements_count"]

        if sampling_frequency_hz <= 0:
            raise ValueError("sampling_frequency_hz must be greater than 0")

        if configured_measurements_count <= 0:
            raise ValueError("measurements_count must be greater than 0")

        if total_duration_seconds is not None:
            if total_duration_seconds <= 0:
                raise ValueError("total_duration_seconds must be greater than 0")

            calculated_measurements_count = int(total_duration_seconds * sampling_frequency_hz)

            if calculated_measurements_count <= 0:
                raise ValueError(
                    "Calculated measurements count must be greater than 0. "
                    "Check total_duration_seconds and sampling_frequency_hz."
                )

            return calculated_measurements_count

        return configured_measurements_count

    def run_test(self, ammeter_type: str) -> Dict:
        """
        Runs a sampling test for a single ammeter type.

        Args:
            ammeter_type: The ammeter key from the config file.
                          Example: 'greenlee', 'entes', 'circutor'.

        Returns:
            A dictionary containing metadata and collected measurement samples.
        """
        if ammeter_type not in self.config["ammeters"]:
            raise ValueError(f"Unsupported ammeter type: {ammeter_type}")

        ammeter_config = self.config["ammeters"][ammeter_type]
        testing_config = self.config["testing"]

        ammeter_name = ammeter_config["name"]
        port = ammeter_config["port"]
        command = ammeter_config["command"].encode("utf-8")

        sampling_frequency_hz = testing_config["sampling_frequency_hz"]
        total_duration_seconds = testing_config.get("total_duration_seconds")
        measurements_count = self._calculate_measurements_count(testing_config)
        delay_between_samples = 1 / sampling_frequency_hz

        print(f"\nRunning test for {ammeter_name}")
        print(f"Port: {port}")
        print(f"Measurements count: {measurements_count}")
        print(f"Total duration seconds: {total_duration_seconds}")
        print(f"Sampling frequency: {sampling_frequency_hz} Hz")

        samples = []
        started_at = datetime.now().isoformat()

        for sample_index in range(1, measurements_count + 1):
            sample_timestamp = datetime.now().isoformat()

            current_value = request_current_from_ammeter(
                port=port,
                command=command,
                print_result=False
            )

            sample = {
                "sample_index": sample_index,
                "timestamp": sample_timestamp,
                "value": current_value,
                "status": "success" if current_value is not None else "failed"
            }

            samples.append(sample)

            print(
                f"{ammeter_name} sample {sample_index}/{measurements_count}: "
                f"{current_value}"
            )

            if sample_index < measurements_count:
                time.sleep(delay_between_samples)

        finished_at = datetime.now().isoformat()

        successful_samples = [
            sample for sample in samples
            if sample["status"] == "success"
        ]

        failed_samples = [
            sample for sample in samples
            if sample["status"] == "failed"
        ]

        analysis = ResultAnalyzer.analyze_samples(samples)

        result = {
            "ammeter_type": ammeter_type,
            "ammeter_name": ammeter_name,
            "port": port,
            "command": ammeter_config["command"],
            "started_at": started_at,
            "finished_at": finished_at,
            "measurements_requested": measurements_count,
            "configured_measurements_count": testing_config["measurements_count"],
            "total_duration_seconds": total_duration_seconds,
            "sampling_frequency_hz": sampling_frequency_hz,
            "successful_samples_count": len(successful_samples),
            "failed_samples_count": len(failed_samples),
            "samples": samples,
            "analysis": analysis
        }

        return result

    def run_all_tests(self) -> Dict[str, Dict]:
        """
        Runs sampling tests for all configured ammeters.

        Returns:
            A dictionary where each key is an ammeter type and each value is the test result.
        """
        all_results = {}

        for ammeter_type in self.config["ammeters"].keys():
            all_results[ammeter_type] = self.run_test(ammeter_type)

        return all_results
