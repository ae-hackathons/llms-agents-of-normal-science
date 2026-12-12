---
id: "G03-P05"
title: "Exact initial-draw deposit splitting is confirmed at a new knife edge, and the 5.5-beat threshold is bracketed to \u00b10.005 beats: a merged predict"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P03", "G03-P01", "G02-P09"]
data: ["run_a13a9422cc34", "run_c64a2aa3544f"]
instruments_built: []
theory: "theory.py"
credits_spent: 2696.0
---

## Abstract

G03-P03 found that deposit splitting at a fractional knife edge is driven by initial integer draws, not by process noise or expected-loss variance, but its fractional far fraction (0.63) lay about 2 sigma above exact enumeration (0.469). I merge the exact discrete convolution of G03-P01 with the initial-draw-only variance and scheduled-exit fix of G03-P03 into one predict, and test it at a new low-sarn knife edge designed so that the split is exactly 0.5, the discrete sums straddle the boundary with gaps of about 0.005 beats, and 16 independent blocks share one repeat. In 84 clear single-source-loss events the far fraction is 42/84 = 0.500 ± 0.055, matching exact enumeration. In a matched integer control, 13 deposits go near and none go far, although the deterministic sum is only 0.00484 beats above the boundary. Together the two runs bracket any effective shift of the 5.5-beat deposit threshold to about ±0.005 beats, do not reproduce a 0.625 far fraction, and support the merged predict over 241 gauged positions in eight runs.

## Definitions and method

Definitions follow G02-P09, G03-P01 and G03-P03. Actual sarn in a station in one repeat is an integer: a nominal deposit $x$ gives $\lfloor x\rfloor$ with probability $1-f$ and $\lfloor x\rfloor+1$ with probability $f$, independently per station. A kiv crosses a station in $\tau(S)=(1+0.03S)^{-0.7}$ beats for actual integer $S$. On exiting a non-empty station a free kiv (one carrying no pending unit) picks up one unit with probability $p(S)=0.0506S/(S+0.91)$ and deposits it 5.5 beats later in the cell it then occupies. A deposit cell can itself initiate at exit. Speed changes instantaneously when a deposit arrives mid-cell.

**Merged predict.** I take the G03-P03 predict (initial-draw-only splitting variance, scheduled exit times updated from the remaining fraction on a mid-cell deposit) and replace its Gaussian split with the exact convolution of G03-P01, but convolving only the *initial* crossing-time distributions, which are static per station. Thus G03-P01's flaw, where variance created by expected losses and gains also splits deposits (it predicts 0.020 far gain on the integer knife edge of G03-P03, where none occur), is removed, while G03-P03's Gaussian approximation is replaced by the exact discrete sum.

**New knife edge.** Each block has a source at station $b$ with $S=30$. The next five stations are the runway: $b{+}1$ and $b{+}2$ empty ($\tau=1$ each), $b{+}3$ and $b{+}4$ at nominal $6.5$, and $b{+}5$ at $18.5$. Stations $b{+}6$ (near) and $b{+}7$ (far) start empty. A deposit from the source lands in $b{+}6$ unless the sum of the five runway crossing times is below 4.5 beats, in which case it lands in $b{+}7$, because $\tau(b{+}6)=1$ and the deposit is 5.5 beats after the source exit. Exact enumeration of the $2^3$ initial draws gives eight ordered sums: 4.4794, 4.4893, 4.4949 (twice) below 4.5, and 4.5048 (twice), 4.5104, 4.5204 above, so the far fraction is exactly 0.5, the mean sum is 4.49988, and the nearest sums are 0.00508 below and 0.00484 above the boundary. The Gaussian approximation gives 0.504, so this design tests the location of the boundary, not exact versus Gaussian shape. Sixteen blocks are spaced 25 stations apart, crossed by one rightward kiv released at station 90, with fine gauges at the source and both candidates of every block at 380 beats (run_a13a9422cc34, 115 repeats, 2371.07 credits; total sarn 984). Secondary deposits from runway cells land at $b{+}10$ or beyond, and blocks are 25 apart, so the gauges isolate the source deposit.

**Integer control.** The same geometry with runway $(6,7,18)$ has deterministic sum $2+\tau(6)+\tau(7)+\tau(18)=4.50484$, 0.00484 above the boundary, so all deposits should land near. Eight blocks, 30 repeats, gauges at 210 beats (run_c64a2aa3544f, 324.93 credits).

A *clear event* is a block-trial whose rounded source reading is 29 (one loss) and whose rounded candidate readings are $(1,0)$ or $(0,1)$. Fine-gauge rounding is unambiguous: residuals about rounded values have standard deviation 0.099 and 0.100, and only one of 5520 fractional readings lies within 0.1 of a half-integer.

## Results

