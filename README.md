# Behavioral Insight Engine

## Overview

Behavioral Insight Engine is an end-to-end behavioral analytics system designed to transform raw behavioral observations into actionable, explainable, and evidence-backed insights.

The system analyzes daily behavioral metrics such as physical activity, sleep, screen time, deep work, and exercise habits to identify meaningful behavioral changes, detect anomalies, and generate human-readable insights with supporting evidence and confidence scores.

Built as part of the Chronis AI/ML Engineering Assessment, the project emphasizes transparency, engineering judgment, and explainability over model complexity.

---

## Key Features

### Pattern Discovery

Detects significant behavioral changes across multiple dimensions:

* Physical activity trends
* Sleep quality and duration changes
* Screen time increases or decreases
* Deep work and productivity shifts
* Exercise habit changes

### Anomaly Detection

Identifies statistically unusual observations using z-score analysis and provides explanations for flagged events.

### Explainable Insight Generation

Every insight includes:

* Insight statement
* Confidence score
* Supporting evidence

Example:

```text
Insight: Physical activity declined over the observation period.

Confidence: 0.70

Evidence: Average daily steps decreased from 8,298.71 to 7,426.00.
```

### Evidence Sufficiency Logic

The system abstains from generating insights when evidence is weak or insufficient, preventing misleading conclusions and reducing false positives.

### Automated Reporting

Generates both:

* Machine-readable JSON outputs
* Human-readable Markdown reports

---

## System Architecture

```text
Behavioral Data
        │
        ▼
Data Validation
        │
        ▼
Feature Engineering
        │
        ▼
Pattern Discovery
        │
        ▼
Confidence Scoring
        │
        ▼
Insight Generation
        │
        ▼
Anomaly Detection
        │
        ▼
JSON + Markdown Reports
```

---

## Project Structure

```text
behavioral-insight-engine/
│
├── Data/
├── output/
│   ├── insights.json
│   └── report.md
│
├── src/
│   ├── ingest.py
│   ├── validation.py
│   ├── feature_engineering.py
│   ├── pattern_detector.py
│   ├── anomaly_detection.py
│   ├── confidence.py
│   ├── insight_generator.py
│   ├── report_generator.py
│   └── main.py
│
├── tests/
│   ├── test_abstention.py
│   ├── test_anomaly_detection.py
│   ├── test_insight_generation.py
│   └── test_pattern_detector.py
│
├── README.md
├── decisions.md
└── requirements.txt
```

---

## Installation

### Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Execution

Run the complete pipeline:

```bash
python src/main.py
```

Example output:

```text
Generated 10 insights
Detected 0 anomalies
Saved output/insights.json
Saved output/report.md
```

---

## Outputs

### insights.json

Structured machine-readable output containing:

* Generated insights
* Confidence scores
* Supporting evidence
* Detected anomalies

### report.md

Human-readable behavioral analysis report suitable for review and interpretation.

---

## Testing

Run the test suite:

```bash
set PYTHONPATH=src
pytest
```

Current test coverage includes:

* Pattern detection
* Insight generation
* Evidence sufficiency (abstention)
* Anomaly detection

---

## Design Principles

This project prioritizes:

* Explainability
* Transparency
* Reliability
* Maintainability
* Engineering Judgment

rather than relying on opaque machine learning models.

Every generated insight can be traced directly back to supporting behavioral evidence.

---

## Future Improvements

Potential enhancements include:

* Personalized behavioral baselines
* Seasonal trend modeling
* Probabilistic confidence estimation
* Multi-metric behavioral correlations
* Explainable machine learning models

---

## Assessment Objectives Addressed

✅ Pattern Discovery

✅ Anomaly Detection

✅ Insight Generation

✅ Confidence Scoring

✅ Evidence Sufficiency

✅ Test Coverage

✅ Explainable Analytics

✅ End-to-End Automation
