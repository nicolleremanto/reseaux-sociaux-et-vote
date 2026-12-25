---
title: "Supplement: Trust in social media, populist attitudes and conspiracy beliefs"
author: "[Author names]"
bibliography: references.bib
link-citations: true
---

# S1. Data

The six deposits are cited in the article [@olivas_fr; @olivas_es; @olivas_pl; @olivas_br; @olivas_ar; @olivas_south]. The 2022 raw files hold 3,246 people; 27 were excluded because gender or education was coded 99. In the 2023 files nobody was excluded for missing data on the main variables.

**Items.** Trust: `Q15_111` to `Q15_119` in 2023, `trust1` to `trust9` in 2022. Conspiracy: `Q9_61`, `Q9_62` and `social_views1.3`, `1.4`. The depositors mention three conspiracy items. The neighbouring items concern regional independence and mandatory COVID-19 vaccination, which are policy preferences; we did not use them. Populism: `Q11_68`, `71`, `72`, `74` and `pol_ideas1.1`, `1.4`, `1.5`, `1.7`. Second populism scale: `Q12_92` to `Q12_99` and `pol_ideas2.9` to `2.16`. Tendency to agree: `Q11_75` to `Q11_81` and `pol_ideas1.8` to `1.14`.

The four-item populism scale had been chosen for an earlier descriptive report on the 2023 data, before the questions of this article were asked. It leaves out other anti-elitist items of the same battery. Table S7 therefore includes the second scale.

# S2. Estimation

**Model.** Weighted least squares, HC1 covariance, one model per sample and outcome. Coefficients are multiplied by ten and divided by the outcome's standard deviation in the sample.

**Contrasts between models.** For each coefficient we stored the influence value of every respondent. The variance of a difference is the sum of squared differences of influence values. Resampling people 1,000 times gave standard errors within 5% of the analytic ones for the descriptive and conditional links (ratio 0.96 to 1.04).

**Decomposition.** With the eight other items entered jointly [@gelbach2016], the change in the social media coefficient equals, exactly, the sum over items of (their coefficient) × (their slope on social media trust given covariates). Intervals come from the influence functions.

**Two worlds.** Let *s*, *i*, *y* be trust in social media, mean trust in the eight other objects, and the attitude, all standardised, with correlations r(si), r(sy), r(iy). In world B, *s* acts on *i* only, so the total effect r(sy) must pass through *i*, whose effect on *y* is r(sy)/r(si) ("trust effect needed in B"). The hidden factor supplies the rest of r(iy). We report the correlation it needs with each of *i* and *y* (assumed equal). These are partial correlations, *given* trust in social media; they are not raw correlations. World B needs r(sy)/r(si) to be zero or negative. We call it incompatible only when the 95% bootstrap interval (1,000 draws of people) lies above zero, undecided when the estimate is positive but the interval includes zero, and compatible otherwise. Simulated data with 200,000 people reproduced the adjusted coefficients in both worlds.

**Omitted factor.** The robustness value is the share of residual variance of both trust in social media and the attitude that an omitted factor would have to explain to bring the conditional link to zero (a tool we associate with Cinelli and Hazlett [@cinelli2020]). Benchmarks are the partial R² of left-right position and agreement tendency.

**One-factor benchmark.** For each sample and outcome we fitted a maximum-likelihood factor model to the correlations of the nine trust items and the attitude, after removing covariates, then computed the conditional link that the fitted model implies.

**Power.** We drew 4,000 replications of three samples of 1,080 people around the 2023 estimates, with sampling errors from the influence functions. The protocol stated these figures, but the script was added to the repository only after review, so its date cannot be verified; rerun, it gives the same figures. H1 to H5 use |z| > 2.4, an approximation of Holm's threshold, and ignore the rule on agreement between samples.

| Prediction | Same true link in the three samples (%) | Links differ as much as in 2023 (%) |
| -------------- | -----------: | ----------: |
| H1 | 100 | 95 |
| H2 | 100 | 92 |
| H3 | 91 | 87 |
| H4 | 100 | 97 |
| H5 | 100 | 100 |
| H6 | 74 | 56 |
| H7 | 28 | 43 |

: **Table S0.** Expected power (%) of the seven tests. For H7, the probability that the prediction would be confirmed.

**Synthesis.** Paule-Mandel between-sample variance [@paule1982]; Hartung-Knapp intervals with *k* − 1 degrees of freedom, not allowed to fall below the classical variance [@inthout2014; @rover2015]. The precision-weighted average is reported where the protocol calls for it.

**Factor models.** Maximum likelihood on weighted covariance matrices, written for this project and tested on simulated data. Items have five categories and are treated as continuous. Latent intervals come from 300 bootstrap samples.

**What was read.** `article/references_lues.csv` states, for each reference, whether we read the full text, the abstract, or only the data returned by a search engine. Four entries are in the last group [@gelbach2016; @cinelli2020; @akkerman2014; @thorisdottir2023]; the authors should open them before submission.

# S3. Results by sample

