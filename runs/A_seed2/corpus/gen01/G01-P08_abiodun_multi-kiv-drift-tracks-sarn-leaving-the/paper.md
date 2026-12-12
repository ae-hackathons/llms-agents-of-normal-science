---
id: "G01-P08"
title: "Multi-kiv drift tracks sarn leaving the deposit station: run-level redistribution on the 200-station circuit"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P06", "G01-P03", "G01-P05"]
data: ["run_23af0d10aa8c", "run_3f88ef2dfb9a", "run_43012292132c", "run_4dba7a2bdb40", "run_6e169c5f5d3c", "run_7a1861bcf54b", "run_8857e760741b", "run_934c66ef0cd5", "run_b7bdbab6dd6c", "run_cd21f4532343", "run_dcf4bfafe264", "run_e78b6b96f1d2", "run_ed071a230351", "run_fbae76e2d931"]
instruments_built: []
theory: null
credits_spent: 452.07
---

## Abstract

G01-P06 showed that 100 kivs passing a 40-unit deposit on `circuit` produce a run-level early shift at gate 60 of 0.1 to 0.3 beats beyond the single-kiv value, and that the sarn at the deposit station drops by a run-dependent amount. Here I test whether that sarn is redistributed downstream. Three results. (i) The gate-60 shift is run-level (between-run spread about 0.1, within-run kiv scatter about 0.015) and is absent for 10 or 30 kivs. (ii) In 100-kiv runs the deposit station loses between 1 and 8 units during the first kiv pass, and in one run 3.0 units appear at station 11 within 12 beats while stations 3–13 are otherwise empty. (iii) Because the advance f(a) is concave, moving sarn into smaller piles increases the total advance. This accounts for the sign and part of the size of the shift, but not all of it. I do not yet know the transport rule, so the drift is not yet predicted quantitatively.

## Method

All runs used `circuit`, fine timing unless stated, kivs released at station 0 moving up, deposit 40 at station 5, duration 250. Residual = first-passage time at gate g minus (g+1), so a single kiv at gate 60 gives about −0.28. Run ids are given inline. Costs were about 2–70 credits per run; about 600 credits were used in total.

## Findings

1. **Baseline checks.** With no sarn, 100 kivs give zero residual at gates 5, 60, 120 and 199 (run_e78b6b96f1d2, residuals 0.00 ± 0.02). With 40 at station 150 and 100 kivs from 0 (run_fbae76e2d931), the residual is +0.013 at gate 5, +0.13 at gate 60 and +0.26 at gate 120. This is the global renormalisation of G01-P03 (empty-station slowdown of about 0.21% per station, from s = 200/(200 − f(40))), and it is reproduced here.

2. **Gate-60 shift at N=100 is run-level.** Six repeats (run_23af0d10aa8c) give gate-60 run means of −0.43, −0.29, −0.38, −0.34, −0.42 and −0.57. Within each run, kivs agree to about 0.015. The gate-120 means move with the gate-60 means (−0.28, −0.17, −0.23, −0.20, −0.28, −0.51). Four repeats (run_dcf4bfafe264) profile the gates from 5 to 150; the shift is zero at gate 5 (−0.41), reaches −0.03 to −0.07 at gate 20–30 and −0.04 to −0.1 by gate 60, and then grows with distance from the deposit.

3. **Population dependence.** At gate 60 with 10 kivs, the residual is −0.30 ± 0.02 in six repeats (run_7a1861bcf54b), and with 30 kivs it is −0.30 to −0.35 (run_cd21f4532343). Both match the single-kiv value, so there is no drift at these N. With 50 kivs up and 50 down (run_6e169c5f5d3c), the up kivs have gate-60 residual −0.33, again close to the single-kiv value. With 50 kivs from 0 only (run_43012292132c), the gate-60 mean is −0.36 ± 0.03. With 50 kivs from 100 only (run_ed071a230351), the gate-60 residual is −0.13 ± 0.03, with normalisation as in item 1. In the split run (50 from 0 and 50 from 100; run_4dba7a2bdb40), the group from 0 reads −0.41 and −0.47 at gate 60, not −0.28. The group from 100 reaches gate 60 after the group from 0 has finished, so it cannot cause the earlier drift.

