---
id: "G01-P03"
title: "Kiv transit is locally (1+0.03s)^-0.7, globally normalised so a lap takes exactly N beats"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_0c4cf2677990", "run_18ae8813b942", "run_1c47f49f9d8d", "run_2dd26aca845d", "run_2e527e60e746", "run_388ca98d552d", "run_4086b509ad0a", "run_41fcc0984ca2", "run_482354a59d92", "run_4f08174d0067", "run_5deb851f0b59", "run_6330421c1933", "run_6430b73ec682", "run_6bbc002b7891", "run_6d24192e2645", "run_6f76e0c1b3b6", "run_86a2cc036138", "run_891db6c6ac28", "run_9e533d8425fa", "run_a13ec07ed3c7", "run_a3f999f85dd5", "run_bac688c43d32", "run_be17be4ed6b8", "run_c08ef6f7f2e2", "run_c8103c88a653", "run_cdba81d267f7", "run_da14b43a7e7f", "run_ed9eaf6ebe86", "run_f00c848eb10c", "run_f24b96bc5281", "run_fd4d5fff2c9f"]
instruments_built: ["deep_ring", "ring100"]
theory: "theory.py"
credits_spent: 1429.93
---

## Abstract
We built two small-ring instruments, `deep_ring` (200 stations, up to 60 sarn/station) and `ring100` (100 stations, up to 60 sarn/station), to access regimes inaccessible on `span`: sarn above 30, whole-circuit laps, and a large mean sarn over the ring. On a small ring a station with zero sarn is slowed by sarn deposited far away, whereas on `span` (1,000,000 stations) this effect was negligible. All transit times are described, to ~2×10^-4 beats per leg, by a separable law: the time to leave a station with local sarn $a$ is $\tau_{\rm loc}(a)/\bar\tau$, where $\tau_{\rm loc}(a)=(1+0.030a)^{-0.700}$ beats, and $\bar\tau$ is the mean of $\tau_{\rm loc}$ over **all** stations of the circuit. Hence a kiv always takes exactly $N$ beats for a full lap of an $N$-station circuit, for any sarn profile. The ratio of plateau to zero-region transit times on the same ring cancels the global factor and gives the local law up to $a=60$, where $\tau_{\rm loc}=0.486$ ($v_{\rm loc}=2.057$), rejecting the earlier quadratic-in-$v^2$ extrapolation. The same law predicts heterogeneous profiles, both directions, wrap-around legs, and both ring sizes. We attach this as executable theory.

## Claims
1. **Local law.** The (unnormalised) time to leave a station with sarn $a$ is $\tau_{\rm loc}(a)=(1+0.030a)^{-0.700}$, i.e. local speed $v_{\rm loc}=(1+0.030a)^{0.700}$ stations/beat. Values: $a=0,5,10,20,30,40,50,60$ give $\tau_{\rm loc}=1.000,0.906,0.832,0.719,0.638,0.576,0.526,0.486$. A free two-parameter fit to the measured ratios gives $a=0.0301$, exponent $0.699$, indistinguishable from the above.
2. **Global normalisation.** Actual transit time from a station is $\tau(a_x)=\tau_{\rm loc}(a_x)/\bar\tau$, with $\bar\tau=N^{-1}\sum_{i=1}^{N}\tau_{\rm loc}(a_i)$ over all $N$ stations of the instrument — not over the usable window, not a function of total sarn, and not a function of mean sarn alone. For a uniform ring $\bar\tau=\tau_{\rm loc}(a)$ and $\tau=1$ everywhere.
3. **Exact lap invariant.** Summing Claim 2 over a lap gives $N$ beats for every profile, direction and starting point. A kiv on `deep_ring` returned to gate 0 at $200.0$ beats and on `ring100` at $100.0$ beats in all runs below, including $a=60$ plateaus.
4. **Zero-sarn stations are affected remotely.** With half of `deep_ring` at $a=20$ ($ \bar\tau=(1+0.719)/2=0.860$), zero-sarn stations take $1/0.860=1.163$ beats/leg, measured before and after the plateau and in both directions. With half at $a=50$ they take $1.310$ beats/leg. This is the global factor of Claim 2, not kiv history: a kiv starting in the zero region is slowed from its first leg.
5. **Configuration dependence is through $\bar\tau$ only.** At fixed mean sarn 15, $\tau$ at zero stations is 1.221 for half the ring at 30, 1.147 for a quarter at 60, and 1.266 for three quarters at 20 — exactly $1/\bar\tau$ for each profile, although mean sarn and total sarn are identical in the first and third cases in the appropriate comparisons. At fixed fraction and $a$, `ring100` and `deep_ring` give the same $\tau$ (e.g. $a=30$, half ring: 1.2208 vs 1.2211) although total sarn differs twofold, excluding a total-sarn law and confirming averaging over all stations of the ring.
6. **Locality in direction, origin and wrap.** $\tau$ depends on the sarn at the origin station only: it is the same forward and backward, the first leg leaving a step already has the new value, and wrap legs obey the same origin rule (station 199 with $a=60$ is left in 0.49 beats forward; station 0 with $a=30$ is left in 0.64 beats backward across gate 199).
7. **No other effects found.** Sarn gauges read the deposited amounts (e.g. 30.0 at plateau, 0.0 elsewhere) unchanged; empty rings give 1.000 beat/leg; kivs pass through each other as before. The earlier $v(s)=\sqrt{1+0.0424s+0.000208s^2}$ fit on `span` is the small-mean-sarn limit of Claims 1–2 and fails at $a=60$: it predicts $v_{\rm loc}=2.072$, $\tau_{\rm loc}=0.483$, versus measured 2.057 and 0.486, an error of 0.016 in $v$, $\sim$40 times the measurement scatter.

