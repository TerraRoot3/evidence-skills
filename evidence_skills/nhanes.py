"""Reproduce aggregate NHANES results for the frozen hypertension-care analysis."""
import warnings

import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.stats import t as student
from statsmodels.genmod.families import Binomial
from statsmodels.genmod.generalized_linear_model import GLM
from threadpoolctl import threadpool_limits

CYCLES = {
    "2021–2023": ("DEMO_L", "BPXO_L", "BPQ_L", "FSQ_L", "WTMEC2YR"),
    "2017–March 2020": ("P_DEMO", "P_BPXO", "P_BPQ", "P_FSQ", "WTMECPRP"),
}
BP_VARS = [f"BPXO{kind}{idx}" for kind in ("SY", "DI") for idx in (1, 2, 3)]
DEMOG = ["RIDAGEYR", "RIDSTATR", "RIAGENDR", "RIDRETH3", "RIDEXPRG", "SDMVSTRA", "SDMVPSU", "DMDEDUC2", "INDFMPIR"]
RACE = {"Mexican American": 1, "Other Hispanic": 2, "Non-Hispanic White": 3,
        "Non-Hispanic Black": 4, "Non-Hispanic Asian": 6, "Other or multiracial": 7}

def read(path, name, columns):
    data = pd.read_sas(path / (name + ".xpt"), format="xport")[["SEQN", *columns]]
    assert data.SEQN.notna().all() and data.SEQN.is_unique, name
    return data

def load(raw, cycle):
    demo, exam, survey, exposure, weight = CYCLES[cycle]
    medication_fields = ["BPQ150"] if survey == "BPQ_L" else ["BPQ040A", "BPQ050A"]
    tables = [(exam, BP_VARS), (survey, ["BPQ020", *medication_fields]), (exposure, ["FSDAD"])]
    d = read(raw, demo, [*DEMOG, weight]).rename(columns={weight: "wt"})
    for component, columns in tables:
        other = read(raw, component, columns)
        assert other.SEQN.isin(d.SEQN).all(), component
        d = d.merge(other, how="left", on="SEQN", validate="one_to_one")
    adult_frame = d.RIDAGEYR.ge(18)
    # SAS XPORT zero is decoded as a tiny positive value by pandas.
    # RIDSTATR 2 is the official interview-and-exam status.
    examined = d.RIDSTATR.eq(2) & d.wt.gt(0) & d.SDMVSTRA.notna() & d.SDMVPSU.notna()
    design = d[examined].groupby("SDMVSTRA").SDMVPSU.unique()
    assert len(design) >= 8 and all(len(group) >= 2 for group in design)
    d["aware"] = d.BPQ020.map({1: 1, 2: 0})
    if survey == "BPQ_L":
        # BPQ150 is asked only if BPQ020 is affirmative.
        d["treated"] = d.BPQ150.map({1: 1, 2: 0}).mask(d.BPQ020.eq(2), 0)
    else:
        use = d.BPQ050A.map({1: 1, 2: 0}).where(d.BPQ040A.eq(1))
        d["treated"] = use.mask(d.BPQ020.eq(2) | (d.BPQ020.eq(1) & d.BPQ040A.eq(2)), 0)
    d.loc[d.treated.eq(1), "aware"] = 1
    d["food_insecure"] = d.FSDAD.map({1: 0, 2: 0, 3: 1, 4: 1})
    systolic = d[[f"BPXOSY{i}" for i in (1, 2, 3)]].to_numpy()
    diastolic = d[[f"BPXODI{i}" for i in (1, 2, 3)]].to_numpy()
    paired = np.isfinite(systolic) & np.isfinite(diastolic)
    assert np.all(systolic[paired] > diastolic[paired])
    d["pair_count"] = paired.sum(axis=1)
    count = d.pair_count.replace(0, np.nan)
    d["sbp"] = np.where(paired, systolic, 0).sum(axis=1) / count
    d["dbp"] = np.where(paired, diastolic, 0).sum(axis=1) / count
    adults = d[adult_frame & examined & ~d.RIDEXPRG.eq(1)].copy()
    flow = {
        "interviewed_all_ages": len(d), "age_18_plus": int(adult_frame.sum()),
        "adults_positive_mec_design": int((adult_frame & examined).sum()),
        "known_pregnant_excluded": int((adult_frame & examined & d.RIDEXPRG.eq(1)).sum()),
        "eligible_before_complete_cases": len(adults),
        "insufficient_bp_pairs": int(adults.pair_count.lt(2).sum()),
        "food_missing_after_bp": int((adults.pair_count.ge(2) & adults.food_insecure.isna()).sum()),
        "medication_missing_after_bp_food": int((adults.pair_count.ge(2) & adults.food_insecure.notna() & adults.treated.isna()).sum()),
        "food_security_missing": int(adults.food_insecure.isna().sum()),
        "medication_missing": int(adults.treated.isna().sum()),
        "education_age_20_plus_missing": int((adults.RIDAGEYR.ge(20) & ~adults.DMDEDUC2.between(1, 5)).sum()),
        "pir_missing": int(adults.INDFMPIR.isna().sum()),
    }
    return adults, design, flow

