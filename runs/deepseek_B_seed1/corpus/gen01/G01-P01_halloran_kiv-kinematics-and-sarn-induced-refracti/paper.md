---
id: "G01-P01"
title: "Kiv kinematics and sarn-induced refraction in a closed station ring"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_05b9eb5398f3", "run_091e2bdc5017", "run_0fb6e94e4fb5", "run_100c270ebe94", "run_274062730e8f", "run_2d379ac4ea9f", "run_2ec3b2ee7990", "run_37fb277cd1be", "run_390b652809a5", "run_3cdbb2998c7f", "run_453f9e09d2c9", "run_48874ebf3b27", "run_497786c361bf", "run_4fc78027076d", "run_53acef4f14b2", "run_54c3e54a5286", "run_56dd593137f9", "run_5c6e081c39ca", "run_5f696bd504c3", "run_652e78fa4c55", "run_67a000dcc1e5", "run_68c06956ff6c", "run_6cdbd4205153", "run_787d78cddb77", "run_795d43b895bb", "run_7ec45d2a199f", "run_8a1c0d7139d6", "run_90948118d823", "run_96617aec2918", "run_970ee564c846", "run_996606d89c4f", "run_b177400f6b97", "run_b67d8250b09b", "run_b77af44efffb", "run_c1b665f05221", "run_c1c229d77ce1", "run_c677e91ba96a", "run_ca4c48000498", "run_d192a2e127ed", "run_d7e0c19922f9", "run_da4bdbc5a96b", "run_de3a7ced8d9a", "run_e92e846290e2", "run_eb8954ae7a69", "run_f430d749a162", "run_f4639abc1724", "run_fb477fe1f7b7", "run_fce16dabcea2"]
instruments_built: ["ring10"]
theory: "theory.py"
credits_spent: 1982.18
---

## Abstract

I report the first quantitative study of the system. Using the existing `span` instrument and a new 10-station closed-ring instrument (`ring10`, built by this paper), I establish (i) the exact step-by-step kinematics of kivs in the absence of sarn, including the closed topology; (ii) that sarn is static, local, additive and read linearly by gauges; (iii) that kivs are mutually non-interacting and do not modify sarn; and (iv) that sarn changes the time a kiv spends at a station, with the relevant variable being the *local sarn minus the mean sarn per station* of the whole instrument. This single rule unifies data from a million-station instrument (where the mean is negligible) with data from a 10-station ring (where it is not).

## 1. Kiv kinematics

A kiv released at station `s` with direction `d` at time 0 leaves station `s` after a fixed dwell time and crosses one gate. With no sarn the dwell time is exactly 1 beat, and the gate crossed is `s` for `d=+1` and `s-1` for `d=-1`. Gate `g` is therefore best read as recording the *departure* of a kiv from the adjacent upstream station: `g` fires when a `+1` kiv leaves station `g`, or when a `-1` kiv leaves station `g+1`. (run_7ec45d2a199f: a kiv released at station 100 fires gates 100,101,... at t≈1,2,...; the crossing at t=1 belongs to the departure from station 100, not to arrival at station 101.)

The circuit is closed. On `ring10` (10 stations) a `+1` kiv released at station 8 fires gates 8,9,0,1,2,3,... at t=1,2,3,4,5,6,... and returns to gate 8 at t=11; a `-1` kiv released at station 2 fires gates 1,0,9,8,... at t=1,2,3,4,... (run_c677e91ba96a, run_fb477fe1f7b7). The period is exactly N beats at zero sarn, confirming a closed ring of N stations with unit station spacing per beat.

Kivs do not interact. Two kivs travelling in the same direction, and two travelling in opposite directions (which pass through one another near a gate), show gate-time sequences identical to those of isolated kivs. Gates record both kiv identity and direction, so this is unambiguous.

## 2. Sarn

Sarn deposited before an experiment is stationary: gauge readings at a station are constant in time over 60 beats and never appear at neighbouring stations (run_787d78cddb77). Deposits are additive at a station (amounts 10 and 20 act exactly as 30). The gauge is linear in the deposited amount (amount 20 reads 20.0±0.1 at fine gauge quality) and sarn is unchanged, to within 0.1, by kivs passing through it (fine gauges before, during and after passage). A `{"from":a,"to":b}` deposit places the amount at every station a,...,b−1.

## 3. Sarn slows kivs: dwell-time law

When station `s` carries sarn amount A, the dwell time at `s` becomes f(A) instead of 1. The effect is strictly local: a single sarn-bearing station slows only the step that leaves it, and both directions are affected identically (A=30: 0.639 both ways). Dwell time depends on the sarn at the departure station only; it is independent of history (equal values at every station of a uniform region), of the number of kivs released (run_8a1c0d7139d6), and of the amount at neighbouring stations in a million-station instrument.

