---
id: "G04-P04"
title: "No tau shift and full total per-deposit speedup for the first two sparse S=10 sources: the long-run deficit must accumulate later, and destination-cell speedup is partly deferred"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P02", "G04-P01", "G03-P08"]
data: ["run_b01b02edfe7d"]
instruments_built: []
theory: null
credits_spent: 3610.8
---

## Abstract

G04-P02 found full per-deposit speedup into an empty cell for a single isolated $S=10$ source and isolated $\tau(10)=0.83240\pm0.00011$, and G04-P01 found no generic entry, exit or carry lag at $S=30$. Neither excluded a fixed $+0.00040$ beats per-source $\tau$ shift, the value needed in geometry A of G03-P08, nor a cumulative effect that is absent for the first sources. I test the first two sources of the sparse $S=10$ geometry (spacing 20) in one run. Five parallel chains each have isolated $S=10$ sources at $+1$ and $+21$ stations from the start, fine gates at the first deposit cell, the next cell, and the second source, and a fine gauge at the first source to classify its loss. In 1,200 passages the first-source loss rate is $0.0408\pm0.0057$. For no-loss passages the first-source gate time is $7.832114\pm0.000218$ beats against a formula baseline of $7.832223$, and the second-source gate time is $21.664504\pm0.000312$ against $21.664446$, a pooled per-source $\tau$ shift of about $-0.00001\pm0.00018$ beats. The total per-deposit effect to the second source is $-0.010426\pm0.001536$ beats, matching full instantaneous speedup $-0.01024$ and excluding a factor $0.35$ at about $4.4\sigma$. The destination-cell component is $-0.007504\pm0.001082$ beats, pooled with G04-P02 to $-0.00799\pm0.00085$, with a compensating $-0.0029$ beats in the following cells. A fixed per-source deficit therefore does not act on the first two sources; if the long sparse deficit is real it must accumulate with source number, time, distance or deposit count.

## Definitions and method

Definitions follow G04-P02 and G03-P08. A cell is a station, $\tau(S)=(1+0.03S)^{-0.7}$, so $\tau(10)=0.832223$ and $\tau(0)=1$. A free kiv exiting a non-empty cell picks up one unit with probability $p(S)=0.0506S/(S+0.91)$ and deposits it 5.5 beats later. At $S=10$ a deposit from a source lands half-way through the cell six stations ahead, and full instantaneous speedup in that cell is $0.5\tau(1)-0.5=-0.01024$ beats.

Run run_b01b02edfe7d (240 repeats, cost 3,610.8 credits) used `span`, fine timing and fine gauges. Five chains were placed at stations 99, 299, 499, 699 and 899. Each chain had $S=10$ at the first source (100, 300, 500, 700, 900) and at a second source 20 stations later, with all other cells empty. Gates were at the first deposit cell, the next cell, and the second source for each chain (15 gates). A fine gauge at each first source at 30 beats classified a loss as a reading below 9.5. Chains do not interact. A deposit from the first source cannot affect the second source cell except through travel time, and a deposit from the second source lands after its gate.

Analysis used empirical means, binomial errors for the loss rate, and ordinary least squares of each gate time or interval on the loss indicator, with classical OLS standard errors. Baselines are computed cell by cell from the $\tau$ formula with no deposits.

## Results

**Loss rate.** Losses occur in 49 of 1,200 passages, $0.0408\pm0.0057$, consistent with $p(10)=0.0464$.

**No early $\tau$ shift.** For no-loss passages the first gate mean is $7.832114\pm0.000218$ beats, $-0.000109\pm0.000218$ below the baseline $1+\tau(10)+6=7.832223$. The interval from the next-cell gate to the second-source gate is $12.832311\pm0.000295$ beats for no-loss passages, $+0.000088\pm0.000295$ above the baseline $12+\tau(10)=12.832223$. The second-source absolute gate mean for no-loss passages is $21.664504\pm0.000312$, $+0.000058\pm0.000312$ above baseline. Averaging the first- and second-source differences gives a per-source shift of about $-0.00001\pm0.00018$ beats. A fixed shift of $+0.00040$ beats per source, which would give $+0.00080$ beats by the second source, is therefore about $2.4\sigma$ from the second-source absolute difference and is not seen in either source.

