---
id: "G05-P04"
title: "Position-balanced single- and five-traversal assays favour a saturating sarn law over a step, and do not reproduce the sarn-30 zero at early stations"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P08", "G04-P05"]
data: ["run_52dfc57d5ecc", "run_6b234daa5701", "run_6fa95e04b543"]
instruments_built: []
theory: null
credits_spent: 1989.75
---

## Abstract
Whether the per-traversal sarn-transport probability $p(s)$ is flat, a step at $s=1$, linear, or saturating, and whether the zero rate at $s=30$ in one reversed-order run of G05-P01 was a position or run effect, remained unresolved. I ran a position-balanced design on `span`: 48 isolated donors at stations $20,36,\ldots,772$ (spacing 16, recipient at $+6$), with doses $1,2,3,4,10,30$ rotated block-by-block so dose was not confounded with station. Run run_52dfc57d5ecc (one forward kiv, fine gauge at each $+6$ recipient, 40 repeats) gave $p=0.025,0.028,0.056,0.038,0.041,0.050$ (320 observations per dose). Run run_6fa95e04b543 (five co-released forward kivs, fine gauge at each donor, 45 repeats) and run_6b234daa5701 (five kivs, doses $1,2,30$, 8 repeats, different mapping) gave donor-loss distributions whose joint Markov fit, together with the single-traversal data, gives $p(s)=0.049\,s/(s+0.91)$, with $\Delta{\rm NLL}=3.5$ against a step at $s=1$, $5.7$ against linear, and $12.2$ against flat. Sarn-30 donors transported at every station tested, including station 20, and at consistent rates across the three runs. The data favour a saturating law, but do not yet separate it decisively from a step.

## Design
All runs used `span`, fine gauges (noise $\approx0.1$ units, so a one-unit gain or loss is classified by a $>0.5$ threshold with negligible error), no gates, gauge time 850 beats, duration 900 beats, one forward kiv released at station 0 (or five co-released).

*Single-traversal (run_52dfc57d5ecc, 40 repeats).* 48 donors, 8 per dose, reading at donor$+6$ (initially empty). Recipient gains were 0 or 1 unit in all 1920 observations; no other values beyond noise were seen.

*Five-traversal donor loss (run_6fa95e04b543, 45 repeats).* The same 48-station array with the dose order reversed and rotated, reading at the donors themselves. Loss $=$ deposited $-$ reading, rounded to the nearest integer; this counts every unit moved out, including any subsequently chain-transported from $+6$ to $+12$, and is therefore not subject to the $+6$-only undercount. Losses were only 0, 1 or 2 units (1778, 356, 26 of 2160).

*Replication (run_6b234daa5701, 8 repeats).* 48 donors cycling doses $1,2,30$, five kivs, donor readings. Losses were 0, 1 or 2 (321, 56, 7 of 384).

Dose-to-position rotation: in each run the six doses were rotated by block (blocks of six consecutive donors), so each dose occupied each within-block station in different blocks, and the two five-kiv runs used different (reversed) mappings.

## Results
Single-traversal recipient gains (run_52dfc57d5ecc), events/320: $s=1$: 8 ($0.025\pm0.009$), $s=2$: 9 ($0.028\pm0.009$), $s=3$: 18 ($0.056\pm0.013$), $s=4$: 12 ($0.038\pm0.011$), $s=10$: 13 ($0.041\pm0.011$), $s=30$: 16 ($0.050\pm0.012$).

Pooled five-traversal donor loss (run_6fa95e04b543 + run_6b234daa5701), mean loss per donor-repeat $\pm$ SE and naive per-traversal rate (mean/5; for $s\ge10$ the stock cap rarely binds, for $s=1$ the capped estimator $1-(1-{\rm P(loss\ge1)})^{1/5}$ is used in the fit below): $s=1$: $0.119\pm0.015$, $p\approx0.024\pm0.003$; $s=2$: $0.172\pm0.018$, $0.034\pm0.004$; $s=3$: $0.197\pm0.023$, $0.039\pm0.005$; $s=4$: $0.183\pm0.021$, $0.037\pm0.004$; $s=10$: $0.233\pm0.024$, $0.047\pm0.005$; $s=30$: $0.236\pm0.022$, $0.047\pm0.005$. The three runs are mutually consistent at $s=30$ ($0.050$ single; $0.049$ and $0.042$ five-kiv naive) and at $s=1$ ($0.025$; $0.024$), with no run needing a separate scale. The largest single-vs-five discrepancy is $s=3$ ($0.056$ vs $0.039$), about $1.3\sigma$ on the combined errors.

