"""The reference point Ax inferred for the call that generated each printed batch.

The campaign set no objective thresholds and did not pin an acquisition class
(both are null in every archived optimizer state), so Ax inferred a reference
point at each generation call and stored it, with the acquisition value of each
candidate, in the generator run's gen_metadata. This script reads those records
straight from the archived AxClient states of the campaign branch (no refit).

The printed batches and the states that generated them:
  batch 2 (trials 10 to 18): t3-prism-bo-ax-client-plate-7a048ee.json, which
      bo/README.md at 65ff978 calls "the model state that actually chose the
      printed plate". (round1.json is a rerun of the same day with printed
      mass as an input; its candidates were not printed.)
  batch 3 (trials 28 to 36): round3.json, generated as trials 19 to 27, then
      abandoned and attached again as 28 to 36 with the batch-wide filament
      point and a Latin-hypercube infill.
  batch 4 (trials 37 to 45): round4.json, generated as trials 28 to 36, then
      abandoned and attached again as 37 to 45 with the batch-wide filament
      point and the infill rounded to 1 percent.

Usage (from the repository root, after fetching the campaign commit):
    mkdir -p /tmp/camp && git archive 65ff9788a363025746463a463f10d3da7456ac11 bo | tar -x -C /tmp/camp
    python jmi/results-check/refpoint.py /tmp/camp/bo > jmi/results-check/refpoint.txt
"""
import json
import sys
from pathlib import Path

bo = Path(sys.argv[1])
CALLS = [("batch 2", "plate-7a048ee", range(10, 19), range(10, 19)),
         ("batch 3", "round3", range(19, 28), range(28, 37)),
         ("batch 4", "round4", range(28, 37), range(37, 46))]
GEOM = ["R_mm", "H_mm", "twist_deg", "strut_d_mm", "cable_d_mm"]


def run(trial):
    return trial.get("generator_run") or trial["generator_runs"][0]


for label, snap, generated, printed in CALLS:
    state = json.loads((bo / f"t3-prism-bo-ax-client-{snap}.json").read_text())
    exp = state["experiment"]
    user = (exp.get("optimization_config") or {}).get("objective_thresholds") or []
    refs, acq, classes = set(), [], set()
    for i in generated:
        gr = run(exp["trials"][str(i)])
        gm = gr["gen_metadata"]
        refs.add(tuple(sorted((x["metric"]["name"], round(x["bound"], 4)) for x in gm["objective_thresholds"])))
        acq.append(gm["expected_acquisition_value"])
        classes.add(str(gr["model_kwargs"].get("botorch_acqf_class")))
    same = all(
        all(abs(run(exp["trials"][str(g)])["arms"][0]["parameters"][k]
                - run(exp["trials"][str(p)])["arms"][0]["parameters"][k]) < 1e-9 for k in GEOM)
        for g, p in zip(generated, printed))
    infill = [(round(run(exp["trials"][str(g)])["arms"][0]["parameters"].get("strut_infill_pct", float("nan")), 1),
               run(exp["trials"][str(p)])["arms"][0]["parameters"].get("strut_infill_pct"))
              for g, p in zip(generated, printed)]
    print(f"{label} (t3-prism-bo-ax-client-{snap}.json, generated as trials {generated[0]} to {generated[-1]}, "
          f"printed as {printed[0]} to {printed[-1]})")
    print(f"  user-set thresholds: {user}; pinned acquisition class: {sorted(classes)}")
    print(f"  inferred reference point: {[dict(r) for r in refs]}")
    print(f"  acquisition value of the nine candidates: {min(acq):.3f} to {max(acq):.3f} "
          f"({sum(a < 0 for a in acq)} of {len(acq)} negative)")
    print(f"  geometry of generated and printed trials identical: {same}")
    print(f"  PLA infill, generated -> printed: {infill}")
