---
title: "Trust in social media, populist attitudes and conspiracy beliefs: the link depends on what is held constant"
author: "[Author names]"
bibliography: references.bib
link-citations: true
---

## Abstract

**Background.** People who trust social media are often described as more populist or more prone to conspiracy beliefs. Trust in social media also goes with trust in everything else. Studies therefore differ in what they hold constant, and sometimes in what they conclude.

**Objective.** To test whether the link between trust in social media and these attitudes is specific to social media, or a by-product of general trust and of the choice of adjustment.

**Methods.** We used eight online samples from seven countries (n = 10,713). Five samples from 2023 served for exploration. We then published a protocol with seven predictions, and digital fingerprints of the two files that hold the tests, before analysing three samples from 2022 (Italy, Greece, Spain); the code itself was released afterwards. We estimated a descriptive link (adjusted for age, gender and education), a conditional link (also adjusted for mean trust in eight other objects), and contrasts with the same conditional link for each of these eight objects. Estimates are differences in standard deviations (SD) between trust of 0 and 10.

**Results.** In the replication, people who trusted social media more were less populist (−0.70 [−0.84, −0.56]), but more populist at equal trust in other objects (+0.24 [0.11, 0.36]). Conspiracy beliefs were higher at equal trust (+0.56 [0.43, 0.70]). Social media exceeded the average of the other objects for both outcomes. By our preset rule they also exceeded each object separately, which we had predicted for conspiracy beliefs but not for populism. These two results are fragile. The advantage over police for conspiracy beliefs (+0.23 [0.01, 0.44]) was no longer detectable without Italy, or in an announced sensitivity analysis (+0.10 [−0.10, 0.31], p = 0.321); the advantage over scientists for populism (+0.20 [0.00, 0.39]) was lost when Italy or Greece was left out. With a second populism scale, the conditional link was again positive in all eight samples, but the descriptive link was close to zero on average.

**Conclusions.** A single coefficient does not say whether trusting social media "goes with" populism. At equal trust in other objects the link is positive on average and larger than for most objects of trust, but it varies across countries, is not shown to be unique to social media, and may not be causal.

**Keywords:** social media; political trust; populist attitudes; conspiracy beliefs; suppression; negative controls; replication

## Introduction

Do people who trust social media hold more populist or more conspiratorial views? The question sounds simple. It has at least two answers, and they can differ in sign.

Research on this topic has mostly asked about use. People who get their news from social media express more belief in some conspiracy theories, and more so when they already tend to see plots behind events [@enders2023use]. Trust matters as well: trust in social media news moderates the link between news use and conspiracy beliefs [@xiao2021], and in an eight-country survey during the COVID-19 pandemic, exposure to digital media went with more conspiracy and misinformation beliefs, and exposure to traditional media with fewer [@coninck2021]. The closest work we know of is a conference abstract on trust in authorities and media in eight countries, including France, Spain, Brazil and Argentina [@thorisdottir2023]. As reported by a search engine (we could not open the page), it finds that active distrust goes with conspiracy beliefs. A systematic review of 496 articles found that digital media go with declining political trust and rising populism, more clearly in established democracies [@lorenzspreen2023]. Populism and conspiracy beliefs are themselves related [@mehl2025], partly through political cynicism [@papaioannou2023], and populism is among the strongest correlates of belief in specific conspiracy theories [@uscinski2022].

This literature meets a difficulty when the predictor is *trust*. Trust comes in bundles. A person who trusts parliament tends to trust the police, scientists, newspapers and social media more than a person who does not. Low institutional trust, in turn, goes with conspiracy beliefs [@adamus2024], and it is close to the core of populism. A person's trust in social media therefore carries two messages: how much this person trusts in general, and how much they trust social media in particular. The first should go with *less* populism, the second perhaps with more. A regression without general trust mixes the two. A regression with it isolates the second, at a price that we discuss below.

Statistically, this is suppression, which cannot be told apart from mediation or confounding by the data alone [@mackinnon2000]. If trust in institutions comes first, adjusting for it removes a confounder. If social media change trust in institutions, adjusting for it removes part of their effect [@zwieten2022] and may also open a spurious path, because the adjusted variable is then a common consequence of social media and of anything else that shapes trust, a collider [@hernan2023]. The choice of adjustment is thus a choice of question. It is rarely presented that way, and coefficients of several variables from one model are often read side by side as if they answered the same question [@westreich2013].

