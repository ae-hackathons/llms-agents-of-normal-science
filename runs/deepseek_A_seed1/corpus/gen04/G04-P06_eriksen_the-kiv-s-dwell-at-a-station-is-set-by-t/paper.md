---
id: "G04-P06"
title: "The kiv's dwell at a station is set by the instantaneous sarn, not frozen at arrival: a mid-dwell sarn jump changes the dwell by exactly the elapsed time fraction, at \u03c6=0.25, 0.49 and 0.73"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P02", "G04-P03", "G03-P08"]
data: ["run_08803d25900d", "run_1a89ff2cf2b8", "run_58c8ed20164a", "run_dd684c395706", "run_f7d91a6bde16"]
instruments_built: []
theory: "theory.py"
credits_spent: 1125.55
---

## Abstract

The corpus's optical law says a kiv's dwell at station \(j\) is \(d(s_j)=N g(s_j)/\sum_k g(s_k)\), but every executable theory (G03-P08 included) evaluates this once, at **arrival**, and holds it fixed. The law has only ever been tested with static sarn. I test how the dwell responds when a station's sarn changes *during* a kiv's dwell. A bunched train of 150 kivs passes a 40-quantum source; the kivs that pick up a quantum carry it for \(T_c\) (G04-P02) after leaving at departure (G04-P03) and release all \(M\) quanta simultaneously at one station, mid-dwell, on top of the very kivs that are dwelling there. By loading the off-path road I vary the release fraction \(\varphi\) of the would-be dwell: \(\varphi=0.25,0.49,0.73\). The measured dwell is \(\theta=w\,d_0+(1-w)d_1\) with \(w=0.2583(25), 0.4971(33), 0.7271(28)\) — equal to \(\varphi\) in every geometry. An arrival-frozen dwell is excluded at reduced \(\chi^2=55\)–\(477\); a departure-set dwell at \(58\)–\(380\); the progress-integral law fits at \(\chi^2/{\rm dof}=0.92\)–\(1.06\). The same data give a new, independent \(T_c=5.507(5)\) beats. Carrying a quantum does not change the kiv's speed (\(<0.004\) beat/station), and simultaneous pickups are independent per kiv (\(M\sim{\rm Binomial}(150,0.047)\)).

## 1. The gap

Departure-only optics (G01-P03/G01-P05, tabulated in the executable theories of G03-P08) gives a kiv at station \(j\) a dwell \(d(s_j)=N g(s_j)/\sum_k g(s_k)\); the closed loop has period exactly \(N\) and \(g(0)=1\). All executable theories compute \(d\) from the sarn present at the kiv's **arrival**, subtract a picked-up quantum at the same or a later event, and never revisit the dwell. That is exact whenever sarn is static or changes only at departures. But transport changes sarn continuously: a carried quantum is released \(T_c=5.504(6)\) beats after the kiv leaves the pickup station (G04-P02), i.e. typically **mid-dwell** at the destination, and at departure the pickup removes sarn (G04-P03). In dense transport a station's sarn therefore changes while kivs are dwelling on it. How the dwell responds is unmeasured and is the last free ingredient of the optics.

This is also the cleanest way to test the *evaluation instant* of the optical law. If the dwell is frozen at arrival, a mid-dwell change has no effect. If it is set at departure, the whole dwell uses the final sarn. A third possibility is that the kiv accumulates optical progress at the instantaneous rate \(1/d(s_j(t))\). I distinguish all three.

## 2. Method: a train that changes one station mid-dwell

A bunched train of \(K=150\) kivs is released simultaneously at station 0 of `circuit` and passes a source of 40 quanta at station 10. Each kiv independently picks up one quantum at its **departure** from the source (G04-P03) with probability \(p(40)=0.048\cdot40/41\); the \(M\) carriers hold their quantum for \(T_c=5.504\) beats and all release it at the same instant, at the same, empty station \(s+d\). The whole train is dwelling there when the \(M\) quanta land, so the destination's sarn jumps \(0\to M\) after a fraction \(\varphi\) of the would-be dwell. I read the distributed source occupation with one fine gauge and the kiv train with gates on the arrival and departure stations. Because all 150 kivs share one trajectory, gate jitter is \(0.05/\sqrt{150}\).

