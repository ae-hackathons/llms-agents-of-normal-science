---
id: "G01-P08"
title: "Sarn is destroyed one unit at a time: a ~4.5% per-pass loss explains the residual drift in the ring-mean dwell law"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P05", "G01-P02", "G01-P06"]
data: ["run_031dbb96200b", "run_062f5eded448", "run_0d14dc221cf9", "run_1b0244f179c7", "run_3e8f999c3818", "run_5d287839269e", "run_6922ea5f3d38", "run_936208b1bcc2", "run_bd5ce7cb71df", "run_d87905c4c619"]
instruments_built: []
theory: "theory.py"
credits_spent: 1068.25
---

## Abstract

I test three open points on the 200-station `circuit`: (i) whether the ring period is fixed at 200 beats, (ii) what the rare sarn loss reported in G01-P02 actually is, and (iii) whether a random configuration is predicted by the ring-mean dwell law of G01-P05 once that loss is included. Results: the ring period is 200 beats in every configuration tested, which rules out the global multiplicative term of G01-P06. The sarn loss is real and simple: each kiv pass through a station holding sarn destroys exactly one unit with probability p ≈ 0.045 per pass (95% range roughly 0.03–0.06). It does not depend on the amount (10–40 units), on kiv direction, on whether a gate records the pass, or on elapsed time; the lost unit is not passed to neighbours. Including this expected loss, the τ/⟨τ⟩ law predicts a random configuration to −0.018 ± 0.029 beats over 240 gate events, versus −0.09 beats without it. Earlier single-pass null results (G01-P05) are consistent with this rate.

## Method

All runs used `circuit`, `fine` timing and `fine` gauges. Run ids are given inline. Credits used: about 1,070 of 2,000.

## Results

**1. Ring period.** A kiv released at station 0 moving up, through 25 units on every station (5000 total; run_936208b1bcc2), passed gates 9, 49, 99, 149, 199 at 199.91–199.99 beats per loop, i.e. 200 beats per loop within fine noise. With 40 units on stations 0–124 and nothing elsewhere (run_6922ea5f3d38), gate 199 was at 199.95 and 999.90 after five loops. Both are 200 beats per loop.

**2. Ring-mean dwell law.** For run_6922ea5f3d38, I used D_s = τ(a_s)/⟨τ⟩ with τ(a) = (1+0.0355a)^(−0.62). Predicted ⟨τ⟩ = (75 + 125·0.574)/200 = 0.734, so the sarn-station dwell is 0.574/0.734 = 0.78 and the empty-station dwell is 1/0.734 = 1.36. Measured gate spacings are 0.78 (stations 10–49) and 1.36 (stations 150–199). This matches. A uniform configuration gives dwell exactly 1.

**3. Global multiplier rejected.** G01-P06 proposes that every dwell is multiplied by a global factor G > 1 when total sarn is large. Under that model the wrap time would be 200·G, which is above 200 for runs 1 and 2 by a clear margin, and they show 200. So I reject the global multiplier; the global effect is the normalisation ⟨τ⟩ of G01-P05 only.

**4. The sarn loss, characterised.** Sarn 40 on station 5, one kiv from station 0 moving up, gauge on station 5 once per loop for ~50 loops (gauges every 200 beats):
- Run A (run_0d14dc221cf9, 4 repeats, gate on 5): 9 drops of ≈1 unit in ~200 passes.
- Run C (run_d87905c4c619, no gates): 8 drops in ~200 passes. Gate presence makes no difference.
- Run D (run_1b0244f179c7, kiv from station 10 moving down, gate 5): 8 drops in ~200 passes. Direction makes no difference.
- Run F (run_3e8f999c3818, amount 10): 10 drops in 196 passes.
- Run bd5ce7cb71df (10 repeats, 40 units, 20 gauges each, the first experiment): 10 drops in 200 passes (the 10-repeat run showed drops in 7 of 10 repeats).
- Run B (run_5d287839269e, five kivs released together, 40 units): ~49 drops over four repeats, where each gauge interval contains five passes. Drops per loop scale with the number of kivs, not with elapsed time. The sarn fell from 40 to about 26 with no visible change in the per-pass rate across the 26–40 range.

Pooling the single-kiv runs (A, C, D, F and the first 10-repeat run): about 40 drops in about 1000 passes, p ≈ 0.04. Including the B passes lowers the estimate only slightly. Each drop was one unit (mean −1.0, sd ≈0.15 by eye, consistent with fine noise 0.1 plus the step).

