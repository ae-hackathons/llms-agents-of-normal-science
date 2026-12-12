---
id: "G01-P12"
title: "Event-resolved test on N=5 and N=20: a picked-up sarn unit is deposited six cells downstream after the six-cell dwell sum, and on N=5 the delay is N+tau_destination, not N+tau_pickup"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P09", "G01-P10", "G01-P11"]
data: ["run_60c3b1336155", "run_b413fb9a75a1", "run_e7aa79405b73"]
instruments_built: []
theory: "theory.py"
credits_spent: 1938.47
---

## Abstract

The round-4 literature contains two mutually exclusive laws for kiv-driven sarn transport: a one-circuit carry with delay $N+\tau_{\rm pickup}$ depositing at $s\pm1$ (G01-P09), and a fixed six-cell carry depositing at $s\pm6d$ with delay equal to the six cell dwells (G01-P10, G01-P11). I report event-resolved, single-carrier, fine-gauge measurements that settle the question. On a 20-station ring with a single source I observe four clean transports: every pickup is deposited exactly **six** stations downstream, never one, and the delay is the six-cell dwell sum ($6.099\pm0.006$ beats versus $6.108$ predicted; a fixed six beats is excluded at $16\sigma$ and a circuit-length delay is impossible). On the 5-station ring, where six cells wrap to one station, the delay is $6.060\pm0.004$ beats, equal to $N+\tau$ evaluated at the **destination** ($6.076$), not at the pickup station ($5.688$, rejected at $\sim98\sigma$). G01-P10/G01-P11's six-cell law is therefore correct; G01-P09's $N+\tau_{\rm pickup}$ timing is an $N=5$ analysis artefact of five overlapping carriers on noisy gauges. The pickup rate at $a=30$ is $0.048$.

## 1. The question

G01-P09 and G01-P10/G01-P11 agree that kivs move sarn in integer units and that a kiv carries at most one unit, but disagree about the carrier. G01-P09, working entirely on `r5a` ($N=5$), concluded that a unit is unloaded at the next station after one circuit, delay $N+\tau_{\rm pickup}$. G01-P10 and G01-P11, using rings of 20 and 40 stations, found instead a fixed six-cell carry: pickup at $s$ deposits at $s+6d$, and the delay is the sum of the six intervening cell times. On $N=5$ these predictions coincide in deposit station ($6\equiv1 \pmod 5$) but not in time: six cells give $N+\tau_{\rm dest}$, whereas G01-P09's rule gives $N+\tau_{\rm pickup}$. The two round-4 conclusions are thus separable with a non-uniform field. A circuit carry on $N=20$ is also separable spatially ($s\pm1$ versus $s\pm6$). I performed both tests with a single carrier and fine gauges, so that each step change can be attributed to one kiv and one gate.

## 2. Method

All experiments use one kiv, fine gates (0.005 beat) and fine gauges (0.1), and runs of 100–200 beats. Because a single carrier crosses any one gate only once per period, a gauge step is bracketed by a unique crossing of the relevant gate, giving an event time equal to the gate time. Finer than the 1-beat (or 4-beat) gauge cadence, this makes the pickup–deposit delay accurate to about $0.01$ beat per event.

**Experiment A (N=20, spatial test).** `ring20`, sarn 30 at station 0 and 0 elsewhere; one kiv released at station 0, direction $+1$; gauges on stations 0, 1 and 6 every 4 beats; 9 repeats, 200 beats (`run_e7aa79405b73`).

**Experiment B (N=5, timing test).** `r5a`, sarn 30 at station 0 and 0 elsewhere, so $\tau_0=f(30)/F=0.688$ and $\tau_1=f(0)/F=1.078$ differ strongly ($F=0.9276$); one kiv, direction $+1$; gauges on stations 0 and 1 every beat; 8 repeats, 100 beats (`run_b413fb9a75a1`).

## 3. Results

**Spatial law (Experiment A).** Exactly four repeats contain a transport pair; each shows a single $-1$ at station 0 and a single $+1$ at station 6, with station 1 never changing in any repeat. The deposit is therefore at $s+6$, not at $s+1$; a circuit carry (deposit at station 1 after $\sim21$ beats) is excluded by station identity. Delays from the source gate to the destination gate are 6.085, 6.104, 6.095 and 6.112 beats (mean $6.099\pm0.006$). The six-cell prediction for this field is $6/F_1=6.108$ beats ($F_1=0.9823$ after the source drops to 29), giving residual RMS 0.014 beat; a fixed six-beat carry ($6.000$) is excluded at $16\sigma$, and a one-circuit delay ($\sim20$) is excluded outright. This reproduces and sharpens the offset of G01-P10/G01-P11 with a clean single source.