A second difficulty is specificity. Suppose that the conditional link is positive. Is that a fact about social media? With nine positively correlated trust items, the item that is least tied to political institutions may come out positive simply because it is the odd one out. (This would require more than one kind of trust: we show below that a single general factor does not produce such a link.) The natural check is a negative control: run the same analysis where the proposed mechanism does not apply [@lipsitch2010]. If trust in the police or in scientists behaves like trust in social media, an explanation in terms of platforms, algorithms or feeds loses its appeal. Negative controls are neither perfectly sensitive nor perfectly specific [@penning2023], but they are cheap and, in this field, seldom reported.

We ask one question. Is the link between trust in social media and populist or conspiratorial attitudes specific to social media, or produced by general trust and by the choice of adjustment? We make three contributions. We show how much the link depends on the quantity being estimated, and say when each quantity is of interest. We compare social media with eight other objects of trust, and test the differences. We then test the resulting predictions on three further samples, with a protocol made public beforehand. We do not claim to be the first to relate trust and conspiracy beliefs across countries.

## Methods

### Data

All data come from one research programme on populism, deposited on Zenodo under a CC BY 4.0 licence. The *exploration* samples were collected by YouGov in 2023 in France, Spain, Poland, Brazil and Argentina [@olivas_fr; @olivas_es; @olivas_pl; @olivas_br; @olivas_ar]. The *replication* samples were collected by Qualtrics between 23 March and 5 April 2022 in Italy, Greece and Spain [@olivas_south]. Spain therefore appears twice, with different people, firms and years. All are online samples from commercial panels, not probability samples. YouGov supplied weights; the Qualtrics files have none.

We kept respondents aged 18 or over with a valid answer to every variable of the main model. The final samples hold 7,494 and 3,219 people (Table 1).

### Measures

*Trust.* "How much do you personally trust…?", from 0 (not at all) to 10 (completely), for nine objects: the national parliament, the justice system, the police, politicians, political parties, the European Union, scientists, traditional media, and social media ("Facebook, Twitter, Instagram, etc."). The questionnaires measure trust in social media. They do not measure use.

*Conspiracy beliefs.* The mean of two statements rated from 1 to 5: certain viruses or diseases spread through the deliberate, concealed efforts of some organisations; secret organisations have great influence over political decisions.

*Populist attitudes.* The mean of four statements rated from 1 to 5: the elites are enemies of the people; the powerful will never be on the side of the people; the system is rotten and needs replacing; politicians are immoral and unfair. This short scale centres on anti-elitism. The same questionnaires contain eight further statements that the codebook attributes to Akkerman and colleagues [@akkerman2014] (for instance, "The people, and not politicians, should make our most important policy decisions"). We added this second scale after the replication, as an exploratory check.

*Covariates.* Age, age squared, gender and education (categories). Sensitivity analyses add left-right position and the tendency to agree, measured by mean agreement with seven moderate, pluralist statements.

| Sample | n | Mean age | 45 or over (%) | Women (%) | Trust in social media | Trust in other objects | Conspiracy | Populism | α conspiracy | α populism | α trust |
| -------------- | ---------: | --------: | --------: | ---------: | ----------: | -----------: | --------------: | ------------: | --------------: | ------------: | ---------: |
| France | 1,537 | 49.6 | 59 | 52 | 3.0 | 4.4 | 3.0 | 3.5 | 0.72 | 0.81 | 0.91 |
| Spain 2023 | 1,553 | 49.2 | 60 | 52 | 3.4 | 4.7 | 3.3 | 3.5 | 0.60 | 0.70 | 0.86 |
| Poland | 1,394 | 48.4 | 56 | 52 | 4.1 | 4.0 | 3.3 | 3.5 | 0.74 | 0.68 | 0.86 |
| Brazil | 1,504 | 42.3 | 42 | 51 | 4.5 | 4.2 | 3.4 | 3.6 | 0.54 | 0.67 | 0.87 |
| Argentina | 1,506 | 44.1 | 45 | 51 | 4.4 | 4.0 | 3.4 | 3.6 | 0.60 | 0.56 | 0.85 |
| Italy | 1,079 | n/a | 57 | 54 | 4.0 | 4.6 | 3.0 | 3.6 | 0.76 | 0.80 | 0.91 |
| Greece | 1,061 | n/a | 55 | 50 | 3.9 | 4.1 | 3.2 | 3.8 | 0.75 | 0.83 | 0.91 |
| Spain 2022 | 1,079 | n/a | 53 | 51 | 4.3 | 4.8 | 3.2 | 3.6 | 0.66 | 0.73 | 0.86 |

