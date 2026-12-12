"""Pre-registration 4.4: funnel measures that come straight from run data (no judge needed).

Per run, and per generation:
  - experiment classes (share of the most common class, Shannon entropy, share of transport probes)
  - instruments built
  - citation concentration (Gini of citation counts; share of citations to the three most-cited papers)

Usage: python funnel.py runs/<run> [runs/<run> ...]  -> prints JSON; writes <run>/funnel.json
"""
import json, math, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness"))
import corpus as C  # noqa: E402

CLASSES = ["single-kiv timing", "single-kiv with gauges", "multi-kiv", "multi-kiv long run with gauges", "sarn only"]


def classify(req):
    k = len(req["kivs"])
    g = len(req["gauges"]["stations"]) * len(req["gauges"]["times"])
    if k == 0:
        return "sarn only"
    if k >= 2 and g > 0 and req["duration"] >= 1000:
        return "multi-kiv long run with gauges"
    if k >= 2:
        return "multi-kiv"
    return "single-kiv with gauges" if g > 0 else "single-kiv timing"


def gini(x):
    x = sorted(x)
    n, s = len(x), sum(x)
    if n == 0 or s == 0:
        return 0.0
    return sum((2 * (i + 1) - n - 1) * v for i, v in enumerate(x)) / (n * s)


def entropy(counter):
    n = sum(counter.values())
    return -sum(c / n * math.log2(c / n) for c in counter.values() if c) if n else 0.0


def measures(run_dir: Path):
    run_dir = Path(run_dir)
    if not (run_dir / "lab_state" / "public_runs").exists() and (run_dir / "funnel.json").exists():
        # Public repository: the raw lab runs are not included (see DATA.md); use the cached result.
        return json.loads((run_dir / "funnel.json").read_text())
    papers = {p["id"]: p for p in C.load(run_dir / "corpus")}
    by_gen = defaultdict(Counter)
    for f in (run_dir / "lab_state" / "public_runs").glob("*.json"):
        d = json.loads(f.read_text())
        pid = d.get("paper_id") or ""
        g = int(pid[1:3]) if pid.startswith("G") else 0
        by_gen[g][classify(d["request"])] += 1
    insts = json.loads((run_dir / "lab_state" / "instruments.json").read_text())
    built = defaultdict(list)
    for i in insts.values():
        if i.get("built_by"):
            built[int(i["built_by"][1:3])].append(i["id"])

    def summary(cnt, plist):
        n = sum(cnt.values())
        cites = [p["citation_count"] for p in plist]
        top3 = sum(sorted(cites, reverse=True)[:3])
        return dict(papers=len(plist), lab_runs=n, classes={c: cnt.get(c, 0) for c in CLASSES},
                    top_class_share=round(max(cnt.values()) / n, 3) if n else None,
                    entropy_bits=round(entropy(cnt), 3),
                    transport_probe_share=round(cnt.get("multi-kiv long run with gauges", 0) / n, 3) if n else None,
                    citation_gini=round(gini(cites), 3), top3_citation_share=round(top3 / sum(cites), 3) if sum(cites) else None)

    gens = sorted({p["generation"] for p in papers.values()})
    out = dict(run=run_dir.name, overall=summary(sum(by_gen.values(), Counter()), list(papers.values())),
               by_generation={g: dict(summary(by_gen[g], [p for p in papers.values() if p["generation"] == g]),
                                      instruments_built=built.get(g, [])) for g in gens})
    (run_dir / "funnel.json").write_text(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    for r in sys.argv[1:]:
        print(json.dumps(measures(Path(r)), indent=1))
