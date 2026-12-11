"""Audit Politomorphism. Python 3.11, numpy, scipy.
Rulare: python audit_identificabilitate.py [cale_catre_gh_clone_Politomorphism]
Folosește o copie de încredere a codului local. Scrie rezultatele JSON la ieșirea standard.
"""
import ast
import csv
import hashlib
import json
import sys
import runpy
from pathlib import Path
import numpy as np
import scipy

root = Path(sys.argv[1]) if len(sys.argv)>1 else Path.home() / "Politomorphism/08_Proiect_si_scripturi/gh_clone_Politomorphism"
lde = root / "05_lde_component/lde_calibration.py"
data = lde.with_name("data_eurobarometer_lde.csv")
mc = root / "mc_component.py"
results = {"numpy":np.__version__, "scipy":scipy.__version__,
           "sha256":{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (lde,data,mc)}}
# Izolăm funcția pentru a evita pornirea calibrării și scrierea în proiect.
tree = ast.parse(lde.read_text(encoding="utf-8-sig"))
function = next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="lde_simulate")
scope = {"np":np}
exec(compile(ast.Module(body=[function],type_ignores=[]),str(lde),"exec"),scope)
simulate = scope["lde_simulate"]
embedded = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],"id","")=="DATA")
with data.open(encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))
params = np.array([0.2,0.3,0.1,0.1,0.4])
alternative = np.array([0.4,0.05,0.15,0.05,0.4])
results["LDE"] = {}
for country, series in embedded.items():
    values = np.asarray(series["L"])
    matching = [r for r in rows if r["country"]==country]
    agreement = [(int(r["year"]),float(r["L_trust"])) for r in matching] == list(zip(series["years"],series["L"]))
    def trajectory(p):
        return simulate(values[0],values.mean(),p,len(values))
    gap = float(np.max(np.abs(trajectory(params)-trajectory(alternative))))
    assert gap < 1e-12
    steps = np.eye(5)*1e-6
    jac = np.column_stack([(trajectory(params+h)-trajectory(params-h))/2e-6 for h in steps])
    singular = np.linalg.svd(jac,compute_uv=False)
    results["LDE"][country] = dict(n=len(values),csv_matches=agreement,max_gap=gap,
        rank=int(sum(singular>1e-8)),singular_values=singular.tolist())
# Test de rang ilustrativ pentru modelul liniar cu 7 stări observate.
rng = np.random.default_rng(20261208)
x = rng.normal(size=(40,7))
results["rang_VAR2"] = {}
for size in (12,16,17,40):
    design = np.column_stack((np.ones(size-2),x[1:size-1],x[:size-2]))
    results["rang_VAR2"][size] = int(np.linalg.matrix_rank(design))
recovery = runpy.run_path(str(mc))["parameter_recovery"]
results["MC_strategic"] = [recovery(T=t,W_known=known,n_rep=200,seed=0)
                           for t in (12,40) for known in (False,True)]
print(json.dumps(results,indent=2))
