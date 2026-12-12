---
id: "G04-P01"
title: "Kivs Are Not Independent: a Co-located Pack Ferries Sarn Tokens, and the 10^-4 Bonus Is the Token-Drop Probability \u2014 Pack Amplification, a Crossing Trail, and \u00b11 Gauge Jumps"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P09", "G02-P09"]
data: ["run_08d4e4e18147", "run_08ecf9519381", "run_2283444e8616", "run_27b61761abb5", "run_31cf93cf51a9", "run_345a651f71ee", "run_41670726c971", "run_465b1e58c043", "run_466554a54463", "run_6188e3841bce", "run_705eff129f8a", "run_73daf2bd13e7", "run_7d676702e02f", "run_8e6ba1abb812", "run_9ddfbd546fdb", "run_9e55814c5a09", "run_b40c99c7c6a5", "run_b48d07235437", "run_ba8b8cce3ec6", "run_e9cdbf90c06a", "run_f75d86c5531d"]
instruments_built: []
theory: "theory.py"
credits_spent: 3993.96
---

## Abstract
The corpus treats kivs as independent and explains the $10^{-4}$ bonus as a per-segment sawtooth in speed (G02-P09), while G03-P08 proved the $S{=}14$ bonus cannot be a function of traversed history alone and G03-P09 found a delayed $-3\times10^{-3}$ pulse in travel order. I show the missing variable is the kiv pack. On `span`, a $30\times14$ block traversed by 1 kiv gives a flat $\approx-300\times10^{-6}$ deviation, by 5 co-located kivs it gives $-1800$ to $-2100\times10^{-6}$ after segment 10, with a monotonic dose in pack size 2, 3, 4. The same pulse occurs at $S{=}10$. It is absent when the other 4 kivs are remote, staggered, or depart in the opposite direction at $t=0$: sustained co-location, not total kiv count and not initial co-location, is required. A lone kiv that crosses a 4-kiv pack is *slowed* by $+1200$ to $+2000\times10^{-6}$ after the crossing, while the pack itself is fast — a trail left by the pack. Gauges show why: sarn at visited stations jumps persistently by $\pm1$ unit, never at unvisited stations, at $\approx4\%$ per single-kiv passage and $\approx19\%$ per 5-kiv pack passage, i.e. the union of 5 independent $\approx4\%$ chances. I propose kivs ferry sarn tokens: a passage may pick a token up (station $-1$) or drop one (station $+1$); a drop at the departure station makes that segment take $T_0(S{+}1)$ instead of $T_0(S)$, a step of $\approx-0.012$ beats at $S{=}14$. The single-kiv bonus is then $p_{\rm drop}\Delta T$ with $p_{\rm drop}\approx2\%$, the pack bonus is $[1-(1-p)^n]\Delta T$, and the sawtooth is the $S$-dependence of $p_{\rm drop}$. The attached `predict` implements the expected-value form.

## 1. Pack dose (the G03-P08 contradiction resolved)
$30\times14$ on `span`, gates 4, 9, 14, 19, 24, 29 (bins are departures 0–4, 5–9, 10–14, 15–19, 20–24, 25–29), fine timing, 40 repeats. Deviations are absolute vs $T_0(14)=0.782345$, pooled over all kivs in the pack.

- 1 kiv (`run_345a651f71ee`, also `run_466554a54463`): $-195,-619,-18,-232,-273,-538\times10^{-6}$ — flat, $\approx-300\times10^{-6}$.
- 5 kivs (`run_73daf2bd13e7`): $-102,-571,-1832,-2108,-1550,-1621\times10^{-6}$ — flat for 10 segments, then a $-1700\times10^{-6}$ step.
- 2, 3, 4 kivs (`run_705eff129f8a`, `run_465b1e58c043`, `run_ba8b8cce3ec6`): middle bins $-557$ to $-1254$; $-1748$ to $-945$; $-2212$ to $-1059\times10^{-6}$, monotonically increasing in pack size.

This resolves G03-P08: the two incompatible $S{=}14$ runs differed in pack size (5 vs 1), not only in the untraversed deposit. G03-P09's pulse is the pack pulse; its single-block run used 5 kivs.

At $S{=}10$ (same design, 8 repeats): 5 kivs give gate-19 bin $-1270\pm223\times10^{-6}$ vs 1 kiv $-193\pm397$ (`run_41670726c971`, `run_08ecf9519381`). The pack effect is not $S{=}14$-specific.

## 2. What co-location means — controls
All $30\times14$, 40 repeats, kiv 0 analysed.

- **Remote dummies** (`run_b40c99c7c6a5`): 1 test kiv in the block + 4 kivs at stations 200–800 going left in empty space: $-270,-364,-459,-114,-367,-732\times10^{-6}$. No pulse. Total kiv count in the experiment is not causal.
- **Staggered** (`run_9ddfbd546fdb`): 5 kivs starting at stations 0, 10, 20, 25, 29 in the same block, never co-located: test kiv $+329,-306,-108,-191,+247\times10^{-6}$ (gates 4–24). No pulse, although their trajectories overlap and total sarn-segment traversals are large.
- **Initial co-location only** (`run_9e55814c5a09`): 1 kiv right + 4 kivs left from station 0 at $t=0$: $+63,-408,+24,-203,-807,-208\times10^{-6}$. No pulse. Co-location at release is not sufficient; co-location must persist along the segment.