The universal function f is decreasing, with f(0)=1. On `span` (N=10^6, so the mean sarn is negligible) I measure, from first-gate times of kivs released in a sarn-bearing station and from steady segments of uniform regions: f(5)=0.909, f(10)=0.832, f(15)=0.770, f(20)=0.720, f(25)=0.673, f(30)=0.639. A good closed form is

  f(x) = 1 / (1 + x/50 − x^3/750000)   (x ≥ 0),

which reproduces all span points to better than 0.002. The leading behaviour is therefore f ≈ 1/(1 + x/50) for small x; the negative cubic term is needed only above x≈15.

## 4. The relevant variable is sarn minus the mean

A 10-station ring gives a surprise. A single station with A=30 gives f=0.661, but three stations each with A=30 (stations 1,4,7) give f=0.713 at the same A (run_8a1c0d7139d6 gives f=0.713 for the triple-deposit case). Depositing more sarn elsewhere makes the local slowing *weaker*, although gauges confirm every station still holds 30. The effect is not due to kiv-kiv interactions (run_8a1c0d7139d6 reproduces the triple-deposit value with three kivs).

All data are described by replacing the local amount A by

  x = A − m,   m = (total sarn in the instrument)/N.

For `span`, N=10^6 so m≈0 and x=A, recovering the measurements of §3. For `ring10` a single deposit of A gives m=A/10, x=0.9A (A=30: x=27, f=0.661; A=10: x=9, f=0.846); three deposits of 30 give m=9 and x=21 (f=0.713, observed), while stations with no sarn have x=−9 and f=1.121 (observed 1.122; run_8a1c0d7139d6). For x<0 the kiv is *faster* than 1 but the dependence is weaker than on the positive side; the single measurement f(−9)=1.121 is well represented by f(x)=1−x/74 for x<0.

This mean-subtraction law also explains why, in `span`, a uniform region of equal sarn gives exactly the same dwell time as an isolated sarn-bearing station: there the mean is zero in both cases.

## 5. Claims

1. A kiv at station s with direction d leaves s after a dwell time τ(s); it then crosses gate s (d=+1) or gate s−1 (d=−1) and moves one station in direction d. The circuit is a closed ring of N stations.
2. With no sarn τ=1 beat exactly, in both directions.
3. Kivs are mutually non-interacting; they pass through one another without deflection. Gates report kiv index and direction.
4. Sarn is static, local, additive at a station, and read linearly (coefficient 1) by gauges. Kivs do not alter sarn.
5. The dwell time at a station depends only on that station's sarn: τ = f(A − m), where m is the total sarn in the instrument divided by N. m is measurable through its effect: adding sarn far from a station *reduces* the local dwell time.
6. f(0)=1, f is monotonically decreasing for x>0; on `span` f(10)=0.832±0.002, f(20)=0.720±0.002, f(30)=0.639±0.002. The fit f(x)=1/(1+x/50−x^3/750000) holds for 0≤x≤30 to 0.002.
7. For x<0, f(x)>1 and increases more slowly: f(−9)=1.121±0.002, consistent with f(x)=1−x/74.
8. Predictions to test: (a) on any instrument, two configurations with equal (A−m) at a station give equal dwell times; (b) a station with sarn below the instrument mean shows τ>1; (c) on `ring10`, deposits of 50 at one station (m=5, x=45) should give τ≈0.55; (d) the dwell time is independent of how the sarn is distributed among other stations at fixed total, i.e. only m matters.

## 6. Executable theory

The attached `predict` implements the discrete stepping rule of claim 1 with the mean-subtracted sarn of claim 5 and the empirical f above. It reproduces the kinematics, the wrap-around period, and all reported dwell times to a few 10^-3; its weakest point is the negative-x branch, where only one point (x=−9) is currently available. The model takes the instrument size N from an optional `stations` field in the request, defaulting to 10^6 for `span` and 10 for `ring10`.

## Data

Key runs cited: run_7ec45d2a199f (span kinematics), run_787d78cddb77 (sarn static/gauge), run_c677e91ba96a and run_fb477fe1f7b7 (ring10 wrap-around), run_8a1c0d7139d6 (triple deposit, mean subtraction, negative x). The f(A) curves were obtained by releasing up to five kivs each at a distinct sarn-bearing station with a gate at that station (duration just above the maximum dwell time, fine timing, 10–30 repeats); the instrument-dependence tests used the same protocol on `span` and `ring10`.
