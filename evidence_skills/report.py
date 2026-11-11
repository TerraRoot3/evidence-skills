"""Generate the frozen example's aggregate tables, figure, draft and audit."""
import csv
import hashlib
import io
from pathlib import Path

PRIMARY = "uncontrolled_among_treated"
ANCHOR_CONTEXT = {
    "41233982": "U.S. NHANES study of unmet social needs and blood-pressure control; the composite exposure differs from this example's food-security measure.",
    "40323907": "Observational study of food insecurity and hypertension in the Eastern Caribbean; its population and outcome differ.",
    "41082188": "Randomized food-resource intervention trial; intervention effects address a different question from the survey contrast.",
}


def checked_rows(results, protocol):
    rows = []
    for cycle in (protocol["primary_cycle"], protocol["comparison_cycle"]):
        primary = results[cycle]["primary"]
        target = primary[PRIMARY]
        difference = target["difference"]
        if not (0 <= target["events"] <= target["n"] <= primary["hypertension"] <= primary["eligible"]):
            raise ValueError(f"Inconsistent domain counts: {cycle}")
        if not (-1 <= difference["low"] <= difference["estimate"] <= difference["high"] <= 1):
            raise ValueError(f"Invalid interval: {cycle}")
        for group in ("secure", "insecure"):
            rate = target[group]
            if not (0 <= rate["low"] <= rate["estimate"] <= rate["high"] <= 1):
                raise ValueError(f"Invalid standardized probability: {cycle} {group}")
        if abs(target["insecure"]["estimate"] - target["secure"]["estimate"] - difference["estimate"]) > 1e-9:
            raise ValueError(f"Standardized probabilities disagree with the contrast: {cycle}")
        rows.append((cycle, primary, target, difference))
    return rows


def evidence_table(evidence, protocol):
    sources = {record["pmid"]: record for record in evidence["anchors"]["records"]}
    if set(sources) != set(protocol["anchor_pmids"]):
        raise ValueError("Required background records are missing or substituted")
    lines = [
        "# Background evidence",
        "",
        f"PubMed discovery query: {protocol['discovery_query']}",
        "",
        "Selected anchor studies are purposive. The discovery hit count is in evidence.json.",
        "Access describes the PubMed record. Review the source before using it to support a new claim.",
        "",
        "| PMID | Article | PubMed record | Role |",
        "| --- | --- | --- | --- |",
    ]
    for pmid in protocol["anchor_pmids"]:
        row = sources[pmid]
        title = row["title"].replace("|", r"\|")
        lines.append(f"| [{pmid}]({row['url']}) | {title} | {row['access']} | {ANCHOR_CONTEXT[pmid]} |")
    return "\n".join(lines) + "\n"


def table_csv(rows):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["cycle", "eligible", "hypertension", "treated", "uncontrolled",
                     "secure_percent", "insecure_percent", "difference_pp", "ci_low_pp", "ci_high_pp"])
    for cycle, primary, target, effect in rows:
        numbers = [target["secure"]["estimate"], target["insecure"]["estimate"],
                   effect["estimate"], effect["low"], effect["high"]]
        writer.writerow([cycle, primary["eligible"], primary["hypertension"], target["n"], target["events"],
                         *(f"{100 * value:.2f}" for value in numbers)])
    return stream.getvalue()


def characteristics_csv(rows):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["cycle", "food_security", "characteristic", "group_n", "category_n",
                     "weighted_percent", "ci_low_percent", "ci_high_percent"])
    for cycle, primary, _, _ in rows:
        for group in ("secure", "insecure"):
            for name, stat in primary[f"characteristics_{group}"].items():
                writer.writerow([cycle, group, name, stat["n"], stat["events"],
                                 *(f"{100 * stat[field]:.2f}" for field in ("estimate", "low", "high"))])
    return stream.getvalue()


def sentences(rows):
    parts = []
    for cycle, primary, target, effect in rows:
        parts.append(
            f"In {cycle}, {primary['eligible']:,} adults met the complete-case criteria. "
            f"Of {primary['hypertension']:,} adults in the hypertension domain, {target['n']:,} reported current "
            f"antihypertensive medication use and {target['events']:,} had uncontrolled measured blood pressure. "
            f"The adjusted difference was {100*effect['estimate']:.2f} percentage points "
            f"(95% CI {100*effect['low']:.2f} to {100*effect['high']:.2f})."
        )
    return parts


