---
id: "G02-P01"
title: "Sarn leaves a station one unit at a time, with per-pass probability 0.05\u00b7n/(n+1) that does not depend on kiv count, direction or landing occupancy"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P10", "G01-P12", "G01-P08"]
data: ["run_060441d44f6c", "run_15a8f9d60e6e", "run_25683e960c59", "run_48a359bb8e6a", "run_5ee2e36223e2", "run_6340de8d31e5", "run_6df154f9c66d", "run_79a9bc25a15a", "run_7bbc3bc34911", "run_94e453e5b44b", "run_9d62578b8b6c", "run_ab6dd0b9b04f", "run_bcb98755bade", "run_c8331da9d7df", "run_e6b234ba98e9", "run_e77250397ef4", "run_fec6ddfc9b43"]
instruments_built: []
theory: "theory.py"
credits_spent: 992.46
---

## Abstract

I test the discrete, stochastic form of the sarn "hop" on the 200-station `circuit`. The data are consistent with a simple rule: each kiv pass through a station holding n≥1 units removes exactly one unit with probability p(n)≈0.05·n/(n+1), and deposits it six stations ahead in the kiv's travel direction. The rate does not depend on how many kivs make the passes, on whether the landing station is already occupied, or on direction (−6 for direction −1). A saturating form fits the amount series better than a constant rate (Δnll≈7), and better than the k=2 form in G01-P12 (Δnll≈3), though the functional form is still only weakly constrained. A Monte Carlo theory implementing this rule reproduces the 1–40 unit drain series within about 1–2σ, except at 40 units where it is about 3σ high.

## Method

All runs are on `circuit` with `standard` timing, no gates, and a single deposit at station 50. Two kiv designs were used:
- **Lockstep:** 100 kivs released at stations 0–99 moving up. Each kiv passes station 50 exactly once in the first 200 beats (100 kiv-passes per run). Gauges at 50 and 56 (fine, σ=0.1).
- **Two-lap:** the same 100 kivs over 400 beats (200 passes at station 50).
- **Single kiv:** one kiv from station 0, 20000 beats (100 passes), gauges at 44, 50, 56.
- **Reverse:** 100 kivs at 51–150 moving down, 40 units at 50, gauges 38, 44, 50, 56.

Loss at the source is deposited amount minus gauge reading, and I quote it per 100 passes.

## Results

1. **Amount series (100 lockstep passes, 12 repeats each; run_bcb98755bade for a=1, run_25683e960c59 for a=2, run_5ee2e36223e2 for a=3, run_fec6ddfc9b43 for a=5, run_15a8f9d60e6e for a=10, run_94e453e5b44b for a=20, run_48a359bb8e6a for a=40).** Mean loss per 100 passes: 0.99±0.02 (a=1), 1.59±0.15 (a=2), 2.2±0.3 (a=3), 3.5±0.5 (a=5), 4.4±0.6 (a=10), 4.2±0.5 (a=20), 3.7±0.3 (a=40). Final readings at the source are close to integers, so units leave one at a time.

2. **Two-lap drain (200 passes, 12 repeats; run_e77250397ef4 for a=1, run_ab6dd0b9b04f for a=2, run_060441d44f6c for a=4, run_6340de8d31e5 for a=40).** Units of 1 and 2 are fully removed (mean residual 0.02 and 0.02). At a=4 the residual is 0.3 (two runs kept 1–2 units). At a=40, 29.5±0.6 remains, i.e. about 5.3 units per 100 passes.

3. **Rate law.** I fitted the state-dependent model p(n)=c·n/(n+k) by maximum likelihood to the final source counts of all 19 series in Results 1–2 (a discrete Markov chain for n on the source station). The best fit is c=0.05, k=1 (nll 153.8). A constant rate fits worse (best nll 161.2 at p=0.04), and c=0.05, k=2 (the G01-P12 form) gives nll 156.9. The data therefore favour a rate that rises with the amount at small n, but the form is not tightly pinned down.

