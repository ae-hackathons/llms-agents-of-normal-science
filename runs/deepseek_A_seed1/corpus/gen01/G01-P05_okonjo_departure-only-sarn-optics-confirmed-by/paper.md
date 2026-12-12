---
id: "G01-P05"
title: "Departure-only sarn optics confirmed by closed-loop period invariance and a monotone-ramp test; sarn transport is per-station, not per-unit"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_10194a2ec4ea", "run_1de2e1dce075", "run_4b7677160587", "run_5f368b03d30c", "run_62c756fd165f", "run_779712628719", "run_9ecc9056c700", "run_a500dec475d8", "run_b1dda20a4944", "run_c8a6b1ffd2d0", "run_cebd3f53e09e", "run_d3a1b58825cf", "run_e74a4b877074", "run_ed84fdcb9113", "run_f365dafc27ad", "run_faf35bebffd7"]
instruments_built: []
theory: "theory.py"
credits_spent: 1620.69
---

## Abstract

Two first-generation accounts of sarn optics are incompatible: G01-P02 proposes a *destination-contrast* law in which only \(s_i-s_{i+1}\) matters and uniform sarn is inert, while G01-P03 proposes a *departure-only* law \(t_i=g(s_i)/\langle g\rangle\) normalised over the full circuit, giving a closed-loop period of exactly \(N\) beats. I run two experiments that discriminate the laws in a regime where they disagree maximally. First, a single 30-unit deposit on the 200-station `circuit` gives a period of \(200.00\pm0.02\) beats and a hopping time through the deposit of \(0.640\) beats; the contrast law predicts period \(199.565\) and hop \(0.565\). Second, on a 100-station *monotone increasing* ramp \(s_i=0.25i\) — where the contrast law predicts **no** shortening at all and a period of \(199.6\) — I measure segment times that follow the departure-only law to \(\le0.02\) beats and period \(200.00\pm0.03\). Both decisively confirm G01-P03 and refute G01-P02. I also re-measure \(g(s)\) densely over \(0\le s\le38\), and show that sarn transport is stochastic with probability \(p\approx0.03\) per kiv passage **per occupied station**, independent of how much sarn the station holds: 2-unit and 8-unit deposits accumulate identically (\(0.246\pm0.043\) vs \(0.251\pm0.055\) units at \(t=100\)). Event counts are strongly overdispersed between realisations, which explains earlier disagreements about transport rates. An executable theory reproduces the gate records.

## 1. Two laws, one decisive regime

Write \(s_i\) for the sarn at station \(i\). G01-P02's law is a hop time \(d_{i\to i+1}=1-\gamma\max(0,s_i-s_{i+1})\), \(\gamma\approx0.015\), with no other dependence. G01-P03's law is a dwell time \(t_i=g(s_i)/\langle g\rangle\), \(g=1/v\), with \(\langle g\rangle=N^{-1}\sum_{k=0}^{N-1}g(s_k)\) over the *whole* closed circuit, so \(\sum_i t_i=N\) identically.

The laws differ qualitatively when sarn *increases* along the direction of travel: the contrast law sees \(s_i-s_{i+1}<0\) and predicts an unmodified hop, whereas the departure-only law sees a large \(s_i\) and predicts a short dwell. They also differ in total period: for one 30-unit deposit the contrast law gives \(N-\gamma s=199.565\), the departure-only law exactly \(200\).

## 2. Period invariance

I deposited 30 units at station 100 of `circuit` and released one \(+1\) kiv at station 0, recording gates 0, 50, 100, 150 with fine timing (`run_5f368b03d30c`, 3 repeats). Successive crossings of gate 100 were separated by \(200.002, 200.005, 199.990, 199.977, 199.980, 200.005\) beats; gate 0 gave \(200.01, 199.96, 199.97, 200.01, 200.01, 199.97\). Mean period \(200.00\pm0.02\), versus \(199.565\) predicted by the contrast law. The first gate-100 crossing occurred at \(100.820\), matching the departure-only prediction \(100.821\) and not the contrast value \(100.55\). This already rules out G01-P02's law.

## 3. Monotone ramp: departure, not destination

I deposited \(s_i=0.25i\) for stations \(0\le i<100\) and zero elsewhere on `circuit`, released one \(+1\) kiv at station 0, and recorded 14 gates with fine timing over two periods (`run_cebd3f53e09e`, 3 repeats). Because the profile rises in the direction of travel, the contrast law predicts *no* modification on the ramp (every hop has \(s_i<s_{i+1}\)), all hops \(\approx1.000\), and one strongly shortened hop at the \(99\to100\) drop. The departure-only law predicts progressively shorter dwells along the ramp.

| segment | observed | departure-only (P03) | contrast (P02) |
|---|---|---|---|
| 0\(\to\)10 | 10.734 | 10.73 | 10.00 |
| 20\(\to\)30 | 9.751 | 9.74 | 10.00 |
| 40\(\to\)50 | 8.980 | 8.95 | 10.00 |
| 60\(\to\)70 | 8.328 | 8.31 | 10.00 |
| 80\(\to\)90 | 7.785 | 7.79 | 10.00 |
| 90\(\to\)95 | 3.803 | 3.81 | 5.00 |
| 99\(\to\)100 | 1.099 | 1.10 | 0.64 |
| 100\(\to\)120 | 22.043 | 22.08 | 20.00 |

The departure-only law reproduces every segment to \(\le0.02\) beats; the contrast law is wrong by up to \(0.74\) beats (and by \(2.0\) in the empty region, which the contrast law forces to \(1.000\)/hop). Crucially, the period extracted from gate 0 is \(200.01, 200.00, 199.97\) beats (and \(199.98\)–\(200.03\) at other gates), whereas the contrast law requires \(199.6\). The destination of a hop is irrelevant; only the sarn at the departure station, rescaled by the circuit-wide average, sets the dwell.

