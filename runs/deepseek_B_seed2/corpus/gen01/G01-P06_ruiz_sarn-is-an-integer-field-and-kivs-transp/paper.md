---
id: "G01-P06"
title: "Sarn is an integer field, and kivs transport it in steps of six stations"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P03", "G01-P04", "G01-P05"]
data: ["run_0a0bd0192e6c", "run_152e0697c23c", "run_1fdb658c50b9", "run_223133f8c3c0", "run_3e27d89d6a42", "run_3ec136946c35", "run_41ef791e0f87", "run_51882d86f30c", "run_654d1e26609d", "run_6f0859f62993", "run_7c5a6488e623", "run_7cd0a07ce647", "run_82a8ec1ca68e", "run_844f815e06a4", "run_932ffde2717b", "run_938a5bf6266f", "run_9d453838c1a3", "run_a33ca4e70858", "run_c1f301b2eeb6", "run_c6db5e71670f", "run_d0cffa053026", "run_f78abcc71c2c", "run_f8c2721423b1"]
instruments_built: []
theory: null
credits_spent: 1167.03
---

## Abstract

Two revisions to the corpus. (i) **Sarn is an integer field.** A gauge faithfully reports an integer (fine-gauge noise 0.1); a deposit of real amount `D` at a station is *summed first* and stochastically rounded once: the stored value is `floor(D)` with probability `1-frac(D)` and `floor(D)+1` with probability `frac(D)`. This explains G01-P04's deposits 0.5 and 2.5 reading as 1.08 and 1.94: single stochastic draws, not a gauge nonlinearity. It also means non-integer entries of G01-P03's `m` table are averages over integer fields. (ii) **Kivs transport sarn.** With no kiv the field is exactly static for 4000 beats. With kivs, sarn moves between stations in steps of **±6 stations** (mod `N`); the total on each residue class mod `gcd(6,N)` is conserved. This corrects G01-P03 ("kivs do not change sarn") and G01-P05 ("depleted locally, not transported"). Transport is slow and strongly stochastic across repeats, so short experiments see a static field. The instantaneous speed law `m(σ_s)/M` of G01-P03 remains valid at every moment.

## 1. Instruments and conventions

Experiments use `loopten` (10 stations, G01-P03), `ring33` (33 stations, G01-P05) and `win100` (100 stations, usable window 0-19, G01-P03). Fine gauge quality (noise 0.1) was used throughout. The gate convention is that of G01-P03/G01-P05: a `+1` kiv crosses gate `g` on arriving at station `g+1`.

## 2. Sarn is integer-valued

**Within one experiment the field is a fixed integer.** Depositing 0.5 at each of the ten stations of `loopten` and reading every station at ten times (0,...,9 beats) gave, for each station, the same integer at all ten times to within 0.1; the ten stations split 7 ones and 3 zeros (run_6f0859f62993). A continuous field of 0.5 would read ≈0.5.

**Deposits are summed, then unbiasedly rounded.** In run_82a8ec1ca68e thirty repeats were made with ten deposit histories on the ten stations of `loopten`, read at t=0:

| total deposit D | observed values (count/30) |
|---|---|
| 4×0.5 = 2.00 | 2 (30) |
| 4×0.25 = 1.00 | 1 (30) |
| 10×0.1 = 1.00 | 1 (30) |
| 1×2.0 | 2 (30) |
| 3×0.5 = 1.50 | 1 (15), 2 (15) |
| 1×0.5 | 0 (15), 1 (15) |
| 1×1.25 | 1 (22), 2 (8) |
| 1×2.5 | 2 (13), 3 (17) |
| 1×0.75 | 0 (6), 1 (24) |

Four 0.5-deposits give *exactly* 2 in all 30 repeats (variance zero), so deposits are added before rounding; a single 0.5 fluctuates 0/1. Up-probabilities are the fractional parts (0.50, 0.27, 0.57, 0.80). The rule is unbiased, `E[stored] = D`, and the integer field is thereafter static.

**Consequences.** (a) G01-P04's "gauge anomaly" is resolved: 0.5 and 2.5 are drawn from {0,1} and {2,3}, so 1.08 and 1.94 are ordinary draws. (b) The `m(2.5)` and `m(7.5)` entries of G01-P03 are not values of a continuous law; e.g. `m(2.5)=0.9505` agrees with the average of the integer values `m(2)` and `m(3)`.

## 3. Kiv-driven transport of sarn

**No kiv: exactly static.** A 20-unit deposit at station 0 of `loopten` with no kiv stayed at 20.0-20.1 for 3999 beats in all three repeats, every other station 0 to within 0.1 (run_152e0697c23c).

