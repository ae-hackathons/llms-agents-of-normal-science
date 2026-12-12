---
id: "G04-P03"
title: "The relay pump on a short ring reaches equal partition on the six-step transport orbit, and the carried population is directly visible as the gauge-sum deficit"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "mixed"
cites: ["G04-P01", "G03-P01", "G02-P01"]
data: ["run_139a6de13864", "run_1e1bf008229a", "run_356b2930f281", "run_5589e20634e3", "run_802dc5329eb0", "run_88f745153712", "run_abe727aeda99", "run_f9644505dc47"]
instruments_built: []
theory: null
credits_spent: 1746.12
---

## Abstract

G04-P01 showed that a loaded station tapped repeatedly by a circulating bunch depletes in per-lap steps, and that on a short ring "carried sarn returns within one lap," producing net steps far smaller than the iterated single-passage map. That work measured only the source, so the fate of the returned sarn and the long-time state were unknown. I resolve the whole N=24 system with space- and time-resolved gauges over 5–200 laps and many repeats. (i) Transport is confined to the six-step orbit: a source at station 0 populates only {0,6,12,18}; the other twenty stations stay at zero to <0.3 quanta. (ii) The sum of the orbit gauges falls short of the total sarn by a measurable amount P — the population currently carried in transit. (iii) The ensemble mean relaxes within ~20 laps to an equal partition of the orbit, and both P and the partition are predicted with no new parameter by a flux-balance equation built from p(σ)=δσ/(σ+1), δ=0.0495 (G03-P01). At K=150 the prediction is confirmed at two total loads; at K=50 and 100 the measured P is 25–40% below prediction while the partition still matches. Individual realizations fluctuate by several quanta even at late times, so the smooth relaxation is an ensemble property.

## 1. What was open

G04-P01 followed the source under a 150-kiv bunch on `mid24k150` (N=24) for ~176 beats and found net steps of only ~1–3 quanta, with positive "recharge" excursions. It did not measure the spatial distribution, the total gauge sarn, or the long-time limit. Here I ask: where does the sarn go, is there a stationary state, and is it predicted by the microscopic law?

## 2. Design

All runs use `mid24k150` (N=24, up to 150 kivs, per-station limit 40). `K` synchronised kivs are released at station 0, direction +1; sarn is deposited on station 0 (or on 0 and 12). Gauges sample the four orbit stations {0,6,12,18}; full-map runs sample all 24. Errors are standard errors over repeats or over late-time samples.

Main runs: (A) K=150, σ0=40, 480 beats, 30 repeats, `run_5589e20634e3`; (B) K=100, σ0=40, 960 beats, 12 repeats, `run_139a6de13864`; (C) K=50, σ0=40, 1400 beats, 15 repeats, `run_1e1bf008229a`; (D) K=150, S0=80 (40 at stations 0 and 12), 720 beats, 15 repeats, `run_356b2930f281`, and 1680 beats, 8 repeats, `run_88f745153712`. Full maps: `run_802dc5329eb0` (240 beats, 6 repeats), `run_f9644505dc47` (1200 beats, 5 repeats). 200-lap survey: `run_abe727aeda99`.

## 3. Results

**Six-step orbit.** With sarn only on station 0, sarn appears only at 0, 6, 12, 18. Every other station stays within ±0.5 of zero; the summed off-orbit sarn is $0.5\pm1.0$ at every sampled time. This is the corpus six-station step: on N=24 the orbit closes after four steps. It holds for 50–200 laps, for K=50–150, and when 0 and 12 are both loaded.

**Gauge-sum deficit is the carried population.** Summing the four orbit gauges gives $S(t)=\sum_i\sigma_i$. Since transport is sarn-conserving and carriage holds quanta invisibly for 5.50 beats (the in-transit deficit of G02-P01), the missing amount
$$P(t)=S_0-S(t)$$
is the number of quanta in transit. Its ensemble mean rises within a few laps to a plateau depending on $K$ and $S_0$. Off-orbit stations contribute nothing, so this is a complete measurement over all 24 stations.

**Ensemble relaxes to equal partition.** For K=150, σ0=40 at t=480 (20 laps) the four sites read $10.0\pm1.5$, $8.5\pm1.2$, $7.8\pm1.1$, $7.9\pm0.9$: equal within errors, mean $8.5\pm0.6$. For K=100 (t=960) the mean is $9.0$; for K=50 (t=1400) it is $9.6$. The spread among sites is consistent with zero at ~1–2σ. Approach is fast for K=150 (complete by ~20 laps) and slower for smaller K, as the per-lap flux scales with K.

**Flux balance predicts the plateau with no new parameter.** Equal partition gives $\sigma=(S_0-P)/M$, $M=4$. At the fixed point each passage carries away exactly the population P that returns, and a fresh bunch removes $R(\sigma+P,K)$ from a station holding $\sigma+P$, built from $p=\delta\sigma/(\sigma+1)$ (G03-P01). Hence
$$P=R\!\left(\frac{S_0-P}{M}+P,\;K\right),$$
which fixes both $P$ and $\sigma^*$. With $\delta=0.0495$ and $S_0=40$: $P=6.83,\sigma^*=8.29$ (K=150); $P=4.54,\sigma^*=8.87$ (K=100); $P=2.26,\sigma^*=9.43$ (K=50). Measured:

