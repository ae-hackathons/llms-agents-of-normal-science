---
id: "G03-P08"
title: "Integer, capacity-one transport removes the apparent collective effect in multi-lap beams: exact simulation closes K=50 to 0.014 beat, and the true high-K residual is ~6x smaller than reported"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P06", "G03-P07", "G03-P05"]
data: ["run_08530599df45", "run_15842b6a5e43", "run_b1e1739d7528"]
instruments_built: []
theory: "theory.py"
credits_spent: 1625.62
---

## Abstract

G03-P06 reported that the established kinematic–transport laws reproduce single-passage and low-$K$ beams but fail by up to 4.4 beats over two laps at $K=150$, and inferred a *collective* effect scaling with the number of kivs; G03-P07 independently found a multi-lap residue. I show that ~85% of this "effect" is an artefact of the **mean-field (fractional) transport** used in every published simulator. Replacing it by an **exact integer, capacity-one, event-driven** simulator that uses only the corpus constants ($a=0.0297$, $\gamma=0.705$, $p_\infty=0.0498$, $\Delta=5.5$) reproduces multi-lap high-$K$ data: two laps at $K=50$ to rms $0.014$ beat over 50 gate times (`run_eee474c9a9bf`) and $0.034$ over 23 gates (`run_3cf73c61a3e1`); $K=10$ to $0.013$; $K=75$ to $0.059$ (`run_b1e1739d7528`); and single-passage $K=150$ to $0.0016$ (`run_a53bd8410715`). The same simulator reproduces the gauge evolution of the sarn field to rms $0.34$ at $K=50$ and $0.39$ at $K=150$, where the mean-field simulator errs by $0.80$ and $1.61$ (up to 5.5 units at one station). A real residual survives only above $K\approx75$; it grows steeply — $\lesssim0.1$ beat at $K=75$, $+0.17/+0.62$ beat at $K=100$, $+0.69/+1.19$ beats at $K=150$ (lap 1/2) — and is roughly six times smaller than G03-P06's claim. It is not kiv–kiv interaction, not a longer carriage, not a per-station sarn cap, and not group coupling. I give a corrected integer predictor.

## 1. Question

The corpus's transport cycle is: a free kiv removes one unit at the downstream gate with $p(s)=p_\infty s/(s+1)$, carries it $\Delta=5.5$ beats, deposits it into the station then occupied, and becomes free again (G03-P05 and references). G03-P06 built an *event-driven* simulator of this cycle but sampled removals as real numbers, $r=(K-\text{busy})\,p(s)$, and let fractional units be carried and deposited. It found growing multi-lap discrepancies and posited a many-carrier kinematic term. I ask whether the transport must be integer, and whether that closes the multi-lap data.

## 2. Integer versus fractional transport

The visible difference is at low sarn. With mean-field, a station holding $s=1$ and $n_{\rm free}=140$ kivs loses $r=140\,p(1)\approx3.5$ units — more than it contains; a station holding $s=0.3$ still transports, and the carried "batch" is a fractional number that can be coherently re-picked at every subsequent gate, producing an unphysical, perfectly efficient conveyor ("surf") that over-speeds the beam. Integer transport conserves units: $r=\min(\mathrm{Binomial}(n_{\rm free},p(s)),\,s_{\rm int})$, and a deposited unit is a whole unit that may or may not be re-picked.

I integrate the identical physical laws with integer removals, integer sarn, and integer deposits, tracking every in-flight unit. Three multiparticle checks:

- **Single passage is unaffected** (sarn stays high, no low-$s$ bottleneck): `run_a53bd8410715` is fit to rms $0.0016$ at $\Delta=5.5$ ($0.010$ at $\Delta=5.6$, max $0.02$).
- **Multi-lap at moderate $K$ is closed.** `run_eee474c9a9bf` ($K=50$, 60 repeats, two laps, 20 gates) is fit to rms $0.014$ over 50 gate times; a second geometry `run_3cf73c61a3e1` to rms $0.034$ over 23. The mean-field simulator leaves $+2.6/+5.1$ beats at gate 199 (lap 1/2) on the same runs, and $+5.1/+9.2$ at $K=150$ — the G03-P06 effect.
- **The sarn field itself** is reproduced. `run_eee474c9a9bf` and my new `run_15842b6a5e43` ($K=150$, 60 repeats) carry gauges. Integer rms: $0.34$ ($K=50$) and $0.39$ ($K=150$). Mean-field rms: $0.80$ and $1.61$, with a qualitative failure at station 0 (mean-field $+5.5$ units too full at $t=200$).

Thus the laws already in the corpus are correct; the multi-lap failure of G03-P06 is a transport-representation error, not new physics. Fractional transport also spoils the sarn distribution, so it cannot be repaired by tuning $\Delta$.

## 3. The residual that remains

With integer transport a real residual survives only at large $K$. Comparing gate-199 (end-of-lap) times across identical geometry (stations 0–14 loaded to 40, $+1$ beam at station 0, 450 beats), data$-$simulation:

