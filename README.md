# Air Quality Event-Driven Classification

Grand Prize Winner – 2024 UOS Statistics Data Analysis Competition


## What This Project Demonstrates

- Error-driven analytical reasoning
- Structural diagnosis beyond average metrics
- Domain-aligned hybrid modeling
  
---

## 1. Problem Definition

This project addresses the classification of air pollution grades (1-3, where 3 indicates poor air quality) using pollutant concentration data collected from monitoring stations in the Seoul and some  Gyeonggi-do metropolitan area.

Although most classification models achieved high overall accuracy (90-99%), the key objective was to ensure stable and reliable classification for high-pollution(Grade3) cases, which are critical for public health monitoring.

---

## 2. Data Description

### Primary Features

Station-level monthly concentration data
- NO<sub>2</sub>, O<sub>3</sub>, CO, SO<sub>2</sub>
- PM<sub>10</sub>, PM<sub>2.5</sub>

### Auxiliary Features (tested)

- Daily population data
- Daily precipitation
- Annual forest fire counts
- Monthly vehicle registration counts
- Monthly bicycle usage data
However, auxiliary variables provided negligible signal improvement due to the grade classification system being inherently defined by pollutant concentration thresholds.

---

## 3. Modeling Approach

The following classification models were evaluated:

- Logistic Regression
- **Decision Tree**
- Random Forest
- AdaBoost
- Gradient Boosting
- XGBoost
Since performance across models was similarly high (many exceeding 90% accuracy, several near 99%), model interpretability was prioritized.

A Decision Tree(DT) model was selected as the primary analytical tool due to:

- Comparable predictive performance
- Clear threshold-based interpretability
- Explicit feature interaction visibility

To address minority class imbalance (Grade3), SMOTE oversampling was applied.

---

## 4. Key Analytical Findings

- Feature importance instability
- multicollinearity between PM<sub>2.5</sub> and PM<sub>10</sub>
- Concentration spikes in 2019 spring
- Singular **2021 March anomaly** → **Yellow Dust event**

### 1) Multicollinearity

Feature importance analysis revealed strong multicollinearity:

- With all features:
  PM<sub>2.5</sub> > O<sub>3</sub> > NO<sub>2</sub> > PM<sub>10</sub>
- WHEN PM<sub>2.5</sub> was removed:
  PM<sub>10</sub> became the most influential feature
This indicated overlapping explanatory power between particulate matter variables.

### 2) Error Pattern Discovery

Despite high overall accuracy, two misclassified Grade3 samples remained in the training data after SMOTE.

Upon sorting the full dataset chronologically:

- Both cases occurred during periods where NO<sub>2</sub> ranked 1st and 3rd highest respectively.
- However, PM<sub>2.5</sub> was relatively lower, causing the model to misclassify. It was because of the feature importance of the PM<sub>2.5</sub> was much higher thatn that of NO<sub>2</sub>.
This suggested that regulatory threshold logic might differ from pure statistical feature dominance.

### 3) Temporal Concentration Analysis

Sequential feature elimination and tree interpretation revealed:
- A concentration of Grade3 cases between January-May 2019 (seasonal pattern hypothesis)
- A sharp reduction after 2020 (COVID-related lockdown hypothesis)
- A singular Grade3 event in March 2021

Chronological error tracing revealed a singular Grade3 anomaly in March 2021. External reports indicated that this period coincided with a large-scale Yellow Dust event from China, marking Korea’s first officially observed Yellow Dust event since 2015.

---

## 5. Structural Insight

The classification target was inherently defined by pollutant concentration thresholds, not latent socioeconomic factors.

Thus:

- Auxiliary variables provided negligible incremental signal for this task.
- Pure ML models struggled when dominant features conflicted with regulatory structure.
- High average accuracy masked structural vulnerability in rare high pollution scenarios.

---

## 6. Model Design: Decision Tree + Rule-Based Correction

Based on the hypothesis that official grade thresholds govern classification logic, a rule-based correction module was implemented using pollutant-specific grade thresholds by AirKorea.

Workflow:

1$)$ Baseline prediction via DT
2$)$ Regulatory threshold check
3$)$ Rule-based correction applied in conflicting cases

This hybrid structure preserved interpretability while addressing event-driven edge cases.

---

## 7. Impact

- Resolved the two remaining Grade3 misclassifications observed after SMOTE through a rule-based correction grounded in thresholds given by AirKorea.
- Achieved complete classification consistency on the evaluated dataset.
- Improved reliability in rare but critifcal high pollution edge cases where dominant feature behavior conflicted with threshold based labeling logic.
- Demonstrated that high average accuracy does not guarantee robustness in structurally constrained classification systems.

This project emphasizes error-driven structural diagnosis over metric optimization, highlighting the importance of investigating rare but impactful misclassification cases.