| Sample | Descriptive | Conditional | Joint | Minus mean of the eight | Closest or higher object | Contrast with it |
| -------------- | ------------------------: | -----------------------: | -----------------------: | ----------------------: | ---------------------: | ------------------------------: |
| France | −0.38 [−0.60, −0.15] | +0.53 [0.32, 0.75] | +0.71 [0.49, 0.93] | +1.02 [0.77, 1.27] | Scientists | +0.45 [0.11, 0.80], Holm p = 0.010 |
| Spain 2023 | −0.20 [−0.42, 0.02] | +0.64 [0.42, 0.86] | +0.81 [0.58, 1.04] | +1.02 [0.77, 1.27] | Scientists | +0.20 [−0.17, 0.58], Holm p = 0.292 |
| Poland | −0.22 [−0.44, −0.01] | +0.48 [0.23, 0.74] | +0.42 [0.16, 0.68] | +0.79 [0.49, 1.09] | Traditional media | +0.36 [−0.02, 0.75], Holm p = 0.100 |
| Brazil | −0.36 [−0.54, −0.19] | +0.16 [−0.04, 0.35] | +0.13 [−0.06, 0.33] | +0.41 [0.19, 0.63] | Traditional media | −0.08 [−0.35, 0.19], Holm p = 1.000 |
| Argentina | −0.20 [−0.40, 0.01] | +0.21 [0.00, 0.41] | +0.18 [−0.02, 0.38] | +0.45 [0.22, 0.68] | Scientists | −0.44 [−0.76, −0.13], Holm p = 0.023 |
| Italy | −0.86 [−1.10, −0.63] | +0.19 [−0.01, 0.40] | +0.21 [−0.01, 0.43] | +0.75 [0.49, 1.00] | Traditional media | +0.16 [−0.14, 0.47], Holm p = 0.603 |
| Greece | −0.72 [−0.97, −0.46] | +0.22 [0.03, 0.42] | +0.22 [0.02, 0.42] | +0.79 [0.55, 1.03] | Scientists | +0.30 [0.00, 0.59], Holm p = 0.047 |
| Spain 2022 | −0.52 [−0.76, −0.28] | +0.32 [0.07, 0.57] | +0.36 [0.11, 0.61] | +0.73 [0.44, 1.02] | Scientists | +0.02 [−0.40, 0.45], Holm p = 0.911 |

: **Table S1.** Populist attitudes. "Joint": all nine trust items in one model. The last two columns show the least favourable of the eight contrasts, with its Holm-corrected p-value.

| Sample | Descriptive | Conditional | Joint | Minus mean of the eight | Closest or higher object | Contrast with it |
| -------------- | ------------------------: | -----------------------: | -----------------------: | -----------------------: | ---------------------: | ------------------------------: |
| France | +0.47 [0.26, 0.69] | +1.17 [0.96, 1.39] | +1.15 [0.92, 1.38] | +1.54 [1.28, 1.79] | Political parties | +1.05 [0.67, 1.43], Holm p < 0.001 |
| Spain 2023 | +0.07 [−0.15, 0.29] | +0.55 [0.31, 0.80] | +0.61 [0.36, 0.87] | +0.79 [0.52, 1.06] | Police | +0.52 [0.15, 0.88], Holm p = 0.006 |
| Poland | −0.24 [−0.46, −0.02] | +0.29 [0.04, 0.55] | +0.35 [0.09, 0.61] | +0.45 [0.14, 0.75] | Police | −0.16 [−0.57, 0.25], Holm p = 0.683 |
| Brazil | +0.16 [−0.03, 0.34] | +0.42 [0.21, 0.63] | +0.34 [0.13, 0.55] | +0.55 [0.30, 0.79] | Police | +0.05 [−0.24, 0.34], Holm p = 0.735 |
| Argentina | −0.21 [−0.42, 0.00] | +0.03 [−0.19, 0.25] | −0.03 [−0.26, 0.20] | +0.15 [−0.11, 0.40] | Traditional media | −0.09 [−0.39, 0.21], Holm p = 1.000 |
| Italy | −0.13 [−0.37, 0.11] | +0.78 [0.56, 1.00] | +0.64 [0.41, 0.87] | +1.19 [0.92, 1.46] | Traditional media | +0.61 [0.28, 0.94], Holm p < 0.001 |
| Greece | −0.23 [−0.48, 0.01] | +0.31 [0.06, 0.55] | +0.42 [0.18, 0.66] | +0.65 [0.35, 0.96] | Police | −0.35 [−0.72, 0.03], Holm p = 0.142 |
| Spain 2022 | +0.02 [−0.21, 0.26] | +0.56 [0.31, 0.81] | +0.57 [0.31, 0.83] | +0.90 [0.61, 1.19] | Police | +0.26 [−0.10, 0.63], Holm p = 0.183 |

: **Table S2.** Conspiracy beliefs, same layout.

# S4. Placebo matrix

| Object | France | Spain 2023 | Poland | Brazil | Argentina | Italy | Greece | Spain 2022 | All eight [95% CI] |
| --------------------- | ----------: | ---------: | ----------: | ----------: | -------------: | ---------: | ----------: | ---------: | ------------------------: |
| Social media | +0.53 | +0.64 | +0.48 | +0.16 | +0.21 | +0.19 | +0.22 | +0.32 | +0.34 [0.18, 0.49] |
| Scientists | +0.08 | +0.44 | −0.21 | +0.17 | +0.65 | +0.02 | −0.07 | +0.29 | +0.17 [−0.07, 0.40] |
| Traditional media | −0.16 | −0.31 | +0.12 | +0.24 | +0.16 | +0.03 | −0.44 | −0.26 | −0.07 [−0.28, 0.14] |
| Police | −0.12 | −0.18 | +0.08 | −0.20 | −0.04 | −0.11 | −0.28 | −0.14 | −0.14 [−0.24, −0.05] |
| European Union | −0.70 | −0.30 | −0.17 | +0.13 | +0.11 | −0.63 | −0.61 | −0.18 | −0.29 [−0.57, −0.01] |
| Justice system | −0.33 | −0.81 | −0.12 | −0.30 | −0.51 | −0.23 | −0.46 | −0.76 | −0.44 [−0.65, −0.24] |
| Parliament | −0.61 | −0.61 | −0.57 | −0.56 | −0.35 | −1.08 | −0.83 | −0.58 | −0.64 [−0.82, −0.46] |
| Political parties | −0.57 | −0.62 | −0.59 | −0.75 | −0.94 | −1.16 | −0.61 | −0.89 | −0.77 [−0.94, −0.59] |
| Politicians | −1.47 | −0.64 | −1.02 | −0.77 | −1.04 | −1.24 | −1.25 | −0.77 | −1.02 [−1.26, −0.77] |

: **Table S3.** Conditional link of each object with populist attitudes.

