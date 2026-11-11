---
name: prepare-nhanes-dataset
description: "Verify and prepare the frozen public-use NHANES component files for analysis."
license: LicenseRef-Evidence-Skills-Noncommercial-1.0
---

# Prepare nhanes dataset

Run `python -m evidence_skills prepare` for the provided example. The command verifies the exact file sizes and SHA-256 from [the CDC manifest](https://github.com/TerraRoot3/evidence-skills/blob/v0.1.0/examples/nhanes/sources.json). For a new protocol, inspect codebooks, questionnaire branching, SEQN uniqueness, component coverage, positive MEC weights, strata and PSU support before joining.

Deliver a component inventory and cohort flow with exclusions. Keep participant-level extracts local and publish only approved aggregates.

Run commands from the Evidence Skills checkout with its Python environment active. If this Skill was installed separately, locate or clone [the public checkout](https://github.com/TerraRoot3/evidence-skills) first.
