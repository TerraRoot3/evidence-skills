# Adult food security and blood-pressure control · NHANES example

How does uncontrolled measured blood pressure differ by food security among U.S. adults taking antihypertensive medication? This teaching case uses separate NHANES samples from August 2021–August 2023 and 2017–March 2020. Review the [frozen protocol](protocol.json) and the [CDC file and codebook manifest](sources.json).

## Inspect the outputs

| Artifact | What it contains |
| --- | --- |
| [Evidence table](reference/evidence-table.md) and [search record](reference/evidence.json) | PubMed query, candidate metadata and three purposive background citations |
| [Analysis output](reference/analysis.json) | Cohort flow, survey-weighted estimates and sensitivity analyses |
| [Table 1](reference/table-1.csv), [Table 2](reference/table-2.csv) and [forest plot](reference/forest-plot.png) | Survey-weighted characteristics, adjusted estimates and 95% intervals |
| [Manuscript draft](reference/manuscript.md) | Reproducible Markdown draft with real numbers and references |
| [Automated audit](reference/audit.json) and [independent calculation](reference/independent-analysis.json) | File consistency checks, an independent cohort and point-estimate calculation, and remaining author declarations |

## Reproduce

From the checkout root, create the Python environment described in the [quick start](../../README.md#quick-start). These commands write to the ignored `.work/` directory. Downloaded participant files remain local.

```sh
# Full run: live PubMed search and verified CDC component downloads
python -m evidence_skills demo --raw .work/nhanes/raw --directory .work/nhanes/output

# Independently refit the main models and cross-check the survey variance
python examples/nhanes/verify_analysis.py --raw .work/nhanes/raw --results .work/nhanes/output/analysis.json

# Regenerate the draft, tables and figure from the included aggregates, offline
python -m evidence_skills replay --directory .work/replay
python -m evidence_skills audit --directory .work/replay
```

The [discovery query](protocol.json) is recorded with its result count and retrieved candidates. Background citations are selected anchors, so the workflow is suitable for demonstrating traceability. It does not supply a systematic review. NCHS file versions are verified by SHA-256 before the analysis. A changed source file or protocol requires explicit review and revalidation.

The model uses the cycle-specific MEC exam weight, design strata and PSUs. A survey-weighted model estimates standardized probabilities within each treated domain. The primary contrast is insecure minus secure, in percentage points. The independently implemented score-based fit reconstructs the cohort and checks the two point estimates. A Taylor linearization comparison checks whether the jackknife standard errors are in the expected range.

The two confidence intervals include zero. The example uses a cross-sectional, complete-case design and conditions on reported medication use. It cannot identify causal effects or a statistically established change between cycles. Ethics determination, authorship, funding and conflicts remain for the researcher to complete.
