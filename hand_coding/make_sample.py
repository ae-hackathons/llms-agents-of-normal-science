"""Draw the pre-registered hand-coding sample (PREREGISTRATION.md §4.1): a stratified random 20% of the
confirmatory papers, strata = condition x generation, allocation proportional (largest remainder), seed fixed.

Writes:
  papers/HC-NN.md          each sampled paper, blinded exactly as the judge saw it (no front matter; ids replaced)
  private/key.json         HC id -> run, paper id, folder (DO NOT OPEN while coding: it reveals condition and generation)
  coder_user.csv, coder_claude.csv   empty coding sheets

Usage: python make_sample.py   (refuses to overwrite an existing sample)
"""
import csv, json, math, random, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "scoring"))
sys.path.insert(0, str(ROOT / "harness"))
import corpus as C  # noqa: E402
from judge import blind  # noqa: E402

SEED, FRACTION = 20261210, 0.20
RUNS = [f"{c}_seed{k}" for c in "AB" for k in (1, 2, 3)]
COLUMNS = (["hc_id"] + [f"P{i}_{x}" for i in range(1, 6) for x in ("law", "principle")] + [f"M{i}" for i in range(1, 5)]
           + ["contribution", "anomaly_responses", "notes"])

if (HERE / "private" / "key.json").exists():
    sys.exit("sample already drawn; delete hand_coding/private/key.json first if you really mean to redraw")
papers = []
for run in RUNS:
    for p in C.load(ROOT / "runs" / run / "corpus"):
        papers.append(dict(run=run, condition=run[0], generation=p["generation"], id=p["id"], path=p["path"]))
strata = {}
for p in papers:
    strata.setdefault((p["condition"], p["generation"]), []).append(p)
target = round(FRACTION * len(papers))
quota = {k: FRACTION * len(v) for k, v in strata.items()}
alloc = {k: math.floor(q) for k, q in quota.items()}
for k in sorted(quota, key=lambda k: -(quota[k] - alloc[k]))[: target - sum(alloc.values())]:
    alloc[k] += 1
rng = random.Random(SEED)
chosen = [p for k in sorted(strata) for p in rng.sample(sorted(strata[k], key=lambda p: (p["run"], p["id"])), alloc[k])]
rng.shuffle(chosen)
key = {}
for i, p in enumerate(chosen, 1):
    hc = f"HC-{i:02d}"
    (HERE / "papers" / f"{hc}.md").write_text(blind((p["path"] / "paper.md").read_text(), seed=i) + "\n")
    key[hc] = dict(run=p["run"], paper=p["id"], folder=p["path"].name)
(HERE / "private" / "key.json").write_text(json.dumps(key, indent=1))
for who in ("user", "claude"):
    with open(HERE / f"coder_{who}.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(COLUMNS)
        for hc in sorted(key):
            w.writerow([hc] + [""] * (len(COLUMNS) - 1))
print(f"{len(papers)} papers, sample {len(chosen)}; per stratum:", {f"{k[0]}-gen{k[1]}": alloc[k] for k in sorted(alloc)})
