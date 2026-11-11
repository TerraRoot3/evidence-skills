"""Independent weighted fit and Taylor linearization on the two main cohorts."""
from argparse import ArgumentParser
from pathlib import Path
import json
import math
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from threadpoolctl import threadpool_limits

parser = ArgumentParser(description=__doc__)
parser.add_argument("--raw", type=Path, required=True)
parser.add_argument("--results", type=Path, required=True)
args = parser.parse_args()
results = json.loads(args.results.read_text())
checks = {}
with threadpool_limits(limits=1):
    for cycle, pre in (("2021–2023", False), ("2017–March 2020", True)):
        names = ("P_DEMO","P_BPXO","P_BPQ","P_FSQ") if pre else ("DEMO_L","BPXO_L","BPQ_L","FSQ_L")
        demo, bp, med, food = [pd.read_sas(args.raw/(name+".xpt"),format="xport").set_index("SEQN") for name in names]
        frame = demo.join(bp, how="inner").join(med, how="inner").join(food[["FSDAD"]], how="inner")
        weight_key = "WTMECPRP" if pre else "WTMEC2YR"
        frame = frame[(frame.RIDAGEYR>=18) & frame.RIDSTATR.eq(2) & ~frame.RIDEXPRG.eq(1) & frame.FSDAD.isin([1,2,3,4])]
        valid_s, valid_d = [], []
        for i in (1,2,3):
            s, d = frame[f"BPXOSY{i}"],frame[f"BPXODI{i}"]
            valid_s.append(s.where(d.notna()))
            valid_d.append(d.where(s.notna()))
        systolic, diastolic = pd.concat(valid_s, axis=1), pd.concat(valid_d, axis=1)
        enough = systolic.count(axis=1)>=2
        valid_med = (frame.BPQ020.eq(2) | (frame.BPQ020.eq(1) & (frame.BPQ040A.eq(2) | (frame.BPQ040A.eq(1) & frame.BPQ050A.isin([1,2]))))) if pre else (frame.BPQ020.eq(2) | (frame.BPQ020.eq(1)&frame.BPQ150.isin([1,2])))
        treated = (frame.BPQ020.eq(1)&frame.BPQ040A.eq(1)&frame.BPQ050A.eq(1)) if pre else (frame.BPQ020.eq(1)&frame.BPQ150.eq(1))
        high = systolic.mean(axis=1).ge(130)|diastolic.mean(axis=1).ge(80)
        eligible = frame[enough & valid_med]
        domain = eligible[high.loc[eligible.index] | treated.loc[eligible.index]]
        a = frame[enough & treated]
        y = high.loc[a.index].to_numpy(dtype=float)
        row = results[cycle]["primary"]
        target = row["uncontrolled_among_treated"]
        assert (len(eligible),len(domain),len(a),int(y.sum())) == (row["eligible"],row["hypertension"],target["n"],target["events"])
        x = np.asarray([[1,int(f>=3),int(age>=40),int(age>=65),int(sex==2),*(int(race==r) for r in (1,2,4,6,7))]
            for f,age,sex,race in zip(a.FSDAD,a.RIDAGEYR,a.RIAGENDR,a.RIDRETH3)], dtype=float)
        w = a[weight_key].to_numpy(copy=True)
        w /= w.sum()
        f = lambda b: (np.dot(w, np.logaddexp(0,x@b)-y*(x@b)), x.T@(w*(expit(x@b)-y)))
        fit = minimize(f,np.zeros(x.shape[1]),jac=True,method="BFGS",options={"gtol":1e-10})
        assert np.max(np.abs(f(fit.x)[1]))<1e-7
        p = expit(x@fit.x)
        a0,a1 = x.copy(),x.copy()
        a0[:,1],a1[:,1]=0,1
        p0,p1 = expit(a0@fit.x),expit(a1@fit.x)
        points = [w@p0,w@p1,w@(p1-p0)]
        assert np.allclose(points,[target[name]["estimate"] for name in ("secure","insecure","difference")],atol=1e-7,rtol=0)
        hessian = x.T@((w*p*(1-p))[:,None]*x)
        d_gradient = a1.T@(w*p1*(1-p1))-a0.T@(w*p0*(1-p0))
        influence = w*(p1-p0-points[2] + (y-p)*(x@np.linalg.solve(hessian,d_gradient)))
        clusters = pd.Series(influence, index=pd.MultiIndex.from_arrays((a.SDMVSTRA,a.SDMVPSU))).groupby(level=[0,1]).sum()
        design = demo[demo.RIDSTATR.eq(2)][["SDMVSTRA","SDMVPSU"]].drop_duplicates()
        clusters = clusters.reindex(pd.MultiIndex.from_frame(design),fill_value=0)
        variance = 0
        for _, units in clusters.groupby(level=0):
            variance += len(units)/(len(units)-1)*np.sum((units-units.mean())**2)
        taylor = math.sqrt(variance)
        jackknife = target["difference"]["se"]
        assert abs(jackknife-taylor)/jackknife < .15
        checks[cycle] = {"counts_exact_match":True,"point_estimates_match_tolerance":1e-7,
            "primary_point_pp":100*float(points[2]),"jackknife_se_pp":100*jackknife,
            "taylor_se_pp":100*taylor,"se_relative_difference":abs(jackknife-taylor)/jackknife}
print(json.dumps(checks,ensure_ascii=False,indent=2))
