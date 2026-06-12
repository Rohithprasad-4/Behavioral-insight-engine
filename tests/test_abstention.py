from pattern_detector import detect_patterns
import pandas as pd


def test_small_changes_are_ignored():

    df = pd.DataFrame([
        {
            "user_id": "U1",
            "metric": "steps",
            "baseline": 100,
            "current": 105,
            "change_pct": 5
        }
    ])

    result = detect_patterns(df)

    assert len(result) == 0