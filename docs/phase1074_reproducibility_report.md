# Phase 10.7.4 – Reproducibility Review

## 1. Objective
This phase documents the software environment, model configuration,
randomization strategy, and preserved outputs used in the football
match outcome prediction research.

## 2. Software Environment

- Operating system: Windows
- Python: 3.14.7
- NumPy: 2.5.5
- Pandas: 3.1.2
- SciPy: 1.18.1
- Matplotlib: 3.11.2
- Streamlit: 1.68.0

The complete environment snapshot is stored in
requirements_reproducibility.txt.

The snapshot was generated using pip freeze. It records installed
environment packages, including packages not directly required by
the final prediction model.

## 3. Dataset and Evaluation Configuration

- Input dataset: multiseason_match_features.csv
- Total dataset: 867 matches
- Development dataset: 745 matches
- Excluded later-period dataset: 122 matches
- Development cutoff: 2017-12-23
- Temporal validation folds: 3
- Validation fixtures: 479 unique matches

The later-period 122 matches were excluded from Phase 10.6 model
comparison and must not be described as an untouched independent
test set for the entire research project.

## 4. Final Reference Model

- Algorithm: Custom NumPy Balanced Random Forest
- Number of trees: 150
- Maximum depth: 5
- Minimum samples per leaf: 5
- Random state: 42
- Feature count: 12
- Classes: Home Win, Draw, Away Win

## 5. Randomization and Reproducibility

The implementation uses NumPy's default_rng random-number generator.

The forest initializes its random generator using the configured
random state. Bootstrap sampling is performed with replacement.
Each decision tree receives a seed derived from the forest seed
and its tree number.

Feature selection also uses the decision tree's seeded random
generator.

These mechanisms support repeatability under a consistent
software and execution environment. They do not guarantee
bit-for-bit identical results across all software versions,
platforms, or hardware.

## 6. Phase 10.6 Experiment Configuration

- Model configurations: 12
- Temporal folds: 3
- Random seeds: 42, 43, 44
- Total training runs: 108
- Bootstrap iterations: 2,000
- Permutation iterations: 5,000

Predicted probabilities were aggregated across seeds for each
validation match before model comparison.

## 7. Preserved Research Artifacts

The following Phase 10.6 files were confirmed as Git-tracked:

- src/phase106_statistical_significance.py
- data/processed/phase106_match_predictions.csv
- data/processed/phase106_model_comparison.csv
- docs/phase106_statistical_significance_report.md

The following Phase 10.7 reports were confirmed to exist locally:

- docs/phase107_final_model_evidence_report.md
- docs/phase1072_final_model_architecture.md
- docs/phase1073_feature_leakage_audit.md

## 8. Dependency and Implementation Notes

The final model training implementation uses NumPy directly.
Scikit-learn was installed in the environment but was not used
for the final custom Random Forest training implementation.

The environment snapshot is a record of the current environment.
A clean-environment installation and independent rerun have not
yet been performed as part of this review.

## 9. Limitations

1. Fixed random seeds support repeatability but do not establish
   cross-platform bitwise reproducibility.
2. No independent clean-environment rerun has been documented.
3. The complete environment snapshot includes unrelated packages.
4. The evaluation is based on the available historical dataset
   and temporal validation design.
5. Generalization to other leagues and competitions has not
   been established.

## 10. Conclusion

The project has documented its principal model configuration,
randomization strategy, software environment, and core Phase 10.6
research artifacts.

The reproducibility review establishes configuration and artifact
traceability. It does not claim independent execution reproduction
or universal reproducibility across computing environments.

The selected 12-feature Balanced Random Forest remains the
reference model based on the completed research evaluation.