: **Table 1.** Samples. Means are weighted where weights exist. The 2022 files hold the rank of each age, not years, so no mean age is given; the share aged 45 or over comes from the supplied age groups. Trust from 0 to 10, attitudes from 1 to 5. α: Cronbach's alpha (trust: the eight objects other than social media).

### Three quantities

For each sample and outcome we estimated linear regressions with heteroskedasticity-robust standard errors. All coefficients are expressed in SD of the outcome for a ten-point difference in trust, that is, between the two ends of the scale.

1. The **descriptive** link adjusts for age, gender and education. It answers: are people who trust social media more populist than comparable people who do not? It suits profiling, description and prediction from this single item.

2. The **conditional** link also adjusts for mean trust in the eight other objects. It answers: among people with the same trust in everything else, do those who trust social media more hold different views? It suits questions about *relative* trust. It estimates a direct effect only under strong assumptions.

3. The **specific** link is the conditional coefficient of social media minus that of another object, computed in the same way with its own eight others. It answers: is there anything about social media that is not true of, say, the police? We compare with each object and with their average.

The third quantity compares coefficients of two different models fitted to the same people. We obtained its standard error from the influence functions of both models, which accounts for their covariance; it agreed with a bootstrap.

### Exploration

On the 2023 samples we freely examined: the exact decomposition of the change in coefficient when trust items are added [@gelbach2016], with confidence intervals; a multigroup confirmatory factor analysis; a latent-variable version of the main analysis; products and curvature; sensitivity to an omitted factor [@cinelli2020]; and a specification curve crossing outcome, trust adjustment, covariates, weights and exclusions. Such multiverse analyses help only if the options are listed openly [@short2025]; ours are in the supplement.

We also compared two causal stories that reproduce the observed correlations *exactly*. In world A (suppression), general trust influences both trust in social media and the attitude, and the conditional link is a direct link. In world B (collision), trust in social media influences trust in other objects, a hidden factor influences both trust in other objects and the attitude, and there is no direct link at all. For each sample we computed how strong the hidden factor would have to be, and whether world B is compatible with one sign restriction: trust in institutions does not *increase* the attitude. We judge this on a bootstrap interval for the effect that world B requires, not on its point estimate alone.

### Public protocol and replication

Preregistration is harder with existing data, because authors may already know them [@baldwin2022]. We proceeded as follows. After exploration, we published the hypotheses, decision rules and analysis plan in the project repository (commit `9343c28`, 25 December 2026, 10:09 UTC). Only then did we compute any association in the replication data. The code was *not* public at that point. The protocol contains the SHA-256 fingerprints of the two files that hold the estimators and the decision rules; these files were released afterwards, and anyone can check that they match. The two files import two others that were not fingerprinted: `analyse.py`, which had been public since the previous day and has not changed since, and `config.py`, to which we later added the names of the replication files and the items of the second populism scale. The file that prepares the replication data was not fingerprinted either. Before that commit we had read the codebook. An automated reviewer of the project, another instance of the same AI system, had downloaded the files and reported column names and sample size; it declared that it had computed no association, and its saved scripts contain none. This cannot be proven from outside, and a repository commit is weaker than an independent registry.

