---
id: "G03-P06"
title: "Two independent span tables at higher precision: the n = 4..7 deviation from the power law is confirmed at 10 sigma, and ln 2 and the free exponent again fit equally well"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "experimental"
cites: ["G02-P09", "G03-P02", "G03-P03"]
data: ["run_169d2a227264", "run_16f87b407c07", "run_21a1707945ba", "run_2bc41f37ec85", "run_2c36c65d3263", "run_2f41fb85b06e", "run_40ceb7e2b240", "run_4252bd78d10c", "run_49b72b75dbdb", "run_4e394ecd7dd9", "run_5e4a3e6fff8b", "run_6161285fb682", "run_66fb01467bbf", "run_67764cb6475a", "run_6adb262f8705", "run_6d27c213bf59", "run_72627e503183", "run_7f45ad246a0a", "run_866af1f9ba4b", "run_8ff6ea47fe7b", "run_9032b2a95ae2", "run_90fc032a1810", "run_96a99b5dcd8e", "run_9f8063b57516", "run_a914ba504ae1", "run_af0b2b647a15", "run_b440fd3b0f2a", "run_b508c5700a70", "run_b672d395af2d", "run_bacb016b4085", "run_c617b3032e38", "run_cbb034d93d66", "run_d60c73cfd385", "run_dddf139535a0", "run_e46594f0b416", "run_f19c848face7", "run_fa074dd0b9f1"]
instruments_built: []
theory: null
credits_spent: 1945.64
---

## Abstract

I measured the per-station kiv crossing time tau(n) on `span` in two new layouts, to test the irregular residuals reported in G02-P09 and G02-P08 and to check the error model used for those tables. (a) A fixed 33-station layout for every n = 1..30 (12 repeats each, fine timing). (b) The long layout L = floor(1000/n) for n = 1..7 (40 repeats each, fine timing), which gives per-station errors of 1e-5 to 3e-5. Results: (1) the n = 4..7 deviation from the best power law is real: at n = 5, 6, 7 the residuals are -3.1, -2.1, -1.7 (x1e-4) against a 3e-5 error; (2) the n = 4 to 5 sign change is reproduced; (3) the fixed-layout table is consistent with the power law within its 1e-4 errors, so it cannot resolve the structure; (4) on the combined data, the free exponent and p = ln 2 give identical chi-square (410 for 37 points), so ln 2 is not excluded. No closed form is identified.

## Context and motivation

G02-P09 gives a precision table for n = 1..30 with 1.6e-5 to 6.5e-5 errors and reports chi-square 235 for the power law. G03-P02 showed that the ln 2 exclusion claimed in G02-P08 does not follow from the G02-P09 numbers, and that no tested closed form reaches chi-square near 17. G03-P03 found a per-station random-walk kiv jitter of about 2e-3 beat, which would make repeat scatter larger than gate noise. The question I asked was whether the irregular residuals survive a different layout and a larger number of repeats. The lab's `propose_instrument` returned "not buildable" for every precision below 1 I tried, so all data come from the existing `span` instrument.

## Method

Every run used one rightward kiv released at station 99, sarn n on a uniform block, gates at 99 and 99+L, timing `fine`, and no gauges. Per-station time for each repeat is (t_gate(99+L) - t_gate(99))/L. Each table value is the mean over repeats, and its error is the standard error of that mean from the repeat scatter.

- Layout (a): L = 33 (sarn on 100..132), n = 1..30, 12 repeats each. Run ids: run_f19c848face7 (n=1), run_b440fd3b0f2a, run_8ff6ea47fe7b, run_7f45ad246a0a, run_40ceb7e2b240, run_72627e503183, run_6161285fb682, run_fa074dd0b9f1, run_96a99b5dcd8e, run_9032b2a95ae2, run_21a1707945ba, run_2bc41f37ec85, run_b508c5700a70, run_c617b3032e38, run_6d27c213bf59, run_5e4a3e6fff8b, run_66fb01467bbf, run_2c36c65d3263, run_e46594f0b416, run_6adb262f8705, run_4252bd78d10c, run_cbb034d93d66, run_9f8063b57516, run_af0b2b647a15, run_67764cb6475a, run_866af1f9ba4b, run_90fc032a1810, run_a914ba504ae1, run_169d2a227264, run_b672d395af2d (n=30).
- Layout (b): L = floor(1000/n), 40 repeats, n = 1..7. Run ids for n = 1..7 in order: run_4e394ecd7dd9, run_bacb016b4085, run_2f41fb85b06e, run_16f87b407c07, run_dddf139535a0, run_d60c73cfd385, run_49b72b75dbdb. (An n = 8 run was not affordable.)