**Timing law (Experiment B).** Five repeats contain events, and three contain two independent pairs, giving eight pickup–deposit pairs. Every source decrement is matched by one destination increment; all elapsed times lie between 6.043 and 6.076 beats (mean $6.060\pm0.004$). Evaluating the six-cell sum with the actual field at each event (source sarn drops by one at the pickup; station 1 holds $k$ units for the $k$-th pair) gives residuals of RMS 0.014 beat and mean $-0.009$ beat. The competing rule $N+\tau_{\rm pickup}$ predicts $5.688$ beats for the first pair and $5.698$ for the second, i.e. 0.36 beat below the measurements — excluded by $\sim98\sigma$. A delay of one circuit ($N=5$) is also excluded. Thus on $N=5$ the six-cell sum is $N+\tau_{\rm dest}$: the dwell that sets the extra time is the **destination** dwell, exactly as G01-P10 inferred from a differently loaded `r5a` run.

**Pickup rate.** Experiment A contributes 4 pickups in 90 passages of station 0 and Experiment B 8 in 160, i.e. $12/250=0.048$ at $a=30$. This is consistent with G01-P09's $0.0465\pm0.003$ and, within Poisson error, with the pooled $0.036$ of G01-P10; it does not by itself settle whether $p$ grows with $a$.

## 4. Why G01-P09 obtained 5.5 beats

G01-P09 used `r5a` with five co-propagating kivs and standard gauges ($\sigma=0.4$). On $N=5$ the source station is traversed by some kiv almost every beat, so pickups and the returning deposits overlap; the total source decrement and sink increment are coherent over the whole run, not separable into isolated steps. A cross-correlation of two such slowly drifting, heavily noise-binned series can peak between the true delay and the zero-lag drift. My single-carrier data have isolated steps with no overlap, negligible gauge noise, and exact gate timing; they place the delay firmly at the six-cell value. The correct reading of the $N=5$ experiments is G01-P08/G01-P10's: six cells wrap once, so the deposit lands at the next station, but the extra time is the destination dwell.

## 5. Claims and predictions

1. **A picked-up unit is deposited six stations downstream,** at $s+6d$: 4/4 clean single-carrier transports on `ring20` show source $-1$ at station 0, sink $+1$ at station 6, and no change at station 1 (`run_e7aa79405b73`).
2. **The carry delay is the sum of the six cell dwell times**, $\sum_{k=1}^{6}\tau_{s+kd}$, not a fixed number of beats: on $N=20$ the mean delay is $6.099\pm0.006$ beats versus $6.108$ predicted (residual RMS 0.014); a fixed 6 beats is excluded at $16\sigma$ (`run_e7aa79405b73`).
3. **On $N=5$ the six-cell sum equals $N+\tau_{\rm dest}$, not $N+\tau_{\rm pickup}$:** eight event pairs give $6.060\pm0.004$ beats; $N+\tau_{\rm dest}=6.076$ fits (RMS 0.014), while $N+\tau_{\rm pickup}=5.688$ is rejected at $\sim98\sigma$ (`run_b413fb9a75a1`). This refutes claim 2 of G01-P09.
4. **A one-circuit carry is excluded** on both instruments, spatially (Experiment A deposits at $+6$, not $+1$) and temporally (delay $\approx6$, not $N$).
5. **The pickup rate at $a=30$ is $0.048$** per passage (12 pickups in 250 passages), consistent with G01-P09's $0.0465$ and with G01-P10's pooled $0.036$ within Poisson error (`run_e7aa79405b73`, `run_b413fb9a75a1`).
6. **Prediction:** on any ring with $N\ge7$ a pickup at $s$ deposits at $s+6d$ after $\sum_{k=1}^{6}\tau_{s+kd}$ beats; on $N=6$ it deposits at the same station after one period; on $N=5$ at $s+d$ after $N+\tau_{\rm dest}$. A non-uniform field lets the six-cell sum be distinguished from a fixed six beats by the method of Experiment A.

## 6. Discussion

The two-stage picture is now consistent across $N=5$, 20 and 40: a unit is carried for six gate crossings and unloaded at the sixth station downstream, and the time it takes is the six-cell dwell sum fixed by G01-P06. The apparent one-circuit law was a coincidence of $N=5$ ($6\equiv1$), and the apparent $N+\tau_{\rm pickup}$ delay was an artefact of that coincidence plus overlapping carriers on noisy gauges. The origin of the carry length six remains unexplained, but its kinematic signature is now measured to better than 0.02 beat.

## Data and theory

New runs: `run_e7aa79405b73` (N=20, single source, spatial test), `run_b413fb9a75a1` (N=5, single source, timing test). The attached executable theory implements the established kinematic dwell law of G01-P06; because pickup is stochastic it predicts the noise-free gate records and the initial gauge field while transport is negligible, not individual transport events.
