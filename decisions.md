\# Design Decisions



\## Overview



The objective of this project is to analyze behavioral data and generate explainable, evidence-backed insights while maintaining transparency and engineering reliability.



The solution prioritizes interpretability and practical engineering judgment over model complexity.



\---



\## Why a Rule-Based Approach?



A rule-based statistical approach was selected instead of machine learning because the assessment emphasizes explainability and evidence-backed reasoning.



Every generated insight can be traced directly to observable changes in the underlying data.



This makes the system easier to understand, validate, debug, and maintain.



\---



\## Why Not Machine Learning?



The provided dataset contains only 30 days of behavioral observations for 5 users.



Given the limited amount of data, predictive machine learning models would likely introduce unnecessary complexity without providing meaningful improvements.



Additionally, machine learning models often reduce transparency and make it harder to explain why a particular insight was generated.



For this reason, a statistical and rule-based solution was preferred.



\---



\## Feature Engineering Strategy



Behavioral changes are measured by comparing:



\* Baseline behavior (first 7 days)

\* Recent behavior (last 7 days)



For each behavioral metric:



\* Steps

\* Sleep Hours

\* Screen Time

\* Deep Work Hours

\* Exercise Minutes



The system calculates:



\* Baseline average

\* Current average

\* Percentage change



These derived features form the foundation of pattern detection and insight generation.



\---



\## Pattern Detection Logic



The system identifies meaningful behavioral changes using metric-specific thresholds.



Examples include:



\* Steps: 10% change threshold

\* Sleep: 10% change threshold

\* Screen Time: 15% change threshold

\* Deep Work: 15% change threshold

\* Exercise: 15% change threshold



Thresholds are intentionally conservative to reduce false positives.



\---



\## Evidence Sufficiency and Abstention



A key design principle is that the system should not generate insights when evidence is weak.



If a behavioral change does not exceed the required threshold, the system abstains from generating an insight.



Examples:



\* Sleep increase of 0.4% → No insight generated

\* Steps increase of 1.8% → No insight generated



This prevents overclaiming and improves reliability.



\---



\## Confidence Score Methodology



Confidence scores are derived from the magnitude of behavioral change.



Larger changes receive higher confidence scores because stronger behavioral shifts provide stronger evidence.



Confidence scores range from:



\* 0.00 (insufficient evidence)

\* 1.00 (very strong evidence)



The current implementation uses a heuristic approach designed for interpretability.



\---



\## Anomaly Detection



Anomalies are detected using z-score analysis.



For each user and behavioral metric:



1\. Mean is calculated

2\. Standard deviation is calculated

3\. Z-score is computed for each observation



Observations with:



|z-score| > 2



are considered anomalous.



The supplied dataset did not contain statistically significant anomalies under this threshold, and the system correctly abstained from reporting anomalies.



\---



\## Explainability



Every generated insight includes:



1\. Insight statement

2\. Confidence score

3\. Supporting evidence



Example:



Insight: Physical activity declined over the observation period.



Confidence: 0.70



Evidence: Average daily steps decreased from 8,298.71 to 7,426.00.



This ensures that users can understand both the conclusion and the supporting rationale.



\---



\## Assumptions



The implementation assumes:



\* Input data is time ordered

\* Behavioral metrics are numeric

\* Each user has sufficient historical observations

\* Missing values have been validated before analysis



\---



\## Known Limitations



\### Limited Observation Window



The dataset contains only 30 days of observations, limiting long-term trend analysis.



\### No Seasonality Modeling



The system does not account for weekly, monthly, or seasonal behavioral cycles.



\### Heuristic Confidence Scores



Confidence values are based on rule-based heuristics rather than probabilistic modeling.



\### No External Context



Behavioral changes are inferred solely from the supplied dataset.



External factors such as travel, illness, holidays, or life events are not available.



\---



\## Future Improvements



Potential enhancements include:



\* Seasonal trend modeling

\* Personalized behavioral baselines

\* Probabilistic confidence estimation

\* Multi-metric behavioral correlations

\* Explainable machine learning models



These additions could improve accuracy while maintaining transparency.



