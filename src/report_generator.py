def generate_report(insights, anomalies):

    report = "# Behavioral Insight Report\n\n"

    for insight in insights:

        report += f"## User {insight['user_id']}\n\n"

        report += f"Insight: {insight['insight']}\n\n"

        report += (
            f"Confidence: "
            f"{insight['confidence']}\n\n"
        )

        report += (
            f"Evidence: "
            f"{insight['evidence']}\n\n"
        )

        report += "---\n\n"

    report += "# Anomalies\n\n"

    if len(anomalies) == 0:
        report += (
            "No statistically significant "
            "anomalies detected.\n"
        )

    return report