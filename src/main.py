import json

from report_generator import generate_report
from ingest import load_data
from validation import DataValidator
from feature_engineering import generate_features
from pattern_detector import detect_patterns
from insight_generator import generate_insights
from anomaly_detection import detect_anomalies


FILE_PATH = r"C:\Users\ROHITH\Desktop\Chronis assignment\Data\Chronis_TaskA_Synthetic_Behavioral_Data_v2-2.csv"


def main():

    df = load_data(FILE_PATH)

    errors = DataValidator.validate(df)

    if errors:
        print("Validation Errors:")
        print(errors)
        return

    features = generate_features(df)

    patterns = detect_patterns(features)

    insights = generate_insights(patterns)

    anomalies = detect_anomalies(df)

    result = {
        "insights": insights,
        "anomalies": anomalies
    }

    with open(
        "output/insights.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            result,
            f,
            indent=4,
            default=str
        )

    report = generate_report(
        insights,
        anomalies
    )

    with open(
        "output/report.md",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(report)

    print(f"Generated {len(insights)} insights")
    print(f"Detected {len(anomalies)} anomalies")
    print("Saved output/insights.json")
    print("Saved output/report.md")


if __name__ == "__main__":
    main()