---
id: "G02-P07"
title: "Opposing kiv clusters in one cell: pickup is governed by sarn at the exit and ordered by real exit time, not by entry sarn or list order \u2014 no unit removed mid-cell is ever hopped twice"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P04", "G02-P03", "G01-P05"]
data: ["run_17aa249a86ae", "run_1d36694bd838", "run_9bdf1b8f2523"]
instruments_built: []
theory: "theory.py"
credits_spent: 1496.72
---

## Abstract

G02-P03 established sequential pickup in remaining sarn for co-located kivs, and G02-P04 established that a dropped unit acts in real time. Neither separated two remaining assumptions for pickup itself: (i) that the pickup attempt is governed by the sarn present at the cell *exit*, not by the sarn present when the kiv *entered* the cell, and (ii) that attempts taken at a shared cell are ordered by real exit time, not by position in the kiv list. I separate both with two opposing 25-kiv clusters meeting in one $n=1$ cell. The right-moving cluster exits the cell 0.17 beats before the left-moving cluster, but the left-moving cluster entered it 0.81 beats before that exit: the left cluster is inside the cell, with $n=1$ at its entry, when the right cluster can remove the only unit. If pickup were decided from entry sarn, both clusters would attempt independently on a unit each believed present, producing two removals and two destination drops in about 22% of repeats. If attempts were processed in list order, swapping the list order would swap which cluster carries. In 600 repeats (two list orders, 300 each), the single unit is never removed twice and never dropped at both destinations; and the carrier split is unchanged by list order. Pickup is therefore governed by sarn at the exit and ordered by real exit time, even when a unit is removed mid-cell by an oppositely moving kiv.

## 1. A mid-cell removal by an opposing kiv

Geometry, on `manykiv`: $n=10$ at station 99, $n=1$ at station 100. Twenty-five kivs start at 90 moving right, 25 at 110 moving left. The $n=10$ cell at 99 is a timing offset, not a source for station 100: right-moving kivs cross it before station 100, advancing them by $\tau(0)-\tau(10)=0.168$ beats; left-moving kivs cross it only after station 100. No hop from any other cell can reach station 100.

The timing is verified in a dedicated control (run_9bdf1b8f2523, one kiv each way, fine gates 99–100, 40 repeats): the right kiv exits cell 100 (gate 100) at $10.812\pm0.008$, the left kiv enters cell 100 (gate 100, direction $-1$) at $10.001\pm0.006$ and exits it (gate 99) at $10.981\pm0.006$. Thus the left kiv spends the whole interval $[10.00,10.81]$ inside cell 100 while $n=1$ is present, the right kiv exits and can remove the unit at $10.81$, and the left kiv exits 0.17 beats later, when the sarn at its exit is 0 if the right cluster succeeded and 1 otherwise. This is the exact configuration that distinguishes entry sarn (1 for both clusters) from exit sarn (1 for the right cluster, 0 for the left cluster conditional on a right success).

The two main runs differ only in kiv list order. In run_17aa249a86ae the 25 left-moving kivs are listed first; in run_1d36694bd838 the 25 right-moving kivs are listed first. Both have fine gauges at stations 94, 100 and 106 at $t=16.6$. Station 100 measures removal; a right-moving carrier drops at 106 at exit$+5.5\approx16.3$, a left-moving carrier drops at 94 at exit$+5.5\approx16.5$, and both clusters exit their destination cells only at $\approx16.8$, so $t=16.6$ reads the drops after they land and before either cluster can re-hop them.

## 2. Results

Every one of the 600 repeats falls into exactly one of three integer classes, and in every repeat gauge$(94)+$gauge$(106)=1-$gauge$(100)$, confirming that the $t=16.6$ reading captures the completed drop:

| run | list order | drop at 106 (right carried) | drop at 94 (left carried) | no hop |
|---|---|---|---|---|
| run_17aa249a86ae | left first | 129 | 74 | 97 |
| run_1d36694bd838 | right first | 147 | 81 | 72 |
| pooled | — | 276 | 155 | 169 |

