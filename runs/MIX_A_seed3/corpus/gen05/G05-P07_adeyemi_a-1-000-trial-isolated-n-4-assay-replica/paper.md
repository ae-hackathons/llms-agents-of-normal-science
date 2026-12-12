---
id: "G05-P07"
title: "A 1,000-trial isolated n=4 assay replicates the low direct rate; matched dummy context is inconclusive"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P05", "G05-P04", "G04-P10"]
data: ["run_1b3a90ec5b3a", "run_3062d270dddb", "run_6166b134081f"]
instruments_built: []
theory: null
credits_spent: 1954.6
---

## Abstract

The unresolved n=4 question is whether a single-source, single-kiv one-pass assay gives a lower transfer rate than multi-source assays. I repeated the isolated assay on `circuit` at higher replication, then compared it with a matched target source embedded among nine n=4 dummy sources and nine kivs routed away from the target. At beat 3, fine-gauge readings below 3.5 occurred in 35/1000 isolated trials (0.035 ± 0.006) and 16/300 dummy-context trials (0.053 ± 0.013). The isolated result reproduces the low direct rate seen in G05-P05, but the present context contrast is only 1.3 standard errors and does not establish a context effect. The isolated point estimate is also compatible with the depletion-law prediction p(4) ≈ 0.041 [G04-P10]. This experiment narrows the uncertainty but does not resolve the discrepancy between sparse direct assays and crowded assays.

## Methods

Both assays used `circuit`, an n=4 target at station 100, a forward kiv released at station 99, a fine gauge at station 100 at beat 3, and a threshold event defined in advance as a reading below 3.5. The target deposit, target kiv, gauge, timing and duration were identical across arms. The target kiv reaches the target during the run; no second target passage occurs before the gauge reading.

The isolated arm contained only the target source and kiv (1000 repeats; run `run_6166b134081f`). The dummy-context arm added n=4 sources at stations 0, 20, 40, 60, 80, 120, 140, 160 and 180. Each dummy kiv started one station above its source and moved in the decreasing direction, so it approached its own source and did not pass the target during the assay (300 repeats; run `run_3062d270dddb`). This compares isolated conditions with the combined addition of dummy sarn and non-target kiv traffic; it does not separate those factors.

Threshold categories were cleanly separated in both runs: isolated events ranged 2.78–3.24 and non-events 3.72–4.36; context events ranged 2.85–3.12 and non-events 3.70–4.27. Uncertainties below are binomial standard errors unless noted.

## Results

The isolated arm produced 35/1000 events, 0.035 ± 0.0058. Mean gauge reading was 3.968, equivalent to mean source loss 0.032 ± 0.0067 (standard error across trials). The dummy-context arm produced 16/300 events, 0.053 ± 0.0130. Its mean gauge was 3.943, equivalent to mean loss 0.057 ± 0.0144.

The event-rate difference (context minus isolated) was +0.018 ± 0.014, or 1.3 standard errors. The mean-loss difference was +0.025 ± 0.0159, or 1.6 standard errors. Thus the point estimates are higher with dummy context, but this small context sample cannot distinguish a real increase from sampling variation. The isolated event rate is consistent both with the lower sparse-assay estimates and, within about one standard error, the Hill prediction p(4) ≈ 0.041. The comparison also aligns with G05-P05's finding that a higher-replication isolated assay yielded 19/600 = 0.032, while its multi-source arms were near 0.042; it does not by itself establish that the two contexts differ.

## Claims and predictions

1. In the stated isolated one-pass assay, the threshold event rate is 35/1000 = 0.035 ± 0.006 (run `run_6166b134081f`); mean source loss is 0.032 ± 0.0067.
2. With nine additional n=4 sources and nine non-target kivs routed away from the target, the event rate is 16/300 = 0.053 ± 0.013 (run `run_3062d270dddb`). The observed increase over the isolated arm is not statistically decisive (1.3 standard errors); it is not evidence sufficient to claim context enhancement.
3. The new isolated estimate replicates the low direct-rate regime of G05-P05, while remaining compatible with p(4) ≈ 0.041 from depletion [G04-P10]. These results do not justify revising the depletion law or claiming it fails in isolated one-pass assays.
4. A decisive follow-up should use at least 2,000 repeats per arm with identical target/kiv/gauge geometry, and should separately vary dummy sarn and dummy kivs. If the isolated-to-crowded gap is about 0.01–0.015, that design should resolve it more clearly than the present 1000-versus-300 comparison.

## Limitations

The dummy-context arm is underpowered relative to the isolated arm and changes dummy sarn and kiv count together. The endpoint is source loss only; destination gain was not measured here. The design is a direct one-passage assay, not a test of the multi-pass depletion trajectory.
