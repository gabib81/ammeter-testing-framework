import threading
import time

from Ammeters.Circutor_Ammeter import CircutorAmmeter
from Ammeters.Entes_Ammeter import EntesAmmeter
from Ammeters.Greenlee_Ammeter import GreenleeAmmeter
from src.reporting.report_writer import ReportWriter
from src.reporting.visualizer import ResultVisualizer
from src.testing.test_framework import AmmeterTestFramework
from src.utils.config import load_config
from src.analysis.reliability_assessor import ReliabilityAssessor

CONFIG_PATH = "config/config.yaml"


def run_greenlee_emulator(port: int):
    greenlee = GreenleeAmmeter(port)
    greenlee.start_server()


def run_entes_emulator(port: int):
    entes = EntesAmmeter(port)
    entes.start_server()


def run_circutor_emulator(port: int):
    circutor = CircutorAmmeter(port)
    circutor.start_server()


def start_ammeter_emulators(config: dict):
    """
    Starts all ammeter emulators in separate daemon threads based on the configuration file.
    """
    ammeters_config = config["ammeters"]

    threading.Thread(
        target=run_greenlee_emulator,
        args=(ammeters_config["greenlee"]["port"],),
        daemon=True
    ).start()

    threading.Thread(
        target=run_entes_emulator,
        args=(ammeters_config["entes"]["port"],),
        daemon=True
    ).start()

    threading.Thread(
        target=run_circutor_emulator,
        args=(ammeters_config["circutor"]["port"],),
        daemon=True
    ).start()


def format_metric(value, suffix: str = "", digits: int = 6) -> str:
    """
    Formats numeric metric values safely.
    """
    if value is None:
        return "N/A"

    return f"{value:.{digits}f}{suffix}"


def print_results_summary(results: dict):
    """
    Prints a short summary of all ammeter test results, including statistical metrics.
    """
    print("\nTest execution summary:")
    print("-----------------------")

    for ammeter_type, result in results.items():
        analysis = result["analysis"]

        print(f"\n{result['ammeter_name']}:")
        print(
            f"  Samples: "
            f"{analysis['successful_samples']}/{analysis['total_samples']} successful, "
            f"{analysis['failed_samples']} failed"
        )
        print(f"  Success rate: {format_metric(analysis['success_rate'], '%', 2)}")
        print(f"  Failure rate: {format_metric(analysis['failure_rate'], '%', 2)}")
        print(f"  Mean current: {format_metric(analysis['mean'], ' A')}")
        print(f"  Median current: {format_metric(analysis['median'], ' A')}")
        print(f"  Standard deviation: {format_metric(analysis['standard_deviation'])}")
        print(f"  Min current: {format_metric(analysis['min'], ' A')}")
        print(f"  Max current: {format_metric(analysis['max'], ' A')}")
        print(f"  Range: {format_metric(analysis['range'])}")
        print(
            f"  Coefficient of variation: "
            f"{format_metric(analysis['coefficient_of_variation'])}"
        )

def print_reliability_summary(reliability_assessment: dict):
    """
    Prints reliability ranking between all tested ammeters.
    """
    print("\nReliability assessment:")
    print("-----------------------")
    print(reliability_assessment["methodology"])
    print(reliability_assessment["limitation"])

    print("\nRanking:")

    for item in reliability_assessment["ranking"]:
        print(
            f"  {item['rank']}. {item['ammeter_name']} - "
            f"Success rate: {format_metric(item['success_rate'], '%', 2)}, "
            f"Std Dev: {format_metric(item['standard_deviation'])}, "
            f"Coefficient of variation: "
            f"{format_metric(item['coefficient_of_variation'])}"
        )

    most_reliable = reliability_assessment["most_reliable_ammeter"]

    if most_reliable:
        print(
            f"\nMost reliable ammeter based on this run: "
            f"{most_reliable['ammeter_name']}"
        )


if __name__ == "__main__":
    print("Loading configuration...")
    config = load_config(CONFIG_PATH)

    print("Starting ammeter emulators...")
    start_ammeter_emulators(config)

    startup_delay = config["testing"]["startup_delay_seconds"]

    # Give the socket servers enough time to start listening.
    time.sleep(startup_delay)

    print("Starting ammeter test framework...")
    framework = AmmeterTestFramework(CONFIG_PATH)

    results = framework.run_all_tests()

    print_results_summary(results)

    reliability_assessment = ReliabilityAssessor.assess(results)
    print_reliability_summary(reliability_assessment)

    output_dir = config["result_management"]["output_dir"]
    report_writer = ReportWriter(output_dir)

    run_dir = report_writer.save_results(results, config, reliability_assessment)

    visualizer = ResultVisualizer(run_dir)
    visualizer.create_all_charts(results)

    print(f"\nResults saved to: {run_dir}")
    print(f"Charts saved to: {run_dir / 'plots'}")

    print("\nFinished ammeter test execution.")