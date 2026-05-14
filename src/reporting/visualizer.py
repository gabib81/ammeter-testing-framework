from pathlib import Path
from typing import Dict, List

import matplotlib.pyplot as plt


class ResultVisualizer:
    """
    Creates visualization charts for ammeter test results.
    """

    def __init__(self, run_dir: Path):
        """
        Args:
            run_dir: The directory of the current test run.
        """
        self.run_dir = Path(run_dir)
        self.plots_dir = self.run_dir / "plots"
        self.plots_dir.mkdir(parents=True, exist_ok=True)

    def create_all_charts(self, results: Dict):
        """
        Creates all supported charts for the test run.

        Args:
            results: Test results returned from AmmeterTestFramework.
        """
        self._create_measurement_charts(results)
        self._create_distribution_charts(results)
        self._create_mean_comparison_chart(results)
        self._create_standard_deviation_comparison_chart(results)

    def _create_measurement_charts(self, results: Dict):
        """
        Creates one line chart per ammeter showing measurements over sample index.
        """
        for ammeter_type, result in results.items():
            successful_samples = [
                sample
                for sample in result["samples"]
                if sample["status"] == "success" and sample["value"] is not None
            ]

            if not successful_samples:
                continue

            sample_indexes = [
                sample["sample_index"]
                for sample in successful_samples
            ]

            values = [
                sample["value"]
                for sample in successful_samples
            ]

            plt.figure(figsize=(10, 6))
            plt.plot(sample_indexes, values, marker="o")
            plt.title(f"{result['ammeter_name']} Current Measurements")
            plt.xlabel("Sample Index")
            plt.ylabel("Current (A)")
            plt.grid(True)
            plt.tight_layout()

            output_path = self.plots_dir / f"{ammeter_type}_measurements.png"
            plt.savefig(output_path)
            plt.close()

    def _create_distribution_charts(self, results: Dict):
        """
        Creates one histogram per ammeter showing the distribution of current measurements.
        """
        for ammeter_type, result in results.items():
            successful_values = [
                sample["value"]
                for sample in result["samples"]
                if sample["status"] == "success" and sample["value"] is not None
            ]

            if not successful_values:
                continue

            plt.figure(figsize=(10, 6))
            plt.hist(successful_values, bins="auto")
            plt.title(f"{result['ammeter_name']} Measurement Distribution")
            plt.xlabel("Current (A)")
            plt.ylabel("Frequency")
            plt.grid(True)
            plt.tight_layout()

            output_path = self.plots_dir / f"{ammeter_type}_distribution.png"
            plt.savefig(output_path)
            plt.close()

    def _create_mean_comparison_chart(self, results: Dict):
        """
        Creates a bar chart comparing mean current values between ammeters.
        """
        ammeter_names: List[str] = []
        mean_values: List[float] = []

        for _, result in results.items():
            mean_value = result["analysis"]["mean"]

            if mean_value is not None:
                ammeter_names.append(result["ammeter_name"])
                mean_values.append(mean_value)

        if not mean_values:
            return

        plt.figure(figsize=(10, 6))
        plt.bar(ammeter_names, mean_values)
        plt.title("Mean Current Comparison")
        plt.xlabel("Ammeter")
        plt.ylabel("Mean Current (A)")
        plt.tight_layout()

        output_path = self.plots_dir / "comparison_mean_current.png"
        plt.savefig(output_path)
        plt.close()

    def _create_standard_deviation_comparison_chart(self, results: Dict):
        """
        Creates a bar chart comparing standard deviation between ammeters.
        Lower values usually indicate more stable measurements.
        """
        ammeter_names: List[str] = []
        std_values: List[float] = []

        for _, result in results.items():
            standard_deviation = result["analysis"]["standard_deviation"]

            if standard_deviation is not None:
                ammeter_names.append(result["ammeter_name"])
                std_values.append(standard_deviation)

        if not std_values:
            return

        plt.figure(figsize=(10, 6))
        plt.bar(ammeter_names, std_values)
        plt.title("Measurement Stability Comparison")
        plt.xlabel("Ammeter")
        plt.ylabel("Standard Deviation")
        plt.tight_layout()

        output_path = self.plots_dir / "comparison_standard_deviation.png"
        plt.savefig(output_path)
        plt.close()