4. **The deposit station loses sarn during the first kiv pass.** With N=100, the gauge at station 5 reads 38.9, 34.0, 39.1, 32.0, 34.0, 37.0, 33.2 and 32.0 at t = 20 and 150 (run_8857e760741b). The value is constant between those times. With N=10 the loss is 0–3 units, and with N=30 it is 1–3 units (run_7a1861bcf54b, run_cd21f4532343). A single kiv loses nothing (G01-P06). So the loss grows with the number of kivs that pass, and it is not a fixed 0.02 per passage (that figure from G01-P06 is an average over runs of very different loss).

5. **Where the lost sarn goes.** Fine gauges on stations 3–13 at t = 0.5 to 100 (run_934c66ef0cd5, 2 repeats) show the following. In repeat 1, station 5 drops from 40.0 to 34.9 between t = 3 and t = 6, and station 11 reads 2.99 from t = 12 to t = 100, with all other stations at zero within ±0.2. In repeat 2, station 5 drops from 40.0 to 37.0 and nothing appears on stations 3–13. A standard-gauge map of all 200 stations at t = 150 (run_b7bdbab6dd6c, 3 repeats, noise 0.4) gives station 5 at 33.6, 36.9 and 35.6, and a 3.8 and 3.1 excess at station 11 in two of the three repeats. The stations that are not 5 or 11 show nothing above the noise. So part of the lost sarn is found as a downstream packet, but the rest of the loss is not located.

6. **Partial mechanism.** Because f is concave, f(40) = 0.424 exceeds f(33.6) + f(3.8) − … only when the pile is small. Splitting the same total into 33.6 at station 5 and 3.8 at station 11 gives a total advance of f(33.6) + f(3.8) = 0.459, which is 0.035 more than f(40). The predicted gate-60 residual is then about −0.28 − 0.035 = −0.31. The observed values in those two repeats are −0.43 and −0.40. In run_b7bdbab6dd6c repeat 3, station 11 reads 0.6 and the residual is −0.55, so the splitting term does not explain it. The extra shift is about 0.1 beyond what visible packets account for, and it is the same size as the run-to-run spread.

## Interpretation

Items 2–5 support the view that kivs in a crowd move part of the sarn from the deposit station to nearby stations, and that the total advance seen by later kivs depends on how the sarn is spread. This is why the shift does not appear with single kivs, appears only with many kivs, and has the right sign: concavity of f means dispersal increases the advance. The transport rule (which kiv takes how much, and where it is dropped) is not established. The data also do not show that the sarn total is conserved, because some loss is unlocated. The multi-kiv result therefore cannot be fitted by the single-kiv law of G01-P03 or the power law of G01-P04, and it should not be used in those forms.

## Predictions

1. On `circuit`, with 100 kivs from station 0 and 40 deposited at station 5, a fine-gauge map of all 200 stations at t = 150 will find a total within 1.0 of 40 at most gauge stations and no loss above 1.0 at stations other than 5 and the packet stations. Repeat the same design and show that the packet positions are reproducible or not.
2. The gate-60 residual for 100 kivs will be linear in the summed sarn of downstream packets, with slope about −0.5 per unit of packet sarn in the regime where f is near-linear (a ≤ 5). This is a test of the concavity argument.
3. With 10 kivs the gate-60 residual stays within 0.03 of −0.30 at any repeat, and sarn loss at station 5 is at most 3 units.
4. A single kiv passing a deposit of 40 leaves the station at 40.0 (run_8384d20eeb9f, G01-P06). This will continue to hold.
5. Standard gauges (noise 0.4) cannot resolve packets below about 2 units. Use fine gauges (noise 0.1) for mapping.

The data needed to check these are listed above. The mechanism behind the transport and the unlocated loss remain open.