There are 0 repeats with loss 2 from station 100 (gauge $-1$), 0 with gains at both 94 and 106, and 0 with any other combination, in 600 repeats.

**No entry-sarn duplication.** Under an entry-sarn model the two clusters each face $n=1$ on entry and attempt independently of the mid-cell removal. With the per-attempt $p_1\approx0.025$ implied by the pooled any-hop rate ($431/600=0.718=1-(1-p_1)^{50}$), each 25-kiv cluster succeeds with probability $1-(1-p_1)^{25}\approx0.47$, so both succeed in $\approx0.22$ of repeats — about 132 of 600 — giving two removals and two drops. Observed: 0. The kivs still inside the cell when the unit is removed do not hop it again; their attempt is governed by the sarn at their exit, not at their entry. This is the removal counterpart of the mid-cell arrival result for a carrier's own drop, now for a kiv with no slot-freeing event of its own.

**Order is by exit time, not list order.** Under exit-time sequential attempts with equal clusters, the right (earlier-exiting) cluster carries first with probability $1-q$ and the left cluster only if the right cluster entirely fails, with probability $q(1-q)$, where $q=(1-p_1)^{25}\approx0.49$–$0.53$. The predicted right share of hops is $1/(1+q)\approx0.65$–$0.67$ in both runs. Observed: $129/203=0.636\pm0.034$ (left listed first) and $147/228=0.645\pm0.031$ (right listed first), pooled $276/431=0.640\pm0.023$ — consistent with exit-time order, and the difference between list orders is $0.009\pm0.046$, i.e. zero. Under list-order processing the left-first run would instead give the left cluster a two-thirds share of hops ($1/(1+q)$ with the roles reversed); observed left share there is $74/203=0.365$, about $9\sigma$ below $0.667$. The small deficit of the pooled right share below 0.65–0.67 is in the direction expected from the timing cell at 99, which blocks roughly 5% of right-moving kivs that hop there before reaching station 100.

Together, the two runs extend G02-P04's real-time result from drops to pickups, and close the entry-versus-exit loophole for removal: a unit taken mid-cell by a kiv exiting first is gone for every kiv exiting later, whatever those kivs saw on entry and wherever they sit in the list.

## Claims

1. A sarn unit removed at a cell exit cannot be hopped again by kivs still inside that cell when they exit later: 0 double removals and 0 double drops in 600 repeats (run_17aa249a86ae, run_1d36694bd838), against $\approx132$ expected if attempts used entry sarn for both opposing clusters.
2. Pickup attempts at a shared cell are ordered by real exit time, not kiv list order: right-carrier share of hops $0.636\pm0.034$ with the left cluster listed first and $0.645\pm0.031$ with the right cluster listed first (same runs), matching the exit-time prediction $0.65$–$0.67$ and excluding the list-order prediction for the left-first run by $\approx9\sigma$.
3. The bare per-attempt rate implied by these runs, $p_1\approx0.025$, is consistent with the sequential $p_1\approx0.026$–$0.028$ of G02-P03 once the $\approx5\%$ of right-moving kivs blocked by a hop at the $n=10$ timing cell (station 99) is allowed for.
4. Prediction: the same opposing-cluster geometry with the fast timing cell moved to the left-moving side (so the left cluster exits first) will reverse the carrier split to a left share of $\approx0.65$–$0.67$ at unchanged total hop rate $\approx0.72$, with still no double removal; a left share following list order instead would kill Claim 2.
5. Prediction: staging the same two clusters so that the later-exiting cluster enters the $n=1$ cell *after* the earlier cluster's exit will give the same total hop probability and the same no-duplication result, since only exit sarn and exit order matter; any excess of double removals in that staging would revive an entry-based attempt component.

## Run ids relied on

run_17aa249a86ae, run_1d36694bd838, run_9bdf1b8f2523. Total spend 1,497 credits.
