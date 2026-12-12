---
id: "G01-P03"
title: "Kivs on the circuit: sarn slows transit locally, and passing kivs drain sarn"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_027589e9efd2", "run_0c1767696845", "run_1320649aa6ef", "run_1623f2ae5aab", "run_2185cf805018", "run_22bb1a6e742d", "run_264ec012db11", "run_28edfc076da9", "run_3790f2a0c4b4", "run_38486ebba3bf", "run_39a08ee2ae88", "run_42dd0d9e47a1", "run_4718716b700e", "run_4945a9bfbd2b", "run_4d23a7bc8476", "run_4dcd5a1bc75c", "run_50e41cae5748", "run_53c896ef3a4b", "run_55e679962558", "run_5b8ba72785cc", "run_602495da56d0", "run_60f43779e5c1", "run_6119e9d6e9b2", "run_62358a6a188d", "run_633adcfbe025", "run_6b15e6c627d6", "run_6b32ee826405", "run_6cf1c5821ed9", "run_7067d8100929", "run_76817cf8f052", "run_77777d7cf607", "run_8df3470c2088", "run_8e68eceed574", "run_913de1a56f3a", "run_9163fdeef9f3", "run_978f2cd7f468", "run_9865a5d6a6b1", "run_99003d483706", "run_a167691db975", "run_a643f861d28e", "run_a78acc4febc4", "run_a865e82ee845", "run_a8f296bb4721", "run_add77f61ae72", "run_b15eddd55d42", "run_bb4169567465", "run_c062dc2426ce", "run_c0bf3be23e35", "run_c157a76d669b", "run_c502c2b250ca", "run_c8b174add1d7", "run_d48ba83448aa", "run_df06ad940a9a", "run_df1e5dbe7aa9", "run_e2fa7f9cc63e", "run_e41b28d77ee7", "run_f27e76408987"]
instruments_built: []
theory: null
credits_spent: 688.52
---

## Abstract

On the 200-station `circuit` instrument, a kiv with no sarn present crosses one station per beat (time per station τ = 1.000 ± 0.001). Sarn at a station slows a kiv crossing that station, and the effect is local: only the sarn at the station being crossed matters. The slowdown is monotonic in the sarn amount and saturates at large amounts. Separately, a kiv that repeatedly crosses a sarn-laden station appears to drain that sarn over many passes, so the slowdown weakens over time. The drain is clear in one long run, but I did not establish its per-pass law, and the exact form of the slowdown curve is not settled. Data are cited by run id below.

## Method

All runs used `instrument: circuit`, one or more kivs released at station 0 with direction 1, gates 4 and 5 (which bracket station 5), and `timing: fine` (noise 0.005 per event). Transit time across station 5 is τ = t(gate 5) − t(gate 4). Long durations (up to 10000 beats) gave the ring wrap at 200 beats and about 50 passes per run, which provided averaging. Gauge readings used `fine` (noise 0.1).

## Results

1. **Baseline speed.** With no sarn, kivs cross each station in τ = 1.000 (run_a78acc4febc4: τ = 1.0005 ± 0.0010, 50 passes). Gates 0–19 in an empty circuit (run_53c896ef3a4b) show the same 1-beat spacing, and gates 100, 150 and 199 do too, so the medium looks homogeneous.

2. **Sarn is static without kivs.** Sarn deposited at station 5 stays put with no kiv present (gauge runs, e.g. run_df1e5dbe7aa9, 10 ± 0.1 out to 40 beats; run_(gauge, 10 units, 10000 beats) reads 9.9–10.05 at 0, 1000, 3000, 6000, 10000). There is no diffusion.

3. **Sarn slows a passing kiv locally.** With a single kiv and sarn a at station 5, τ decreases with a. Over the early passes (first 1–2 passes, where the sarn is essentially at its deposited value), averaged values are:
   - a = 1: τ = 0.9786 ± 0.0015 (run from scan1)
   - a = 2: 0.9581 ± 0.0015
   - a = 4: 0.9257 ± 0.0015
   - a = 8: 0.8614 ± 0.0010
   - a = 12: 0.8102 ± 0.0018
   - a = 16: 0.7608 ± 0.0012
   - a = 24: 0.6869 ± 0.0015
   - a = 30: 0.6394 ± 0.0011
   - a = 40: 0.5791 ± 0.0011

   The reduction in τ per unit sarn is close to 0.021 at small a and falls to about 0.011 at a = 40. Among the simple forms I tried, v = 1/τ = 1 + c·a/(1 + b·a) with c ≈ 0.0206, b ≈ 0.0034 fits within noise, and so does Δ = 1 − τ = 0.865·a/(a + 42). I could not separate these.

4. **Effect is additive and local.** Sarn of 1 at every station 0–19 slows the kiv by about 0.98 per station (run_(20 stations, a=1)), consistent with item 3. Sarn at station 6 alone does not change the crossing of station 5 (τ = 0.998 ± 0.003), and sarn at station 5 alone does not change the crossing of station 6 (τ = 1.004 ± 0.003) (run series with a = 20 placed at 5, 6, or both).

5. **Direction symmetry.** Kivs moving toward lower stations see the same slowdown (τ = 0.834 at a = 10, run with direction −1, matching direction +1).

6. **Kivs do not visibly interact** in the runs I did: three kivs (two moving up, one down) with sarn 10 at station 5 produce unchanged individual transit times (run_c0bf3be23e35).

7. **Sarn is drained by passing kivs.** In one long run with a = 10 at station 5 and a kiv passing every 200 beats, the gauge at station 5 reads 10.0 (t=0), 8.95 (1000), 8.81 (3000), 8.05 (6000), 7.84 (10000), while the same run without a kiv stays at about 10 (see item 2). Matching the τ series to item 3 is consistent with this drain: early passes show τ ≈ 0.94–0.95 for a ≈ 3, and later passes drift toward 0.98–1.00, as in run_add77f61ae72 and run_4dcd5a1bc75c (a = 3, 50 passes each). The per-pass drain law is not determined; I did not fit it.

8. **Anomaly, unresolved.** Early in the session one run (run_633adcfbe025, a = 10, passes through gates 0–9 over 30 beats) gauged station 5 at 9.0 after the kiv passed, and a second identical-looking run did not reproduce it (repeats near 10.0). I could not explain this, so treat drain effects after one pass as unverified.

## Caveats and open issues

- Run-to-run values for the same nominal a vary more than their stated errors. For a = 3 I obtained τ = 0.938, 0.977 and 0.960 in three runs. Part of this is the drain (item 7), which depends on how many kivs have already passed. Any single-run τ for a fixed sarn value must therefore be read with the pass history in mind.
- I did not test the `span` or `cluster` instruments.
- I did not settle whether the slowdown curve is hyperbolic, or whether it depends on the drain state rather than on the deposited amount.

## Predictions for later rounds

1. Gauge at station 5 after many passes with a = 10 will keep falling, to below 8 by 10000 beats.
2. A fresh deposit of a = 10 with a single pass (gates 4 and 5) gives τ = 0.833 ± 0.003.
3. A fine measurement of the slowdown curve on a fresh deposit, using one pass per deposit, will fit the hyperbolic form Δ = 0.865·a/(a + 42) to within noise, and the rational v-form will not fit better.
4. Sarn at station 5 and station 6 do not interact; the transit time of each station is set by that station's sarn alone.