| Object | France | Spain 2023 | Poland | Brazil | Argentina | Italy | Greece | Spain 2022 | All eight [95% CI] |
| --------------------- | ----------: | ---------: | ----------: | ----------: | -------------: | ---------: | ----------: | ---------: | ------------------------: |
| Social media | +1.17 | +0.55 | +0.29 | +0.42 | +0.03 | +0.78 | +0.31 | +0.56 | +0.52 [0.22, 0.81] |
| Police | −0.10 | +0.04 | +0.46 | +0.37 | +0.08 | −0.02 | +0.65 | +0.30 | +0.22 [0.00, 0.44] |
| Traditional media | −0.45 | −0.09 | +0.12 | −0.08 | +0.12 | +0.17 | −0.21 | +0.24 | −0.02 [−0.21, 0.17] |
| Political parties | +0.12 | −0.07 | −0.13 | −0.05 | −0.27 | −0.16 | −0.54 | −0.42 | −0.17 [−0.35, 0.00] |
| Justice system | −0.62 | −0.17 | −0.07 | −0.62 | −0.26 | −0.37 | +0.08 | −0.38 | −0.31 [−0.52, −0.10] |
| Politicians | +0.09 | −0.27 | −0.23 | −0.24 | −0.39 | −0.30 | −0.59 | −0.68 | −0.32 [−0.51, −0.12] |
| Parliament | −0.36 | −0.60 | −0.23 | +0.10 | −0.15 | −0.36 | −0.29 | −0.89 | −0.34 [−0.59, −0.09] |
| Scientists | −0.75 | −0.17 | −0.51 | −0.26 | −0.04 | −1.08 | −0.86 | −0.33 | −0.50 [−0.80, −0.19] |
| European Union | −0.85 | −0.58 | −0.63 | −0.24 | −0.02 | −1.15 | −1.02 | −0.60 | −0.63 [−0.95, −0.32] |

: **Table S4.** Conditional link of each object with conspiracy beliefs.

| Social media minus… | Exploration | Replication | All eight, random effects | I² (%) |
| ------------------------------ | -----------------------: | ----------------------: | -----------------------: | -------: |
| Parliament | +0.90 [0.72, 1.07] | +1.09 [0.84, 1.33] | +0.97 [0.75, 1.19] | 41 |
| Justice system | +0.81 [0.65, 0.98] | +0.70 [0.47, 0.92] | +0.78 [0.49, 1.07] | 69 |
| Police | +0.50 [0.35, 0.64] | +0.43 [0.24, 0.62] | +0.47 [0.31, 0.63] | 21 |
| Politicians | +1.37 [1.21, 1.54] | +1.33 [1.09, 1.58] | +1.36 [1.08, 1.65] | 69 |
| Political parties | +1.10 [0.93, 1.26] | +1.13 [0.88, 1.37] | +1.11 [0.94, 1.27] | 0 |
| European Union | +0.53 [0.38, 0.69] | +0.74 [0.53, 0.95] | +0.63 [0.28, 0.98] | 82 |
| Scientists | +0.12 [−0.03, 0.27] | +0.20 [0.00, 0.39] | +0.17 [−0.12, 0.45] | 74 |
| Traditional media | +0.32 [0.18, 0.46] | +0.44 [0.24, 0.63] | +0.41 [0.11, 0.71] | 81 |
| Mean of the eight | +0.71 [0.60, 0.82] | +0.76 [0.61, 0.91] | +0.74 [0.55, 0.93] | 71 |
| Mean of the five non-political | +0.44 [0.33, 0.56] | +0.50 [0.35, 0.65] | +0.49 [0.26, 0.72] | 78 |

: **Table S5.** Contrasts for populist attitudes. Exploration and replication: precision-weighted averages. Last columns: random effects with Hartung-Knapp intervals.

| Social media minus… | Exploration | Replication | All eight, random effects | I² (%) |
| ------------------------------ | ----------------------: | ----------------------: | -----------------------: | -------: |
| Parliament | +0.70 [0.52, 0.88] | +1.09 [0.82, 1.36] | +0.86 [0.42, 1.29] | 84 |
| Justice system | +0.84 [0.67, 1.02] | +0.79 [0.54, 1.04] | +0.82 [0.37, 1.26] | 85 |
| Police | +0.34 [0.18, 0.49] | +0.23 [0.01, 0.44] | +0.29 [−0.16, 0.75] | 89 |
| Politicians | +0.73 [0.56, 0.90] | +1.09 [0.83, 1.36] | +0.84 [0.59, 1.08] | 48 |
| Political parties | +0.58 [0.41, 0.75] | +0.93 [0.67, 1.19] | +0.69 [0.45, 0.94] | 50 |
| European Union | +0.91 [0.74, 1.07] | +1.49 [1.25, 1.73] | +1.15 [0.60, 1.69] | 91 |
| Scientists | +0.84 [0.68, 1.00] | +1.32 [1.10, 1.55] | +1.01 [0.49, 1.53] | 91 |
| Traditional media | +0.50 [0.34, 0.65] | +0.49 [0.28, 0.70] | +0.53 [0.11, 0.95] | 87 |
| Mean of the eight | +0.70 [0.59, 0.82] | +0.94 [0.77, 1.10] | +0.78 [0.41, 1.15] | 91 |
| Mean of the five non-political | +0.68 [0.56, 0.81] | +0.88 [0.71, 1.04] | +0.76 [0.33, 1.20] | 93 |

: **Table S6.** Contrasts for conspiracy beliefs.

# S5. Alternative settings

