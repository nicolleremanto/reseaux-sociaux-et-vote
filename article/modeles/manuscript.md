---
title: "Trust in social media, populist attitudes and conspiracy beliefs: the link depends on what is held constant"
author: "[Author names]"
bibliography: references.bib
link-citations: true
---

## Abstract

**Background.** People who trust social media are often described as more populist or more prone to conspiracy beliefs. Trust in social media also goes with trust in everything else. Studies therefore differ in what they hold constant, and sometimes in what they conclude.

**Objective.** To test whether the link between trust in social media and these attitudes is specific to social media, or a by-product of general trust and of the choice of adjustment.

**Methods.** We used eight online samples from seven countries (n = {{n(T['description']['n'].sum(), 0)}}). Five samples from 2023 served for exploration. We then published a protocol with seven predictions, and digital fingerprints of the two files that hold the tests, before analysing three samples from 2022 (Italy, Greece, Spain); the code itself was released afterwards. We estimated a descriptive link (adjusted for age, gender and education), a conditional link (also adjusted for mean trust in eight other objects), and contrasts with the same conditional link for each of these eight objects. Estimates are differences in standard deviations (SD) between trust of 0 and 10.

**Results.** In the replication, people who trusted social media more were less populist ({{H('H3')}}), but more populist at equal trust in other objects ({{H('H1')}}). Conspiracy beliefs were higher at equal trust ({{H('H2')}}). Social media exceeded the average of the other objects for both outcomes. By our preset rule they also exceeded each object separately, which we had predicted for conspiracy beliefs but not for populism. These two results are fragile. The advantage over police for conspiracy beliefs ({{H('H6')}}) was no longer detectable without Italy, or in an announced sensitivity analysis ({{C('complot', 'Police')}}); the advantage over scientists for populism ({{H('H7')}}) was lost when Italy or Greece was left out. With a second populism scale, the conditional link was again positive in all eight samples, but the descriptive link was close to zero on average.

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

We kept respondents aged 18 or over with a valid answer to every variable of the main model. The final samples hold {{n(T['description'].set_index('pays').loc[EXPLORATION, 'n'].sum(), 0)}} and {{n(T['description'].set_index('pays').loc[REPLICATION, 'n'].sum(), 0)}} people (Table 1).

### Measures

*Trust.* "How much do you personally trust…?", from 0 (not at all) to 10 (completely), for nine objects: the national parliament, the justice system, the police, politicians, political parties, the European Union, scientists, traditional media, and social media ("Facebook, Twitter, Instagram, etc."). The questionnaires measure trust in social media. They do not measure use.

*Conspiracy beliefs.* The mean of two statements rated from 1 to 5: certain viruses or diseases spread through the deliberate, concealed efforts of some organisations; secret organisations have great influence over political decisions.

*Populist attitudes.* The mean of four statements rated from 1 to 5: the elites are enemies of the people; the powerful will never be on the side of the people; the system is rotten and needs replacing; politicians are immoral and unfair. This short scale centres on anti-elitism. The same questionnaires contain eight further statements that the codebook attributes to Akkerman and colleagues [@akkerman2014] (for instance, "The people, and not politicians, should make our most important policy decisions"). We added this second scale after the replication, as an exploratory check.

*Covariates.* Age, age squared, gender and education (categories). Sensitivity analyses add left-right position and the tendency to agree, measured by mean agreement with seven moderate, pluralist statements.

{{t_echantillons()}}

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

Expected power was at least {{pw('H1', 'H2', 'H3', 'H4', 'H5')}} for H1 to H5, but only {{pw('H6')}} for H6 and {{pw('H7')}} for H7 (supplement, S2).

### Deviations from the protocol

There were four. (1) The age variable, described as years in the codebook, turned out to hold the *rank* of each recorded age within a file. We added a constant so that the lowest rank is 18. This does not turn ranks into years, so we repeated the analysis with the age groups also supplied, with the same verdicts. (2) The code 99 for gender or education, absent from the codebook, was treated as out of scale, which excluded 27 people under the protocol's own rule. (3) The second populism scale and the split by age (by age group in 2022) were not announced and are exploratory. (4) The analyses of fragility reported below (leaving out one sample, Holm's correction over all seven tests, intervals for world B, the one-factor benchmark, merging the two Spanish samples) were added after review, once the results were known. The two fingerprinted files were not changed.

## Results

### The link depends on the quantity

