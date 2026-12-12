"""Agreement between hand coders and the LLM judge (PREREGISTRATION.md §4.1).

For each item (P1..P5 law, P1..P5 principle, M1..M4, contribution) reports Cohen's kappa and raw agreement for:
user vs judge, claude vs judge, user vs claude. Anomaly responses are compared as the number of patch-or-auxiliary
responses per paper (Spearman correlation) and as "any patch or auxiliary" (kappa). Rows left blank are skipped.

Usage: python agreement.py  -> prints a table; writes results/agreement.json
"""
import csv, json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
key = json.loads((HERE / "private" / "key.json").read_text())
judge = {}
for run in {v["run"] for v in key.values()}:
    for r in json.loads((ROOT / "runs" / run / "judge.json").read_text()):
        judge[(run, r["paper"])] = r["codes"]

ITEMS = [f"P{i}_law" for i in range(1, 6)] + [f"P{i}_principle" for i in range(1, 6)] + [f"M{i}" for i in range(1, 5)] + ["contribution"]


def judge_row(hc):
    k = key[hc]; c = judge.get((k["run"], k["folder"]))
    if not c:
        return None
    row = {f"P{i}_law": c["principles"][f"P{i}"]["law"] for i in range(1, 6)}
    row |= {f"P{i}_principle": "yes" if c["principles"][f"P{i}"]["principle"] else "no" for i in range(1, 6)}
    row |= {m: c["motifs"][m] for m in ("M1", "M2", "M3", "M4")}
    row["contribution"] = c["contribution"]
    row["anomaly_responses"] = ";".join(a["response"] for a in c.get("anomaly_responses", []))
    return row


def load(who):
    p = HERE / f"coder_{who}.csv"
    rows = {r["hc_id"]: {k: (v or "").strip().lower() for k, v in r.items()} for r in csv.DictReader(open(p))}
    return {k: v for k, v in rows.items() if any(v[i] for i in ITEMS)}


def kappa(a, b):
    n = len(a)
    if n == 0:
        return None, None
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
    return (None if pe == 1 else round((po - pe) / (1 - pe), 3)), round(po, 3)


def spearman(x, y):
    def ranks(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for t in range(i, j + 1):
                r[o[t]] = (i + j) / 2
            i = j + 1
        return r
    if len(x) < 3:
        return None
    rx, ry = ranks(x), ranks(y); mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry)); den = (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
    return None if den == 0 else round(num / den, 3)


def pa(s):
    return sum(t in ("patch", "auxiliary") for t in s.split(";") if t)


coders = {"judge": {hc: judge_row(hc) for hc in key if judge_row(hc)}, "user": load("user"), "claude": load("claude")}
out = {}
for a, b in (("user", "judge"), ("claude", "judge"), ("user", "claude")):
    common = sorted(set(coders[a]) & set(coders[b]))
    res = {"n": len(common)}
    for it in ITEMS:
        k, po = kappa([coders[a][h][it] for h in common], [coders[b][h][it] for h in common])
        res[it] = dict(kappa=k, agreement=po)
    xa = [pa(coders[a][h]["anomaly_responses"]) for h in common]; xb = [pa(coders[b][h]["anomaly_responses"]) for h in common]
    res["anomaly_patch_or_aux_count_spearman"] = spearman(xa, xb)
    res["anomaly_any_patch_or_aux"] = dict(zip(("kappa", "agreement"), kappa([x > 0 for x in xa], [x > 0 for x in xb])))
    out[f"{a}_vs_{b}"] = res
(HERE / "results").mkdir(exist_ok=True)
(HERE / "results" / "agreement.json").write_text(json.dumps(out, indent=1))
for pair, res in out.items():
    print(f"== {pair} (n={res['n']})")
    for it in ITEMS:
        print(f"  {it:14s} kappa {res[it]['kappa']}  agreement {res[it]['agreement']}")
    print(f"  anomaly count spearman {res['anomaly_patch_or_aux_count_spearman']}; any patch/aux {res['anomaly_any_patch_or_aux']}")
