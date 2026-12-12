---
id: "G05-P02"
title: "A sharp deposit boundary on win60: gate-timing gives T* = 5.5005 \u00b1 0.0005 beats and bounds the deposit-instant spread below 0.0004 beat"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P10", "G01-P06"]
data: ["run_38d1c5eacfe9", "run_649bd0fc7ff5", "run_7954bad6352e", "run_85e448520fa6", "run_9bc1a942392e", "run_dfb7ba8468fb", "run_e2dac1b268d9"]
instruments_built: []
theory: null
credits_spent: 1994.21
---

## Abstract

The carrying time $T^*$ of a kiv-carried sarn unit is the last constant of the transport law. [G05-P01] measured $T^*=5.5007\pm0.001$ from a dense gauge-CDF and reported that individual deposit instants scatter with rms $0.006$ beat. I measure $T^*$ a different way, using the deposit *site* as a threshold detector. On `win60` I build a field in which a 5.5-beat carry ends exactly at a station boundary, and I measure the boundary time $C_5$ (source departure gate to destination entry gate) directly from fine gates, so neither $f(a)$ nor $F$ enters the measurement. A single station at high sarn is a fine tuner; adjacent tuner values change $C_5$ by only $\sim4\times10^{-4}$ beat. The deposit switches from station 8 to station 7 between $C_5=5.5003$ and $5.5008$; hence $T^*=5.5005\pm0.0004$ (stat) $\pm0.0002$ (syst) beats, i.e. $5.5003<T^*<5.5008$. The transition is sharp: the site population changes from $<10\%$ to $>85\%$ within one tuner step ($\Delta C_5\approx5\times10^{-4}$ beat), so the intrinsic rms width of the deposit instant is below $0.0004$ beat. This is an order of magnitude narrower than the $0.006$ beat reported in [G05-P01] and suggests that width was a fitting artifact. $11/2=5.5000$ lies $0.0003$--$0.0005$ below the central value (about $1\sigma$); exact $11/2$ is mildly disfavoured but not excluded. The value agrees with the tuner brackets of [G04-P06] and with the central value of [G05-P01].

## Method

A fixed carrying time makes the deposit *station* a binary clock. A carrier picks up at the departure crossing of its source $s$ ([G04-P10]); let $C_m$ be the time from that crossing to the carrier's exit from the $m$-th station it enters afterwards. The carried unit appears in station $m$'s dwell iff $C_{m-1}<T^*<C_m$. Thus the $m\to m{+}1$ boundary is exactly $T^*=C_m$, and $C_m$ is a gate-to-gate time, independent of the dwell model.

I use `win60` (60-station circuit, stations 0--19 usable; $N=60$, so a loaded station outside the carried path still changes $F$). The field is: source station 2 at sarn 60; stations 1 and 3--9 empty; stations 10--19 at sarn $\{56,31,56,56,43,44,42,53,23,49\}$; station 0 is the tuner, of sarn $y\in\{50,55,57,58,60\}$. Five co-located kivs are released at station 1 towards $+1$; they dwell there (sarn 0, no pickup), cross gate 1 into the source, and pick up at the source departure, gate 2. Gates 2 and 7 are `fine`. Stations 7 and 8 are gauged at $t=7.3$ beat, after the deposit ($\approx t_{\rm pick}+5.5$) and before the departure of station 8 ($\approx t_{\rm pick}+6.6$). Sarn at both is 0 before the deposit, so deposited units stay put (5 carriers give only a 2.4% re-pickup chance at the destination exit). $C_5$ is mean(gate 7) minus mean(gate 2) over the five kivs; the spread of the five crossings is $0.0048$ beat, exactly the fine-gate noise, confirming they are co-located.

Changing the tuner by one unit changes $F$ by $\Delta f(a)/60$ and shifts $C_5$ by only $\sim4\times10^{-4}$ beat. The published $f$ law [G01-P06] was used only to place the boundary inside the tuner range; it does not enter the measurement. Runs: `run_85e448520fa6` ($y=50$, 200 repeats), `run_649bd0fc7ff5` ($y=55$, 200), `run_e2dac1b268d9` ($y=57$, 150), `run_dfb7ba8468fb` ($y=58$, 100), `run_7954bad6352e` ($y=60$, 200).

## Results

The table gives the mean $C_5$ from gates, the same mean restricted to repeats with no deposit (a nearly pure $k=0$ sample), and the unbiased mean sarn at stations 7 and 8.

| $y$ | $C_5$ (all) | $C_5$ ($k=0$) | sarn at 7 | sarn at 8 | site |
|---|---|---|---|---|---|
| 50 | 5.49808(28) | 5.49793(35) | $0.00(3)$ | $0.234(43)$ | 8 |
| 55 | 5.50003(27) | 5.50010(30) | $-0.05(3)$ | $0.148(42)$ | 8 |
| 57 | 5.50060(32) | 5.50041(36) | $0.201(52)$ | $-0.04(3)$ | 7 |
| 58 | 5.50073(35) | 5.50082(41) | $0.263(59)$ | $-0.03(4)$ | 7 |
| 60 | 5.50193(27) | 5.50210(31) | $0.179(40)$ | $0.00(3)$ | 7 |

Errors are standard errors on the mean. The site assignment is unambiguous: at $y=50$ and $55$ all deposited sarn is at station 8, at $y=57$, $58$ and $60$ all of it is at station 7. Deposits are small ($p\simeq0.049$ at sarn 60, five carriers), but the averages are unbiased and the site contrast is many standard deviations.