In the exploration, trust in social media went with *less* populism descriptively ({{S('populisme', 'descriptif', 'exploration')}}) and *more* populism conditionally ({{S('populisme', 'conditionnel', 'exploration')}}). For conspiracy beliefs, the descriptive link was near zero on average and varied in sign ({{S('complot', 'descriptif', 'exploration')}}), while the conditional link was positive but uneven ({{S('complot', 'conditionnel', 'exploration')}}).

The replication confirmed this pattern (Table 2, Figure 1). H1, H2 and H3 were confirmed, with the predicted direction in all three samples. Across the eight samples, the average link with populism was {{S('populisme', 'descriptif')}} descriptively and {{S('populisme', 'conditionnel')}} conditionally. The point estimate changed sign in every sample, but both intervals excluded zero in only {{len(nets('populisme'))}} of 8 ({{et(nets('populisme'))}}). For conspiracy beliefs there was no change of sign on average: the link went from {{S('complot', 'descriptif')}} to {{S('complot', 'conditionnel')}}. Conditional links varied across samples (I² = {{n(ligne('matrice_synthese', critere='populisme', quantite='conditionnel', phase='ensemble', libelle='Réseaux sociaux')['i2'], 0)}}% and {{n(ligne('matrice_synthese', critere='complot', quantite='conditionnel', phase='ensemble', libelle='Réseaux sociaux')['i2'], 0)}}%). For conspiracy beliefs they ranged from {{n(ligne('matrice', pays='Argentine', critere='complot', quantite='conditionnel', libelle='Réseaux sociaux')['effet'], 2, True)}} in Argentina to {{n(ligne('matrice', pays='France', critere='complot', quantite='conditionnel', libelle='Réseaux sociaux')['effet'], 2, True)}} in France, and the interval for populism included zero in {{et(touchent_zero('populisme'))}}. Prediction intervals, which say what to expect in a new sample, included zero for both outcomes: {{pred('populisme')}} for populism and {{pred('complot')}} for conspiracy beliefs. A positive average is thus not a promise for the next country. Counting Spain once, with its two samples merged, changed little ({{ic(ligne('sept_pays', critere='populisme', quantite='conditionnel'))}} and {{ic(ligne('sept_pays', critere='complot', quantite='conditionnel'))}}).

![Figure 1. Descriptive and conditional links between trust in social media and two attitudes.](figures/figure1_sign.png)

{{t_verdicts()}}

: **Table 2.** The seven public predictions and their outcome in Italy, Greece and Spain 2022. Estimates are precision-weighted averages. For H6 and H7 the least favourable of the eight contrasts is shown. p-values for H1 to H5 are Holm-corrected. The Hartung-Knapp interval is the one relevant to other populations. Verdicts follow the preset rule; with Holm's correction over all seven tests, p = {{n(ligne('holm_sept', hypothese='H6')['p_holm_sept'], 3)}} for both H6 and H7.

### Where the change comes from

Adding the eight other trust items moved the populism coefficient by {{n(-ligne('decomposition_synthese', critere='populisme', terme='total', phase='ensemble')['effet'], 2, True)}} SD on average. The three political objects (parliament, parties, politicians) accounted for {{n(-ligne('decomposition_synthese', critere='populisme', terme='objets politiques', phase='ensemble')['effet'], 2, True)}} and the five others for {{n(-ligne('decomposition_synthese', critere='populisme', terme='objets non politiques', phase='ensemble')['effet'], 2, True)}}. For conspiracy beliefs the shares were {{n(-ligne('decomposition_synthese', critere='complot', terme='objets politiques', phase='ensemble')['effet'], 2, True)}} and {{n(-ligne('decomposition_synthese', critere='complot', terme='objets non politiques', phase='ensemble')['effet'], 2, True)}}.

This matters for populism. Distrust of politicians is nearly part of the definition of the outcome, so adjusting for it partly adjusts for the outcome itself. The conditional link nevertheless remained when we dropped the item on immoral politicians ({{V('populisme sans « politiciens immoraux »', 'populisme', 'conditionnel')}}). When we adjusted only for the five non-political objects, the median estimate fell to {{n(ligne('specifications_bilan', coupe='institutions', critere='populisme', institutions='cinq non politiques')['mediane'], 2, True)}} and {{n(100 * ligne('specifications_bilan', coupe='institutions', critere='populisme', institutions='cinq non politiques')['positifs'], 0)}}% of specifications were positive.

### Are social media special?

