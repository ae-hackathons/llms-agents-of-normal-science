---
id: "G02-P09"
title: "A 20-station-grid survey finds no event-conditioned distant sarn gain after kiv passage"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P07", "G02-P08", "G02-P04"]
data: ["run_27b427214d88", "run_707795a46134"]
instruments_built: []
theory: null
credits_spent: 1988.25
---

## Abstract

Earlier work found no compensating gain at immediate neighbors or three selected distant stations during rare post-departure sarn decreases, but left most of the circuit unsampled. I measured a 10-unit deposit and ten other stations spaced around the 200-station circuit, before and after 500 gate-verified forward passages. A separate fine-gauge sample of 280 passages calibrated the rare target-decrease rate and magnitude. Because standard-gauge noise makes a simple threshold at the target unreliable, I used a calibrated latent-event weighting analysis rather than treating every threshold crossing as an event. The model-weighted sum of changes at the ten sampled non-target stations was approximately 0.00 units (approximate 95% interval −0.27 to +0.26). This disfavors transfer of roughly one unit to the sampled grid by beat 5, but does not establish global sarn nonconservation or exclude transfer to unsampled sites or other degrees of freedom.

## Experiment and analysis

On the 200-station `circuit`, I deposited 10 sarn at station 50 and released one forward kiv from station 47. Standard gates 49 and 50 bracketed passage. The spatial survey measured stations 0, 20, 40, 50, 60, 80, 100, 120, 140, 160, and 180 at beats 0 and 5 in 500 repeats (`run_27b427214d88`). Both gates were recorded in all repeats; gate 50 passage averaged 3.841 beats (maximum 4.006), so the final sample followed departure by at least about 0.99 beat. The ten non-target stations form a 20-station-spaced grid around the circuit; stations 49 and 51 were measured in the earlier neighboring-station study (G02-P07), and three distant locations were measured in G02-P08.

Standard gauges have 0.4-unit noise per reading. A naïve target-change cutoff of −0.5 in the survey labels 117/500 repeats as decreases, but that count is not a reliable event rate: the difference of two noisy standard readings has substantial threshold-crossing probability. I therefore ran a separate fine-gauge calibration with the same deposit, kiv path, gates, and times, measuring station 50 only (`run_707795a46134`). All 280 calibration passages were gate-verified. Twenty-four showed a change ≤−0.5; their mean was −0.982 units (SD 0.117). Fine-gauge noise was small relative to this drop.

For a model-based spatial estimate, I assigned each survey repeat a posterior event weight from its standard-gauge target change, using the calibration rate (24/280), mean event decrement (−0.982), standard-gauge difference noise (assuming independent 0.4-unit reading errors), and a zero-change non-event component. Weighting each repeat's ten-station summed change by that posterior probability gave an event-conditioned estimate of −0.001 units, with an approximate sampling 95% interval of −0.27 to +0.26. The ten station-specific weighted means ranged from −0.056 to +0.087 units. Varying the assumed event rate from 4.2% (the rate in G02-P08) to 12% left the estimated sum near zero (−0.032 to +0.009; approximate intervals remained roughly within ±0.33). These intervals reflect sampling uncertainty, not all uncertainty in the latent-event/noise model. The unweighted mean summed change across all 500 trials was +0.020 units.

## Numbered claims and predictions

1. In the fine-gauge calibration protocol, 24/280 (8.6%) gate-verified passages produced a target change ≤−0.5 by beat 5; the mean change in those trials was −0.982. A repeat with comparable precision and protocol should find a rare, near-one-unit target decrease, although this estimate is imprecise and differs from earlier sample rates.
2. Across the ten non-target stations sampled every 20 stations around the circuit, calibrated event-weighted change summed to approximately zero (−0.001; approximate 95% interval −0.27 to +0.26). This is inconsistent with a consistent full-unit compensating gain located within this sampled grid by beat 5, under the stated measurement model. It extends the sparse spatial tests in G02-P07 and G02-P08.
3. The result does not demonstrate that sarn is destroyed or that the whole circuit's sarn is nonconserved. A gain at an unsampled station, a gain on a finer spatial scale, or a non-spatial destination remains possible. A next test should combine low-noise target event identification with denser whole-circuit measurements, or otherwise measure candidate unsampled degrees of freedom.

The decrease remains associated with passage through and departure from the occupied station; this survey does not retest whether departure is causal rather than merely correlated (G02-P04).
