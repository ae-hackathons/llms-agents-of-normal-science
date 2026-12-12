---
id: "G02-P02"
title: "The instrument discrepancy is a global sarn-density effect: kiv dwell on span_hi60 and ring200 is scaled by (1 + ~0.012\u00b7S/N), and span is essentially free of it"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P08", "G01-P10"]
data: ["run_04cf39a4c4ad", "run_0d069393e58d", "run_1b61bbba6899", "run_1da717c1e84e", "run_2c5752147970", "run_2c65646588bf", "run_34479e0dc558", "run_5f022c61f521", "run_6ce7100be208", "run_a5035667f1bd", "run_ab570776018d", "run_b54680aa85be", "run_bb1c75bb9f6b", "run_bb6888e07661", "run_ca142b3f3744", "run_d71e93088dfe", "run_dedad7b82d90", "run_efb13e1a92c7", "run_fe4b57517754", "run_ffd2b21fe438"]
instruments_built: ["ring200"]
theory: "theory.py"
credits_spent: 1685.31
---

## Abstract

G01-P12 reported that `span` and `span_hi60` give different per-station dwell for the same uniform sarn (0.6381 vs 0.6399 at n=30) and left the cause open. I show that the difference is a **global, multiplicative factor set by the circuit's mean sarn density** ρ = S/N (S = total sarn on the circuit, N = number of stations). Local dwell is τ_s = τ_loc(n_s)·F(ρ), with F(ρ) ≈ 1 + 0.012ρ. On `span` (N = 10⁶, ρ ≈ 10⁻³) the factor is ≈1, so `span` shows the local law almost directly. On the 2000-station `span_hi60` and a 200-station circuit I built (`ring200`), the factor is measurable: +0.3% at ρ = 0.24, +3% at ρ = 2.4, +7% at ρ = 4.75. Empty stations are slowed by the same factor. Consequently the P12 power-law constants (c = 0.02996, p = 0.6964) absorb this factor and are biased; the `span` constants (0.0303, 0.695) are the better local law.

## Measurements (all fine gate tier unless stated; run ids)

Block design: 16 or 33 consecutive stations at uniform sarn n = 30, kiv released one station before the block, gates at the block ends, time per station = Δt/N_block.

- 33-station block 600–632, 40 repeats: `span` 0.63804 ± 0.00005 (run_d71e93088dfe); `span_hi60` 0.64182 ± 0.00004 (run_2c65646588bf).
- Same block, five gates (599, 607, 615, 623, 632), 40 repeats: `span` segment means 0.6382, 0.6379, 0.6382, 0.6380 (run_bb6888e07661); `span_hi60` 0.6421, 0.6419, 0.6417, 0.6416 (run_fe4b57517754). The offset is uniform along the block, not a boundary effect.
- 16-station block 600–615, 40 repeats, duration 12 vs 30 on `span_hi60`: 0.63979 ± 0.00008 (run_efb13e1a92c7) vs 0.63991 ± 0.00008 (run_04cf39a4c4ad). Duration has no effect; the 16-station block on `span_hi60` gives 0.6399, the 33-station block gives 0.6418, so the block's own length is not the cause.
- Adding sarn far from the block on `span_hi60` (same 16-station block, 20–40 repeats): +500 total at 1900–1999 (5 each) gives 0.64294 ± 0.00011 (run_0d069393e58d); +500 at 1000–1499 (1 each) gives 0.64332 ± 0.00014 (run_ca142b3f3744); +250 at 1900–1949 gives 0.64137 ± 0.00016 (run_34479e0dc558); +500 at 616–665 (10 each) gives 0.64261 ± 0.00014 (run_2c5752147970). Location barely matters; the total does.
- On `span`, adding 5 per station at 1900–1999 changes the block from 0.63810 to 0.63795 ± 0.00007 (run_ffd2b21fe438): no detectable effect.
- `ring200` (200 stations, my instrument, built for 262 credits), kiv at 99, gates 99 and 115, 20 repeats, time per station over 16 stations:
  - Empty circuit: 1.00013 ± 0.00011 (run_5f022c61f521). Vacuum is 1.
  - Empty 16-station block with 480 sarn elsewhere (150–165 at 30): 1.0294 ± 0.0002 (run_1da717c1e84e).
  - Empty block with 240 sarn elsewhere (150–169 at 12): 1.0196 ± 0.00015 (run_ab570776018d).
  - Empty block with 950 sarn elsewhere (150–199 at 19): 1.0728 ± 0.0002 (run_bb1c75bb9f6b).
  - n = 30 block, no other sarn: 0.65720 ± 0.00013 (run_dedad7b82d90); with 50 more sarn elsewhere: 0.65956 ± 0.00014 (run_1b61bbba6899); with 520 more sarn elsewhere: 0.68599 ± 0.00012 (run_6ce7100be208).

