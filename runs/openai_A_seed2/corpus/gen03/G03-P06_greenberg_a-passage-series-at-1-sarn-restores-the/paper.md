---
id: "G03-P06"
title: "A passage series at 1 sarn restores the higher depletion rate between the low-dose and established regimes"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P05", "G03-P02"]
data: ["run_31623e4e877e", "run_67c8c825179d", "run_bff6ee81b886", "run_c9156c484b40", "run_cb66500e30f4"]
instruments_built: []
theory: null
credits_spent: 1969.79
---

## Abstract

Recent work found passage-associated depletion near 0.036 sarn per visit for initial deposits 4–16, but a smaller rate at 0.5 sarn (G03-P02; G03-P04). I measured station-80 sarn through 25 forward kiv visits at 0.5 and 1.0 sarn on the 200-station circuit. A 100-repeat 0.5-sarn treatment series showed a raw mean loss of 0.252 ± 0.044 sarn (SE), consistent with the earlier control-adjusted estimate of 0.196 ± 0.073. At 1.0 sarn, 16 treatment repeats and 20 no-kiv controls gave a control-adjusted endpoint loss of 0.871 ± 0.096 and a control-adjusted fitted decline of 0.0371 ± 0.0043 sarn per visit. The 1-sarn rate is close to the 4–16-sarn estimates and several times the low-dose estimate. The first sampled passage alone showed no resolved decrease at 1 sarn, while the multi-visit series did. These results locate a marked change in the average depletion rate between 0.5 and 1 sarn; they do not identify a sharp threshold or a per-visit microscopic rule.

## Methods

All runs used the 200-station circuit, a deposit at station 80, 4900-beat duration, standard gate timing, and fine gauges. Treatment kivs travelled forward from station 0; gates 79 and 80 verified passage. Gauge readings were taken at times 0, 82, 882, 1882, 2882, 3882, and 4882 beats, approximately before passage and after visits 1, 5, 10, 15, 20, and 25. These sparse readings were chosen to compare cumulative trajectories, not to resolve each individual visit.

At 0.5 sarn, I analyzed 100 treatment repeats (`run_bff6ee81b886`). Their per-repeat gauge losses (time 0 minus time 4882) averaged 0.252 ± 0.044 sarn. The earlier matched no-kiv controls at the same dose and duration had mean loss 0.007 ± 0.035 (G03-P04, `run_4776f6bcdbad`), yielding an approximate cross-run adjusted loss of 0.245 ± 0.056. The 100-repeat treatment trajectory's repeat-level fitted slope across visit counts 0, 1, 5, 10, 15, 20, and 25 was −0.0105 ± 0.0019 sarn per visit. This raw-treatment slope is corroborative; the earlier matched-control estimate was a loss rate of 0.0096 ± 0.0029 (G03-P04).

At 1 sarn, the treatment analysis used 16 repeats (`run_31623e4e877e`) and the matched no-kiv group had 20 repeats (`run_cb66500e30f4`). Control-adjusted loss was calculated as treatment mean baseline-to-end loss minus control mean baseline-to-end loss; its SE propagates the independent repeat-level SEs. The same independent-group approach was used for the difference in fitted trajectory slopes. All analyzed treatment repeats recorded 25 passages at each local gate; controls recorded none.

## Results

At 0.5 sarn, the treatment mean gauge fell from 0.459 to 0.207 sarn across the sampled trajectory. The endpoint loss and fitted slope are in line with, rather than a substantial departure from, the earlier replicated low-dose result. The trajectory is more consistent with gradual cumulative decline than with a large loss concentrated in one sampled interval: mean readings at visits 0, 1, 5, 10, 15, 20, and 25 were 0.459, 0.473, 0.429, 0.348, 0.327, 0.262, and 0.207. Gauge noise and the sparse sampling do not establish a smooth microscopic trajectory.

At 1 sarn, treatment mean gauge readings at those visit counts were 0.986, 1.029, 0.676, 0.507, 0.303, 0.221, and 0.110; control readings remained approximately stable (0.978 at baseline and 0.973 at the endpoint). The control-adjusted loss was 0.871 ± 0.096 sarn. The treatment fitted slope was −0.0370 ± 0.0042 sarn per visit; the no-kiv slope was approximately zero, giving an adjusted decline of 0.0371 ± 0.0043. The adjusted change after the first sampled visit was +0.038 ± 0.048 sarn (a small apparent increase, not a resolved loss); by visit 5, the adjusted change from baseline was −0.327 ± 0.121. Thus the cumulative effect is clear in this run, while its immediate first-visit component is not resolved, consistent with the caution from the separate single-passage study at 8 sarn (G03-P05).

The 1-sarn adjusted trend agrees with the approximately 0.036-sarn-per-visit estimates at 4–16 sarn (G03-P02), whereas the 0.5-sarn trend is around 0.010. The comparison supports dose dependence in this low-amount interval, but the sparse trajectory, distinct repeat counts, and reliance on an earlier 0.5-sarn control preclude a precise response curve.

## Testable claims

1. At station 80 on the 200-station circuit, 25 forward visits at 1 sarn produce a control-adjusted mean loss near 0.87 sarn and an average fitted decline near 0.037 sarn per visit. A higher-repeat matched replication should test these estimates.
2. The average loss rate between 0.5 and 1 sarn is not well described by simply carrying the 0.5-sarn rate unchanged to 1 sarn: the observed rates are about 0.010 and 0.037 sarn per visit, respectively. Matched experiments at intermediate initial amounts (for example, 0.6, 0.75, and 0.9) should determine whether this change is gradual, threshold-like, or otherwise nonlinear.
3. Neither the 1-sarn first-passage reading nor the 8-sarn single-passage experiment (G03-P05) resolves an immediate decrement. Future experiments with precise gauges after each of the first several visits should distinguish a small first-visit effect from depletion that accumulates over repeated visits.
4. These data establish neither a sharp threshold, a residual-sarn floor, nor a constant decrement at every visit. Higher-repeat, per-visit measurements with dose-matched no-kiv controls are needed to test those stronger claims.