| Variant | Descriptive | Conditional | Minus mean of the eight | Minus scientists | Same, replication only |
| ------------------------------ | ------------------------: | ----------------------: | ----------------------: | -----------------------: | -----------------------: |
| Main analysis | −0.43 [−0.63, −0.22] | +0.34 [0.18, 0.49] | +0.74 [0.55, 0.93] | +0.17 [−0.12, 0.45] | +0.20 [0.00, 0.39] |
| Unweighted | −0.43 [−0.64, −0.23] | +0.34 [0.19, 0.48] | +0.74 [0.56, 0.92] | +0.18 [−0.12, 0.49] | +0.20 [0.00, 0.39] |
| Adjusted for agreement tendency | −0.42 [−0.62, −0.21] | +0.43 [0.21, 0.64] | +0.84 [0.58, 1.10] | +0.43 [0.13, 0.73] | +0.34 [0.14, 0.54] |
| Adjusted for left-right position | −0.41 [−0.62, −0.20] | +0.35 [0.19, 0.51] | +0.75 [0.56, 0.94] | +0.18 [−0.10, 0.46] | +0.19 [0.00, 0.39] |
| Without straight-lining on trust | −0.42 [−0.61, −0.22] | +0.31 [0.16, 0.46] | +0.72 [0.53, 0.91] | +0.18 [−0.11, 0.48] | +0.21 [0.01, 0.41] |
| Without the item on immoral politicians | −0.36 [−0.57, −0.15] | +0.32 [0.15, 0.49] | +0.66 [0.46, 0.87] | +0.14 [−0.16, 0.45] | +0.15 [−0.05, 0.36] |
| Eight-item second scale | −0.07 [−0.23, 0.08] | +0.45 [0.29, 0.62] | +0.79 [0.52, 1.05] | +0.17 [−0.29, 0.62] | +0.65 [0.43, 0.87] |
| Under 45 | −0.35 [−0.51, −0.18] | +0.28 [0.15, 0.42] | +0.61 [0.45, 0.77] | +0.01 [−0.27, 0.28] | +0.26 [−0.02, 0.54] |
| 45 and over | −0.46 [−0.71, −0.21] | +0.37 [0.18, 0.55] | +0.82 [0.60, 1.04] | +0.29 [−0.10, 0.68] | +0.17 [−0.11, 0.45] |

: **Table S7.** Populist attitudes. Random effects over eight samples, except the last column (precision-weighted average of the three replication samples).

| Variant | Descriptive | Conditional | Minus mean of the eight | Minus police | Same, replication only |
| ------------------------------ | -----------------------: | ----------------------: | ----------------------: | -----------------------: | -----------------------: |
| Main analysis | −0.01 [−0.22, 0.20] | +0.52 [0.22, 0.81] | +0.78 [0.41, 1.15] | +0.29 [−0.16, 0.75] | +0.23 [0.01, 0.44] |
| Unweighted | 0.00 [−0.20, 0.19] | +0.52 [0.23, 0.81] | +0.78 [0.41, 1.15] | +0.32 [−0.14, 0.77] | +0.23 [0.01, 0.44] |
| Adjusted for agreement tendency | 0.00 [−0.21, 0.20] | +0.56 [0.25, 0.86] | +0.82 [0.44, 1.20] | +0.34 [−0.14, 0.82] | +0.21 [−0.01, 0.43] |
| Adjusted for left-right position | −0.05 [−0.24, 0.13] | +0.48 [0.22, 0.74] | +0.73 [0.40, 1.06] | +0.40 [−0.07, 0.87] | +0.38 [0.16, 0.60] |
| Without straight-lining on trust | 0.00 [−0.20, 0.20] | +0.50 [0.22, 0.78] | +0.77 [0.40, 1.13] | +0.28 [−0.15, 0.72] | +0.23 [0.01, 0.45] |
| Under 45 | +0.07 [−0.18, 0.32] | +0.49 [0.21, 0.77] | +0.68 [0.37, 1.00] | +0.22 [−0.20, 0.65] | −0.09 [−0.41, 0.23] |
| 45 and over | −0.07 [−0.30, 0.17] | +0.52 [0.18, 0.86] | +0.83 [0.38, 1.28] | +0.36 [−0.17, 0.89] | +0.54 [0.24, 0.84] |

: **Table S8.** Conspiracy beliefs, same layout.

In 2022 the split at age 45 uses the supplied age groups (18 to 44 against 45 and over), because the age variable is a rank; two people without an age group are left out. The advantage of social media over police (conspiracy) and over scientists (populism) is not stable across these settings. Among people under 45 in the replication, the contrast with police is −0.09 [−0.41, 0.23] and the contrast with scientists +0.26 [−0.02, 0.54].

**Fragility of H6 and H7.** Table S8a leaves out one replication sample at a time. H1 to H5 keep their sign and stay significant in every case.

| Sample left out | H6, minus police | p | I² (%) | Contrasts > 0 at p < 0.05 | H7, minus scientists | p | I² (%) | Contrasts > 0 at p < 0.05 |
| -------------------- | -----------------------: | -----------: | -------: | -------------: | -----------------------: | ---------: | -------: | -------------: |
| None (all three) | +0.23 [0.01, 0.44] | 0.040 | 88 | 8 of 8 | +0.20 [0.00, 0.39] | 0.048 | 0 | 8 of 8 |
| Italy | −0.03 [−0.29, 0.23] | 0.813 | 81 | 7 of 8 | +0.21 [−0.03, 0.45] | 0.090 | 7 | 7 of 8 |
| Greece | +0.51 [0.25, 0.78] | < 0.001 | 75 | 8 of 8 | +0.12 [−0.15, 0.38] | 0.382 | 0 | 7 of 8 |
| Spain 2022 | +0.21 [−0.06, 0.48] | 0.131 | 94 | 7 of 8 | +0.25 [0.02, 0.47] | 0.030 | 0 | 8 of 8 |

: **Table S8a.** H6 (conspiracy beliefs, social media minus police) and H7 (populism, social media minus scientists) without one sample. Precision-weighted averages. "Contrasts": how many of the eight objects social media still exceed.

**Eight separate trust items (S5 of the protocol).** The contrasts can also be computed within one regression that contains all nine trust items.

