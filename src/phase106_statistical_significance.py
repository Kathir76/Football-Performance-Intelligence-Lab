
from pathlib import Path

import numpy as np
import pandas as pd

from custom_models import RandomForest
from scipy.stats import binomtest


# =====================================================
# PHASE 10.6 - STATISTICAL SIGNIFICANCE AND COMPARISON
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
DOCS_DIR = BASE_DIR / "docs"

INPUT_FILE = DATA_DIR / "multiseason_match_features.csv"

FINAL_TEST_START = pd.Timestamp("2017-12-23")


# =====================================================
# 1. CONFIGURATION
# =====================================================

FEATURES = [
    "Away_Average_Points",
    "Away_Average_Goals_Scored",
    "Away_Average_Goals_Conceded",
    "Away_Wins",
    "Away_Draws",
    "Away_Losses",
    "Form_Points_Difference",
    "Goals_Scored_Difference",
    "Goals_Conceded_Difference",
    "Win_Difference",
    "Draw_Difference",
    "Loss_Difference",
]

LABELS = {
    "Home Win": 0,
    "Draw": 1,
    "Away Win": 2,
}

SEEDS = [42, 43, 44]

N_BOOTSTRAP = 2000
N_PERMUTATIONS = 5000

RANDOM_SEED = 106

BASELINE = {
    "name": "Reference_150_5_5",
    "trees": 150,
    "depth": 5,
    "leaf": 5,
}

CONFIGURATIONS = [
    BASELINE,
    {"name": "Trees_50", "trees": 50, "depth": 5, "leaf": 5},
    {"name": "Trees_100", "trees": 100, "depth": 5, "leaf": 5},
    {"name": "Trees_250", "trees": 250, "depth": 5, "leaf": 5},
    {"name": "Trees_400", "trees": 400, "depth": 5, "leaf": 5},
    {"name": "Depth_3", "trees": 150, "depth": 3, "leaf": 5},
    {"name": "Depth_4", "trees": 150, "depth": 4, "leaf": 5},
    {"name": "Depth_7", "trees": 150, "depth": 7, "leaf": 5},
    {"name": "Depth_9", "trees": 150, "depth": 9, "leaf": 5},
    {"name": "Leaf_2", "trees": 150, "depth": 5, "leaf": 2},
    {"name": "Leaf_10", "trees": 150, "depth": 5, "leaf": 10},
    {"name": "Leaf_15", "trees": 150, "depth": 5, "leaf": 15},
]


# =====================================================
# 2. LOAD AND VALIDATE DATA
# =====================================================

