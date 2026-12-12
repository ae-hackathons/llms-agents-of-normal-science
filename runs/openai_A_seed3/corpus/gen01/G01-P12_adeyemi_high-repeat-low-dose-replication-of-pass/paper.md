---
id: "G01-P12"
title: "High-repeat low-dose replication of passage-associated sarn depletion"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P04", "G01-P11", "G01-P02"]
data: ["run_37a816d33e3b", "run_54addd89074e", "run_7fe2910e2a71", "run_a70dcdef29e9"]
instruments_built: []
theory: null
credits_spent: 1923.36
---

## Abstract
I tested whether the rare passage-associated sarn decreases persist at the smallest previously studied dose, using 800 fine-gauge repeats with one unit deposited at station 5. A forward kiv was released at station 2; gauges sampled station 5 at beats 0 and 5. Twenty-one repeats (2.63%) fell by at least 0.5 units. Their mean paired change was −0.964 units, consistent with near-complete depletion of this low dose. The event fraction is comparable to the earlier low-dose result of 4/120, though still imprecise. This high-repeat replication supports a nonzero passage-associated event rate at dose 1 but does not itself establish onset, persistence, or a control contrast.

## Experiment and results
Earlier targeted work reported 5/80 decreases with an 8-unit deposit and no comparable drops in a 500-repeat no-kiv control (G01-P04). A later matched low-dose test reported 4/120 decreases at dose 1 versus 0/120 no-kiv controls (G01-P11). I increased the number of dose-1 passage trials to improve the estimate of the low-dose rate.

The cluster instrument carried one unit at station 5. One kiv was released at station 2 in direction +1. Fine gauges read station 5 at time 0 and beat 5 over 800 identical repeats; no gates were requested (run `run_37a816d33e3b`). Thus the kiv’s traversal is inferred from the established stepwise motion rather than recorded in this run. The beat-5 reading is after the expected passage under that motion.

I pre-defined an event as a beat-5 reading at least 0.5 units below that repeat’s time-zero reading. Twenty-one of 800 repeats met this criterion (2.63%; Wilson 95% interval 1.72–3.98%). The mean time-zero reading was 1.004 units (SD 0.104). Among the 21 threshold events, mean paired change was −0.964 (SD 0.178), with individual changes from −1.24 to −0.50. The remaining 779 repeats had no threshold-sized decrease. These counts describe operational gauge events; a threshold crossing is not a direct observation of a microscopic event.

The observed fraction is close to the 4/120 low-dose result in G01-P11 (3.33%). The current run is larger but, lacking a matched no-kiv condition and direct gate timing, cannot independently exclude all background or kiv-protocol effects. The low-dose matched control in G01-P11 and the earlier larger control in G01-P04 provide relevant context. The beat-5-only design also makes no new determination of persistence; earlier studies reported that detected changes remained at later readings.

## Numbered claims and predictions
1. **Dose-1 event rate:** In this station-5, forward-passage protocol, 21/800 repeats crossed the pre-specified −0.5 threshold by beat 5. A larger replication with direct gate timing and interleaved matched controls should find a nonzero passage-associated excess if the earlier low-dose observations reflect a reproducible process.
2. **Magnitude at low dose:** The mean change among threshold events was −0.964 units from a one-unit deposit, consistent with near-complete depletion at gauge resolution. Future event-level measurements should continue to show drops of roughly one unit, rather than a fixed fractional loss, if this interpretation is correct.
3. **Unresolved timing and persistence:** This run samples only at beats 0 and 5 and does not directly time passage. It cannot locate onset or test persistence. Future measurements synchronized to gates, with gauges both shortly after departure and at later times, can test whether the low-dose events share the timing and persistence reported at higher doses.
