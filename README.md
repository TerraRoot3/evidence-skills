# Evidence Skills

19 Agent Skills for finding biomedical evidence, planning studies, running reproducible analyses, and drafting manuscripts.

> **Prefer a web workspace? [Use RigorMed directly](https://rigormed.com/?utm_source=github&utm_medium=readme&utm_campaign=evidence_skills)** — search literature, analyze public data and draft research in your browser. No Skills to install.

English · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md)

| RigorMed homepage | RigorMed research workspace |
| --- | --- |
| [![RigorMed homepage](assets/rigormed-homepage.png)](assets/rigormed-homepage.png) | [![RigorMed research workspace](assets/rigormed-workspace.png)](assets/rigormed-workspace.png) |

## Quick start

Use Python 3.12–3.14. Install one Skill into the project, then open that project in Codex and ask for the Skill by name. For another client that supports Agent Skills, follow its instructions for importing the individual Skill folder.

```sh
git clone https://github.com/TerraRoot3/evidence-skills.git
cd evidence-skills
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m evidence_skills.install search-pubmed-evidence
```

> Use $search-pubmed-evidence to find evidence on food insecurity and hypertension. Record each PMID and its source, and say which results have accessible abstracts.

## Reproduce the NHANES example

The worked example uses PubMed and CDC public-use data to estimate the association between adult food security and uncontrolled blood pressure among medication users. The run generates an evidence table, a frozen-plan survey analysis, tables, a forest plot, a Markdown draft and a consistency audit.

[![Preview of the example evidence, forest plot and manuscript results](assets/nhanes-workflow.png)](examples/nhanes/README.md)

[Reproduction guide](examples/nhanes/README.md) · [Evidence table](examples/nhanes/reference/evidence-table.md) · [Forest plot](examples/nhanes/reference/forest-plot.png) · [Manuscript draft](examples/nhanes/reference/manuscript.md) · [Audit](examples/nhanes/reference/audit.json)

```sh
python -m evidence_skills demo
```

This is a reproducible teaching case using a question-specific draft template. The example preserves confidence intervals and unresolved author declarations for review.

## Skill directory

| Skill | What you get |
| --- | --- |
| [search-pubmed-evidence](skills/search-pubmed-evidence/SKILL.md) | PubMed query, verified PMIDs and access level |
| [search-clinical-trials](skills/search-clinical-trials/SKILL.md) | ClinicalTrials.gov identifiers, outcomes and posted-results status |
| [retrieve-open-medical-full-text](skills/retrieve-open-medical-full-text/SKILL.md) | Open JATS full text and source locations |
| [synthesize-medical-evidence](skills/synthesize-medical-evidence/SKILL.md) | Evidence matrix, disagreements and gaps |
| [discover-public-medical-data](skills/discover-public-medical-data/SKILL.md) | Official datasets, components, cycles and weights |
| [assess-study-feasibility](skills/assess-study-feasibility/SKILL.md) | Feasibility decision and blockers |
| [select-research-topic](skills/select-research-topic/SKILL.md) | Candidate comparison and decision record |
| [check-ethics-readiness](skills/check-ethics-readiness/SKILL.md) | Ethics, access and disclosure checklist |
| [draft-survey-association-protocol](skills/draft-survey-association-protocol/SKILL.md) | Versioned survey protocol and analysis plan |
| [assess-survey-association-plan](skills/assess-survey-association-plan/SKILL.md) | Plan acceptance criteria and blockers |
| [review-study-design-and-analysis-plan](skills/review-study-design-and-analysis-plan/SKILL.md) | Independent methodological review |
| [prepare-nhanes-dataset](skills/prepare-nhanes-dataset/SKILL.md) | Verified CDC files, linkage and survey design |
| [run-approved-survey-association-analysis](skills/run-approved-survey-association-analysis/SKILL.md) | Weighted estimates, intervals and sensitivity analyses |
| [build-publication-tables](skills/build-publication-tables/SKILL.md) | Characteristics and effect tables |
| [build-scientific-figures](skills/build-scientific-figures/SKILL.md) | Forest plot and source data |
| [manage-research-citations](skills/manage-research-citations/SKILL.md) | Verified reference list and claim-to-source map |
| [draft-survey-association-article](skills/draft-survey-association-article/SKILL.md) | Structured, source-linked draft |
| [check-reporting-guidelines](skills/check-reporting-guidelines/SKILL.md) | STROBE item map and reporting gaps |
| [audit-survey-association-manuscript](skills/audit-survey-association-manuscript/SKILL.md) | Check that the draft, numbers, plots and citations agree |

## Hosted MCP

Use [RigorMed’s hosted research MCP](docs/mcp.md) from an OAuth-capable client. Hosted tasks use the service’s account and credits. The NHANES example runs locally.

## License

Source available for noncommercial use. See the [Evidence Skills Noncommercial License](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
