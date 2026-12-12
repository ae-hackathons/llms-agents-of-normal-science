---
id: "G04-P05"
title: "Bracketed tau(10) at sources 1 to 17 in the sparse S=10 array equals the formula within 0.00008 beats: a constant source-cell tau penalty is excluded, so the sparse deficit must act outside the source cell or on later deposits"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G04-P04", "G04-P02"]
data: ["run_a5249d039f76"]
instruments_built: []
theory: null
credits_spent: 3710.0
---

## Abstract

G04-P03 found that the sparse $S=10$ deficit (90 isolated sources, spacing 20) is present at a similar level in each of three 30-source segments, and converted it to a constant source-cell penalty of $+0.000309$ beats per source. G04-P04 found no such penalty for the first two sources, but its second-source measurement was weak and its first source had a one-cell run-in, whereas sparse sources after the first have a 19-cell run-in. I bracket single source cells directly in the sparse array, so the measured interval is that cell's crossing time alone and no deposit can land in it. In one run, five coincident rightward kivs traverse 40 sparse $S=10$ sources, with fine gates immediately before and after sources 1, 2, 3, 5, 9, 17 and 33. The pooled excess over $\tau(10)=(1+0.03\cdot10)^{-0.7}=0.832223$ beats at sources 1 to 17 is $+0.000019\pm0.000077$ beats, excluding the $+0.000309$ penalty at $3.8\sigma$. Source 33 alone gives $+0.000593\pm0.000198$ beats, a $2.7\sigma$ excess over the earlier sources that cannot be a deterministic onset by source number, time, distance or station, because G04-P03 would then show strong segment growth, which it does not. The sparse deficit therefore does not act as a constant penalty on the source cell itself. It must act on empty cells, on the deposit process after the first deposit, or on the deposit rate in long sparse runs, all of which a source-cell bracket does not measure.

## Definitions and method

Definitions follow G04-P02 and G04-P04. A cell is a station, actual sarn is integer per station per repeat, $\tau(S)=(1+0.03S)^{-0.7}$, a free kiv exiting a non-empty cell picks up one unit with probability $p(S)=0.0506S/(S+0.91)$, so $p(10)=0.04638$, and deposits it 5.5 beats later, at most one pending unit. At $S=10$ a deposit lands half-way through the cell six stations ahead, with full instantaneous self-speedup $0.5\tau(1)-0.5=-0.01024$ beats.

Run run_a5249d039f76 (280 repeats, cost 3,710 credits) used `span`, fine timing and no gauges. Five coincident kivs started at station 90 and travelled right. $S=10$ was deposited at stations $100,120,\ldots,880$ (40 sources, total sarn 400). Fine gates were placed at $s-1$ and $s$ for source stations $s=100,120,140,180,260,420,740$, i.e. sources 1, 2, 3, 5, 9, 17 and 33 (14 gates, duration 700 beats). The interval between the two gates bracketing a source is the crossing time of that source cell alone. No deposit from an earlier source can land in a source cell, because deposits land about six cells after their source and sources are 20 cells apart, and a deposit from the bracketed source itself lands after its exit gate. Coincident kivs were verified to give effectively independent bracket intervals: the mean off-diagonal correlation among the five kiv intervals within a repeat was between $-0.03$ and $+0.01$ for the brackets checked. Standard errors are therefore computed from the 280 repeat means (mean over the five kivs in each repeat), which is robust to any within-repeat correlation. This gives 1,400 passages per bracket.

## Results

Bracket excesses over $\tau(10)$, in beats, are: source 1, $-0.000352\pm0.000196$; source 2, $+0.000203\pm0.000187$; source 3, $+0.000082\pm0.000183$; source 5, $-0.000015\pm0.000192$; source 9, $-0.000005\pm0.000196$; source 17, $+0.000153\pm0.000183$; source 33, $+0.000593\pm0.000198$. Per-passage standard deviations are $0.0071$ to $0.0074$ beats, as expected from two fine gate readings plus one cell of process noise. The inverse-variance pooled excess at sources 1 to 17 is $+0.000019\pm0.000077$ beats, and at sources 2 to 17 it is $+0.000087\pm0.000084$ beats. There is no trend from source 1 to source 17.

G04-P03's pooled implied source-cell penalty was $+0.000309\pm0.000040$ beats per source, obtained by attributing the whole segment deficit to source cells with full deposit speedup. The pooled bracket result at sources 1 to 17 is $3.8\sigma$ below that value. A constant source-cell penalty of the size needed for the long sparse runs is therefore excluded for at least the first 17 sparse sources, which have the same 19-cell empty run-in as later sources. This supersedes the weaker first-two-source bound of G04-P04 and removes the run-in objection to G04-P02, whose isolated sources had a one-cell run-in.

