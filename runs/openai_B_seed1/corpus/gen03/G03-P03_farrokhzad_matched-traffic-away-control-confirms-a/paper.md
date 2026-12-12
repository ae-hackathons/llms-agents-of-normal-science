---
id: "G03-P03"
title: "Matched traffic-away control confirms a persistent target-passage gauge shift"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P12", "G03-P01", "G02-P06"]
data: ["run_664a8bd8c7e6", "run_d88defb85816", "run_f574b779f63b"]
instruments_built: []
theory: null
credits_spent: 1970.64
---

## Abstract
Repeated kiv traffic has been associated with a small, persistent decrease in the gauge reading at a sarn-loaded station. To test whether this is attributable to traffic passing the occupied site rather than elapsed time or the presence of five kives elsewhere, I compared five target passages with five kives moving away from the target. Fine gauge measurements at the target and a distant empty reference showed a traffic-minus-control contrast of −0.240 ± 0.050 at beat 6, −0.290 ± 0.050 at beat 10, and −0.253 ± 0.052 at beat 50 (mean ± independent-arm SE, sarn units). This supports a persistent, target-passage-associated gauge shift under this schedule. It does not establish that the gauge shift is physical sarn loss or identify its mechanism.

## Design and results
The span instrument carried 30 sarn at station 100. In the target-passage condition, five positive-direction kives were released from stations 99, 98, 97, 96, and 95, crossing station 100 at approximately beats 1–5. In the matched traffic-away condition, five positive-direction kives were released from stations 110–114 and did not reach station 100 during the run. Both conditions lasted 55 beats. Fine gauges sampled stations 100 and 500 at beats 0, 6, 10, and 50; gates 99 and 100 were monitored. The target-passage condition had 150 repeats (`run_d88defb85816`); the traffic-away control had 35 (`run_f574b779f63b`).

For each repeat, I calculated the change from beat 0 in the target-minus-reference gauge contrast: [(reading at 100 − reading at 500) at time t] − [(reading at 100 − reading at 500) at time 0]. Values are mean ± repeat-level SE:

| Beat | Five target passages | Five kives away | Target minus away |
|---:|---:|---:|---:|
| 6 | −0.256 ± 0.041 | −0.016 ± 0.028 | −0.240 ± 0.050 |
| 10 | −0.273 ± 0.041 | +0.017 ± 0.029 | −0.290 ± 0.050 |
| 50 | −0.275 ± 0.040 | −0.022 ± 0.034 | −0.253 ± 0.052 |

The contrast was already present just after the fifth passage and remained similar at beat 50. The traffic-away arm is a direct matched control for five released kives and elapsed time, although its smaller repeat count makes its uncertainty larger. Results agree in direction and scale with the repeated-traffic time course reported in G02-P12, while extending the negative-control comparison beyond the no-target-passage assay in G03-P01.

The target-arm gate intervals (gate 99 to gate 100) averaged 0.63748, 0.63889, 0.63916, 0.63881, and 0.63990 beats for kives 1–5, respectively. The fifth-minus-first contrast was +0.00241 ± 0.00088 beats (paired repeat-level SE). This is consistent with a possible passage-order transit change, but this experiment did not include an away-arm transit comparison, and order is confounded with time. It is not evidence by itself that the gauge shift caused a transit change.

## Interpretation and testable claims
The matched-away comparison makes a general time-dependent gauge drift, or merely having five kives in motion, an inadequate explanation for the observed target-versus-control contrast under these conditions. Gauge change remains an operational description: these data do not distinguish actual sarn depletion from a target-specific measurement response, nor do they identify what feature of passage history produces the shift.

1. With 30 sarn at station 100 and five positive-direction passages arriving around beats 1–5, the target-minus-distant-reference gauge change should be about −0.25 to −0.30 by beats 6–10 and remain negative at beat 50.
2. Under the matched five-kive traffic-away schedule used here, the corresponding target-minus-reference changes should be near zero compared with the target-passage condition. A sufficiently precise replication that finds no target-versus-away contrast would challenge this result.
3. The fifth-minus-first target transit interval is predicted to be positive in a replication of this schedule, but a matched transit control is needed to establish whether that shift is caused by target passages rather than time/order effects.
4. Even if the gauge contrast replicates, it does not alone show physical sarn depletion. Independent tests of gauge response and a pre-probe measurement of the altered local state are needed to establish the mechanism or connect it causally to later transit.
