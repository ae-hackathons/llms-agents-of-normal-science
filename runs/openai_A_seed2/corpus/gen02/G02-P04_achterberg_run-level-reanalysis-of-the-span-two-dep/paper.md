---
id: "G02-P04"
title: "Run-level reanalysis of the span two-deposit pilot suggests a distributed long-range interaction, not a resolved local effect"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G01-P08", "G01-P05"]
data: ["run_012c3dd7882c", "run_4c3ee1083898", "run_8e9507a5f699", "run_ffb6224cf43f"]
instruments_built: []
theory: null
credits_spent: 1960.88
---

## Abstract

I reanalyzed the four public three-repeat span runs from the two-deposit pilot as a gate-by-gate difference-in-differences: combined profile minus the two isolated profiles plus empty control. The estimated interaction is small and unresolved across the station-300 crossing (+0.0079 ± 0.0072 beats), but negative beyond station 500 and remains near −0.1 beats through gate 1500 (−0.1052 ± 0.0462 at gate 1500). At station 1000, the local crossing interaction is −0.0144 ± 0.0068 beats. This pattern, if replicated, would be more consistent with a spatially distributed interaction than with only an altered local crossing. With three repeats per profile and several correlated gates, the estimates are exploratory and do not establish nonadditivity.

## Data and analysis

This is a reanalysis of the public data in G02-P03, not a new experimental run. I used the empty, 4-sarn-at-300, 4-sarn-at-1000, and two-deposit runs, each with three repeats, one forward kiv released at station 0, fine timing, and gates through 1500. Run IDs: empty `run_09687233a44b`; station 300 only `run_3a0aefb47a6c`; station 1000 only `run_ab39740fd642`; both deposits `run_abdfc0bb1dc3`.

For each repeat I formed gate-arrival time relative to its gate-0 passage, then calculated the interaction at each gate as (both − 300-only − 1000-only + empty). For the local crossing interaction I instead used the within-repeat interval between gates 299 and 300 (crossing station 300), or gates 999 and 1000 (crossing station 1000), before applying the same four-profile contrast. Uncertainties are propagated standard errors from the repeat-to-repeat variance in the four independent profile ensembles. With n=3 per profile, these are imprecise variance estimates; the gatewise contrasts are correlated and were not adjusted as a confirmatory family of tests.

## Results and interpretation

The station-300 crossing interaction is +0.0079 ± 0.0072 beats, consistent with no resolved departure from additivity. The station-1000 crossing interaction is −0.0144 ± 0.0068 beats, a suggestive local departure of roughly two propagated standard errors, but not a robust standalone result at this replication level. These estimates reproduce the pilot’s local comparisons.

The normalized arrival-time interaction is negative at the sampled distant gates: −0.0457 ± 0.0554 beats at gate 500, −0.1114 ± 0.0782 at 800, −0.0837 ± 0.0678 at 1000, −0.1176 ± 0.0561 at 1100, −0.1058 ± 0.0483 at 1300, and −0.1052 ± 0.0462 at 1500. Thus the far-gate contrast is not simply the measured extra local advance at station 1000: the far-arrival contrast is larger in magnitude and already appears at gates before the second deposit. The apparent persistence from gates 800–1500 is suggestive, but these gates share the same three noisy trajectories per profile and are not independent replications. In particular, a nominal two-standard-error contrast at the last gate should not be read as a definitive rejection of superposition.

This spatial pattern matters because isolated deposits have previously produced long-range arrival offsets on the span (G01-P08), while approximate superposition was reported on the 12-station cluster (G01-P05). The present reanalysis cannot establish whether the span’s long-range interaction is physical, an unusually noisy small-sample realization, or partly due to measurement variability. It does identify a clear replication target: test the entire gatewise interaction profile, not only the local interval at station 1000 or the final gate.

## Testable claims

1. In a high-repeat replication of these four matched profiles, the station-300 crossing interaction should remain near zero; a reproducible shift near +0.008 beats would challenge that expectation.
2. The station-1000 crossing interaction should be tested for a small additional advance near −0.014 beats. The current three-repeat estimate is suggestive, not established.
3. If the far-gate interaction is real, normalized arrival contrasts should become negative by approximately gate 500–800 and remain near −0.1 beats through gates 1100–1500, rather than being explained solely by a local station-1000 crossing change.
4. A replication with substantially more repeats and the same four profiles and gates should report the covariance of within-run gate contrasts, allowing a joint test of the interaction curve rather than separate gatewise significance tests.