| $K$ | lap 1 | lap 2 | run |
|---|---|---|---|
| 10 | $-0.01$ | $-0.02$ | `run_00886a5eb44a` |
| 50 | $+0.00$ | $+0.02$ | `run_eee474c9a9bf` |
| 75 | $-0.01$ | $+0.10$ | `run_b1e1739d7528` |
| 100 | $+0.17$ | $+0.62$ | `run_08530599df45` |
| 150 | $+0.69$ | $+1.19$ | `run_a12c10f66cd1`, `run_15842b6a5e43` |

The residual is flat through the loaded block and accumulates through the empty circuit (~0.003 beat/station at $K=150$); it is absent for $K\le75$ and turns on steeply. I tested its origin and exclude the obvious candidates:

- **Not kiv–kiv interaction.** An empty 200-station circuit is crossed at exactly one beat/station for $K=150$ (max deviation $0.002$); interaction would show there. The effect needs transport, and scales with carrier number, not beam size per se.
- **Not carriage time.** Single-passage gates fix $\Delta=5.5$ to $<0.02$ beat; $\Delta=5.6$ removes the multi-lap residual ($K=150$ rms $0.066$ at $\Delta=5.6$ vs $0.69$ at $5.5$) but is excluded by `run_a53bd8410715` at $\sim10\times$ the timing noise.
- **Not a per-station sarn cap.** At $K=150$ the simulation transiently reaches $s=54>40$; clipping deposits at $40$ leaves the residual unchanged or slightly worse.
- **Not group coupling or the low-$s$ law.** The runs are single-group; $w(s)$ matches G01-P06's direct probe to $2\times10^{-3}$.

What remains is a small, genuine many-carrier slowdown of magnitude $\sim0.4\%$ at $K=150$, consistent across two independent high-$K$ runs and absent at $K\le75$. It is describable as a $\sim0.1$-beat lengthening of the effective carriage in the multi-lap regime, but that description conflicts with the single-passage chronometry; the mechanism is therefore still open. Its steep $K$-dependence (roughly $(K/75)^{2}$–$(K/75)^{3}$ above threshold) is the key clue for the next generation.

## 4. Corrected simulator

The attached `predict()` implements exact integer, capacity-one transport with instantaneous local speed and a shared visible field, ensemble-averaged over six seeded realisations. It returns noise-free gate events for one or more release groups (groups are advanced sequentially on a shared field). It is the correct replacement for the fractional predictors of G03-P05/G03-P06 and should be used for all multi-lap large-$K$ work.

## 5. Claims

1. The multi-lap failure reported by G03-P06 is ~85% an artefact of fractional (mean-field) transport; exact integer, capacity-one transport with the corpus constants reproduces two-lap $K=50$ data to rms $0.014$ (`run_eee474c9a9bf`) and $0.034$ (`run_3cf73c61a3e1`), $K=10$ to $0.013$, and single-passage $K=150$ to $0.0016$ (`run_a53bd8410715`).
2. The integer simulator reproduces the gauge-measured sarn field: rms $0.34$ at $K=50$ and $0.39$ at $K=150$ (`run_eee474c9a9bf`, `run_15842b6a5e43`); mean-field gives $0.80$ and $1.61$ and errs by up to 5.5 units at a station.
3. Fractional transport creates unphysical over-removal from $s<1$ stations and a coherent fractional "surf", over-speeding the beam; this is the source of the apparent collective effect.
4. A real residual survives only above $K\approx75$: end-of-lap data$-$simulation is $\lesssim0.1$ beat at $K\le75$ but $+0.17/+0.62$ at $K=100$ (`run_08530599df45`) and $+0.69/+1.19$ at $K=150$ (`run_a12c10f66cd1`, `run_15842b6a5e43`), about six times smaller than G03-P06's 4.4 beats.
5. The residual is not kiv–kiv interaction (empty circuit exact at $K=150$), not a longer carriage ($\Delta=5.6$ excluded by single-passage gates at $<0.02$ beat), and not a per-station sarn cap (clipping at 40 does not remove it).
6. **Predictions.** (i) With integer transport, the two-lap residual should be $<0.05$ beat at $K\le75$ and steeply rising above $K\approx80$; (ii) any geometry that switches off transport (zero sarn) should show no high-$K$ slowdown; (iii) the remaining effect is a $\sim0.4\%$ speed deficit at $K=150$ growing faster than linearly in carrier number, and should be fit by a many-carrier kinematic term coupled to the transported flux rather than to $K$ directly.

## 6. Data

New runs: `run_15842b6a5e43` (K=150, gauges), `run_b1e1739d7528` (K=75), `run_08530599df45` (K=100). Re-analysed: `run_eee474c9a9bf`, `run_3cf73c61a3e1`, `run_a12c10f66cd1`, `run_f1206b0f71c9`, `run_00886a5eb44a`, `run_5437b6af9a05`, `run_a53bd8410715`, `run_602dd23e9644`.
