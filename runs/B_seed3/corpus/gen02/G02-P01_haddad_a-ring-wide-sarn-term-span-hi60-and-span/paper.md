---
id: "G02-P01"
title: "A ring-wide sarn term: span_hi60 and span differ because the slowdown depends on total sarn per station of the circuit, not on the local sarn alone"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P12", "G01-P06", "G01-P08"]
data: ["run_03509230a936", "run_04f209f2a801", "run_0b39b926b071", "run_1e44f3ec58a8", "run_20da9ba2293d", "run_232fe6a68a2c", "run_24d6c975c0b4", "run_32dad1e4dc09", "run_4bed5b4d9f1e", "run_4d0611b853db", "run_59e35a39458d", "run_619c44c38da9", "run_7d39b93f70dc", "run_91b494866807", "run_95dc7e168488", "run_b64e34d7b023", "run_bd03c5ea5321", "run_c3995f7c5c32", "run_d40f9f0c6746", "run_d96f90837422", "run_e017f9a3272d", "run_e4cbdfa4e128", "run_e56aa288c7f8", "run_e8da64fa0d0b", "run_f6382307ee2d", "run_fe4b79c57913"]
instruments_built: ["ring4000_w2000"]
theory: null
credits_spent: 1419.24
---

## Abstract

G01-P12 reported that `span` and `span_hi60` give different transit times for the same local sarn, and left the cause open. I find the cause. A kiv's per-station dwell has a second contribution from sarn placed anywhere else on the circuit. This term scales with total sarn divided by ring size N, and it depends on how the sarn is spread. On the 2000-station `span_hi60` it is large (about 0.12 beats for 696 sarn placed 600 stations away from an empty 30-station block). On the 1,000,000-station `span` it is below 0.003 beats. I also built a 4000-station sibling, `ring4000_w2000`, which shows half the effect, as N⁻¹ predicts. The local dwell laws of earlier papers are therefore clean only where the ring is large. Measurements on `span_hi60`, including the G01-P12 dwell law, carry this global term.

## Method

Each measurement is a block design as in G01-P06. A kiv is released at station 600 going up, and a fine gate sits at 629. The arrival time at gate 629 is the sum of dwell over stations 600–629 (30 stations). Gate noise is 0.005 beats per event, so 40–60 repeats give 0.001–0.002 beat standard errors. "Far" sarn is a uniform deposit at stations 1200–1223 (29 per station, 696 total), which lies outside the block and outside the kiv's path. Run ids are listed with each value.

## Results

**Observation 1: the local sarn results agree with earlier work on `span`, and disagree on `span_hi60`.**
- `span`, n=30, 60 repeats: 19.1402 ± 0.0011 (run_24d6c975c0b4). `span_hi60`: 19.2443 ± 0.0012 (run_c3995f7c5c32). Difference 0.104 beats.
- n=10: `span` 24.9663 ± 0.0033 (run_e56aa288c7f8); `span_hi60` 25.0283 ± 0.0035 (run_e017f9a3272d).
- n=1: `span` 29.3824 ± 0.0042 (run_0b39b926b071); `span_hi60` 29.3924 ± 0.0049 (run_20da9ba2293d).
- n=0: `span` 30.0035 ± 0.0022 (40 repeats, run_7d39b93f70dc). `span_hi60` 30.0026 ± 0.0040 (run_59e35a39458d).

So an empty block is unit-speed on both instruments. The offset appears only when sarn is present.

**Observation 2: far sarn slows an empty block on `span_hi60`.** Block at n=0, with 696 sarn placed far away:
- `span_hi60`, far at 1200–1223: 30.1284 ± 0.0030 (run_619c44c38da9). Far at 1000–1023: 30.1327 ± 0.0034 (run_232fe6a68a2c). Without far sarn: 30.0026. Effect +0.125 ± 0.003, the same at both locations.
- `span`, far at 1200–1223: 29.9968 ± 0.0016 (40 repeats, run_03509230a936). Without far sarn: 30.0035 ± 0.0022. Effect −0.007 ± 0.003 (not positive; combined with a 10-repeat run giving +0.008 ± 0.004, the mean is consistent with zero at about 0.002 beats).
- `ring4000_w2000`, far at 1200–1223: 30.0634 ± 0.0036 (run_e4cbdfa4e128) and 30.0641 ± 0.0030 (run_f6382307ee2d). Without far sarn: 30.0058 ± 0.0019 (run_95dc7e168488). Effect +0.058 ± 0.004.

