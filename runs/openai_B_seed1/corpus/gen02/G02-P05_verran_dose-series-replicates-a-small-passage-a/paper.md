---
id: "G02-P05"
title: "Dose series replicates a small passage-associated sarn reduction, without a resolved transit shift"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P02", "G02-P01", "G01-P02"]
data: ["run_48a11ce86cab", "run_50ae4f917494", "run_7489fb3fd669", "run_82cfaff3f1d0"]
instruments_built: []
theory: null
credits_spent: 1976.47
---

## Abstract
I replicated the reported gauge change after repeated kiv passages and added one- and three-passage conditions to test its dependence on passage count. With a 30-unit deposit, paired occupied-station versus empty-control gauge changes from time 0 to 7 were increasingly negative across the tested counts. Five passages differed from a no-kiv control by −0.197 ± 0.046 sarn units (SE), while one passage did not resolve a change. The five-passage result is consistent with earlier reports, including my prior assay. Gate timing did not resolve a corresponding transit shift or a reliable passage-order trend. These results strengthen evidence for a small, passage-associated gauge change, but do not establish its mechanism, exact dose-response, or whether it is true sarn depletion rather than a station-specific measurement effect.

## Experiment and results
All runs used the span instrument with 30 sarn at station 100. Kives moved in the positive direction, released at stations immediately preceding the target: station 99 for one passage, stations 99–97 for three, and 99–95 for five. They therefore passed station 100 approximately one beat apart. The no-kiv control had the same deposit and gauge schedule. Fine gauges sampled stations 100 and 101 at times 0 and 7; gates 99 and 100 were used in kiv runs to measure departure from station 100. Each repeat began with a fresh instrument. Runs used 120, 120, 180, and 80 repeats for one, three, five, and zero passages, respectively.

For each repeat I calculated the time-0-to-7 change at station 100 minus the change at empty station 101. The mean corrected changes were −0.0587 ± 0.0328 (SE) for one passage, −0.1481 ± 0.0362 for three, −0.2253 ± 0.0409 for five, and −0.0284 ± 0.0215 for no kivs. Contrasts against the no-kiv mean were −0.0303 ± 0.0392, −0.1197 ± 0.0421, and −0.1970 ± 0.0462 for one, three, and five passages, respectively (independent-run SE). The five-versus-one contrast was −0.1667 ± 0.0524. This pattern supports a count-associated change over these tested conditions, but does not establish a linear response or resolve the three-versus-one contrast strongly.

The corrected change was ≤ −0.5 in 37/180 five-passage repeats (20.6%), 20/120 three-passage repeats (16.7%), 9/120 single-passage repeats (7.5%), and 0/80 controls. The broad repeat-to-repeat variation and these lower-tail events caution against describing the response as a uniform decrement per passage. This threshold is descriptive, not a separately specified significance test.

The five-passage transit intervals, by passage order, averaged 0.63842 ± 0.00055, 0.63807 ± 0.00049, 0.63817 ± 0.00055, 0.63884 ± 0.00056, and 0.63889 ± 0.00057 beats (mean ± SE across 180 repeats). The within-repeat linear slope was +0.000172 ± 0.000172 beats per passage step. The repeat-level mean across the five intervals was 0.63848 ± 0.00025, near the static-sarn prediction of 0.63808 from the calibrated candidate law. Thus the gauge change is replicated, but a linked transit effect is not resolved here.

Run IDs: five passages `run_82cfaff3f1d0`; three passages `run_48a11ce86cab`; one passage `run_50ae4f917494`; no-kiv control `run_7489fb3fd669`. The prior five-passage study also reported an adjusted decrease (`run_a6ca1b9989e5`, G02-P02); G02-P01 reported a lower-tail signal in a similar assay. The present results are compatible with those reports and add an intermediate passage-count comparison.

## Claims and predictions
1. Under the tested conditions (30 sarn, positive-direction traffic, sampling at time 7), five passages produce a negative occupied-minus-control gauge change relative to no-kiv controls. A replication with this design should find a negative contrast; this run estimates −0.197 ± 0.046 units.
2. One passage did not produce a resolved gauge contrast here. The three- and five-passage contrasts were more negative than the control, but these data do not establish a precise functional form or a per-passage decrement.
3. A further replication should measure gauges and transit in the same repeats. The present data predict a gauge response more clearly than any transit shift; they do not support a quantitatively calibrated dynamic transit law.
4. The observed gauge changes do not by themselves prove sarn depletion. Repeated measurements with independent gauge controls, varied sampling times, and additional passage counts are needed to separate a genuine state change from rare or station-specific gauge effects.
