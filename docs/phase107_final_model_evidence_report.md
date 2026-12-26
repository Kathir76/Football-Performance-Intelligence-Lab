# Phase 10.7.1 – Final Model Evidence Consolidation

## 1. Introduction

This phase consolidates the experimental evidence generated during Phases 8.6 and 9–10.6 of the Football Performance Intelligence Lab project. The objective is to document the selected feature configuration, reference model parameters, predictive performance, explainability results, robustness findings, uncertainty analysis, and statistical comparisons.

No new model training is performed in this phase. The report summarizes previously generated experimental results.

## 2. Selected Model Configuration

The selected feature configuration is Reduced B, containing 12 features.

The reference model is a Balanced Random Forest classifier with the following configuration:

| Parameter | Value |
|---|---|
| Algorithm | Balanced Random Forest |
| Feature count | 12 |
| Number of trees | 150 |
| Maximum tree depth | 5 |
| Minimum samples per leaf | 5 |
| Random seed | 42 |
| Prediction classes | Home Win, Draw, Away Win |

### 2.1 Selected Features

1. Away_Average_Points
2. Away_Average_Goals_Scored
3. Away_Average_Goals_Conceded
4. Away_Wins
5. Away_Draws
6. Away_Losses
7. Form_Points_Difference
8. Goals_Scored_Difference
9. Goals_Conceded_Difference
10. Win_Difference
11. Draw_Difference
12. Loss_Difference

## 3. Feature Selection Evidence – Phase 8.6

The three feature configurations were evaluated across three temporal folds and three random seeds.

| Model | Features | Accuracy | Balanced Accuracy | Macro F1 |
|---|---:|---:|---:|---:|
| Baseline | 20 | 46.34% | 44.83% | 43.95% |
| Reduced A | 18 | 46.32% | 44.42% | 43.98% |
| Reduced B | 12 | 48.08% | 46.32% | 45.64% |

Reduced B achieved the highest average accuracy, balanced accuracy, and Macro F1 among the three configurations.

It was therefore retained as the selected feature configuration for subsequent experiments.

## 4. Temporal Generalization – Phase 10.2

The temporal evaluation used three chronological validation folds and three random seeds.

- Total model runs: 9
- Validation evaluations: 1,437
- Mean accuracy: 48.08%
- Mean balanced accuracy: 46.32%
- Mean Macro F1: 45.64%
- Mean draw recall: 36.92%

The fold-wise results showed temporal variation. The model should therefore not be considered equally reliable across all historical periods.

The 1,437 prediction records represent repeated evaluations of 479 unique matches, not 1,437 independent fixtures.

## 5. Explainability Analysis – Phase 9

The class-wise performance and feature-importance analysis produced the following results:

| Class | Precision | Recall | F1 Score |
|---|---:|---:|---:|
| Home Win | 0.7400 | 0.5968 | 0.6607 |
| Draw | 0.2778 | 0.4545 | 0.3448 |
| Away Win | 0.6286 | 0.5946 | 0.6111 |

The leading reported feature for Home Win was Away_Average_Points.

Away_Average_Goals_Scored was the leading reported feature for Draw and Away Win.

These findings describe the model's sensitivity to feature perturbations. They do not establish causal relationships between individual features and match outcomes.

## 6. Prediction Error Analysis – Phase 10.3

The prediction error analysis included:

- 479 unique matches.
- Three temporal validation folds.
- Three random seeds.
- 1,437 prediction records.

The aggregated results were:

| Result | Count |
|---|---:|
| Correct predictions | 662 |
| Incorrect predictions | 775 |
| Total predictions | 1,437 |

Overall accuracy across these records was 46.07%.

### 6.1 Seed-Level Accuracy

| Random seed | Accuracy |
|---:|---:|
| 42 | 45.51% |
| 43 | 45.30% |
| 44 | 47.39% |

The results demonstrate variation between random seeds.

## 7. Confidence and Uncertainty – Phase 10.4

The uncertainty analysis reported:

| Metric | Result |
|---|---:|
| Prediction records | 1,437 |
| Accuracy | 46.07% |
| Mean confidence | 49.22% |
| Expected Calibration Error | 0.0398 |
| Multiclass Brier Score | 0.6211 |
| Mean normalized entropy | 0.8979 |
| Mean probability margin | 0.1730 |

The high normalized entropy indicates substantial predictive uncertainty.

The ECE value should not be interpreted alone as proof of well-calibrated probabilities. The Brier score also requires comparison against an appropriate reference baseline.

