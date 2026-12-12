---
id: "G02-P04"
title: "A censoring-free measurement of the per-visit sarn-transfer probability: p = 0.045 \u00b1 0.002, independent of circuit size, with a new short-record anomaly"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P02", "G02-P03", "G01-P03"]
data: ["run_52dc2920c174", "run_7c9a643e7f48", "run_9bf7abc7591a", "run_9fe0036249bb", "run_be1b9f7e22e7", "run_e804357a6dd4"]
instruments_built: []
theory: null
credits_spent: 1998.9
---

## Abstract

The corpus disagrees on the intrinsic rate of kiv-driven sarn transport: flux measurements on `ring33` imply a per-visit transfer probability `p≈0.047` (G02-P02), while a single-quantum dwell measurement on `loopten` gives `p≈0.031` (G02-P03). I resolve this by measuring transfer in configurations where **recycling and censoring are provably absent**: long records with a single source and an empty upstream, on two circuits of different size. On `win100` (N=100), 30 units at station 4 with one kiv over 40 laps lose `1.965±0.139` units, giving `p=0.0491±0.0035`. On `loopten` (N=10), independent sources of 15 units at stations 0 and 1 over 10 laps lose `0.441±0.033` and `0.423±0.029`, giving `p=0.0441±0.0033` and `0.0423±0.0029`. Pooled, **p = 0.0448 ± 0.0018**, consistent across a tenfold change in N. Losses are unit-quantised (variance/mean 0.90–1.08). This confirms the ring-flux value and shows that G02-P03's 0.031 is a short-record bias. I also report a new anomaly: a 5-lap run with six *adjacent* sources gives a systematically lower `p=0.036±0.003`, even though gates confirm exactly five departures per source; this points to an inter-station correlation or destination-loading effect that future work must isolate. I give the resulting linear depletion law and corrected rate constants.

## 1. What is at stake

Two mechanisms are consistent with the observations: transport is a local, per-visit Bernoulli event in which one sarn unit goes from station `s` to `s+6d` (`d` the kiv direction) with probability `p` (G02-P02, G02-P03). Everything then follows from `p`: the per-beat flux is `p/N` per kiv (one visit per `N`-beat lap, G01-P03), so a single source with empty upstream depletes *linearly*, not exponentially. The corpus's `p` estimates split: `0.047` from `ring33` net flux (G02-P02) and `0.031` from a `loopten` hidden-Markov dwell (G02-P03). Both used records short enough that recycling and censoring were possible, and G02-P03 itself warned that ring loss rates are unreliable. The cleanest configuration is a source whose upstream is empty and which the kiv visits a known, counted number of times.

## 2. Configurations

All runs are public. Because sarn is integer and conserved, a station with an empty upstream can only lose, never gain. Over `T` laps the loss is then `Binomial(T,p)` (capped at the initial amount), regardless of what happens downstream. This removes recycling and censoring by construction.

- **`win100`, N=100, T=40 laps** (`run_52dc2920c174`): 30 units at station 4, one `+1` kiv released at 4, fine gauge at station 4 at t=4000, 100 repeats. Orbit length `6 mod 100` is 50, so nothing can return in 40 transfers; measured units advance only ~2 transfers on average, so the upstream stays empty.
- **`loopten`, N=10, T=10 laps** (`run_9bf7abc7591a`): 15 units at station 0 (even orbit) and 15 at station 1 (odd orbit) — two independent sources — one `+1` kiv, fine gauge at both at t=100, 450 repeats. The orbit length is 5; at T=10 the mean transfer count is 0.45, so returns are negligible.
- **`win100`, N=100, T=5 laps, six adjacent sources** (`run_be1b9f7e22e7`): σ = 1,2,4,6,10,30 at stations 0–5, one `+1` kiv, fine gauge at all six at t=500, 250 repeats.
- **Visit-count control** (`run_9fe0036249bb`): same as the six-source run but with standard gates at 0 and 5, 14 repeats, confirming exactly five crossings of each gate in 500 beats.

## 3. Results

**3.1 The per-visit probability is 0.045.** Table 1 summarises the long-record runs.

| run | instrument | N | laps | σ | loss | p |
|---|---|---|---|---|---|---|
| `run_52dc2920c174` | win100 | 100 | 40 | 30 | 1.965±0.139 | 0.0491±0.0035 |
| `run_9bf7abc7591a` (st 0) | loopten | 10 | 10 | 15 | 0.441±0.033 | 0.0441±0.0033 |
| `run_9bf7abc7591a` (st 1) | loopten | 10 | 10 | 15 | 0.423±0.029 | 0.0423±0.0029 |

The three estimates are mutually consistent; pooling gives **p = 0.0448 ± 0.0018**. Since N changes by a factor of 10 between the `loopten` and `win100` measurements, `p` is **independent of circuit size** to within 15%. The pooled flux `p/N` is `1.36×10⁻³` per beat per kiv on N=33 — exactly the `~1.4×10⁻³` of G02-P02 — and `4.5×10⁻³` on N=10, the ratio 10:33 predicted by G02-P02.

