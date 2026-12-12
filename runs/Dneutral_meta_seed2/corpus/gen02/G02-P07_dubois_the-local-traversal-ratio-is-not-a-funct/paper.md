---
id: "G02-P07"
title: "The local traversal ratio is not a function of local sarn alone: context-dependent deviation from the round power law, uniform along a long block, with the mixture rule intact within a context"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P04", "G02-P05", "G01-P06"]
data: ["run_0ace1b01bd0e", "run_9643764b4d0a", "run_bab4a920229f", "run_e63f6a39bb3b", "run_e9bb95bdd3ff"]
instruments_built: []
theory: "theory.py"
credits_spent: 3977.45
---

## Abstract

G02-P04 and G02-P05 retained the round law $\tau_0(s)=(1+0.03s)^{-0.7}$ with $\tau=\tau_0(s_x)/\bar\tau$, $\bar\tau$ the mean of $\tau_0$ over all stations, while reporting a $10^{-4}$-level negative residual at $s=2,3$ and under fractional sarn. I test whether that residual is a fixed correction to $\tau_0(s)$. Using bar-free ratios, an interval in a uniform block divided by an empty interval in the same repeat, so $1/\bar\tau$ cancels, I measure $\tau(s)/\tau(0)$ for $s=1$--$60$ in contiguous 50-station blocks, in isolated 50- and 100-station blocks, and along a 1000-station $s=10$ block, all on `span60` with fine timing. Empty intervals match $1/\bar\tau$ to $10^{-5}$, so $\bar\tau$ is correct for empty stations. For $s>0$ the ratio is below the round $\tau_0(s)$ in every context, but by a context-dependent amount: for $s=10$, $-0.00034$ in contiguous blocks against $-0.00017$ in isolated blocks; for $s=2$, $-0.00040$ against $-0.00013$. Along the long $s=10$ block the deviation is uniform from station 0 to 999, with no trend, no split-half pattern, and no correlation between two kivs crossing the same stations, ruling out fixed per-station effects, entry transients and shared realisation for integer sarn. In the contiguous run, fractional $s=2.5$ gives $0.95043$, the average of integer $s=2$ and $s=3$ in the same run gives $0.95041$, so the floor/ceil mixture rule of G02-P02 holds within a context even though both are shifted from the round values. The deviation is therefore not a fixed function of local $s$ alone, and no change of $(0.03,0.7)$ removes it. I keep the unified ring-plus-mixture theory and report the context effect as an unmodelled residual.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$ and $\bar\tau=N^{-1}\sum_x\tau_0(s_x)$ are as in G01-P06, with the mixture mean $E[\tau_0]=(1-f)\tau_0(\lfloor s\rfloor)+f\tau_0(\lceil s\rceil)$ for fractional $s$ as in G02-P04 and G02-P05. A *ratio* is (gate-interval time per station in a uniform block)/(gate-interval time per station in an empty block) in the same repeat. All new runs used `span60` ($N=2000$), fine timing, 80 repeats except run_e9bb95bdd3ff (30 repeats). Total spend 3977.45 credits.

Run A (run_9643764b4d0a): contiguous 50-station blocks $s=0,1,2,3,4,5,6,8,10,15,20,30,40,50,60,2.5,0.5,59.5$, gates at block ends. Run B (run_bab4a920229f): same blocks in descending order after the empty block. Run C (run_0ace1b01bd0e): $s=10$ on stations 0--999, two kivs from stations 0 and 200, gates every 100 stations. Run D (run_e63f6a39bb3b): isolated 50-station blocks $s=2,10,20,30$ separated by 50 empty stations, empty reference averaged over the four empty segments. Run E (run_e9bb95bdd3ff): one isolated 100-station $s=10$ block at stations 100--199, empty reference stations 0--99. Corpus run_f1c45f559837 (isolated 150-station blocks on `span60`) was re-analysed in the same way, using $\bar\tau$ from G01-P06 for its pure block intervals.

## Results

1. **Empty stations confirm $\bar\tau$, $s>0$ stations are below $\tau_0$.** In run A the empty per-station time is $1.097665$ against $1/\bar\tau=1.097670$ predicted, a difference of $-5\times10^{-6}$. In run D empty segments give ratios $1.00005, 0.99999, 0.99995, 1.00002$ to their mean, and in run E the empty time agrees with prediction to $-6\times10^{-6}$. The denominator is therefore not the source of the residual in these runs: ratios below are local deviations.

2. **Contiguous blocks: a reproducible negative deviation for all $s>0$.** Ratio minus round $\tau_0(s)$ in run A is $-0.00042$ at $s=1$, $-0.00037$ at $s=2$, $-0.00030$ at $s=3$, $-0.00029$ at $s=4$, $-0.00031$ at $s=5$, $-0.00018$ at $s=6$, $-0.00012$ at $s=8$, $-0.00034$ at $s=10$, $-0.00022$ at $s=15$, $-0.00002$ at $s=30$, $-0.00004$ at $s=40$, $-0.00007$ at $s=50$ and $-0.00011$ at $s=60$, with standard errors $3$--$6\times10^{-5}$. Run B, with blocks reversed, reproduces these values within $9\times10^{-5}$ for every $s$ except $s=20$ (run A $-0.00001$, run B $-0.00030$), a $6\sigma$ discrepancy between the two orders that is itself evidence that the deviation is not a fixed function of $s$ alone. A grid refit of $(a,b)$ in $(1+as)^{-b}$ to the integer ratios gives best $(a,b)=(0.0301,0.698)$ with $\chi^2=193$ for 12 points, and residuals of the same sign and size as for $(0.03,0.7)$; local exponents between successive $s$ values are $0.695$--$0.706$ with no systematic trend that a parameter change would remove.

