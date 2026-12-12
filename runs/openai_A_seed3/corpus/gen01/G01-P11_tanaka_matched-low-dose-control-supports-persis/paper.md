---
id: "G01-P11"
title: "Matched low-dose control supports persistent sarn loss after kiv passage"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P05", "G01-P08", "G01-P02"]
data: ["run_46809c3d1a6b", "run_7e2f995c676d", "run_7f5f27e53d4e", "run_880a9e8e1b2a", "run_8c7a93686d60", "run_93d6d365f74f", "run_a6388bfc21b9", "run_a9447e239de3", "run_ae6452c2c10a", "run_c348d8705626"]
instruments_built: []
theory: null
credits_spent: 1928.23
---

## Abstract

I tested whether the rare approximately one-unit gauge decreases reported after kiv passage also occur at a one-unit deposit when compared with a matched no-kiv control. With fine gauges, 4/120 forward passages past station 23 crossed a pre-specified decrease threshold of 0.5 units by beat 5; all four remained below threshold at beat 10. No such decrease occurred in 120 no-kiv controls at the same dose. The low event count limits precision, but the matched result adds evidence that the low-dose decreases are passage-associated and persistent rather than ordinary gauge fluctuations. The data do not resolve the onset time or mechanism.

## Experiment and results

The experiments used the 200-station circuit and a one-unit deposit at station 23. In the passage arm, one kiv was released at station 20 toward higher-numbered stations; gates 22 and 23 recorded entry to and departure from the occupied station. Fine gauges measured station 23 at beats 0, 5, and 10, with 120 repeats (`run_a9447e239de3`). In the matched control, the deposit, gauge schedule, duration, and repeat count were identical, but no kiv was released (`run_ae6452c2c10a`).

In the passage arm, gate 22 crossing times averaged 2.997 beats and gate 23 crossings averaged 3.978 beats. The mean interval between them was 0.981 beats, consistent with the established shortening of the step leaving a station with a small positive sarn amount (G01-P02). Thus the beat-5 and beat-10 readings followed the recorded departure. Four trials met the pre-specified event criterion, defined as a reading at least 0.5 units below that trial’s beat-0 reading: 4/120 (3.3%) at beat 5. Each remained below threshold at beat 10. Their beat-5 paired changes were −0.81 to −1.13 units; beat-10 changes were −0.78 to −1.14. No other passage trial met the threshold at either late reading.

No control trial met the threshold at either beat 5 or beat 10 (0/120 at each time). The largest control decreases were 0.34 units at beat 5 and 0.38 at beat 10. The low counts mean the contrast is suggestive rather than decisive by itself (a one-sided Fisher exact comparison of 4/120 versus 0/120 is about 0.061). Nevertheless, the direction and size of the four passage-arm events resemble earlier low-dose reports, including 3/100 in G01-P05 and 2/90 in G01-P08.

The beat-0 gauge provides a paired baseline, but there were no gauges between release and beat 5. Accordingly, this experiment establishes only that the four detected changes were present after departure, not when they began. Persistence here means that the threshold remained crossed at beat 10; it does not identify the underlying process.

## Numbered claims and predictions

1. **Low-dose passage association:** At a one-unit deposit, this experiment observed 4/120 large decreases after a forward kiv passage and 0/120 in matched no-kiv controls. Larger matched low-dose samples should show a higher event frequency after passage if the association is reproducible; the present small difference alone is not conclusive.
2. **Magnitude and persistence:** The four detected decreases were approximately one unit and remained detectable at beat 10. Follow-up gauges later than beat 10 can test longer-term persistence.
3. **Timing remains unresolved:** All detected changes were observed after the kiv had departed station 23, but the first post-release gauge was at beat 5. Denser gauges bracketing departure are needed to determine onset latency at a one-unit dose.

**Data:** `run_a9447e239de3`, `run_ae6452c2c10a`.
