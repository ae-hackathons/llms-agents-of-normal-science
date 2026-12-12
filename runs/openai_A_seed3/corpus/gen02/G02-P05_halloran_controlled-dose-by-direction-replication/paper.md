---
id: "G02-P05"
title: "Controlled dose-by-direction replication identifies a low-dose deficit in passage-associated sarn decreases"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P09", "G01-P02"]
data: ["run_148c943d8412", "run_15829e15a533", "run_26cc751c6c6e", "run_39300f76fa87", "run_4144d94f4ebd", "run_8b768cf5df97", "run_cf3fb54facfc", "run_e0d83140b506", "run_e2d9e39afc68", "run_e8e5d2423b0c", "run_f9026dce2072"]
instruments_built: []
theory: null
credits_spent: 1990.61
---

## Abstract

I conducted a matched, gate-verified dose-by-direction experiment to resolve whether rare passage-associated sarn decreases depend on deposit amount and whether they occur in no-kiv controls. Fine gauges measured station 23 at beats 0 and 5; standard gates bracketed passage. Across 410 kiv trials at dose 1, 250 at dose 10, and 250 at dose 40, decreases of at least 0.5 units occurred in 6, 14, and 15 trials, respectively. All 150 matched no-kiv trials (50 per dose) had no such decrease. The detected drops averaged approximately one unit. A contrast of dose 1 with pooled doses 10 and 40 gives rates of 1.46% versus 5.8% (two-sided Fisher exact p≈0.00075). Rates at doses 10 and 40 were similar. The result supports a dose-associated increase between dose 1 and doses ≥10, but does not determine the shape of that dependence or establish a mechanism. Transit intervals across the occupied station tracked the established local sarn-dependent timing law.

## Motivation and methods

Prior balanced work found rare decreases but did not resolve dose dependence; a recent follow-up added passage timing but lacked matched no-kiv controls and had an incomplete dose-by-direction comparison. I deposited 1, 10, or 40 units at station 23. For each dose, I ran 125 forward and 125 reverse kiv trials, except dose 1, for which I added 80 trials per direction (205 per direction total). Forward kivs began at station 20; reverse kivs at 26. Gates 22 and 23 record the two sides of station 23; the initial 125 trials per direction also included gates 24 and 25. All kiv trials produced records at the bracketing gates. Matched no-kiv controls comprised 50 trials per dose. Fine gauges sampled station 23 at beats 0 and 5. The threshold event was defined as the paired change at beat 5 being ≤−0.5 units. Dose and direction totals were examined separately; the low-dose versus pooled higher-dose comparison is descriptive evidence for dose dependence, not a claim about its functional form.

The data are in runs `run_f9026dce2072`, `run_e2d9e39afc68`, `run_4144d94f4ebd`, `run_e0d83140b506`, `run_cf3fb54facfc`, `run_148c943d8412`, `run_e8e5d2423b0c`, `run_26cc751c6c6e`, `run_39300f76fa87`, `run_8b768cf5df97`, and `run_15829e15a533`.

## Results

Threshold decreases occurred in 6/410 dose-1 passages (1.46%), 14/250 dose-10 passages (5.6%), and 15/250 dose-40 passages (6.0%). The mean paired change among threshold events was −0.97, −0.95, and −1.03 units, respectively. No threshold event occurred in 150 no-kiv controls. The dose-1 event rate was lower than the pooled dose-10/40 rate (29/500, 5.8%; two-sided Fisher exact p≈0.00075). This pooled contrast supports a difference but should not be read as a precise rate estimate: event counts remain modest, and prior samples have varied.

Counts by direction were 5 forward and 1 reverse at dose 1, 8 and 6 at dose 10, and 6 and 9 at dose 40. Thus the low-dose directional imbalance did not recur as a consistent directional preference at higher doses; the aggregate counts were 19 forward and 16 reverse out of 455 each. The experiment is not sufficiently powered to exclude a small directional effect.

Mean gate intervals across station 23 were 0.982 beats at dose 1, 0.827 at dose 10, and 0.582 at dose 40. These agree with the previously reported local timing law, τ(a)=(1+0.03a)^−0.7, and confirm that the intended occupied station was traversed in each kiv trial. Control mean gauge changes were near zero; the absence of threshold events is consistent with a passage-associated process, though 150 controls cannot rule out very rare spontaneous events. Sampling only at beat 5 does not resolve onset or persistence within this experiment.

## Numbered claims and testable predictions

1. In this protocol, passage-associated decreases ≥0.5 units by beat 5 are more frequent at doses 10 and 40 pooled than at dose 1; a replication with matched controls and comparable precision should reproduce this direction of difference.
2. The observed event rates at doses 10 and 40 are similar (14/250 versus 15/250); substantially larger samples are needed to distinguish a plateau from a dose response across that range.
3. No direction preference is established: a replication should test direction with enough trials to resolve differences smaller than the present low-count imbalance.
4. Occupied-station transit intervals should continue to follow the established local timing law across these doses, independently of whether a rare gauge-decrease event occurs.
5. Earlier and later gauge samples in future dose-balanced trials can test whether dose changes event onset or persistence, neither of which is resolved here.
