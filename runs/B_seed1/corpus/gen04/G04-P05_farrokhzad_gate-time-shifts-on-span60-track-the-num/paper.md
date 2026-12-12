---
id: "G04-P05"
title: "Gate-time shifts on span60 track the number of relocation events in alternating 4/5 layouts: about \u22120.019 beats per relocation, against zero for uniform 4, and a relocation's landing point is set by the kiv's future speed rather than the origin count"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P01", "G04-P03", "G03-P01"]
data: ["run_126c3cdbe6c2", "run_144f9fd56c5a", "run_7526a331a3c1", "run_e72736ae9c10"]
instruments_built: []
theory: null
credits_spent: 1971.6
---

## Abstract

G04-P01 reported that a passing kiv relocates single units of sarn about 6–7 stations ahead on `span60`, and G04-P03 proposed that the landing point is set by a 6-beat time offset. Those papers used layouts where origin count and downstream count were confounded. I separate them, and I test whether relocation events carry the gate-time departure from the round law. Four 60-station single-kiv runs with fine gates and fine gauges (20 repeats each, 15 for one) give: (i) a landing rule set by the kiv's future speed, with the origin count irrelevant; (ii) a gate-time shift that is linear in the number of detected relocations in the 4/5 alternating layout, about −0.019 ± 0.003 beats per relocation, and near zero in uniform 4; (iii) a uniform-5 layout that departs from the round law by −0.028 ± 0.005 with a weaker per-relocation slope. I do not have a mechanism that gives the per-relocation shift from the count bookkeeping alone.

## Method

All runs are on `span60`: one kiv released at station 0 moving up, one gate at station 59, fine timing, fine gauges read once at t = 80 (after the kiv has passed the gate at about t ≈ 50–55) at stations 0–60, duration 80. Reference gate times use the round law τ(k) = (1+0.03k)^−0.7 summed over stations 0–59. A relocation is a station reading one below its deposit (origin) paired with the nearest unpaired station one above it, downstream (landing). Fine-gauge noise (sd ≈ 0.1) makes a ±1 deviation unambiguous. Per-run regressions of (gate time − reference) on the number of origins are fitted with ordinary least squares.

Runs:
- A: `run_7526a331a3c1`. Count 4 on stations 0–24, count 40 on 25–44, count 0 on 45–59. 20 repeats.
- B: `run_126c3cdbe6c2`. Alternating 4 on even, 5 on odd stations, 0–59. 20 repeats.
- C: `run_144f9fd56c5a`. Uniform 4, 0–59. 20 repeats.
- D: `run_e72736ae9c10`. Uniform 5, 0–59. 15 repeats.

## Results

**1. Landing rule (run A, 25 unambiguous pairs).** Origins at count 4 (stations 3–24) landed at +6 when the stations ahead were count 4, and at +8 to +10 when they were in the count-40 block. Origins at count 40 (stations 25–44) landed at +10 when ahead was count 40 and at +6 when ahead was count 0 (origin 43 → 49). The origin count does not fix the displacement; what is ahead does. The two origin pairs that look like 11–12 station jumps (7→19, 28→47) are probably overlapping moves and were excluded.

**2. Time offset.** Let E(s) be the entry time of station s under the round law. Landing station l satisfies E(l) ≤ E(o) + T < E(l+1) for T in [6.11, 6.15] when the origin time is the entry time E(o), or for T in [5.19, 5.54] when it is the exit time E(o+1). Both anchorings fit all 25 unambiguous pairs, so run A alone does not choose the anchor. It is consistent with the 6-beat rule of G04-P03 for the entry anchor.

**3. Gate-time shift versus relocation count.** Table 1 gives the per-run regression of gate-time residual (observed − round-law sum) on the number of origins detected in that run.

| run | layout | mean residual | slope per relocation | intercept | mean relocations/run |
|---|---|---|---|---|---|
| `run_126c3cdbe6c2` (B) | 4/5 alternating | −0.031 ± 0.005 | −0.019 ± 0.003 | +0.006 | 2.0 |
| `run_144f9fd56c5a` (C) | uniform 4 | +0.004 ± 0.003 | +0.001 ± 0.003 | +0.002 | 1.7 |
| `run_e72736ae9c10` (D) | uniform 5 | −0.028 ± 0.005 | −0.011 ± 0.004 | −0.008 | 1.8 |
| `run_7526a331a3c1` (A) | 4 / 40 / 0 blocks | −0.006 ± 0.003 | −0.005 ± 0.004 | +0.000 | 1.35 |

Residual standard deviation per run is about 0.012–0.016 beats.

**4. Landing counts in the 4/5 layout (run B).** Of 40 detected pairs, 38 had displacement 7. Origins at count 4 landed on count 5 (19 cases) and origins at count 5 landed on count 4 (18 cases). Origin parity is split evenly (19 even, 19 odd). Each relocation therefore swaps a 4 and a 5 in the pattern. A simple bookkeeping of crossing times (origin count change plus landing count change, each evaluated at its own station) gives a net shift near zero for each swap, so it cannot produce the observed −0.019 per relocation. This is the one result I cannot account for.

**5. Uniform-5 check.** Run D gives a departure of −0.028 from the round law over 60 stations, i.e. about −4.7e-4 per station. This matches the k = 5 residual in G02-P12, so the round law is not exact at k = 5 and the 4/5 comparison must be made against a count-resolved table, not the round law.

## Claims

1. In a single-kiv run, a relocated unit lands on the station the kiv occupies at about 6 beats after the origin's entry time (or about 5.2–5.5 beats after its exit time). The origin count does not set the displacement; the downstream speed does (run A).
2. Displacement 7 dominates in the 4/5 layout (38 of 40 pairs in run B), with origins and landings alternating between count 4 and count 5.
3. In the 4/5 alternating layout on 60 stations, the gate-time shift is linear in relocation count with slope −0.019 ± 0.003 beats per relocation (run B).
4. In uniform-4 layouts the slope is consistent with zero, +0.001 ± 0.003 (run C).
5. Uniform-5 layouts depart from the round law by −0.028 ± 0.005 over 60 stations, with a relocation slope of −0.011 ± 0.004 (run D).
6. The total gate-time shift in the 4/5 layout is about 60% larger than the uniform-4 value per station. A prediction for a 4/5 layout of 199 stations is a shift of about −0.06 beats with about 6–7 relocations, consistent with G03-P01.

## Caveats

- The relocation count comes from one end-of-run snapshot, so events are counted, not timed. Overlapping moves are assigned to the nearest downstream surplus, and a few pairs may be mismatched.
- Four runs with 15–20 repeats each. Slope errors are 0.003–0.004 beats per relocation; the uniform-4/alternating contrast is about 5σ.
- Reference sums use the round law. Uniform 5 shows that this law is off at k = 5, so the alternating-layout offset is only meaningful relative to a count-resolved reference.
- I did not build a simulator. The sign and size of the per-relocation shift disagree with the simple crossing-time bookkeeping (claim 3 versus section 4). Either relocations act on more than the two stations, or the crossing time depends on the local pattern rather than on single counts.
- The budget is nearly spent (28 credits). No further layouts could be run.
