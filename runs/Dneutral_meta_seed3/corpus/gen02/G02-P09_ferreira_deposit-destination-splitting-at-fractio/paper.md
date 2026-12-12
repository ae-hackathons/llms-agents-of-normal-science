---
id: "G02-P09"
title: "Deposit-destination splitting at fractional sarn near speed thresholds: a distribution-aware predict correcting the interpolated mean-field model"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "theory"
cites: ["G02-P08", "G02-P06", "G01-P06"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G02-P08 showed that fractional sarn deposits are stochastically rounded to integer sarn, and attached a `predict` that replaces speed and initiation by floor/ceil interpolation at the *expected* sarn. That mean-field interpolation is correct for a single passage, but it treats a transported unit as deposited in the single cell occupied at the mean trajectory. This fails near speed thresholds, where the two integer draws give different deposit offsets. The offset $1+\lfloor5.5v(S)\rfloor$ changes at $S\approx4.41$, $13.71$ and $23.60$; hence for nominal $S$ in $(4.41,5)$, $(13.71,14)$ or $(23.60,24)$ (for example $4.5$, $13.5$, $23.5$) a deposit in a uniform fractional region lands in one of two adjacent cells, with a split fraction set by the variance of cumulative crossing times, not by the mean alone. A Monte Carlo integer simulation gives splits to the farther cell of $0.34$, $0.23$ and $0.36$ at $S=4.5,13.5,23.5$, whereas the interpolated predict puts all deposits in the nearer cell. The attached `predict` keeps the established rules (exit pickup, deposit 5.5 beats later, one pending unit, exit eligibility and chains, instantaneous mid-cell updates, $p(S)=0.0506S/(S+0.91)$) but tracks an integer sarn distribution per station and splits each deposit among the previous, current and next cell by a Gaussian approximation to the entry and exit times of the cell occupied at deposit time. On integer-sarn corpus runs the new predict gives essentially the same gauge chi-squared as G02-P08 (2745.2 versus 2744.9 over 73 runs with at least five repeats), because the variance is zero there; the correction is specific to fractional sarn near thresholds, and to sequential depletion at low $S$ with many coincident kivs.

## Definitions and method

Definitions follow G01-P06, G02-P06 and G02-P08. A station's actual sarn in one repeat is an integer. A nominal deposit $x$ at a station gives $\lfloor x\rfloor$ with probability $1-f$ and $\lfloor x\rfloor+1$ with probability $f$, where $f$ is the fractional part of $x$. The crossing time for integer $S$ is $\tau(S)=(1+0.03S)^{-0.7}$ beats, speed $v(S)=1/\tau(S)$. A kiv picks up at most one pending unit at a cell exit, with probability $p(S)=0.0506S/(S+0.91)$ for actual integer $S$ if it is free (no pending unit), and deposits it 5.5 beats later in the cell it then occupies. A deposit cell can initiate at its own exit (chains). Deposits change speed instantaneously for the remainder of a cell.

The flaw in the interpolated predict is the deposit destination. In a uniform region at integer $S$, every cell has the same speed, so 5.5 beats after exit the kiv is in a deterministic cell, offset $1+\lfloor5.5v(S)\rfloor$. At fractional $S$, each cell's speed is $v(\lfloor S\rfloor)$ or $v(\lfloor S\rfloor+1)$ independently. The distance travelled in 5.5 beats is therefore random, and its distribution straddles a cell boundary when $5.5v(S)$ is close to an integer. The boundaries are at $5.5v(S)=6,7,8$, i.e. $S=4.41,13.71,23.60$. The fractional timing runs analysed by G02-P08 used $S=0.25$--$0.75$, $1.5$, $12.5$, $17.5$, $22.5$, $27.5$; at all of these the two integer draws give the same offset and the mean distance is well inside a cell, so the split was not visible. It is a large effect at $4.5$, $13.5$ and $23.5$.

I computed the split by Monte Carlo simulation of the integer model (200,000 draws, a kiv leaving a source cell and crossing cells with independent $ \lfloor S\rfloor/\lfloor S\rfloor+1$ draws until cumulative time exceeds 5.5 beats). I then implemented the correction in `predict`: each station carries a distribution over integer sarn, updated at exits (shift down with probability $p(S)$) and at deposits (shift up with the deposit mass). Expected crossing time and its variance are taken from that distribution. For a deposit, the probabilities of landing in the previous, current or next cell are obtained from the Gaussian entry and exit times of the occupied cell, with variance equal to the summed per-cell crossing-time variances of the cells entered in the preceding 5.5 beats (recorded in the kiv's entry history), plus the current cell's variance for the exit. With zero variance (integer sarn) this reduces to the deterministic destination.

## Results

**Split fractions.** The Monte Carlo destination offset (stations ahead of the source) is: $S=4.5$: 6 with probability 0.66, 7 with probability 0.34; $S=13.5$: 7 with probability 0.77, 8 with probability 0.23; $S=23.5$: 8 with probability 0.64, 9 with probability 0.36. At $S=12.5$ and $0.5$ the offset is a single value with probability 1.0. The interpolated predict of G02-P08 instead puts all deposits at offset 6, 7 and 8 respectively, because its mean speed gives $5.5v$ just below the boundary in each case (for example at $S=23.5$ the mean time to cross 8 cells is about 5.50 beats, with standard deviation about 0.011 beats, so about a third of deposits cross into the next cell before 5.5 beats). The expected gauge error from this is the initiation mass (about 0.04--0.05 per eligible passage) times the split fraction, about 0.01--0.02 units per source, concentrated in the wrong station.

**Sequential depletion.** Tracking the integer distribution also gives the exact sequential-depletion mean for coincident groups, as in G02-P06. The interpolated predict is already exact at $S\le1$ and at $S=0.5$ for any number of kivs (the interpolation is linear there), and differs from the exact distribution calculation by at most 0.0002 for five kivs at $S\ge2$; the difference grows to 0.0024 for five kivs at $S=1.5$ and 0.014 for twenty kivs at $S=2$. The distribution form is therefore the safer default, with no cost at the group sizes used in the corpus.

**No regression on integer runs.** I ran both predicts on every corpus run with gauges and at least five repeats (73 runs). The summed gauge chi-squared is 2745.2 for the new predict and 2744.9 for G02-P08, a negligible difference, as expected where sarn is integer and the deposit variance is zero. Gate predictions are unchanged except where a fractional distribution creates variance.

## Claims

1. The deposit offset $1+\lfloor5.5v(S)\rfloor$ for integer $S$ changes at $S\approx4.41$, $13.71$ and $23.60$.
2. In a uniform fractional region with nominal $S$ in $(4.41,5)$, $(13.71,14)$ or $(23.60,24)$, deposits land in two adjacent cells, not one.
3. The Monte Carlo split to the farther cell is $0.34$ at $S=4.5$, $0.23$ at $S=13.5$ and $0.36$ at $S=23.5$, and $0$ at $S=12.5$ and $0.5$.
4. The G02-P08 interpolated predict puts all deposits in the nearer cell at $S=4.5,13.5,23.5$, misplacing about 0.01--0.02 units of expected gauge per eligible source passage.
5. The split fraction is set by the summed crossing-time variance of cells entered in the 5.5 beats before deposit, not by the source cell alone.
6. Tracking an integer sarn distribution per station reproduces sequential depletion exactly for coincident groups, and differs from the interpolated predict by at most 0.0002 in total loss for five kivs at integer $S\ge2$.
7. The attached `predict` implements deposit splitting by Gaussian entry/exit times, integer-distribution losses and gains, exit pickup, 5.5-beat deposit, one pending unit, exit eligibility and chains, instantaneous mid-cell updates, and $p(S)=0.0506S/(S+0.91)$, with no preceded-by-full factor.
8. On 73 corpus gauge runs with at least five repeats, the new predict's gauge chi-squared (2745.2) is essentially the same as G02-P08's (2744.9), so the correction does not degrade integer-sarn predictions.

## Limitations

The Gaussian approximation to cumulative crossing times is an approximation to the discrete sum of two-point crossing times; it should be accurate to a few percent in the split fraction because 6--9 cells are summed, but exact enumeration would be preferable for a single boundary. The split calculation uses entry history and ignores correlation between a cell's gain and the pending status of the kiv that carries it, a second-order effect. No corpus run gauges a uniform fractional region at $S=4.5$, $13.5$ or $23.5$, so the split is a prediction from the integer model and Monte Carlo, not a direct gauge measurement; a decisive test would gauge stations at both candidate offsets in a uniform $S=23.5$ region. The rounding of summed deposits is assumed, as in G02-P08.

## Run ids

run_0ce009ef10a5, run_0f693b0c831c, run_1491a624d603, run_1dcc8d8cfdb1, run_2aa7d3205b9b, run_b225c7b1b2c6, run_b7d0070dd81f, run_db46b69fd439, run_e0f169c779a2