def model_matrix(d, socioeconomic):
    age = d.RIDAGEYR.to_numpy()
    sex = d.RIAGENDR.to_numpy()
    race = d.RIDRETH3.to_numpy()
    assert np.isin(sex, [1, 2]).all() and np.isin(race, list(RACE.values())).all()
    x = np.column_stack((np.ones(len(d)), d.food_insecure, age >= 40, age >= 65, sex == 2,
        *(race == r for r in (1, 2, 4, 6, 7)))).astype(float)
    if socioeconomic:
        x = np.column_stack((x, d.DMDEDUC2.le(2), d.DMDEDUC2.eq(3), d.DMDEDUC2.eq(4), d.INDFMPIR))
    return x

def model_probabilities(y, x, weights):
    keep = weights > 0
    if not (np.unique(y[keep]).size == 2 and np.linalg.matrix_rank(x[keep]) == x.shape[1]):
        raise ValueError("replicate lacks both outcomes or complete design-matrix support")
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        fitted = GLM(y[keep], x[keep], family=Binomial(), freq_weights=weights[keep]/weights[keep].mean()).fit()
    assert fitted.converged and np.isfinite(fitted.params).all()
    x0 = x.copy()
    x0[:, 1] = 0
    p0 = np.average(expit(x0 @ fitted.params), weights=weights)
    p1 = np.average(expit(x0 @ fitted.params + fitted.params[1]), weights=weights)
    return np.array([p0, p1, p1 - p0])

def replication(d, design, compute):
    base = d.wt.to_numpy()
    point = np.asarray(compute(base))
    variance = np.zeros_like(point)
    strata = d.SDMVSTRA.to_numpy()
    psus = d.SDMVPSU.to_numpy()
    for stratum, clusters in design.items():
        m = len(clusters)
        estimates = []
        for deleted in clusters:
            weights = np.where(strata != stratum, base, np.where(psus == deleted, 0, (m / (m-1))*base))
            estimates.append(compute(weights))
        estimates = np.array(estimates)
        variance += ((estimates - estimates.mean(axis=0)) ** 2).sum(axis=0) * (m-1) / m
    return point, np.sqrt(variance)

def interval(point, se, df, probability=False):
    margin = float(student.ppf(.975, df) * se)
    lower, upper = float(point - margin), float(point + margin)
    if probability:
        lower, upper = max(0., lower), min(1., upper)
    return {"estimate": float(point), "se": float(se), "low": lower, "high": upper}

def contrast(d, y, design, socioeconomic):
    x = model_matrix(d, socioeconomic)
    y = np.asarray(y, dtype=float)
    counts = {str(group): {"n": int((d.food_insecure == group).sum()),
                           "events": int(y[d.food_insecure == group].sum())} for group in (0, 1)}
    if min(min(v["events"],v["n"]-v["events"]) for v in counts.values()) < 15:
        raise ValueError("insufficient independent events and nonevents within exposure groups")
    point, se = replication(d, design, lambda weights: model_probabilities(y, x, weights))
    dfs = int(d[["SDMVSTRA","SDMVPSU"]].drop_duplicates().shape[0] - d.SDMVSTRA.nunique())
    if dfs < 8:
        raise ValueError("inadequate domain design degrees of freedom")
    return {"n":len(d), "events":int(y.sum()), "n_by_exposure":counts, "df":dfs,
        "secure":interval(point[0],se[0],dfs,True), "insecure":interval(point[1],se[1],dfs,True),
        "difference":interval(point[2],se[2],dfs)}

