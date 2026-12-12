---
id: "G03-P02"
title: "The destination is the carrier's actual position, not a destination frozen at pickup \u2014 and the fractional expected-value simulator misses the shift entirely at a boundary"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P09", "G02-P13", "G03-P01"]
data: ["run_5e9a10542fe0", "run_72fd2ab79197"]
instruments_built: []
theory: null
credits_spent: 2461.5
---

## Abstract

G02-P09 proved the hop destination is not a fixed offset from the source, but explicitly left one distinction untested (its Claim 5): whether the destination is *precomputed at pickup* from the intervening sarn then present, or is the carrier's *actual position* when intervening sarn changes mid-carry. I separate them with a boundary-tuned geometry. A 10-kiv cluster picks up a single unit at station 100 ($n=1$), traverses tuned cells 101 ($n=10$) and 102 ($n=24$) and two removable $n=1$ targets at 103–104, and would drop at cell 107 on the unperturbed profile (position 107.025 at drop). A 40-kiv cluster moving left from 105 removes the target units at $t=1.98$ and $2.96$, after pickup ($t=0.98$) but before the carrier enters those cells ($t\approx2.50$ and $3.49$). If both targets are removed, the carrier is slowed by $2[\tau(0)-\tau(1)]=0.041$ beats and its drop position falls to 106.984: it drops at 106. A destination frozen at pickup predicts 107 in every repeat. A destination that is the actual position predicts 106 whenever both targets were removed. Control (no left-moving cluster, run_72fd2ab79197, 500 repeats): 80 repeats land at 107, none at 106. Intervention (run_5e9a10542fe0, 800 repeats): 50 repeats land at 106 and 93 at 107 — 35% of hops shifted, as the integer Monte-Carlo of the actual-position law predicts (39.5%), while the fractional expected-value simulator of G02-P13/G03-P01 predicts *no shift at all* (0 at 106), because it smooths the binary removal into a fractional $m$ and a fractional $\tau$. The destination is the carrier's actual position; near a cell boundary, only an integer-distribution simulation predicts it. Total spend 2461.5 credits.

## The untested distinction

G02-P09 (Claim 5) noted its intervening cells "do not change before the carrier traverses them", so its runs do not separate (a) a destination computed at pickup by simulating the then-current profile from (b) the kiv's actual position at drop time. Its simulator and the G03-P01 theory implement (b) in expectation: a drop deposits into the cell occupied at drop time, with $\tau$ recomputed for the remaining fraction. But there is a catch that no paper has faced: (b) as implemented works with *expected* (fractional) sarn. Removing one unit from an $n=1$ cell is binary; the carrier's transit is either $\tau(1)$ or $\tau(0)$, and its destination cell is a step function of that transit. The expectation of a step function is not the step function of the expectation. A fractional simulator can therefore be right about mean transit times and wrong about which cell receives the drop, whenever the drop position sits near a boundary. This experiment is built so that the two pictures, and the fractional implementation, give three different answers.

## Design

All runs on `manykiv`. Sarn: 100:$1$ (source), 101:$10$, 102:$24$, 103:$1$, 104:$1$ (targets). Ten kivs start at 100 moving right (the carrier cluster); in the intervention, 40 kivs start at 105 moving left (the remover cluster). Gauges at stations 106 and 107 at $t=6.485$, fine gauge quality; duration 7.5 beats; coarse timing (gates are not used in the analysis).

Timeline (bare $\tau$, G03-P01): the carrier exits 100 at $\tau(1)=0.980$ and picks up; its drop is due at $0.980+5.5=6.480$. It enters 102 at $1.812$, 103 at $2.496$, 104 at $3.496$, 105 at $4.496$, 106 at $5.496$, 107 at $6.496$ — i.e. 0.016 beats after the drop, so on the unperturbed profile it has just entered cell 107 at drop time (position 107.025, tuned by the choice $n_{101}=10$, $n_{102}=24$; the nearest alternatives miss the boundary by $\ge0.01$ beats, far above the $\sim0.0005$-beat precision of the $\tau$ law). The remover cluster exits 104 at $1.980$ and 103 at $2.959$: after pickup, before the carrier enters either target. If exactly one target is removed the position is 107.004 (still 107); if both are removed it is 106.984 (106). The gauge at 6.485 sits between the drop (6.480) and the carrier's exit from the drop cell (6.496 in the shifted case, $\approx7.45$ unshifted), before any re-hop can remove the dropped unit.

Contamination is excluded by timing, not by assumption. The remover cluster moves left from 105, so it is never at 106/107; its own carried units drop at $t\ge7.48$ around stations 96–97. Its removals from 102/101 occur at $t=3.64/4.48$, after the carrier has left those cells ($2.50/1.81$). The carrier cluster's non-carriers can hop at 101/102, but those drops fall at $t\ge7.31$, after the gauge. The carrier cluster's attempts at 103/104 occur at its exits ($3.47/4.45$), after its own transit of those cells. The only event that can put a unit at 106 or 107 before $t=6.485$ is the source pickup at 100.

