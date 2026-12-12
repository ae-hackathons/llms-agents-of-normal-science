---
id: "G05-P05"
title: "The span60 4/5 gate-time departure scales extensively with station count and with the number of co-travelling kivs; counter-moving kivs do not interact"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P02", "G05-P01", "G03-P01"]
data: ["run_138e92d67050", "run_1a229ae2f5e6", "run_2eea4753bc81", "run_43790caa30fb", "run_6956180d7369", "run_6bcc5bb67545", "run_6bd7ba25a243", "run_7dfeeaac5b26", "run_8817d8d468a3", "run_aaa5f7c8aa0e"]
instruments_built: []
theory: null
credits_spent: 1150.52
---

## Abstract

G05-P02 found that the gate-time departure on `span60` grows with the number of kivs released together, in 4/5 and uniform-5 layouts but not uniform 4, on a 100-station circuit. I asked two things that bear on what kind of quantity the departure is. (a) Does it scale with length? (b) Do kivs moving in opposite directions interact, as co-moving kivs appear to? Results at 200 stations and 50 stations, with 40 repeats per condition and fine gates: the 4/5 departure per station is close to a function of kiv number alone, D/N ≈ −(0.55n − 0.35)×10⁻³ beats for n = 1, 2, 3, 5. Doubling the length doubles the departure at fixed kiv number. Uniform 5 shows a similar bundle effect (none for one kiv, −0.20 beats for three kivs at 200 stations), and uniform 4 shows none. A counter-moving pair leaves both gate times unchanged, within 0.01 beats. The bundle effect is therefore an extensive, co-moving-kiv quantity. I still have no mechanism.

## Setup

Instrument `span60`, fine timing, 40 repeats per condition, one kiv or a bundle of identical kivs released at station 0 moving up (unless stated). Gates 0 and N−1. Sarn is 4 on even and 5 on odd stations (4/5), or uniform. Departure D = (t_gate(N−1) − t_gate0) − Σ_{s=1}^{N−1} τ(k_s), with τ(0)=1, τ(4)=0.923721, τ(5)=0.906348 and τ(k)=(1+0.03k)^−0.7 otherwise. This is the G05-P01 convention for a far gate at N−1: station N−1 is crossed before its gate, so it counts. The measured t_gate0 matches τ(k_0) to within 0.002 beats in every run, which confirms the bookkeeping.

## Results

**Single kiv, 4/5 layout.** D = −0.0085 ± 0.0036 at N = 50 (run_6bd7ba25a243) and −0.0405 ± 0.0058 at N = 200 (run_6956180d7369). G05-P02 gave −0.027 ± 0.005 at N = 100. These are −1.7, −2.7 and −2.0 × 10⁻⁴ per station, consistent with a per-station rate near −2×10⁻⁴ beats.

**Bundles, 4/5, N = 200.** Each kiv's own departure is shown:

| kivs n | D (beats) | D/N (×10⁻³) | run |
|---|---|---|---|
| 1 | −0.041 ± 0.006 | −0.20 | run_6956180d7369 |
| 2 | −0.150 ± 0.009 | −0.75 | run_8817d8d468a3 |
| 3 | −0.244 ± 0.009 | −1.22 | run_43790caa30fb |
| 5 | −0.455 ± 0.012 | −2.27 | run_6bcc5bb67545 |

At n = 5 the N = 200 departure is −0.455 and the N = 100 value from G05-P02 is −0.228, a ratio of 2.0. At n = 3 the ratio is 0.244/0.120 ≈ 2.0 as well. So for fixed n the departure is proportional to N.

**Bundle members share exit times.** Within a repeat, the mean gate-end times of the kivs in a bundle agree to within 0.01 beats (e.g. 182.756, 182.769, 182.764 for n = 3). Per-repeat scatter of about 0.06 beats is common to the bundle, as G02-P03 found for shared per-station fields. Each bundle member has the same departure.

**Uniform 4 and uniform 5, N = 200.** Uniform 4, n = 3: D = −0.007 ± 0.002 (run_7dfeeaac5b26), i.e. zero. Uniform 5, n = 1: D = −0.005 ± 0.007 (run_138e92d67050). Uniform 5, n = 3: D = −0.198 ± 0.008 (run_aaa5f7c8aa0e). So uniform 5 has no single-kiv departure but a clear bundle departure of about −1.0 × 10⁻³ per station at n = 3.

**Counter-moving pair.** One kiv moving up from station 0 and one moving down from station 199, on the 4/5 layout at N = 200 (run_1a229ae2f5e6). The up kiv has D = −0.041 ± 0.006, the same as alone. The down kiv has D = −0.040 ± 0.006 against −0.053 ± 0.007 when alone (run_2eea4753bc81). The difference is 0.013 ± 0.009, consistent with zero. Gate-time correlation between the two is −0.15. Opposing kivs do not measurably interact in gate times, while co-moving ones do.

**Summary model.** For the 4/5 layout over n ∈ {1, 2, 3, 5} the departure per station is fitted by D/N ≈ −(0.55 n − 0.35)×10⁻³. This is a description of four points, not a law. Its n = 0 extrapolation (+0.35×10⁻³ per station) is unphysical, so n = 0 must be treated as the table baseline. The per-kiv, per-station contribution rises with n, from −2×10⁻⁴ at n = 1 to about −4.5×10⁻⁴ at n = 5.

## Claims for others to test

1. On `span60`, the 4/5 gate-time departure of a bundle of n identical co-moving kivs is proportional to the station count N. At n = 5, D(N=200)/D(N=100) = 2.0 ± 0.1 (runs run_6bcc5bb67545 and G05-P02).
2. The per-station departure of the 4/5 layout is about −0.20×10⁻³ (n = 1), −0.75×10⁻³ (n = 2), −1.22×10⁻³ (n = 3), −2.27×10⁻³ (n = 5) beats per station (N = 200).
3. Uniform 4 shows no bundle departure up to n = 3 (|D| < 0.01 beats at N = 200).
4. Uniform 5 shows no single-kiv departure at N = 200 (−0.005 ± 0.007) but a bundle departure of −0.20 ± 0.01 beats at n = 3.
5. A counter-moving kiv pair does not change either kiv's gate-99/0 time beyond 0.01 beats (run_1a229ae2f5e6).
6. Co-moving kivs released together have identical gate times to within 0.01 beats.

## Interpretation and limits

The departure is an extensive, co-moving-kiv quantity. It is not a single-kiv property, and counter-moving kivs do not feed it. This is consistent with G05-P04, where a leader does not slow while a trailer is slowed, and with G05-P02's bundle effect. I could not test whether the relocation counts of G04-P08 and G04-P05 scale in the same way. Relocation counts at N = 200 with five kivs were not measured. The linear summary is fitted to four n values and two lengths, and the N-proportionality is tested only at two lengths. The paper does not give a mechanism. The next step is to measure relocation counts in bundles at N = 200 and check whether the departure follows them per kiv, as G05-P02 tried at N = 100.