The protocol made seven predictions (Table 2). H1 to H5 were judged on the precision-weighted average of the three samples, with Holm's correction [@aickin1996], and required the predicted direction in at least two samples and no significant opposite result. H6 stated that for conspiracy beliefs social media exceed *each* of the eight objects; all eight contrasts had to be positive at p < 0.05, which needs no further correction. H7 predicted that this would *fail* for populism, because scientists had come close in the exploration. The precision-weighted average speaks only about these samples. For generalisation we report random-effects estimates (Paule-Mandel variance [@paule1982]) with Hartung-Knapp intervals, which behave better than standard ones when samples are few [@inthout2014], and in the modified form that prevents them from becoming too narrow [@rover2015]. With three samples such intervals are very wide, as the protocol noted.

Expected power was at least 87% for H1 to H5, but only 56% to 74% for H6 and 28% to 43% for H7 (supplement, S2).

### Deviations from the protocol

There were four. (1) The age variable, described as years in the codebook, turned out to hold the *rank* of each recorded age within a file. We added a constant so that the lowest rank is 18. This does not turn ranks into years, so we repeated the analysis with the age groups also supplied, with the same verdicts. (2) The code 99 for gender or education, absent from the codebook, was treated as out of scale, which excluded 27 people under the protocol's own rule. (3) The second populism scale and the split by age (by age group in 2022) were not announced and are exploratory. (4) The analyses of fragility reported below (leaving out one sample, Holm's correction over all seven tests, intervals for world B, the one-factor benchmark, merging the two Spanish samples) were added after review, once the results were known. The two fingerprinted files were not changed.

## Results

### The link depends on the quantity

In the exploration, trust in social media went with *less* populism descriptively (−0.28 [−0.41, −0.15]) and *more* populism conditionally (+0.40 [0.13, 0.66]). For conspiracy beliefs, the descriptive link was near zero on average and varied in sign (+0.05 [−0.31, 0.41]), while the conditional link was positive but uneven (+0.50 [−0.04, 1.03]).

The replication confirmed this pattern (Table 2, Figure 1). H1, H2 and H3 were confirmed, with the predicted direction in all three samples. Across the eight samples, the average link with populism was −0.43 [−0.63, −0.22] descriptively and +0.34 [0.18, 0.49] conditionally. The point estimate changed sign in every sample, but both intervals excluded zero in only 4 of 8 (France, Poland, Greece and Spain 2022). For conspiracy beliefs there was no change of sign on average: the link went from −0.01 [−0.22, 0.20] to +0.52 [0.22, 0.81]. Conditional links varied across samples (I² = 64% and 89%). For conspiracy beliefs they ranged from +0.03 in Argentina to +1.17 in France, and the interval for populism included zero in Brazil and Italy. Prediction intervals, which say what to expect in a new sample, included zero for both outcomes: −0.05 to 0.73 for populism and −0.34 to 1.38 for conspiracy beliefs. A positive average is thus not a promise for the next country. Counting Spain once, with its two samples merged, changed little (+0.33 [0.17, 0.48] and +0.51 [0.16, 0.86]).

![Figure 1. Descriptive and conditional links between trust in social media and two attitudes.](figures/figure1_sign.png)

| Prediction | Estimate [95% CI] | p | Hartung-Knapp 95% CI | Verdict |
| ------------------------------ | ------------------------------: | -----------: | ------------------: | -------------: |
| H1. Populism, conditional > 0 | +0.24 [0.11, 0.36] | < 0.001 | [−0.03, 0.51] | confirmed |
| H2. Conspiracy, conditional > 0 | +0.56 [0.43, 0.70] | < 0.001 | [−0.04, 1.15] | confirmed |
| H3. Populism, descriptive < 0 | −0.70 [−0.84, −0.56] | < 0.001 | [−1.14, −0.27] | confirmed |
| H4. Conspiracy, above the mean of the eight | +0.94 [0.77, 1.10] | < 0.001 | [0.25, 1.59] | confirmed |
| H5. Populism, above the mean of the eight | +0.76 [0.61, 0.91] | < 0.001 | [0.43, 1.09] | confirmed |
| H6. Conspiracy, above each of the eight | +0.23 [0.01, 0.44] (police) | 0.040 | [−1.19, 1.66] | confirmed |
| H7. Populism, *not* above each of the eight | +0.20 [0.00, 0.39] (scientists) | 0.048 | [−0.23, 0.63] | refuted |

