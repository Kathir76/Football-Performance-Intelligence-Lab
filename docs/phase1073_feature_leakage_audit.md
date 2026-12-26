# Phase 10.7.3 – Feature Engineering and Data Leakage Audit

## 1\. Objective

This phase examines the multi-season feature-generation process used by the Football Performance Intelligence Lab.

The objective is to assess whether historical team performance features are generated using information available before the corresponding match date.

The audit focuses on chronological ordering, previous-match history, the rolling history window, same-date fixture handling, and the timing of team-history updates.

## 2\. Historical Feature Generation

The feature engineering implementation uses:

* Previous five matches.
* Maximum historical window of 180 days.
* Chronological match processing.
* Separate home-team and away-team performance histories.
* Comparative team performance features.

The system calculates average points, average goals scored, average goals conceded, wins, draws and losses.

## 3\. Chronological Processing

Matches are sorted by Match\_Date and Match\_ID.

The implementation groups fixtures by calendar date.

For each date, the feature-generation process follows these steps:

1. Retrieve existing historical records for the home and away teams.
2. Filter historical matches to the previous 180 days.
3. Select the most recent five qualifying matches.
4. Calculate team performance features.
5. Generate comparative features.
6. Store all features for the current date.
7. Update team history after every fixture on that date has been processed.

This processing order prevents the current date's match outcomes from entering the features of other fixtures on that same date.

## 4\. Historical Window

The implementation uses a maximum history window of 180 days.

The previous five qualifying matches are selected from the available history.

The system therefore combines a match-count-based history window with a calendar-based recency restriction.

When no qualifying historical matches are available, the implementation assigns zero values to the corresponding historical statistics.

## 5\. Leakage Prevention Assessment

The following safeguards were confirmed in the source implementation:

|Audit item|Result|
|-|-|
|Chronological sorting|Implemented|
|Previous five-match history|Implemented|
|180-day history restriction|Implemented|
|Current-date features generated before history updates|Implemented|
|Same-date results excluded from same-date features|Implemented|
|Historical results added after feature generation|Implemented|
|Duplicate Match\_ID removal|Implemented|
|Missing required records removed|Implemented|

These safeguards support the use of historical information rather than current-match outcomes when generating model inputs.

## 6\. Sequential Prediction Assumption

An important evaluation assumption must be documented.

The feature dataset is generated chronologically across the available historical matches. Consequently, later validation fixtures can use results from earlier dates within the validation period.

This is appropriate for sequential match prediction when earlier results are known before later predictions are generated.

It does not establish the validity of predicting an entire season in advance using information that becomes available only during that season.

The model's intended deployment scenario should therefore be defined as sequential prediction.

## 7\. Research Limitations

The source-code audit verifies the feature-generation procedure but does not independently establish that every original source record is correct.

The implementation processes fixtures at calendar-date granularity rather than kickoff-time granularity. Consequently, it excludes all same-date results from same-date features, even when an earlier fixture may have finished before a later fixture began.

This is a conservative approach to avoiding same-date information leakage.

Further verification of source-data provenance, team-name consistency, feature-value correctness and operational prediction timing remains necessary.

## 8\. Conclusion

The inspected feature-generation implementation follows a chronological historical-data processing strategy.

It calculates previous-match statistics using a maximum 180-day history window and the most recent five qualifying matches.

Most importantly, it generates features for every fixture on a date before updating team history with that date's match results.

The implementation therefore provides a strong safeguard against current-match and same-date result leakage at the calendar-date level.

The validation results should be interpreted under a sequential prediction assumption, in which earlier match results become available before subsequent predictions.

## 9\. Numerical Dataset Integrity

The final multi-season feature dataset was inspected using Pandas.

The dataset contains 867 match records and the 12 selected model input features.

The numerical validation produced the following results:

|Validation check|Result|
|-|-:|
|Total match records|867|
|Selected features checked|12|
|Missing feature values|0|
|Infinite feature values|0|
|Duplicate Match\_ID values|0|

All selected model input columns contained complete finite numerical values.

### Feature Distribution

The descriptive statistics showed:

* Mean away average points: 1.342.
* Mean away average goals scored: 1.440.
* Mean away average goals conceded: 1.128.
* Median form-points difference: 0.
* Median goals-scored difference: 0.

The comparative features contain positive and negative values, reflecting differences in historical team performance.

### Interpretation Limitation

When a team has no qualifying historical matches, the feature-generation implementation assigns zero to its historical performance statistics.

Although this avoids missing numerical values, zero can represent either the absence of historical observations or an actual zero-valued statistic.

The generated previous-match count fields can help distinguish these situations during data analysis. However, those count fields are not included in the final 12-feature model.

The integrity checks establish numerical completeness and unique match identifiers. They do not independently verify every source record or establish the absence of every possible data leakage pathway.

\## 10. Independent Data Validation Limitations



The numerical integrity checks confirmed that the 867-row feature dataset contains no missing or infinite values among the selected 12 model inputs and no duplicate Match\_ID values.



These checks establish numerical completeness and identifier uniqueness within the inspected dataset. They do not independently establish:



\- The correctness of every original match result.

\- The completeness of the original source dataset.

\- The consistency of all team names and historical records.

\- The correctness of every generated feature value.

\- The absence of every possible form of data leakage.



The source-code review and numerical checks therefore provide evidence of chronological feature-generation safeguards and dataset integrity, but they should not be interpreted as a complete independent validation of the original source data.



Further validation against authoritative match records and source-data provenance is required before making stronger claims about data correctness.