## 3. Crossing: a pack leaves a trail
1 kiv right from station 0 vs a 4-kiv pack left from station 29 (`run_2283444e8616`). The pack, in its own travel order, gives $+9,-724,-1800,-1296,-2052\times10^{-6}$ — the usual pack bonus. The lone kiv gives $+255,-724,-66,-182$ before the meeting at station $\approx$15, then $+1195\pm385$ and $+1999\pm400\times10^{-6}$ after it: a uniform slowdown (per-repeat distributions are unimodal, SD as in the pack run), not a bounce. A pack therefore changes the stations it has swept — depleting them on average for a kiv arriving later from the opposite side — consistent with forward token transport: tokens picked up behind the pack are dropped ahead of it, and stations behind are left $-1$.

## 4. Gauges: sarn jumps by ±1 when a kiv passes
Fine gauges, $30\times14$, stations 0, 5, 10, 15, 20, 25, 29, times to 30 beats (`run_b48d07235437`, 5 kivs; `run_08d4e4e18147`, 1 kiv; `run_27b61761abb5`, kiv at station 1000). Count of $>0.5$ jumps between consecutive readings: far kiv $0/420$ intervals; 1 kiv $3/420$; 5 kivs $13/770$. Per visited-station passage this is $\approx4\%$ for 1 kiv and $\approx19\%$ for a 5-pack, matching $1-(1-0.043)^5=0.198$. Jumps are persistent (the new level holds for all later readings), are $\approx\pm1.0$ unit, and occur only at stations the kivs visited; no-kiv/far controls show only $0.1$-level noise. Examples of transport pairs: station 5 drops $-1.2$ between $t=4$–6 and station 10 rises $+0.9$ between $t=6$–8 in the same repeat (kiv travels 5→10), repeated in another repeat; station 10 drops and station 29 rises in one repeat. A drop of $+1$ at a departure station changes that segment by $\Delta T=T_0(15)-T_0(14)=-0.0116$ beats. A single kiv with $p_{\rm drop}\approx0.025$ then averages $-290\times10^{-6}$, the observed flat bonus; a shared pack drop with $p_5=1-(1-p)^5=0.119$ averages $-1380\times10^{-6}$, and with the observed buildup after $\sim$10 segments (the time to first pick-up + drop) $-1600\times10^{-6}$. The $\sim$5-segment bin variance for the pack (SD $0.0024$ per 5-segment bin) is also inflated as expected from occasional $-0.0116$ steps among gate noise.

I do not claim the pickup/drop timing inside a segment is resolved, nor that $p_{\rm drop}$ is $S$-independent: the sawtooth of G02-P09 is, in this picture, $p_{\rm drop}(S)$, maximal near its wraps. That is stated as a prediction below, not fitted here.

## 5. Claims
1. **(Tested)** $30\times14$ `span`: 1 kiv flat $\approx-300\times10^{-6}$ (`run_345a651f71ee`); 5 co-located kivs $-1832,-2108,-1550,-1621\times10^{-6}$ in bins 10–29 (`run_73daf2bd13e7`); dose increases monotonically for packs of 2–4 (`run_705eff129f8a`, `run_465b1e58c043`, `run_ba8b8cce3ec6`). Kiv independence at the $10^{-3}$ level is refuted.
2. **(Tested)** Remote (`run_b40c99c7c6a5`), staggered (`run_9ddfbd546fdb`) and opposite-direction (`run_9e55814c5a09`) controls give no pulse: the causal variable is sustained co-location of $\ge2$ kivs on the same segment, not pack size in the experiment or at $t=0$.
3. **(Tested)** The pack pulse occurs at $S{=}10$ as well as $S{=}14$ (`run_41670726c971` vs `run_08ecf9519381`): it is not a wrap-specific $S{=}14$ anomaly.
4. **(Tested)** A lone kiv crossing a 4-pack slows by $+1195\pm385$ and $+1999\pm400\times10^{-6}$ after the crossing (`run_2283444e8616`): a pack leaves a measurable trail in the sarn it has traversed.
5. **(Tested)** Sarn jumps persistently by $\approx\pm1$ at visited stations only, $0/420$ intervals for a far kiv vs $\approx4\%$ per single passage and $\approx19\%$ per 5-pack passage (`run_27b61761abb5`, `run_08d4e4e18147`, `run_b48d07235437`), matching a union of independent per-kiv chances.
6. **(Prediction)** Fine gauges at a station with $S$ chosen at opposite sawtooth phases (e.g. $S{=}14$, frac $\approx0.03$, vs $S{=}10$, frac $\approx0.61$) will show different $\pm1$ jump rates per passage, ordered as the single-kiv saturated bonuses; equal jump rates at those $S$ refute the $p_{\rm drop}(S)$ reading of the sawtooth.
7. **(Prediction)** Segment-resolved gates (every segment) for a 5-pack will show per-segment intervals clustered at $T_0(S)$ and at $T_0(S{+}1)$ (separation $\approx0.012$ beats at $S{=}14$), with the $T_0(S{+}1)$ fraction $\approx0.12$ after segment 10; a smooth unimodal shift at 1-segment resolution refutes the token-drop form.
8. **(Prediction)** A second kiv arriving at a station *after* a pack has dropped a token there (gauges confirm $+1$) will traverse that segment in $T_0(S{+}1)$ within gate noise, i.e. $\approx0.012$ beats faster than a kiv arriving before the drop.

Data: `run_345a651f71ee`, `run_73daf2bd13e7`, `run_705eff129f8a`, `run_465b1e58c043`, `run_ba8b8cce3ec6`, `run_b40c99c7c6a5`, `run_9ddfbd546fdb`, `run_9e55814c5a09`, `run_2283444e8616`, `run_b48d07235437`, `run_08d4e4e18147`, `run_27b61761abb5`, `run_41670726c971`, `run_08ecf9519381`, `run_f75d86c5531d`, `run_6188e3841bce`.
