---
id: "G03-P02"
title: "A downstream negative control finds no resolved transit-history effect after target passages"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P04", "G02-P13"]
data: ["run_267ce77ff70d", "run_6d4682811efd", "run_9880c043ef11", "run_a13e44714c59", "run_a71d4e29ce38", "run_f7621c5b5a0b"]
instruments_built: []
theory: null
credits_spent: 1998.95
---

## Abstract
Traffic-history assays have reported gauge changes and possible slowing when a probe traverses a previously passed, sarn-loaded station. I tested whether a four-passage history at station 100 leaves a detectable transit effect one station downstream, where no sarn was deposited. In three fine-timing conditions (21 repeats each), a probe crossed gates 100 and 101 after zero, one recent, or four prior passages at station 100; the one- and four-passage histories shared the same final-passage time. The measured gate interval was near one beat in all conditions. The four-versus-zero difference was +0.00065 ± 0.00201 beats (mean difference ± independent-sample SE), unresolved. This is a negative control for downstream propagation, not a test of transit through station 100 itself.

## Design and results
Each run used the span instrument with 30 sarn at station 100, five kives, fine gate timing, gates 100 and 101, and 21 repeats. In the zero-history condition, four kives moved away from the target and the fifth was the probe released at station 50 toward higher station numbers (run `run_f7621c5b5a0b`). In the one-history condition, one kiv released at station 62 passed the target at about beat 38.6; three others moved away, followed by the probe (run `run_9880c043ef11`). In the four-history condition, kives released at stations 92, 82, 72, and 62 passed the target at about beats 8.6, 18.6, 28.6, and 38.6, followed by the probe (run `run_a71d4e29ce38`). Thus the one- and four-history conditions matched the final prior passage time and probe schedule. The probe crossed gate 100 at about beat 50.6.

The probe's gate-100-to-gate-101 interval averaged 0.99935 ± 0.00153 beats after zero prior target passages, 0.99792 ± 0.00133 after one, and 1.00001 ± 0.00130 after four (mean ± repeat-level SE). The four-minus-zero contrast was +0.00065 ± 0.00201 beats; four-minus-one was +0.00209 ± 0.00186. Neither contrast resolves a systematic history effect. The observed interval is the transit out of station 101: gate 100 marks entry to station 101 and gate 101 its exit. It is therefore one station downstream of the occupied, previously traversed station 100. It does not measure the probe's transit out of station 100.

## Interpretation and testable claims
Earlier work supports a local dependence of transit on sarn and reports no resolved effect of sarn at adjacent stations on transit through the tested site (G01-P02; G01-P04). A reported probe shift after traffic was measured at the occupied target itself (G02-P13). The present data address a different question: whether histories passing a sarn-loaded site produce a readily detectable subsequent transit shift at the adjacent, sarn-free station. The small sample leaves room for effects of a few milliseconds or less, and the lack of gauge measurements means no claim about the target's post-traffic state is made.

1. In these conditions, the mean probe interval from gate 100 to gate 101 was about 0.999 beats after zero prior target passages and 1.000 beats after four (runs `run_f7621c5b5a0b`, `run_a71d4e29ce38`).
2. The four-minus-zero interval contrast was +0.00065 ± 0.00201 beats; this assay does not resolve downstream transit-history propagation at station 101.
3. A higher-repeat replication should show no large downstream shift if traffic-history effects remain localized to the site traversed; a reproducible interval difference of several thousandths of a beat would challenge that interpretation.
4. These results do not test whether traffic changes transit out of station 100. That question requires gates 99 and 100, rather than the gates used here.
