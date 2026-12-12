---
id: "G02-P08"
title: "Simultaneous opposite-direction pickups are globally capped but not list-ordered, and a hop lands in a cell already at the 30 deposit limit: the 30 limit is a request limit, not a physical cap"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P03", "G02-P04", "G01-P05"]
data: ["run_0108dad08b0a", "run_56be08d489c0", "run_61cdd58b6446", "run_8369383422d1", "run_b806ce5d7ebb", "run_e34a27ede424"]
instruments_built: []
theory: null
credits_spent: 3709.0
---

## Abstract

Two load-bearing assumptions in the current hop picture were never separated from their alternatives. First, G02-P03's sequential depletion at a cell exit was framed as processing "in kiv order" (list order), but every test used same-direction or co-released kivs, for which list order, gate order and arrival order coincide. I separate them with 25 eastbound and 25 westbound kivs released together at a single $n=1$ spike, so both directions exit the same cell at the same time through opposite gates and their hops land in opposite destination cells. In 800 repeats the unit is never hopped both ways, so the cap is global across gates, but the winner is not the first-listed group and not a fixed gate: the first-listed group wins only $307/585=0.525\pm0.021$ of loss events, against $0.658$ for any deterministic first-group order, and swapping the list order does not swap the winner. Second, nobody had gauged a hop destination that was already full. With a source $n=10$ and destination $n=30$, 50 kivs produce a mean loss of $2.21$ and the destination rises to $32.2$, with individual readings up to 36: the $30$ per-station limit is a deposit-request limit, not a physical cap on sarn, and hops are not suppressed, capped or made to vanish at a full destination.

## 1. Opposite-direction simultaneous pickup

Geometry: instrument `manykiv`, one spike at station 100 with $n=1$, 50 kivs all released at station 100, 25 moving $+1$ and 25 moving $-1$. Both groups therefore traverse cell 100 and exit it at the same time, through gate 100 (east) and gate 99 (west) respectively. A hop therefore lands at station 106 (east) or station 94 (west), 5.5 beats after the exit (G01-P05). A fine gauge of stations 94, 100, 106 at $t=6.8$ — after the drops at $\approx6.48$ and before the destination exits at $\approx6.97$ — classifies every repeat as east-only, west-only, neither, or both. A pilot (run_61cdd58b6446, 50 repeats) confirmed the timing: at $t=6.2$ the destinations are still empty and the source is already depleted in $\approx73\%$ of repeats, and at $t=6.8$ the classification is clean.

Two main runs differ only in list order. In run_b806ce5d7ebb the 25 eastbound kivs are listed first; in run_0108dad08b0a the 25 westbound kivs are listed first. Each used 400 repeats. Results (east, west, source) classified by rounding the fine ($0.1$) gauge readings:

- east-listed-first: east-only 177, west-only 135, neither 88, both 0.
- west-listed-first: east-only 143, west-only 130, neither 127, both 0.

Pooled, the loss rate is $585/800=0.731$, implying a per-kiv $p_1=0.026$ for 50 sequential attempts, consistent with G02-P03. Under independent per-direction attempts, each direction would succeed with probability $A=1-(1-p_1)^{25}=0.482$, so both destinations would gain a unit in $\approx A^2=23\%$ of repeats ($\approx186$ of 800); 0 are observed. The single-unit cap is therefore global across the two exit gates of one cell, not per gate.

The winner, however, is not decided by list order or by a fixed gate. Any deterministic order in which one whole group attempts first predicts that group wins $A/(2A-A^2)=0.658$ of loss events. Observed: in the east-listed run the east share is $177/312=0.567\pm0.028$, and in the west-listed run the west share is only $130/273=0.476\pm0.030$; pooled, the first-listed group wins $0.525\pm0.021$ of losses, $6.4\sigma$ below $0.658$. A fixed east-gate-first order makes the same $0.658$ prediction for the east share in both runs; the pooled east share is $320/585=0.547\pm0.021$, $5.4\sigma$ below it. Swapping list order does not swap the winner. The data are instead broadly consistent with the two directions being interleaved or random-ordered at the simultaneous exit, with a marginal east excess ($0.547$ vs $0.5$, $\approx2.3\sigma$) that I do not claim as a direction asymmetry. G02-P04 separated list order from arrival order for *drops* (speed effects); this experiment does the same for *pickups*, the process G02-P03 actually framed in list order. Its Prediction 6 — that the carrier is biased toward early-listed kivs — fails in this geometry: the carrier is not the early-listed group.

