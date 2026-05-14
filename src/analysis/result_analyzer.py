import statistics
from typing import Dict, List, Optional


class ResultAnalyzer:
    """
    Analyzes ammeter measurement samples and calculates statistical metrics.
    """

    @staticmethod
    def analyze_samples(samples: List[Dict]) -> Dict:
        """
        Calculates statistical metrics for successful measurement samples.

        Args:
            samples: A list of measurement sample dictionaries.

        Returns:
            A dictionary containing statistical analysis results.
        """
        successful_values = [
            sample["value"]
            for sample in samples
            if sample.get("status") == "success" and sample.get("value") is not None
        ]

        total_samples = len(samples)
        successful_samples = len(successful_values)
        failed_samples = total_samples - successful_samples

        success_rate = (
            successful_samples / total_samples * 100
            if total_samples > 0
            else 0
        )

        failure_rate = (
            failed_samples / total_samples * 100
            if total_samples > 0
            else 0
        )

        if not successful_values:
            return {
                "total_samples": total_samples,
                "successful_samples": successful_samples,
                "failed_samples": failed_samples,
                "success_rate": success_rate,
                "failure_rate": failure_rate,
                "mean": None,
                "median": None,
                "standard_deviation": None,
                "min": None,
                "max": None,
                "range": None,
                "coefficient_of_variation": None
            }

        mean_value = statistics.mean(successful_values)
        median_value = statistics.median(successful_values)
        min_value = min(successful_values)
        max_value = max(successful_values)
        range_value = max_value - min_value

        if len(successful_values) > 1:
            standard_deviation = statistics.stdev(successful_values)
        else:
            standard_deviation = 0.0

        coefficient_of_variation = (
            standard_deviation / mean_value
            if mean_value != 0
            else None
        )

        return {
            "total_samples": total_samples,
            "successful_samples": successful_samples,
            "failed_samples": failed_samples,
            "success_rate": success_rate,
            "failure_rate": failure_rate,
            "mean": mean_value,
            "median": median_value,
            "standard_deviation": standard_deviation,
            "min": min_value,
            "max": max_value,
            "range": range_value,
            "coefficient_of_variation": coefficient_of_variation
        }