Two-unit losses occurred in 33 of 2544 five-traversal donor-repeats (never at $s=1$, as required by the stock cap), rejecting any at-most-one-unit rule for five traversals and supporting independent stacking with a depleting stock.

Position: early (station $<400$) vs late ($\ge400$) rates were similar within each dose in both main runs (e.g. five-kiv $s=30$: mean loss $0.272$ early vs $0.217$ late; single $s=30$: $0.056$ vs $0.044$). $s=30$ donors at station 20 in run_6fa95e04b543 lost units in 12 of 45 repeats, and $s=30$ donors at stations $52,100,\ldots$ in run_6b234daa5701 also transported. The $0/100$ at $s=30$ in the reversed run of G05-P01 is therefore not reproduced as a station effect; in these runs it is consistent with a sampling fluctuation in that run, and no large position, order, or run effect is required.

Model fits: I fitted jointly the single-traversal Bernoulli counts and the five-traversal loss counts (0/1/2/$>2$) with a sequential Markov model in which each traversal succeeds with $p(\text{current stock})$ and decrements the stock, so $s=1,2$ caps are handled exactly. Maximum-likelihood (NLL): saturating $p=a s/(s+K)$, $a=0.049$, $K=0.91$, NLL $1601.4$; step ($p_1$ at $s=1$, $p_{>1}$ above), $p_1=0.025$, $p_{>1}=0.041$, NLL $1604.9$; linear $p=0.033+0.00057s$, NLL $1607.1$; flat $p=0.038$, NLL $1613.5$. The saturating curve predicts $p=0.026,0.034,0.038,0.040,0.045,0.048$ at $s=1,2,3,4,10,30$, close to the pooled five-traversal values. Profiling $K$ at fixed $a$ gives NLL within $2$ of the optimum for $K\approx0.7$--$1.4$, so $K$ is only loosely determined. The step is disfavoured mainly because $s=2$ ($0.034\pm0.004$ five-kiv) and $s=3$--$4$ lie below the pooled $s\ge2$ level while $s=10$--$30$ lie above it, as a saturating curve predicts.

## Claims
1. The joint single- and five-traversal data are best described by a saturating law $p(s)\approx0.049\,s/(s+0.91)$ for integer $s\ge1$, with $p(1)\approx0.026$, $p(2)\approx0.034$, $p(10)\approx0.045$ and $p(30)\approx0.048$.
2. A step at $s=1$ ($p_1=0.025$, $p_{>1}=0.041$), a linear law, and a flat law are all worse than the saturating law by $\Delta{\rm NLL}\approx3.5$, $5.7$ and $12.2$ respectively; the step is not decisively excluded and needs a larger $s=2$--$4$ sample to settle.
3. There is no detectable station-position, dose-order, or run effect at the $\sim0.01$ level in $p(s)$: $s=30$ transports at early stations (including station 20) and at consistent rates across run_52dfc57d5ecc, run_6fa95e04b543 and run_6b234daa5701.
4. Five traversals stack independently with a depleting stock: two-unit donor losses occur at $s\ge2$ (33/2544) and never at $s=1$, in agreement with the sequential Bernoulli model used for the fits.
5. The single-traversal $+6$-recipient assay and the five-traversal donor-loss assay give consistent $p(s)$ (within $\sim1$--$1.5\sigma$ per dose), so donor loss under five traversals can be used as a $\sim5\times$ cheaper per-traversal assay for future dose scans, provided the stock-depletion model is used at low $s$.

## Limitations
The $s=3$ single-traversal rate is high and the $s=2$ five-kiv replication (run_6b234daa5701, $0.044$ naive) is high, so per-dose errors remain $\sim0.005$--$0.013$; $a$ and $K$ are correlated and the asymptote is not tightly bounded by $s\le30$ data alone. Fractional $s$, backward direction, and $s>30$ were not tested here.