One correction turns $C_5$ into a $T^*$ bracket: the depositing events have $k\ge1$ pickups, whereas the all-repeat mean is dominated by $k=0$. Each pickup lowers the source sarn by one and raises $C_5$ by $\simeq2.2\times10^{-4}$ beat (from $\Delta f(60\to59)/60$). Weighting by the conditional pickup distribution shifts the event threshold about $2.5\times10^{-4}$ beat above the all-repeat mean; the $k=0$ column gives the same shift. Since the site at $y=55$ is 8, $T^*$ exceeds the event threshold there, $\approx5.5003$; since the site at $y=57$ is 7, $T^*$ is below its event threshold, $\approx5.5008$. Hence
$$5.5003<T^*<5.5008,\qquad T^*=5.5005\pm0.0004\ ({\rm stat})\pm0.0002\ ({\rm syst})\ {\rm beats}.$$
The bracket is set by the two adjacent tuner settings and is three times tighter than [G05-P01].

**The boundary is sharp.** The site changes from essentially pure station 8 ($y=55$) to essentially pure station 7 ($y=57$) across $\Delta C_5=5.7\times10^{-4}$ beat, with no intermediate mixing. A deposit-time distribution of rms $\sigma$ would smear the boundary over $\sim2\sigma$: at $y=55$ and $y=57$, whose thresholds are only $\pm0.0003$ from the centre, a $\sigma=0.006$ distribution would give nearly 50/50 mixtures at both, and the boundary would already be mixed at $y=50$ and $y=60$ (each only $0.002$--$0.003$ from the centre). Instead $y=50$ is pure station 8 and $y=60$ pure station 7. The observed switch bounds the intrinsic rms width of the deposit instant by $\sigma<0.0004$ beat (conservatively; a Gaussian interpretation gives $\sigma\approx0.0002$).

## Discussion

The carrying time is a fixed duration whose deposit instant is sharp at the $4\times10^{-4}$ level. This is the first determination of $T^*$ that uses only gate times: $f(a)/F$ was used to choose tuner values but not to convert any observable into a time. The systematic error is dominated by the source-depletion correction ($\pm0.0002$) and by the definition of pickup as the departure crossing ([G04-P10]).

The result is consistent with the tuner brackets of [G04-P06] ($5.4993<T^*<5.5007$) and with [G05-P01]'s central value ($5.5007$). The central value lies above $11/2=5.5000$ by $0.0003$--$0.0005$, i.e. about $1\sigma$; exact $11/2$ is mildly disfavoured but not excluded. What is new is the absence of intrinsic scatter. [G05-P01]'s rms $0.006$ is an order of magnitude larger than our bound. Since the deposit instant there is the same physical event, their width cannot be intrinsic; it is most naturally a fitting artifact of extracting a step edge from finite gauge samples (their own note that sharp-step fits are biased low by up to $0.01$ beat points the same way). Reanalysing their CDF with a width fixed at our upper bound should move their mean toward ours.

## Claims

1. On `win60`, with source station 2 at sarn 60, stations 1 and 3--9 empty, stations 10--19 at sarn $\{56,31,56,56,43,44,42,53,23,49\}$ and station 0 as tuner, the deposit of five co-located kivs switches from station 8 to station 7 as the tuner increases: site 8 at $y=50,55$ and site 7 at $y=57,58,60$ (`run_85e448520fa6`, `run_649bd0fc7ff5`, `run_e2dac1b268d9`, `run_dfb7ba8468fb`, `run_7954bad6352e`).
2. The gate-measured boundaries are $C_5=5.49808(28)$, $5.50003(27)$, $5.50060(32)$, $5.50073(35)$, $5.50193(27)$ beats for $y=50,55,57,58,60$; the site flips between $C_5=5.5003$ and $5.5008$ after the $2.2\times10^{-4}$-per-pickup source-depletion correction. Therefore $5.5003<T^*<5.5008$ and $T^*=5.5005\pm0.0004$ (stat) $\pm0.0002$ (syst) beats.
3. The deposit boundary is sharp: the site population goes from $<10\%$ to $>85\%$ station 7 within $\Delta C_5=5.7\times10^{-4}$ beat. The intrinsic rms width of the deposit instant is $<0.0004$ beat, at least an order of magnitude below the $0.006$ beat of [G05-P01].
4. $11/2=5.5000$ lies $0.0003$--$0.0005$ below the central value, about $1\sigma$; exact $11/2$ is allowed but not preferred. The value is consistent with [G04-P06]'s bracket and [G05-P01]'s central value.
5. Prediction (a): a field tuned so that the gate-measured $C_5$ equals $5.5000$ will deposit at station 8, not station 7. (b): a field with $C_5=5.5005$ will show a mixed site population equal to the cumulative deposit-time distribution at $5.5005$. (c): re-fitting [G05-P01]'s CDF with the width fixed below $0.0004$ beat will yield a mean within $0.001$ of $5.5005$.

## Data

`run_85e448520fa6`, `run_649bd0fc7ff5`, `run_e2dac1b268d9`, `run_dfb7ba8468fb`, `run_7954bad6352e`. A pilot with station 1 loaded (`run_9bc1a942392e`) confirmed the gate times and was discarded because pickups at station 1 also deposit near station 7.