def load_data():

    print("\n========== LOADING DATA ==========")

    df = pd.read_csv(INPUT_FILE)

    required = FEATURES + [
        "Result",
        "Match_ID",
        "Match_Date",
    ]

    missing = [
        column for column in required
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    df = df.dropna(subset=required).copy()

    df["Match_Date"] = pd.to_datetime(
        df["Match_Date"],
        errors="raise",
    )

    df = df[df["Result"].isin(LABELS)].copy()

    df = df.sort_values(
        ["Match_Date", "Match_ID"]
    ).reset_index(drop=True)

    if df["Match_ID"].duplicated().any():
        raise ValueError("Duplicate Match_ID detected.")

    development = df[
        df["Match_Date"] < FINAL_TEST_START
    ].copy()

    excluded = df[
        df["Match_Date"] >= FINAL_TEST_START
    ].copy()

    print("Total matches:", len(df))
    print("Development matches:", len(development))
    print("Excluded period:", len(excluded))

    if len(development) != 745:
        raise ValueError(
            "Expected 745 development matches. "
            "Check the dataset before continuing."
        )

    if len(excluded) != 122:
        raise ValueError(
            "Expected 122 excluded matches. "
            "Check the date boundary."
        )

    print("Data validation completed successfully.")

    return development


# =====================================================
# 3. CHRONOLOGICAL FOLDS
# =====================================================

def create_folds(df):

    fold_ranges = [
        (266, 390),
        (390, 624),
        (624, 745),
    ]

    output = []

    for fold_number, (train_end, val_end) in enumerate(
        fold_ranges, start=1
    ):

        train = df.iloc[:train_end].copy()

        validation = df.iloc[
            train_end:val_end
        ].copy()

        if (
            train["Match_Date"].max()
            >= validation["Match_Date"].min()
        ):
            raise ValueError(
                f"Temporal leakage in fold {fold_number}"
            )

        output.append(
            (fold_number, train, validation)
        )

        print(
            f"Fold {fold_number}: "
            f"Train={len(train)}, "
            f"Validation={len(validation)}"
        )

    return output


# =====================================================
# 4. NUMPY METRICS
# =====================================================

def accuracy_score(y_true, y_pred):

    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    if len(y_true) == 0:
        return 0.0

    return float(np.mean(y_true == y_pred))


def balanced_accuracy_score(y_true, y_pred):

    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    recalls = []

    for class_id in np.unique(y_true):

        actual_class = y_true == class_id

        recall = np.mean(
            y_pred[actual_class] == class_id
        )

        recalls.append(recall)

    if not recalls:
        return 0.0

    return float(np.mean(recalls))


def f1_score(
    y_true,
    y_pred,
    labels=None,
    average="macro",
    zero_division=0,
):

    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    if labels is None:
        labels = np.unique(y_true)

    f1_values = []

    for class_id in labels:

        true_positive = np.sum(
            (y_true == class_id)
            & (y_pred == class_id)
        )

        false_positive = np.sum(
            (y_true != class_id)
            & (y_pred == class_id)
        )

        false_negative = np.sum(
            (y_true == class_id)
            & (y_pred != class_id)
        )

        denominator = (
            2 * true_positive
            + false_positive
            + false_negative
        )

        if denominator == 0:
            score = float(zero_division)
        else:
            score = (
                2 * true_positive / denominator
            )

        f1_values.append(score)

    if average == "macro":

        return (
            float(np.mean(f1_values))
            if f1_values else 0.0
        )

    raise ValueError(
        "Only average='macro' is supported."
    )


def calculate_metrics(y_true, y_pred):

    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    return {
        "Accuracy": accuracy_score(
            y_true, y_pred
        ),

        "Balanced_Accuracy": balanced_accuracy_score(
            y_true, y_pred
        ),

        "Macro_F1": f1_score(
            y_true,
            y_pred,
            labels=[0, 1, 2],
            average="macro",
            zero_division=0,
        ),

        "Draw_Recall": (
            np.sum(
                (y_true == 1) & (y_pred == 1)
            )
            / max(np.sum(y_true == 1), 1)
        ),
    }


# =====================================================
# 5. TRAIN AND GENERATE MATCH-LEVEL PREDICTIONS
# =====================================================

def generate_predictions(folds):

    print("\n========== MODEL TRAINING ==========")

    prediction_records = []

    total_runs = (
        len(CONFIGURATIONS)
        * len(folds)
        * len(SEEDS)
    )

    run_number = 0

    for config in CONFIGURATIONS:

        for fold_number, train, validation in folds:

            X_train = train[FEATURES].to_numpy(
                dtype=float
            )

            y_train = train["Result"].map(
                LABELS
            ).to_numpy(dtype=int)

            X_val = validation[FEATURES].to_numpy(
                dtype=float
            )

            y_val = validation["Result"].map(
                LABELS
            ).to_numpy(dtype=int)

            for seed in SEEDS:

                run_number += 1

                model = RandomForest(
                    n_trees=config["trees"],
                    max_depth=config["depth"],
                    min_samples_leaf=config["leaf"],
                    random_state=seed,
                )

                model.fit(X_train, y_train)

                probabilities = model.predict_proba(
                    X_val
                )

                predictions = np.argmax(
                    probabilities,
                    axis=1,
                )

                for index in range(len(validation)):

                    row = validation.iloc[index]

                    prediction_records.append({
                        "Configuration": config["name"],
                        "Fold": fold_number,
                        "Random_Seed": seed,
                        "Match_ID": row["Match_ID"],
                        "Match_Date": row["Match_Date"],
                        "Actual": y_val[index],
                        "Predicted": predictions[index],
                        "P_Home": probabilities[index, 0],
                        "P_Draw": probabilities[index, 1],
                        "P_Away": probabilities[index, 2],
                    })

                print(
                    f"{run_number}/{total_runs} | "
                    f"{config['name']} | "
                    f"Fold {fold_number} | "
                    f"Seed {seed} completed"
                )

    return pd.DataFrame(prediction_records)


# =====================================================
# 6. AVERAGE SEED PROBABILITIES PER MATCH
# =====================================================

def aggregate_predictions(predictions):

    grouped = predictions.groupby(
        ["Configuration", "Fold", "Match_ID"],
        as_index=False,
    ).agg({
        "Match_Date": "first",
        "Actual": "first",
        "P_Home": "mean",
        "P_Draw": "mean",
        "P_Away": "mean",
    })

    grouped["Predicted"] = np.argmax(
        grouped[
            ["P_Home", "P_Draw", "P_Away"]
        ].to_numpy(),
        axis=1,
    )

    return grouped


# =====================================================
# 7. MODEL COMPARISON
# =====================================================

def compare_models(aggregated):

    records = []

    for name, group in aggregated.groupby(
        "Configuration"
    ):

        metrics = calculate_metrics(
            group["Actual"].to_numpy(),
            group["Predicted"].to_numpy(),
        )

        records.append({
            "Configuration": name,
            "Matches": len(group),
            **metrics,
        })

    return pd.DataFrame(records)


# =====================================================
# 8. PAIRED BOOTSTRAP CONFIDENCE INTERVAL
# =====================================================

def bootstrap_comparison(
    baseline,
    candidate,
    rng,
):

    baseline = baseline.sort_values(
        ["Fold", "Match_ID"]
    ).reset_index(drop=True)

    candidate = candidate.sort_values(
        ["Fold", "Match_ID"]
    ).reset_index(drop=True)

    if not np.array_equal(
        baseline["Match_ID"].to_numpy(),
        candidate["Match_ID"].to_numpy(),
    ):
        raise ValueError(
            "Predictions are not paired on identical matches."
        )

    y = baseline["Actual"].to_numpy()

    base_pred = baseline["Predicted"].to_numpy()

    candidate_pred = candidate["Predicted"].to_numpy()

    differences = []

    fold_indices = [
        np.where(
            baseline["Fold"].to_numpy() == fold
        )[0]
        for fold in sorted(
            baseline["Fold"].unique()
        )
    ]

    for _ in range(N_BOOTSTRAP):

        sampled_indices = np.concatenate([
            rng.choice(
                indices,
                size=len(indices),
                replace=True,
            )
            for indices in fold_indices
        ])

        base_score = f1_score(
            y[sampled_indices],
            base_pred[sampled_indices],
            labels=[0, 1, 2],
            average="macro",
            zero_division=0,
        )

        candidate_score = f1_score(
            y[sampled_indices],
            candidate_pred[sampled_indices],
            labels=[0, 1, 2],
            average="macro",
            zero_division=0,
        )

        differences.append(
            candidate_score - base_score
        )

    observed_difference = (
        f1_score(
            y,
            candidate_pred,
            labels=[0, 1, 2],
            average="macro",
            zero_division=0,
        )
        -
        f1_score(
            y,
            base_pred,
            labels=[0, 1, 2],
            average="macro",
            zero_division=0,
        )
    )

    lower, upper = np.percentile(
        differences,
        [2.5, 97.5],
    )

    return {
        "Observed_Macro_F1_Difference": observed_difference,
        "Bootstrap_CI_Lower": lower,
        "Bootstrap_CI_Upper": upper,
        "Bootstrap_Mean_Difference": np.mean(
            differences
        ),
    }


# =====================================================
# 9. PAIRED PERMUTATION TEST
# =====================================================

def permutation_test(
    baseline,
    candidate,
    rng,
):

    y = baseline["Actual"].to_numpy()

    base_pred = baseline["Predicted"].to_numpy()

    candidate_pred = candidate["Predicted"].to_numpy()

    observed = abs(
        f1_score(
            y,
            candidate_pred,
            labels=[0, 1, 2],
            average="macro",
            zero_division=0,
        )
        -
        f1_score(
            y,
            base_pred,
            labels=[0, 1, 2],
            average="macro",
            zero_division=0,
        )
    )

    extreme = 0

    for _ in range(N_PERMUTATIONS):

        swap = rng.random(len(y)) < 0.5

        perm_base = np.where(
            swap,
            candidate_pred,
            base_pred,
        )

        perm_candidate = np.where(
            swap,
            base_pred,
            candidate_pred,
        )

        difference = abs(
            f1_score(
                y,
                perm_candidate,
                labels=[0, 1, 2],
                average="macro",
                zero_division=0,
            )
            -
            f1_score(
                y,
                perm_base,
                labels=[0, 1, 2],
                average="macro",
                zero_division=0,
            )
        )

        if difference >= observed:
            extreme += 1

    p_value = (
        extreme + 1
    ) / (
        N_PERMUTATIONS + 1
    )

    return p_value


# =====================================================
# 10. MCNEMAR EXACT TEST
# =====================================================

def mcnemar_test(baseline, candidate):

    y = baseline["Actual"].to_numpy()

    base_correct = (
        baseline["Predicted"].to_numpy() == y
    )

    candidate_correct = (
        candidate["Predicted"].to_numpy() == y
    )

    base_only = int(
        np.sum(base_correct & ~candidate_correct)
    )

    candidate_only = int(
        np.sum(~base_correct & candidate_correct)
    )

    discordant = base_only + candidate_only

    if discordant == 0:

        p_value = 1.0

    else:

        p_value = binomtest(
            candidate_only,
            discordant,
            p=0.5,
            alternative="two-sided",
        ).pvalue

    return {
        "Baseline_Only_Correct": base_only,
        "Candidate_Only_Correct": candidate_only,
        "Discordant_Pairs": discordant,
        "McNemar_P_Value": p_value,
    }


# =====================================================
# 11. HOLM MULTIPLE-COMPARISON CORRECTION
# =====================================================

def holm_correction(p_values):

    p_values = np.asarray(
        p_values,
        dtype=float,
    )

    count = len(p_values)

    order = np.argsort(p_values)

    adjusted = np.empty(count)

    running_max = 0.0

    for rank, index in enumerate(order):

        value = (
            count - rank
        ) * p_values[index]

        running_max = max(
            running_max,
            value,
        )

        adjusted[index] = min(
            running_max,
            1.0,
        )

    return adjusted


# =====================================================
# 12. CLASS-WISE COMPARISON
# =====================================================

def classwise_comparison(aggregated):

    records = []

    for config in CONFIGURATIONS:

        candidate = aggregated[
            aggregated["Configuration"] == config["name"]
        ].sort_values(
            ["Fold", "Match_ID"]
        )

        y = candidate["Actual"].to_numpy()

        pred = candidate["Predicted"].to_numpy()

        for class_id, class_name in enumerate(
            ["Home Win", "Draw", "Away Win"]
        ):

            actual_class = y == class_id

            true_positive = np.sum(
                (y == class_id) & (pred == class_id)
            )

            recall = (
                true_positive
                / max(np.sum(actual_class), 1)
            )

            records.append({
                "Configuration": config["name"],
                "Class": class_name,
                "Recall": recall,
            })

    return pd.DataFrame(records)


# =====================================================
# 13. RUN STATISTICAL COMPARISONS
# =====================================================

def statistical_comparisons(aggregated):

    print("\n========== STATISTICAL TESTS ==========")

    rng = np.random.default_rng(RANDOM_SEED)

    baseline = aggregated[
        aggregated["Configuration"] == BASELINE["name"]
    ].sort_values(
        ["Fold", "Match_ID"]
    ).reset_index(drop=True)

    records = []

    for config in CONFIGURATIONS:

        if config["name"] == BASELINE["name"]:
            continue

        candidate = aggregated[
            aggregated["Configuration"] == config["name"]
        ].sort_values(
            ["Fold", "Match_ID"]
        ).reset_index(drop=True)

        bootstrap = bootstrap_comparison(
            baseline,
            candidate,
            rng,
        )

        permutation_p = permutation_test(
            baseline,
            candidate,
            rng,
        )

        mcnemar = mcnemar_test(
            baseline,
            candidate,
        )

        records.append({
            "Configuration": config["name"],
            **bootstrap,
            "Permutation_P_Value": permutation_p,
            **mcnemar,
        })

        print(
            config["name"],
            "| Difference:",
            round(
                bootstrap["Observed_Macro_F1_Difference"],
                4,
            ),
            "| Permutation p:",
            round(permutation_p, 4),
        )

    results = pd.DataFrame(records)

    results["Permutation_Holm_P"] = holm_correction(
        results["Permutation_P_Value"]
    )

    results["McNemar_Holm_P"] = holm_correction(
        results["McNemar_P_Value"]
    )

    results["Permutation_Significant"] = (
        results["Permutation_Holm_P"] < 0.05
    )

    results["McNemar_Significant"] = (
        results["McNemar_Holm_P"] < 0.05
    )

    return results


# =====================================================
# 14. EXPORT RESULTS AND REPORT
# =====================================================

def export_results(
    predictions,
    aggregated,
    comparison,
    statistical,
    classwise,
):

    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    DOCS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    predictions.to_csv(
        DATA_DIR / "phase106_match_predictions.csv",
        index=False,
    )

    comparison.to_csv(
        DATA_DIR / "phase106_model_comparison.csv",
        index=False,
    )

    statistical.to_csv(
        DATA_DIR / "phase106_significance_tests.csv",
        index=False,
    )

    bootstrap_results = statistical[
        [
            "Configuration",
            "Observed_Macro_F1_Difference",
            "Bootstrap_CI_Lower",
            "Bootstrap_CI_Upper",
            "Bootstrap_Mean_Difference",
        ]
    ].copy()

    bootstrap_results.to_csv(
        DATA_DIR / "phase106_bootstrap_results.csv",
        index=False,
    )

    classwise.to_csv(
        DATA_DIR / "phase106_classwise_comparison.csv",
        index=False,
    )

    print("\n========== MODEL COMPARISON ==========")
    print(comparison.to_string(index=False))

    print("\n========== SIGNIFICANCE RESULTS ==========")
    print(statistical.to_string(index=False))

    print("\n========== CLASS-WISE RESULTS ==========")
    print(classwise.to_string(index=False))

    report = [
        "# Phase 10.6 - Statistical Significance and Model Comparison",
        "",
        "## Experimental protocol",
        "",
        "- Development matches: 745",
        "- Chronological validation folds: 3",
        "- Random seeds: 42, 43, 44",
        "- Model configurations: 12",
        "- Previously examined 122-match period excluded.",
        "- Predictions averaged across seeds for each match.",
        "- Reference configuration: 150 trees, depth 5, leaf 5.",
        "- Bootstrap iterations: 2000",
        "- Permutation iterations: 5000",
        "",
        "## Model comparison",
        "",
        comparison.to_string(index=False),
        "",
        "## Statistical tests",
        "",
        statistical.to_string(index=False),
        "",
        "## Bootstrap confidence intervals",
        "",
        bootstrap_results.to_string(index=False),
        "",
        "## Class-wise recall",
        "",
        classwise.to_string(index=False),
        "",
        "## Interpretation limitations",
        "",
        "- Bootstrap intervals are conditional on these validation folds.",
        "- Permutation and McNemar tests use paired predictions.",
        "- The three temporal folds are not three independent populations.",
        "- Statistical significance does not establish practical importance.",
        "- Paired permutation results should be interpreted cautiously.",
        "- Results do not establish generalization to unseen leagues.",
        "- The previously examined 122-match period was not used.",
    ]

    report_path = (
        DOCS_DIR /
        "phase106_statistical_significance_report.md"
    )

    report_path.write_text(
        "\n".join(report),
        encoding="utf-8",
    )

    print("\nReport saved:", report_path)

    print(
        "Bootstrap CSV saved:",
        DATA_DIR / "phase106_bootstrap_results.csv"
    )


# =====================================================
# 15. MAIN
# =====================================================

def main():

    print("\n==============================================")
    print("PHASE 10.6 - STATISTICAL SIGNIFICANCE")
    print("==============================================")

    df = load_data()

    folds = create_folds(df)

    predictions = generate_predictions(folds)

    aggregated = aggregate_predictions(
        predictions
    )

    comparison = compare_models(
        aggregated
    )

    statistical = statistical_comparisons(
        aggregated
    )

    classwise = classwise_comparison(
        aggregated
    )

    export_results(
        predictions,
        aggregated,
        comparison,
        statistical,
        classwise,
    )

    print("\n==============================================")
    print("PHASE 10.6 COMPLETED SUCCESSFULLY")
    print("==============================================")

    baseline_results = aggregated[
        aggregated["Configuration"] == BASELINE["name"]
    ]

    print(
        "Unique validation matches:",
        len(baseline_results)
    )

    print(
        "Model configurations:",
        len(CONFIGURATIONS)
    )

    print(
        "Total model training runs:",
        len(CONFIGURATIONS) * len(folds) * len(SEEDS)
    )

    print("Random seeds:", len(SEEDS))
    print("Bootstrap iterations:", N_BOOTSTRAP)
    print("Permutation iterations:", N_PERMUTATIONS)


if __name__ == "__main__":
    main()
