---
name: search-pubmed-evidence
description: "Search PubMed for biomedical articles and retain verified PMIDs, scope, and access level."
license: LicenseRef-Evidence-Skills-Noncommercial-1.0
---

# Search pubmed evidence

Frame the question using population, exposure or intervention, comparator, and outcome. Record field tags, filters, search date, hit count, and limits. Run `python -m evidence_skills pubmed 'food insecurity AND hypertension' --output .work/pubmed.json`. Read the underlying abstract or full text before claiming findings. Keep online-first and issue dates distinct; preserve the PMID if they differ.

Deliver a reproducible query and evidence candidates with title, PMID, DOI where available, source URL and access level. Mark inaccessible content explicitly and report how the results were sampled.

Run commands from the Evidence Skills checkout with its Python environment active. If this Skill was installed separately, locate or clone [the public checkout](https://github.com/TerraRoot3/evidence-skills) first.