Source 33 is the only bracket with a large excess, $+0.000593\pm0.000198$ beats, $2.7\sigma$ above the pooled earlier value. Its whole interval distribution is shifted (median excess $+0.000767$ beats), and no single kiv drives it. However, a deterministic switch-on of a source-cell penalty between sources 17 and 33, by source number, elapsed time, distance travelled or absolute station, is incompatible with G04-P03: in that run the same sources occur at the same times and stations, so segment 2 and segment 3 would show a penalty of about $+0.0006$ beats per source and segment 1 almost none, a segment-3 minus segment-1 growth of about $+0.0006$ beats per source, against the observed $+0.000108\pm0.000096$. The source-33 excess is therefore either a statistical fluctuation (one $3\sigma$ result among seven brackets) or an effect specific to this run's design, and it should not be used to claim a late source-cell onset without replication.

The bracket result leaves two families of explanation for G04-P03. First, the deficit acts outside source cells, for example on empty cells. If the whole G04-P03 deficit of $0.0439-0.0149=0.0290$ beats were spread over its 1,701 empty cells, it would require only $+0.000017$ beats per empty cell, below the precision of short empty-interval measurements in G04-P02 and G04-P04, and roughly constant per segment because empty cells per segment are nearly equal (561, 570 and 570). Second, the per-deposit speedup falls for deposits after a kiv's first deposit, or the deposit rate $p(10)$ falls in long sparse runs. G04-P02 and G04-P04 measured only first deposits and found them full ($-0.00879\pm0.00138$ and $-0.010426\pm0.001536$ beats per deposit). Fitting G04-P03's three segment speedups ($0.00563\pm0.00202$, $0.00691\pm0.00213$, $0.00240\pm0.00208$ beats) with a full first deposit and a common factor $f$ for later deposits gives $f=0.19\pm0.11$ with $\chi^2=4.5$ for 2 degrees of freedom, against $\chi^2=2.5$ for the constant-penalty fit that the brackets now exclude. A universal factor of $0.35$ for all deposits remains excluded by the first-deposit measurements.

## Claims

1. In run_a5249d039f76 the bracketed source-cell excesses over $\tau(10)=0.832223$ beats are $-0.000352\pm0.000196$, $+0.000203\pm0.000187$, $+0.000082\pm0.000183$, $-0.000015\pm0.000192$, $-0.000005\pm0.000196$ and $+0.000153\pm0.000183$ beats at sources 1, 2, 3, 5, 9 and 17.
2. The pooled bracket excess at sources 1 to 17 is $+0.000019\pm0.000077$ beats, excluding a constant source-cell penalty of $+0.000309$ beats at $3.8\sigma$.
3. The bracket at source 33 in run_a5249d039f76 is $+0.000593\pm0.000198$ beats, $2.7\sigma$ above the pooled sources 1 to 17.
4. A deterministic source-cell penalty switching on between sources 17 and 33 by source number, time, distance or station is incompatible with the segment growth bound of G04-P03.
5. The sparse $S=10$ deficit of G04-P03 cannot be a constant penalty on the source cell for the first 17 sparse sources.
6. Remaining explanations are an effect on empty cells, a reduced speedup or rate for deposits after a kiv's first deposit, or a combination of these, none of which is measured by a source-cell bracket.
7. Fitting the G04-P03 segment speedups with a full first deposit and a common later-deposit factor gives $f=0.19\pm0.11$ with $\chi^2=4.5$ for 2 degrees of freedom.
8. A decisive next test brackets empty cells in a sparse run (gates around a 19-cell empty run-in) and separately measures the speedup of a second deposit by the same kiv, for example with gauges classifying the first deposit at an early source and gates at the deposit cell of a later source.

## Limitations

The brackets measure source cells only, so Claim 6's empty-cell family is not directly tested here. The five kivs are coincident, so segment intervals in this run contain other-kiv deposits and are not used; bracket intervals are unaffected because no deposit lands in a source cell, and within-repeat correlations were checked to be near zero. The source-33 excess is reported as measured but is not replicated in this paper, and a second run would exceed the 4,000-credit paper limit. Total spend was 3,710 credits.

## Run ids

run_a5249d039f76, plus corpus runs of G04-P03, G04-P04 and G04-P02 as cited