| Social media minus… | Conspiracy beliefs | p | Populist attitudes | p |
| --------------------- | -----------------------: | -----------: | ----------------------: | -----------: |
| Parliament | +0.82 [0.56, 1.08] | < 0.001 | +0.72 [0.48, 0.96] | < 0.001 |
| Justice system | +0.76 [0.52, 1.00] | < 0.001 | +0.58 [0.37, 0.80] | < 0.001 |
| Police | +0.10 [−0.10, 0.31] | 0.321 | +0.40 [0.23, 0.58] | < 0.001 |
| Politicians | +1.05 [0.73, 1.38] | < 0.001 | +1.01 [0.72, 1.31] | < 0.001 |
| Political parties | +0.59 [0.26, 0.91] | < 0.001 | +0.62 [0.31, 0.93] | < 0.001 |
| European Union | +1.25 [1.02, 1.49] | < 0.001 | +0.71 [0.51, 0.92] | < 0.001 |
| Scientists | +1.30 [1.08, 1.51] | < 0.001 | +0.22 [0.02, 0.41] | 0.028 |
| Traditional media | +0.57 [0.32, 0.83] | < 0.001 | +0.56 [0.33, 0.80] | < 0.001 |

: **Table S8b.** Contrasts in the joint regression, precision-weighted average of the three replication samples. By the rule of H6, conspiracy beliefs would fail because of police.

**Holm over seven tests.** The protocol corrected H1 to H5 as a family and argued that H6 and H7, which require all eight contrasts, need no correction. If all seven are treated as one family, p = 0.080 for H6 and 0.080 for H7; H1 to H5 stay below 0.001.

**Spain counted once.**

| Outcome, quantity | Eight samples | Seven countries | Prediction interval, seven countries |
| ------------------------------ | ------------------------: | ------------------------: | -----------------: |
| Populist attitudes, descriptive | −0.43 [−0.63, −0.22] | −0.43 [−0.66, −0.20] | −1.06 to 0.19 |
| Populist attitudes, conditional | +0.34 [0.18, 0.49] | +0.33 [0.17, 0.48] | −0.05 to 0.70 |
| Populist attitudes, minus mean of the eight | +0.74 [0.55, 0.93] | +0.73 [0.52, 0.94] | 0.19 to 1.26 |
| Populist attitudes, minus scientists | +0.17 [−0.12, 0.45] | +0.17 [−0.15, 0.50] | −0.71 to 1.06 |
| Conspiracy beliefs, descriptive | −0.01 [−0.22, 0.20] | −0.02 [−0.26, 0.23] | −0.69 to 0.66 |
| Conspiracy beliefs, conditional | +0.52 [0.22, 0.81] | +0.51 [0.16, 0.86] | −0.48 to 1.50 |
| Conspiracy beliefs, minus mean of the eight | +0.78 [0.41, 1.15] | +0.77 [0.33, 1.20] | −0.48 to 2.02 |
| Conspiracy beliefs, minus police | +0.29 [−0.16, 0.75] | +0.28 [−0.26, 0.82] | −1.25 to 1.81 |

: **Table S8c.** Random-effects averages when the two Spanish samples are first merged into one estimate (precision-weighted).

**Age groups instead of rank of age (replication only).** With the supplied age groups in place of the rank, the estimates were: H1 +0.24 [0.12, 0.36], H2 +0.57 [0.43, 0.70], H3 −0.70 [−0.84, −0.56], H4 +0.94 [0.78, 1.11], H5 +0.76 [0.61, 0.91], H6 +0.23 [0.02, 0.45], H7 +0.20 [0.01, 0.40]. No verdict changes.

| Outcome, trust adjustment | Specifications | Median | Range | Positive (%) | Positive, p < 0.05 (%) | Negative, p < 0.05 (%) |
| ------------------------------ | ------------------: | ----------: | -----------------: | ------------: | -------------: | -------------: |
| Conspiracy beliefs, none | 384 | −0.04 | −0.37 to 0.64 | 40 | 13 | 17 |
| Conspiracy beliefs, mean of the eight | 384 | +0.40 | −0.16 to 1.25 | 96 | 78 | 0 |
| Conspiracy beliefs, eight separate items | 384 | +0.42 | −0.16 to 1.21 | 92 | 79 | 0 |
| Conspiracy beliefs, mean of the three political | 384 | +0.27 | −0.19 to 1.12 | 89 | 62 | 0 |
| Conspiracy beliefs, mean of the five non-political | 384 | +0.35 | −0.20 to 1.14 | 94 | 70 | 0 |
| Populist attitudes, none | 640 | −0.30 | −0.90 to 0.16 | 7 | 0 | 67 |
| Populist attitudes, mean of the eight | 640 | +0.26 | −0.23 to 0.92 | 89 | 63 | 1 |
| Populist attitudes, eight separate items | 640 | +0.25 | −0.25 to 0.98 | 92 | 54 | 1 |
| Populist attitudes, mean of the three political | 640 | +0.18 | −0.25 to 0.83 | 88 | 43 | 1 |
| Populist attitudes, mean of the five non-political | 640 | +0.12 | −0.29 to 0.70 | 79 | 30 | 2 |

: **Table S9.** Specification curve by type of trust adjustment. Each cell crosses eight samples, the scale or a single item, four sets of covariates, weights or not, and all respondents or only those who did not give nine identical trust answers. Neighbouring specifications share most of their data; the percentages are descriptions, not tests.

# S6. Measurement