Confidence-based evaluation showed that higher-confidence predictions were generally more accurate in the examined data, but the relationship was not strictly monotonic.

## 8. Model Robustness – Phase 10.5

### 8.1 Random Seed Sensitivity

Across seven tested seeds, average Macro F1 ranged from 43.86% to 46.59%.

This indicates that model performance depends partly on random initialization and sampling.

### 8.2 Tree Count Sensitivity

| Trees | Mean Macro F1 |
|---:|---:|
| 50 | 44.78% |
| 100 | 45.16% |
| 150 | 45.64% |
| 250 | 45.45% |
| 400 | 45.37% |

The 150-tree configuration achieved the highest mean Macro F1 among the tested tree counts.

### 8.3 Tree Depth Sensitivity

| Depth | Mean Macro F1 |
|---:|---:|
| 3 | 44.62% |
| 4 | 45.30% |
| 5 | 45.64% |
| 7 | 44.69% |
| 9 | 44.93% |

Depth 5 achieved the highest mean Macro F1.

### 8.4 Minimum Leaf Size Sensitivity

| Minimum leaf size | Mean Macro F1 |
|---:|---:|
| 2 | 44.89% |
| 5 | 45.64% |
| 10 | 44.99% |
| 15 | 44.46% |

Minimum leaf size 5 achieved the highest mean Macro F1.

### 8.5 Feature Perturbation

The clean baseline Macro F1 was 45.64%.

Perturbation experiments showed relatively small changes at 1% and 5% noise. The 10% all-feature perturbation produced a higher observed Macro F1, but this exploratory result does not establish that noisy features improve the model.

## 9. Statistical Significance – Phase 10.6

The statistical comparison examined 12 configurations using 479 validation matches.

The reference configuration achieved:

- Accuracy: 46.35%
- Balanced accuracy: 45.11%
- Macro F1: 44.74%
- Draw recall: 38.32%

Leaf 10 achieved the highest Macro F1 among the tested alternatives, at 45.37%.

Its Macro F1 difference from the reference was approximately +0.62 percentage points.

However:

- The bootstrap 95% confidence interval included zero.
- The Holm-adjusted permutation p-value was 1.0.
- The Holm-adjusted McNemar p-value was 1.0.

No tested alternative demonstrated statistically significant superiority over the reference configuration under the reported tests.

The reference model was therefore retained for consistency and reproducibility, rather than because statistical superiority had been established.

## 10. Final Model Selection Decision

The selected reference configuration is:

**12-feature Balanced Random Forest, 150 trees, maximum depth 5, minimum leaf size 5, random seed 42.**

The selection is supported by the feature-reduction experiments and the robustness analysis.

The hyperparameter comparison did not demonstrate statistically significant superiority of an alternative configuration.

## 11. Research Limitations

1. Predictive performance varies across temporal folds.
2. Draw prediction remains challenging.
3. Model results are sensitive to random seeds.
4. Confidence estimates retain substantial uncertainty.
5. The available historical dataset contains limited season coverage and an uneven distribution of matches across seasons.
6. Bootstrap confidence intervals are conditional on the examined validation folds.
7. The three temporal folds should not be treated as three independent populations.
8. Statistical tests do not establish practical importance.
9. The results do not establish generalization to unseen football leagues.
10. The previously examined 122-match period must not be described as an untouched independent test set.

## 12. Conclusion

The experimental analysis selected a 12-feature Balanced Random Forest as the reference model for the Football Performance Intelligence Lab.

Feature reduction improved the reported average performance relative to the 18-feature and 20-feature configurations. Robustness experiments supported the 150-tree, depth-5, minimum-leaf-size-5 reference configuration.

Explainability and error analysis identified substantial differences in class-wise predictive performance, particularly for draw outcomes. Uncertainty and temporal evaluation further demonstrated that predictions should be interpreted cautiously.

Statistical comparisons did not establish significant superiority for alternative hyperparameter configurations.

The final model should therefore be presented as an experimentally selected research baseline with documented strengths and limitations, rather than as a highly accurate or universally generalizable match prediction system.

---

**Report status:** Phase 10.7.1 – Evidence consolidation completed; pending final research validation.

**Evaluation interpretation:** Results from Phases 10.2, 10.3, 10.4, 9 and 10.6 use different evaluation populations or aggregation procedures. Their metrics must not be treated as directly interchangeable.

**Next phase:** Phase 10.7.5 – Final Research Validation.