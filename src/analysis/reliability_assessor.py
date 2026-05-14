from typing import Dict, List


class ReliabilityAssessor:
    """
    Compares ammeter results and ranks them by relative reliability and stability.

    Since the emulator environment does not provide a ground-truth current value,
    this class evaluates relative precision and reliability rather than absolute accuracy.
    """

    @staticmethod
    def assess(results: Dict) -> Dict:
        """
        Builds a reliability assessment based on success rate and statistical stability.

        Args:
            results: Test results returned from AmmeterTestFramework.

        Returns:
            A dictionary containing ranking and explanatory notes.
        """
        assessment_items: List[Dict] = []

        for ammeter_type, result in results.items():
            analysis = result["analysis"]

            success_rate = analysis["success_rate"]
            coefficient_of_variation = analysis["coefficient_of_variation"]
            standard_deviation = analysis["standard_deviation"]

            if coefficient_of_variation is None:
                stability_score = float("inf")
            else:
                stability_score = coefficient_of_variation

            assessment_items.append({
                "ammeter_type": ammeter_type,
                "ammeter_name": result["ammeter_name"],
                "success_rate": success_rate,
                "standard_deviation": standard_deviation,
                "coefficient_of_variation": coefficient_of_variation,
                "stability_score": stability_score
            })

        ranked_items = sorted(
            assessment_items,
            key=lambda item: (
                -item["success_rate"],
                item["stability_score"]
            )
        )

        for index, item in enumerate(ranked_items, start=1):
            item["rank"] = index

        most_reliable = ranked_items[0] if ranked_items else None

        return {
            "methodology": (
                "Reliability is ranked by highest success rate first, "
                "then by lowest coefficient of variation. "
                "Lower coefficient of variation indicates more stable measurements "
                "relative to the mean current."
            ),
            "limitation": (
                "No ground-truth reference current is provided by the emulator environment, "
                "therefore this assessment measures relative precision and consistency "
                "rather than absolute accuracy."
            ),
            "most_reliable_ammeter": most_reliable,
            "ranking": ranked_items
        }