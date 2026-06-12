import pandas as pd
from anomaly_detection import detect_anomalies


def test_detects_outlier():

    data = {
        "user_id": ["U1"] * 6,
        "date": pd.date_range("2025-01-01", periods=6),
        "steps": [100, 100, 100, 100, 100, 1000],
        "sleep_hours": [7]*6,
        "screen_time_hours": [5]*6,
        "deep_work_hours": [3]*6,
        "exercise_minutes": [30]*6,
    }

    df = pd.DataFrame(data)

    anomalies = detect_anomalies(df)

    assert len(anomalies) > 0