def manuscript(rows, evidence, protocol):
    background = {item["pmid"]: item for item in evidence["anchors"]["records"]}
    refs = "\n".join(
        f"- [{pmid}] {background[pmid]['title']} {background[pmid]['journal']}. "
        f"{background[pmid]['year'] or ''} [PubMed]({background[pmid]['url']})."
        for pmid in protocol["anchor_pmids"]
    )
    results = "\n\n".join(sentences(rows))
    variants = ", ".join(protocol["sensitivity"])
    return f"""# Adult food security and uncontrolled blood pressure among U.S. adults taking antihypertensive medication

*NHANES public-data teaching manuscript. Draft for researcher review.*

## Abstract

**Objective.** {protocol['question']}

**Design.** Repeated cross-sectional analysis of two separate NHANES survey periods. Estimates are adjusted standardized differences in uncontrolled blood pressure among medication users.

**Results.** {' '.join(sentences(rows))}

**Conclusion.** Both intervals included zero. These estimates leave a range of differences compatible with the data.

## Introduction

Food access and hypertension care intersect in observational studies and intervention research. An NHANES study examined unmet social needs and blood-pressure control [41233982]. A study in the Eastern Caribbean evaluated food insecurity and hypertension [40323907], and a randomized trial evaluated food-resource interventions [41082188]. Those designs and exposures motivate the survey question while addressing different estimands.

## Methods

**Participants.** {protocol['population']} The hypertension domain includes participants reporting current medication or meeting the measured blood-pressure threshold.

**Exposure and outcome.** {protocol['exposure']} {protocol['primary_outcome']} Medication status uses cycle-specific questionnaire skip logic. Analyses use complete cases.

**Analysis.** {protocol['estimand']} Weighted logistic models standardize predictions over the covariate distribution of the treated domain. Adjustment uses {protocol['adjustment'][0].lower() + protocol['adjustment'][1:]} {protocol['design']} Model fits and standardization are repeated in each replicate. Sensitivity analyses examine {variants}.

## Results

{results}

[Table 1](table-1.csv) gives survey-weighted characteristics. [Table 2](table-2.csv) gives both standardized probabilities and their adjusted contrast. The forest plot and the full sensitivity results are generated from [analysis.json](analysis.json).

## Discussion

The comparison-period point estimate was larger than the recent-period estimate. The cycles were modeled separately and their contrast was not tested. Sample selection into treatment, incomplete information on medication and adherence, self-reported food security, complete-case selection, residual confounding and the cross-sectional design limit interpretation. Demographic adjustment does not resolve these limitations. The survey contrasts describe associations among current medication users.

## Conclusion

The estimates are imprecise in both periods. A follow-up analysis would need a separately reviewed plan addressing missingness, measurement and selection.

## Data availability and declarations

Public-use component files and codebooks are linked in the [CDC source manifest](../sources.json). The repository distributes aggregate outputs. Author list, institutional ethics determination, funding and conflicts of interest are pending researcher completion.

## References

{refs}
"""


def forest(rows, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(9.6, 3.9), layout="constrained")
    fig.patch.set_facecolor("#ffffff")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#cbd5cf")
    ax.axvline(0, color="#9daaa4", lw=1.2, ls="--")
    for y, (cycle, _, _, effect) in zip((1, 0), rows):
        point, low, high = (100 * effect[key] for key in ("estimate", "low", "high"))
        ax.errorbar(point, y, xerr=[[point-low], [high-point]], fmt="o", color="#0e6859",
                    elinewidth=2.6, capsize=5, markersize=7)
        ax.text(max(high + .8, 3), y, f"{point:+.2f} pp ({low:+.2f}, {high:+.2f})",
                ha="left", va="center", fontsize=10, color="#223c37")
    lows = [100 * effect["low"] for _, _, _, effect in rows]
    highs = [100 * effect["high"] for _, _, _, effect in rows]
    ax.set_xlim(min(-10, min(lows) - 2), max(29, max(highs) + 14))
    ax.set_ylim(-.6, 1.6)
    ax.set_yticks([1, 0], [row[0] for row in rows], color="#223c37")
    ax.tick_params(axis="y", length=0, pad=10)
    ax.set_xlabel("Adjusted difference, percentage points · 95% confidence intervals", labelpad=9)
    ax.set_title("Uncontrolled blood pressure among treated adults", loc="left",
                 fontweight="bold", pad=18, color="#152d27")
    ax.grid(axis="x", color="#e8eeea")
    fig.savefig(out, dpi=150)
    plt.close(fig)


def outputs(results, evidence, protocol):
    rows = checked_rows(results, protocol)
    return {"evidence-table.md": evidence_table(evidence, protocol),
            "table-1.csv": characteristics_csv(rows), "table-2.csv": table_csv(rows),
            "manuscript.md": manuscript(rows, evidence, protocol)}


def audit(directory, results, evidence, protocol):
    expected = outputs(results, evidence, protocol)
    for name, content in expected.items():
        if (directory / name).read_text(encoding="utf-8") != content:
            raise ValueError(f"Artifact differs from its analysis or citation inputs: {name}")
    figure = directory / "forest-plot.png"
    recorded = (directory / "forest-plot.sha256").read_text().strip()
    if hashlib.sha256(figure.read_bytes()).hexdigest() != recorded:
        raise ValueError("Forest plot differs from the generated figure")
    return {
        "status": "pass",
        "checks": ["cohort counts and effect bounds", "evidence anchors", "reconstructed tables and manuscript",
                   "generated forest plot SHA-256"],
        "strobe_review": {
            "title_abstract": "draft present",
            "background_objectives": "draft present",
            "design_participants_variables_statistics": "draft present",
            "participant_flow_and_results": "counts in analysis.json and manuscript",
            "limitations": "draft present",
            "funding_ethics_and_author_declarations": "researcher input required",
        },
    }


def render(directory, results, evidence, protocol):
    for name, content in outputs(results, evidence, protocol).items():
        (directory / name).write_text(content, encoding="utf-8")
    figure = directory / "forest-plot.png"
    forest(checked_rows(results, protocol), figure)
    (directory / "forest-plot.sha256").write_text(hashlib.sha256(figure.read_bytes()).hexdigest() + "\n")
    return audit(directory, results, evidence, protocol)
