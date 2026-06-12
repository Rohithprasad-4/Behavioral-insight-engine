from pattern_detector import detect_patterns
import pandas as pd


def test_pattern_is_detected():

    df = pd.DataFrame([
        {
            "user_id": "U1",
            "metric": "steps",
            "baseline": 100,
            "current": 130,
            "change_pct": 30
        }
    ])

    result = detect_patterns(df)

    assert len(result) == 1