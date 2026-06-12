from confidence import calculate_confidence


INSIGHT_TEMPLATES = {
    "steps": {
        "increase": "Physical activity increased over the observation period.",
        "decrease": "Physical activity declined over the observation period."
    },

    "sleep_hours": {
        "increase": "Sleep duration improved over the observation period.",
        "decrease": "Sleep duration declined over the observation period."
    },

    "screen_time_hours": {
        "increase": "Screen time increased significantly.",
        "decrease": "Screen time decreased significantly."
    },

    "deep_work_hours": {
        "increase": "Deep work capacity improved significantly.",
        "decrease": "Deep work capacity declined significantly."
    },

    "exercise_minutes": {
        "increase": "Exercise activity increased significantly.",
        "decrease": "Exercise activity declined significantly."
    }
}


def generate_evidence(pattern):

    metric = pattern["metric"]

    baseline = round(pattern["baseline"], 2)
    current = round(pattern["current"], 2)

    metric_labels = {
        "steps": "daily steps",
        "sleep_hours": "sleep hours",
        "screen_time_hours": "screen time hours",
        "deep_work_hours": "deep work hours",
        "exercise_minutes": "exercise minutes"
    }

    label = metric_labels[metric]

    if pattern["direction"] == "increase":
        return (
            f"Average {label} increased "
            f"from {baseline:,} to {current:,}."
        )

    return (
        f"Average {label} decreased "
        f"from {baseline:,} to {current:,}."
    )


def generate_insights(patterns):

    insights = []

    for pattern in patterns:

        confidence = calculate_confidence(
            pattern["change_pct"]
        )

        insight_text = INSIGHT_TEMPLATES[
            pattern["metric"]
        ][
            pattern["direction"]
        ]

        evidence = generate_evidence(pattern)

        insights.append({
            "user_id": pattern["user_id"],
            "insight": insight_text,
            "confidence": confidence,
            "evidence": evidence
        })

    return insights