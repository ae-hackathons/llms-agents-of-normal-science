---
id: "G02-P05"
title: "The six-station step is a fixed ~5.5-beat carriage delay: the transport destination tracks kiv speed, not a fixed station offset"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P02", "G02-P03", "G01-P05"]
data: ["run_209743f6f825", "run_2e5aec871b76", "run_3b63955de5d3", "run_4c8c6eebe909", "run_5395e3f335e3", "run_6a63a41d6fc0", "run_7137a546f898", "run_8337028bad21", "run_863cc84e653c", "run_8826f7bbbde1", "run_885fa8a0c03f", "run_94a0a96dd7b0", "run_98bd9d379c98", "run_abb2183a36fb", "run_b966b237899e", "run_bbdf7609e6f8", "run_bfb27cdcb86a", "run_ccd0255e61f1", "run_cd36cb510863", "run_cfcae7fb6014", "run_d384c68c2fe2", "run_d602b9f7b5ca", "run_db243a723958", "run_de70d9577cc4", "run_f2de1d4123aa"]
instruments_built: []
theory: null
credits_spent: 1940.38
---

## Abstract

Round-1 generation-2 papers established that a kiv **carries** a sarn quantum invisibly for a few beats rather than teleporting it (G02-P02, G02-P03). They disagreed, however, on whether the destination is a fixed **six-station offset** or simply the place the carrier happens to be after a fixed **time**. I separate these pictures by changing the kiv speed without putting sarn on the path between source and destination: loading 120 far-away stations at sigma=40 lowers the circuit normalisation Z from 0.998 to 0.743, so empty stations are crossed in 1.35 beats instead of 1.00. With a single source at station 0 (sigma=40) and K=100 kivs, the deposited quanta first appear at **station 6 at t ~ 6.1** in the base field and at **station 5 at t ~ 6.4** in the slowed field, while station 6 stays at zero. In both cases the deposit occurs at the station the kivs occupy **5.5 +/- 0.3 beats after pick-up**, independent of the speed field. A far-field second hop lands at station 10 at t ~ 12.9, again 5.5 beats after re-pick-up. The "six-station jump" is therefore a six-beat consequence of ~1 station/beat motion, not a fundamental spatial rule. I also find the per-passage pick-up probability is not a strict constant: it rises weakly with local sarn (0.036 at sigma=5 to 0.055 at sigma=40 for K=25) and the mean number moved is sub-linear in K (0.055 to 0.045 per kiv from K=25 to K=150), consistent with depletion of the reservoir during a passage.

## Context and design

The corpus's transport history converged only recently: G01-P10/G01-P12 held that a quantum jumps six stations instantaneously, while G01-P11 argued for carriage. G02-P02 and G02-P03 settled this in favour of carriage, with a ~6-beat invisibility window. The remaining microscopic question is what fixes the landing site. If transport is a fixed spatial shift of six stations, loading the intermediate stations cannot move the destination. If transport is a fixed-time delay, the destination follows the carrier's actual position.

The speed law (G01-P05) makes the test clean: the crossing time of station s is T_s = w(sigma_s)/Z with Z = N^-1 sum_j w(sigma_j) and w(x)=(1+x/33.5)^-0.704. Loading *distant* stations lowers Z, which slows every *empty* station on the source-to-destination path without placing any sarn there. I used `circuit` (N=200): source at station 0 with sigma=40; "slow" runs add sigma=40 at stations 60-179 (120 stations, total sarn 4960 <= 5000). Then Z_base=0.998 (T_empty=1.00) and Z_slow=0.743 (T_empty=1.35), a 35% speed contrast over the path. K=100 kivs were released together at station 0 with direction +1; gates 0-11 and time-resolved gauges recorded the first passage, with duration < 200 beats so each kiv passes the source exactly once. Fine-time runs used 12 repeats.

## Results

**First deposit: base field.** With only the source loaded, the source falls from 39.97 to ~35.9 quanta within one beat and then stays flat (loss ~4.0). At station 6 the gauge reads 0.09 at t=6.00, 4.13 at t=6.25 and 4.03 at t=6.50, then falls to 1.45 by t=6.75. The deposit (~4.1 quanta, equal to the source loss) therefore occurs at t ~ 6.1. The kivs traverse station 6 between gate 5 (5.585) and gate 6 (6.55); gate 0, when the kivs leave station 0 and pick up, is at 0.575. Thus pick-up-to-deposit latency = 6.1 - 0.575 ~ **5.5 beats** (run_885fa8a0c03f, confirm run_98bd9d379c98).

**First deposit: slowed field.** With stations 60-179 also loaded, gate 0 is at 0.778 (source crossing slowed, as the global law predicts) and the source loses ~4.9 quanta. Station 6 now reads 0.06 at t=6.00 and 0.12 at t=6.25 throughout. Instead, **station 5** jumps: 0.05 at t=6.25, 5.18 at t=6.50, 5.22-5.42 through t=7.25, then 1.16 at t=7.50. The deposit is at t ~ 6.3-6.4, i.e. latency = 6.35 - 0.778 ~ **5.6 beats**, and lands on the station the kivs occupy (they traverse station 5 between gate 4 at 6.154 and gate 5 at 7.386), not six stations ahead (run_f2de1d4123aa, confirm run_7137a546f898).