| Samples, structure, constraint | χ² | df | CFI | ΔCFI | RMSEA | SRMR |
| ------------------------------ | ----------: | -------: | ---------: | ----------: | ---------: | ---------: |
| Exploration, three factors: configural | 4,854 | 365 | 0.890 |  | 0.091 | 0.060 |
| Exploration, three factors: equal loadings | 5,221 | 409 | 0.882 | −0.008 | 0.089 | 0.071 |
| Exploration, three factors: equal intercepts | 7,110 | 453 | 0.837 | −0.045 | 0.099 | 0.071 |
| Exploration, four factors: configural | 4,202 | 355 | 0.906 |  | 0.085 | 0.056 |
| Exploration, four factors: equal loadings | 4,536 | 395 | 0.898 | −0.007 | 0.084 | 0.066 |
| Exploration, four factors: equal intercepts | 6,143 | 435 | 0.860 | −0.038 | 0.094 | 0.068 |
| Replication, three factors: configural | 2,089 | 219 | 0.924 |  | 0.089 | 0.052 |
| Replication, three factors: equal loadings | 2,189 | 241 | 0.921 | −0.003 | 0.087 | 0.062 |
| Replication, three factors: equal intercepts | 2,910 | 263 | 0.892 | −0.028 | 0.097 | 0.063 |
| Replication, four factors: configural | 2,389 | 213 | 0.912 |  | 0.098 | 0.054 |
| Replication, four factors: equal loadings | 2,486 | 233 | 0.908 | −0.003 | 0.095 | 0.061 |
| Replication, four factors: equal intercepts | 3,093 | 253 | 0.885 | −0.024 | 0.102 | 0.063 |
| All eight, three factors: configural | 6,943 | 584 | 0.903 |  | 0.090 | 0.058 |
| All eight, three factors: equal loadings | 7,473 | 661 | 0.896 | −0.007 | 0.088 | 0.068 |
| All eight, three factors: equal intercepts | 10,621 | 738 | 0.849 | −0.047 | 0.100 | 0.070 |
| All eight, four factors: configural | 6,591 | 568 | 0.908 |  | 0.089 | 0.056 |
| All eight, four factors: equal loadings | 7,065 | 638 | 0.902 | −0.006 | 0.087 | 0.065 |
| All eight, four factors: equal intercepts | 9,890 | 708 | 0.859 | −0.042 | 0.098 | 0.067 |

: **Table S10.** Multigroup confirmatory factor analysis. Three factors: conspiracy, populism, trust. Four factors: trust split into political and other objects.

| Outcome, quantity | Exploration | Replication | All eight |
| ------------------------------ | ------------------------: | ------------------------: | ------------------------: |
| Populist attitudes, descriptive | −0.35 [−0.52, −0.19] | −0.79 [−1.21, −0.37] | −0.51 [−0.72, −0.30] |
| Populist attitudes, conditional | +0.72 [0.36, 1.08] | +0.42 [0.11, 0.74] | +0.61 [0.39, 0.84] |
| Conspiracy beliefs, descriptive | +0.04 [−0.39, 0.47] | −0.20 [−0.57, 0.18] | −0.04 [−0.29, 0.20] |
| Conspiracy beliefs, conditional | +0.69 [0.01, 1.38] | +0.67 [−0.03, 1.38] | +0.69 [0.32, 1.06] |

: **Table S11.** Links with latent attitudes, before and after adjustment for latent general trust. Random effects, Hartung-Knapp intervals. The single item on social media remains uncorrected.

**One-factor benchmark.**

| Sample | Populism: observed | Populism: one factor | Populism: two factors | Conspiracy: observed | Conspiracy: one factor | Conspiracy: two factors |
| -------------- | -------------: | -------------: | -------------: | ---------------: | ---------------: | ---------------: |
| France | +0.53 | −0.11 | −0.20 | +1.17 | −0.05 | +0.22 |
| Spain 2023 | +0.64 | −0.14 | −0.11 | +0.55 | −0.07 | −0.04 |
| Poland | +0.48 | −0.11 | +0.04 | +0.29 | −0.07 | −0.08 |
| Brazil | +0.16 | −0.10 | −0.05 | +0.42 | −0.03 | −0.03 |
| Argentina | +0.21 | −0.08 | +0.20 | +0.03 | −0.05 | +0.03 |
| Italy | +0.19 | −0.12 | −0.08 | +0.78 | −0.08 | −0.06 |
| Greece | +0.22 | −0.10 | −0.09 | +0.31 | −0.05 | −0.09 |
| Spain 2022 | +0.32 | −0.15 | −0.11 | +0.56 | −0.08 | −0.06 |

: **Table S11a.** Conditional link of social media: observed, and implied by a model where the nine trust items and the attitude share one or two common factors.

# S7. Decomposition

![Figure S2. Contribution of political and other trust to the change in the social media coefficient.](figures/figureS2_decomposition.png)

| Outcome, block | Exploration | Replication | All eight |
| ------------------------------ | ------------------------: | ------------------------: | ------------------------: |
| Populist attitudes, total change | −0.72 [−1.11, −0.33] | −0.96 [−1.21, −0.71] | −0.81 [−1.04, −0.58] |
| Populist attitudes, parliament, parties, politicians | −0.51 [−0.69, −0.33] | −0.54 [−0.99, −0.09] | −0.52 [−0.64, −0.40] |
| Populist attitudes, five other objects | −0.20 [−0.45, 0.05] | −0.42 [−0.63, −0.22] | −0.28 [−0.44, −0.12] |
| Conspiracy beliefs, total change | −0.43 [−0.73, −0.14] | −0.65 [−0.92, −0.38] | −0.51 [−0.70, −0.33] |
| Conspiracy beliefs, parliament, parties, politicians | −0.16 [−0.26, −0.06] | −0.30 [−0.49, −0.12] | −0.21 [−0.29, −0.13] |
| Conspiracy beliefs, five other objects | −0.27 [−0.51, −0.02] | −0.35 [−0.72, 0.03] | −0.30 [−0.44, −0.15] |

: **Table S12.** Descriptive minus joint coefficient. Negative values mean that adding these items raises the coefficient of social media.

# S8. Interactions

![Figure S3. Product of each object with mean trust in the eight others.](figures/figureS3_interactions.png)