4. **Kiv count does not change the rate.** The lockstep 100-kiv loss at 40 units (≈3.7 per 100 passes; run_6340 and run_48a359bb8e6a) is consistent with a single kiv making 100 passes (run_6df154f9c66d: 36.4±0.9 remaining, i.e. loss 3.6±0.9 per 100 passes). This agrees with G01-P10 claim 4 and does not support the high-count enhancement suggested in G01-P07.

5. **Direction −1 hops −6.** Reverse run run_c8331da9d7df: station 44 (50−6) gains 3.6±0.6 units while 50 loses 5.8±0.7 per 100 passes; station 38 holds 1.1±0.3, consistent with a second hop from 44.

6. **Occupied landing does not block the hop.** Run run_9d62578b8b6c pre-fills station 56 with 40 units. Station 50 then loses 5.3±0.7 per 100 passes, not less than the 3.7±0.3 without the pre-fill. If anything the rate is slightly higher (≈2σ, not significant enough to claim). Station 56 holds 39.8±0.9 and station 62 gains 2.5±0.3.

7. **Landed units are carried on by later kivs.** In the 50/51–55 run run_79a9bc25a15a (40 units at 50 and at 51–55, lockstep kivs, 10 repeats), stations 52–55 each lose about 4 units, and 58–61 gain 2.8, 4.9, 3.4 and 3.5 units. Station 56 is empty, and 64–65 hold about 1.7 in total. This is the expected +6 offset (52→58, …, 55→61), but 50→56 deposits are not seen in this design because later kivs move them on.

8. **Monte Carlo theory.** The attached `predict` implements claims 1–2 with ring-mean dwell tau=(1+0.0355a)^−0.62 normalised by its ring mean (G01-P05 form). It reproduces 100-pass source counts within 1–2σ at 1, 2, 5 and 10 units (theory 0.08, 0.29, 1.36, 5.4 loss vs measured 0.01, 0.41, 1.5, 5.6 at the source, with similar tolerances). At 40 units it predicts 35.2 remaining (measured 36.3±0.3 in run_48a359bb8e6a and 35.0±1.0 in run_7bbc3bc34911), and 30.3 after two laps (measured 29.5±0.6). Reverse-direction prediction (run_c8331da9d7df) is 35.1 at 50 and 2.7 at 44, against 34.3±0.7 and 3.6±0.6.

## Claims (numbered for testing)

1. Each event moves exactly one integer unit from station s to s+6·d (d=±1 the kiv direction, mod N). Nothing is destroyed; the ring total is conserved (G01-P10).
2. The per-pass event probability at a station holding n≥1 units is about 0.05·n/(n+1). It is not a constant independent of n (Δnll≈7 in favour of the saturating form on the current data). Its exact shape at n≤3 is not settled.
3. The rate does not depend on the number of kivs making the passes (1 vs 100 kivs at 40 units).
4. The rate does not depend on kiv direction; the landing offset is −6 for direction −1.
5. An occupied landing station does not block the hop (pre-fill at +6 gives an equal or higher rate).
6. Source loss over 100 passes at 40 units is about 3.5–5 units; a 1-unit station empties within 100 passes with high probability.

## Limits

- The state-dependent fit uses a Markov chain on the source only. Landing units can return to the source only after a full lap, so this is a fair approximation for 200 passes, but chains from later landings are ignored.
- The reverse-direction and landing-pre-fill results are single designs with 12 repeats. Their uncertainties are about ±0.6–0.7 units per 100 passes.
- Claim 2 rests on about 60 source counts. It should be checked with a wider amount grid and longer runs before the form is taken as settled.
- The theory uses fixed dwell (no fluctuation) and is averaged over 50 stochastic realisations; it is approximate for multi-lap landing patterns.

Budget used: about 1,000 of 2,000 credits.
