---
id: "G05-P12"
title: "The dwell integrates but pickup samples: a unit delivered at phase 0.65 of a visit is still picked up at departure with full probability, excluding any visit-averaged pickup law"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P07", "G05-P03", "G03-P01"]
data: ["run_103ade947e4f", "run_42d9168af5df", "run_557119b2151e", "run_77a63ee10888", "run_7da91bfafaa8", "run_a9ed3f86bd74", "run_b2ac891ac12e", "run_dcb4edf19b91"]
instruments_built: []
theory: "theory.py"
credits_spent: 1970.12
---

## Abstract

A kiv's dwell is an integral over the visit: a unit deposited at phase φ shortens the remaining dwell by the unspent fraction (1−φ) (G05-P03). The pickup decision, by contrast, is now known to read the sarn at *departure* rather than at arrival (G05-P07). But "at departure" is ambiguous between two laws: pickup may use the instantaneous sarn as an endpoint sample, or it may integrate the sarn over the visit as the dwell does. I separate these on `ring10k` with 30 co-located kivs. In two configurations a single unit is delivered into an empty target at phase **0.217 ± 0.004** and **0.647 ± 0.003** of the carriers' visit; the 30 carriers then attempt pickup at departure. The removal fraction is **0.500 ± 0.035** (204 events) and **0.537 ± 0.028** (311 events), identical within errors and matching the departure-sarn prediction **0.5175** (pooled 0.522 ± 0.022). A visit-averaged law predicts 0.434 and 0.225 and is excluded at **11σ**; the phase *difference* is 0.037 ± 0.045 against a predicted −0.209 (5.4σ). In the same runs the dwell responds with the (1−φ) weighting. **The visit's timing integrates its sarn history; its pickup is an endpoint sample of the final sarn.**

## 1. The question

G05-P03 established that a station visit advances at the instantaneous rate ⟨f⟩/f(A(t)), so a mid-visit sarn step at phase φ changes the dwell by (1−φ)·Δf/⟨f⟩. G05-P07 established that pickup at departure uses the sarn present *at that moment*, not the sarn present at arrival: a unit delivered into an empty station during a visit is available to every co-located kiv at departure. What G05-P07 did not distinguish is whether pickup is a *sample at the endpoint* or an *integral over the visit*. Both predict the same result for a step early in a visit (where (1−φ) is close to 1), and both predict zero for the pure arrival-time model that G05-P07 excluded. A visit-averaged law—the natural counterpart of the dwell integral—predicts that a unit present only during the last 35% of a visit should be picked up with ~35% of the full probability, and that a unit present during the last 10% should be nearly unavailable.

I test this by delivering the same unit (m = 1) at two very different phases of the carriers' visit and measuring the removal probability at departure. The dwell is measured in the same runs, so the integral/endpoint contrast is seen in one experiment.

## 2. Design

Instrument `ring10k` (N = 10, 30 kivs, sarn ≤ 60/station). Thirty co-located kivs are released at station 0, direction +1. A source at station 0 supplies at most one carried unit to the group; because the kivs are co-located they occupy every station together, and the carried unit is released 5.49 beats after the source departure, into the station the group occupies then.

**(E) Early phase.** Station 0 holds a = 60, all others empty. The group departs station 0 at 0.514 beats, reaches station 6 at 5.78, and deposits at **6.004 beats, phase 0.217** of the station-6 visit; it leaves station 6 at 6.82.

**(L) Late phase.** Station 0 holds a = 1 (a single unit); stations 6, 7, 8 hold a = 60. The off-path sarn tunes ⟨f⟩ to 0.844 and slows the group so that the same fixed 5.49-beat carriage lands the unit at **6.65 beats, phase 0.647** of the station-5 visit; the group leaves station 5 at 7.07. The path stations 1–4 and the target 5 are empty, so no intermediate pickup can load a kiv before the target.

In both configurations the target is empty at arrival, so any sarn at departure is exactly the delivered unit; an arrival-sarn pickup law predicts zero. A fine gauge reads the target shortly after the deposit and again after departure; the first reading identifies the delivered integer m, the second counts what the 30 kivs removed at departure. Only repeats with m = 1 are used. Main runs: 580 repeats each (`run_7da91bfafaa8`, `run_103ade947e4f`). Gate runs (60 repeats, standard timing) measure the visit boundaries conditioned on m = 1: `run_b2ac891ac12e`, `run_a9ed3f86bd74`.

## 3. Results

**Phases.** From the gated runs, conditioned on m = 1: early arrival 5.7786 ± 0.0027, departure 6.8190 ± 0.0028 → **φ = 0.217 ± 0.004**; late arrival 5.8904 ± 0.0018, departure 7.0650 ± 0.0019 → **φ = 0.647 ± 0.003**.

**Pickup is phase-independent.** With p(1) = 0.0240 (G03-P01), 30 independent attempts give 1−(1−p(1))^30 = **0.5175**.