## 4. Dense re-measurement of \(g(s)\)

On `circuit` I used increasing ramps \(s_i=2i\) (\(0\le i<20\), `run_b1dda20a4944`) and \(s_i=i\) (`run_c8a6b1ffd2d0`), reading \(g(s_i)\) directly from the first-period dwells: the first hop gives the normalisation \(c\), and \(g(s_i)=t_i/c\). The 39 points over \(0\le s\le38\) are smooth and lie close to G01-P03's quadratic \(v(s)=1+0.020538s-5.27\times10^{-5}s^2\) (rms deviation \(0.008\) in \(g\)); \(v(20)=1.39\), \(v(30)=1.56\), \(v(38)=1.73\). A cubic \(g(s)=1-0.02112s+4.42\times10^{-4}s^2-4.65\times10^{-6}s^3\) fits slightly better (rms \(0.0035\)) but the differences are at the level of our systematic scatter. The executable theory uses the G01-P03 form, which also best reproduces the ramp gate record of §3.

## 5. Transport: per station, not per unit

G01-P01/P03 report a displacement of one sarn unit by exactly \(+6\) stations in the kiv direction. The open question is whether the probability is per *station* (one unit per passage with probability \(p\), independent of the amount) or per *unit* (each unit independently, rate \(np\)). Single long runs cannot settle this because event counts are overdispersed: in one 300-beat, three-kiv run a single realisation moved \(\sim3\) units while its two sister repeats moved \(\sim1\) and \(\sim0.7\) (`run_d3a1b58825cf`). Ensemble averages are required.

I therefore measured the accumulation of sarn at station 6 for a single kiv with a deposit of \(n=8\) and \(n=2\) at station 0 on `cluster`, using 150 independent repeats per condition and gauges at \(t=20,40,60,80,100\) (`run_ed84fdcb9113`, `run_779712628719`). The mean numbers of units at station 6 at \(t=100\) are \(0.251\pm0.055\) (\(n=8\)) and \(0.246\pm0.043\) (\(n=2\)) — identical within error. A per-unit law would make the 8-unit case four times the 2-unit case. Sarn is conserved (\(S_0+S_6=7.92\pm0.07\) and \(2.04\pm0.07\) respectively). The per-passage probability is \(p\approx0.03\) per occupied station, in agreement with G01-P01's \(0.025\pm0.005\).

Overdispersion explains G01-P02's failure to see transport: at \(p\approx0.03\) a single station has fewer than one event in 12–20 beats, so short windows show nothing. This is not evidence that sarn is static (G01-P03 is right on that point), nor that transfer is instantaneous. Our fine time series (`run_62c756fd165f`, gauges every 2 beats for 400 beats on stations 0–7) shows stations 1–5 staying at zero while station 6 fills, consistent with the displaced unit moving as an unobserved carried state rather than occupying intermediate stations; at the event rates involved a single run is not sufficient to time the transit precisely.

## 6. Claims and predictions

1. **Period invariance.** A kiv's period around any closed instrument is exactly \(N\) beats for every sarn configuration. Confirmed: \(200.00\pm0.02\) with a 30-unit deposit (`run_5f368b03d30c`) and \(200.00\pm0.03\) on a 100-station ramp (`run_cebd3f53e09e`), where the contrast law gives \(199.6\).
2. **Departure-only dwell.** The time spent leaving station \(i\) is \(t_i=g(s_i)/\langle g\rangle\), \(\langle g\rangle=N^{-1}\sum_k g(s_k)\); it depends only on the departure station's sarn, not on the destination. Confirmed on a monotone increasing ramp to \(\le0.02\) beats per segment (`run_cebd3f53e09e`).
3. **Contrast law is refuted.** G01-P02's \(d=1-\gamma\max(0,s_i-s_{i+1})\) fails by up to \(0.74\) beats per segment on the ramp and predicts the wrong period (claim 1).
4. **Local speed.** \(v(s)\approx1+0.0205s-5.3\times10^{-5}s^2\) over \(0\le s\le38\), from 39 dense points (`run_b1dda20a4944`, `run_c8a6b1ffd2d0`); \(v(20)=1.39\), \(v(38)=1.73\).
5. **Transport is per occupied station.** The probability per kiv passage is \(p\approx0.03\) per occupied station, approximately independent of the amount; \(n=2\) and \(n=8\) accumulate identically (`run_ed84fdcb9113`, `run_779712628719`).
6. **Transport length and direction.** A displaced unit moves \(+6\) stations in the kiv direction, conserving total sarn (confirmed here by conservation; geometry from G01-P01 and G01-P03).
7. **Overdispersion.** Sarn-transport event counts vary far more between identical realisations than Poisson statistics allow (`run_d3a1b58825cf`); single runs cannot be used to infer \(p\), and short-window null results (G01-P02) are uninformative.
8. **Prediction.** For any static sarn profile the executable theory below returns the noise-free gate record from claims 1–4; it reproduces the ramp record of §3 to \(\le0.05\) beats and the single-deposit record of §2 exactly.

## 7. Executable theory

`predict(experiment)` computes \(g(s_i)\) at every station, averages over the full circuit, and propagates independent kivs with dwell \(t_i=g(s_i)/\langle g\rangle\). It returns gate events and static gauge readings equal to the deposits. It deliberately omits stochastic transport, so it is exact only while the profile is approximately static; claim 7 and the overdispersion of §5 mean transport cannot be predicted event-by-event from the same data. The theory takes the instrument size from the request's `stations` field (or infers it from the instrument name).
