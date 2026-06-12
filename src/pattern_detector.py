THRESHOLDS = {
    "steps": 10,
    "sleep_hours": 10,
    "screen_time_hours": 15,
    "deep_work_hours": 15,
    "exercise_minutes": 15,
}


def detect_patterns(features_df):
    patterns = []

    for _, row in features_df.iterrows():

        metric = row["metric"]
        change_pct = row["change_pct"]

        threshold = THRESHOLDS.get(metric, 10)

        if abs(change_pct) < threshold:
            continue

        direction = "increase" if change_pct > 0 else "decrease"

        patterns.append({
            "user_id": row["user_id"],
            "metric": metric,
            "baseline": row["baseline"],
            "current": row["current"],
            "change_pct": change_pct,
            "direction": direction
        })

    return patterns