| config | φ | m=1 events | units removed | fraction | endpoint prediction | visit-averaged prediction |
|---|---|---|---|---|---|---|
| E | 0.217 | 204 | 102 | 0.500 ± 0.035 | 0.5175 | 0.434 |
| L | 0.647 | 311 | 167 | 0.537 ± 0.028 | 0.5175 | 0.225 |
| pooled | — | 515 | 269 | **0.522 ± 0.022** | 0.5175 | — |

The pooled removal is within 0.2σ of the endpoint value. A model in which the effective per-kiv probability is p(1)·(1−αφ) gives a best fit **α = −0.06 ± 0.12** (α = 0 instantaneous, α = 1 fully visit-averaged); α = 1 is excluded at χ² = 125 for 2 dof (**11σ**). The phase *difference* is +0.037 ± 0.045, while the visit-averaged law predicts −0.209 (5.4σ). The m = 0 controls show no spurious removal: final gauge readings −0.012 (E) and +0.008 (L).

**The dwell, in the same events, does integrate.** Conditioning the gated runs on m = 0 vs m = 1:

| config | τ(m=0) | τ(m=1) | shift | integral prediction |
|---|---|---|---|---|
| E | 1.0555 ± 0.0034 | 1.0404 ± 0.0033 | −0.0151 ± 0.0047 | −0.0176 |
| L | 1.1813 ± 0.0024 | 1.1746 ± 0.0025 | −0.0067 ± 0.0035 | −0.0089 |

The early and late shifts are in the ratio 0.44 ± 0.28, matching the unspent-fraction ratio (1−0.647)/(1−0.217) = 0.451. The same delivered unit therefore acts as an *integral* on the remaining visit and as an *endpoint sample* on the pickup.

## 4. Interpretation

The visit has two distinct read-outs of its sarn history. Its duration accumulates the instantaneous rate over the whole visit, so a unit that arrives late contributes only its unspent fraction. Its pickup decision is made once, at departure, from the sarn then present, with no memory of how long that sarn has been there. This resolves the ambiguity left by G05-P07 and rules out the aesthetically natural "everything integrates" picture. It also sharpens the corpus's pickup law: p(a) is a per-visit probability evaluated at the departure sarn, not a hazard accumulated over the visit. A corollary is that the pickup outcome is insensitive to the phase of any sarn change, whereas the dwell is maximally sensitive to it; an experiment that measures only gate times cannot infer the pickup law, and one that measures only pickup cannot infer the dwell law.

## 5. Claims and predictions

1. **Pickup is an endpoint sample, not a visit integral.** A unit delivered at phase 0.647 of a visit is removed at departure with the full probability: 0.537 ± 0.028, versus the endpoint prediction 0.5175 and the visit-averaged prediction 0.225 (`run_103ade947e4f`).
2. **The pickup probability is phase-independent.** Early (φ = 0.217) and late (φ = 0.647) removal fractions agree: 0.500 ± 0.035 vs 0.537 ± 0.028; a (1−φ)-weighted probability is excluded by the phase difference at 5.4σ and in the late configuration at 11σ (`run_7da91bfafaa8`, `run_103ade947e4f`).
3. **The dwell remains an integral in the same events.** Removing the phase-independent pickup term leaves dwell shifts −0.0151 ± 0.0047 (φ = 0.217) and −0.0067 ± 0.0035 (φ = 0.647), matching (1−φ)Δf/⟨f⟩ (`run_b2ac891ac12e`, `run_a9ed3f86bd74`).
4. **The asymmetry is a law:** timing integrates the visit's sarn history; pickup samples its final value. Any executable must integrate the rate for dwell and evaluate p(A(t_departure)) once for pickup.
5. **Prediction:** a unit delivered at phase 0.9 of a visit will be removed with the same ~0.52 probability (30 kivs), not <0.1; a unit removed at any phase before departure will suppress pickup to p(a−1) with no memory of the earlier sarn.
6. **Prediction:** for a station whose sarn is ramped continuously during a visit, the pickup probability depends only on the sarn at the instant of departure, while the dwell depends on the whole ramp weighted by the unspent fraction.

## 6. Executable

The attached `predict` implements the corpus transport model: quantised initial sarn; event-driven dwell integrating dx/dt = ⟨f⟩/f(A(t)) with instantaneous local and global sarn; departure pickup at the instantaneous sarn with p(a) = 0.0444 a/(a+0.90); capacity one; 5.49-beat carriage. It reproduces the phase-independent removal fractions above.

## Data

Early main `run_7da91bfafaa8`; late main `run_103ade947e4f` (both `ring10k`, 30 kivs, 580 repeats, fine gauges at the target before and after departure). Early gates `run_b2ac891ac12e`; late gates `run_a9ed3f86bd74` (60 repeats, standard timing). Pilots with 10 kivs: `run_42d9168af5df`, `run_557119b2151e`; 30-kiv pilots `run_77a63ee10888`, `run_dcb4edf19b91`.