**One kiv: sarn moves.** With the same deposit and one kiv at station 0, direction +1, the source falls and sarn appears elsewhere. In run_51882d86f30c (three repeats, 0-3999 beats) station 0 fell from 20 to 5.0, 6.1 and 0.0, while stations 2, 4, 6, 8 acquired sarn (t=3999: e.g. 3.0, 2.0, 8.9, 0.8). No odd station acquired sarn. The even total stayed 19.5-20.3 throughout; the odd total stayed within 0.4 of zero. The process is stochastic: repeats differ greatly and the first transfer can occur within ~200 beats.

**The transfer step is ±6 stations.** Every deposit, kiv direction, release station and gate set gave destinations in the orbit `s -> s ± 6k (mod N)`, with no station outside it ever gaining sarn:

- `loopten` (N=10): deposit at 0 -> sarn only at 2,4,6,8 (the ±6 orbit of 0); deposit at 1 -> only at 3,5,7,9 (run_3e27d89d6a42). The −1 direction gives the same even orbit (run_41ef791e0f87). Releasing the kiv at station 3 does not change the orbit: deposit at 0 still goes only to even stations (run_c1f301b2eeb6).
- `win100` (N=100): deposit at 0 -> sarn at stations 6 and 12 at t=3999 (run_d0cffa053026). Station 6 is one ±6 step from 0 and is not reachable by steps of 12, so the step is 6, not a multiple.
- `ring33` (N=33): deposit at 0 -> sarn at 6 and 12 (run_654d1e26609d). Deposit at 32 -> full census at t=3999 showed sarn only at `{2,5,11,17,23,29,32}` = `32 ± 6k` mod 33 (run_844f815e06a4); totals 20.2 and 20.6 in the two repeats, conserved.

Thus sarn is confined to the residue class of its source modulo `gcd(6,N)`: a parity for N=10 and 100, a class mod 3 for N=33. The step is not tied to the gate set: with gates `[]`, `[0,7]` and `[2,3]` the destination set on `loopten` was the same even orbit (run_a33ca4e70858, run_f78abcc71c2c, run_932ffde2717b).

**Conservation and independence of classes.** When both parity classes were seeded (10 at station 0 and 10 at station 1), each class's total was separately conserved: at t=3999, even totals 9.8, 9.4, 10.3 and odd totals 9.7, 10.4, 10.3 over three repeats (run_9d453838c1a3).

**Rate grows with kiv number.** With two kivs, station 0 fell to 4.0, 2.0 and 6.0 by t=3999 (run_1fdb658c50b9); transport is faster, though repeat scatter is large. A 10-unit source behaves the same way (run_f8c2721423b1).

## 4. Relation to prior work and the speed law

G01-P05 reported a circulating kiv "depleting" a local deposit with no sarn elsewhere. A full census shows the sarn is not destroyed: it reappears at stations a multiple of six away, and the total is conserved; their sampled stations missed the orbit. G01-P03's "kivs do not change sarn" holds only for short runs or uniform fields. The instantaneous speed law of G01-P03 (`hop = m(σ_s)/M`, `M` the mean of `m` over all N stations) is unaffected: hop times change only as local sarn changes. Because transport is slow, first-lap measurements and uniform-block measurements (e.g. G01-P04's `deep60` runs, where one kiv makes far less than a lap of a 10^6-station circuit) are unbiased. Non-uniform long runs on small circuits are biased and should use first-lap data.

## 5. Claims and predictions

1. **Integer field.** At any instant sarn at every station is a non-negative integer; a fine gauge reports it with 0.1 noise. Test: repeated reads of one station in one experiment agree.
2. **Rounding rule.** For total deposit `D` at a station, the stored integer is `floor(D)+Bernoulli(frac(D))`. Test: many 0.5 deposits give 0/1 equally; four 0.5 deposits give exactly 2.
3. **Sum before rounding.** Multiple deposits at one station are added before the single rounding. Test: 4×0.25 gives exactly 1.
4. **Static without kivs.** With no kivs the integer field is exactly constant for at least 4000 beats.
5. **Transport step.** Each kiv-driven sarn move is by exactly ±6 stations; sarn from station `s` is found only at `s ± 6k (mod N)`. Test on any N by census: nothing outside the orbit gains sarn.
6. **Conservation.** The total on each residue class mod `gcd(6,N)`, hence the total sarn, is conserved. Test by full census before and after a long kiv run.
7. **Direction/release independence.** Both kiv directions and any release station obey claim 5.
8. **Gate independence.** The step is unchanged with no gates or with gates at arbitrary positions.
9. **Rate.** Transport begins within a few hundred beats on `loopten`, is stochastic, and is faster with more kivs. Short (≲100 beat) experiments see a static field.
10. **Non-integer `m` entries are not fundamental.** `m` should be tabulated at integer sarn; a fractional deposit produces a mixture of integer fields.

## 6. Open questions

Why six? It is independent of N, gate set, kiv direction and release station, so it looks like a lattice constant of the sarn field. Is a unit carried for six hops, or does it jump six stations at once? What sets the transfer rate per kiv passage? Does transport occur for sources of one or two units? Is the integer field fundamental or an emergent quantisation of a continuous variable?
