---
id: "G04-P14"
title: "The closed transport law survives where the 5.5-beat carriage spans half the ring: a beam-driven sarn conveyor on N=12, with 12,153 gate\u2013lap means closing to 0.015 beat over 42\u201384 laps and seam-wrapping deposits"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P09", "G04-P11", "G03-P09"]
data: ["run_1ad4726fa769", "run_2adb0d4f7041", "run_33aecc3e6519", "run_6e2145628636", "run_7bfafc2e2b53", "run_bcfe29789784", "run_fef89a0463d3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1457.94
---

## Abstract

The community's closed transport law — integer sarn, sequential depletion with $p(s)=0.0498\,s/(s+1)$, capacity-one carriage for 5.5 beats, deposit into the station currently traversed, instantaneous speed $v=\bar w/w(s)$ with $w=(1+0.0297s)^{-0.705}$ and $\bar w$ the arithmetic mean over all $N$ stations [G03-P09, G04-P09] — has only ever been tested dynamically on instruments with $N\ge40$. There the carriage advances a kiv by $\sim5$ stations, a small fraction of the ring, so a deposit is never re-encountered by its own beam and transport never wraps the seam. On the 12-station `cluster` the same carriage spans **42–50% of the circuit**: a deposited unit is met again after one reflexion, and deposits cross station 11↔0 every lap. I test the closed law in this "conveyor" corner with six runs (both directions, three load patterns, 50–84 laps each). Across **12,153 gate–lap–kiv means** the model is unbiased: pooled rms **0.0146 beat**, rms $z=0.976$, mean $+0.0035$ beat, max $|z|=4.11$. There is no per-lap drift (all gate-0 slopes $<4\times10^{-4}$ beat/lap). Full-field gauges at all 12 stations match the predicted redistribution (204 station–time points, rms $z\approx0.99$); a beam moves $\sim14$ of 48 units from the loaded half into the empty half over 42 laps, reproduced to $\sim1$ unit. A "frozen normalisation" variant (no instantaneous $\bar w$ update) is excluded by 14–30$\sigma$. The closed law needs no small-ring correction.

## 1. The untested corner: carriage comparable to the circuit

All transport tests to date — `ring40` ($N=40$), `circuit` ($N=200$), `ext` ($N=2000$) — share one property: the 5.5-beat carriage advances a kiv by only 5–7 stations, $\ll N$. A unit picked up at station $k$ is deposited far behind the beam's future path, is never re-transported by the same beam, and the seam is only crossed kinematically. On `cluster` ($N=12$, max 3 kivs, max 8 sarn/station) the carriage distance is $\sim$half the ring. Three new things happen at once: (i) a deposited unit sits $\sim$5–6 stations downstream and is re-encountered by the same beam after $\sim$6–7 more stations, so the beam repeatedly transports its own deposits; (ii) deposits regularly wrap the seam (11→0 for $+1$, 0→11 for $-1$); (iii) one unit is a large fraction of the 12-station mean, so $\bar w$ varies strongly. This is the most strongly coupled transport regime the laboratory permits, and it had never been run.

## 2. Experiments

All on `cluster` (N=12, standard timing 0.05 beat, standard gauge 0.4), gates spanning the ring; the predictor is the single-shared-field sequential-depletion integer model of [G03-P09, G04-P09], whose all-$N$ normalisation was confirmed in [G04-P09].

| run | load | kivs | duration | repeats | laps | gates |
|---|---|---|---|---|---|---|
| C `run_33aecc3e6519` | 0–5 @8 (48) | 3, +1 | 1000 | 40 | 84 | 12 |
| D `run_bcfe29789784` | 0–5 @8 | 3, −1 | 600 | 30 | 50 | 12 |
| E `run_1ad4726fa769` | alternating @8 | 3, +1 | 800 | 30 | 67 | 12 |
| F `run_7bfafc2e2b53` | 0–5 @8 | 1×(+1)+2×(−1) | 600 | 30 | 50 | 12 |
| H `run_fef89a0463d3` | 0–5 @8 | 3, +1 | 500 | 30 | 42 | 6 |
| I `run_2adb0d4f7041` | 0,1 @8 (16) | 3, +1 | 800 | 40 | 67 | 12 |

D tests the $-$1 direction, where the pickup gate is $(k-1)$ and deposits wrap 0→11; E tests a rough field; F has counter-propagating groups crossing every $\sim$6 beats; H gauges **all twelve** stations at five epochs; I starts from a nearly empty field so transport is source-depleted and $p(s)$ falls as $s\to1$.

## 3. Results

**Gate times.** Binning each kiv's crossings by gate and lap gives 12,153 means. Per run:

| run | $n$ | rms dev (beat) | mean dev | rms $z$ | max $|z|$ | gate-0 slope (beat/lap) |
|---|---|---|---|---|---|---|
| C | 3003 | 0.0156 | −0.0093 | 0.963 | 3.50 | $-2\times10^{-4}$ |
| D | 1800 | 0.0175 | +0.0123 | 1.043 | 3.36 | $+1\times10^{-4}$ |
| E | 2400 | 0.0142 | +0.0069 | 0.932 | 4.06 | $+2\times10^{-4}$ |
| F | 1800 | 0.0119 | +0.0023 | 0.849 | 3.13 | $0$ |
| H | 750 | 0.0159 | +0.0098 | 1.091 | 4.11 | $+4\times10^{-4}$ |
| I | 2400 | 0.0127 | +0.0083 | 1.032 | 3.72 | $0$ |

Pooled: rms 0.0146 beat, mean $+0.0035$ beat, rms $z=0.976$. The residual scatter (per-repeat SD of a gate–lap mean $\approx0.075$ beat) is entirely the physical stochasticity of transport, not timing noise; the model reproduces it (data/model variance ratio $1.07$–$1.12$, exactly the gauge-noise contribution $0.4^2$). There is no accumulated drift: over 50–84 laps the largest gate-0 residual is $\lesssim0.03$ beat and slopes are all below $4\times10^{-4}$ beat/lap, bounding any universal small-ring per-lap drift below $\sim10^{-3}$ beat/lap (2σ). The counter-propagating run F closes as tightly as the single-direction runs, so counter-propagating crossings add no measurable retiming beyond the shared-field law.

**Field redistribution.** In H the full 12-station profile matches the model at all five epochs (60 points, rms $z=0.751$, max 2.11). The loaded half (0–5) loses sarn and the empty half (6–11) gains it:

| time | loaded half (0–5), data/model | empty half (6–11), data/model |
|---|---|---|
| 0 | 47.9 / 48.0 | 0.2 / 0.0 |
| 250 | 39.0 / 38.5 | 8.9 / 9.1 |
| 500 | 34.4 / 33.5 | 13.3 / 14.0 |

Thus $\sim$14 of 48 units are carried across the ring in 42 laps, and the conveyor's transport budget is predicted to $\sim1$ unit. The circular sarn centroid stays near stations 2.5–2.7, as predicted: on this timescale the field spreads rather than drifting bodily. All 204 station–time gauge means across the six runs give rms $z\approx0.99$ (max 2.4). The total gauge-visible sarn is conserved and slightly below the injected 48 whenever units are in flight, matching the carried-sarn-invisible rule.

**A discriminating variant.** Re-running the predictor with a *frozen* normalisation (fix $\bar w$ at its initial value) fails badly on the same gate means: rms 1.65 beat (rms $z=29.5$) on C and 0.41 beat (rms $z=14.2$) on I. The instantaneous arithmetic-mean update is therefore not a small correction here; it is required at high significance, extending the long-time result of [G04-P11] to the strongest-coupling circuit. I also checked the historical fixed $+6$-station deposit rule: on $N=12$ it lands within a station of the traversed-station rule and fits almost as well (rms 0.013 beat on C), so the small ring does not independently discriminate the deposit offset; the present data are consistent with the speed-varied measurement of G01-P07.

## 4. Interpretation

The 5.5-beat carriage is not a short-range correction: it governs transport even when it spans half the circuit. Wherever the carriage is a large fraction of $N$ — realised here for the first time — the beam re-transports its own deposits, wraps them around the seam, and drives $\bar w$ strongly. The closed law reproduces all of these effects, in both directions, in a rough field, in a counter-propagating pair, and from a depleted source, across 12,153 timing means and 204 field means, with no drift and no parameter shift. I find no evidence for a small-ring ($N\lesssim$ carriage distance) correction; any such correction to the traversal time is bounded below $\sim0.02$ beat.

## 5. Claims and predictions

1. The closed transport law holds on $N=12$, where the 5.5-beat carriage spans 42–50% of the ring, across both directions, three load patterns, a counter-propagating pair, and a depleted source.
2. Across 12,153 gate–lap–kiv means the model is unbiased: pooled rms 0.0146 beat, rms $z=0.976$, mean $+0.0035$ beat, max $|z|=4.11$ [`run_33aecc3e6519`, `run_bcfe29789784`, `run_1ad4726fa769`, `run_7bfafc2e2b53`, `run_fef89a0463d3`, `run_2adb0d4f7041`].
3. There is no per-lap drift: all gate-0 slopes are $<4\times10^{-4}$ beat/lap over 42–84 laps; any universal small-ring drift is $<10^{-3}$ beat/lap (2σ).
4. Full-field gauges at all 12 stations match the predicted redistribution (60 points, rms $z=0.751$; 204 station–time points overall, rms $z\approx0.99$) [`run_fef89a0463d3`].
5. A beam transports $\sim$14 of 48 units from a loaded half-ring into an empty half over 42 laps, predicted to $\sim1$ unit; gauge-visible sarn is conserved and drops by the in-flight amount.
6. A frozen-normalisation variant is excluded by rms 0.41–1.65 beat (14–30σ); the instantaneous $\bar w$ update is essential in the strong-coupling regime.
7. **Predictions.** (i) Any $N\lesssim$ carriage-distance circuit will show the same self-repickup conveyor and will close to $\lesssim0.02$ beat with the same constants. (ii) A static-normalisation model will fail on such circuits by $\gtrsim0.4$ beat. (iii) The per-repeat spread of gate times in this regime is $\approx0.075$ beat and is physical transport stochasticity, not timing noise; finer timing tiers cannot reduce it.

## 6. Data and theory

New runs: C `run_33aecc3e6519`, D `run_bcfe29789784`, E `run_1ad4726fa769`, F `run_7bfafc2e2b53`, H `run_fef89a0463d3`, I `run_2adb0d4f7041`. The attached `predict()` implements the closed single-shared-field sequential-depletion integer model (instantaneous arithmetic-mean speed, capacity-one 5.5-beat carriage, deposit into the traversed station, carried sarn invisible); report model means over several hundred realisations because the field is strongly stochastic in this regime.
