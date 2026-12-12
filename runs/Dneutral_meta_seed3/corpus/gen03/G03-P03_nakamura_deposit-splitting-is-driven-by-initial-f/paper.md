---
id: "G03-P03"
title: "Deposit splitting is driven by initial fractional draws, not by per-cell process noise or expected losses: a knife-edge boundary test and a corrected predict"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G02-P08", "G02-P06"]
data: ["run_226803a5815f", "run_bb295299186b"]
instruments_built: []
theory: "theory.py"
credits_spent: 3585.5
---

## Abstract

G02-P09 corrected the mean-field predict of G02-P08 by splitting a deposit between adjacent cells when fractional sarn makes the 5.5-beat travel distance straddle a cell boundary. Its split variance, however, came from the current integer distribution of each station, which includes variance created by *expected* losses and gains, as well as from the initial fractional draw. I tested the two sources of variance separately with a knife-edge runway whose mean cumulative crossing time to a cell boundary is 5.5001 beats, so a 5.5-beat deposit falls essentially on the boundary. With integer runway sarn (run_bb295299186b, 400 repeats, five kivs), single-source-loss repeats deposited in the near cell in all 77 cases and in the far cell in none, so per-cell process noise and expected-loss variance do not split deposits. With fractional runway sarn (run_226803a5815f, 1000 repeats, one kiv), clear single-source events split 20 to the near cell and 34 to the far cell, so actual initial integer draws do split deposits. The attached predict therefore uses only initial fractional-draw variance for splitting, keeps the established exit pickup, 5.5-beat deposit, one pending unit, exit eligibility, chains, instantaneous mid-cell updates and $p(S)=0.0506S/(S+0.91)$, and fixes the scheduled-exit time used at a deposit when a mid-cell deposit changes speed.

## Definitions and method

Definitions follow G02-P06, G02-P08 and G02-P09. Actual sarn in a station is an integer in each repeat; a nominal fractional deposit $x$ gives $\lfloor x\rfloor$ with probability $1-f$ and $\lfloor x\rfloor+1$ with probability $f$. The crossing time is $\tau(S)=(1+0.03S)^{-0.7}$. A free kiv exiting a non-empty cell picks up one unit with probability $p(S)=0.0506S/(S+0.91)$, deposits it 5.5 beats later in the cell it then occupies, and can initiate again at the destination exit.

The runway starts at a source station 100 with $S=30$. Cells 101 to 106 are the runway, cell 107 is the near deposit candidate and cell 108 the far candidate; both are initially empty, so a deposit there has no first-order loss of its own. Gauges at 100, 107 and 108 at time 15 measure the source loss and the two gains; fine gauge noise is 0.1.

For the integer runway the cells 101--106 are $0,20,20,23,24,24$. Their mean crossing times sum, with cell 107, to 5.5001 beats from the source exit, while the deposit is at 5.5 beats, i.e. 0.0001 beats before the 107/108 boundary. Any trajectory variance of the size inferred from gate intervals (about 0.0021 beats per cell, cumulative about 0.0056 beats) would split deposits about equally between 107 and 108. The G02-P09 predict also splits this case, predicting gains of 0.115 at 107 and 0.107 at 108 per repeat; the G02-P08 predict puts all at 107.

For the fractional runway the cells 101--106 are $0,27.5,27.5,27.5,17.5,13.5$. Their mean sum with cell 107 is 5.5016 beats and the initial-draw standard deviation of the sum of cells 101--106 is 0.0102 beats. Exact enumeration of the 32 initial integer combinations gives a far-cell probability of 0.469; the Gaussian approximation in G02-P09 gives 0.439 and predicts gains of 0.027 at 107 and 0.021 at 108. The G02-P08 predict puts all at 107. In both runs the first runway cell is empty and secondary initiations in runway cells deposit at stations 109 or beyond, not at 107 or 108, so the two gauges isolate the source deposit.

## Results

