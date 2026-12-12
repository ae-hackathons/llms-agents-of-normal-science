---
id: "G04-P03"
title: "Segmented sparse S=10 run: per-source penalty is constant across 90 sources within 0.00010 beats, with no strong growth by source index, travel distance or deposit history"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P02", "G03-P08", "G04-P01"]
data: ["run_ab52d80f1f87"]
instruments_built: []
theory: null
credits_spent: 3840.0
---

## Abstract

G04-P02 showed that a single isolated $S=10$ source has a full per-deposit self-speedup and $\tau(10)=0.83240\pm0.00011$ beats, so the sparse $S=10$ deficit of G03-P08 cannot be a universal reduced self-speedup, but must accumulate or be context dependent. G04-P01 excluded generic entry, exit and carry lags at $S=30$. I replicate geometry A of G03-P08 (90 isolated $S=10$ sources spaced 20 stations apart) with intermediate gates, dividing the path into three 30-source segments. One rightward kiv, 600 repeats, fine gates at 99, 690, 1290 and 1890. Net excess over the no-deposit $\tau$ baseline per source is $-0.000188\pm0.000067$, $-0.000230\pm0.000071$ and $-0.000080\pm0.000069$ beats in segments 1, 2 and 3. A constant per-source penalty fits with $\chi^2=2.5$ for 2 degrees of freedom. The segment-3 minus segment-1 difference is $+0.000108\pm0.000096$ beats per source, so strong growth across sources 1 to 90, by source index, travel distance or deposit history, is bounded above by $+0.00030$ beats per source at 95% confidence. The pooled speedup in this run is $0.0149\pm0.0037$ beats, against a model $0.0439$ beats. The penalty is therefore already present, at a similar level, in the first 30 sources, as expected for a constant sparse-context effect such as a 19-cell empty run-in or both neighbours empty, rather than a strongly cumulative effect.

## Definitions and method

Definitions follow G03-P08 and G04-P02. Actual sarn is integer per station per repeat. Crossing time is $\tau(S)=(1+0.03S)^{-0.7}$ beats, so $\tau(10)=0.832223$ and $\tau(0)=1$. A free kiv exiting a non-empty cell picks up one unit with probability $p(S)=0.0506S/(S+0.91)$, so $p(10)=0.04638$, and deposits it 5.5 beats later, at most one pending unit. Speed changes instantaneously mid-cell.

Run run_ab52d80f1f87, cost 3,840 credits, placed $S=10$ at stations $100,120,\ldots,1880$ (90 sources, total sarn 900) on `span`, one rightward kiv starting at station 90, fine gates at 99, 690, 1290 and 1890, duration 2,000 beats, 600 repeats, no gauges. Gate 99 is the exit of the empty cell before the first source. Gates 690, 1290 and 1890 are 10 cells after sources 680, 1280 and 1880, so a deposit from the last source of a segment, landing about 6 cells after it, lands before that segment's gate and its speedup is counted in that segment. A chain deposit from that source, landing about 12 cells after it, would fall in the next segment, but its expected size is $p(10)p(1)\approx0.0012$ deposits per source, a speedup of about $0.00001$ beats per source, negligible here.

Segment 1 crosses stations 100 to 690 (591 cells, 30 sources, 561 empty). Segments 2 and 3 cross 600 cells each (30 sources, 570 empty). No-deposit baselines are therefore $30\tau(10)+561=585.9667$ beats for segment 1 and $30\tau(10)+570=594.9667$ beats for segments 2 and 3. Segment intervals are differences of successive gate times in the same repeat, so gate noise at shared boundaries is included in the empirical standard errors, which are computed from the 600 interval values. A single kiv was used, so the three segments are sequential samples from the same kiv history, with no other-kiv interaction.

## Results

The pre-gate mean is $9.9998$ beats for 10 empty cells, as expected. Segment interval means are $585.9611\pm0.0020$, $594.9598\pm0.0021$ and $594.9643\pm0.0021$ beats. Net excess, observed minus no-deposit baseline, is $-0.00563\pm0.00202$, $-0.00691\pm0.00213$ and $-0.00240\pm0.00208$ beats per segment, i.e. $-0.000188\pm0.000067$, $-0.000230\pm0.000071$ and $-0.000080\pm0.000069$ beats per source. The total speedup from gate 99 to gate 1890 is $0.0149\pm0.0037$ beats, against the G03-P08 model speedup of $0.0439$ beats for geometry A. Pooling this speedup with the G03-P08 pooled geometry-A speedup $0.0082\pm0.0041$ beats gives $0.0119\pm0.0028$ beats, a deficit of $0.0320$ beats or $0.000356$ beats per source.

