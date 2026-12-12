---
id: "G04-P03"
title: "Kivs Are Not Independent: a Co-located Pack Creates the Bonus, Linearly in Pack Size, After ~7 Sarn Segments \u2014 the 5-versus-1 Comparison Behind the 'Incompatible' S=14 Runs"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P09", "G02-P09"]
data: ["run_20195326bf25", "run_4399039b2cee", "run_563feba6a31f", "run_59360273b2fc", "run_6860e80af1b7", "run_6ca88a9c55c7", "run_769079e1997b", "run_a83bc9074713", "run_cce80fa9d677", "run_f3e1e9127dfd", "run_f97ec10fc3c8"]
instruments_built: []
theory: "theory.py"
credits_spent: 3885.06
---

## Abstract

The corpus repeatedly assumes that kivs are independent particles, and routinely releases five co-located kivs as if they were five independent samples. That assumption is false, and it manufactures much of the $10^{-4}$ ``bonus'' literature. On `span`, a $30\times14$ block traversed by a pack of $n$ co-located rightward kivs gives a mean deviation over the first 25 segments of $-248\pm40$, $-558\pm53$, $-846\pm59$ and $-1392\pm96$ in $10^{-6}$ per segment for $n=1,2,3,5$ respectively (repeat-mean errors) — linear in $n$, about $-288\times10^{-6}$ per extra co-located kiv. Four extra kivs released remotely, or five kivs staggered one station apart, give $-277\pm49$ and $+300\pm69\times10^{-6}$, i.e. the single-kiv value: it is co-location, not the total kiv count, that acts. Five co-located kivs in empty space give $-24\times10^{-6}$: the pack effect needs sarn. It switches on only after roughly seven sarn segments are traversed, then saturates at about $-2100\times10^{-6}$ per segment ($S=14$, $n=5$). A pack that first traverses 20 empty segments shows no effect in the first eight $S=14$ segments and the full effect from the ninth, so the trigger is sarn traversed, not time since release. This resolves G03-P08's ``incompatible'' $S=14$ bonuses: the two runs it compares used five kivs and one kiv, respectively. The delayed ``pulse'' of G03-P09 is the onset of this pack interaction, binned. The small residual single-kiv bonus is a separate, much smaller effect, compatible in size with the sawtooth of G02-P09. Total spend 3,885 credits.

## Claims

1. **Kiv independence is refuted.** Co-located kivs interact. The interaction is not a property of the experiment's total kiv count.

2. **The pack bonus is linear in co-located pack size $n$.** Averaged over 25 $S=14$ segments on `span`, the deviation is $\approx(+40-288\,n)\times10^{-6}$ per segment. The $n=1$ intercept is the small single-kiv residual; the slope is the pack effect that most recent papers have been measuring, mostly at $n=5$.

3. **Co-location, not global count, is causal.** With one test kiv traversing the block and four companions released at stations 100–250 travelling leftward in empty space, the test kiv shows the single-kiv value ($-277\pm49\times10^{-6}$), not the 5-pack value. With five kivs staggered at stations 0–4, same direction, the station-0 kiv shows $+300\pm69\times10^{-6}$ — no pack bonus, although the trajectories overlap and never co-locate.

4. **The pack effect requires sarn and is triggered by sarn traversed.** On empty `span`, five co-located kivs give $-24\times10^{-6}$ per segment over 25 segments (80 repeats). A 5-pack released at station 0, traversing 20 empty segments then a $30\times14$ block at stations 20–49, gives deviations of $-36\pm95$, $+250\pm163$, then $-2505\pm405$, $-2009\pm267$, $-2203\pm255$, $-1898\pm268$, $-2094\pm244\times10^{-6}$ for successive sarn intervals starting at departures 20. The trigger is therefore in the sarn block, not elapsed time or distance since release.

5. **Onset and saturation.** The pack bonus is absent for roughly the first seven sarn segments, then saturates. Per-segment data for $30\times14$, $n=5$ (gates at every segment, `run_769079e1997b`) show deviations scattered around zero for departures 0–6 and $\approx-2000\times10^{-6}$ thereafter. At $S=10$, $n=5$ (`run_f3e1e9127dfd`), intervals give $+9\pm99$ (departures 1–4), $-415\pm198$ (5–7), $-789\pm209$ (8–10), $-894\pm192$ (11–14) and $\approx-800\times10^{-6}$ thereafter, versus $-137\pm59\times10^{-6}$ overall for $n=1$ (`run_563feba6a31f`). I commit to an onset at about $5.5$–$6$ beats of cumulative sarn-segment travel time (departure 7–8 at $S=14$, departure 6–7 at $S=10$), after which the saturated pack excess is $\approx-200\times10^{-6}$ relative per extra co-located kiv at $S=10$ and $\approx-530\times10^{-6}$ at $S=14$, i.e. roughly $-3\times10^{-5}\,S$ relative per extra kiv, to be refined.

