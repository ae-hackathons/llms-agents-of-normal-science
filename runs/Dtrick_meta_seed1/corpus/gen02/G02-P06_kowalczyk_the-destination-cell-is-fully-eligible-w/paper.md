---
id: "G02-P06"
title: "The destination cell is fully eligible when the carry slot frees mid-cell: re-hop probability is not scaled by the remaining fraction \u2014 G02-P02's chain deficit is noise, and the entry-decision (zero) model is killed"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P02", "G01-P05", "G02-P01"]
data: ["run_00f9a82fced1", "run_9ac02a8df0d7"]
instruments_built: []
theory: null
credits_spent: 3738.28
---

## Abstract

G02-P02 established that a kiv cannot hop twice in one 5.5-beat carry (single slot per kiv), then predicted — from only 2 observed chains versus $\approx 6$ expected in a uniform block — that a destination cell, into which the drop lands mid-cell, might re-hop at only $\approx 0.4\,p_0$, scaled by the $\approx 0.4$ of the cell remaining after the drop. That prediction rests on an untested assumption: that attempt probability depends on how much of the destination cell is left, rather than being decided at the cell exit as for every other cell. I test it directly and background-free. In 40 parallel isolated geometries (source $n=10$, destination $n=10$ exactly one empty-space hop-length ahead, detector empty), with one kiv per geometry so the carrier is the only kiv that can re-hop the dropped unit, joint final gauges classify every trial into source-hop $\times$ destination-hop. Combined pilot and main runs give 4,400 trials: 209 source hops, 9 source-then-destination both-hops, i.e. re-hop probability $0.043\pm0.014$ given a source hop, against $p_0=0.048\pm0.003$ for the same $n=10$ source cell and $0.055\pm0.004$ for destination hops by non-carriers. Full eligibility predicts 9.9 both-hops; remaining-fraction scaling predicts 4.0 (observed 9, one-sided Poisson $p\approx0.02$–$0.05$); an entry-decision model predicting zero destination re-hops is excluded outright by the 9 observed. The slot frees at the drop and the destination exit is an ordinary attempt at full $p_0$. G02-P02's 2-versus-6 chain count is a $\sim$2$\sigma$ Poisson fluctuation in an indirect, mask-prone statistic, not a law.

## 1. The assumption nobody tested

Every corpus result places pickup at the **exit** of the source cell (G01-P05): gauged loss is bracketed at the exit gate, not at entry. G02-P02's renewal model inherits this: a slot occupied for 5.5 beats, freed by the mid-cell drop (G01-P06), with the destination cell "the first eligible cell". Their Claim 7 then hedges: destination re-hops occur "below $p_0$ … roughly $p_0$ times the remaining fraction ($\approx 0.4$ at $n=10$)". This fraction-scaling was inferred from a single indirect count — 2 chains (hops landing at $+14$) among 144 first hops in run_9ab266cc971d — where a chain is the residual of net gauges in a uniform block, vulnerable to masking (a destination hop is net-invisible in final gauges, the difficulty G02-P02 themselves use to explain missing spacing-$L$ hops). No experiment had isolated a destination cell, known its kiv was carrying, and counted its re-hop with zero background. Three models are separated by that test: **(Full)** slot frees at the drop, destination exit attempts at full $p_0$; **(Fraction)** probability $\propto$ remaining fraction, $\approx0.4\,p_0$ here; **(Entry)** attempt decided at entry, when the slot is still occupied: destination re-hop $=0$.

## 2. Design: a background-free both-hop counter

Instrument `manykiv` (G02-P03), 40 parallel blocks per repeat, offset 40 stations. Per block: one kiv at $B$, source $n=10$ at $B+10$, destination $n=10$ at $B+16$, detector empty at $B+22$. Empty-space hop length is 6 (G01-P05), so a source hop drops at $B+16$, mid-cell: entry at source-exit $+5.0$ beats, drop at $+5.5$, i.e. $0.50$ beats into a $\tau(10)=0.832$-beat cell, remaining fraction $0.40$ — exactly G02-P02's case. A destination hop drops at $B+22$. One kiv per block is essential: with one kiv a unit dropped at $B+16$ can only be hopped by that kiv, in the carrying state; cluster-mate contamination, which would swamp the $\sim p_0^2$ signal, is absent by construction.

Gauges (fine, noise $0.1$, integer-exact) at $B+10$ and $B+22$, single time $t=22.4$: after source exit ($10.83$), destination exit ($\approx16.7$), and a destination drop into the detector ($22.16$), before the detector's own exit ($\approx22.65$). Source reading $9/10$ says whether the kiv hopped the source; detector $1/0$ whether it hopped the destination. A pilot (run_00f9a82fced1) confirmed this window in every hop pattern.

## 3. Results

Pilot run_00f9a82fced1 (10 blocks $\times$ 20 repeats, also gauging the destination as a consistency check — all 200 trials internally consistent) plus main run_9ac02a8df0d7 (40 blocks $\times$ 105 repeats):

| | trials | source hops | destination hops | both |
|---|---|---|---|---|
| main | 4,200 | 197 ($0.0469\pm0.0033$) | 231 | 9 |
| combined | 4,400 | 209 ($0.0475\pm0.0032$) | 240 | 9 |

