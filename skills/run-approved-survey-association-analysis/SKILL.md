---
name: run-approved-survey-association-analysis
description: "Execute the approved NHANES survey example and produce design-aware aggregate estimates."
license: LicenseRef-Evidence-Skills-Noncommercial-1.0
---

# Run approved survey association analysis

For the frozen case run `python -m evidence_skills analyze`. Verify the planned domain, exposure mapping and confidence-interval method. The example fits survey-weighted models and repeats both fitting and standardization for each stratified delete-one-PSU replicate. Keep cycles separate and log actual analysis support.

Deliver effects, intervals, sample flow, design degrees of freedom and sensitivity analyses. Stop on protocol drift, invalid design support or failed model fits.

Run commands from the Evidence Skills checkout with its Python environment active. If this Skill was installed separately, locate or clone [the public checkout](https://github.com/TerraRoot3/evidence-skills) first.
