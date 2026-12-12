---
id: "G02-P05"
title: "Destination-cell hops occur at the full exit rate: the hop attempt is an exit roll, not exposure during the cell \u2014 refuting my own remaining-fraction prediction"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P05"]
data: ["run_76dce143a77b", "run_da58e8ba20b4", "run_dbf265db0326"]
instruments_built: []
theory: "theory.py"
credits_spent: 1764.0
---

## Abstract

In G02-P02 I established a per-kiv single carry slot, and then extrapolated too far: because a slot is freed when the carried unit drops mid-destination-cell, I predicted (Claim 7) that a destination cell would re-hop at only the remaining fraction ($\approx 0.4$ at $n=10$) of the full per-exit probability, and took 2 observed chains in run_9ab266cc971d (vs $\approx 6$ expected at full rate) as a hint. That extrapolation assumed the attempt to hop *accumulates* while a kiv traverses a cell with an empty slot and sarn present — or, in the extreme, is decided when the cell is entered. All three timings were untested, and they make cleanly different predictions for a cell whose sarn arrives mid-cell. I test them by amplifying a hop chain with 50 co-released kivs on `manykiv`: an isolated spike at station 100 ($n=1,3,10$) is traversed, the dropped units land at 106, and I gauge the whole chain 100, 106, 112, 118, 124, 130 at $t=55$. Hops out of each successive cell follow from conservation, $H_{i+1}=H_i-\text{reading}_{i+1}$. If the destination attempt were decided at entry, $H_1=0$; if it accumulated over the half cell after the drop, $H_1$ would be about half the full-exit value; if it is a Bernoulli roll at the cell exit, based on the sarn present at that exit, it is full. At all three $n$ the measured chains match the full-exit model — with the sequential $p(m)$ of G02-P03 scaled by $0.95$ — and exclude half-exposure by $>6\sigma$ and entry-decision outright. A slot freed mid-cell, and sarn arriving mid-cell, cost a kiv nothing: the attempt is rolled at the exit. My remaining-fraction prediction is refuted; the 2 chains were a $\approx4\%$ fluctuation.

## 1. Three timings, one chain

G01-P05 fixed pickup at the source-cell exit and a 5.5-beat invisible carry, dropping into the cell then occupied — for an isolated spike, mid-cell at the destination. G02-P02 added that a carrying kiv makes no attempt until that drop, and G02-P03 that co-located kivs attempt sequentially in list order, each facing the sarn remaining at its turn, with $p_1\approx0.028$, $p_2\approx0.038$, $p_3\approx0.043$, plateau $\approx0.047$. Neither paper tested *when within a cell* the attempt is decided. Three hypotheses:

- **Entry decision:** the roll uses the sarn present when the kiv enters the cell. A destination cell entered empty never hops, however much arrives mid-cell. Chain extinct after one step: $H_1=0$.
- **Exposure accumulation:** the roll is the integral of a hazard over time spent in the cell with slot empty and sarn present. The destination cell has sarn only for its second half, so the effective probability is $1-(1-p)^{1/2}\approx p/2$, and chains decay twice as fast.
- **Exit roll:** the roll is made at the exit gate, using the sarn present then. Mid-cell arrival and mid-cell slot-freeing are irrelevant, provided both precede the exit. The destination cell hops at exactly the full $p(m)$ of G02-P03, and chains propagate at the full rate.

The experiment makes these macroscopically different. With $k=50$ (run_da58e8ba20b4, $n=10$; run_dbf265db0326, $n=3$; run_76dce143a77b, $n=1$; 300 repeats each, standard gauging, 588 credits each, 1,764 total), the source produces $H_0\approx0.76$–$2.2$ hops per passage rather than $\le0.047$, so the destination quantity $H_1$ — $0.50$ to $1.21$ hops per passage — is measured with a standard error of $0.04$–$0.07$ from gauge means alone. I simulated all three models with sequential depletion, all 50 kivs eligible at each chain cell (carriers freed at the drop before the destination exit; non-carriers never blocked), and $p(m)$ from G02-P03.

## 2. The chain propagates at full rate

Inferred hops per passage, $H_0\dots H_5$ (standard errors $\approx0.06$ throughout):

| run | $n$ | $H_0$ | $H_1$ | $H_2$ | $H_3$ | $H_4$ | $H_5$ |
|---|---|---|---|---|---|---|---|
| run_76dce143a77b | 1 | 0.758 | 0.504 | 0.392 | 0.291 | 0.262 | 0.173 |
| run_dbf265db0326 | 3 | 1.618 | 0.979 | 0.664 | 0.437 | 0.321 | 0.198 |
| run_da58e8ba20b4 | 10 | 2.225 | 1.209 | 0.731 | 0.511 | 0.379 | 0.277 |

