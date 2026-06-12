from insight_generator import generate_insights


def test_insight_structure():

    patterns = [
        {
            "user_id": "U1",
            "metric": "steps",
            "baseline": 100,
            "current": 130,
            "change_pct": 30,
            "direction": "increase"
        }
    ]

    insights = generate_insights(patterns)

    assert len(insights) == 1

    insight = insights[0]

    assert "insight" in insight
    assert "confidence" in insight
    assert "evidence" in insight