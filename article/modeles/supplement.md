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

**Contrasts between models.** For each coefficient we stored the influence value of every respondent. The variance of a difference is the sum of squared differences of influence values. Resampling people 1,000 times gave standard errors within 5% of the analytic ones for the descriptive and conditional links (ratio {{bornes_boot()}}).

**Decomposition.** With the eight other items entered jointly, the change in the social media coefficient equals, exactly, the sum over items of (their coefficient) × (their slope on social media trust given covariates). Intervals come from the influence functions.

**Two worlds.** Let *s*, *i*, *y* be trust in social media, mean trust in the eight other objects, and the attitude, all standardised, with correlations r(si), r(sy), r(iy). In world B, *s* acts on *i* only, so the total effect r(sy) must pass through *i*, whose effect on *y* is r(sy)/r(si). The hidden factor supplies the rest of r(iy). We report the correlation it needs with each of *i* and *y* (assumed equal, given *s*). World B is called sign-compatible when r(sy)/r(si) is not positive. Simulated data with 200,000 people reproduced the adjusted coefficients in both worlds.

**Omitted factor.** The robustness value is the share of residual variance of both trust in social media and the attitude that an omitted factor would have to explain to bring the conditional link to zero (formula of Cinelli and Hazlett). Benchmarks are the partial R² of left-right position and agreement tendency.

**Synthesis.** Paule-Mandel between-sample variance; Hartung-Knapp intervals with *k* − 1 degrees of freedom, not allowed to fall below the classical variance [@inthout2014; @rover2015]. The precision-weighted average is reported where the protocol calls for it.

**Factor models.** Maximum likelihood on weighted covariance matrices, written for this project and tested on simulated data. Items have five categories and are treated as continuous. Latent intervals come from 300 bootstrap samples.

Four method papers are named in the article or here without a formal reference, because we could not open them from our working environment: Gelbach (decomposition), Cinelli and Hazlett (robustness value), Paule and Mandel (variance estimator), and Akkerman and colleagues (populism items). The authors should add these references after consulting them.

# S3. Results by sample

{{t_par_echantillon('populisme')}}

: **Table S1.** Populist attitudes. "Joint": all nine trust items in one model. The last two columns show the least favourable of the eight contrasts, with its Holm-corrected p-value.

{{t_par_echantillon('complot')}}

: **Table S2.** Conspiracy beliefs, same layout.

# S4. Placebo matrix

{{t_matrice('populisme')}}

: **Table S3.** Conditional link of each object with populist attitudes.

{{t_matrice('complot')}}

: **Table S4.** Conditional link of each object with conspiracy beliefs.

{{t_ecarts('populisme')}}

: **Table S5.** Contrasts for populist attitudes. Exploration and replication: precision-weighted averages. Last columns: random effects with Hartung-Knapp intervals.

{{t_ecarts('complot')}}

: **Table S6.** Contrasts for conspiracy beliefs.

# S5. Alternative settings

{{t_variantes('populisme')}}

: **Table S7.** Populist attitudes. Random effects over eight samples, except the last column (precision-weighted average of the three replication samples).

{{t_variantes('complot')}}

: **Table S8.** Conspiracy beliefs, same layout.

The advantage of social media over police (conspiracy) and over scientists (populism) is not stable across these settings. Among people under 45, the contrast with police is absent in the replication, and the contrast with scientists is absent in all samples together.

**Age groups instead of rank of age (replication only).** With the supplied age groups in place of the rank, the estimates were: H1 {{tr('populisme', 'conditionnel')}}, H2 {{tr('complot', 'conditionnel')}}, H3 {{tr('populisme', 'descriptif')}}, H4 {{tr('complot', 'écart : moyenne des huit autres')}}, H5 {{tr('populisme', 'écart : moyenne des huit autres')}}, H6 {{tr('complot', 'écart : Police')}}, H7 {{tr('populisme', 'écart : Scientifiques')}}. No verdict changes.

