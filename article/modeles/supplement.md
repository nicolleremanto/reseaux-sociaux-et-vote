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

**Decomposition.** With the eight other items entered jointly [@gelbach2016], the change in the social media coefficient equals, exactly, the sum over items of (their coefficient) × (their slope on social media trust given covariates). Intervals come from the influence functions.

**Two worlds.** Let *s*, *i*, *y* be trust in social media, mean trust in the eight other objects, and the attitude, all standardised, with correlations r(si), r(sy), r(iy). In world B, *s* acts on *i* only, so the total effect r(sy) must pass through *i*, whose effect on *y* is r(sy)/r(si) ("trust effect needed in B"). The hidden factor supplies the rest of r(iy). We report the correlation it needs with each of *i* and *y* (assumed equal). These are partial correlations, *given* trust in social media; they are not raw correlations. World B needs r(sy)/r(si) to be zero or negative. We call it incompatible only when the 95% bootstrap interval (1,000 draws of people) lies above zero, undecided when the estimate is positive but the interval includes zero, and compatible otherwise. Simulated data with 200,000 people reproduced the adjusted coefficients in both worlds.

**Omitted factor.** The robustness value is the share of residual variance of both trust in social media and the attitude that an omitted factor would have to explain to bring the conditional link to zero (a tool we associate with Cinelli and Hazlett [@cinelli2020]). Benchmarks are the partial R² of left-right position and agreement tendency.

**One-factor benchmark.** For each sample and outcome we fitted a maximum-likelihood factor model to the correlations of the nine trust items and the attitude, after removing covariates, then computed the conditional link that the fitted model implies.

**Power.** We drew 4,000 replications of three samples of 1,080 people around the 2023 estimates, with sampling errors from the influence functions. The protocol stated these figures, but the script was added to the repository only after review, so its date cannot be verified; rerun, it gives the same figures. H1 to H5 use |z| > 2.4, an approximation of Holm's threshold, and ignore the rule on agreement between samples.

{{t_puissance()}}

: **Table S0.** Expected power (%) of the seven tests. For H7, the probability that the prediction would be confirmed.

**Synthesis.** Paule-Mandel between-sample variance [@paule1982]; Hartung-Knapp intervals with *k* − 1 degrees of freedom, not allowed to fall below the classical variance [@inthout2014; @rover2015]. The precision-weighted average is reported where the protocol calls for it.

**Factor models.** Maximum likelihood on weighted covariance matrices, written for this project and tested on simulated data. Items have five categories and are treated as continuous. Latent intervals come from 300 bootstrap samples.

**What was read.** `article/references_lues.csv` states, for each reference, whether we read the full text, the abstract, or only the data returned by a search engine. Four entries are in the last group [@gelbach2016; @cinelli2020; @akkerman2014; @thorisdottir2023]; the authors should open them before submission.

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

In 2022 the split at age 45 uses the supplied age groups (18 to 44 against 45 and over), because the age variable is a rank; two people without an age group are left out. The advantage of social media over police (conspiracy) and over scientists (populism) is not stable across these settings. Among people under 45 in the replication, the contrast with police is {{V('moins de 45 ans', 'complot', 'écart : Police', 'replication', True)}} and the contrast with scientists {{V('moins de 45 ans', 'populisme', 'écart : Scientifiques', 'replication', True)}}.

**Fragility of H6 and H7.** Table S8a leaves out one replication sample at a time. H1 to H5 keep their sign and stay significant in every case.

{{t_retrait()}}

: **Table S8a.** H6 (conspiracy beliefs, social media minus police) and H7 (populism, social media minus scientists) without one sample. Precision-weighted averages. "Contrasts": how many of the eight objects social media still exceed.

**Eight separate trust items (S5 of the protocol).** The contrasts can also be computed within one regression that contains all nine trust items.

{{t_conjoint()}}

: **Table S8b.** Contrasts in the joint regression, precision-weighted average of the three replication samples. By the rule of H6, conspiracy beliefs would fail because of police.