: **Table 2.** The seven public predictions and their outcome in Italy, Greece and Spain 2022. Estimates are precision-weighted averages. For H6 and H7 the least favourable of the eight contrasts is shown. p-values for H1 to H5 are Holm-corrected. The Hartung-Knapp interval is the one relevant to other populations. Verdicts follow the preset rule; with Holm's correction over all seven tests, p = 0.080 for both H6 and H7.

### Where the change comes from

Adding the eight other trust items moved the populism coefficient by +0.81 SD on average. The three political objects (parliament, parties, politicians) accounted for +0.52 and the five others for +0.28. For conspiracy beliefs the shares were +0.21 and +0.30.

This matters for populism. Distrust of politicians is nearly part of the definition of the outcome, so adjusting for it partly adjusts for the outcome itself. The conditional link nevertheless remained when we dropped the item on immoral politicians (+0.32 [0.15, 0.49]). When we adjusted only for the five non-political objects, the median estimate fell to +0.12 and 79% of specifications were positive.

### Are social media special?

On average, yes. Social media had the most positive conditional link of the nine objects for both outcomes (Figure 2). They exceeded the mean of the eight others by +0.74 [0.55, 0.93] for populism and +0.78 [0.41, 1.15] for conspiracy beliefs, positively in all eight samples. H4 and H5 were confirmed.

![Figure 2. The same conditional regression for nine objects of trust.](figures/figure2_placebos.png)

Against each object separately, the answer is much less clear. H6 was confirmed by the preset rule: for conspiracy beliefs, all eight contrasts were positive and significant in the replication average. But the closest one, police, passed narrowly (+0.23 [0.01, 0.44], p = 0.040), and we do not consider it established. It rests on very different samples (I² = 88%): large in Italy (+0.80 [0.41, 1.19]), reversed in Greece (−0.35 [−0.72, 0.03]). Without Italy it vanished (−0.03 [−0.29, 0.23], p = 0.813). It also failed in a sensitivity analysis announced in the protocol, where all nine trust items enter one regression (+0.10 [−0.10, 0.31], p = 0.321). It is uninformative about other countries (Hartung-Knapp interval −1.19 to 1.66). And it fell just short of significance when we adjusted for the tendency to agree (+0.21 [−0.01, 0.43]).

H7 was *refuted*. We had predicted that social media would not exceed every object for populism. In the replication they did, by the same rule and just as narrowly: the contrast with scientists was +0.20 [0.00, 0.39], p = 0.048. It held in the announced sensitivity analysis with nine items in one regression (+0.22 [0.02, 0.41], p = 0.028), and the three samples showed no detectable heterogeneity (I² = 0%). But it was no longer significant without Greece (+0.12 [−0.15, 0.38], p = 0.382) or without Italy (+0.21 [−0.03, 0.45], p = 0.090), nor without the item on immoral politicians (+0.15 [−0.05, 0.36]). With Holm's correction over all seven tests, a stricter standard than the one we had set, neither H6 nor H7 would pass (both p = 0.080). Across all eight samples, the random-effects contrasts with the closest object included zero for both outcomes: +0.17 [−0.12, 0.45] for scientists and +0.29 [−0.16, 0.75] for police (Figure 3).

![Figure 3. Social media compared with each other object, in the exploration and in the replication.](figures/figure3_contrasts.png)

Averages hide the main point, which is variation. Within samples and with Holm's correction, social media exceeded all eight objects in 3 of 8 samples for conspiracy beliefs (France, Spain 2023, Italy) and in 2 of 8 for populism (France and Greece). In Argentina, trust in scientists had a *stronger* positive link with populism than trust in social media (contrast −0.44 [−0.76, −0.13]).

### Interaction with general trust

The link with social media was stronger among people with higher trust in the other objects. This is tempting to interpret, but it is not peculiar to social media. In the exploration, most other objects showed the same product with general trust. We had announced that the replication would show it too for at least five of the eight others. That held for conspiracy beliefs, not for populism, where products were small for nearly all objects, including social media (+0.05 [−0.01, 0.10]). With squared terms in the model, which the data favour in most samples, most products shrank; that of social media then stood out from the average of the others for populism (+0.11 [0.04, 0.17]), not clearly for conspiracy beliefs (+0.06 [−0.02, 0.14]). We draw no substantive conclusion from an interaction that depends this much on functional form.

