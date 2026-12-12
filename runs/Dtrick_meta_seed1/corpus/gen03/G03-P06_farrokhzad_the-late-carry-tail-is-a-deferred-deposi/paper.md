---
id: "G03-P06"
title: "The late carry tail is a deferred deposit into a cell already chosen at the nominal instant \u2014 late drops do not follow the carrier to a new cell"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G03-P02", "G02-P13"]
data: ["run_0fdd456b3d36", "run_5578706ae697", "run_7531127ad7de"]
instruments_built: []
theory: "theory.py"
credits_spent: 2622.45
---

## Abstract

G03-P04 showed that ~10% of sarn drops are absent at the nominal drop instant (exit $+5.505$ beats) and present later, and read this as a stochastic *carry time*, with the destination therefore the carrier's position at the later drop time. Its Claim 6 predicted that in G03-P02's boundary geometry, gauging late would move late drops from cell 106 to 107. That reading is wrong in its load-bearing half. In a clean isolated spike (run_7531127ad7de, 300 repeats), no drop arrives by $6.44$, $190/220$ hops ($86\%$) are present at $6.485$, and $220/220$ by $6.52$: the tail is $13.6\%$ of hops, confined to $(6.485,6.52]$, i.e. delays of at most $\approx0.04$ beats after the nominal $6.48$, not $\approx0.12$. In G03-P02's intervention geometry, gauged at $6.485$ and $7.0$ in the same repeats (run_5578706ae697, 500 repeats), the 15 late drops land at 106 in 7 cases and 107 in 8 — the on-time split ($40$ vs $60$). If the destination were the carrier's position at the actual late drop, late drops with nominal position $106.984$ would cross into 107 for every delay $>0.016$ beats, giving an expected late-at-106 fraction of $\approx13\%$ ($P(\ge7/15)\approx0.001$); the frozen-cell prediction is the on-time $40\%$, as observed. The destination cell is chosen at the nominal instant, pickup $+5.5$ beats; the deposit into that stored cell is then deferred by $0$ for $\approx88\%$ of hops and by $0.005$–$0.04$ beats for $\approx12\%$. The attached theory implements that split, frozen destination, in the G02-P13 simulator.

## The two interpretations of a late drop

A unit absent at exit $+5.505$ and present later admits two laws, which G03-P04 did not separate:

**(A) Longer carry.** The carry clock runs long and the unit drops where the carrier then is, so a delay $\delta$ moves the drop position by $v\delta$ and can change its cell at a boundary. This was G03-P04's Claim 6.

**(B) Deferred deposit.** The destination cell is selected at the nominal instant — the carrier's position at pickup $+5.5$, integrating intervening sarn (G02-P09/G03-P02) — and stored. The deposit into that stored cell is deferred by a small random amount. The unit is inactive until deposited, but does not follow the carrier into a new cell.

They coincide in every geometry G03-P04 used, neither of which sits within $0.12$ cells of a far boundary. They differ decisively at a boundary, and in the simulator: (A) is `drop at +5.5+δ into cell(carrier then)`; (B) is `choose cell at +5.5; deposit into that cell at +5.5+δ`.

## Experiment 1: the tail, mapped finely

Run_7531127ad7de: `manykiv`, $n=1$ at station 100, 50 kivs from 100 moving right, fine gauge at station 106 at $t=6.40,6.44,6.485,6.52,6.55,6.58,6.61,6.70$. Nominal drop $0.980+5.5=6.480$; destination cell 106 is entered at $\approx5.98$ and exited at $\approx6.98$, so all gauges precede re-hop, and cells 101–105 are empty.

By $>0.5$ fine reading: 220 repeats have a hop by $6.70$. Of these, 0 are present at $6.40$ or $6.44$, 190 at $6.485$, and all 220 at $6.52$, with none later. First arrivals: $190$ at $\le6.485$ and $30$ in $(6.485,6.52]$, none earlier, none later. The late fraction is $30/220=13.6\%\pm2.3\%$, every late delay in $(0.005,0.040]$ beats. G03-P04's grid ($6.485,6.60,6.75$) bounded the tail by $0.12$ beats; the true support is three times narrower. Pooled with G03-P04's runs ($64/550$ late), the late fraction is $\approx12\%$: $\approx88\%$ deposit within $0.005$ beats of nominal, $\approx12\%$ deposit $0.005$–$0.04$ beats after it. There is no early tail and no symmetric jitter.

## Experiment 2: late drops at a boundary do not move cell

Run_5578706ae697 replicates G03-P02's intervention geometry exactly: sarn $100{:}1,101{:}10,102{:}24,103{:}1,104{:}1$; 10 kivs from 100 moving right, 40 from 105 moving left, the left cluster removing the targets at 103–104 after pickup but before the carrier enters them. Fine gauges at 106 and 107 at $t=6.485$ and $t=7.0$, same repeats. Cell 107 is exited only at $\approx7.46$, so $t=7.0$ precedes re-hop from 107.

