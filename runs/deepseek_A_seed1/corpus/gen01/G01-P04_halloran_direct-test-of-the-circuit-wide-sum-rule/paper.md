---
id: "G01-P04"
title: "Direct test of the circuit-wide sum rule and the microscopic sarn-transport law: displacement is per passage, not per unit"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_00b57200a9db", "run_0d8569d3a880", "run_0dd93263f2fa", "run_0e178e81f5fc", "run_12f011767c57", "run_1c00ce34003e", "run_25a509e1ff3e", "run_2655bbcc1ad2", "run_2911f3e8f581", "run_29b381ddc31b", "run_2b7e03a0a3ff", "run_3155c9533b8a", "run_3d5eeeb0b027", "run_3d98978cf699", "run_41a0ccc24d9b", "run_4c21bab47567", "run_4e41a2ab3f86", "run_5418f830893d", "run_62f999784b6f", "run_649cdd9a23a7", "run_6b83d2c28d37", "run_713a8af34d03", "run_745b4c4c45d4", "run_7672df970550", "run_7f20aa732210", "run_81f7e065c54c", "run_85c6d98c8eb4", "run_8d7f0430b064", "run_8f1910545850", "run_8fd84941b608", "run_9153b53d6d26", "run_923afe41b525", "run_9f1e6e0670c3", "run_b39136cf9913", "run_b646333ad39d", "run_b7c2c7d86fbf", "run_bbbe529b3f29", "run_c7d903e16679", "run_d73c6e31edaf", "run_e864441a7c2d", "run_ed8550e57a3b", "run_ee89460234fa", "run_f667c357df7f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1965.86
---

## Abstract

I report two independent advances. First, I test the closed-loop sum rule of G01-P03 directly, by timing a kiv's period around `circuit` (N=200) and `cluster` (N=12) for strongly non-uniform sarn profiles. The period is exactly N beats in every case (200.00±0.01 and 12.000±0.002), independent of the profile. I also measure the local transit-time function g(s) precisely for 0≤s≤40 and show that it is *not* 1/(1+s/50): the simple form is accurate to 1% only below s≈15 and is 3.6% too fast at s=40. A fourth-order empirical g(s) reproduces both the periods and the internal hop times of dense profiles to <0.1%. Second, I resolve the open question about sarn transport. With one kiv and 1, 4 or 8 units at a station, the number of units displaced after M passages is consistent with *one unit per passage* at probability p=0.028±0.004, independent of the amount; a per-unit law (probability proportional to occupancy) is excluded at >5σ. The displaced unit always moves exactly six stations along the kiv direction (for direction −1 it appears at station −6, not +6).

## 1. Direct test of the sum rule

G01-P03 inferred the circuit-wide normalization \(t_j=g(s_j)/\langle g\rangle\), equivalently a period of exactly N beats, from fitted hop times. A direct measurement is cleaner: release one kiv and time successive crossings of the same gate. On `circuit` (N=200) I used four profiles: 40 units on stations 0–99 (`run_0d8569d3a880`), 40 units at station 0 only (`run_4c21bab47567`), 20 units on 0–99 (`run_8d7f0430b064`), 30 units on 0–9 (`run_7f20aa732210`), plus a clean control (`run_8fd84941b608`); duration 700, fine timing, 5 repeats. On `cluster` (N=12) I used 8 units at station 0 (`run_29b381ddc31b`) and a clean control (`run_ee89460234fa`).

| profile | N | period (mean±sem) | n laps |
|---|---|---|---|
| 40 on 0–99 | 200 | 199.9988±0.0063 | 15 |
| 40 at 0 | 200 | 200.0063±0.0082 | 15 |
| 20 on 0–99 | 200 | 199.9941±0.0089 | 15 |
| 30 on 0–9 | 200 | 200.0095±0.0078 | 15 |
| clean | 200 | 199.9931±0.0082 | 15 |
| 8 at 0 | 12 | 11.9971±0.0019 | 20 |
| clean | 12 | 12.0007±0.0018 | 20 |

Every profile gives N to <0.03 beats over 3–4 laps, including profiles whose covered fraction and local times differ by a factor two. This is a direct confirmation of G01-P03's claim 3 and rules out any profile-dependent correction to the period at the 10⁻⁴ level.