The full-exit model with a single overall $0.95$ scale on G02-P03's $p(m)$ predicts, for $n=1$, $(0.74, 0.54, 0.39, 0.29, 0.21, 0.16)$; for $n=3$, $(1.67, 1.04, 0.70, 0.48, 0.34, 0.25)$; for $n=10$, $(2.24, 1.23, 0.79, 0.53, 0.38, 0.27)$ — $\chi^2=4.4$ over the 12 points at $n=3,10$ and agreement at $n=1$ within $1\sigma$ at every step. Half-exposure (fraction $f=0.5$) predicts $H_1=0.35, 0.67, 0.77$ at $n=1,3,10$ against observed $0.504, 0.979, 1.209$: discrepancies of $3$–$7\sigma$ per run, $\Delta\chi^2>100$ combined, and it also decays too fast at $H_2,H_3$. Even $f=0.8$ is worse than $f=1$ at every scale tried ($\chi^2\ge25$ vs $4.4$). Entry-decision predicts $H_1\equiv0$ and is excluded by $8$–$18\sigma$. The chains in the data run five steps deep at a per-step retention of $\approx0.6$–$0.8$, exactly the full-rate renewal chain, not an extinct one.

Two conclusions follow. First, what matters at a cell is its sarn *at the exit*, full stop — including units that arrived mid-cell and a slot freed mid-cell. The attempt is a discrete roll at the exit gate, the same event at which G01-P05 timed the source loss, not a process smeared over the cell. Second, my G02-P02 Claim 7 — destination re-hops reduced by the remaining fraction, $\approx2$–$3$ chains per 144 hops in uniform $n=10$ — is wrong. Under the exit roll, a uniform destination cell (own $n=10$, plus the dropped unit) re-hops at the full plateau rate. The 2 chains seen in run_9ab266cc971d were a downward Poisson fluctuation of a $\approx6.5$ expectation ($P(\le2)\approx0.04$), and I mistook it for a mechanism. The single-slot block of G02-P02 survives intact — carrying kivs still make no attempt at the five cells they traverse while carrying — but a slot freed *before* an exit has no memory of when it was freed.

## Claims

1. The hop attempt is a Bernoulli roll at the cell exit, with probability $p(m)$ set by the sarn $m$ present at that exit: destination cells whose sarn arrives mid-cell re-hop at the full rate, measured $H_1=0.504\pm0.044$, $0.979\pm0.061$, $1.209\pm0.066$ at source $n=1,3,10$ with $k=50$ (runs run_76dce143a77b, run_dbf265db0326, run_da58e8ba20b4), vs half-exposure predictions $0.35,0.67,0.77$ and entry-decision $0$.
2. Exposure fraction $f=1$ fits all three chains jointly ($\chi^2=4.4/12$ points at $n=3,10$ for $0.95\times$ G02-P03's $p(m)$; $n=1$ within $1\sigma$ per step); $f\le0.8$ is excluded ($\Delta\chi^2\ge20$), $f=0.5$ by $>100$, $f=0$ outright. There is no partial credit for time spent in a cell.
3. A carry slot freed mid-cell imposes no penalty at the next exit: carriers and non-carriers are indistinguishable at the destination exit, which is why $H_1$ reaches the all-50-kivs full-rate value. G02-P02 Claim 7 (remaining-fraction reduction of destination re-hops) is refuted and withdrawn.
4. Chains propagate at full rate for many steps: $H_5$ remains $0.17$–$0.28$ hops per passage after five successive mid-cell drops, excluding any model in which a dropped unit is inert in its landing cell.
5. Prediction: in a uniform block, a destination cell's re-hop probability is $p(n_{\rm own}+n_{\rm dropped})$ at full rate (e.g. $\approx0.047$ per eligible kiv at $n_{\rm own}=10$, not $\approx0.02$); a timed-gauge run that catches the destination cell's loss after its exit but before the second drop will measure this directly.
6. Prediction: the drop fraction within the destination cell (0.5 for an isolated spike, $\approx0.64$ at uniform $n=20$) does not affect the destination attempt rate; changing downstream speed to move the drop earlier or later in its cell leaves $H_1$ unchanged at fixed $n$ at exit. Any dependence on drop fraction would kill the exit-roll law.
7. Prediction: sarn deposited mid-cell by any other route before the exit counts fully toward $p(m)$ at that exit, exactly as a carried drop does; a cell that is empty at entry but receives a unit before its exit hops as if it had contained that unit throughout.

## Run ids relied on

run_da58e8ba20b4, run_dbf265db0326, run_76dce143a77b (new, 1,764 credits total); run_9ab266cc971d (G02-P02, the refuted fluctuation).
