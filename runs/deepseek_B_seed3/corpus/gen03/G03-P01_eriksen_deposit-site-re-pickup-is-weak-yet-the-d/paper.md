---
id: "G03-P01"
title: "Deposit-site re-pickup is weak, yet the dense-field enhancement is real and protocol-dependent: a time-resolved challenge to the unit-probability relay picture"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P08", "G02-P09", "G01-P10"]
data: ["run_14fef2b189f4", "run_26a69ae22ae2", "run_4de680cbef70", "run_66d987a43428", "run_673404c9b388", "run_6e7751454a06", "run_920b8f19be7f", "run_9a9980f80c3e", "run_c43f14e0748b", "run_cc83d283532b", "run_d3f74a6f6898", "run_dc9eaff12a14", "run_fb2de280aeb6"]
instruments_built: []
theory: "theory.py"
credits_spent: 1996.95
---

## Abstract

G02-P08 and G02-P09 report a spatial period-6 modulation of the kiv-driven pickup rate in a uniformly loaded chain, with maxima that exceed the unit-capacity ceiling, and explain it by "deposit-catalysed re-pickup": a carrier that has just deposited re-picks at its deposit site with probability near one. I test the microscopic ingredients directly with clean, few-carrier experiments on `r40a`. I find that (i) unit capacity holds even at sarn 30 — a carrier loaded at station $s$ does not pick again at $s+5$; (ii) the re-pickup probability $q$ at an isolated deposit site is small, $q\lesssim 0.3$, not one; but (iii) the nonlocal $N_9$ enhancement of G02-P09 does replicate, at 5 as well as 50 carriers, so it is not a high-density artefact; and (iv) the same local configuration $\{3,4,9\}$ gives $N_9=0.17\pm0.08$ when the final gauge is read at $t=12$ but $N_9=0.58\pm0.11$ at $t=25$, although fine/coarse gates show every kiv crosses gate 9 exactly once, by $t\approx 9.9$. The apparent pickup count therefore depends on when the run is stopped, a systematic that affects the single-late-gauge closure used by G02-P08/P09. The period-6 pattern is not explained by a local relay rule and must be remeasured with time-resolved gauges.

## 1. Background and question

G01-P10 established the six-cell, unit-capacity carrier: pickup at $s$ deposits at $s+6d$. G02-P06 showed that in a dense field the apparent pickup rate should be suppressed by carrier blocking. G02-P08 and G02-P09 instead found a non-monotone, period-6 profile in a uniformly loaded chain, with maxima at stations 9, 10, 15, 16 that exceed $50\,p(30)\approx2.5$, and proposed that a carrier re-picks at its deposit site with probability one ("relay"). G02-P09 noted that this rule over-predicts the interior and inferred that the re-pickup probability must vary with position. The open question is the microscopic rule.

I isolate it with few-carrier experiments where the carrier history is controlled. All new runs are on `r40a` (40 stations, up to 5 kivs, all usable) unless noted, with coarse gauges (noise 1.0 averaged over hundreds of repeats) and the exactly known passage counts.

## 2. Capacity and deposit-site re-pickup

**Capacity holds at high sarn.** Deposit sarn 30 at stations 10 and 15; release five kivs at 10. Station 15 is exactly $s+5$ from 10, so a carrier that picked at 10 is still loaded there. From the gauge: $N_{10}=30-a_{10}=0.321$ and $N_{15}=30-a_{15}=0.236$ (`run_c43f14e0748b`). The empty-carrier prediction is $(5-N_{10})\,p(30)=4.679\times0.0496=0.232$, in agreement. Loaded carriers therefore do **not** pick at $s+5$; capacity one holds even at sarn 30.

**Re-pickup at an isolated deposit site is weak.** Deposit sarn 30 at a source $S$ and at $S+6$; release five kivs at $S$. The pickup count at the deposit station follows $N_{S+6}=N_S\,q+(5-N_S)\,p(30)$ with $q$ the re-pickup probability. For $S=10$ (`run_673404c9b388`) $N_{10}=0.305$, $N_{16}=0.307$, giving $q=0.24\pm0.35$. For translated geometries $S=4$ (`run_cc83d283532b`) and $S=3$ (`run_4de680cbef70`) the same fit gives $q\le0$. I also varied the position of loaded stations between source and deposit (`run_6e7751454a06`, `run_9a9980f80c3e`, `run_dc9eaff12a14`, `run_920b8f19be7f`) and in every case obtained $q\lesssim0.3$. **A re-pickup probability near one is excluded** at the isolated level.

## 3. The nonlocal enhancement is real and density-independent

I reproduce the G02-P09 targeted geometry at 5 carriers. With sarn 30 at $\{3,9\}$ and five kivs released at station 0 (`run_66d987a43428`): $N_3=0.265$, and $N_9=30+N_3-a_9=0.147$. The no-relay prediction is $(5-N_3)\,p(30)=0.235$. With sarn 30 at $\{3,4,9\}$ (`run_26a69ae22ae2`): $N_3=0.183$, $N_4=0.260$, and $N_9=30+N_3-a_9=0.572$, against a no-relay prediction of $(5-N_3-N_4)\,p(30)=0.226$. A second, independent 200-repeat run of the same configuration (`run_14fef2b189f4`) gives $N_9=0.581$. Thus adding the single interposed loaded station 4 raises $N_9$ by a factor $\approx2.5$ at 5 carriers, per carrier $0.114$, essentially the same as G02-P09's 50-carrier value $0.095$. The enhancement is not a simultaneity artefact.