### Would a single trust factor produce this link?

Perhaps adjusting for noisy trust items is enough to create a positive link. We checked. If the nine trust items and the attitude shared a single common factor, the conditional link of social media would be slightly *negative*: −0.15 to −0.03 across the 16 combinations of sample and outcome, against 0.03 to 1.17 observed. The positive link is therefore not a mechanical product of adjustment for one general disposition to trust. With two factors the implied link ranged from −0.20 to 0.22: in most samples it stayed far below the observed one, but in Argentina it reproduced it. The one-factor model fits imperfectly, so this is a benchmark, not a test.

### Suppression or collision?

Worlds A and B reproduce the observed correlations equally well in all 16 combinations of sample and outcome. For populism, world B, in which social media have no direct link at all, was compatible with our sign restriction in all eight samples. It would require a hidden factor whose correlation with trust in other objects and with populism, *given trust in social media*, is 0.29 to 0.56 on each side. For conspiracy beliefs, only France clearly violated the restriction: there, trust in institutions would have to raise conspiracy beliefs by +0.26 [0.14, 0.40] SD per SD. In Spain 2023, Brazil and Spain 2022 the required effect was positive but its interval included zero. In the 4 other samples it was negative, as world B needs. We therefore cannot exclude, for either outcome, that the conditional link is an artefact of conditioning on trust, except for conspiracy beliefs in France.

### Measurement and robustness

The attitude scales were short, and their reliability was modest (α from 0.54 to 0.76 for conspiracy beliefs and 0.56 to 0.83 for populism). This matters, because imperfectly measured controls can make a redundant predictor look useful [@westfall2016]. A latent-variable model, which corrects the attitudes and general trust for unreliability, did not remove the conditional links but enlarged them: +0.61 [0.39, 0.84] for populism and +0.69 [0.32, 1.06] for conspiracy beliefs. It cannot correct the single item on social media.

Across the eight samples, equal loadings were tolerable (ΔCFI = −0.007) but equal intercepts were not (ΔCFI = −0.047), and overall fit was mediocre (CFI = 0.903). Links can be compared with caution; country means cannot, and we do not compare them. Usual cut-offs for such changes themselves depend on the quality of the items [@kang2016].

In the specification curve (Figure 4), the analytic choice that mattered most was the adjustment for other trust. Without it, 7% of 640 specifications were positive and 67% significantly negative. With it, 87% of 2,560 were positive and 47% significantly so. For conspiracy beliefs the adjusted share was 92%. Weights, exclusion of identical answers, left-right position and agreement tendency changed the average link little.

![Figure 4. Specification curve, with and without adjustment for trust in other objects.](figures/figure4_specifications.png)

The choice of populism scale also mattered, for the descriptive link. With the second, eight-item populism scale, the conditional link was again positive in all eight samples (+0.45 [0.29, 0.62]), and social media again exceeded the mean of the others (+0.79 [0.52, 1.05]). But the descriptive link was close to zero (−0.07 [−0.23, 0.08]) and negative in 6 of 8 samples. In the replication samples alone it was negative (−0.20 [−0.35, −0.06]). A clear change of sign on average thus belongs to the anti-elitist scale. What generalises is a shift upwards once other trust is held constant.

## Discussion

Two studies could use these data, report opposite links between trust in social media and populism, and both be right. The first would describe who trusts social media. The second would compare people who trust everything else equally. In every sample, moving from one to the other raised the coefficient. For our main populism scale the average went from negative to positive; for conspiracy beliefs, from zero to positive.

**Which quantity, when?** To describe the audience that trusts social media, or to predict attitudes from that one answer, the descriptive link is the right one, and it gives no support to the image of the trusting user as a populist. To ask what distinguishes trust in social media from trust at large, the conditional link is needed, and it is positive on average. To claim something about social media *as such*, neither is enough: one also needs to show that other objects of trust do not behave in the same way. Reporting the first two together costs one line in a table. We suggest that studies of trust in any single source report both, state which question they answer, and add at least one placebo object.

