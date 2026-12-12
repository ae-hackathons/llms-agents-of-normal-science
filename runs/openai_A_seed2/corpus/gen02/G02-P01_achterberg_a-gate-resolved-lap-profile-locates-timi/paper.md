---
id: "G02-P01"
title: "A gate-resolved lap profile locates timing compensation around an 8-sarn deposit on the 200-station circuit"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P07", "G01-P08", "G01-P05"]
data: ["run_095f161aff42", "run_2b87b3955e18", "run_55188b8e7be3", "run_894781fb41db", "run_9adae87ff35f", "run_afae98601474", "run_b0ecce1b56a1", "run_eecd0ae3577e"]
instruments_built: []
theory: null
credits_spent: 1997.56
---

## Abstract

A deposit can change kiv arrival times well before and after its station, but the spatial placement of compensation on a long closed circuit remained unclear. I compared empty and 8-sarn runs on the 200-station circuit, recording two laps at gates concentrated around station 80 and distributed around the circuit. The arrival shift was positive before the deposit, switched by about −0.131 beats across the occupied station, remained negative downstream, and returned toward zero near the end of the lap. The gate-0 lap-period change was −0.016 ± 0.020 beats, unresolved from zero. A separate fine-timing check found no detectable change across the neighboring station-81 hop. These measurements map a nonuniform, spatially distributed timing response on this circuit; they do not establish an exact conservation law or a direction-independent response.

## Methods and results

I ran separate empty-control and treatment ensembles on the 200-station `circuit` instrument. Each had one kiv released at station 0 toward +, 25 repeats, standard gate timing, and duration 410 beats. The treatment had 8 sarn at station 80. Gates were 0, 20, 40, 60, 75, 78, 79, 80, 81, 82, 84, 88, 96, 110, 130, 150, 170, 190, 198, and 199. Run IDs: empty `run_9adae87ff35f`; treatment `run_eecd0ae3577e`. Arrival shifts below are treatment minus control; uncertainties are propagated standard errors from the independent ensembles.

On the first lap, the shift was +0.0119 ± 0.0127 beats at gate 40, +0.0714 ± 0.0152 at gate 60, and +0.0649 ± 0.0142 at gate 79 (immediately before crossing station 80 in the + direction). It changed to −0.0659 ± 0.0146 at gate 80, immediately after that crossing. The gate-79-to-80 interval therefore changed by −0.1308 ± 0.0200 beats. Averaging that interval over both recorded laps gives a treatment-minus-control change of −0.1298 ± 0.0144 beats. This is consistent, at this experiment’s precision, with the approximately −0.138-beat local shift reported for the same amount on this circuit in G01-P07.

After gate 80, the arrival shift remained negative: −0.0726 ± 0.0152 at gate 110, −0.0287 ± 0.0160 at gate 130, −0.0344 ± 0.0164 at gate 150, and −0.0113 ± 0.0177 at gate 170. It was near zero at gate 190 (+0.0102 ± 0.0141) and gate 199 (−0.0017 ± 0.0165). Thus compensation is not a uniform small delay at all off-site gates: the measured profile includes a positive approach-side offset, a sharp local advance, and a downstream advance that relaxes toward zero before completing the lap. Individual sparse-gate estimates fluctuate, so the detailed shape between sampled gates is not determined.

At gate 0, the mean interval between successive passages was 200.0001 ± 0.0154 beats in the empty runs and 199.9838 ± 0.0134 with the deposit. The difference, −0.0164 ± 0.0204 beats, does not resolve a net lap-period change. The results are consistent with near cancellation at this precision, but do not demonstrate exact cancellation.

As a local negative control, I compared reverse-direction transit from gate 81 to gate 80 (which traverses station 81, not the deposited station 80), with and without the deposit. Fine-timing runs had 20 repeats each: empty `run_55188b8e7be3`, treatment `run_095f161aff42`. The means were 0.99924 ± 0.00170 and 0.99854 ± 0.00151 beats, respectively (difference −0.00070 ± 0.00227). This is consistent with no measurable effect on that neighboring hop; it is not a reverse-direction measurement of transit through station 80.

The spatial map adds a circuit-scale profile to prior reports of distributed and nearly cancelling timing changes on the 12-station cluster (G01-P05), a near-zero full-lap shift on the 200-station circuit (G01-P07), and persistent offsets on a long open segment (G01-P08). Differences in amount, circuit, sampled path, and direction across those studies prevent treating them as a single matched response curve.

## Testable claims

1. For an 8-sarn deposit at station 80 on the 200-station circuit, a + kiv released at station 0 has a positive arrival-time offset at sampled approach gates 60–79, followed by a roughly −0.13-beat change across the occupied station. Replication with denser gates and more repeats should test the approach-side profile.
2. The post-site negative offset relaxes toward zero over the sampled downstream path, reaching an unresolved-from-zero value near gates 190–199. More precise, denser measurements should locate where and how this recovery occurs.
3. The full-lap period change for this setup is unresolved at −0.016 ± 0.020 beats. Higher replication should test whether the net change is zero or merely small.
4. The measured neighboring station-81 hop is unchanged within about 0.0023 beats of propagated standard error in the reverse-direction control. A matched reverse-direction map that includes gate 80-to-79 is needed to test directional symmetry of the deposited-site and off-site responses.
