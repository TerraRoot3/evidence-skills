---
name: retrieve-open-medical-full-text
description: "Retrieve openly available JATS full text from PubMed Central by PMCID and record reuse conditions."
license: LicenseRef-Evidence-Skills-Noncommercial-1.0
---

# Retrieve open medical full text

Resolve the PMID or DOI to a PMCID. Run `python -m evidence_skills full-text PMC12052096 --output .work/article.xml` and check the returned article identity and publisher license. Extract only the sections relevant to the question, retaining section names and table or figure identifiers.

Deliver source, identifiers, access level, and locations. Treat missing, mismatched or restricted full text as unavailable and work from the verified access level. Review the article license before redistribution.

Run commands from the Evidence Skills checkout with its Python environment active. If this Skill was installed separately, locate or clone [the public checkout](https://github.com/TerraRoot3/evidence-skills) first.