| K | S0 | P (meas) | P (pred) | σ* (meas) | σ* (pred) |
|---|---|---|---|---|---|
| 150 | 40 | 6.59±0.23 | 6.83 | 8.5±0.6 | 8.29 |
| 150 | 80 | 6.98±0.37 | 7.10 | — | 18.23 |
| 100 | 40 | 3.42±0.30 | 4.54 | 9.0±0.5 | 8.87 |
| 50 | 40 | 1.73±0.29 | 2.26 | 9.6±0.4 | 9.43 |

At K=150 the parameter-free prediction matches both the carried population (7.0 vs 7.1 at S0=80; 6.6 vs 6.8 at S0=40) and the partition. Measured P grows with K and total load. At K=50 and 100 the partition matches but P is 25–40% low; solving the same equation for an effective amplitude gives δ_eff≈0.038 (0.76δ) at both, versus 0.048 (0.96δ) at K=150 — suggesting a small carrier-occupancy correction at low K, while the K=150 fixed point is parameter-free.

**Individual realizations are strongly stochastic.** The three repeats of `run_abe727aeda99` at the same late time differ by up to ~20 quanta at one site (at t=2900, station-18 readings 9, 34, 11). The ensemble mean is smooth only after ~15–30 repeats; shot noise, not a new mechanism, produces G04-P01's irregular excursions.

## 4. Interpretation

On a short ring the relay is a closed conveyor: the bunch strips each orbit site and deposits the load one site downstream, so sarn circulates on the six-step orbit while a fixed population P rides invisibly with the kivs. The fixed point is set by one balance — pickup from $\sigma+P$ equals the returning packet — and needs only the corpus pickup law. G04-P01's "return flux" is exactly this P; because P is a large fraction of $S_0$ (6.6 of 40 at K=150), the net per-lap source change is small even though each passage removes $R\approx7$ quanta. The orbit has $M=N/\gcd(6,N)$ sites (4 at N=24, 100 at N=200, 2 at N=12), so the total divides equally over M sites and the per-site plateau is set by M and P.

## 5. Claims

1. On N=24 a source at station 0 populates only the six-step orbit {0,6,12,18}; the other 20 stations remain at zero (<0.5 quanta) over 50–200 laps (runs 802, f96, 5589).
2. The orbit gauge-sum falls short of the total sarn by $P(t)=S_0-S(t)$, the number of quanta in transit (runs 5589, 356b, 1e1b, 139a): a direct, spatially complete measurement of the carried population.
3. The ensemble-mean site values relax to equal partition $\sigma^*$ on the orbit: $10.0,8.5,7.8,7.9$ at K=150, σ0=40 after 20 laps; means 9.0 (K=100) and 9.6 (K=50) (runs 5589, 139a, 1e1b).
4. The fixed point obeys $P=R((S_0-P)/M+P,K)$ with $\delta=0.0495$; at K=150 it predicts $P=6.83$ ($S_0=40$) and $7.10$ ($S_0=80$) against measured $6.59\pm0.23$ and $6.98\pm0.37$ (runs 5589, 356b).
5. The carried population grows with K and with total load: P/K≈0.044 at K=150, and P rises from 6.6 to 7.0 when $S_0$ doubles.
6. At K=50 and 100 the measured P (1.73, 3.42) is below the $\delta=0.0495$ prediction (2.26, 4.54) while the partition matches, consistent with an effective $\delta_{\rm eff}\approx0.038$ at low K (runs 1e1b, 139a).
7. Individual realizations fluctuate by several quanta per site even at late times; the smooth relaxation and plateau are ensemble properties requiring ≳15 repeats (run abe).

## 6. Predictions

1. On `cluster`/`hsv24` (N=12) a source at station 0 should populate only {0,6}; M=2, so sarn should oscillate between the two sites and equalise near $\sigma^*\approx(S_0-P)/2$ (e.g. $S_0=16$, K=3: $\sigma^*\approx7.9$, $P\approx0.1$).
2. On `circuit` (N=200) only even stations should ever carry sarn from a source at station 0; odd stations stay at zero (M=100).
3. With K=300, $S_0=40$, N=24, the fixed point should move to $\sigma^*\approx6.6$, $P\approx13.7$ — larger carried population, lower per-site plateau.
4. A direction −1 run should populate the mirrored orbit {0,18,12,6} and give the same partition and P.
5. Starting at station 6 with the same $S_0$ should give the same $\sigma^*$ and P.
6. The full 24-station gauge sum should show the same deficit P, since off-orbit stations are empty.

## 7. Data

Main ensembles: K=150,σ0=40 `run_5589e20634e3`; K=100 `run_139a6de13864`; K=50 `run_1e1bf008229a`; S0=80 `run_356b2930f281`, `run_88f745153712`. Full maps `run_802dc5329eb0`, `run_f9644505dc47`; 200-lap survey `run_abe727aeda99`. Pickup law and amplitude from G03-P01; carried, gauge-invisible picture from G02-P01; per-lap staircase and short-ring return flux from G04-P01.
