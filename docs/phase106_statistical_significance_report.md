# Phase 10.6 - Statistical Significance and Model Comparison

## Experimental protocol

- Development matches: 745
- Chronological validation folds: 3
- Random seeds: 42, 43, 44
- Model configurations: 12
- Previously examined 122-match period excluded.
- Predictions averaged across seeds for each match.
- Reference configuration: 150 trees, depth 5, leaf 5.
- Bootstrap iterations: 2000
- Permutation iterations: 5000

## Model comparison

    Configuration  Matches  Accuracy  Balanced_Accuracy  Macro_F1  Draw_Recall
          Depth_3      479  0.450939           0.458938  0.447068     0.551402
          Depth_4      479  0.461378           0.460172  0.452970     0.467290
          Depth_7      479  0.459290           0.447452  0.442722     0.373832
          Depth_9      479  0.463466           0.453045  0.446629     0.373832
          Leaf_10      479  0.463466           0.458159  0.453670     0.457944
          Leaf_15      479  0.453027           0.450001  0.442705     0.523364
           Leaf_2      479  0.455115           0.448407  0.439990     0.355140
Reference_150_5_5      479  0.463466           0.451118  0.447447     0.383178
        Trees_100      479  0.455115           0.444553  0.439188     0.373832
        Trees_250      479  0.459290           0.448220  0.443631     0.383178
        Trees_400      479  0.453027           0.441178  0.437766     0.383178
         Trees_50      479  0.448852           0.435599  0.429143     0.317757

## Statistical tests

Configuration  Observed_Macro_F1_Difference  Bootstrap_CI_Lower  Bootstrap_CI_Upper  Bootstrap_Mean_Difference  Permutation_P_Value  Baseline_Only_Correct  Candidate_Only_Correct  Discordant_Pairs  McNemar_P_Value  Permutation_Holm_P  McNemar_Holm_P  Permutation_Significant  McNemar_Significant
     Trees_50                     -0.018304           -0.042110            0.004456                  -0.018267             0.107379                     17                      10                27         0.247789                 1.0             1.0                    False                False
    Trees_100                     -0.008259           -0.025502            0.008898                  -0.008408             0.343531                      9                       5                14         0.423950                 1.0             1.0                    False                False
    Trees_250                     -0.003816           -0.021426            0.013951                  -0.003452             0.708658                      9                       7                16         0.803619                 1.0             1.0                    False                False
    Trees_400                     -0.009681           -0.023061            0.002705                  -0.009601             0.180164                      8                       3                11         0.226562                 1.0             1.0                    False                False
      Depth_3                     -0.000379           -0.033989            0.034800                  -0.000395             0.987602                     35                      29                64         0.532309                 1.0             1.0                    False                False
      Depth_4                      0.005522           -0.018120            0.028994                   0.005349             0.647670                     16                      15                31         1.000000                 1.0             1.0                    False                False
      Depth_7                     -0.004725           -0.024799            0.016391                  -0.004566             0.656869                     13                      11                24         0.838820                 1.0             1.0                    False                False
      Depth_9                     -0.000819           -0.021627            0.021433                  -0.000670             0.940812                     12                      12                24         1.000000                 1.0             1.0                    False                False
       Leaf_2                     -0.007457           -0.029992            0.014096                  -0.007499             0.514697                     17                      13                30         0.584665                 1.0             1.0                    False                False
      Leaf_10                      0.006223           -0.022898            0.034415                   0.006166             0.665267                     23                      23                46         1.000000                 1.0             1.0                    False                False
      Leaf_15                     -0.004743           -0.044918            0.033841                  -0.005367             0.817237                     40                      35                75         0.644464                 1.0             1.0                    False                False

## Bootstrap confidence intervals

Configuration  Observed_Macro_F1_Difference  Bootstrap_CI_Lower  Bootstrap_CI_Upper  Bootstrap_Mean_Difference
     Trees_50                     -0.018304           -0.042110            0.004456                  -0.018267
    Trees_100                     -0.008259           -0.025502            0.008898                  -0.008408
    Trees_250                     -0.003816           -0.021426            0.013951                  -0.003452
    Trees_400                     -0.009681           -0.023061            0.002705                  -0.009601
      Depth_3                     -0.000379           -0.033989            0.034800                  -0.000395
      Depth_4                      0.005522           -0.018120            0.028994                   0.005349
      Depth_7                     -0.004725           -0.024799            0.016391                  -0.004566
      Depth_9                     -0.000819           -0.021627            0.021433                  -0.000670
       Leaf_2                     -0.007457           -0.029992            0.014096                  -0.007499
      Leaf_10                      0.006223           -0.022898            0.034415                   0.006166
      Leaf_15                     -0.004743           -0.044918            0.033841                  -0.005367

## Class-wise recall

    Configuration    Class   Recall
Reference_150_5_5 Home Win 0.491304
Reference_150_5_5     Draw 0.383178
Reference_150_5_5 Away Win 0.478873
         Trees_50 Home Win 0.460870
         Trees_50     Draw 0.317757
         Trees_50 Away Win 0.528169
        Trees_100 Home Win 0.473913
        Trees_100     Draw 0.373832
        Trees_100 Away Win 0.485915
        Trees_250 Home Win 0.482609
        Trees_250     Draw 0.383178
        Trees_250 Away Win 0.478873
        Trees_400 Home Win 0.482609
        Trees_400     Draw 0.383178
        Trees_400 Away Win 0.457746
          Depth_3 Home Win 0.452174
          Depth_3     Draw 0.551402
          Depth_3 Away Win 0.373239
          Depth_4 Home Win 0.469565
          Depth_4     Draw 0.467290
          Depth_4 Away Win 0.443662
          Depth_7 Home Win 0.482609
          Depth_7     Draw 0.373832
          Depth_7 Away Win 0.485915
          Depth_9 Home Win 0.478261
          Depth_9     Draw 0.373832
          Depth_9 Away Win 0.507042
           Leaf_2 Home Win 0.447826
           Leaf_2     Draw 0.355140
           Leaf_2 Away Win 0.542254
          Leaf_10 Home Win 0.486957
          Leaf_10     Draw 0.457944
          Leaf_10 Away Win 0.429577
          Leaf_15 Home Win 0.495652
          Leaf_15     Draw 0.523364
          Leaf_15 Away Win 0.330986

## Interpretation limitations

- Bootstrap intervals are conditional on these validation folds.
- Permutation and McNemar tests use paired predictions.
- The three temporal folds are not three independent populations.
- Statistical significance does not establish practical importance.
- Paired permutation results should be interpreted cautiously.
- Results do not establish generalization to unseen leagues.
- The previously examined 122-match period was not used.