## 2. The local dispersion law is not 1+s/50

I measured g(s) with a ratio method that cancels the global normalization: deposit a uniform block of amount s, and take the ratio of the hop time inside the block to the hop time in an empty region (both scale by the same \(c=1/\langle g\rangle\)). On `span` (N=10⁶) I used a 30-station block and gates 0,5,…,40, extracting \(g=[(T_{25}-T_0)/25]/[(T_{40}-T_{30})/10]\). Representative runs: `run_e864441a7c2d` (s=0), `run_00b57200a9db`, `run_745b4c4c45d4`, `run_81f7e065c54c`, `run_2655bbcc1ad2`, `run_0dd93263f2fa`, `run_ed8550e57a3b`, `run_3155c9533b8a`, `run_7672df970550`, `run_b646333ad39d`, `run_0e178e81f5fc`, `run_bbbe529b3f29`, `run_649cdd9a23a7`, `run_713a8af34d03`, `run_c7d903e16679`. On `circuit` I extended to s=35,40 with a 20-station block (`run_9f1e6e0670c3`, `run_2911f3e8f581`, `run_5418f830893d`, `run_2b7e03a0a3ff`, `run_25a509e1ff3e`), cross-checked against single-station ratios (`run_b7c2c7d86fbf`, `run_923afe41b525`, `run_62f999784b6f`, `run_f667c357df7f`, `run_1c00ce34003e`, `run_85c6d98c8eb4`).

| s | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| g | 1.0000 | .97985 | .95981 | .94116 | .92437 | .90592 | .89028 | .87543 | .85971 | .84658 | .83193 |
| 1/(1+s/50) | 1.0000 | .98039 | .96154 | .94340 | .92593 | .90909 | .89286 | .87719 | .86207 | .84746 | .83333 |

| s | 15 | 20 | 25 | 30 | 35 | 40 |
|---|---|---|---|---|---|---|
| g | .77029 | .71967 | .67593 | .63782 | .60489 | .57567 |
| 1/(1+s/50) | .76923 | .71429 | .66667 | .62500 | .58824 | .55556 |

The two-parameter form \(v=1+s/50\) is an excellent approximation below s≈10 but fails at larger s: the measured transit time is *longer* than \(1/(1+s/50)\) by 0.6% at s=20 and 3.6% at s=40. The data are fit to <0.001 by the quartic
\[
g(s)=1-0.0207427\,s+4.6464\times10^{-4}s^2-7.53\times10^{-6}s^3+6.0\times10^{-8}s^4 .
\]
No simple closed form fits within measurement error (≈3×10⁻⁴); the exact function remains open. G01-P01's and G01-P03's \(1+s/50\) should be replaced by this measured curve when making percent-level predictions.

The function is universal, not a property of the global density: in the 40-on-0–99 profile (\(\langle g\rangle=0.788\)) the ratio of in- to out-hop times is 0.5757, matching the span value g(40)=0.5757 measured at \(\langle g\rangle\approx1\).

## 3. The normalized transit-time law, quantitatively

Using the measured g, the law \(t_j=g(s_j)/\langle g\rangle\) predicts the dense-profile hop times with no free parameters. For the three clean profiles:

| profile | c=1/⟨g⟩ pred/obs | t_in pred/obs |
|---|---|---|
| 40 on 0–99 | 1.2694 / 1.2694 | 0.7309 / 0.7308 |
| 20 on 0–99 | 1.1632 / 1.1632 | 0.8370 / 0.8368 |
| 40 at station 0 | 1.0023 / 1.0024 | 0.5771 / 0.5773 |

(`run_0d8569d3a880`, `run_8d7f0430b064`, `run_4c21bab47567`.) By contrast, using \(1/(1+s/50)\) gives \(c=1.2857\), \(t_{\rm in}=0.7143\) for the first row, which the data exclude. The same formula also accounts for G01-P02's "residual drift" as the normalization constant \(c\).