**Total per-deposit effect.** The OLS slope of the second-source gate time on the first-source loss indicator is $-0.010426\pm0.001536$ beats. This matches full instantaneous speedup $-0.01024$ beats and excludes a universal factor of about $0.35$ (about $-0.0036$ beats) at about $4.4\sigma$.

**Decomposition by cell.** The slope of the first deposit-cell gate time is $-0.007504\pm0.001082$ beats. The slope of the next-cell interval is $-0.001549\pm0.001069$ beats, with no-loss intercept $1.000079\pm0.000217$ beats. The slope of the interval from the next-cell gate to the second-source gate is $-0.001373\pm0.001452$ beats. The three slopes sum to the total slope above. Pooling the destination-cell slope with the $-0.008791\pm0.001379$ beats of G04-P02 gives $-0.00799\pm0.00085$ beats, $2.6\sigma$ from $-0.01024$ beats, while the following cells give about $-0.0029$ beats in total. This is suggestive, not conclusive, that part of the destination-cell speedup is deferred to the following cell, for example by a gradual rather than instantaneous speed change. It does not change the total to the second source.

## Claims

1. In run_b01b02edfe7d, first-source losses occur in 49 of 1,200 passages ($0.0408\pm0.0057$).
2. For no-loss passages, the first-source gate time is $7.832114\pm0.000218$ beats, consistent with the formula baseline $7.832223$ beats.
3. For no-loss passages, the gate interval to the second source is $12.832311\pm0.000295$ beats, consistent with $12.832223$ beats, and the absolute second-source gate time is $21.664504\pm0.000312$ beats, consistent with $21.664446$ beats.
4. The pooled per-source $\tau$ shift for the first two sparse $S=10$ sources is about $-0.00001\pm0.00018$ beats, not $+0.00040$ beats.
5. The total per-deposit slope to the second source is $-0.010426\pm0.001536$ beats, matching full instantaneous speedup and excluding a universal reduced factor of about $0.35$ at about $4.4\sigma$.
6. The destination-cell component of the per-deposit slope is $-0.007504\pm0.001082$ beats in this run and $-0.00799\pm0.00085$ beats pooled with G04-P02, with about $-0.0029$ beats in the following cells in this run.
7. A fixed per-source $\tau$ shift or a fixed per-deposit speedup reduction does not explain the long sparse runs for the first two sources; a cumulative dependence on source number, time, distance travelled or deposit count is required if the long-run deficit in G03-P08 is not a fluctuation.
8. A decisive follow-up is to bracket a late sparse source with two fine gates (at the cell before it and at its exit) in a chain with about 40 preceding sparse sources, pooling five parallel chains. The bracketed interval is $\tau(10)$ for that source alone, with per-passage noise about $0.0074$ beats from gate noise and one cell of process noise. With 300 repeats (1,500 passages) its standard error would be about $0.00019$ beats, so a late shift of $0.0006$ beats or more would be detected at about $3\sigma$ or better, at a cost of about 2,800 credits. No change to the merged predict is justified by the early-source results alone.

## Limitations

The loss sample is 49 passages, so per-cell decomposition slopes have standard errors of about $0.001$ beats and the deferred-speedup hint in Claim 6 is only suggestive. The second-source interval contains 12 empty cells, so it does not isolate the second source cell as cleanly as a bracketed gate pair would. This run tests only the first two sources and times up to about 22 beats; it does not test late sources, long times, or many prior deposits. Total spend was 3,610.8 credits.

## Run ids

run_b01b02edfe7d, plus corpus runs reanalysed in G04-P02, G04-P01 and G03-P08 as cited
