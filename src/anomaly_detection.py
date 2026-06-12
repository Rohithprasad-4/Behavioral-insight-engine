import pandas as pd


METRICS = [
    "steps",
    "sleep_hours",
    "screen_time_hours",
    "deep_work_hours",
    "exercise_minutes"
]


def detect_anomalies(df):

    anomalies = []

    for user_id, user_df in df.groupby("user_id"):

        for metric in METRICS:

            mean = user_df[metric].mean()
            std = user_df[metric].std()

            if std == 0:
                continue

            for _, row in user_df.iterrows():

                z_score = (row[metric] - mean) / std

                if abs(z_score) > 2:

                    anomalies.append({
                        "user_id": user_id,
                        "date": row["date"],
                        "metric": metric,
                        "value": row[metric],
                        "mean": round(mean, 2),
                        "z_score": round(z_score, 2)
                    })

    return anomalies