On average, yes. Social media had the most positive conditional link of the nine objects for both outcomes (Figure 2). They exceeded the mean of the eight others by {{D('populisme', 'moyenne des huit autres')}} for populism and {{D('complot', 'moyenne des huit autres')}} for conspiracy beliefs, positively in all eight samples. H4 and H5 were confirmed.

![Figure 2. The same conditional regression for nine objects of trust.](figures/figure2_placebos.png)

Against each object separately, the answer is much less clear. H6 was confirmed by the preset rule: for conspiracy beliefs, all eight contrasts were positive and significant in the replication average. But the closest one, police, passed narrowly ({{H('H6')}}, {{p(ligne('verdicts', hypothese='H6')['p'])}}), and we do not consider it established. It rests on very different samples (I² = {{n(ligne('retrait', hypothese='H6', sans='aucun')['i2'], 0)}}%): large in Italy ({{E('Italie', 'complot', 'Police')}}), reversed in Greece ({{E('Grèce', 'complot', 'Police')}}). Without Italy it vanished ({{R('H6', 'Italie')}}). It also failed in a sensitivity analysis announced in the protocol, where all nine trust items enter one regression ({{C('complot', 'Police')}}). It is uninformative about other countries (Hartung-Knapp interval {{n(ligne('ecarts_synthese', critere='complot', quantite='conditionnel', phase='replication', libelle='Police')['bas'])}} to {{n(ligne('ecarts_synthese', critere='complot', quantite='conditionnel', phase='replication', libelle='Police')['haut'])}}). And it fell just short of significance when we adjusted for the tendency to agree ({{V('à tendance égale à dire oui', 'complot', 'écart : Police', 'replication', True)}}).

H7 was *refuted*. We had predicted that social media would not exceed every object for populism. In the replication they did, by the same rule and just as narrowly: the contrast with scientists was {{H('H7')}}, {{p(ligne('verdicts', hypothese='H7')['p'])}}. It held in the announced sensitivity analysis with nine items in one regression ({{C('populisme', 'Scientifiques')}}), and the three samples showed no detectable heterogeneity (I² = {{n(ligne('retrait', hypothese='H7', sans='aucun')['i2'], 0)}}%). But it was no longer significant without Greece ({{R('H7', 'Grèce')}}) or without Italy ({{R('H7', 'Italie')}}), nor without the item on immoral politicians ({{V('populisme sans « politiciens immoraux »', 'populisme', 'écart : Scientifiques', 'replication', True)}}). With Holm's correction over all seven tests, a stricter standard than the one we had set, neither H6 nor H7 would pass (both p = {{n(ligne('holm_sept', hypothese='H7')['p_holm_sept'], 3)}}). Across all eight samples, the random-effects contrasts with the closest object included zero for both outcomes: {{D('populisme', 'Scientifiques')}} for scientists and {{D('complot', 'Police')}} for police (Figure 3).

![Figure 3. Social media compared with each other object, in the exploration and in the replication.](figures/figure3_contrasts.png)

Averages hide the main point, which is variation. Within samples and with Holm's correction, social media exceeded all eight objects in {{len(uniques('complot'))}} of 8 samples for conspiracy beliefs ({{', '.join(uniques('complot'))}}) and in {{len(uniques('populisme'))}} of 8 for populism ({{' and '.join(uniques('populisme'))}}). In Argentina, trust in scientists had a *stronger* positive link with populism than trust in social media (contrast {{E('Argentine', 'populisme', 'Scientifiques')}}).

### Interaction with general trust

The link with social media was stronger among people with higher trust in the other objects. This is tempting to interpret, but it is not peculiar to social media. In the exploration, most other objects showed the same product with general trust. We had announced that the replication would show it too for at least five of the eight others. That held for conspiracy beliefs, not for populism, where products were small for nearly all objects, including social media ({{ic(ligne('produits_synthese', critere='populisme', modele='simple', phase='replication', libelle='Réseaux sociaux'), True)}}). With squared terms in the model, which the data favour in most samples, most products shrank; that of social media then stood out from the average of the others for populism ({{ic(ligne('produits_ecarts_synthese', critere='populisme', modele='courbe', phase='ensemble'))}}), not clearly for conspiracy beliefs ({{ic(ligne('produits_ecarts_synthese', critere='complot', modele='courbe', phase='ensemble'))}}). We draw no substantive conclusion from an interaction that depends this much on functional form.

### Would a single trust factor produce this link?