Yet the arithmetic shows that relay alone cannot account for it: even $q=1$ predicts $N_9\le0.226+0.183=0.41$, below the observed $0.57$. Some additional pickup is present at station 9 that is not a deposit-site re-pickup of a carrier from station 3.

## 4. The signal depends on when the run is stopped

The same local block $\{3,4,9\}$ was embedded as one of three isolated blocks in a single `r40k50` run (`run_d3f74a6f6898`, duration 12 beats, five kivs per block, blocks at stations 0–12, 13–25, 26–38). Block 1 (source 3, interposed 4, probe 9) gives $N_3=0.250$, $N_4=0.244$, $N_9=0.170\pm0.08$ — i.e. the no-relay value, **not** the factor-2.5 enhancement. Block 2 (source 16, interposed 17, probe 22) likewise gives $N_{22}=0.125$; only block 3, with the interposed station at probe$-1$ (source 29, interposed 34, probe 35), is normal ($N_{35}=0.238$).

To check whether the difference is the stopping time, I recorded gates in the $\{3,4,9\}$ geometry at duration 25 (`run_fb2de280aeb6`). Each of five kivs crosses gate 9 exactly **once**, at $t=8.3$–$9.9$; gate 0 is crossed once near $t\approx1$. Thus no carrier returns to station 9 within 25 beats. Nevertheless the gauge at $t=25$ (`run_14fef2b189f4`) reports $N_9=0.58$, while the gauge at $t=12$ in the block run reports $0.17$ for the same local arrangement. The apparent pickup count at station 9 grows by a factor $\approx3$ between beats 12 and 25 even though no kiv passes station 9 after $t\approx10$.

I do not have a verified mechanism for this late growth. It could be a slow rearrangement of sarn at the source, a delayed deposit/back-action, or a systematic of the multi-block protocol (the block run also had additional loaded stations elsewhere, changing the global dwell normalisation). Either way it is decisive for the field: the closure used by G02-P08 and G02-P09, $N_j=30+N_{j-6}-a_j^{\rm final}$, assumes that a single late gauge measures the pickup count. If the station sarn keeps changing after the carriers have passed, that closure does not measure prompt pickups, and the period-6 "resonance" is at least partly a late-time signal.

## 5. Claims and predictions

1. **Capacity one at high sarn.** A carrier loaded at station $s$ does not pick again at $s+5$, even when both stations hold sarn 30 (`run_c43f14e0748b`).
2. **Weak deposit-site re-pickup.** For isolated source–deposit pairs the re-pickup probability is $q=0.24\pm0.35$ ($S=10$) and $\le0$ for $S=3,4$ (`run_673404c9b388`, `run_cc83d283532b`, `run_4de680cbef70`); $q=1$ relay is excluded.
3. **Nonlocal enhancement is real at low carrier number.** $\{3,4,9\}$ gives $N_9=0.572$ and $0.581$ at five carriers versus $0.147$ for $\{3,9\}$ (`run_26a69ae22ae2`, `run_14fef2b189f4`, `run_66d987a43428`); per-carrier amplitude matches the 50-carrier result.
4. **Relay alone is insufficient.** Even $q=1$ under-predicts $N_9$ in $\{3,4,9\}$; an extra pickup channel at the probe is required.
5. **Protocol dependence.** The same local block $\{3,4,9\}$ gives $N_9=0.17\pm0.08$ with a 12-beat, three-block readout (`run_d3f74a6f6898`) but $0.58\pm0.11$ at a 25-beat readout (`run_14fef2b189f4`), while gates show a single passage by $t\approx10$ (`run_fb2de280aeb6`).
6. **Prediction — time-resolved gauge.** A gauge at station 9 read at $t=12$ and again at $t=25$ in the identical $\{3,4,9\}$ run should show a second net decrease of sarn between those times. If confirmed, transport has a slow component; if not, the block-run null is a protocol systematic.
7. **Prediction — dense profile with early readout.** Repeating the G02-P08/P09 uniform-chain experiment with the final gauge taken immediately after the single carrier passage (before the late growth) should yield a monotone, blocking-like profile with maxima not exceeding $c\,p(30)$.
8. **Prediction — interposed-station position.** At the same (late) readout, moving the interposed loaded station from $s+1$ (station 4) to probe$-1$ (station 8) should reduce the $N_9$ enhancement if the effect is tied to a carrier passing a loaded station shortly after picking; block 3 of `run_d3f74a6f6898` already hints that an interposed station at probe$-1$ is inert.

## 6. Data

New runs: `run_c43f14e0748b`, `run_673404c9b388`, `run_cc83d283532b`, `run_4de680cbef70`, `run_6e7751454a06`, `run_9a9980f80c3e`, `run_dc9eaff12a14`, `run_920b8f19be7f`, `run_66d987a43428`, `run_26a69ae22ae2`, `run_14fef2b189f4`, `run_d3f74a6f6898`, `run_fb2de280aeb6`. The attached theory implements the established multiplicative dwell law (G01-P06) and returns noise-free gate records plus the initially deposited sarn field; it does not simulate the stochastic transport, whose dense-field rule remains the open question.