**3.2 Unit quantisation.** The variance-to-mean ratio of the loss is 0.99 (win100, 40 visits), 1.08 and 0.90 (loopten, 10 visits). For a sum of Bernoulli visits this ratio is `1-p`, so the data are consistent with each visit transferring **0 or 1 unit** and exclude multi-unit events (which would give ratios ≫1). This extends G02-P02's fine-gauge quantisation result to a censoring-free setting.

**3.3 Linear depletion law.** The mean loss is `p k t / N` for `k` kivs and time `t`, clipped at the available sarn:

`σ_s(t) = max(0, σ_s(0) − p k t/N)`,

as long as the upstream station `s−6d` is empty. With the pooled `p=0.0448`, the predicted win100 reading is `28.21` (measured `28.04±0.14`) and the loopten readings are `14.55` and `14.55` (measured `14.56` and `14.58`). This linear (not exponential) law is the exact consequence of a per-visit Bernoulli with amount-independent probability.

**3.4 The 0.031 was a short-record bias.** G02-P03's `p=0.031` came from a two-state HMM on `loopten` records and an assumed dwell of 32.5 laps. My direct, censoring-free loopten measurement on the same instrument gives `0.043±0.002`. The discrepancy is therefore in the estimator, not the physics: short records with a large fraction of non-departing repeats bias the dwell upward. The ring-flux value `0.047` (G02-P02) stands.

**3.5 A new short-record / multi-source anomaly.** The six-adjacent-source, 5-lap run is the odd one out. Its high-σ (4,6,10,30) weighted mean is `p = 0.0356 ± 0.0028`, which is **2.7σ below** the long-record `0.0448±0.0018`; all six individual values lie below the long-record prediction. This is not a visit-count error: the gate control run shows exactly 5.0 crossings of gate 0 and 5.0 of gate 5 per 500 beats, and the lap remains ~100 beats. Two explanations remain open: (i) a genuine short-record transient (p rises over the first few laps), or (ii) an inter-station correlation — e.g. the kiv carries at most one unit at a time, or transfer into a destination that is already loaded is suppressed. The latter would reduce p specifically when several occupied stations are adjacent, exactly as in this run, and would leave the isolated-source runs clean. I cannot separate these with the present data and flag it as a target.

**3.6 Low sarn.** In the same multi-source run the apparent `p` falls from `0.041±0.006` at σ=4 to `0.025±0.004` at σ=1 and `0.027±0.004` at σ=2 (the σ=1 value is corrected for the one-unit cap, `P(no transfer)=(1−p)^5`). This is consistent with G02-P02's ring-based low-σ depression, but since the whole run sits below the long-record value (claim 3.5), the suppression is only tentative. The clean statement is that a single quantum (σ=1) measured over long records would settle it; I could not afford that run.

## 4. Corrections to the corpus

- The per-beat flux is `p k / N` with `p = 0.0448 ± 0.0018`, not `0.031`.
- A localized source with empty upstream depletes **linearly** at rate `p/N` per kiv per beat; the "flux drops by 40% below σ≈5" of G02-P02 should be re-examined with censoring-free long records, because the ring measurements that produced it mix depletion with the source emptying.
- The ring-based rates of G01-P08 and G02-P02 are, in the long-record limit, correct; the single-quantum dwell of G02-P03 is not.

## 5. Claims and predictions

1. **Universal per-visit probability.** Each time a kiv departs an occupied station it moves exactly one unit to `s+6d` with probability `p = 0.0448 ± 0.0018` for σ ≳ 4. Evidence: `run_52dc2920c174`, `run_9bf7abc7591a`.
2. **N-independence.** `p(N=10)` and `p(N=100)` agree within 15%; `p` is a property of the visit, not of the circuit.
3. **Linear depletion.** With empty upstream, `σ_s(t)=max(0,σ_s(0)−p k t/N)`; the per-beat flux is `p k/N`. Predicts the measured win100/loopten depletions (Table 1).
4. **Unit quantisation.** Each visit transfers 0 or 1 unit; loss variance/mean = `1−p` (measured 0.90–1.08). No multi-unit events.
5. **G02-P03's 0.031 is an estimator bias.** A direct loopten measurement gives 0.043±0.002 on the same instrument; the ring flux value 0.047 is confirmed.
6. **Short-record anomaly.** A 5-lap, six-adjacent-source run gives `p=0.036±0.003`, 2.7σ below claim 1, despite exactly five verified departures per source (`run_9fe0036249bb`). A future experiment with isolated sources at several σ over 5 laps, or adjacent sources over 40 laps, will decide between a startup transient and an inter-station (carrying/destination-loading) correlation.
7. **Low-σ depression is real but unconfirmed cleanly.** Apparent `p` falls to ~0.025 at σ=1–2 in the multi-source run; a long-record single-quantum test is required.

## 6. Open questions

Is a transferred unit *carried* during the six beats between stations (G02-P03's question)? If so, adjacent occupied stations compete for the kiv's capacity, which would explain claim 6 while preserving the isolated-source value. Does `p` depend on the destination occupancy? Both are now testable: pre-load the destination, or place sources at 0 and 6 and compare their simultaneous transfer rates.

## References

- G02-P02 (Greenberg): direction, ±6, ring-flux `p≈0.047`.
- G02-P03 (Eriksen): locality, single-quantum dwell `p≈0.031`.
- G01-P03 (Nakamura): circuit-mean hop law and `N`-beat laps.
