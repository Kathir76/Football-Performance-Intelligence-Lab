# Phase 10.7.2 – Final Model Architecture and Methodology

## 1\. Introduction

The Football Performance Intelligence Lab uses a custom NumPy-based, class-balanced Random Forest classifier to predict football match outcomes.

The classification system predicts three possible outcomes:

* Home Win
* Draw
* Away Win

The architecture combines historical match features, balanced bootstrap sampling, randomized decision trees, Gini impurity-based splitting and probability aggregation.

## 2\. Selected Input Features

The final model uses 12 selected features:

|No.|Feature|
|-|-|
|1|Away\_Average\_Points|
|2|Away\_Average\_Goals\_Scored|
|3|Away\_Average\_Goals\_Conceded|
|4|Away\_Wins|
|5|Away\_Draws|
|6|Away\_Losses|
|7|Form\_Points\_Difference|
|8|Goals\_Scored\_Difference|
|9|Goals\_Conceded\_Difference|
|10|Win\_Difference|
|11|Draw\_Difference|
|12|Loss\_Difference|

The features represent away-team historical performance and differences between home and away team statistics.

## 3\. Outcome Encoding

The classification labels are encoded as follows:

|Numeric label|Outcome|
|-|-|
|0|Home Win|
|1|Draw|
|2|Away Win|

## 4\. Model Architecture

The proposed model consists of:

1. Historical match feature input.
2. Class-balanced bootstrap sampling.
3. Randomized decision-tree construction.
4. Gini impurity-based split selection.
5. Terminal-node class probability estimation.
6. Probability aggregation across decision trees.
7. Final match outcome classification.

## 5\. Decision Tree Construction

Each decision tree is built recursively.

The maximum tree depth is five, and each child node must contain at least five samples to qualify as a valid split.

### 5.1 Gini Impurity

Gini impurity measures the mixing of outcome classes:

Gini = 1 − Σ(pᵢ²)

where pᵢ represents the proportion of samples belonging to class i.

### 5.2 Random Feature Selection

At every split, the algorithm randomly selects approximately the square root of the total number of features.

This introduces variation between trees.

### 5.3 Threshold Selection

Candidate thresholds are generated using adjacent unique feature values.

For features with more than 11 unique values, the implementation evaluates a maximum of 10 candidate thresholds.

### 5.4 Split Selection

The algorithm calculates the weighted impurity of the two child nodes.

The split producing the greatest positive reduction in Gini impurity is selected.

## 6\. Class-Balanced Bootstrap Sampling

The custom Random Forest applies class-balanced bootstrap sampling independently for each decision tree.



The procedure is:



1\. Identify the number of training observations belonging to each outcome class: Home Win, Draw and Away Win.

2\. Determine the smallest class size in the current training dataset.

3\. Randomly sample that many observations with replacement from each class.

4\. Combine the sampled observations from all three classes into one bootstrap training dataset.

5\. Shuffle the combined dataset before training the decision tree.

6\. Repeat the procedure independently for each tree in the forest.



Consequently, each tree receives a bootstrap dataset containing equal numbers of observations from all three outcome classes.



The number of observations per class is determined by the smallest class in the corresponding training fold. Therefore, the total bootstrap sample size can vary between training folds.



The forest uses a seeded NumPy random-number generator. Each decision tree receives a seed derived from the forest random seed and its tree number.



This procedure reduces class imbalance within individual tree training datasets. However, it does not guarantee calibrated real-world class probabilities, and balancing may discard information from the larger classes during each bootstrap draw.7. Final Model Configuration

|Parameter|Configuration|
|-|-:|
|Algorithm|Custom Balanced Random Forest|
|Number of trees|150|
|Maximum depth|5|
|Minimum leaf samples|5|
|Random state|42|
|Input features|12|
|Output classes|3|
|Split criterion|Gini impurity|
|Feature selection|Square-root rule|
|Bootstrap sampling|With replacement|

## 8\. Probability Aggregation

Each tree produces a probability distribution across the three outcome classes.

The Random Forest averages the probabilities produced by all trees:

P(c | x) = (1/T) Σ Pₜ(c | x)

where T is the number of trees and Pₜ(c | x) is the probability assigned to class c by tree t.

The final predicted class is selected using the maximum averaged probability.

These values are model scores derived from terminal-node class proportions and should not automatically be interpreted as calibrated real-world probabilities.

## 9\. Implementation Technology

The implementation uses:

* Python
* NumPy
* Custom DecisionTree class
* Custom RandomForest class

The model is implemented independently rather than using scikit-learn's RandomForestClassifier.

## 10\. Validation and Experimental Design

The final model comparison uses:

* 745 development matches.
* Three chronological validation folds.
* Three random seeds: 42, 43 and 44.
* Twelve model configurations.
* 108 total training runs.
* 2,000 paired bootstrap iterations.
* 5,000 paired permutation iterations.
* Holm multiple-comparison correction.

Predictions from the three random seeds are averaged at match level before the Phase 10.6 model comparison.

The previously examined 122-match period beginning 23 December 2017 was excluded from this validation experiment.

## 11\. Research Limitations

The model's probability estimates are based on balanced bootstrap samples and terminal-node class proportions. Calibration must therefore be evaluated separately.

The implementation does not currently include out-of-bag evaluation.

The selected model has not been established as statistically superior to all alternative configurations.

The three chronological validation folds represent different time periods and should not be treated as independent populations.

Generalization to other football leagues has not been established.

## 12\. Conclusion

The final reference architecture is a custom class-balanced Random Forest using 12 historical match features, 150 decision trees, maximum depth five and minimum leaf size five.

The architecture provides a reproducible framework for three-class football outcome prediction. Its evaluation considers temporal generalization, class-wise performance, uncertainty, robustness and statistical comparisons.

