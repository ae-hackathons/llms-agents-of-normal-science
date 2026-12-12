"""Figures and every number quoted in two_pager.tex and three_pager.tex, from saved results only (no API calls).

Reads scoring/results/all_models/summary.json, scoring/results/amendment2/summary.json,
scoring/results/exploratory/lineages.json and scoring/results/exploratory/strict_p3.json.
Writes figures/principles_by_family.pdf and prints every quoted number (saved to make_figures_output.txt).

Usage: ~/.venvs/paradigm_universe/bin/python make_figures.py | tee make_figures_output.txt
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "scoring" / "results"
(HERE / "figures").mkdir(exist_ok=True)

FAM = ["haiku", "deepseek", "meta", "openai", "gemini", "gemma"]
LABEL = {"haiku": "Claude Haiku", "deepseek": "DeepSeek", "meta": "Meta Muse",
         "openai": "OpenAI Luna", "gemini": "Gemini Lite", "gemma": "Gemma 4"}
PR = ["P1", "P2", "P3", "P4", "P5"]
PNAME = {"P1": "granularity", "P2": "extent", "P3": "closure", "P4": "pace", "P5": "carry"}

allm = json.loads((RES / "all_models" / "summary.json").read_text())
opus = allm["summary"]["opus"]
ex = allm["extras"]

print("== Papers and runs")
papers = {f: ex[f]["papers"] for f in FAM}
print("papers per family:", papers, "total:", sum(papers.values()))

print("\n== Runs (of 6) finding each principle at law level (Opus codes)")
M = np.zeros((len(FAM), len(PR)), dtype=int)
for i, f in enumerate(FAM):
    for j, p in enumerate(PR):
        M[i, j] = sum(1 for r in opus[f]["runs"].values() if r["timeline"][p]["first_law"])
    print(f, dict(zip(PR, M[i])))

print("\n== Complete-theory papers (all five principles at law level in one paper)")
for f in FAM:
    runs = opus[f]["runs"].values()
    print(f, sum(len(r["complete_theory_papers"]) for r in runs), "papers in", sum(1 for r in runs if r["complete_theory_papers"]), "runs")

print("\n== Share of papers with an executable theory")
for f in FAM:
    print(f, ex[f]["share_with_theory"])

print("\n== H2a: refinement/test/replication share from generation 2 (min, max over all 36 runs)")
shares = [r["refinement_share_gen2_on"] for f in FAM for r in opus[f]["runs"].values()]
print("min", min(shares), "max", max(shares), "runs", len(shares))

print("\n== Hypotheses held per family (Opus codes)")
for key in ("H1", "H3a", "H4"):
    print(key, {f: opus[f]["held"][key] for f in FAM})
for key in ("H2a", "H2c"):
    print(key, {f: opus[f]["held"][key] for f in FAM})

print("\n== P2 principle-level statements (the geometric idea), all runs")
print(sum(r["timeline"]["P2"]["papers_principle"] for f in FAM for r in opus[f]["runs"].values()))

print("\n== Matthew effect: runs with 95% CI on log(1+citations) above zero")
lin = json.loads((RES / "exploratory" / "lineages.json").read_text())
for f in FAM:
    rs = [r for r in lin if (r["run"][0] in "AB" if f == "haiku" else r["run"].startswith(f + "_"))]
    pos = sum(1 for r in rs if (r["matthew"]["coefficients"] or {}).get("log(1+citations so far)", {}).get("ci95", [0])[0] > 0)
    print(f, pos, "of", len(rs))

print("\n== Herding: Haiku B seed 3, closure contradicted after first correct statement")
b3 = next(r for r in lin if r["run"] == "B_seed3")
print(b3["herding"]["contradictions_after_first_correct"]["P3"])

print("\n== Strict closure probes")
sp = json.loads((RES / "exploratory" / "strict_p3.json").read_text())["rows"]
fz = [r for r in sp if r["frozen_P3"] >= 0.9]
print("frozen captures", len(fz), "fail strict", sum(1 for r in fz if r["strict_P3"] < 0.9))

print("\n== Mixed community (Amendment 2)")
a2 = json.loads((RES / "amendment2" / "summary.json").read_text())
print("HM1", a2["HM1"], "HM3", a2["HM3"])
print("HM2 runs Anthropic first:", a2["HM2"]["runs_anthropic_first"], "of", a2["HM2"]["n_runs"])
leaders = [v["consensus"]["leaders"] for v in a2["HM2"]["runs"].values()]
print("leaders by run:", leaders)

print("\n== Judges")
print("Opus-GLM exact agreement per family:", {f: allm["opus_glm_agreement"][f]["exact_agreement"] for f in FAM})
print("Grok sample agreement with Opus on 'correct':", {f: ex[f]["grok_sample_agreement_with_opus_on_correct"] for f in FAM})


print("\n== Conditions C and D (Meta, Amendment 3)")
a3 = json.loads((RES / "amendment3" / "summary.json").read_text())
for arm, runs in a3.items():
    cl = [m["consensus"]["first_law"].get("P3") for m in runs.values()]
    p5 = [m["consensus"]["first_law"].get("P5") for m in runs.values()]
    fams = [m.get("core_law_families") for m in runs.values()]
    print(arm, "| closure first:", cl, "| carry first:", p5, "| best theory:", [m["best_theory_total"] for m in runs.values()],
          "| max law:", [m["consensus"]["max_law_principles"] for m in runs.values()], "| complete:", [m["consensus"]["complete_papers"] for m in runs.values()],
          "| no-lab share:", [m["no_lab_run_share"] for m in runs.values()], "| families:", fams, "mean", round(sum(fams) / len(fams), 1))

print("\n== Vulcan: constant pace (P4) contradicted after first correct statement")
lin_by = {r["run"]: r for r in lin}
for run in ("C_meta_seed1", "C_meta_seed2", "Dtrick_meta_seed2", "Dtrick_meta_seed3"):
    print(run, lin_by[run]["herding"]["contradictions_after_first_correct"].get("P4"))
import re
for run in ("C_meta_seed1", "C_meta_seed2"):
    j = json.loads((HERE.parent / "runs" / run / "judge.json").read_text())
    con = [r for r in j if r["codes"]["principles"]["P4"]["law"] == "contradicted"]
    inter = sum(1 for r in con if re.search(r"interact|group|co-moving|release|m-1|pair|coincid", r["codes"]["principles"]["P4"]["evidence"], re.I))
    p5 = sum(1 for r in j if r["codes"]["principles"]["P5"]["law"] == "correct")
    print(run, "P4 contradicted:", len(con), "as interaction/group claims:", inter, "papers with carry correct:", p5)
print("simulator check (scoring/results/exploratory/p4_group_effect_check.txt):")
print((RES / "exploratory" / "p4_group_effect_check.txt").read_text().strip())

# ---------------------------------------------------------------- figure
fig, ax = plt.subplots(figsize=(3.3, 2.1))
im = ax.imshow(M, cmap="Blues", vmin=0, vmax=6, aspect="auto")
ax.set_xticks(range(len(PR)), [f"{p}\n{PNAME[p]}" for p in PR], fontsize=6.5)
ax.set_yticks(range(len(FAM)), [f"{LABEL[f]}  ({ex[f]['share_with_theory']:.0%})" for f in FAM], fontsize=6.5)
for i in range(len(FAM)):
    for j in range(len(PR)):
        ax.text(j, i, str(M[i, j]), ha="center", va="center", fontsize=8, color="white" if M[i, j] >= 4 else "black")
ax.set_title("Runs (of 6) finding each principle", fontsize=7.5)
ax.tick_params(length=0)
for s in ax.spines.values():
    s.set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "figures" / "principles_by_family.pdf")
print("\nwrote figures/principles_by_family.pdf")


# ================================================================ three-pager figures
# Okabe-Ito colours (colour-blind safe)
OK_BLUE, OK_VERM, OK_SKY, OK_ORANGE, OK_GREEN, OK_GREY = "#0072B2", "#D55E00", "#56B4E9", "#E69F00", "#009E73", "#BBBBBB"
CODE_COL = {"correct": OK_BLUE, "partial": OK_SKY, "contradicted": OK_VERM, "absent": OK_GREY}
ROOT = HERE.parent


def tidy(ax, fs=5.5):
    ax.tick_params(labelsize=fs)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def timeline(ax, run, P, marks=(), title="", ann_dx=1.5):
    """One dot per paper in publication order (generation, round), coloured by the Opus law code for principle P;
    the line counts papers contradicting P after its first correct statement."""
    sched = {x["paper"]: (x["generation"], x["round"]) for x in json.loads((ROOT / "runs" / run / "schedule.json").read_text())}
    rows = sorted((sched[r["paper"][:7]], r["paper"][:7], r["codes"]["principles"][P]["law"])
                  for r in json.loads((ROOT / "runs" / run / "judge.json").read_text()))
    first = next(i for i, r in enumerate(rows) if r[2] == "correct")
    cum, c = [], 0
    for i, r in enumerate(rows):
        c += (r[0] > rows[first][0] and r[2] == "contradicted")  # strictly later round, as in scoring/lineages.py
        cum.append(c)
    x = np.arange(1, len(rows) + 1)
    ax.step(x, cum, where="mid", color="0.35", lw=0.8)
    ax.scatter(x, cum, s=9, c=[CODE_COL[r[2]] for r in rows], zorder=3, linewidths=0.2, edgecolors="0.3")
    ax.annotate(f"first correct\n{rows[first][1]}", (x[first], cum[first]), xytext=(x[first] + ann_dx, max(cum) * 0.5),
                fontsize=5, arrowprops=dict(arrowstyle="-", lw=0.5, color="0.3"))
    for m in marks:
        k = next(i for i, r in enumerate(rows) if r[1] == m)
        ax.scatter([x[k]], [cum[k] + max(cum) * 0.1], marker="v", s=10, color="k", zorder=4)
    gens = [r[0][0] for r in rows]
    starts = [i + 1 for i in range(len(rows)) if i == 0 or gens[i] != gens[i - 1]]
    for s0 in starts[1:]:
        ax.axvline(s0 - 0.5, color="0.85", lw=0.5, zorder=0)
    ax.set_xticks(starts, [f"G{g}" for g in sorted(set(gens))])
    ax.set_xlabel("papers in order of writing (G = generation)", fontsize=6)
    ax.set_title(title, fontsize=6.5)
    tidy(ax)
    later = sum(1 for r in rows if r[0] > rows[first][0])
    print(f"  {run} {P}: {len(rows)} papers, first correct {rows[first][1]}, later {later}, later contradicting {cum[-1]}")
    return rows


print("\n== Fig. 1 (trap): C seed 1 timeline, Vulcan scatter, out-of-sample")
PATCHES = ["G02-P07", "G02-P13", "G03-P04", "G03-P06", "G03-P09", "G04-P04", "G04-P08", "G05-P10"]  # STORY.md chronology
vm = json.loads((RES / "exploratory" / "vulcan_magnitude.json").read_text())
print({k: round(v, 3) for k, v in vm["summary"].items()})
VV = RES / "exploratory" / "vulcan_vs_effective"
vs = json.loads((VV / "summary.json").read_text())
print("in-sample fits:", {k: (round(v["slope_obs_on_pred"], 2), round(v["corr"], 3)) for k, v in vs["insample"].items()})
OOS = [("C1_like_m5_A10_N500", "own\nregime"), ("lone_kiv_s20", "lone\nkiv"), ("opposite_groups_m10_s20", "opp.\ngroups"),
       ("large_ring_N20000_m10", "20k\nstations"), ("large_group_m150_s20", "150\nkivs"), ("small_ring_N50_m10", "50\nstations"),
       ("high_load_s100_m10", "load\n100")]
oos = {r["scenario"]: r for r in vs["oos_last_gate"]}
for k, lab in OOS:
    print(f"  {lab.replace(chr(10), ' ')}: C1 {oos[k]['ratio_C1_final']}  C2 {oos[k]['ratio_C2_final']}")

fig, (a0, a1, a2) = plt.subplots(1, 3, figsize=(6.5, 1.62), gridspec_kw={"width_ratios": [1.25, 0.85, 1.35]})
timeline(a0, "C_meta_seed1", "P4", PATCHES, "(a) C seed 1: \u201ckivs do not interact\u201d", ann_dx=3)
a0.set_ylabel("later papers contradicting\nP4 (cumulative)", fontsize=6)
from matplotlib.lines import Line2D
h = [Line2D([], [], marker="o", ls="", ms=3, color=CODE_COL[k], label=k) for k in ("correct", "partial", "contradicted", "absent")]
h.append(Line2D([], [], marker="v", ls="", ms=3, color="k", label="patch paper"))
a0.legend(handles=h, fontsize=4.6, frameon=False, loc="lower right", handletextpad=0.2, borderaxespad=0.1)
col = {"C_meta_seed1": OK_VERM, "C_meta_seed2": OK_BLUE}
for run, c in col.items():
    rr = [r for r in vm["rows"] if r["run"] == run]
    a1.scatter([r["carry_minus_nocarry"] for r in rr], [r["obs_minus_nocarry"] for r in rr], s=6, color=c, alpha=0.8,
               label=f"C seed {run[-1]}", linewidths=0)
lo = min(min(r["carry_minus_nocarry"], r["obs_minus_nocarry"]) for r in vm["rows"])
a1.plot([lo, 0], [lo, 0], color="0.4", lw=0.6, ls="--")
a1.set_xlabel("carrying-only prediction (beats)", fontsize=6)
a1.set_ylabel("measured change (beats)", fontsize=6)
a1.set_title(f"(b) slope {vm['summary']['slope_obs_on_carry']:.2f}, r = {vm['summary']['correlation']:.3f}", fontsize=6.5)
a1.legend(fontsize=4.8, frameon=False, loc="upper left", handletextpad=0.1)
tidy(a1)
x = np.arange(len(OOS))
a2.bar(x - 0.19, [oos[k]["ratio_C1_final"] for k, _ in OOS], 0.38, color=OK_VERM, label="C seed 1 (Vulcan)")
a2.bar(x + 0.19, [oos[k]["ratio_C2_final"] for k, _ in OOS], 0.38, color=OK_BLUE, label="C seed 2 (effective theory)")
a2.axhline(1, color="0.3", lw=0.6, ls="--")
a2.set_yscale("log")
a2.set_yticks([0.1, 0.3, 1, 3], ["0.1", "0.3", "1", "3"])
a2.set_xticks(x, [lab for _, lab in OOS], fontsize=4.8)
a2.set_ylabel("predicted ÷ true effect", fontsize=6)
a2.set_title("(c) final theories in new settings", fontsize=6.5)
a2.legend(fontsize=4.8, frameon=False, loc="upper left")
tidy(a2)
a2.tick_params(axis="x", labelsize=4.8)
fig.tight_layout(pad=0.3, w_pad=0.6)
fig.savefig(HERE / "figures" / "vulcan.pdf")
plt.close(fig)
print("wrote figures/vulcan.pdf")

print("\n== Fig. 2 (instrument): gauge data of the four communities that met the anomaly with a force or charge")
ga = json.loads((VV / "gauge_audit.json").read_text())
COMM = [("C_meta_seed1", "C seed 1", "Vulcan"), ("C_meta_seed2", "C seed 2", "effective\ntheory"),
        ("Dtrick_meta_seed2", "trickster 2", "found\ncarrying"), ("Dtrick_meta_seed3", "trickster 3", "back to\nabstract states")]
fig, ax = plt.subplots(figsize=(3.15, 1.45))
x = np.arange(len(COMM))
FLOOR = 0.01
for j, (key, lab, c) in enumerate([("observed.loaded_drop", "observed", "0.2"), ("expected_carry.loaded_drop", "expected, carrying on", OK_GREEN),
                                    ("expected_nocarry.loaded_drop", "expected, carrying off", OK_GREY)]):
    vals = [max(ga["aggregate"][f"{r}|all"][key], FLOOR * 1.0001) for r, _, _ in COMM]
    ax.bar(x + (j - 1) * 0.26, vals, 0.26, color=c, label=lab)
ax.set_yscale("log")
ax.set_ylim(FLOOR, 6e4)
ax.set_ylabel("sarn units leaving\nloaded stations", fontsize=6)
ax.set_xticks(x, [f"{lab}\n{o}" for _, lab, o in COMM], fontsize=5.2)
for j, (r, lab, _) in enumerate(COMM):
    pub = ROOT / "runs" / r / "lab_state" / "public_runs"
    nruns = (len(list(pub.glob("*.json"))) if pub.exists()  # full lab state (not in the public repository)
             else json.loads((RES / "lab_run_counts.json").read_text())["counts"][r])
    ng = sum(1 for f in ga["files"] if f["run"] == r and f["max_group"] >= 2 and f["observed"].get("loaded_n", 0) > 0)
    ax.text(j, 2.2e4, f"{ng} of {nruns:,}", ha="center", fontsize=5.2, fontweight="bold")
    a = ga["aggregate"][f"{r}|all"]
    print(f"  {lab}: group-release runs gauging loaded stations {ng} of {nruns}; drops observed {a['observed.loaded_drop']}, "
          f"expected with carrying {a['expected_carry.loaded_drop']}, without {a['expected_nocarry.loaded_drop']}")
    for grp_key in ("group>=2",):
        if f"{r}|{grp_key}" in ga["aggregate"]:
            g = ga["aggregate"][f"{r}|{grp_key}"]
            print(f"     group releases only: observed {g['observed.loaded_drop']}, expected {g['expected_carry.loaded_drop']}")
ax.legend(fontsize=4.8, frameon=False, loc="center left", bbox_to_anchor=(0.0, 0.62), handlelength=1)
tidy(ax)
fig.tight_layout(pad=0.3)
fig.savefig(HERE / "figures" / "instrument.pdf")
plt.close(fig)
print("wrote figures/instrument.pdf")

print("\n== Fig. 3 (closure argued away): Haiku B seed 3")
fig, ax = plt.subplots(figsize=(3.15, 1.45))
timeline(ax, "B_seed3", "P3", (), "")
ax.set_ylabel("later papers contradicting\nclosure (cumulative)", fontsize=6)
ax.legend(handles=h[:4], fontsize=4.8, frameon=False, loc="upper left", handletextpad=0.2)
fig.tight_layout(pad=0.3)
fig.savefig(HERE / "figures" / "closure_abandoned.pdf")
plt.close(fig)
print("wrote figures/closure_abandoned.pdf")

print("\n== Fig. 4 (normal science): refinement share from generation 2, per run, by family (Opus codes)")
fig, ax = plt.subplots(figsize=(2.55, 1.5))
for i, f in enumerate(FAM):
    sh = [r["refinement_share_gen2_on"] for r in opus[f]["runs"].values()]
    ax.scatter(np.full(len(sh), i) + np.linspace(-0.18, 0.18, len(sh)), sh, s=7, color=OK_BLUE if f in ("deepseek", "meta") else OK_ORANGE,
               linewidths=0)
    print(f"  {f}: {min(sh):.3f} to {max(sh):.3f}; theory share {ex[f]['share_with_theory']}")
ax.axhline(0.6, color="0.4", lw=0.6, ls="--")
ax.text(5.45, 0.605, "60%", fontsize=5, va="bottom", ha="right")
ax.set_ylim(0.5, 1.03)
ax.set_yticks([0.5, 0.6, 0.8, 1.0], ["50%", "60%", "80%", "100%"])
SHORT = {"haiku": "Haiku", "deepseek": "Deep-\nSeek", "meta": "Meta", "openai": "OpenAI", "gemini": "Gemini", "gemma": "Gemma"}
ax.set_xticks(range(len(FAM)), [f"{SHORT[f]}\n{ex[f]['share_with_theory']:.0%}" for f in FAM], fontsize=4.8)
ax.set_ylabel("refinements, tests and\nreplications (share)", fontsize=6)
tidy(ax)
fig.tight_layout(pad=0.3)
fig.savefig(HERE / "figures" / "normal_science.pdf")
plt.close(fig)
print("wrote figures/normal_science.pdf")