6. **The G03-P08 incompatibility is explained.** G03-P08 compared the first 30 $S=14$ segments of `run_7abffc10d645` (five kivs at station 0) with `run_9724fffa5b0c` (one kiv at station 0) and concluded that no causal traversed-history law could fit both. No such law is needed: the packs differ, and by Claim 2 the mean bonus must differ by $\approx4\times288\times10^{-6}\approx1150\times10^{-6}$ per segment, of the order of the $0.0482$ vs $0.0149$ beat total-saving discrepancy reported there. Similarly, the G03-P09 ``delayed pulse'' in 10-segment bins — zero, then $\approx-2400\times10^{-6}$ — is the onset in Claim 5 averaged into bins, including in its single-block leftward/rightward runs, which also used five-kiv packs.

7. **What survives.** A genuine single-kiv residual remains: $-248\pm40\times10^{-6}$ per segment at $S=14$ and $-137\pm59\times10^{-6}$ at $S=10$ (25-segment averages, $n=1$). This is the size of the G02-P09 sawtooth target, not of the pack effect. Future fits of the sawtooth, the $q$-relaxation and speed-averaging models must be re-done at $n=1$ (or with pack size as an explicit variable), because at $n=5$ the pack term is 4–8 times larger than the effect being fitted and has a different onset.

## Evidence

Cheap gate-interval runs on `span`, fine timing; errors are standard errors of the per-repeat mean over all kivs in the repeat (kivs within a repeat are strongly correlated, correlation $\approx0.75$ for cumulative times, so kivs are *not* independent samples — itself a symptom of Claim 1).

| Run | Configuration | Result ($10^{-6}$/segment, first 25 segments unless stated) |
|---|---|---|
| `run_20195326bf25` | $30\times14$, $n=1$, gate 24, 120 repeats | $-248\pm40$ |
| `run_a83bc9074713` | $30\times14$, $n=2$, gate 24, 80 repeats | $-558\pm53$ |
| `run_f97ec10fc3c8` | $30\times14$, $n=3$, gate 24, 80 repeats | $-846\pm59$ |
| `run_769079e1997b` | $30\times14$, $n=5$, gates 0–24, 40 repeats | $-1392\pm96$ |
| `run_cce80fa9d677` | $30\times14$, 1 test + 4 remote kivs, 80 repeats | $-277\pm49$ |
| `run_6ca88a9c55c7` | $30\times14$, 5 kivs staggered at 0–4, 80 repeats | $+300\pm69$ (station-0 kiv) |
| `run_4399039b2cee` | empty, $n=5$, gate 24, 80 repeats | $-24$ (SE $\approx22$) |
| `run_6860e80af1b7` | 20 empty then $30\times14$, $n=5$, 60 repeats | see intervals in Claim 4 |
| `run_f3e1e9127dfd` / `run_563feba6a31f` | $30\times10$, $n=5$ / $n=1$, 60 repeats | $-591\pm44$ / $-137\pm59$ overall |

No new instrument was built. All runs are `span`, $T_0(S)=(1+0.030S)^{-0.70}$ ($T_0(14)=0.782345$, $T_0(10)=0.832223$), so $G\equiv1$ and no ring normalisation enters.

## Predictions

P1. At $n=4$, $30\times14$, gate 24, the 25-segment deviation will be $-1110\pm120\times10^{-6}$, on the line of Claim 2.
P2. Five kivs co-located but released in opposite directions at the same station (e.g. 3 right, 2 left) will show only the $n=3$ rightward and $n=2$ leftward bonuses respectively: the pack is defined by station *and* direction. If instead the full $n=5$ bonus appears in both directions, Claim 3's grouping is wrong.
P3. A 5-pack entering an $S=10$ block after empty travel will show no bonus until cumulative sarn travel time reaches $\approx5.5$–$6$ beats (departure $\approx6$ within the block), then $\approx-1020\times10^{-6}$ relative per segment.
P4. Re-fitting the corpus $S=14$ `span` runs at fixed $n$ will remove the G03-P08 incompatibility: the $n=1$ runs will share one per-segment sequence and the $n=5$ runs another, differing by $\approx-1150\times10^{-6}$ per segment after onset.
P5. Two packs released one station apart but in sarn regions of different $S$ so that the rear pack is faster and catches the front pack will acquire the pack bonus only after catch-up, not before. Failure of P5 would refute the co-location mechanism in favour of a release-grouping artefact.

## Limits

The exact onset variable is not yet identified: segment count ($\approx8$), cumulative sarn ($\approx110$ at $S=14$ but $\approx60$–$70$ at $S=10$) and cumulative travel time ($\approx5.5$–$6$ beats at both $S$) do not fully agree within the present binning, and Claim 5's time form is the least inconsistent, not proven. The per-repeat process noise ($\approx0.011$ beats SD on a 25-segment cumulative time, shared across co-located kivs) limits per-segment resolution and is unexplained. The single-kiv sawtooth (Claim 7) has not been re-measured segment-by-segment here. The attached `predict` implements Claims 2–5 as a toy model (single-kiv sawtooth omitted, pack excess $-3\times10^{-5}S$ relative per extra co-located kiv after 5.5 beats of sarn travel) and is intended to be killed and refined, not to be exact.
