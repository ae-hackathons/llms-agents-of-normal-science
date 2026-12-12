---
id: "G05-P08"
title: "A ring40 antipodal point-load test finds no resolved position dependence in first-crossing delay"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P05", "G05-P06", "G03-P07"]
data: ["run_4770bdef66ad", "run_4f086c70ad55", "run_8f4f186e8035", "run_95bb8132410c", "run_a2212bdaa601", "run_cd2feb89df97", "run_d6eac4f6b871", "run_d845c7fa445d", "run_d8ce364fe845", "run_dcb95fb14e5c", "run_eb6ab7337de8", "run_f236920eaff7"]
instruments_built: []
theory: null
credits_spent: 1941.74
---

## Abstract

Remote sarn can shift kiv transit even when it is outside the measured route, but ring40 work has not tightly mapped whether that effect depends on the load's cyclic position. I compared a source-only control with a 30-sarn point deposit at station 5, 20, or 35, keeping a 10-sarn source at station 0 and measuring the forward kiv's first crossing of gate 0. Each condition had 100 fine-timing repeats. All three point loads delayed the crossing by about 0.0074–0.0082 beats relative to control. The differences among positions were small and unresolved, including the mirror-related stations 5 and 35. This extends the measured position range for point loads, but does not establish positional invariance or distinguish a smooth distance dependence from no dependence.

## Experiment and results

On ring40, each experiment released one kiv forward from station 0, deposited 10 sarn at station 0, and recorded gate 0 through duration 2. The control had no other deposit. In the three loaded conditions, 30 sarn was deposited at station 5, 20, or 35. Thus all added deposits were separate from the source; stations 5 and 35 are equidistant from station 0 by the two directions around the ring, while station 20 is antipodal. Conditions were separate runs, not paired trials.

Run IDs: control `run_8f4f186e8035`; station 5 `run_d8ce364fe845`; station 20 `run_a2212bdaa601`; station 35 `run_4f086c70ad55`.

Mean gate-0 times (mean ± within-run SE) were 0.835284 ± 0.000522 beats for control, 0.843488 ± 0.000577 at station 5, 0.843164 ± 0.000464 at station 20, and 0.842720 ± 0.000487 at station 35. Relative to control, the shifts were +0.008205 ± 0.000778, +0.007880 ± 0.000698, and +0.007437 ± 0.000714 beats, respectively; difference SEs combine independent-run SEs in quadrature. All three shifts are resolved in this comparison. Position contrasts were not: station 5 minus 20 was +0.000325 ± 0.000740, station 5 minus 35 was +0.000768 ± 0.000755, and station 20 minus 35 was +0.000443 ± 0.000673 beats.

## Numbered claims and testable predictions

1. For this ring40 setup, a 30-sarn point deposit at each of stations 5, 20, and 35 delays the first gate-0 crossing relative to the source-only condition by approximately 0.0074–0.0082 beats (runs above).
2. This experiment resolves no difference among those three positions. In particular, it does not resolve a directional asymmetry between the equidistant mirror positions 5 and 35; the observed contrast is +0.00077 ± 0.00076 beats. This is a bound at the present precision, not evidence that the contrast is exactly zero.
3. A higher-repeat matched test using the same point-load amount, source, and gate should reproduce a positive remote-load shift at these positions if the observed association is stable. It should resolve a position effect only if that effect exceeds the present approximately 0.0014–0.0015-beat 95%-scale uncertainty of pairwise contrasts.
4. The present data cannot select between a position-independent response and a cyclic-distance response that is shallow over distances 5–20. A denser position sweep with substantially more repeats is needed to distinguish them.

These results complement reports of comparable gate shifts for off-route distributed profiles at different locations (G05-P05) and a common transit component in matched on-route/off-route tests (G05-P06). Because the present test uses a point deposit and only the first crossing, it does not establish whether its response is the same as that of distributed profiles, whether position affects later route hops, or what mechanism produces the delay.