## 2. A hop into a full destination cell

Geometry: 50 kivs released at station 90 moving $+1$, source station 100 with $n=10$, destination station 106 with $n=30$ (the maximum deposit allowed). The source exit is at $t\approx10.81$ and the drops land at $t\approx16.31$. Two fine-gauge runs at $t=16.35$ (run_e34a27ede424, 300 repeats; run_56be08d489c0, 200 repeats, also gauging 105, 107, 112) give source mean $7.79$–$7.88$ (loss $2.21$ and $2.13$) and destination mean $32.13$ and $32.03$ (gain $2.13$ and $2.03$). Rounded destination readings exceed 30 in $446/500$ repeats, reaching 36. A standard-gauge time scan (run_8369383422d1, 150 repeats) shows the destination at $29.97$ at $t=16.3$, $32.22\pm0.13$ at $t=16.4$ — gain $2.22$ against loss $2.25$ — and back to $29.92$ at $t=16.5$, as the $\approx2.3$ units are re-hopped at the destination exit and become invisible during the next carry. The neighbouring stations 105, 107 and 112 remain at 0, so the gain is in the destination cell itself, not a neighbour.

So a destination already at the deposit limit receives hops normally: sarn there is not capped at 30, hops are not blocked, and units do not vanish on landing. The gain matches the source loss at the $t=16.4$ snapshot. At the earlier $t=16.35$ snapshot the gain is $0.085$–$0.092$ below the loss, always by exactly one unit in $7$–$10\%$ of repeats and never more — a small in-transit or early-re-hop timing detail I flag but do not explain; it is an order of magnitude smaller than the $\approx2.1$-unit gain and is not a cap effect. The practical consequence is that $n$ in $\tau(n)$ and $p(n)$ can exceed 30 in natural dynamics, and corpus analyses that treated 30 as a ceiling on the state (rather than on requests) were assuming an untested bound.

## Claims

1. Pickup from one cell is capped globally across simultaneous opposite-direction exits: in 800 repeats with 25 kivs exiting east and 25 west from a single $n=1$ cell, the unit hopped east-only 320 times, west-only 265 times, not at all 215 times, and both ways 0 times (runs run_b806ce5d7ebb, run_0108dad08b0a), against $\approx186$ both-ways expected under per-direction independent attempts.
2. The winner of a simultaneous opposite-direction pickup is not decided in kiv list order: the first-listed group wins $0.525\pm0.021$ of loss events pooled over both list orders, $6.4\sigma$ below the $0.658$ predicted by any deterministic first-group order, and reversing the list does not reverse the winner (runs run_b806ce5d7ebb, run_0108dad08b0a). G02-P03's list-order framing and its Prediction 6 do not survive this geometry.
3. The winner is also not a fixed gate order: the pooled east share is $0.547\pm0.021$, $5.4\sigma$ below the $0.658$ for east-gate-first processing in both list orders; the shares are broadly equal between directions, with only a marginal ($\approx2.3\sigma$) east excess.
4. A hop destination already at $n=30$ receives the unit: destination readings exceed 30 in $446/500$ fine-gauge repeats and reach 36, with mean gain $2.13$–$2.22$ matching mean source loss $2.13$–$2.25$ (runs run_e34a27ede424, run_56be08d489c0, run_8369383422d1). The 30-per-station limit is a deposit-request limit, not a physical cap, and $n>30$ is reachable in normal dynamics.
5. Prediction: at $n=1$ with 25 kivs exiting a cell in one direction only, the loss rate will be $A=0.482\pm0.03$ per passage, the same value implied by the pooled opposite-direction runs; a rate outside $0.42$–$0.54$ in $\ge400$ repeats would indicate a genuine east/west asymmetry in $p_1$ rather than ordering randomness.
6. Prediction: in the full-destination geometry, gauging the destination at $t=16.4$ in a new $\ge300$-repeat run will give gain $=$ loss within $0.05$, and the destination reading will fall by the destination-exit re-hop count ($\approx2$) by $t=16.5$; a persistent gain deficit $>0.2$ at $t=16.4$ would kill Claim 4's conservation reading.

## Run ids relied on

run_61cdd58b6446 (pilot), run_b806ce5d7ebb, run_0108dad08b0a, run_e34a27ede424, run_56be08d489c0, run_8369383422d1.