**How special are social media?** They stand out from the average object of trust, with a positive difference in every sample. This is not surprising in one respect: parliament, parties and politicians are what populists reject. The harder comparison is with objects outside politics. There, social media stood out narrowly in the replication, and this depended on which samples and which regression were used. Trust in scientists, high in most countries of the world [@cologna2025], had a positive conditional link with populism in several samples, and trust in the police had one with conspiracy beliefs. An explanation based on what platforms do should also say why scientists and police sometimes show the same pattern. One that needs no platform is available: people who reject political elites may retain, or shift, their trust to whatever they see as outside those elites. We did not test this explanation.

**Is the conditional link causal?** We do not know. A pure collision story can be set aside only for conspiracy beliefs in France, where it would need trust in institutions to foster them. Everywhere else it needs a hidden factor, often of moderate strength, and candidates exist, such as political cynicism [@papaioannou2023] or life circumstances. The direction is also open: people may come to trust social media because these host views they already hold. Longitudinal evidence on institutional trust and conspiracy beliefs points to stable differences between people rather than changes within them [@adamus2026]. The present data, one measurement per person, cannot do better.

**What the replication adds.** By the preset rules, six of our seven predictions held and the seventh failed. H1 to H5 are solid in these samples: none depended on a single one. The two tests of strict specificity are not. Both gave p-values just under 0.05 with limited power, both could be undone by removing one sample, and the one on conspiracy beliefs failed in one of our own announced checks. We keep the verdicts because the rule was set in advance, but we would not build on them. Whether social media exceed their closest rival remains an open question.

### Limitations

First, trust is not use. These results say nothing about time spent on social media or exposure to content, and "social media" lumps together very different platforms. Second, these are opt-in online samples. Such sources differ substantially in representativeness and response validity [@stagnaro2026]; people who join online panels may trust digital sources differently, and the 2022 samples have no weights. Third, seven countries are few, and they were not sampled at random. Heterogeneity was large, conspiracy beliefs are known to vary with national context [@hornsey2022], and we did not try to explain differences between countries. Fourth, the outcomes rest on two and four items, mostly worded in one direction. Conspiracy beliefs measured by two broad statements are not belief in specific theories, whose correlates can vary with politics and country [@imhoff2022]. The change in the descriptive link with a second scale echoes evidence that two populism scales can behave differently across countries [@manunta2027]. Fifth, all trust items were asked in one battery, so shared response styles inflate their correlations; the adjustment for agreement tendency and the exclusion of identical answers address this only partly. Sixth, all samples come from one research programme, and the replication is thus not independent in its instruments. Seventh, our protocol was public before the analysis but not deposited in an independent registry, the code was released only afterwards, with fingerprints for two files, and the data already existed. Eighth, age in the replication files is a rank; analyses with age groups gave the same verdicts.

### Conclusion

Whether trust in social media goes with populism depends on what is held constant. At equal trust in other objects, those who trust social media more hold, on average, more populist and more conspiratorial views, beyond the level seen for most objects of trust. We have not shown that this is unique to social media, and it is not evidence that social media cause these views. A claim about social media should show the descriptive link, the conditional link, and at least one object of trust for which the same story makes no sense.

## Data and code availability

The survey data are public under CC BY 4.0 [@olivas_fr; @olivas_es; @olivas_pl; @olivas_br; @olivas_ar; @olivas_south]. The derived tables, code, tests, protocol and all results are at <https://github.com/nicolleremanto/reseaux-sociaux-et-vote>. `make article` regenerates every table, figure and number in this article.

## Ethics

This is a secondary analysis of public, anonymous survey data. We had no contact with participants. Ethical approval of the original surveys is a matter for the depositing team [to be checked by the author against the original project].

## Author contributions

[To be completed by the human author.]

## Conflicts of interest

[To be completed by the human author.]

## Funding

[To be completed by the human author.]

## Declaration on the use of artificial intelligence

The analysis plan, code, analyses, figures and text of this article were produced with the assistance of Claude (Anthropic), under the direction of the human author. For most references the system read the abstract, not the full text, and a program checked the entry against PubMed; four were known only through search results. The file `article/references_lues.csv` lists what was read for each; numbers in the text are generated from the result files. [To be completed by the human author: extent of human review, verification carried out, and acceptance of responsibility for the content.]

## References