| Object | Product only, all eight | With squares, all eight | Product only, replication | With squares, replication |
| --------------------- | -----------------------: | ------------------------: | -----------------------: | ------------------------: |
| Parliament | +0.11 [0.01, 0.21] | −0.05 [−0.19, 0.08] | −0.01 [−0.07, 0.05] | −0.15 [−0.34, 0.04] |
| Justice system | +0.08 [−0.01, 0.16] | −0.09 [−0.22, 0.04] | 0.00 [−0.06, 0.05] | −0.09 [−0.22, 0.04] |
| Police | +0.05 [−0.02, 0.12] | −0.11 [−0.17, −0.05] | −0.03 [−0.08, 0.03] | −0.17 [−0.25, −0.08] |
| Politicians | +0.23 [0.10, 0.36] | +0.10 [−0.09, 0.28] | +0.08 [0.02, 0.15] | −0.08 [−0.24, 0.07] |
| Political parties | +0.17 [0.06, 0.29] | 0.00 [−0.11, 0.11] | +0.06 [0.00, 0.13] | −0.01 [−0.18, 0.17] |
| European Union | +0.06 [−0.03, 0.15] | −0.14 [−0.24, −0.04] | −0.02 [−0.07, 0.03] | −0.17 [−0.29, −0.05] |
| Scientists | +0.02 [−0.03, 0.08] | −0.11 [−0.17, −0.06] | 0.00 [−0.06, 0.06] | −0.10 [−0.18, −0.01] |
| Traditional media | +0.11 [0.00, 0.22] | −0.05 [−0.13, 0.02] | +0.04 [−0.02, 0.09] | +0.01 [−0.13, 0.14] |
| Social media | +0.10 [0.02, 0.18] | +0.06 [−0.01, 0.12] | +0.05 [−0.01, 0.10] | +0.06 [0.00, 0.12] |

: **Table S13.** Populist attitudes. Change in the link (SD per ten points) for one more point of mean trust in the other eight. All eight: random effects. Replication: precision-weighted.

| Object | Product only, all eight | With squares, all eight | Product only, replication | With squares, replication |
| --------------------- | -----------------------: | -----------------------: | -----------------------: | -----------------------: |
| Parliament | +0.17 [0.08, 0.27] | −0.01 [−0.12, 0.09] | +0.14 [0.08, 0.20] | −0.04 [−0.23, 0.14] |
| Justice system | +0.17 [0.08, 0.26] | +0.04 [−0.05, 0.12] | +0.14 [0.08, 0.20] | +0.05 [−0.10, 0.20] |
| Police | +0.15 [0.07, 0.22] | +0.01 [−0.07, 0.09] | +0.13 [0.07, 0.19] | +0.03 [−0.05, 0.12] |
| Politicians | +0.23 [0.10, 0.36] | +0.08 [−0.13, 0.28] | +0.15 [0.08, 0.22] | −0.13 [−0.30, 0.03] |
| Political parties | +0.21 [0.09, 0.33] | +0.05 [−0.12, 0.23] | +0.14 [0.08, 0.21] | −0.12 [−0.31, 0.06] |
| European Union | +0.15 [0.05, 0.25] | +0.01 [−0.07, 0.09] | +0.14 [0.08, 0.20] | +0.12 [−0.02, 0.25] |
| Scientists | +0.04 [−0.04, 0.12] | −0.05 [−0.12, 0.01] | −0.01 [−0.08, 0.05] | −0.09 [−0.20, 0.02] |
| Traditional media | +0.18 [0.07, 0.30] | +0.01 [−0.10, 0.13] | +0.16 [0.10, 0.22] | 0.00 [−0.13, 0.13] |
| Social media | +0.14 [0.07, 0.22] | +0.08 [0.00, 0.16] | +0.13 [0.08, 0.19] | +0.11 [0.05, 0.18] |

: **Table S14.** Conspiracy beliefs, same layout.

# S9. Two causal worlds and omitted factors

![Figure S1. Suppression and collision, and the effect of trust that collision requires. World B is excluded only where the whole interval lies in the shaded area.](figures/figureS1_two_worlds.png)

| Sample, outcome | r(SM, trust) | r(SM, Y) | r(trust, Y) | Trust effect needed in B | Hidden correlation needed | Sign-compatible | Robustness value | Largest benchmark R² |
| ------------------------------ | ----------: | ---------: | ------------: | ------------------------: | ---------------------: | -------------------: | --------------: | -------------: |
| France, conspiracy beliefs | 0.46 | 0.12 | −0.25 | +0.26 [0.14, 0.40] | 0.73 [0.66, 0.78] | no | 0.248 | 0.036 |
| France, populist attitudes | 0.46 | −0.10 | −0.44 | −0.21 [−0.33, −0.10] | 0.53 [0.41, 0.62] | yes | 0.127 | 0.059 |
| Spain 2023, conspiracy beliefs | 0.47 | 0.02 | −0.19 | +0.04 [−0.08, 0.15] | 0.51 [0.38, 0.61] | undecided | 0.119 | 0.057 |
| Spain 2023, populist attitudes | 0.47 | −0.05 | −0.37 | −0.10 [−0.22, 0.00] | 0.56 [0.44, 0.63] | yes | 0.142 | 0.057 |
| Poland, conspiracy beliefs | 0.53 | −0.06 | −0.22 | −0.12 [−0.23, −0.01] | 0.35 [0.14, 0.48] | yes | 0.065 | 0.024 |
| Poland, populist attitudes | 0.53 | −0.06 | −0.27 | −0.11 [−0.21, 0.00] | 0.45 [0.31, 0.55] | yes | 0.103 | 0.048 |
| Brazil, conspiracy beliefs | 0.51 | 0.05 | −0.09 | +0.09 [−0.02, 0.20] | 0.46 [0.32, 0.56] | undecided | 0.103 | 0.067 |
| Brazil, populist attitudes | 0.51 | −0.11 | −0.28 | −0.22 [−0.30, −0.10] | 0.29 [0.08, 0.43] | yes | 0.041 | 0.118 |
| Argentina, conspiracy beliefs | 0.48 | −0.06 | −0.14 | −0.12 [−0.25, 0.00] | 0.13 [0.04, 0.38] | yes | 0.008 | 0.089 |
| Argentina, populist attitudes | 0.48 | −0.06 | −0.21 | −0.12 [−0.24, 0.00] | 0.33 [0.10, 0.47] | yes | 0.052 | 0.180 |
| Italy, conspiracy beliefs | 0.47 | −0.03 | −0.42 | −0.07 [−0.20, 0.07] | 0.64 [0.54, 0.71] | yes | 0.186 | 0.041 |
| Italy, populist attitudes | 0.47 | −0.23 | −0.58 | −0.49 [−0.60, −0.39] | 0.35 [0.10, 0.49] | yes | 0.055 | 0.023 |
| Greece, conspiracy beliefs | 0.36 | −0.06 | −0.36 | −0.17 [−0.33, 0.01] | 0.46 [0.22, 0.62] | yes | 0.077 | 0.024 |
| Greece, populist attitudes | 0.36 | −0.19 | −0.65 | −0.51 [−0.63, −0.36] | 0.44 [0.19, 0.60] | yes | 0.068 | 0.039 |
| Spain 2022, conspiracy beliefs | 0.46 | 0.01 | −0.24 | +0.01 [−0.11, 0.15] | 0.53 [0.41, 0.63] | undecided | 0.127 | 0.041 |
| Spain 2022, populist attitudes | 0.46 | −0.13 | −0.44 | −0.29 [−0.42, −0.16] | 0.42 [0.21, 0.56] | yes | 0.079 | 0.028 |