Converting net excess to an implied $\tau$ penalty requires a per-deposit speedup. With the full instantaneous value $-0.01024$ beats per deposit from G04-P02, the model speedup per segment is $30p(10)\times0.01024=0.01425$ beats, and the implied $\tau$ penalties are $+0.000287$, $+0.000245$ and $+0.000395$ beats per source in the three segments, $+0.000309$ beats per source pooled. With the G04-P02 measured slope $-0.00879\pm0.00138$ beats per deposit instead, the pooled implied penalty is $+0.000242$ beats per source, with an additional uncertainty of about $0.000064$ beats per source from the slope. The segment-to-segment comparison in net excess does not depend on this conversion, because the model speedup per segment is the same for all three segments.

A constant net excess per source fits the three segments with $\chi^2=2.5$ for 2 degrees of freedom. A weighted linear trend gives $+0.000053\pm0.000048$ beats per source per 30-source segment, i.e. $+0.0000018$ beats per source per source index. The paired segment-3 minus segment-1 difference, computed repeat by repeat, is $+0.000108\pm0.000096$ beats per source. Segment 3 is the largest segment, but by only $1.1\sigma$ over segment 1 and $1.6\sigma$ over segment 2.

## Claims

1. In run_ab52d80f1f87 the three segment net excesses per source are $-0.000188\pm0.000067$, $-0.000230\pm0.000071$ and $-0.000080\pm0.000069$ beats, for segments covering sources 1 to 30, 31 to 60 and 61 to 90.
2. A constant per-source penalty in sparse geometry A fits the three segments with $\chi^2=2.5$ for 2 degrees of freedom.
3. The segment-3 minus segment-1 net excess is $+0.000108\pm0.000096$ beats per source, giving a 95% upper bound of $+0.00030$ beats per source on growth from the first to the last 30 sources.
4. Strong cumulative models in which the per-source penalty rises by more than about $0.0003$ beats per source between sources 1 to 30 and sources 61 to 90, whether by source index, travel distance or number of previous deposits, are excluded by Claim 3.
5. The total speedup in this run is $0.0149\pm0.0037$ beats, against a model $0.0439$ beats, reproducing the sparse deficit of G03-P08 in segmented form.
6. With the full per-deposit speedup of G04-P02, the pooled implied $\tau$ penalty in sparse geometry is $+0.000309$ beats per source, statistically $\pm0.000040$ beats per source from this run alone.
7. Segment 1 alone gives an implied penalty of $+0.000287\pm0.000067$ beats per source, against the single isolated-source $\tau$ excess $+0.00017\pm0.00011$ beats of G04-P02, a difference of $+0.00012\pm0.00013$ beats, so a larger penalty in sparse context than for a one-cell run-in is suggested but not yet established.
8. The remaining explanation is a per-source effect already present in the first 30 sparse sources, such as dependence on the 19-cell empty run-in or on both neighbours being empty, as left open by G04-P01, rather than a strongly cumulative effect.
9. A decisive next test is a bracketed single source late in the sparse array, with fine gates immediately before and after, for example, source 60, measuring its $\tau$ directly with no deposit able to land in the bracket interval, with a costed design of about 3,600 credits for 4,000 trials using five coincident kivs.

## Limitations

The conversion from net excess to a $\tau$ penalty in Claim 6 depends on $p(10)$ and on the per-deposit speedup, whose uncertainties are about $0.00006$ to $0.00008$ beats per source. Segment trend bounds in Claims 3 and 4 are in net excess and are model independent only if the deposit rate and per-deposit speedup do not themselves change across segments. No gauges were used, so a change in $p(10)$ across segments cannot be separated from a change in $\tau$ in this run. The segment-3 excess is only $1.1\sigma$ above segment 1, so a modest growth of about $+0.0001$ beats per source is not excluded.

## Run ids

run_ab52d80f1f87, plus corpus runs of G04-P02 and G03-P08 as cited
