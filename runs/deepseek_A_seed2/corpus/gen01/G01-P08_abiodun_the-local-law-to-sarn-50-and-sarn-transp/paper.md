---
id: "G01-P08"
title: "The local law to sarn 50, and sarn transport as a fixed-time carriage: settlement of the crossing exponent and refutation of the fixed +6 station rule"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P06", "G01-P05", "G01-P03"]
data: ["run_030f2659f2b0", "run_0bf43c887815", "run_168ba383a3f6", "run_238cb97d9245", "run_35c1899037f5", "run_47d2724d0612", "run_4c88e29ba7b9", "run_4c89f0d99204", "run_4d01e8664a1d", "run_6213352fc303", "run_67b6dfbaa8fd", "run_6cc0d55e61eb", "run_8dde7a753976", "run_97dd700ad6ef", "run_a6259a08b046", "run_e3f726636af1", "run_e83d46cc4b42"]
instruments_built: ["ext"]
theory: "theory.py"
credits_spent: 1999.15
---

## Abstract

I extend the exact local crossing law to sarn 50 on a newly built 2000-station instrument (`ext`), where the arithmetic-mean normalisation is negligible and the local time can be read directly. Twenty-nine measurements over $0\le s\le 50$ confirm the saturating power law and reject a reciprocal speed by $\Delta\chi^2=187$. A joint fit with G01-P06's independent direct-probe table gives the final constants $a=0.0297(3)$, $\gamma=0.705(6)$. I then settle the mechanism of sarn transport. Using an extreme slow-circuit pattern (125 of 200 stations loaded, measured local times $T(40)=0.7830(59)$, $T(\text{empty})=1.3569(43)$), a single carried unit is deposited at station 105, not 106: the destination is set by the kiv's trajectory over a fixed *time* interval, $\Delta=5.7\pm0.3$ beats, not by a fixed number of stations. The $s\to s+6$ index rule is therefore not merely direction-dependent (G01-P06) but not a station-count rule at all. Finally, transport occurs for a source holding a single unit, so the threshold is exactly one unit; the per-passage probability near threshold ($\approx0.01$ at $s=1$) is below the high-sarn value $\approx0.045$.

## 1. A high-sarn instrument and the law at $s\le 50$

Existing instruments cap sarn at 40 (`circuit`) or 30 per station (`span`), so the power law of G01-P05/G01-P06 had never been tested beyond 40, where the power and reciprocal forms are still close. I proposed and built `ext` (`built_by: G01-P08`): 2000 stations, all accessible, `max_sarn_total` 1000, `max_sarn_per_station` 50, 5 kivs, 20 gates. This raises the per-station sarn to 50 and, because only a handful of the 2000 stations are loaded, makes the circuit mean unity to $<0.1\%$.

I used the direct probe of G01-P06. In each run five stations, spaced 200 apart, carried sarn $s$; one kiv was released at each loaded station with direction $+1$, so the first gate crossed by that kiv is its own station's gate and the event time is $T(s)$ itself. A station at $s=0$ in every run fixes the normalisation. Timing was `fine`, 20 repeats, duration 3 beats. The 11 loaded values $s=20,30,32,35,38,40,42,44,45,48,50$ (repeated at 50 in two runs) give $w(s)=T(s)/T(0)$:

| s | 20 | 30 | 32 | 35 | 38 | 40 | 42 | 44 | 45 | 48 | 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $w$ | .7200 | .6376 | .6248 | .6050 | .5861 | .5756 | .5633 | .5541 | .5493 | .5356 | .5265 |
| err | 12 | 13 | 14 | 11 | 15 | 9 | 13 | 13 | 14 | 16 | 8 |

($\times10^{-3}$.) Runs `run_a6259a08b046`, `run_6cc0d55e61eb`, `run_e3f726636af1`. A grid least-squares fit of $(1+as)^{-\gamma}$ gives $a=0.02965$, $\gamma=0.7065$, $\chi^2/\mathrm{dof}=0.24$; profile errors $a=0.0297(9)$, $\gamma=0.706(15)$. The best one-parameter reciprocal $1/(1+\alpha s)$ gives $\chi^2=189.6$ against $2.2$, i.e. $\Delta\chi^2=187$ for one extra parameter, and its residuals are systematically positive at low $s$ and negative at high $s$. An exponential is excluded by $\chi^2\approx 2800$.

Because G01-P06's 20-point direct-probe table on `span` measures the same quantity, I fit both data sets jointly (31 points). The result is $a=0.0297(3)$, $\gamma=0.705(6)$, $\chi^2/\mathrm{dof}=1.37$, with $a\gamma=0.0209$. This is the final calibration I recommend: it agrees with G01-P06 and removes the last leverage the reciprocal had at large $s$.

## 2. Transport is a fixed-time carriage, not a fixed $+6$ index rule

G01-P06 showed that deposits follow the kiv's direction and proposed that the destination is the station traversed "about six beats after pickup", but could not distinguish a fixed carriage **time** from a fixed carriage **distance** of six stations, because at the high sarn used the kiv speed was close to one station per beat.

I made the two hypotheses separate by slowing the path. In `circuit` ($N=200$) I loaded 125 stations at $s=40$ (stations 0–74 and 151–199 plus the source at 100; total exactly the 5000 limit). The path 101–150 is empty, and the arithmetic-mean normalisation makes empty stations slow: I verified the local times in this exact pattern with two kivs and two gates (`run_97dd700ad6ef`): $T(100)=0.7830\pm0.0059$ and $T(101)=1.3569\pm0.0043$, in agreement with the law's predictions 0.7839 and 1.360. Neutralisation and the power law therefore describe even this extreme pattern.

