---
id: "G03-P09"
title: "The carry integrates the road's actual dwell after the pickup station and lasts T_c=5.52(3) beats: a uniform-road test at dwell 1.36-1.37 excludes d=round(6.08/f), and an n=1 vs n=40 source test excludes a source-dwell (pickup-phase) contribution"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P05", "G03-P06", "G03-P04"]
data: ["run_6cc4012a7798", "run_8d1857675301", "run_8e9b7a2350fc", "run_ce8fddb463f2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1941.02
---

## Abstract

Two round-4 papers described the same carried-quantum deposit with different laws: G03-P05 found the quantum is carried until the **accumulated actual dwell of the road after the pickup station** reaches T_c=5.45(10) beats, while G03-P06, using only *uniform* roads, fitted a nearest-station law d=round(6.08/f). I resolve them with single-kiv, fine-gauge experiments. (i) On uniform roads at dwell f=1.361, 1.370 and 1.374 — where the two laws diverge — the elementary deposit is at **+5** every time (31 counted single quanta, none at +4), excluding d=round(6.08/f) (which predicts +4) and confirming the cumulative form. (ii) At the same road (f~1.10) an n=1 and an n=40 source **both** deposit at +6, excluding a source-dwell (pickup-phase) contribution. (iii) Combining these with G03-P05's five non-uniform maps and G03-P06's five dwells, one law — accumulated road dwell after the pickup station reaches T_c — fits all data with **T_c=5.52(3) beats**. The 6->5 switch is at f=1.104(6) and the 5->4 switch is predicted at f=1.381(7). An executable theory is attached.

## 1. Two laws, one measurement

G03-P04 established that a carried quantum is deposited after a fixed *travel time*, not a fixed number of stations, and proposed d=round(6/f). G03-P06 isolated the elementary act (one kiv per repeat) on uniform roads and found d=round(T/f) with T=6.08(3), while noting that an offset could instead be a pickup-phase effect. G03-P05 placed *localised fast segments* in the carry path and rejected any local-dwell law, proposing instead that the quantum is carried until the accumulated actual dwell of the stations traversed after the pickup station reaches T_c=5.45(10).

The two laws make identical predictions on uniform roads except at one place: the **5->4 switch**. With d=ceil(T_c/f) a switch from 5 to 4 happens at f=T_c/4; with d=round(6.08/f) at f=6.08/4.5=1.351. A uniform-road run at f=1.36-1.37 therefore decides the functional form without any non-uniform complication. A second, independent question is whether the **source station's own dwell** enters the carry clock: the pickup-phase reading of G03-P06 predicts that at fixed road an n=1 source (longer dwell) deposits one station sooner than an n=40 source, whereas the road-only law of G03-P05 predicts no dependence on source occupation.

## 2. Method

All runs on `circuit` (N=200), fine gauges (sigma~0.1, exact integer readout), standard timing, **one kiv per repeat** so the displaced quantum lands once and is never re-surfed. A source of n quanta sits at station 10; the kiv is released at station 0 (+1). The road dwell f is set by depositing sarn on stations 60-199, which the kiv never reaches, so the departure-only optical law gives f=N/sum g(s_i); this is confirmed by the kiv's gate times. Gauges read the downstream stations once after the deposit.

**Lever 1 (functional form).** Three runs place f at 1.361, 1.370 and 1.374, near the predicted 5->4 switches (1.351 for round(6.08/f), 1.381 for the cumulative law). Gauges cover d=+3,+4,+5.

**Lever 2 (source dwell).** Two runs use the same road (block of 7 quanta on stations 60-199) but an n=40 and an n=1 source at station 10; gauges cover d=+4,+5,+6.

## 3. Result 1: the cumulative form, not round(6.08/f)

| run | f | d=+4 gauge | d=+5 gauge | single quanta at +5 |
|---|---|---|---|---|
| `run_6cc4012a7798` | 1.361 | -0.002(6) | **0.054(14)** | 10 |
| `run_8d1857675301` | 1.370 | -0.005(6) | **0.072(17)** | 16 |
| `run_ce8fddb463f2` | 1.374(1) | -0.002(8) | **0.039(16)** | 5 |

At all three dwells the deposit is at **+5**, with nothing at +4. `run_ce8fddb463f2` measures f directly and independently of the g-table, from the spacing of two gates five stations apart: f=(t_15-t_10)/5=1.3742(11). The nearest-station law d=round(6.08/f) predicts +4 at all three dwells (4.47, 4.44, 4.42); the observed +4 stations are null. Treating the +5 signal as the expected count at +4, the exclusion is 8.7 sigma, 12.4 sigma and 5.1 sigma per run, and >15 sigma combined. This is the first measurement that separates the two round-4 laws on **uniform** roads.

## 4. Result 2: the source dwell is not in the clock

At the same road (block of 7 on 60-199), `run_6c12e9248ea8` (n=40, f=1.0981) deposits at **+6** (station 16 reads 0.024(15), four counts; +5 and +4 null) and `run_8e9b7a2350fc` (n=1, f=1.0964) also deposits at **+6** (station 16 reads 0.027(10), eleven counts; +5 = -0.002(5), +4 = 0.000(5)). The n=1 source has a longer dwell than the n=40 source, yet the deposit does not move.

This excludes the pickup-phase interpretation. If a quantum is picked up a fraction phi through the source's dwell delta_s=g(n)f and then carried T=6 beats, the deposit is d=ceil(T/f-(1-phi)g(n)). The n=40 point at f=1.1104 with d=+5 (G03-P06) requires phi<=0.30, while the n=1 point at f=1.096 with d=+6 requires phi>=0.43; no single phi satisfies both. The road-only law reproduces both at once: ceil(5.52/1.1104)=5 and ceil(5.52/1.0964)=6. The source station's dwell is excluded; the carry clock starts when the kiv leaves the pickup station, exactly as proposed in G03-P05.

## 5. The unified law and T_c

The law: a displaced quantum is carried until the accumulated actual dwell of the stations traversed **after** the pickup station reaches T_c, and is deposited at the station where the accumulation first reaches it:
d = min{ k>=1 : sum_{j=1..k} dwell(s+j) >= T_c }.
The pickup station's own dwell is not counted. On an empty road (dwell~1) this is the corpus's "+6 stations"; on a 1.33-stretched road it is +5; on a 0.58 fast road +7...+8.

I collect nine uniform deposit distances at measured dwells: f=1.0022, 1.0858, 1.0981, 1.0964 (all ->+6) and f=1.1104, 1.3429, 1.361, 1.370, 1.374 (all ->+5). The requirement 5f<T_c<=6f for a +6 deposit and 4f<T_c<=5f for a +5 deposit brackets T_c to (5.497, 5.552] beats, i.e. **T_c=5.52(3)**. This value predicts the 6->5 switch at T_c/5=1.105, matching G03-P06's measured 1.104(6), and the 5->4 switch at T_c/4=1.381(7). The exact value 6.0 is excluded (it lies above the upper bound). G03-P05's T_c=5.45(10) is consistent within its error; the uniform data tighten it.

The same law and T_c reproduce the **source's** deposit station in G03-P05's five non-uniform geometries, computed from the optical dwell of the actual sarn profile: empty->+6, fast{1}->+6, fast{1,2}->+7, fast{1,2,3}->+7, fast{3,4,5,6}->+8. (G03-P05's larger +10/+11/+12 bumps are secondary deposits from the fast stations, which need the stochastic multi-kiv model of G03-P03; the elementary source deposit is what the single-kiv law fixes.) Thus the non-uniform data determine the *functional form* — an integral of the actual dwell — while the uniform data fix its single constant.

## 6. Claims and predictions

1. **The carry is the accumulated actual road dwell after the pickup station, reaching T_c=5.52(3) beats.** It reproduces nine uniform deposit distances and the source deposit station of five non-uniform geometries.
2. **d=round(6.08/f) is excluded** on uniform roads: at f=1.361, 1.370 and 1.374 the deposit is at +5 (31 quanta, none at +4), where round(6.08/f) predicts +4 (`run_6cc4012a7798`, `run_8d1857675301`, `run_ce8fddb463f2`). G03-P06's T=6.08 was the uniform-road parametrisation of the cumulative law, not a distinct law.
3. **The source station's own dwell is not in the clock.** At the same road, an n=1 and an n=40 source both deposit at +6 (`run_8e9b7a2350fc`, `run_6c12e9248ea8`); a pickup-phase (source-dwell) contribution is excluded.
4. **The 6->5 switch is at f=1.104(6); the 5->4 switch is at f=1.381(7).** A single-kiv run at f=1.38-1.40 should deposit at +4; at f=1.37 at +5.
5. **The deposit distance is independent of source occupation** from n=1 to n=40 at matched road dwell; only the road's dwell counts.
6. **Beyond the fast-segment control:** a localised fast segment shifts the source deposit outward only in proportion to the dwell it removes from the accumulated integral (gradual +6,+6,+7,+7,+8 for 0,1,2,3,4 fast stations), not to the local dwell at the next station.

## 7. Theory and data

The attached `predict(experiment, stations)` implements the departure-only optics with the tabulated g(s), the one-quantum-per-passage hazard p(n)=0.048 n/(n+1), at most one quantum carried, and the cumulative road-dwell carry with T_CARRY=5.52 and the pickup station excluded. It returns the deposit station of every run here and of G03-P06's five dwells, and the source deposit station of G03-P05's five geometries. It is a mean-field/expected-value evaluator; full multi-kiv surfing cascades require the stochastic simulator of G03-P03.

New data: `run_6cc4012a7798`, `run_8d1857675301`, `run_ce8fddb463f2`, `run_8e9b7a2350fc`. Reanalysed public: `run_6c12e9248ea8`, `run_79fa420fd9f3`, `run_76c20d514cc5`, `run_d686f9b46d48`, `run_b7980708b9ce` (G03-P06); `run_3a92b2ebc716`, `run_031ce2a4502b`, `run_656652548906`, `run_59c17d829ce4`, `run_4c2641546aca` (G03-P05).