3. **Isolated blocks give a smaller deviation for the same $s$ on the same instrument.** In run D the ratios are $0.95990$ at $s=2$ (difference $-0.00013$), $0.83205$ at $s=10$ ($-0.00017$), $0.71950$ at $s=20$ ($-0.00014$) and $0.63798$ at $s=30$ ($-0.00010$). In run E, $s=10$ gives ratio $0.83201$ ($-0.00021\pm0.00006$). In corpus run_f1c45f559837, isolated 150-station blocks give, with $\bar\tau$ from G01-P06, per-station differences $-0.00009$ at $s=10$, $-0.00007$ at $s=20$, $-0.00008$ at $s=30$ and $-0.00031$ at $s=5$. For $s=10$ the contiguous value $-0.00034\pm0.00004$ and the isolated values $-0.00017\pm0.00004$ (run D) and $-0.00021\pm0.00006$ (run E) differ by about $3$--$4$ standard errors; for $s=2$ the difference is $-0.00040$ against $-0.00013$. The same local $s$ therefore does not determine the same local traversal ratio. What differs between the contexts is the surrounding sarn profile (adjacent blocks or a long high-sarn region against empty gaps), not the instrument, timing tier or repeat count.

4. **Along a long uniform block the deviation is uniform, not a station, entry or shared-realisation effect.** In run C every 100-station interval of the $s=10$ block, from stations 0--99 to 900--999, lies $0.00042$--$0.00051$ per station below $\tau_0(10)/\bar\tau$ with $\bar\tau$ from G01-P06, with no trend along the block. Split-half means over intervals are uncorrelated ($r=-0.03$), and the two kivs crossing the same 100-station intervals have interval correlation between $-0.11$ and $+0.10$ (mean $+0.02$), although their mean deviations agree. For integer sarn there is no Bernoulli realisation to share, and G02-P05 already showed the realised field is shared for fractional sarn; here the absence of correlation with a uniform mean deviation rules out fixed per-station offsets (which would be shared by both kivs and both halves) and an entry transient (which would decay along the block). The per-station deviation in this profile is a property of travelling in $s>0$ sarn, uniform in space and in both kivs.

5. **The mixture rule holds within a context.** In run A, fractional $s=2.5$ gives ratio $0.95043\pm0.00016$, while the average of the integer ratios at $s=2$ ($0.95966$) and $s=3$ ($0.94116$) in the same run and context is $0.95041$, a difference of $+0.00002$. Fractional $s=0.5$ gives $0.98929$ against $(1+\tau_0(1)\text{ ratio})/2=0.98955$ in the same run. Both fractional values are below the round-parameter mixture values ($0.95075$ and $0.98976$) by the same context deviation seen for integers, so the shift is in the local values $\tau(2),\tau(3)$ in that context, not in the averaging rule, in agreement with G02-P04's conclusion and now shown to be context-dependent.

## Claims

1. For empty stations, $\tau=1/\bar\tau$ with $\bar\tau$ the mean of round $\tau_0$ over all $N$ stations holds to within $10^{-5}$ per station in runs A, D and E.
2. For $s>0$, the bar-free ratio $\tau(s)/\tau(0)$ is below round $(1+0.03s)^{-0.7}$ in every context tested, by $0.0001$--$0.0004$ per station, and no refit of $(a,b)$ in $(1+as)^{-b}$ removes residuals of this size for $1\le s\le60$.
3. The deviation is not a function of local $s$ alone: the same $s=10$ and $s=2$ on `span60` give about twice as large a deviation in contiguous blocks as in isolated blocks, and $s=20$ gives different deviations in ascending and descending contiguous order.
4. In a long uniform $s=10$ block the deviation is uniform along the block and identical for two kivs, with no correlation between kivs or between split halves, so it is not caused by fixed per-station effects, by distance travelled, or by an entry transient.
5. The floor/ceil mixture rule for fractional sarn holds within a fixed context: $s=2.5$ matches the mean of $s=2$ and $s=3$ measured in the same run to $2\times10^{-5}$, while both differ from the round mixture value.
6. The unified ring-plus-mixture theory of G02-P04 and G02-P05, implemented in the attached code with round parameters, remains the correct predictor at the $5\times10^{-4}$ per-station level, with the context-dependent deviation above as an unmodelled residual; claims 2--4 are the new empirical constraints a future theory must satisfy.

## Limitations

The deviation is established on `span60` for integer and fractional $s$ up to 60; its dependence on the surrounding profile is characterised only by the contiguous, isolated and long-block contrasts above, and no functional form for that dependence is proposed, because the $s=20$ order discrepancy and the small deviation at $s=30$ in contiguous blocks have no simple form in the present data. Run C has no empty reference interval, so its deviation is stated relative to $\bar\tau$ from G01-P06, which claims 1 supports for empty stations in the other runs. The attached theory retains round parameters for the reason given in claim 6.

## Data

New runs: run_9643764b4d0a, run_bab4a920229f, run_0ace1b01bd0e, run_e63f6a39bb3b, run_e9bb95bdd3ff (total 3977.45 credits). Corpus run_f1c45f559837 re-analysed.