Perhaps adjusting for noisy trust items is enough to create a positive link. We checked. If the nine trust items and the attitude shared a single common factor, the conditional link of social media would be slightly *negative*: {{bornes('facteur_unique', 'un_facteur')}} across the 16 combinations of sample and outcome, against {{bornes('facteur_unique', 'observe')}} observed. The positive link is therefore not a mechanical product of adjustment for one general disposition to trust. With two factors the implied link ranged from {{bornes('facteur_unique', 'deux_facteurs')}}: in most samples it stayed far below the observed one, but in Argentina it reproduced it. The one-factor model fits imperfectly, so this is a benchmark, not a test.

### Suppression or collision?

Worlds A and B reproduce the observed correlations equally well in all 16 combinations of sample and outcome. For populism, world B, in which social media have no direct link at all, was compatible with our sign restriction in all eight samples. It would require a hidden factor whose correlation with trust in other objects and with populism, *given trust in social media*, is {{bornes('mondes', 'force_B', critere='populisme')}} on each side. For conspiracy beliefs, only {{et(statuts('complot', 'exclu'))}} clearly violated the restriction: there, trust in institutions would have to raise conspiracy beliefs by {{requis('France', 'complot')}} SD per SD. In {{et(statuts('complot', 'douteux'))}} the required effect was positive but its interval included zero. In the {{len(statuts('complot', 'compatible'))}} other samples it was negative, as world B needs. We therefore cannot exclude, for either outcome, that the conditional link is an artefact of conditioning on trust, except for conspiracy beliefs in France.

### Measurement and robustness

The attitude scales were short, and their reliability was modest (α from {{bornes('fiabilites', 'alpha_complot')}} for conspiracy beliefs and {{bornes('fiabilites', 'alpha_populisme')}} for populism). This matters, because imperfectly measured controls can make a redundant predictor look useful [@westfall2016]. A latent-variable model, which corrects the attitudes and general trust for unreliability, did not remove the conditional links but enlarged them: {{ic(ligne('latent_synthese', critere='populisme', quantite='conditionnel', phase='ensemble'))}} for populism and {{ic(ligne('latent_synthese', critere='complot', quantite='conditionnel', phase='ensemble'))}} for conspiracy beliefs. It cannot correct the single item on social media.

Across the eight samples, equal loadings were tolerable (ΔCFI = {{n(ligne('invariance', phase='ensemble', structure='trois facteurs', modele='charges')['delta_cfi'], 3)}}) but equal intercepts were not (ΔCFI = {{n(ligne('invariance', phase='ensemble', structure='trois facteurs', modele='constantes')['delta_cfi'], 3)}}), and overall fit was mediocre (CFI = {{n(ligne('invariance', phase='ensemble', structure='trois facteurs', modele='configural')['cfi'], 3)}}). Links can be compared with caution; country means cannot, and we do not compare them. Usual cut-offs for such changes themselves depend on the quality of the items [@kang2016].

In the specification curve (Figure 4), the analytic choice that mattered most was the adjustment for other trust. Without it, {{spec('populisme', False, 'positifs')}} of {{spec('populisme', False, 'n')}} specifications were positive and {{spec('populisme', False, 'sig_neg')}} significantly negative. With it, {{spec('populisme', True, 'positifs')}} of {{spec('populisme', True, 'n')}} were positive and {{spec('populisme', True, 'sig_pos')}} significantly so. For conspiracy beliefs the adjusted share was {{spec('complot', True, 'positifs')}}. Weights, exclusion of identical answers, left-right position and agreement tendency changed the average link little.

![Figure 4. Specification curve, with and without adjustment for trust in other objects.](figures/figure4_specifications.png)

The choice of populism scale also mattered, for the descriptive link. With the second, eight-item populism scale, the conditional link was again positive in all eight samples ({{V('populisme selon Akkerman', 'populisme', 'conditionnel')}}), and social media again exceeded the mean of the others ({{V('populisme selon Akkerman', 'populisme', 'écart : moyenne des huit autres')}}). But the descriptive link was close to zero ({{V('populisme selon Akkerman', 'populisme', 'descriptif')}}) and negative in {{8 - int(ligne('variantes_synthese', variante='populisme selon Akkerman', critere='populisme', quantite='descriptif', phase='ensemble')['positifs'])}} of 8 samples. In the replication samples alone it was negative ({{V('populisme selon Akkerman', 'populisme', 'descriptif', 'replication', True)}}). A clear change of sign on average thus belongs to the anti-elitist scale. What generalises is a shift upwards once other trust is held constant.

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