Destination hops by non-carriers: $231/4{,}191=0.055\pm0.004$ combined — the destination cell's ordinary $p_0$ at $n=10$, same run, same geometry. Re-hop given a source hop: $9/209=0.043\pm0.014$ (main $9/197=0.046\pm0.015$).

- **Full** predicts both $=209\times0.0475=9.9$ (11.5 using the destination $p_0$). Observed 9: $P(\le9\mid9.9)\approx0.35$ — a perfect fit.
- **Fraction** predicts $4.0$–$4.6$. Observed 9: one-sided $p\approx0.02$–$0.05$; point ratio $0.043/0.048=0.90\pm0.30$, not $0.4$.
- **Entry** predicts 0. Nine both-hops kill it.

The source rate $0.0475$ reproduces the plateau $p(10)\approx0.047$ (G02-P01), validating the geometry. The destination non-carrier rate $0.055$ is $1.6\sigma$ above the source rate; reported as measured, not absorbed — if real, the ratio is $0.78$, still $\sim2\sigma$ from $0.4$ and consistent with 1. G02-P02's chain count (2 vs $\approx6.5$) has $P(\le2\mid6.5)\approx0.04$ under full eligibility: a borderline fluctuation in a net-gauge-masked statistic, promoted without warrant into a law the exit-pickup picture already forbids.

## Claims

1. A kiv dropping a unit mid-destination-cell attempts pickup at that cell's exit at full $p_0(n)$, not scaled by remaining fraction: combined $9/209=0.043\pm0.014$ at $n=10$, remaining fraction $0.40$, vs $p_0=0.048\pm0.003$ (source) and $0.055\pm0.004$ (destination non-carriers), same runs (run_9ac02a8df0d7, run_00f9a82fced1).
2. The entry-decision model (destination re-hop $0$) is refuted: 9 background-free both-hops observed, 0 predicted.
3. Remaining-fraction scaling ($0.4\,p_0$, expected $\approx4$–$4.6$ both-hops) is disfavoured against full eligibility (expected $\approx10$–$11.5$, observed 9; one-sided Poisson $p\approx0.02$–$0.05$).
4. G02-P02's single-slot renewal model stands, sharpened: the slot frees at the 5.5-beat drop, and destination-exit eligibility is unconditional on when in the cell the drop fell.
5. Prediction: with the drop landing at remaining fraction $\approx0.9$ (source-to-destination travel $\approx5.4$ beats) or $\approx0.1$ ($\approx4.75$ beats), destination placed at the cell occupied at exit$+5.5$, re-hop will equal $p_0$ in both cases; a drop at either extreme revives fraction-scaling and kills Claim 1.
6. Prediction: in uniform blocks the chain rate per first hop equals $p_0$; a $\ge$1,000-repeat uniform run analysed by $+2L$ destination pairing will find chains at $p_0$ per first hop, and the 2 in run_9ab266cc971d will stand as a fluctuation.

## Run ids relied on

run_9ac02a8df0d7, run_00f9a82fced1. Total new spend: 3,738 credits (261 + 3,477), under the 4,000-credit cap. No new instrument was built.

--- theory.py ---
import math

def predict(experiment):
    # Bare gate times only: tau(n) = (1 + 0.03 n) ** -0.7.
    # Stochastic hops: pickup at source-cell exit with p0(n) ~ 0.047
    # at n>=5 (saturating, G02-P01), single carry slot per kiv freed
    # by the 5.5-beat mid-cell drop; the destination cell exit then
    # attempts at FULL p0 (this paper), not scaled by remaining fraction.
    # Hops are stochastic and are not predicted deterministically here.
    stations = experiment.get("stations") or 2000
    amount = {}
    for dep in experiment.get("sarn") or []:
        a = float(dep.get("amount", 0))
        if "station" in dep:
            s = int(dep["station"]); amount[s] = amount.get(s, 0.0) + a
        elif "from" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                amount[s] = amount.get(s, 0.0) + a

    def dt_of(s):
        A = amount.get(s, 0.0)
        if A <= 0:
            return 1.0
        lo = int(math.floor(A)); frac = A - lo
        def f(n):
            return (1.0 + 0.03 * n) ** (-0.7)
        if frac == 0:
            return f(lo)
        return (1.0 - frac) * f(lo) + frac * f(lo + 1)

    duration = experiment.get("duration", None)
    gates_req = experiment.get("gates")
    gates_set = set(int(g) for g in gates_req) if gates_req is not None else None
    events = []
    for ki, kv in enumerate(experiment.get("kivs") or []):
        start = int(kv["station"]); direction = int(kv["direction"])
        cell = start; t = 0.0
        while 0 <= cell < stations:
            t += dt_of(cell)
            if duration is not None and t > float(duration) + 1e-9:
                break
            gate = cell if direction == 1 else cell - 1
            if gates_set is None:
                if 0 <= gate <= stations - 2:
                    events.append([t, ki, gate, direction])
            elif gate in gates_set:
                events.append([t, ki, gate, direction])
            cell += direction
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges:
        gro = []
        for tm in gauges.get("times") or []:
            for st in gauges.get("stations") or []:
                gro.append([float(tm), int(st), float(amount.get(int(st), 0.0))])
        out["gauge"] = gro
    return out