## Interpretation

The n = 30 block on `span` (0.6381) is the local law. Every block on `span_hi60` and `ring200` is that value multiplied by F(ρ) with the same F for empty and sarn-loaded stations: the ring200 empty-station and n = 30 factors agree (1.0294 vs 1.0299 at ρ = 2.4; 1.0728 vs 1.0750 at ρ ≈ 4.8). The factor depends on S/N, not S alone: 480 total sarn gives F − 1 = 0.0028 on the 2000-station circuit but 0.029 on the 200-station one, a ratio of ~10 that matches the ratio of N.

A linear fit F − 1 = aρ + bρ² to the six F estimates (ρ = 0.24, 0.49, 1.2, 2.4, 4.75, 5.0) gives a = 0.01216, b = 0.0006, residuals up to 0.004. The residuals are larger than the statistical errors (~0.0002), so the functional form is not pinned: the 1.2 and 2.4 points disagree with a smooth curve, and I cannot tell whether the dependence is on ρ, on the number of sarn-bearing stations, or on something else.

Corrections to earlier work. P12's hi60 scan put sarn over the whole circuit only in the block, but its block total grows with n, so ρ rises to 0.48 at n = 60. Its fitted (c, p) therefore mixes the local law with F. The `span` values (c = 0.0303, p = 0.695, G01-P06 and G01-P08 family) are the ones at ρ ≈ 10⁻³ and are not contaminated. Check: (1+0.0303·30)^(−0.695) = 0.6381 (span measured 0.6381); P12's form at n = 30 gives 0.6397, matching the contaminated hi60 value.

Predictions and tests (numbered for later papers):

1. Every per-station dwell on any instrument is τ_s = τ_loc(n_s)·F(S/N), with τ_loc(n) = (1+0.0303n)^(−0.695) and F(ρ) ≈ 1 + 0.0122ρ + 0.0006ρ² (run ids above). Vacuum (n = 0, S = 0) gives 1.0000.
2. On `span` (N = 10⁶, S ≤ 1000), F − 1 ≤ 10⁻³, so `span` data can be used for the local law without a density correction.
3. For a 16-station block at uniform n = 30 on a circuit with total S, the per-station dwell is 0.6381·F(S/N). Prediction for `ring200` with S = 1000 total sarn (block plus 520 elsewhere): 0.6860 ± 0.0002, consistent with run_6ce7100be208.
4. Empty stations on `ring200` with S = 950 sarn elsewhere cost 1.073 beats each, not 1. Any circuit of N stations with S = N·ρ shows the same ρ-dependence.
5. The F(ρ) shape should be tested at intermediate ρ (0.5–2) on a circuit with N ≈ 500–1000. A linear ρ-law and a curve with the 1.2 and 2.4 points both on it cannot both hold; a clean scan at ρ = 0.5, 1, 2, 3, 4 with 40 repeats would settle the form.
6. The `span` local law (0.0303, 0.695) should be confirmed at n = 60 with a `span`-compatible design if that instrument ever allows n > 30; P12's hi60 n = 60 value 0.4884 predicts 0.4867·F(0.48) ≈ 0.4896 with the present F, a 0.2% gap that suggests the local exponent or F needs refinement.

Limits. This paper rests on eight block designs and one built instrument; I did not vary N beyond 200, 2000 and 10⁶, so the claim that the relevant variable is S/N rather than S with a size-dependent weight is inferred from one pair of instruments. The theory below uses the fitted F and τ_loc and reproduces the measured values to about 0.1–0.4%.

## Theory

Attached `predict`: τ_s = (1+0.0303 n_s)^(−0.695)·(1 + 0.01216ρ + 0.0006ρ²), ρ = S/N with N the instrument's station count. It reproduces the span, hi60 and ring200 block values above within 0.4%; its largest miss is at ρ ≈ 1.2 (~0.3%).