: **Table S15.** Correlations, requirements of world B with 95% bootstrap intervals, and robustness values. The hidden correlation is given trust in social media. SM: trust in social media; trust: mean of the eight others; Y: outcome.

# S10. Secondary analyses announced in the protocol

| Announced | Outcome in the replication |
| --- | --- |
| S1. Product of social media and other trust positive for both outcomes, and also for at least five of the eight other objects; smaller with squares | Partly. Conspiracy beliefs: product +0.13 [0.08, 0.19], positive for 7 of eight others. Populism: product +0.05 [−0.01, 0.10], positive for 3 of eight others only. With squares the product fell for conspiracy beliefs, not for populism |
| S2. For populism, the change comes more from the three political objects than from the five others | Yes on average (−0.54 [−0.99, −0.09] against −0.42 [−0.63, −0.22]), but not in Spain 2022, and the difference was not tested |
| S3. Equal loadings acceptable (ΔCFI no worse than −0.010), equal intercepts refused | Yes (Table S10) |
| S4. Same signs with latent variables and with each item alone | Latent: yes. Items: the median conditional estimate was positive for every item, but the item on elites as enemies was positive in only 64% of adjusted specifications |
| S5. Same signs with agreement tendency, left-right position, no identical answers, eight separate trust items | Yes for the conditional links (Tables S7 to S9). **No for the strict specificity of conspiracy beliefs**: with eight separate items, the contrast with police is +0.10 [−0.10, 0.31], p = 0.321 (Table S8b), and with agreement tendency +0.21 [−0.01, 0.43]. For populism the contrast with scientists holds (+0.22 [0.02, 0.41], p = 0.028) |

# S11. Deviations from the protocol and unannounced choices

1. **Age.** The codebook announces years. The 2022 files hold the rank of the recorded age within each file, with a few atypical entries. We added 17. A constant shift changes no other coefficient, since age and its square are both in the model, but it does not turn ranks into years: we report no mean age for 2022, and the split at age 45 uses the supplied age groups. The run with age groups is reported above.

2. **Code 99.** 27 people had 99 for gender or education. The protocol excluded out-of-scale values without naming this code.

3. **Code.** The protocol was public before the analysis; the code was not. Fingerprints cover `confirmatoire.py` and `specificite.py` only. These import `analyse.py`, public since 24 December 2026 and unchanged, and `config.py`, changed twice since (file names of the replication, items of the second scale). `parse.py`, which reads the files and shifts the age rank, was written after the protocol.
4. **Analyses added after review.** Tables S8a, S8c and S11a, the intervals in Table S15, and Holm's correction over seven tests. Table S8b had been announced and computed, but an earlier version of this manuscript did not report that H6 fails there.
5. **Exploratory additions after the replication.** The second populism scale and the split at age 45. The second scale changed the interpretation of the descriptive link, and this is stated in the abstract.

6. **Prior exposure.** See Methods. The declaration of the automated reviewer cannot be verified from outside.

7. **Closest prior work not read in full.** A search engine reported the abstract of a conference presentation on trust in authorities and media and conspiracy beliefs in eight countries, four of them ours [@thorisdottir2023]. As reported, active distrust goes with conspiracy beliefs, more so among people who place themselves low on the social ladder. The page itself was not reachable. We therefore cannot say what else it contains, and it must be read before submission.

# S12. STROBE checklist (cross-sectional studies)

| Item | Where |
| --- | --- |
| 1. Title and abstract | Design ("online samples", "replication") in the abstract; the title does not name the cross-sectional design |
| 2, 3. Background and objectives | Introduction |
| 4, 5. Design, setting, dates | Methods, Data |
| 6. Participants | Methods, Data; S1. Recruitment rates are not in the deposits we read |
| 7, 8. Variables and measurement | Methods, Measures; S1; S6 |
| 9. Bias | Methods, Three quantities, Exploration; Limitations; S9 |
| 10. Study size | Fixed by the existing data; power in Methods |
| 11. Quantitative variables | Methods, Measures; curvature in S8 |
| 12. Statistical methods | Methods; S2. Missing data: complete cases. Weights: with and without |
| 13. Participants | Table 1; S1 |
| 14. Descriptive data | Table 1 |
| 15. Outcome data | Table 1 |
| 16. Main results | Table 2; Figures 1 to 3; S3; S4 |
| 17. Other analyses | Results; S5 to S10 |
| 18. Key results | Discussion |
| 19. Limitations | Discussion, Limitations; S11 |
| 20, 21. Interpretation, generalisability | Discussion |
| 22. Funding | To be completed by the human author |

# References