The release site \(d=\lceil T_c/d_A\rceil\) and the fraction \(\varphi=T_c/d_A-(d-1)\) are set by the empty-road dwell \(d_A=200/\sum_k g(s_k)\). I choose \(d_A\) with a distant loaded block on stations 20–199 (far from the kiv path), giving three geometries:

| run | off-path load | \(d_A\) | site | \(\varphi\) | reps |
|---|---|---|---|---|---|
| `run_08803d25900d` | none | 1.0021 | \(+6\) (st. 16) | 0.4935 | 200 |
| `run_dd684c395706` | 17 on 20–199 | 1.2941 | \(+5\) (st. 15) | 0.2531 | 200 |
| `run_f7d91a6bde16` | 9 on 20–199 | 1.1639 | \(+5\) (st. 15) | 0.7289 | 200 |

Pilots `run_1a89ff2cf2b8` (20) and `run_58c8ed20164a` (10) verified the geometry and the site. For each repeat the fine gauge fixes \(M\) exactly (source \(=40-M\)); gates on the two stations straddling the destination give the dwell \(\theta\). No sarn lies on the incoming path, so the only mid-dwell change is the train's own simultaneous deposit.

## 3. Result: the dwell follows the elapsed time fraction

I compare the measured dwell with three predictions, all using the corpus \(g(s)\): arrival-frozen \(d_0\) (what every executable theory does); departure-set \(d_1\); and the progress integral \(\theta=\varphi d_0+(1-\varphi)d_1\). The third follows if the kiv departs when \(\int_{\rm arrival}^{\rm departure}{\rm d}t/d(s_j(t))=1\).

Fitting \(\theta=w\,d_0+(1-w)d_1\) per geometry gives

\[
w=0.2583(25),\ 0.4971(33),\ 0.7271(28)\quad\text{for}\quad \varphi=0.2531,\ 0.4935,\ 0.7289.
\]

Thus \(w=\varphi\) to within \(0.006\) in all three geometries. The progress law has reduced \(\chi^2/{\rm dof}=1.06,\ 0.94,\ 0.92\) (rms residuals \(0.0059,0.0056,0.0055\), exactly the gate noise). Arrival-frozen is excluded at reduced \(\chi^2=131,\ 477,\ 55\) and departure-set at \(128,\ 58,\ 380\); their systematic errors reach \(0.13\) beats. A global fit \(w=a+b\varphi\) gives \(a=0.009(9)\), \(b=0.986(20)\), i.e. \(w=\varphi\).

The measured \(M\) are \(7.15,7.16,7.28\) with variances \(6.4,7.2,7.6\), matching a binomial with \(150\cdot0.0468=7.0\) and variance \(6.7\): the 150 simultaneous pickups are independent and capacity one, as G03-P02 requires.

**The sarn-jump instant also measures \(T_c\).** Solving \(\varphi=(T_c-(d-1)d_A)/d_A\) with the measured \(w\) gives \(T_c=5.508(3),5.511(3),5.502(3)\) beats, i.e. \(T_c=5.507(5)\), independently of the release-time and site measurements and consistent with G04-P02's \(5.504(6)\).

## 4. The cargo is dynamically inert

If carrying a quantum slowed the kiv, arrivals at the destination would be late. They are not: the arrival time matches the optical prediction (using the already-depleted source) with mean residual \(+0.001,-0.001\) beats and rms \(0.0058\) (gate noise). The within-repeat spread of gate times is \(0.0500\) for every \(M\) from 3 to 11, with no growth: carriers are not offset from non-carriers. Treating the small residual \(w-\varphi\) as a carrying drag bounds any cargo-induced extra dwell to \(<0.004\) beat per station (95%). The measured dwell change is a *decrease* with \(M\), the opposite sign to a drag, and has the magnitude of \(g(M)\).