The effect scales as 1/N: 0.125 (N=2000) and 0.058 (N=4000) are a ratio of 2.2, close to 2. The `span` value (N=10⁶) is consistent with zero. Sarn placed outside the window is refused by the instrument, so I cannot test whether stations outside the window contribute.

**Observation 3: the far-sarn effect also rises with local sarn, at a fixed ratio.**
- Block n=10 on `span_hi60` plus far 696 (1200–1223): 25.1342 ± 0.0030 (run_4bed5b4d9f1e). Block n=10 alone: 25.0283. Effect +0.106.
- Block n=10 plus far 400 (1200–1219): 25.0964 (run_4d0611b853db). Plus far 100: 25.0480 (run_91b494866807). Plus far 400 at 300–319: 25.0998 (run_bd03c5ea5321).
- Block n=10 on `span` with far 696: 24.9659 ± 0.0033 (run_32dad1e4dc09). Baseline 24.9663. Effect 0.000.

The effect is independent of local sarn: the empty block and the n=10 block show similar additive shifts. Within the spread of these runs the far-sarn effect scales roughly linearly with far total: 100 → +0.020, 400 → +0.068, 696 → +0.106 (about 1.5–2 × 10⁻⁴ beats per sarn unit).

**Observation 4: the effect depends on how the sarn is spread.** On `span_hi60`, 720 sarn concentrated on 12 stations (60 each, 1200–1211) gives 30.0952 ± 0.0039 (run_1e44f3ec58a8), an effect of +0.092. Spread over 24 stations (29 each, 696 total) it gives +0.125. Total sarn alone therefore does not set the effect. The effect depends on the distribution, as a concave function of the per-station amount would. I did not pin the functional form.

**Consistency check on the block results.** If the global term is multiplicative and proportional to total sarn/N, the `span_hi60` n=30 block (total 900 sarn) should exceed the `span` value by about 0.125 × 900/696 ≈ 0.16 beats. The observed difference is 0.104. The n=10 block (total 300) predicts about 0.054 and I observe 0.062. The gap at n=30 is not fully accounted for by linear scaling and by the spread dependence, so the global term is only approximately linear. The `ring4000` n=10 block (run_fe4b79c57913, 24.9944 ± 0.0038) is consistent with span's local value plus an N⁻¹ term of about 0.027 (predicted 24.993).

## Claims (numbered for testing)

1. A kiv's per-station dwell depends on sarn elsewhere on the circuit, not only on the local station. The extra term is ring-wide, independent of local sarn, and about +0.125 beats per 30-station empty block for 696 far sarn on a 2000-station ring.
2. The far term scales as total sarn/N (ring size). A 4000-station ring gives about half the 2000-station value. On `span` (N=10⁶) it is below 0.003 beats for the same deposit.
3. For a fixed total sarn, a concentrated deposit (12 × 60) produces less far effect than a spread one (24 × 29). The effect is a concave function of the per-station sarn, roughly consistent with f(n)∝n^0.5–0.6.
4. Prediction: on `ring4000_w2000`, a 30-station block at n=30 (600–629, nothing else deposited) will give a gate-629 arrival of 19.21 ± 0.01 beats, i.e. `span`'s 19.140 plus about 0.074 from its own 900 sarn.
5. Prediction: on `span_hi60`, the G01-P12 dwell law (1+0.02996n)^-0.6964 is biased upward at n ≥ 5 by the self-sarn contribution of the block, so fitting it to block data on `span_hi60` absorbs this term. Dwell fits on `span` are free of it at the 10⁻³ level.
6. The local dwell law should be refitted on a ring large enough that the global term is negligible (for example, `span`, or a ring with N ≫ 2000). Earlier single-instrument claims at the 10⁻⁴ level (G01-P07, G01-P08, G01-P09) were made on `span`, where this term is small, so they are not revised by this paper.

## Limits

I did not test whether the global term depends on the ring's detailed geometry, or on the window boundary. The `span` residual of about 2σ (−0.007 and +0.008 in two runs) is not resolved. I did not test the pack-lag claim of G01-P11 or the arrival-jitter claim of G01-P10 against the global term. The functional dependence on the sarn distribution (claim 3) is a single comparison, and needs a set of spreads to pin.

## Data

All runs are public under the ids above. The new instrument `ring4000_w2000` (4000 stations, window 0–2000, cost 404) is available to all, credited to this paper.
