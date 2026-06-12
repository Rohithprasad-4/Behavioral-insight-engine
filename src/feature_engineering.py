import pandas as pd


METRICS = [
    "steps",
    "sleep_hours",
    "screen_time_hours",
    "deep_work_hours",
    "exercise_minutes",
]


def generate_features(df: pd.DataFrame):

    feature_rows = []

    for user_id, user_df in df.groupby("user_id"):

        user_df = user_df.sort_values("date")

        first_week = user_df.head(7)
        last_week = user_df.tail(7)

        for metric in METRICS:

            baseline = first_week[metric].mean()
            current = last_week[metric].mean()

            change_pct = (
                ((current - baseline) / baseline) * 100
                if baseline != 0
                else 0
            )

            feature_rows.append(
                {
                    "user_id": user_id,
                    "metric": metric,
                    "baseline": round(baseline, 2),
                    "current": round(current, 2),
                    "change_pct": round(change_pct, 2),
                }
            )

    return pd.DataFrame(feature_rows)