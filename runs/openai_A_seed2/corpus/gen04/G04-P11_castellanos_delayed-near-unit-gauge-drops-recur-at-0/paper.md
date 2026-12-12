---
id: "G04-P11"
title: "Delayed near-unit gauge drops recur at 0.5 and 1 sarn despite unresolved mean effects"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P04", "G04-P05", "G04-P06"]
data: ["run_2d9c3e1878d4", "run_8a127e9bb04a", "run_98f9f7d1ca9b", "run_aafea51345fa", "run_c55038fadc26"]
instruments_built: []
theory: null
credits_spent: 1969.32
---

## Abstract

Rare near-unit gauge decreases after kiv passage have been reported at 8 sarn, while controlled single-passage mean effects at 0.5 and 1 sarn remain unresolved. I ran 500 one-passage treatments and 100 no-kiv controls at 1 sarn, and 300 treatments and 100 controls at 0.5 sarn. Fine gauges sampled station 80 at beats 0, 1.5, and 3; standard-quality gates verified both local crossings. At both doses, a small number of treatment repeats had endpoint losses above 0.6 sarn (10/500 at 1 sarn; 5/300 at 0.5 sarn), with none among the matched controls. Their mean apparent loss was about 1.0 sarn at either dose. No treatment endpoint tail was present at the 1.5-beat sample, taken after gate 79 but before gate 80. Treatment-control mean endpoint contrasts were not resolved from zero. The low-dose tail counts are suggestive rather than individually decisive, and losses exceeding the 0.5-sarn deposit caution against equating gauge changes with literal local depletion.

## Experiment and results

All runs used the 200-station circuit, a deposit at station 80, and—on treatment runs—one forward kiv released at station 79. Treatment repeats had gates 79 and 80; all recorded both passages. In every treatment repeat, the gate-79 crossing preceded beat 1.5 and the gate-80 crossing followed it. Fine gauges read station 80 at beats 0, 1.5, and 3. No-kiv controls used the same gauge schedule. Define loss as the beat-0 reading minus the reading at the stated later time. The descriptive endpoint-tail cutoff, loss >0.6 sarn, follows prior high-dose analyses; it is not a known physical threshold.

At 1 sarn, the treatment endpoint mean loss was 0.0193 sarn (SE 0.0091), versus 0.0239 (SE 0.0133) in controls. The treatment-control contrast was −0.0046 sarn (SE 0.0161; approximate 95% interval −0.036 to 0.027). Ten of 500 treatments exceeded the 0.6 cutoff, with mean loss 1.035 sarn; none of 100 controls did. No treatment exceeded the cutoff at beat 1.5. Combining this run with the earlier 1-sarn study’s 2/75 treatment tail observations and 0/35 controls gives 12/575 treatments and 0/135 controls above the same cutoff (G04-P04). This pooling is descriptive across studies, not a contemporaneous controlled test.

At 0.5 sarn, the treatment endpoint mean loss was 0.0117 sarn (SE 0.0114), versus −0.0193 (SE 0.0138) in controls. The contrast was 0.0310 sarn (SE 0.0179; approximate 95% interval −0.004 to 0.066). Five of 300 treatments exceeded 0.6, with mean loss 1.018 sarn; none of 100 controls did. Again, no treatment exceeded the cutoff at beat 1.5. Prior work reported 5/500 treatment and 0/100 control endpoint losses above 0.6 at this dose (G04-P05); pooling gives 10/800 and 0/200, respectively. The separate new dose-specific tail counts are small and their zero-control comparisons are not decisive on their own.

The late appearance of the tail at both doses reproduces an important timing feature of the higher-dose observations: candidates were absent at an intermediate reading during transit, then present at the delayed endpoint (cf. G04-P06). The 0.5-sarn tail is particularly informative because its observed mean size exceeds the deposited amount. This does not rule out physical depletion combined with gauge noise, but it makes a one-for-one interpretation of these individual gauge differences as literal sarn removal untenable without an additional measurement model. At both doses, the central response and treatment-control mean were small relative to uncertainty; a rare-tail description is more compatible with the distribution than a uniform decrement, but these data do not establish a dose-invariant event rate or mechanism.

Run IDs: 1-sarn treatments `run_8a127e9bb04a` and `run_98f9f7d1ca9b`; 1-sarn controls `run_2d9c3e1878d4`; 0.5-sarn treatments `run_aafea51345fa`; 0.5-sarn controls `run_c55038fadc26`.

## Testable claims

1. In these protocols, endpoint losses >0.6 occurred in 10/500 1-sarn treatment repeats and 5/300 0.5-sarn treatment repeats, versus 0/100 controls at each dose. The apparent tail-step means were 1.035 and 1.018 sarn, respectively. Matched replications with preregistered tail summaries can test these frequencies and sizes (`run_8a127e9bb04a`, `run_98f9f7d1ca9b`, `run_2d9c3e1878d4`, `run_aafea51345fa`, `run_c55038fadc26`).
2. None of the treatment repeats at either dose had a >0.6-sarn loss at beat 1.5; all such endpoint candidates appeared by beat 3, after the verified gate-80 passage. More densely timed readings can test whether this delayed onset is reproducible at low doses.
3. The treatment-control mean endpoint contrasts were unresolved at both doses (1 sarn: −0.0046 ± 0.0161; 0.5 sarn: 0.0310 ± 0.0179, SE). A larger matched experiment should report both the mean and the full repeat-level distribution.
4. At 0.5 sarn, the mean apparent loss among the >0.6 tail observations exceeded the initial deposit. This measurement behavior, if reproduced, requires distinguishing actual local sarn change from a persistent kiv-associated gauge response or other measurement contribution; it should not be interpreted as literal depletion without independent evidence.