def indicators(d, design, definitions):
    results = {}
    for name, predicate in definitions.items():
        values = predicate.to_numpy(dtype=float)
        if np.all(np.isfinite(values)):
            point, se = replication(d, design, lambda w: np.asarray(np.average(values, weights=w)))
            results[name] = interval(point, se, sum(len(psu)-1 for psu in design), True)
            results[name].update(n=len(values), events=int(values.sum()))
    return results

def run(d, design, *, threshold=(130,80), pairs=2, exact=False, full_vs_low=False, socioeconomic=False, describe=False):
    bp_pairs = d.pair_count.eq(pairs) if exact else d.pair_count.ge(pairs)
    eligible = d[bp_pairs & d.food_insecure.notna() & d.treated.notna()].copy()
    if full_vs_low:
        eligible = eligible[eligible.FSDAD.ne(2)]
    if socioeconomic:
        eligible = eligible[eligible.RIDAGEYR.ge(20) & eligible.DMDEDUC2.between(1,5) & eligible.INDFMPIR.notna()]
    eligible["high_bp"] = eligible.sbp.ge(threshold[0]) | eligible.dbp.ge(threshold[1])
    hypertension = eligible[eligible.high_bp | eligible.treated.eq(1)]
    treated = hypertension[hypertension.treated.eq(1)]
    result = {"eligible":len(eligible), "hypertension":len(hypertension),
              "uncontrolled_among_treated":contrast(treated, treated.high_bp, design, socioeconomic)}
    if not describe:
        return result
    result["flow_complete_case_dropped"] = len(d) - len(eligible)
    assert hypertension.aware.notna().all(), "missing awareness must be accounted for separately"
    result["awareness_among_hypertension"] = contrast(hypertension, hypertension.aware, design, socioeconomic)
    result["treatment_among_hypertension"] = contrast(hypertension, hypertension.treated, design, socioeconomic)
    result["treatment_among_aware"] = contrast(hypertension[hypertension.aware.eq(1)], hypertension[hypertension.aware.eq(1)].treated, design, socioeconomic)
    result["population"] = indicators(eligible, design, {
        "food_insecure":eligible.food_insecure.eq(1),
        "hypertension":eligible.high_bp | eligible.treated.eq(1),
    })
    for label, group in (("secure",0),("insecure",1)):
        sub = hypertension[hypertension.food_insecure.eq(group)]
        result[f"care_status_{label}"] = indicators(sub, design, {
            "unaware":sub.aware.eq(0),
            "aware_untreated":sub.aware.eq(1)&sub.treated.eq(0),
            "treated_uncontrolled":sub.treated.eq(1)&sub.high_bp,
            "treated_controlled":sub.treated.eq(1)&~sub.high_bp,
        })
        base = eligible[eligible.food_insecure.eq(group)]
        result[f"characteristics_{label}"] = indicators(base, design, {
            "age_18_39":base.RIDAGEYR.lt(40), "age_40_64":base.RIDAGEYR.between(40,64),
            "age_65_plus":base.RIDAGEYR.ge(65), "female":base.RIAGENDR.eq(2),
            **{name:base.RIDRETH3.eq(value) for name,value in RACE.items()},
        })
    for label in ("secure","insecure"):
        assert np.isclose(sum(r["estimate"] for r in result[f"care_status_{label}"].values()),1)
    return result

def analyze(raw):
    result = {}
    with threadpool_limits(limits=1):
        for cycle in CYCLES:
            data, design, flow = load(raw, cycle)
            sensitivity = {}
            for name, parameters in {
                "threshold_140_90":{"threshold":(140,90)}, "one_or_more_pairs":{"pairs":1},
                "three_pairs":{"pairs":3,"exact":True}, "full_vs_low_very_low":{"full_vs_low":True},
                "socioeconomic_20_plus":{"socioeconomic":True},
                "demographic_20_plus_same_sample":{},
            }.items():
                if name == "demographic_20_plus_same_sample":
                    sample = data[data.RIDAGEYR.ge(20) & data.DMDEDUC2.between(1,5) & data.INDFMPIR.notna()]
                else:
                    sample = data
                sensitivity[name] = run(sample, design, **parameters)["uncontrolled_among_treated"]
            primary = run(data, design, describe=True)
            result[cycle] = {"flow":flow, "strata":len(design), "primary":primary, "sensitivity":sensitivity}
    return result