{{t_specifications()}}

: **Table S9.** Specification curve by type of trust adjustment. Each cell crosses eight samples, the scale or a single item, four sets of covariates, weights or not, and all respondents or only those who did not give nine identical trust answers. Neighbouring specifications share most of their data; the percentages are descriptions, not tests.

# S6. Measurement

{{t_invariance()}}

: **Table S10.** Multigroup confirmatory factor analysis. Three factors: conspiracy, populism, trust. Four factors: trust split into political and other objects.

{{t_latent()}}

: **Table S11.** Links with latent attitudes, before and after adjustment for latent general trust. Random effects, Hartung-Knapp intervals. The single item on social media remains uncorrected.

# S7. Decomposition

![Figure S2. Contribution of political and other trust to the change in the social media coefficient.](figures/figureS2_decomposition.png)

{{t_decomposition()}}

: **Table S12.** Descriptive minus joint coefficient. Negative values mean that adding these items raises the coefficient of social media.

# S8. Interactions

![Figure S3. Product of each object with mean trust in the eight others.](figures/figureS3_interactions.png)

{{t_produits('populisme')}}

: **Table S13.** Populist attitudes. Change in the link (SD per ten points) for one more point of mean trust in the other eight. All eight: random effects. Replication: precision-weighted.

{{t_produits('complot')}}

: **Table S14.** Conspiracy beliefs, same layout.

# S9. Two causal worlds and omitted factors

![Figure S1. Suppression and collision, and the hidden correlation that collision requires.](figures/figureS1_two_worlds.png)

{{t_mondes()}}

: **Table S15.** Correlations, requirements of world B, and robustness values. SM: trust in social media; trust: mean of the eight others; Y: outcome.

# S10. Secondary analyses announced in the protocol

| Announced | Outcome in the replication |
| --- | --- |
| S1. Product of social media and other trust positive for both outcomes, and also for at least five of the eight other objects; smaller with squares | Partly. Conspiracy beliefs: product {{prod('complot')}}, positive for {{nprod('complot')}} of eight others. Populism: product {{prod('populisme')}}, positive for {{nprod('populisme')}} of eight others only. With squares the product fell for conspiracy beliefs, not for populism |
| S2. For populism, the change comes more from the three political objects than from the five others | Yes on average ({{dec('objets politiques')}} against {{dec('objets non politiques')}}), but not in Spain 2022, and the difference was not tested |
| S3. Equal loadings acceptable (ΔCFI no worse than −0.010), equal intercepts refused | Yes (Table S10) |
| S4. Same signs with latent variables and with each item alone | Latent: yes. Items: the median conditional estimate was positive for every item, but the item on elites as enemies was positive in only {{item('Q11_68')}} of adjusted specifications |
| S5. Same signs with agreement tendency, left-right position, no identical answers, eight separate trust items | Yes for the conditional links (Tables S7 to S9) |

# S11. Deviations from the protocol and unannounced choices

1. **Age.** The codebook announces years. The 2022 files hold the rank of the recorded age within each file, with a few atypical entries. We added 17. A constant shift changes no other coefficient, since age and its square are both in the model. The run with age groups is reported above.

2. **Code 99.** 27 people had 99 for gender or education. The protocol excluded out-of-scale values without naming this code.

3. **Exploratory additions after the replication.** The second populism scale and the split at age 45. The second scale changed the interpretation of the descriptive link, and this is stated in the abstract.

4. **Prior exposure.** See Methods. The declaration of the automated reviewer cannot be verified from outside.

5. **Direct competitor not read in full.** A search engine returned the abstract of a presentation on trust in authorities and media and conspiracy beliefs in eight countries, four of them ours (Thórisdóttir, 2023). It reports that distrust goes with conspiracy beliefs, more so at low perceived social rank; the abstract mentions no change of sign, placebo object or public protocol. The page itself was not reachable, so we do not cite it as read. It must be checked before submission.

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