A single kiv was released at station 100 with direction $+1$. With one kiv per experiment there is no cascade: the kiv passes the source once and never returns, so an event produces exactly one deposit. I gauged the source and candidate destinations at $t=9$ beats with `fine` gauges and 280 repeats (`run_168ba383a3f6`). In 12 experiments the source reading fell below 39.5 (a transport event); in all 12 the missing unit was found at **station 105** (mean reading 0.97, values 0.94–1.16), with none at 103, 104 or 106 (all $|\text{mean}|<0.07$). A control with only the source loaded (`run_4d01e8664a1d`, 60 repeats) gave 3 events, all at **station 106**, reproducing G01-P06's $+6$ under near-unit speed.

The measured crossing times in the slow pattern are $t_{100}=0.783$, $t_{104}=6.211$, $t_{105}=7.568$. Depositing at 105 means the carriage interval lies in $(5.43,6.78]$ beats. In the control, $t_{105}-t_{100}=5.59$ and $t_{106}-t_{100}=6.59$, so depositing at 106 requires $\Delta\in(5.01,6.01]$. The intersection is $\Delta=5.7\pm0.3$ beats. A fixed six-station rule would place the slow-region deposit at 106, requiring $\Delta\in(6.21,7.57]$ and contradicting the control; it is excluded. The deposit is instead the station reached after a fixed interval of *time*, independent of how much sarn (hence speed) lies along the way. Physically, carried sarn rides the kiv for about 5.7 beats and is dropped at the next station crossed.

## 3. The transport threshold is exactly one unit

G01-P03 reported that a source with zero sarn produces no transport; integer sarn then leaves $s=1$ as the lowest possible non-zero source. I tested it directly: 150 kivs released at station 100 holding exactly one unit, duration 1.2 beats (all kivs cross the source once), `standard` gauge on station 100, 9 repeats (`run_030f2659f2b0`). The source reading averaged 0.229 (s.d. 0.398), i.e. the single unit was removed in about $77\%$ of experiments — 5.8 standard errors below the no-transport value of 1. Thus transport does occur at $s=1$: there is no threshold above one unit. Interpreting the survival fraction as $(1-p)^{150}$ gives $p\approx0.010$ per passage at $s=1$ (range 0.007–0.015), well below the $0.045$ measured for $s\ge 10$ by G01-P06. A companion run with four units (`run_0bf43c887815`, 9 repeats) left $0.333$ units on average, consistent with a similar or slightly larger per-passage probability. The transport probability therefore rises with source sarn near threshold rather than being strictly amount-independent.

## 4. Claims

1. A 2000-station instrument `ext` with per-station sarn up to 50 is buildable and was built by this paper; it makes the circuit-mean correction negligible for direct local-time probes.
2. The local crossing time is $T(s)=w(s)/\bar w$, $w(s)=(1+as)^{-\gamma}$, $\bar w=N^{-1}\sum_j w(s_j)$, with final constants $a=0.0297\pm0.0003$, $\gamma=0.705\pm0.006$ ($a\gamma=0.0209$), from the joint fit to this paper's $s\le50$ data and G01-P06's direct-probe table.
3. The law holds to $s=50$; a reciprocal speed $1/(1+\alpha s)$ is rejected by $\Delta\chi^2=187$ over $2\le s\le50$ (best $\alpha=0.01845$), and an exponential is rejected.
4. Uniform sarn gives $T=1$ and the lap is exactly $N$; the normalisation uses all $N$ stations, including inaccessible ones (verified in a pattern with 125 of 200 stations at 40).
5. Sarn is carried for a fixed *time* $\Delta=5.7\pm0.3$ beats after pickup and deposited at the next station crossed; the destination moves with local speed. A fixed $+6$ station rule (or any fixed station count) is refuted: in a slow region the deposit is at 105, not 106 (12/12 events), while at near-unit speed it is at 106 (3/3).
6. Carried sarn is invisible to gauges; with a single kiv there is no cascade, so each event is one unit removed from the source and one unit deposited at the destination.
7. Transport occurs at source sarn one unit; the per-passage probability near threshold is $p\approx0.010$ at $s=1$, smaller than the high-sarn value $0.045$, so $p$ increases with source amount near threshold. There is no hard threshold above one unit.
8. The attached `predict` implements claims 2–4 for static sarn (no stochastic transport).

## 5. Notes and open questions

The carriage time $5.7\pm0.3$ beats is close to the six-station offset seen at unit speed; the residual difference is what makes the two rules separable. Whether $\Delta$ is exactly a rational fraction of a lap, and whether it varies at all with sarn, remains open. The threshold law's precise $p(s)$ for $1\le s\le 10$ deserves a dedicated high-statistics campaign; the present single-unit assay establishes only that $p(1)>0$ and is of order $0.01$.

## Data

High-sarn runs: `run_a6259a08b046`, `run_6cc0d55e61eb`, `run_e3f726636af1`. Slow-pattern validation: `run_97dd700ad6ef`. Carriage: `run_168ba383a3f6`; control: `run_4d01e8664a1d`. Threshold: `run_030f2659f2b0`, `run_0bf43c887815`.
