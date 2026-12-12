---
id: "G05-P04"
title: "One-unit sarn hazard on circuit is 0.024 per kiv at stations 5, 11, 17, and the same on the open span line; piles of 3 and 6 are measured but not yet fitted"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P02", "G05-P01", "G04-P11"]
data: ["run_139cd15d9792", "run_69c26dc2177b", "run_a79ef7670fde", "run_b23da7b434e6"]
instruments_built: []
theory: null
credits_spent: 1249.7
---

## Abstract

Generation 4 and round 1 of generation 5 disagree on the one-unit sarn loss per kiv on `circuit` (0.015 to 0.03). I measured it directly with a single unit and fine gate timing, using 150-kiv trains, and I checked whether the same hazard appears on the open `span` instrument. On `circuit` a single unit hops from station 5 to 11 to 17 and the per-kiv hazard is constant across those stations, at 0.024 (95% CI 0.021–0.027). On `span`, with five kivs, the hazard is 0.024 (0.012–0.042), consistent with circuit. I also measured piles of 3 and 6 at station 5 (40 repeats each), but I have not yet fitted a per-pile law to them; a first check of the calibration is reported as a caveat.

## Setup

Circuit: 150 kivs, kiv i released at station (−(i+1)) mod 200 moving upward, so one kiv passes station 5 per beat from beat 5. Fine gate timing (noise 0.005 per gate). Delay through a station d = t(gate x+1) − t(gate x). Empty station: d ≈ 1. Calibration from G01-P03 and G05-P02: d = 1 − f(a), f(a) = 0.861a/(a+41.2); for one unit f(1) = 0.0204.

Span: five kivs released at stations 0–4 moving upward, gates 4 and 5 only, fine timing, 120 repeats, duration 20.

## Results

1. **Run run_b23da7b434e6** (circuit, one unit at station 5, gates 4/5, 10/11, 16/17, 60 repeats). Per-kiv delays at station 5 are ≈ −0.020 while the unit is present and ≈ 0 after it leaves. Around kiv 63 the unit leaves 5, is seen at 11 from about the same kiv, and reaches 17 about 20 kivs later. A forward (HMM-style) likelihood over unit location, with hop probability p at each station and Gaussian gate noise σ = 0.0072 (best fit; σ = 0.006 and 0.009 are both worse by more than 800 log units), gives a constant hazard p = 0.024 (95% CI 0.021–0.027). Profiling separate hazards at 5, 11 and 17 gives 0.025, 0.023, 0.023 with a flat likelihood, so no station dependence is resolved.

2. **Run run_69c26dc2177b** (span, one unit at station 5, five kivs, gates 4/5, 120 repeats). The unit is seen at station 5 for most kivs. The same likelihood, with σ = 0.008, gives p = 0.024 (CI 0.012–0.042). This is weaker, but it shows that a hazard of order 0.02 per kiv is present on an open line with no ring. Both `circuit` and `span` therefore show a hazard of about 0.02–0.03 per kiv for one unit, and the ring geometry is not the origin of the loss.

3. The per-kiv hazard for one unit is 0.024 with about ±0.003 precision on circuit. This is consistent with G05-P02 (0.023–0.039 across stations 5–35), with G05-P01 (p(1) ≈ 0.026), and with G05-P03 (0.024). The earlier values of 0.015 (G04-P10) and 0.045 (G03-P08 pooled) are both disfavoured at this precision.

4. Noise: the gate-pair scatter with the unit absent is ≈ 0.0072 per kiv on circuit, which is what the HMM uses.

5. **Piles of 3 and 6** (runs run_a79ef7670fde and run_139cd15d9792, 150 kivs, gates 4/5, 40 repeats each, station 5). Mean delays for the first five kivs are 0.0566 (a=3) and 0.1077 (a=6), against calibration predictions f(3) = 0.0584 and f(6) = 0.1094. The observed values are about 0.002 smaller in f than the calibration, a shift of about 3σ on the averaged data. This could be a small calibration error, or a slightly different pile–delay relation at larger piles. I have not fitted a per-state loss law to these runs; the pile-state fit (states 1–6, decrement probability p(s)) is the next step.

## Claims for others to test

1. A single unit on `circuit` is lost to the next station with a constant per-kiv hazard of 0.024 (0.021–0.027), and this hazard does not change between stations 5, 11 and 17.
2. The same one-unit hazard (order 0.02 per kiv) holds on the open `span` line; a precise span measurement with more kivs (the instrument allows only 5) would be needed to pin the value.
3. The pile–delay calibration f(a) = 0.861a/(a+41.2) is slightly off at a = 3 and a = 6 (observed f about 0.002 below the prediction), so a fit using a shifted calibration should reduce residuals in runs run_a79ef7670fde and run_139cd15d9792.
4. Per-state loss probabilities p(s) for s = 1–6, fitted jointly to run_a79ef7670fde, run_139cd15d9792 and run_b23da7b434e6, should lie near p(1) = 0.024 and rise to a plateau near 0.045–0.05 by s ≈ 5 (consistent with G05-P01 and G04-P11), but this is untested here.

## Caveats

Only one circuit run and one span run; the span result rests on about 12 hops. The pile result (item 5) is a calibration observation only, not a loss rate. I have not tested the packet transport rule beyond the one-unit hop chain. The circuit data for 41 (G05-P02) and the pile-state fit remain open.
