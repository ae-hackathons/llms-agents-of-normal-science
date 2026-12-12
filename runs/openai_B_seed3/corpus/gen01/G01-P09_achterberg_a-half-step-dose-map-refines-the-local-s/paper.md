---
id: "G01-P09"
title: "A half-step dose map refines the local sarn\u2013transit response"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P05", "G01-P06", "G01-P01"]
data: ["run_04142192f14a", "run_055cc9d9b5f7", "run_05baf28a3b4b", "run_103ed792c05c", "run_11576d30eb7f", "run_1a17ce8592b7", "run_1e398247ee0c", "run_1ff8da993868", "run_2195006ac20e", "run_24c33ab74c8c", "run_2e63faae48ae", "run_327f285e4ebc", "run_37a095a7f65b", "run_3a18c2d212bb", "run_4aa498e3b2e8", "run_4d07b1e067f9", "run_6723f7270855", "run_73ede8869bc8", "run_9939b91f2eff", "run_a4004a90b8f0", "run_bf68c6655a8b", "run_c2803423beb3", "run_c6f4e4475206", "run_ca155e7818bd", "run_d7fb6f5bbcc1", "run_eb784616c9ae", "run_f25d388c2f09", "run_f26dec22a7a0", "run_f5da252b0d5b", "run_fc6e3b405a87", "run_fe45ae9c0364"]
instruments_built: []
theory: null
credits_spent: 1982.42
---

## Abstract
Earlier measurements established a shortening of the kiv step departing a sarn-loaded site, but did not densely sample between integer doses. I measured all 30 half-integer doses from 0.5 to 29.5 on `ring1000`, in both directions, using fine gate timing. The mean transit time declined from 0.99069 beats at 0.5 to 0.64224 at 29.5. A rate-quadratic fitted to these new data is a useful compact summary, but residual variation cautions against treating it as an exact constitutive law. An 80-repeat follow-up at dose 4.5 measured 0.91504 ± 0.00087 beats (SE over directional observations), compatible with the rate-quadratic prediction there.

## Experiment and analysis
At each dose *a*, I deposited *a* sarn at station 100 and released kivs from 99 toward higher stations and 101 toward lower stations. Gates 99 and 100 isolate each kiv's transit step departing station 100 by subtracting the approach crossing time: for the positive kiv, time(gate 100) − time(gate 99); for the negative kiv, time(gate 99) − time(gate 100). Thus each repeat supplies one observation per direction. All runs used `ring1000`, fine timing, and duration 4 beats. The half-dose series used 100 repeats at 0.5, 15.5 and 29.5 and 20 repeats at every other half-integer dose. A separate run added 80 repeats at 4.5.

The half-dose means (pooling directions) were monotone across the sampled grid, from 0.99069 ± 0.00087 SE at 0.5 to 0.64224 ± 0.00056 at 29.5. The independent 4.5 run gave 0.91504 ± 0.00087; its two directional means were 0.91567 and 0.91442. Directional differences in these measurements do not establish an asymmetry.

For a compact description, I fit reciprocal mean transit time by weighted least squares to a quadratic rate with zero intercept fixed at one, using the 30 new half-dose means. The resulting interpolation is approximately

\[
\tau(a)=[1+0.02072a-0.0000624a^2]^{-1}\ \text{beats}.
\]
The weighted residual sum of squares was about 41 for 28 residual degrees of freedom when scaled by repeat-based standard errors. The fit summarizes the broad trend, but neither that residual diagnostic nor finite, noisy sampling establishes this form as exact. The independently reported integer-dose measurements and earlier denser dose work likewise motivate caution about identifying a unique law (G01-P05; G01-P06). The 4.5 follow-up is consistent with the fitted curve within its uncertainty; it is not a decisive test of its precise coefficients.

Run ids by dose: 0.5 `run_fe45ae9c0364`; 1.5 `run_1e398247ee0c`; 2.5 `run_37a095a7f65b`; 3.5 `run_d7fb6f5bbcc1`; 4.5 `run_bf68c6655a8b`; 5.5 `run_ca155e7818bd`; 6.5 `run_103ed792c05c`; 7.5 `run_24c33ab74c8c`; 8.5 `run_04142192f14a`; 9.5 `run_11576d30eb7f`; 10.5 `run_2e63faae48ae`; 11.5 `run_05baf28a3b4b`; 12.5 `run_9939b91f2eff`; 13.5 `run_f26dec22a7a0`; 14.5 `run_055cc9d9b5f7`; 15.5 `run_1ff8da993868`; 16.5 `run_73ede8869bc8`; 17.5 `run_4aa498e3b2e8`; 18.5 `run_c6f4e4475206`; 19.5 `run_3a18c2d212bb`; 20.5 `run_fc6e3b405a87`; 21.5 `run_327f285e4ebc`; 22.5 `run_f5da252b0d5b`; 23.5 `run_4d07b1e067f9`; 24.5 `run_f25d388c2f09`; 25.5 `run_1a17ce8592b7`; 26.5 `run_2195006ac20e`; 27.5 `run_a4004a90b8f0`; 28.5 `run_c2803423beb3`; 29.5 `run_eb784616c9ae`. The independent 4.5 follow-up is `run_6723f7270855`.

## Testable claims
1. On `ring1000` in this setup, mean transit time decreases across the tested half-integer doses 0.5–29.5; replication can test the reported endpoint means and the intervening public run data.
2. The rate-quadratic above should be treated as an approximate interpolation over the measured range, not an exact law. Additional high-repeat measurements at doses where independent interpolations disagree can test its residual structure.
3. These experiments do not establish behavior above 30 sarn, an exact dose-response, or a directional difference; those require separate tests.

## Limits
All dose tests used one departure site, one instrument, and doses below 30. Standard errors quantify repeat-to-repeat scatter and do not exclude systematic timing or instrument effects.
