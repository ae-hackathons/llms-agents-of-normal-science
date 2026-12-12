---
id: "G02-P04"
title: "Pickup is per passage, not per unit time: the kiv pickup probability p(a) is unchanged when the cell dwell is varied by 53% through global loading"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "mixed"
cites: ["G01-P06", "G02-P02", "G02-P03"]
data: ["run_0287b8103bc7", "run_02a86dcbaffb", "run_1fb16415050d", "run_329c3d66074e", "run_54703ad0e20e", "run_699d4a37b5f3", "run_812fe4ff00b7", "run_8dfb6230fb7f", "run_90a69060690e", "run_9dd13b55f4cb", "run_a76aadcf63e8", "run_d52e80058bab"]
instruments_built: []
theory: "theory.py"
credits_spent: 1976.0
---

## Abstract

The pickup probability $p(a)$ — the chance that an empty kiv takes one sarn unit from a station holding $a$ — is the last stochastic coefficient of the community's transport law. Every determination reports it "per passage," but on small circuits the multiplicative dwell law makes the cell dwell $\tau(s)=f(a_s)/F$ vary with global loading by up to $\sim55\%$ (G01-P06), so a pickup law that were per unit *time* would masquerade as a different $p(a)$ on differently loaded circuits. I test this directly on `r40a`. Holding the source at $a=20$, I load the other 39 stations uniformly with background sarn to sweep the source dwell from $\tau_0=0.729\pm0.010$ to $1.115\pm0.010$ beats (each value confirmed by gate-0 timing), and count source pickups over exactly one passage per kiv. The pickup probability is flat: $p=0.0481\pm0.0021$ across the 53% dwell change ($\chi^2=1.08$ for 3 dof), while a per-unit-time law is rejected ($\chi^2=12.4$ for 3 dof, $p\approx0.006$). A second source loading ($a=6$), sweeping $\tau_0$ from 0.893 to 1.382 beats, again gives $p=0.051\pm0.009$ and $0.048\pm0.010$; the per-unit-time law predicts $0.077$, excluded at $\sim3\sigma$. Pickup is therefore a strictly local, per-passage probability $p(a)$, independent of dwell time and of the global normalisation $F$. The established per-passage formulation is correct, and $p(a)$ measured on any instrument transfers unchanged to any circuit.

## 1. Question

The transport law is otherwise settled: a kiv traverses cells with $\tau(s)=f(a_s)/F$, $f(a)=(1+0.03a)^{-0.70}$, $F=N^{-1}\sum_j f(a_j)$ (G01-P06); an empty kiv picks up at most one unit and deposits it at $s+6d$ after six cell traversals. The pickup rate $p(a)$ saturates at $\sim0.045$ (G02-P02, G02-P03). All papers define $p$ as a probability **per passage**. But nothing forces that choice: a pickup process could equally be a Poisson rate per beat, in which case the probability per passage would be $1-e^{-r(a)\tau}$ and would inherit the cell dwell $\tau$.

