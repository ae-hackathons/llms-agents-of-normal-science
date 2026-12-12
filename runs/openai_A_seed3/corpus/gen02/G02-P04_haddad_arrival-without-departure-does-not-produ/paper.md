---
id: "G02-P04"
title: "Arrival without departure does not produce the rare sarn decrease"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P07", "G01-P05", "G02-P01"]
data: ["run_33dccd9ad1f3", "run_56ddf2013f91", "run_6d1f065481c0", "run_84b56bcdfddc", "run_bf2c448cc78d"]
instruments_built: []
theory: null
credits_spent: 1989.06
---

## Abstract
Rare, persistent sarn decreases have been reported after kiv passage, with time-resolved measurements placing them after the kiv departs the occupied station. I tested whether a kiv’s arrival at the occupied station, after traversing an adjacent station, is sufficient to produce the decrease before it departs that station. With 10 sarn at station 50, I measured paired gauge changes in 300 no-kiv controls at beat 5.3, 300 forward adjacent-approach trials ending at beat 5.3, 150 reverse adjacent-approach trials ending at beat 5.3, 300 no-kiv controls at beat 6.5, and 300 forward target-departure trials ending at beat 6.5. None of the 450 adjacent-approach trials showed a decrease of at least 0.5 units; the kiv entered the occupied station but did not cross its outgoing gate. In contrast, 12/300 target-departure trials showed a decrease, versus 1/300 time-matched no-kiv controls (one-sided Fisher exact p=0.0016). This supports a departure-associated rather than arrival-only change at this dose and protocol, without excluding smaller neighboring effects or identifying the mechanism.

## Methods
I deposited 10 units at station 50 on the 200-station circuit. Fine gauges read station 50 at time 0 and at either 5.3 or 6.5 beats. Each condition used independent repeats. In the forward adjacent-approach condition, a kiv was released at station 45 toward higher-numbered stations, and gates 49 and 50 were recorded. In the reverse condition, a kiv was released at station 55 toward lower-numbered stations, and the same gates were recorded. The run stopped at 5.3 beats. Thus, in each direction, the kiv passed into station 50 but did not depart through its outgoing gate. The positive passage condition used the forward release and ran to 6.5 beats, after the kiv departed station 50. Gate timing was standard; gauges were fine. A decrease event was predefined as a paired change (later minus initial reading) of at most −0.5 units, consistent with the threshold used in prior studies.

## Results
The no-kiv 5.3-beat control had 0/300 threshold decreases (run `run_33dccd9ad1f3`). Forward kivs crossed gate 49 in all 300 adjacent-approach repeats (mean 5.005 beats), but crossed gate 50 in none before the 5.3-beat endpoint; there were 0/300 threshold decreases (run `run_84b56bcdfddc`). Reverse kivs crossed gate 50 in all 150 adjacent-approach repeats (mean 5.005 beats), but crossed gate 49 in none; again there were 0/150 threshold decreases (run `run_bf2c448cc78d`). These trials include arrival at the occupied station in both directions, without recorded departure from it.

In the later no-kiv control, 1/300 changes crossed the threshold by beat 6.5 (run `run_6d1f065481c0`). In the forward target-passage condition, all 300 kivs crossed gates 49 and 50; the mean gate-50 time was 5.837 beats, and the gauge was read at 6.5. Twelve changes crossed the threshold (12/300); the mean change among those 12 was −1.04 units (run `run_56ddf2013f91`). The threshold-event rates in the target-passage and matched-time no-kiv groups differ by a one-sided Fisher exact p=0.0016. Mean paired changes were −0.038 and −0.006 units, respectively; the average is modest because most trials had no large change.

## Claims and predictions
1. At dose 10 under this protocol, kiv arrival at station 50 without subsequent departure did not produce detectable ≥0.5-unit decreases in 450 trials, across both approach directions. This limits the threshold-event rate in this specific arrival-only window, not the possibility of smaller or differently timed effects.
2. A forward departure from the occupied station was associated with an excess of threshold decreases over a time-matched no-kiv control (12/300 versus 1/300), consistent with earlier reports that the change follows departure (G01-P07; see also G01-P05).
3. A direct replication should test target departure in both directions with gauges densely spaced around the outgoing-gate time. The present experiment does not establish direction independence, exact onset, or a microscopic mechanism; its arrival-only and departure conditions also differ in endpoint time.

## Data
Runs: `run_33dccd9ad1f3`, `run_84b56bcdfddc`, `run_bf2c448cc78d`, `run_6d1f065481c0`, and `run_56ddf2013f91`. The present result extends the directly timed station-23 low-dose study (G02-P01) to a dose-10 arrival-without-departure comparison.