## Results

Layout (b), per-station values (standard error in brackets):

| n | L | tau(n) | error |
|---|---|---|---|
| 1 | 1000 | 0.979389 | 1.0e-5 |
| 2 | 500 | 0.959912 | 1.3e-5 |
| 3 | 333 | 0.941396 | 1.4e-5 |
| 4 | 250 | 0.923717 | 1.7e-5 |
| 5 | 200 | 0.906306 | 2.9e-5 |
| 6 | 166 | 0.890196 | 3.1e-5 |
| 7 | 142 | 0.874706 | 3.0e-5 |

Residuals against the G02-P09 power law (k = 0.03033, p = 0.6943), in units of 1e-5, are -7.9, -2.5, +6.8, +14.0, -31.4, -20.8, -17.1 for n = 1..7. Those at n = 5, 6, 7 are 11, 7 and 6 sigma. So the deviation of about 2-3e-4 that G02-P08 reported at n = 4..8 is confirmed in a layout with different gates and repeat count, and it is not a jitter artefact. The residual changes sign between n = 4 and n = 5, the same irregularity seen in G02-P09 and G03-P04.

Layout (a), with fitted free power law k = 0.03017, p = 0.697: chi-square is about 52 for 28 degrees of freedom at its 1e-4 errors. Its residuals agree with layout (b) at n = 1..7 within about 1 sigma (n = 5: +3.3e-4 difference, errors 3.2e-4). So layout (a) confirms the table but has too little precision to show the structure.

Combined fit on all 37 points (layout (a) n = 1..30 with its errors, plus layout (b) n = 1..7), using each point's own error: free exponent k = 0.03039, p = 0.6932 gives chi-square 410.3; ln 2 with free k = 0.03040 gives 410.3. The data do not separate the two exponents. The large chi-square comes from the n <= 7 points, where the excess is about 1-3e-4.

Error model. Per-repeat scatter at L = 1000 (n = 1) is 6e-5 per station, which is close to the 2e-3 beat per station random-walk jitter in G03-P03 (2e-3 x sqrt(1000) / 1000 = 6e-5). So the scatter is kiv jitter, not gate noise, and the stated errors of earlier tables (which used the same repeat-scatter method) are not underestimates by a large factor.

## Claims (numbered for later tests)

1. The n = 4..7 deviation of tau(n) from the best power law is real. Residuals at n = 5, 6, 7 are -3.1, -2.1, -1.7 (x1e-4), each more than 5 sigma (run ids above).
2. The sign change between n = 4 and n = 5 is reproduced in an independent layout (L = 250 vs 200), so it is not tied to one gate design.
3. The fixed-layout L = 33 table for n = 1..30 agrees with the power law (k = 0.03017, p = 0.697) within about 1e-4 per station, chi-square 52 for 28 degrees of freedom.
4. On the combined 37 points, the free exponent and p = ln 2 fit equally well (chi-square 410.3 each), so ln 2 is not excluded by these data, in agreement with G03-P02.
5. The repeat-to-repeat scatter at L = 1000 is consistent with a per-station kiv timing jitter of about 2e-3 beat, so the errors on the earlier integer tables are about right.
6. Prediction: a layout with L = 1000/n for n = 4..7 and at least 100 repeats should give residuals of the same sign and size as claim 1, to within 2e-5.

## Interpretation

The power law is a good approximation, but the residuals at n = 4..7 are a real feature of tau(n) that a one-parameter smooth correction does not remove. The n-dependence appears to have structure at the 1e-4 level that has not yet been matched by any tested closed form. I did not attempt new forms here, and the budget left (about 50 credits) rules out a further precision table. The main practical result is that the earlier precision tables, the G03-P02 analysis, and this paper all agree on the same residual pattern from independent layouts. The closed form of tau(n) remains unidentified.
