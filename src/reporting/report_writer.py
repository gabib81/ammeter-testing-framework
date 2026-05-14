import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Dict


class ReportWriter:
    """
    Responsible for archiving test execution results into files.

    The report writer creates a unique directory for every test run and stores:
    - Full JSON summary
    - Flat CSV file with all samples
    - Human-readable Markdown report
    """

    def __init__(self, output_dir: str = "results"):
        self.output_dir = Path(output_dir)

    def create_run_directory(self) -> Path:
        """
        Creates a unique directory for the current test run.

        Returns:
            Path to the created run directory.
        """
        run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = self.output_dir / run_id
        run_dir.mkdir(parents=True, exist_ok=True)
        return run_dir

    def save_results(
            self,
            results: Dict,
            config: Dict,
            reliability_assessment: Dict = None
    ) -> Path:
        """
        Saves all test results into JSON, CSV, and Markdown files.

        Args:
            results: Test results returned from AmmeterTestFramework.
            config: Loaded configuration dictionary.
            reliability_assessment: Optional reliability comparison between ammeters.

        Returns:
            Path to the created run directory.
        """
        run_dir = self.create_run_directory()

        self._save_summary_json(run_dir, results, config, reliability_assessment)
        self._save_samples_csv(run_dir, results)
        self._save_markdown_report(run_dir, results, config, reliability_assessment)

        return run_dir

    def _save_summary_json(
            self,
            run_dir: Path,
            results: Dict,
            config: Dict,
            reliability_assessment: Dict = None
    ):
        """
        Saves the full test results and metadata as JSON.
        """
        summary = {
            "metadata": {
                "created_at": datetime.now().isoformat(),
                "config": config
            },
            "results": results,
            "reliability_assessment": reliability_assessment
        }

        summary_file_path = run_dir / "summary.json"

        with open(summary_file_path, "w", encoding="utf-8") as summary_file:
            json.dump(summary, summary_file, indent=4)

    def _save_samples_csv(self, run_dir: Path, results: Dict):
        """
        Saves all raw measurement samples into a single CSV file.
        """
        csv_file_path = run_dir / "samples.csv"

        with open(csv_file_path, "w", newline="", encoding="utf-8") as csv_file:
            fieldnames = [
                "ammeter_type",
                "ammeter_name",
                "sample_index",
                "timestamp",
                "value",
                "status"
            ]

            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()

            for ammeter_type, result in results.items():
                for sample in result["samples"]:
                    writer.writerow({
                        "ammeter_type": ammeter_type,
                        "ammeter_name": result["ammeter_name"],
                        "sample_index": sample["sample_index"],
                        "timestamp": sample["timestamp"],
                        "value": sample["value"],
                        "status": sample["status"]
                    })

    def _save_markdown_report(
            self,
            run_dir: Path,
            results: Dict,
            config: Dict,
            reliability_assessment: Dict = None
    ):
        """
        Saves a readable Markdown report with the main analysis summary.
        """
        report_file_path = run_dir / "report.md"
        testing_config = config["testing"]

        lines = [
            "# Ammeter Test Report",
            "",
            "## Run Metadata",
            "",
            f"- Created at: {datetime.now().isoformat()}",
            f"- Configured measurements count: {testing_config['measurements_count']}",
            f"- Total duration seconds: {testing_config.get('total_duration_seconds', 'N/A')}",
            f"- Sampling frequency Hz: {testing_config['sampling_frequency_hz']}",
            "",
            "## Summary",
            "",
            "| Ammeter | Samples | Success Rate | Mean | Median | Std Dev | Min | Max | Range | Coefficient of Variation |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
        ]

        for _, result in results.items():
            analysis = result["analysis"]

            lines.append(
                f"| {result['ammeter_name']} "
                f"| {analysis['successful_samples']}/{analysis['total_samples']} "
                f"| {self._format_metric(analysis['success_rate'], '%', 2)} "
                f"| {self._format_metric(analysis['mean'])} "
                f"| {self._format_metric(analysis['median'])} "
                f"| {self._format_metric(analysis['standard_deviation'])} "
                f"| {self._format_metric(analysis['min'])} "
                f"| {self._format_metric(analysis['max'])} "
                f"| {self._format_metric(analysis['range'])} "
                f"| {self._format_metric(analysis['coefficient_of_variation'])} |"
            )

        if reliability_assessment:
            lines.extend([
                "",
                "## Reliability Assessment",
                "",
                reliability_assessment["methodology"],
                "",
                reliability_assessment["limitation"],
                "",
                "| Rank | Ammeter | Success Rate | Std Dev | Coefficient of Variation |",
                "|---:|---|---:|---:|---:|"
            ])

            for item in reliability_assessment["ranking"]:
                lines.append(
                    f"| {item['rank']} "
                    f"| {item['ammeter_name']} "
                    f"| {self._format_metric(item['success_rate'], '%', 2)} "
                    f"| {self._format_metric(item['standard_deviation'])} "
                    f"| {self._format_metric(item['coefficient_of_variation'])} |"
                )

            most_reliable = reliability_assessment["most_reliable_ammeter"]

            if most_reliable:
                lines.extend([
                    "",
                    f"Most reliable ammeter based on this run: **{most_reliable['ammeter_name']}**"
                ])

        lines.extend([
            "",
            "## Generated Artifacts",
            "",
            "- `summary.json` - Full structured test results and metadata.",
            "- `samples.csv` - Raw measurement samples for all ammeters.",
            "- `plots/` - Visualization charts for measurements and comparison.",
            "",
            "## Notes",
            "",
            "- Statistical calculations include only successful samples.",
            "- Failed samples are counted for reliability reporting.",
            "- Since no ground-truth reference current is provided, this framework evaluates relative precision and consistency rather than absolute accuracy."
        ])

        with open(report_file_path, "w", encoding="utf-8") as report_file:
            report_file.write("\n".join(lines))

    @staticmethod
    def _format_metric(value, suffix: str = "", digits: int = 6) -> str:
        """
        Formats numeric values safely for the Markdown report.
        """
        if value is None:
            return "N/A"

        return f"{value:.{digits}f}{suffix}"