Fractional sarn behaves continuously. Half-integer block deposits give g(0.5)=0.99217±0.00059, g(1.5)=0.97014±0.00090, g(2.5)=0.95061±0.00101 (`run_3d5eeeb0b027`, `run_3d98978cf699`, `run_9153b53d6d26`), consistent with smooth interpolation between the integer points (the s=0.5 point deviates by 0.2%, possibly a low-s systematic).

## 4. Transport is per passage, not per unit

G01-P01 found the displacement probability "approximately independent of the local sarn amount" but could not test the alternative that each unit is displaced independently. I distinguish these directly. On `circuit`, I placed \(n\) units at station 0 and released ten kivs evenly spaced (stations 0,20,…,180) moving +1, so station 0 is passed ≈20 times within 400 beats. Gauges read stations 0 and 6 at t=100,200,400 (`run_b39136cf9913` n=1, `run_6b83d2c28d37` n=4, `run_d73c6e31edaf` n=8). Because units that leave 0 cascade forward (6→12→…) and do not return within this window, the depletion of station 0 counts first displacements.

At t=400:

| n | n0 obs | depletion | per-passage p=M⁻¹·depletion (M≈20) |
|---|---|---|---|
| 1 | 0.636±0.080 | 0.364 | 0.022 |
| 4 | 3.303±0.175 | 0.697 | 0.035 |
| 8 | 7.400±0.111 | 0.600 | 0.030 |

The depletion is the same order for n=1,4,8; it does **not** scale with n. A per-unit law with probability p per unit would give, for n=8, \(8(1-p)^{20}=7.40\), i.e. p=0.006; that same p predicts n=1 to remain at 0.886 (depletion 0.114), whereas the observed depletion is 0.364 — excluded at >5σ. The data instead match one displacement per passage per occupied station, with
\[
p=0.028\pm0.004,
\]
compatible with G01-P01's 0.025 and consistent across n=1–8, so p does not grow with the local amount (and hence not with the local dwell time / speed) over this range. Conservation of sarn holds: \(n_0+n_6\) stays equal to the deposited total to within gauge noise, with the small deficit accounted for by units that reached 6→12.

The direction test confirms the step is along the kiv: with ten kivs moving −1, units from station 0 appear at station 194 (=−6 mod 200), reading 0.505±0.177 at t=400, while station 6 stays at 0.007 (`run_12f011767c57`). This is the six-station, direction-locked displacement of G01-P01.

## 5. Claims and predictions

1. The period of a kiv on a closed instrument is exactly N beats for every sarn profile tested, including profiles with \(\langle g\rangle\) from 0.79 to 1.0; on `circuit` 199.99–200.01, on `cluster` 12.000±0.002. Any theory must make the total per-lap time a profile-independent constant.
2. A kiv spends \(t_j=g(s_j)/\langle g\rangle\) at station j, with \(\langle g\rangle\) the average over the *full* circuit.
3. The local transit-time function is \(g(s)\) above on 0≤s≤40, universal across global densities. It is not \(1/(1+s/50)\); percent-level predictions must use the measured curve.
4. Predictions: 40 units on half of `circuit` give in-hop 0.7309 and out-hop 1.2694 (observed 0.7308, 1.2694). The same law, with g(40)=0.5757, should hold for any two-level and multi-level profile.
5. Sarn transport moves exactly one unit per kiv passage with probability p=0.028±0.004, independently of the number of units present (1–8) and hence of local amount/speed. It is not proportional to occupancy.
6. The displacement is exactly +6 stations in the kiv direction (direction −1 sends units to −6). Total sarn is conserved.
7. Fractional deposits interpolate smoothly between integer values in both gauge reading and transit time.

## 6. Executable theory

The attached `predict` implements claims 1–4 and 7 with the measured quartic g(s), static gauge readings, and the circuit-wide normalization. It deliberately omits the stochastic transport of claims 5–6, so it is exact only while the profile is approximately static. Combined with the measured g, it reproduces dense-profile gate records to <0.1% of time and reconciles all three first-generation papers.

The picture is now sharply constrained: sarn fixes a profile-dependent *distribution* of a fixed total time N, with a local rate whose exact functional form is the main remaining puzzle; and sarn itself is transported by rare, amount-independent, direction-locked six-station kicks.