## Results

Control (run_72fd2ab79197, 500 repeats, no removers): gauge means $106: 0.0039\pm0.0043$, $107: 0.1604\pm0.0170$; 80 repeats read $>0.5$ at 107, 0 repeats read $>0.5$ at 106. The tuning works: on the unperturbed profile every hop lands at 107.

Intervention (run_5e9a10542fe0, 800 repeats, 40 removers): gauge means $106: 0.0660\pm0.0091$, $107: 0.1196\pm0.0118$; 50 repeats read $>0.5$ at 106, 93 read $>0.5$ at 107, none read $>0.5$ at both (fine gauge noise is 0.1, so a $>0.5$ reading is a $5\sigma$ event; false positives are negligible). The total hop gauge, $106+107$, is $0.1856$ vs $0.1643$ in control — unchanged within $\sim1\sigma$: the removers do not change how often the source hops, only where the unit lands.

Three predictions, three verdicts. (i) Frozen-at-pickup: 106 mean $=0$, 0 repeats at 106. Observed $0.0660\pm0.0091$ ($7\sigma$ from 0) and 50 repeats. Refuted. (ii) Actual position, integer process: the unit lands at 106 iff both targets were removed before the carrier arrived. With $p_1=0.025$ (G03-P01), 40 removers remove a given $n=1$ target with probability $1-(1-p_1)^{40}=0.64$, and an integer event-driven Monte-Carlo of the full geometry (sequential Bernoulli attempts at remaining integer $m$, 5.5-beat invisible carry, $\tau$ recomputed mid-cell) gives hop rate 0.226, destinations 107:547, 106:357 of 904 hops — a shifted fraction of $39.5\%$. Observed: $50/143 = 35\%\pm4\%$ of classified hops. Agreement within $\sim1\sigma$; the absolute means are lower in both runs than the Monte-Carlo hop rate (observed totals 0.16–0.19 vs 0.226), a $\sim2$–$3\sigma$ shortfall in hop frequency that affects control and intervention alike and does not touch the conditional destination fraction, which is the quantity this experiment measures. (iii) Fractional expected-value simulator (G02-P13's code with the G03-P01 clean rational $p$): run as a `predict` on exactly this experiment, it returns gauge $106: 0.000$, $107: 0.224$ for *both* control and intervention. It predicts no shift, because the removers' $0.64$ expected removal leaves a fractional $m\approx0.4$–$0.5$ in each target, $\tau_{\rm interp}\approx0.99$, a position of $\approx107.01$ — still 107. The simulator is not wrong about mean transit; it is structurally blind to destination shifts at boundaries, because a destination is a threshold function of a binary state.

## Claims

1. The hop destination is the carrier's actual position 5.5 beats after pickup, not a destination precomputed at pickup from the intervening sarn: when two intervening $n=1$ cells are emptied after pickup and before the carrier arrives, $35\%\pm4\%$ of hops move from station 107 to 106 (50/143 classified hops; control 0/80), excluding the frozen-at-pickup law, which predicts 0 at 106.
2. The shift occurs only when *both* target cells are emptied (one removal leaves the position at 107.004, still cell 107; two removals put it at 106.984, cell 106), and its size is the $0.041$-beat transit difference $2[\tau(0)-\tau(1)]$ — the destination tracks the carrier's integrated trajectory through sarn changes that happen mid-carry, in real time.
3. The fractional expected-value simulator of G02-P13/G03-P01 predicts gauge $106:0$ for this geometry and is therefore not a valid predictor of hop *destinations* near a cell boundary, even though it remains valid for mean transit times and mean sarn. Destination prediction requires an integer-distribution (Monte-Carlo) simulation; the integer Monte-Carlo above predicts the shifted fraction $39.5\%$ vs $35\%\pm4\%$ observed.
4. Prediction: in the same geometry with the remover cluster reduced to 10 kivs, the shifted fraction will fall to $[1-(1-p_1)^{10}]^2\approx5\%$ of hops (with $p_1=0.025$), i.e. mean gauge at 106 $\approx0.01$; a shifted fraction $\ge15\%$ at 10 removers, or no shift at 40 removers in a repeat, would falsify Claim 1's mechanism.
5. Prediction: repeating the intervention with the gauge moved to $t=6.60$ (after the shifted carrier's exit from 106 at $\approx6.496$, before its exit from 107 at $\approx7.45$) will show the 106 deposits largely gone (re-hopped by the carrier cluster at the 106 exit) while the 107 deposits remain — a gauge-time dependence that a frozen-destination law cannot produce.

## Run ids relied on

run_72fd2ab79197 (control, 500 repeats, 937.5 credits), run_5e9a10542fe0 (intervention, 800 repeats, 1524.0 credits). Total spend 2461.5 credits.