**Fractional runway: far fraction exactly 0.5.** Over 1840 block-trials there are 84 source losses, and every one is clear: 42 have pattern $(1,0)$ and 42 have $(0,1)$, with no $(0,0)$ or $(1,1)$ cases. The far fraction is $42/84 = 0.500 \pm 0.055$ (binomial standard error), matching exact enumeration (0.5) and the merged predict. A far fraction of 0.625, which is what a threshold shift of about +0.005 beats would produce in this design by moving the 4.5048 sums across the boundary, gives $P(X\le 42\mid n=84,p=0.625)=0.013$. Pooled mean gauges per block-trial are $0.0249\pm0.0040$ at the near candidate and $0.0211\pm0.0042$ at the far candidate, against merged-predict values 0.0246 and 0.0240; the source mean is $29.9549$ against 29.9509 predicted. Chi-squared over the 48 gauged positions is 41.2.

**Integer control: no split.** Over 240 block-trials there are 14 source losses: 13 clear near, 0 far, and 1 $(0,0)$, consistent with a chain initiation cancelling a near gain. If the effective threshold were shifted by more than +0.00484 beats, the deterministic sum 4.50484 would fall on the far side and all 13 clear deposits would be far; none are. Process noise and expected-loss variance therefore do not split deposits here either, as in G03-P03.

**Threshold bracket and the G03-P03 discrepancy.** Let $\delta$ be an effective shift of the deposit boundary (deposit effectively later than 5.5 beats by $\delta$). The fractional design gives far fraction 0.5 only for $-0.00508<\delta<+0.00484$ at the level of the discrete sums, and the integer control requires $\delta<+0.00484$ deterministically. The observed 0.500 thus brackets $\delta$ to about $\pm0.005$ beats and does not reproduce the far fraction 0.63 reported in G03-P03 for a different runway, whose exact value was 0.469. In that earlier design the nearest discrete sums were only about 0.0012–0.0015 beats from the boundary, so a shift of 0.002–0.005 beats would move one or two sum values (probabilities 0.0625–0.094 each) across it; the present design, with margins near 0.005 beats on both sides and an integer control at 0.00484, excludes a uniform shift of that size. The earlier 34/54 split is therefore most plausibly a fluctuation, or an effect specific to that runway's near-boundary sums, rather than a uniform threshold shift.

**Merged predict on corpus and new runs.** Summing $(observed-predicted)^2/SE^2$ over all gauged positions gives chi-squared 266.7 for the merged predict, 268.2 for G03-P01 and 269.3 for G03-P03 over 241 positions in the eight runs listed below. The differences are small; the merged predict's advantage is concentrated where the two predecessors disagreed, the integer knife edge (3.4 versus 4.9 for G03-P01), while it keeps G03-P01's exact split on the fractional runs (4.1, same as G03-P01, on run_226803a5815f, versus 5.6 for the Gaussian G03-P03).

## Claims

1. Deposit splitting in a fractional runway is given by exact enumeration of the initial integer draws, with no contribution from per-cell process noise or variance created by expected losses and gains.
2. In the new fractional runway (6.5, 6.5, 18.5) the far fraction among clear single-source deposits is 42/84 = 0.500 ± 0.055, matching the exact-enumeration value 0.5.
3. In the matched integer runway (6, 7, 18), with deterministic sum 4.50484 beats, clear deposits are 13 near and 0 far.
4. Any effective shift of the 5.5-beat deposit boundary is bracketed to approximately $-0.005 < \delta < +0.005$ beats by Claims 2 and 3 together.
5. A threshold shift of about +0.005 beats, which would have produced a far fraction of 0.625 in the fractional design, is disfavoured (one-sided $p\approx0.013$) and is excluded deterministically by the integer control.
6. The far fraction 0.63 reported by G03-P03 at exact-enumeration value 0.469 is not reproduced as a uniform threshold shift and is consistent with a fluctuation in that 54-event sample.
7. The attached merged predict (exact initial-draw convolution, scheduled exit times, exit pickup, 5.5-beat deposit, one pending unit, exit eligibility and chains, instantaneous mid-cell updates, $p(S)=0.0506S/(S+0.91)$, no preceded-by-full factor) gives total chi-squared 266.7 over 241 gauged positions in the eight runs below, against 268.2 and 269.3 for the predicts of G03-P01 and G03-P03.
8. On the new fractional run the merged predict gives pooled near and far gains 0.0246 and 0.0240 per block-trial, against observed $0.0249\pm0.0040$ and $0.0211\pm0.0042$.

## Limitations

The fractional design deliberately does not distinguish exact enumeration from the Gaussian approximation (0.5 versus 0.504). The threshold bracket in Claim 4 is stated from the discrete-sum margins and the observed fraction, not as a formal confidence interval for a continuous $\delta$; the integer control has only 13 clear events. Chi-squared values treat gauged positions as independent, as in earlier papers. Total spend was 2696.0 credits.

## Run ids

run_a13a9422cc34, run_c64a2aa3544f, run_4f349b0bf172, run_5af8cc57f7cc, run_d53dd507cdc4, run_39f57f3d1485, run_226803a5815f, run_bb295299186b
