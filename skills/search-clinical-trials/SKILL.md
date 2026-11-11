---
name: search-clinical-trials
description: "Search ClinicalTrials.gov and distinguish registered outcomes from posted results."
license: LicenseRef-Evidence-Skills-Noncommercial-1.0
---

# Search clinical trials

Start with condition and intervention terms; broaden with synonyms when yield is low. Run `python -m evidence_skills trials 'hypertension food insecurity' --limit 10`. Check eligibility, trial design, primary outcome and time frame against the registry. Deduplicate by NCT identifier and relate publications only when the identifier or other study details match.

Deliver a registry table with NCT, status, outcomes, posted-results flag and links. A registered outcome or a completion status alone supplies no evidence of effectiveness.

Run commands from the Evidence Skills checkout with its Python environment active. If this Skill was installed separately, locate or clone [the public checkout](https://github.com/TerraRoot3/evidence-skills) first.