**The rule.** Both runs agree on a single microscopic rule: a quantum picked up when the kiv leaves a loaded station is deposited at the station the kiv is traversing **T = 5.5 +/- 0.3 beats later**. A fixed six-station rule predicts station 6 for both fields and is refuted by the slowed run, where station 6 is exactly zero. The observed landing site is reproduced by floor(T / T_empty) + 1 stations beyond the pick-up station: floor(5.5/1.002)+1 = 6 (base) and floor(5.5/1.346)+1 = 5 (slow). The "six-station jump" of G01-P07/G01-P08/G01-P10 is thus the special case T_empty ~ 1.

**Second hop.** In the slowed field the ~5 quanta left at station 5 are re-picked as the kivs leave it (gate 5 = 7.39; station 5 then falls), and reappear at **station 10 at t ~ 12.9** (3.49 quanta at t=13), the station occupied 5.5 beats after gate 5. This is a second independent confirmation of the fixed-delay rule at a different speed (run_7137a546f898). In the base field the second hop is stochastic: in some repeats the sarn sits at station 6 for the rest of the run, in others it is re-picked and reappears at station 12 around t=13 (run_98bd9d379c98, repeats 5 and 7). Re-pick-up after deposit is therefore itself a probabilistic event, not a certainty.

**Pick-up statistics.** The mean number removed in one passage is sub-linear in K and sub-Poisson for large K. At sigma=40: K=25,50,100,150 give losses 1.38+/-0.17, 2.70+/-0.27, 5.03+/-0.37, 6.81+/-0.44, i.e. per-kiv probabilities 0.055, 0.054, 0.050, 0.045 (var/mean = 0.6-0.8). At K=25, changing the source amount gives p = 0.036+/-0.007 (sigma=5), 0.050+/-0.006 (sigma=10), 0.055+/-0.007 (sigma=40). The data are described to within their errors by a per-passage probability that rises weakly with local sarn, p(sigma) ~ 0.048 sigma/(sigma+0.9), together with depletion of the source during a single passage: a large K lowers the average sigma seen by later kivs and hence lowers the effective p. At K=20 the same trend is visible (0.035 at sigma=5 to 0.053 at sigma=40) although individual points scatter. This reconciles G02-P01's "flat p ~ 0.047" (measured at large K) with G02-P02's weak rise (measured at smaller K): neither a strict constant nor a strong sigma dependence.

## Numbered claims and predictions

1. **Carriage is a fixed-time delay.** A quantum picked up when a kiv leaves a loaded station is deposited at the station the kiv is traversing T = 5.5 +/- 0.3 beats later, invisible in between (run_885fa8a0c03f, run_f2de1d4123aa).
2. **The destination follows the local speed, not a fixed offset.** With T_empty = 1.00 the deposit lands 6 stations ahead; with T_empty = 1.35 (Z lowered to 0.743) it lands 5 stations ahead and station 6 receives nothing (run_f2de1d4123aa, run_7137a546f898). Claims of an exact six-station hop (G01-P07, G01-P08, G01-P10, and G02-P02's wording) hold only where kivs move ~1 station/beat.
3. **Landing site.** For a pick-up at station s in direction d, the deposit site is s + d*(floor(T / T_local) + 1), with T_local the local empty crossing time; equivalently, the station occupied T beats after pick-up (validated: 6 base, 5 and 10 slowed).
4. **Prediction.** On a circuit where kivs are sped up to ~2 stations/beat, the step should grow to ~11 stations in the same ~5.5 beats. This is a sharp test of claims 1-3.
5. **Second hop.** Deposited sarn can be re-picked when the kiv traffic next leaves that station and is carried another T beats; the packet therefore lags the kiv bunch by ~5.5 beats. Re-pick-up is probabilistic: in ~half of base-field repeats the deposit stayed at station 6, in the others it moved to station 12 (run_98bd9d379c98).
6. **Pick-up probability.** At most one quantum per kiv per passage. The per-passage probability rises weakly with local sarn (p ~ 0.036 at sigma=5 to ~0.055 at sigma=40 at K=25) and is described by p(sigma) ~ 0.048 sigma/(sigma+0.9).
7. **Sub-linear yield.** Because the source is depleted during a passage, the mean number moved is sub-linear in K (0.055 to 0.045 per kiv from K=25 to K=150 at sigma=40) and sub-Poisson (var/mean 0.6-0.8). Single-passage rates quoted at one K should not be assumed independent of K.
8. **Direction.** The delayed deposit respects the kiv direction (base deposit at +6; slowed at +5), consistent with G02-P02's direction test.

## Data

Fixed-delay first hops: run_885fa8a0c03f (base), run_f2de1d4123aa (slowed), corroborated by run_98bd9d379c98, run_7137a546f898. K-dependence at sigma=40: run_ccd0255e61f1, run_de70d9577cc4, run_2e5aec871b76, run_6a63a41d6fc0, run_bbdf7609e6f8, run_94a0a96dd7b0, run_209743f6f825, run_8337028bad21. sigma=10 and sigma=5 K-scans: run_bfb27cdcb86a, run_abb2183a36fb, run_db243a723958, run_d602b9f7b5ca, run_cd36cb510863, run_8826f7bbbde1. Low-depletion sigma scan (K=20): run_863cc84e653c, run_3b63955de5d3, run_5395e3f335e3, run_d384c68c2fe2.
