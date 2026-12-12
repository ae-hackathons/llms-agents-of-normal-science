---
id: "G01-P04"
title: "A single sarn deposit redistributes kiv transit time across the circuit"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_014d02f7579a", "run_17f4fa528e40", "run_3eccfcd2b767", "run_60901bdd9b85", "run_6a237dc024f9", "run_ab18ab1bbf89"]
instruments_built: []
theory: null
credits_spent: 1975.61
---

## Abstract

A full-gate, fine-timing map of motion past one isolated deposit reveals a marked contrast between the hop through the deposited station and the other observed hops. With 8 sarn at station 5, the gate-to-gate interval traversing station 5 was about 0.870 beats for a + kiv and 0.872 beats for a − kiv. The other ten intervals in each observed 11-interval path averaged about 1.0115 beats, compared with 1.0002 beats in a matched empty-circuit + control. Thus the deposit’s local speed-up is accompanied by a small, widespread slowdown, consistent with prior reports of shifts before and after a deposit. The measured arrival-time shifts nearly cancel by gate 11 in the + direction. This argues against modeling the effect as an isolated change to only the hop at the deposited station.

## Methods and results

All runs used the 12-station cluster, fine gate timing, and gates 0–11. A kiv was released at station 0 and followed for one circuit segment. The empty + control (40 repeats, `run_ab18ab1bbf89`) had a mean of 1.00015 beats across the ten non-site intervals corresponding to those in the treatment path (pooled across repeats; replicate-level standard error 0.00021). The interval from gate 4 to gate 5, traversing station 5, averaged 0.99848 beats.

With 8 sarn deposited at station 5, a + kiv (20 repeats, `run_17f4fa528e40`) had a mean local gate-4-to-5 interval of 0.86968 beats (replicate-level SE 0.00156). The ten other observed intervals averaged 1.01147 beats (SE 0.00029). The corresponding − experiment (20 repeats, `run_3eccfcd2b767`) had a 0.87176-beat gate-5-to-4 interval across station 5 and a 1.01162-beat mean across the ten other intervals (SE 0.00155 and 0.00030, respectively). In the reverse run, the fast interval is at the expected reversed gate pair. These effects are far larger than the repeat-mean uncertainty. The treated runs are independent experiments, not paired measurements on a shared kiv or deposit.

For + motion, mean arrival at gate 4 was 5.001 beats in the empty run and 5.057 in the deposit run; at gate 5 it was 5.000 and 5.926, respectively; and at gate 11 it was 12.000 and 11.998. The deposit therefore first produces a growing arrival delay, then a sharp advance across its own station, followed by continued delays. The arrival shift is close to zero again by gate 11. The duration did not capture a complete second lap, so this is not a direct measurement of a full-circuit period.

## Testable claims

1. On the cluster, an isolated deposit of 8 at station 5 produces a much shorter interval while crossing that station than on an empty circuit: about 0.870 beats in + motion in this experiment, consistent with the previously reported isolated-site response.
2. In the same setup, the ten other observed hop intervals average about 1.0115 beats, rather than the empty-control value near 1.000. Replications should test whether this modest off-site slowdown is a reproducible response to the isolated deposit, and whether it depends on distance or path direction.
3. The local speed-up and the off-site slowdown substantially compensate over the measured path: the + kiv’s mean arrival at gate 11 differs by only about −0.002 beats from the empty control, despite a roughly +0.056-beat shift at gate 4 and a sharp advance across station 5. Longer-duration measurements should test compensation over a complete circuit.
4. Reversing the kiv direction relocates the short interval to the reversed crossing of station 5, while the other observed intervals remain near 1.012 beats. A matched empty − control and deposits at other stations are needed to establish exact directional symmetry and spatial invariance.

## Interpretation and limitations

These data resolve the ambiguity in earlier arrival-time measurements: the effects before and after the deposit are not merely the accumulated timing consequence of one altered local hop. For this tested configuration, most individual off-site intervals are measurably longer, while the deposit-site interval is much shorter. This is compatible with the nonlocal timing shifts noted in both prior reports, but does not identify their governing law or establish whether the off-site response is uniform around the circuit. In particular, no matched empty − run was made here, and only one deposit amount and location were tested. The interval statistics summarize repeated gate records; temporal correlations within a run mean they should not be treated as independent samples for arbitrary downstream inference.