**Holm over seven tests.** The protocol corrected H1 to H5 as a family and argued that H6 and H7, which require all eight contrasts, need no correction. If all seven are treated as one family, p = {{n(ligne('holm_sept', hypothese='H6')['p_holm_sept'], 3)}} for H6 and {{n(ligne('holm_sept', hypothese='H7')['p_holm_sept'], 3)}} for H7; H1 to H5 stay below 0.001.

**Spain counted once.**

{{t_sept_pays()}}

: **Table S8c.** Random-effects averages when the two Spanish samples are first merged into one estimate (precision-weighted).

**Age groups instead of rank of age (replication only).** With the supplied age groups in place of the rank, the estimates were: H1 {{tr('populisme', 'conditionnel')}}, H2 {{tr('complot', 'conditionnel')}}, H3 {{tr('populisme', 'descriptif')}}, H4 {{tr('complot', 'écart : moyenne des huit autres')}}, H5 {{tr('populisme', 'écart : moyenne des huit autres')}}, H6 {{tr('complot', 'écart : Police')}}, H7 {{tr('populisme', 'écart : Scientifiques')}}. No verdict changes.

{{t_specifications()}}

: **Table S9.** Specification curve by type of trust adjustment. Each cell crosses eight samples, the scale or a single item, four sets of covariates, weights or not, and all respondents or only those who did not give nine identical trust answers. Neighbouring specifications share most of their data; the percentages are descriptions, not tests.

# S6. Measurement

{{t_invariance()}}

: **Table S10.** Multigroup confirmatory factor analysis. Three factors: conspiracy, populism, trust. Four factors: trust split into political and other objects.

{{t_latent()}}

: **Table S11.** Links with latent attitudes, before and after adjustment for latent general trust. Random effects, Hartung-Knapp intervals. The single item on social media remains uncorrected.

**One-factor benchmark.**

{{t_facteur()}}

: **Table S11a.** Conditional link of social media: observed, and implied by a model where the nine trust items and the attitude share one or two common factors.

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

![Figure S1. Suppression and collision, and the effect of trust that collision requires. World B is excluded only where the whole interval lies in the shaded area.](figures/figureS1_two_worlds.png)

{{t_mondes()}}

: **Table S15.** Correlations, requirements of world B with 95% bootstrap intervals, and robustness values. The hidden correlation is given trust in social media. SM: trust in social media; trust: mean of the eight others; Y: outcome.

# S10. Secondary analyses announced in the protocol

| Announced | Outcome in the replication |
| --- | --- |
| S1. Product of social media and other trust positive for both outcomes, and also for at least five of the eight other objects; smaller with squares | Partly. Conspiracy beliefs: product {{prod('complot')}}, positive for {{nprod('complot')}} of eight others. Populism: product {{prod('populisme')}}, positive for {{nprod('populisme')}} of eight others only. With squares the product fell for conspiracy beliefs, not for populism |
| S2. For populism, the change comes more from the three political objects than from the five others | Yes on average ({{dec('objets politiques')}} against {{dec('objets non politiques')}}), but not in Spain 2022, and the difference was not tested |
| S3. Equal loadings acceptable (ΔCFI no worse than −0.010), equal intercepts refused | Yes (Table S10) |
| S4. Same signs with latent variables and with each item alone | Latent: yes. Items: the median conditional estimate was positive for every item, but the item on elites as enemies was positive in only {{item('Q11_68')}} of adjusted specifications |
| S5. Same signs with agreement tendency, left-right position, no identical answers, eight separate trust items | Yes for the conditional links (Tables S7 to S9). **No for the strict specificity of conspiracy beliefs**: with eight separate items, the contrast with police is {{C('complot', 'Police')}} (Table S8b), and with agreement tendency {{V('à tendance égale à dire oui', 'complot', 'écart : Police', 'replication', True)}}. For populism the contrast with scientists holds ({{C('populisme', 'Scientifiques')}}) |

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