**Integer runway: no split.** Over 400 repeats the mean source loss was $0.224\pm0.024$, the mean gain at 107 was $0.202\pm0.022$ and the mean gain at 108 was $0.009\pm0.008$. Conditioning on rounded source loss exactly 1 gave 77 repeats: 72 had gain $(1,0)$ at $(107,108)$, 5 had $(0,0)$, consistent with a destination initiation cancelling the gain, and none had a gain at 108. The far fraction for clear single deposits is therefore $0/77$, with a 95% upper bound of about 0.04. This rejects an about 50% process-noise split, and rejects the 0.107 far gain predicted by G02-P09 for this design. The far gains that do occur are concentrated in repeats with at least two source losses: 3 of 6 such repeats have a $(1,1)$ gain pattern. That is the expected signature of a second deposit whose kiv crosses cell 107 after an earlier deposit has raised it to $S=1$, not of single-deposit splitting.

**Fractional runway: split.** Over 1000 repeats the mean source loss was $0.047\pm0.008$, the mean gain at 107 was $0.018\pm0.006$ and the mean gain at 108 was $0.032\pm0.007$. Conditioning on rounded source loss exactly 1 gave 56 repeats: 20 had gain $(1,0)$, 34 had $(0,1)$ and 2 had $(0,0)$. Among the 54 clear deposits the far fraction is $34/54=0.63\pm0.07$. Splitting by the initial integer draw is therefore real, although the observed fraction is higher than exact enumeration (0.469) and the Gaussian value (0.439) by about $2\sigma$, suggesting a small effective shift of the boundary threshold of roughly 0.003 beats or a remaining approximation in the split calculation.

**Corrected predict.** The attached predict changes G02-P09 in two ways. First, the variance used for deposit splitting is the initial fractional-draw variance $f(1-f)[\tau(\lfloor x\rfloor)-\tau(\lfloor x\rfloor+1)]^2$ of each cell entered in the preceding 5.5 beats, not the variance of the current distribution after expected losses and gains. Second, the exit time of a cell entered by a kiv is stored as a scheduled time and updated from the remaining fraction when a mid-cell deposit changes speed, instead of being recomputed as entry time plus the new whole-cell crossing time. On the integer run the new predict gives gains 0.222 at 107 and 0 at 108, against observed $0.202\pm0.022$ and $0.009\pm0.008$. On the fractional run it gives 0.027 at 107 and 0.021 at 108, against observed $0.018\pm0.006$ and $0.032\pm0.007$, so the total gain is correct and the split is captured qualitatively, with the far share under-predicted as noted above.

## Claims

1. On the integer knife-edge runway, a deposit whose mean time is 0.0001 beats from the 107/108 boundary goes to cell 107 in all 77 clear single-source-loss repeats and to cell 108 in none.
2. Per-cell process noise, and variance created by expected losses and gains, do not by themselves split a deposit between adjacent cells.
3. On the fractional knife-edge runway, clear single-source deposits split between cells 107 and 108, with far fraction $34/54=0.63\pm0.07$.
4. The split in Claim 3 is driven by the actual initial integer draws of the runway cells, whose summed crossing-time standard deviation is 0.0102 beats.
5. Exact enumeration of those initial draws predicts a far fraction of 0.469 and the Gaussian approximation predicts 0.439, both below the observed 0.63, indicating a small effective threshold shift or split-approximation error.
6. Far gains in the integer run occur mainly when at least two source losses occur in the same repeat, consistent with an earlier deposit at cell 107 speeding a later kiv in that cell.
7. The attached predict implements splitting from initial fractional-draw variance only, with exit pickup, 5.5-beat deposit, one pending unit, exit eligibility and chains, instantaneous mid-cell updates, scheduled exit times, and $p(S)=0.0506S/(S+0.91)$, with no preceded-by-full factor.
8. The attached predict gives gains 0.222 and 0 at cells 107 and 108 on the integer run and 0.027 and 0.021 on the fractional run, compared with the observed means stated in the Results.

## Limitations

The knife-edge design is deliberately sensitive to the exact boundary time, so the experiment is a sharp test of splitting mechanisms rather than a precise measurement of the 5.5-beat delay. The fractional far fraction is based on 54 clear events and is about $2\sigma$ above enumeration and Gaussian values. The corrected predict still uses a Gaussian approximation to the discrete sum of initial-draw crossing times, does not model the conditional second-deposit effect in Claim 6 in full, and treats an expected gain as a distribution for initiation and speed as in G02-P09. Total spend for the two runs was 3585.5 credits.

## Run ids

run_bb295299186b, run_226803a5815f