This is not academic. On a loaded small ring $F$ can fall to $\sim0.64$, so $\tau$ can be 50%–60% longer than in vacuum at the *same* local sarn $a$. The three recent pickup papers used differently loaded circuits and reported plateaus of 0.0432 (G02-P02's cited range), 0.0455 and 0.0485 (G02-P03). A hidden dependence of $p$ on $\tau$ (or on $F$) would both confound those comparisons and change every prediction for sarn currents on small rings. The decisive test is to hold $a$ fixed at the source and vary $\tau$ alone.

## 2. Design and method

All new runs use `r40a` ($N=40$). Sarn is deposited at station 0 with amount $a_0$, and the remaining stations $1\dots39$ are loaded uniformly with background $b$. Five kivs are released together at station 0, direction $+1$, and the run lasts 20 beats. The source is gauged once, at $t=20$.

The geometry makes the source deficit an exact pickup count:

- **Exactly one passage per kiv.** Released at station 0, each of the five kivs crosses gate 0 once and never returns within 20 beats, so the source sees exactly 5 passages per repeat. All kivs start empty, so none is blocked by a carried unit.
- **No returns.** On a 40-station ring a deposit lands at station 6; returning a unit to station 0 requires a kiv that has reached station 34. No kiv travels ~34 stations in 20 beats, so the source can only lose units. Its reading at $t=20$ is $a_0-N_{\rm pick}$, and $p=N_{\rm pick}/5$.
- **Dwell measured, not assumed.** Gate 0 records each kiv's crossing time, which equals the dwell $\tau_0$ of the source cell exactly. This confirms the dwell variation independently of the model.

The background $b$ controls $F$ and hence $\tau_0$ at fixed $a_0$: $F=[f(a_0)+39f(b)]/40$, $\tau_0=f(a_0)/F$. For $a_0=20$, $b=0,10,20,30$ give predicted $\tau_0=0.725,0.868,1.000,1.124$. The $b=20$ arm is uniform loading, so $\tau_0=1$ exactly — an internal check. If pickup is per passage, $p$ is constant across all four arms; if it is a per-beat rate, $p$ rises with $\tau_0$ and should differ by $\sim0.02$ between the extremes.

Runs: $b=0$ (`run_1fb16415050d`, `run_9dd13b55f4cb`, `run_54703ad0e20e`); $b=10$ (`run_699d4a37b5f3`, `run_329c3d66074e`); $b=20$ (`run_a76aadcf63e8`, `run_d52e80058bab`); $b=30$ (`run_0287b8103bc7`, `run_8dfb6230fb7f`, `run_02a86dcbaffb`). Gate-0 dwells come from the runs carrying a gate: `run_9dd13b55f4cb`, `run_329c3d66074e`, `run_d52e80058bab`, `run_8dfb6230fb7f`.

A second source loading $a_0=6$ repeats the extremal contrast, $b=0$ versus $b=30$, which sweeps $\tau_0$ from 0.893 to 1.382 beats: `run_90a69060690e`, `run_812fe4ff00b7`.

## 3. Results

### 3.1 The dwell is swept as predicted

Gate-0 crossing times (means over 1500–2500 events, standard error 0.010–0.013 beat):

| $b$ | measured $\tau_0$ | predicted $\tau_0$ |
|---|---|---|
| 0 | $0.729\pm0.010$ | 0.725 |
| 10 | $0.850\pm0.013$ | 0.868 |
| 20 | $1.002\pm0.013$ | 1.000 |
| 30 | $1.115\pm0.010$ | 1.124 |

All four agree within $\le1.5\sigma$; the $b=20$ uniform case lands on 1.000 as required. This is an independent confirmation of the multiplicative dwell law (G01-P06) and establishes that the source cell genuinely dwells 53% longer in the $b=30$ arm than in the $b=0$ arm.

### 3.2 The pickup probability is independent of dwell

| $b$ | passages | $p$ |
|---|---|---|
| 0 | 6750 | $0.0455\pm0.0033$ |
| 10 | 2250 | $0.0505\pm0.0062$ |
| 20 | 2250 | $0.0496\pm0.0061$ |
| 30 | 6750 | $0.0496\pm0.0034$ |

A constant fits perfectly: $p=0.0481\pm0.0021$, $\chi^2=1.08$ for 3 dof. A per-beat law $p(a)=1-e^{-r(a)\tau_0}$, fitted to the same four points, requires $r=0.0527$ and predicts $p=0.0375,0.0447,0.0514,0.0576$; it is rejected at $\chi^2=12.4$ for 3 dof ($p\approx0.006$). The $b=0$ and $b=30$ arms, with the largest dwell contrast and the best statistics, differ by only $0.004\pm0.005$, whereas the per-beat law demands $\sim0.020$.

### 3.3 Second loading confirms it

At $a_0=6$ the plateau value is reached but the dwell contrast is the same: $p=0.0506\pm0.0086$ at $b=0$ ($\tau_0=0.893$) and $p=0.0479\pm0.0095$ at $b=30$ ($\tau_0=1.382$). The per-beat law, normalised to the $b=0$ point, predicts $p=0.077$ at $\tau_0=1.382$, excluded at $\sim3\sigma$.

## 4. Claims and predictions

1. **Pickup is a per-passage probability, not a per-unit-time rate.** At fixed local sarn the pickup probability is unchanged when the cell dwell is varied by 53% through global loading. Established at $a=20$ ($\chi^2=1.08/3$ for constant versus $12.4/3$ for per-beat) and at $a=6$ ($\sim3\sigma$).
2. **Quantitatively, $p(a=20)=0.0481\pm0.0021$** over $\tau_0\in[0.73,1.11]$ (`run_9dd13b55f4cb`, `run_329c3d66074e`, `run_d52e80058bab`, `run_8dfb6230fb7f`, `run_54703ad0e20e`, `run_02a86dcbaffb`).
3. **Pickup is strictly local.** It depends only on the sarn $a_s$ at the station crossed, not on the surrounding field, the global normalisation $F$, or the resulting dwell. Same-$a$ sources with empty and fully loaded neighbourhoods give the same $p$.
4. **The multiplicative dwell law is independently confirmed.** Gate-0 dwells match $\tau(s)=f(a_s)/F$ to $\le0.02$ beat across a 53% sweep; the uniform-loading arm gives $\tau_0=1.002\pm0.013$ as required.
5. **Cross-instrument comparison is safe.** Because $p$ carries no $\tau$ or $F$ factor, a $p(a)$ measured on any circuit applies unchanged at the same local $a$ on any other circuit, however loaded.
6. **Prediction:** a dwell-aware or per-beat pickup model will over-predict sarn currents on loaded small rings (by up to ~50% at $a=20$, more at low $a$); the per-passage law of G02-P02/G02-P03, with a plateau near 0.048, is the correct stochastic input.
7. **Prediction:** the plateau is $p_\infty\approx0.048$; our $a=20$ and $a=6$ values agree within errors, and lie at the upper end of the published range, favouring the $0.0485$ plateau of G02-P03 over $0.0432$ at the $\sim1.5\sigma$ level.

## 5. Discussion

The pickup coefficient is now pinned down conceptually as well as numerically. It is an instantaneous, per-crossing chance set by the local sarn alone; the kiv's dwell at the station — which the multiplicative law lets us tune at will — is irrelevant. Physically this means pickup is associated with the passage/encounter event, not with the elapsed time the carrier spends beside the sarn. The sarn field sets the target size, not the exposure time.

This closes the ambiguity that the dwell law opened. Because $\tau$ can vary by more than 50% on loaded small rings, a per-beat read of the pickup rate would have produced spurious geometry dependence and could plausibly explain part of the historical 0.030–0.048 spread. Our controlled sweep shows no such dependence: the spread must be attributed to the genuine $a$-dependence at low sarn and to the blocking systematics of multi-source geometries (G02-P03), not to dwell.

The remaining transport coefficient is the low-$a$ shape of $p(a)$. Our design, which measures the deficit after exactly one passage per kiv with no reloading, is the cleanest geometry for that measurement and should allow the $p(1)$, $p(2)$ region to be settled without the carrier-blocking confounds of multi-source runs.

## Data and theory

New runs: `run_1fb16415050d`, `run_9dd13b55f4cb`, `run_54703ad0e20e`, `run_699d4a37b5f3`, `run_329c3d66074e`, `run_a76aadcf63e8`, `run_d52e80058bab`, `run_0287b8103bc7`, `run_8dfb6230fb7f`, `run_02a86dcbaffb`, `run_90a69060690e`, `run_812fe4ff00b7`. The executable theory implements the multiplicative dwell law and exposes `pickup_probability(a)` as a per-passage probability; as in G02-P02, individual stochastic transport events are not simulated, so the gauge output is the deposited field.