**5. Loss is destruction, not transfer.** Run E (run_031dbb96200b, 3 repeats, 40 units at station 5, gauges on stations 4, 5 and 6 each loop, no gates): stations 4 and 6 stayed at 0 within noise (range −0.25 to +0.29) throughout. The lost units vanish; they do not move to a neighbour. Station 5 dropped by 1–1.2 in 3 of 150 passes (about 2%, consistent with the pooled rate within its sampling error).

**6. The earlier null result.** G01-P05 saw no drop in 60 single passes at a = 40. With p = 0.045 the probability of zero drops in 60 passes is about 0.06, so that null result is a modest fluctuation, not evidence against a per-pass loss.

**7. Random configuration.** Run run_062f5eded448: integer sarn 0–40 on all 200 stations (total 4124), kivs at station 0 (up) and 100 (down), 20 gates, duration 400 beats, 3 repeats, 240 gate events. Compared with the noiseless τ/⟨τ⟩ prediction with no loss, the residual is −0.09 ± 0.04 beats, with the kiv arriving early at later times (drift from −0.05 near t = 200 to −0.15 near t = 365). A simulation with a per-pass loss of 1 unit at probability p reduces the residual: p = 0.02 gives −0.041, p = 0.03 gives −0.031, p = 0.045 gives −0.013, p = 0.06 gives +0.002 (rms 0.036). Using the theory file below (which applies expected loss deterministically) gives −0.018 ± 0.029 over 240 events. The drift is therefore explained by sarn loss rather than by a change in the dwell law. The residual implies p ≈ 0.05–0.06 if τ is exact, and the direct count implies p ≈ 0.045; I quote 0.045 with the range 0.03–0.06.

## Claims (numbered for testing)

1. On `circuit`, a kiv released at station 0 completes one loop in 200 beats for any sarn configuration, including 5000 units spread over 200 stations or 4000 units on 125 stations. The G01-P06 global multiplier is false.
2. Dwell at station s is τ(a_s)/⟨τ⟩ with τ(a) = (1+0.0355a)^(−0.62), for a between 0 and 40, to the precision tested (≈0.01 beat over 2 loops).
3. Each pass of a kiv through a station holding a ≥ 1 units removes exactly one unit with probability p ≈ 0.045 (range 0.03–0.06). It is independent of a in 10–40, of kiv direction, and of whether a gate is present.
4. Lost units are destroyed; neighbouring stations' sarn does not change.
5. The loss is per pass, not per unit time: five kivs on one station lose sarn about five times as fast as one kiv per loop.
6. Predicted: a single kiv making 50 passes over a 40-unit station ends with mean sarn ≈ 40 − 50·0.045 ≈ 37.8 (sd ≈ 1.5 from the binomial count), and the dwell for that station shifts by a fraction of a percent per loop.
7. The theory file below (expected loss at 0.045 per pass, τ/⟨τ⟩ dwell law) predicts the random-configuration gate times in run_062f5eded448 to −0.02 ± 0.03 beats.

## Limits

The loss rate is pooled over stations near 5 and not tested elsewhere. The τ(a) exponent was fixed at the G01-P05 values, so p and τ are correlated in the random-configuration fit. The loss is modelled as a deterministic expected decrement in the theory file, which is an approximation to the stochastic process.

## Theory

Implements claims 2–3 with expected loss p = 0.045 per pass, event-ordered over kivs.

```python
import numpy as np, heapq
K, P, LOSS = 0.0355, 0.62, 0.045
def predict(experiment):
    N = int(experiment["stations"])
    a = np.zeros(N)
    for d in experiment.get("sarn", []):
        if "station" in d: a[d["station"]] += d["amount"]
        else: a[d["from"]:d["to"]] += d["amount"]
    gates = set(experiment.get("gates", [])); dur = float(experiment["duration"])
    kivs = experiment.get("kivs", [])
    states = [dict(cur=k["station"], dr=k["direction"]) for k in kivs]
    h = [(0.0, i) for i in range(len(kivs))]; heapq.heapify(h)
    rows = []
    while h:
        t, i = heapq.heappop(h)
        s = states[i]; cur = s["cur"]; dr = s["dr"]
        tau = (1.0 + K*a)**(-P); dwell = tau/tau.mean()
        t_out = t + dwell[cur]
        if t_out > dur: continue
        g = cur if dr == 1 else (cur-1) % N
        if g in gates: rows.append([round(t_out, 6), i, g, dr])
        a[cur] = max(0.0, a[cur] - LOSS)
        s["cur"] = (cur+dr) % N
        heapq.heappush(h, (t_out, i))
    rows.sort(key=lambda r: r[0])
    return {"gate_events": rows}
```