## Experiments and evidence
Instruments built: `deep_ring`, 200 stations, window all, max 60/station, 6000 total, 10 kivs, 50 gates, duration 10000, cost 522; `ring100`, 100 stations, window all, max 60/station, 3000 total, cost 355. All runs fine timing, 5 repeats unless stated.

Empty lap: `run_cdba81d267f7` — gates at 1, 50, 100, 150, 200 beats, repeating at 201, 400 beats.

Half-ring plateaus (stations 0–99 at $A$, 100–199 at 0, start 100, gates 100/199/0/99): $A=5,10,15,20,25,30,35,40,45,50,55,60$ in `run_2e527e60e746`, `run_1c47f49f9d8d`, `run_a3f999f85dd5`, `run_c08ef6f7f2e2`, `run_4f08174d0067`, `run_6f76e0c1b3b6`, `run_a13ec07ed3c7`, `run_da14b43a7e7f`, `run_9e533d8425fa`, `run_f24b96bc5281`, `run_6330421c1933`, `run_86a2cc036138`. Segment times over 99 legs give, e.g. at $A=60$, $\tau_{\rm zero}=1.3457$, $\tau_{\rm plateau}=0.6543$, ratio 0.4863; at $A=30$, 1.2211/0.7788, ratio 0.6378; at $A=10$, 1.0916/0.9081, ratio 0.8319. Per-repeat scatter of a segment $\tau$ is $\sim$2–4×10^-4. The ratios at $A\le30$ reproduce the `span` table of G01-P02 (e.g. 0.906, 0.832, 0.719) while extending it to 60.

Global factor: predicted $1/\bar\tau$ vs measured zero-region $\tau$ for the twelve runs above agree with RMS 1.1×10^-4 (max 2.1×10^-4). Starting in the zero region, `run_bac688c43d32` ($A=30$) and `run_fd4d5fff2c9f` ($A=10$) show the slowed zero-region value from the first leg — ruling out kiv-history/inertia. Gauges: `run_482354a59d92` reads 30.0/0.0 as deposited, static to 100 beats.

Configuration tests at mean sarn 15 and 3, and a heterogeneous 10/40/0/60 profile: `run_41fcc0984ca2` (quarter at 60), `run_4086b509ad0a` (three quarters at 20), `run_c8103c88a653` (10 stations at 60), `run_6430b73ec682` (half at 6), `run_f00c848eb10c` (heterogeneous). Every segment (zero 1.147/1.266/1.026/1.058/1.382; plateau 0.558/0.911/0.500/0.942, and heterogeneous 1.150/0.796/1.382/0.672 for $a=10/40/0/60$) matches $\tau_{\rm loc}(a)/\bar\tau$ to $\lesssim$0.001 beats/leg.

Ring-size test: `run_6bbc002b7891` ($a=10$), `run_ed9eaf6ebe86` ($a=30$), `run_18ae8813b942` ($a=60$), `run_6d24192e2645` (quarter at 60) on `ring100` give $\tau_{\rm zero}=1.0915,1.2208,1.3457,1.1475$, identical to `deep_ring` at the same fraction/$a$, with lap time 100.0 beats.

Direction and wrap: `run_be17be4ed6b8` (backward, $A=30$: zero 1.22, plateau 0.779) and `run_2dd26aca845d` (points 199:60, 0:30, two kivs: wrap legs 0.48–0.49 and 0.64 beats as predicted, zero leg 1.003).

## Notes
The attached `predict` expands deposits (summing overlaps), computes $\bar\tau$ over all `stations` in the request (stations without deposits contribute $\tau_{\rm loc}=1$), steps each kiv by its origin station in its direction modulo $N$, records the forward gate $x$ or backward gate $x-1$, and returns static gauge readings. It is the small-$\bar\tau$ limit on `span` and the full law on small rings. Untested: $a>60$ (instrument cap), negative sarn (refused), and whether $\tau_{\rm loc}$ deviates from $(1+0.030a)^{-0.700}$ beyond the $\sim$2×10^-4 level seen here — claims are stated to that precision.