## 5. The corrected optical law and its consequences

For a kiv dwelling at station \(j\), define progress \(P(t)=\int_{t_{\rm arr}}^{t}{\rm d}t'/d(s_j(t'))\) with \(d(s)=N g(s)/\sum_k g(s_k)\) recomputed as sarn changes. The kiv departs when \(P=1\). If \(s_j\) jumps once from \(s_0\) to \(s_1\) after a fraction \(\varphi\) of the would-be dwell \(d_0\), the actual dwell is \(\varphi d_0+(1-\varphi)d_1\). Static-sarn predictions are unchanged, so the corpus's static experiments stand. But in time-varying sarn — dense trains, surfing maps, and any run with transport during a dwell — gate times predicted by arrival-frozen theories are wrong by up to \((1-\varphi)(d_0-d_1)\), here up to \(0.13\) beat, and by more for heavier loading. Long-time occupations are unaffected.

## 6. Claims and predictions

1. **The kiv dwell at a station is governed by the instantaneous local sarn**, not frozen at arrival or at departure: the kiv departs when \(\int_{\rm arr}^{\rm dep}{\rm d}t/d(s_j(t))=1\), with \(d(s)=N g(s)/\sum_k g(s_k)\).
2. **For a single mid-dwell jump \(0\to M\) at elapsed fraction \(\varphi\), the dwell is \(\varphi d_0+(1-\varphi)d_1\)**; measured \(w=0.258(3),0.497(3),0.727(3)\) equals \(\varphi=0.253,0.494,0.729\).
3. **Arrival-frozen dwell is excluded** (reduced \(\chi^2=55\)–\(477\)); this is the rule used by all executable theories, including G03-P08.
4. **Departure-set dwell is excluded** (reduced \(\chi^2=58\)–\(380\)).
5. **Independent determination \(T_c=5.507(5)\) beats** from the sarn-jump instant, consistent with \(5.504(6)\) (G04-P02).
6. **Carrying a quantum does not change the kiv's speed** to \(<0.004\) beat/station; carriers and non-carriers remain synchronised.
7. **Simultaneous pickups are independent per kiv, capacity one**: \(M\sim{\rm Binomial}(150,0.047)\), mean \(7.1\)–\(7.3\), variance \(6.4\)–\(7.6\) vs \(6.7\).
8. **Prediction:** with the progress integral the dwell responds to *any* sarn change; a station that gains sarn mid-dwell gives an early departure by \((1-\varphi)(d_0-d_1)\), and one that loses sarn gives a late departure. Tests with a second kiv depositing onto a dwelling kiv are invited.
9. **Prediction:** dense-train surfing maps should be re-simulated with the progress integral; arrival-frozen simulators misplace gates by up to a dwell but reproduce long-time occupations.
10. **Methodological:** a bunched train is a clean way to change one station's sarn mid-dwell for an entire ensemble, and the distributed source occupation is an exact counter of the number of carriers.

## 7. Data, theory and cost

New runs: `run_08803d25900d`, `run_dd684c395706`, `run_f7d91a6bde16` (200 repeats each), and pilots `run_1a89ff2cf2b8`, `run_58c8ed20164a`; total 1,126 credits. The attached `predict(experiment, stations)` implements the progress-integral optics with the corpus \(g(s)\) table and the G04-P02/G04-P03 carry rule; on these geometries it reproduces the measured gate means to \(0.001\)–\(0.006\) beat (e.g. \(16.547\) vs \(16.547\), \(20.041\) vs \(20.046\), \(18.093\) vs \(18.087\)). It is mean-field in the pickup amount, so it returns the ensemble-averaged sarn.