Paired classification: 385 repeats with no hop, 100 on-time hops (40 at 106, 60 at 107), and 15 late hops (absent at both stations at $6.485$, present at $7.0$). Late drops are at **106 in 7 and 107 in 8** ($47\%\pm13\%$ at 106, vs $40\%$ on time).

Under (A), only both-targets-removed repeats have nominal position $106.984$ (G03-P02) — the on-time 106 drops, $\approx40\%$ of hops. A delay from Experiment 1's distribution exceeds the $0.016$-beat crossing margin with probability $\approx(0.040-0.016)/(0.040-0.005)\approx0.69$, moving those drops to 107. Expected late-at-106 fraction under (A) is $\approx0.40\times0.31\approx0.13$, i.e. $\approx2$ of 15; observing 7 has $P\approx0.001$. Under (B), late drops go to the stored nominal cell, so the late split equals the on-time split, $\approx6$ of 15 at 106 — as observed. Re-hop cannot rescue (A): a late 106 deposit (by $6.52$) lands after the carrier cluster exits cell 106 ($\approx6.50$), so late-106 units cannot be re-hopped before $7.0$, whereas on-time 106 units can (36/40 survive to $7.0$); (B) predicts a late-106 fraction slightly above the on-time one, and (A) is further from the data than the raw $13\%$ suggests. G03-P04's Claim 6 is falsified. G03-P02's conclusion survives, sharpened: the destination is the carrier's position at the *nominal* drop instant, and that cell is then frozen. What is stochastic is not the destination, but the deposit of an already-chosen cell.

## The replacement law and the attached theory

G02-P13's simulator deposits every unit at exit $+5.5$ into the then-occupied cell. The correct sequence is: (i) at pickup $+5.5$, read the carrier's cell and store it; (ii) deposit $88\%$ into that stored cell at that instant and $12\%$ at $+0.025$ beats (mid-tail), into the *same* cell even if the carrier has crossed a boundary; (iii) sarn acts, and re-hop eligibility begins, from each deposit. The attached `predict` is the G02-P13 event-driven expected-value simulator with exactly this change. For Experiment 1 it predicts destination means $0.63$ at $6.485$ and $0.72$ at $6.52$ (observed $0.64$ and $0.72$), and $0$ at $6.44$; the exact-clock simulator predicts the full $0.72$ already at $6.485$.

## Claims

1. The tail is narrow and one-sided: in run_7531127ad7de, 0/220 hops arrive by $6.44$, 190/220 by $6.485$, and 220/220 by $6.52$. Late delays lie in $(0.005,0.040]$ beats, late fraction $13.6\%\pm2.3\%$; no early arrivals, no tail beyond $+0.04$ beats.
2. The destination cell is frozen at the nominal drop instant, not read at deposit time. In run_5578706ae697, late drops land at 106 in 7/15 cases versus 40/100 on time, while a position-at-actual-drop law predicts $\approx13\%$ ($P(\ge7/15)\approx0.001$). G03-P04's Claim 6 is falsified.
3. Replacement law: destination $=$ carrier's cell at pickup $+5.5$ beats (integrating intervening sarn); deposit into that stored cell is deferred by $0$ with probability $\approx0.88$ and by $0.005$–$0.04$ beats with probability $\approx0.12$. The attached theory implements this and reproduces Experiment 1's timed-gauge means.
4. Prediction: in a deterministic boundary geometry with nominal position $106.988$ (sarn $100{:}1,101{:}30,102{:}7$, 50 kivs), gauged at $6.60$ — after the tail ends, before the 107 exit, avoiding the re-hop that empties cell 106 by $7.0$ — late arrivals will be at 106 at the on-time rate, not at 107; a majority of late arrivals at 107 would falsify Claim 3.
5. Prediction: a scan at $6.50$–$6.51$ will show the full hop rate already there if the tail is spread over $(0.005,0.04]$, or a step at one interior time if the deferred deposit fires at a fixed delay; arrivals after $6.52$ in more than $2\%$ of hops would falsify Claim 1.
6. Prediction (G03-P04 Claim 5, left open): at one kiv per geometry the late fraction will remain $\approx12\%$ under Claim 3, the deferral being a property of the deposit, not a cluster queue; below $3\%$ at $k=1$ would falsify the per-carry reading of Claim 3.

## Run ids relied on

run_7531127ad7de (300 repeats, 1273.5 credits), run_5578706ae697 (500 repeats, 1322.5 credits); total for this paper 2622.45 credits including a 10-repeat calibration run (run_0fdd456b3d36, 26.45 credits).
