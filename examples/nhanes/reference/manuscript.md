# Adult food security and uncontrolled blood pressure among U.S. adults taking antihypertensive medication

*NHANES public-data teaching manuscript. Draft for researcher review.*

## Abstract

**Objective.** Among U.S. adults reporting current antihypertensive medication use, how does uncontrolled measured blood pressure differ by adult food security?

**Design.** Repeated cross-sectional analysis of two separate NHANES survey periods. Estimates are adjusted standardized differences in uncontrolled blood pressure among medication users.

**Results.** In 2021–2023, 5,646 adults met the complete-case criteria. Of 3,029 adults in the hypertension domain, 1,737 reported current antihypertensive medication use and 1,008 had uncontrolled measured blood pressure. The adjusted difference was 1.18 percentage points (95% CI -5.72 to 8.09). In 2017–March 2020, 7,446 adults met the complete-case criteria. Of 4,025 adults in the hypertension domain, 2,176 reported current antihypertensive medication use and 1,325 had uncontrolled measured blood pressure. The adjusted difference was 6.55 percentage points (95% CI -1.74 to 14.84).

**Conclusion.** Both intervals included zero. These estimates leave a range of differences compatible with the data.

## Introduction

Food access and hypertension care intersect in observational studies and intervention research. An NHANES study examined unmet social needs and blood-pressure control [41233982]. A study in the Eastern Caribbean evaluated food insecurity and hypertension [40323907], and a randomized trial evaluated food-resource interventions [41082188]. Those designs and exposures motivate the survey question while addressing different estimands.

## Methods

**Participants.** Examined adults age 18 or older, excluding known pregnancy, with at least two paired oscillometric blood-pressure readings and complete exposure and medication status. The hypertension domain includes participants reporting current medication or meeting the measured blood-pressure threshold.

**Exposure and outcome.** Adult food security code FSDAD: high or marginal (1/2) versus low or very low (3/4). Mean paired systolic pressure at least 130 mm Hg or mean paired diastolic pressure at least 80 mm Hg among current antihypertensive medication users. Medication status uses cycle-specific questionnaire skip logic. Analyses use complete cases.

**Analysis.** Difference in survey-weighted standardized probabilities (food insecure minus food secure), in percentage points. Weighted logistic models standardize predictions over the covariate distribution of the treated domain. Adjustment uses age bands 18–39, 40–64 and 65+, recorded sex and NHANES race and Hispanic origin categories. Separate survey cycles; MEC exam weights WTMEC2YR and WTMECPRP respectively; SDMVSTRA and SDMVPSU; stratified delete-one-PSU jackknife and t intervals. Model fits and standardization are repeated in each replicate. Sensitivity analyses examine 140/90 outcome threshold, at least one pair, exactly three pairs, full security vs low/very low, education and poverty-income ratio in age 20+ complete cases, demographic model on that same subsample.

## Results

In 2021–2023, 5,646 adults met the complete-case criteria. Of 3,029 adults in the hypertension domain, 1,737 reported current antihypertensive medication use and 1,008 had uncontrolled measured blood pressure. The adjusted difference was 1.18 percentage points (95% CI -5.72 to 8.09).

In 2017–March 2020, 7,446 adults met the complete-case criteria. Of 4,025 adults in the hypertension domain, 2,176 reported current antihypertensive medication use and 1,325 had uncontrolled measured blood pressure. The adjusted difference was 6.55 percentage points (95% CI -1.74 to 14.84).

[Table 1](table-1.csv) gives survey-weighted characteristics. [Table 2](table-2.csv) gives both standardized probabilities and their adjusted contrast. The forest plot and the full sensitivity results are generated from [analysis.json](analysis.json).

## Discussion

The comparison-period point estimate was larger than the recent-period estimate. The cycles were modeled separately and their contrast was not tested. Sample selection into treatment, incomplete information on medication and adherence, self-reported food security, complete-case selection, residual confounding and the cross-sectional design limit interpretation. Demographic adjustment does not resolve these limitations. The survey contrasts describe associations among current medication users.

## Conclusion

The estimates are imprecise in both periods. A follow-up analysis would need a separately reviewed plan addressing missingness, measurement and selection.

## Data availability and declarations

Public-use component files and codebooks are linked in the [CDC source manifest](../sources.json). The repository distributes aggregate outputs. Author list, institutional ethics determination, funding and conflicts of interest are pending researcher completion.

## References

- [41233982] Hypertension in Young Adults: Social Determinants of Prevalence, Awareness, Treatment, and Control. American journal of hypertension. 2026 [PubMed](https://pubmed.ncbi.nlm.nih.gov/41233982/).
- [40323907] Food insecurity and hypertension prevalence, awareness, and control in the Eastern Caribbean Health Outcomes Research Network Study. PLOS global public health. 2025 [PubMed](https://pubmed.ncbi.nlm.nih.gov/40323907/).
- [41082188] Food Insecurity Interventions to Improve Blood Pressure: The Healthy Food First Factorial Randomized Clinical Trial. JAMA internal medicine. 2025 [PubMed](https://pubmed.ncbi.nlm.nih.gov/41082188/).
