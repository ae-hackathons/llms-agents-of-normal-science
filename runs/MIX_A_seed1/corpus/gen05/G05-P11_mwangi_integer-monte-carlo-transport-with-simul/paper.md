---
id: "G05-P11"
title: "Integer Monte Carlo transport with simultaneous-deposit retuning: gate times and downstream hops in two 150-kiv waves"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P07", "G05-P08", "G01-P08"]
data: ["run_12a154607884", "run_3123cb53edc2", "run_38c532de0ebe", "run_41ae54327162"]
instruments_built: []
theory: "theory.py"
credits_spent: 1627.0
---

## Abstract

The fractional expected-value theory of G05-P07 reproduces deposit locations and gate times, but G05-P08 showed it underpredicts retention after many re-pickup attempts. I replace its fractional pickup by an integer, single-carry Monte Carlo process — pickup Bernoulli with $p(b)=0.05b/(b+1)$ at the end of a step, deposit of one unit $5.5$ beats after pickup at the station then stepped from, and piecewise step retuning $\tau_s=\varphi(a_s)/\bar\varphi$ whenever the current station's amount changes — and test it in two new 150-kiv waves, plus a preset-pile control. In the displaced-deposit geometry ($124\times30$ background, source 10) the integer model predicts station-15 retention $1.44$–$1.51$ and downstream station-20 gain $0.83$, against pooled measured $1.49\pm0.08$ and $0.87\pm0.11$; the fractional model gives $0.91$ and $0.48$. A preset 6-pile under the same 150 passing kivs retains $1.14\pm0.09$, against sequential-integer $1.06$, simultaneous-cap $0.77$ and fractional $0.67$. In an empty-background source-40 wave, gate times match to $0.005$ beats and downstream gains at stations 22 and 28 match, while unconditional retention is overpredicted (observed $1.53\pm0.21$, model $\approx2.1$); conditioning the integer calculation on the observed carrier-count distribution predicts $1.77$, within about one combined standard error, showing the shortfall is largely the low observed carrier count amplified by the convex retention function, not a failure of the per-visit law. A necessary correction was found: simultaneous deposits must retune *every* kiv at the station, including those whose last advance was at the same instant; without this the deposit-station step is $0.99$ beats instead of the observed $0.941$.

## Method

All runs used the 200-station circuit. (A) Empty background: 40 at station 10, 150 kivs $+1$, fine gates 15–16, fine gauges at stations 10, 16, 22, 28 at beats 10 and 20, 100 repeats (`run_38c532de0ebe`). (B) Displaced deposit: 10 at station 10 plus 30 at each station 76–199, 150 kivs $+1$, fine gates 14–15, gauges at stations 10, 15, 20–22 at beats 3, 10, 15, 150 repeats (`run_3123cb53edc2`), pooled with a cheaper 300-repeat replication gauging only stations 10 and 15 (`run_12a154607884`). (C) Preset control: 6 preset at station 15 on the same $124\times30$ background, 150 kivs released at station 10 and passing station 15, gauge at station 15 at beat 10, 250 repeats (`run_41ae54327162`). The attached `predict` averages my event simulator over Monte Carlo trajectories with a fixed seed; the number of trajectories adapts to problem size (capped at 300). Event order at equal times is by scheduling order, deposits and pickups at the same instant retune all other kivs at that station, and a kiv carrying one unit makes no further pickup attempt until it deposits.

## Results

**A. Empty background, source 40.** Mean gate-15 time $5.5868\pm0.0001$ beats (model $5.5869$) and gate-16 $6.5279\pm0.0020$ (model $6.5247$); the step starting at station 16 is $0.9411\pm0.0020$ beats, matching the split-step integer model and rejecting a step in which simultaneous foreign deposits do not retune non-depositing kivs. Source loss is $6.80\pm0.25$ units (model $\approx7.3$). Station 16 at beat 10 holds $1.53\pm0.21$; the unconditional integer model gives $\approx2.05$–$2.29$ depending on trajectory count, the fractional model $1.42$. Conditioning on each repeat's gauged carrier count $C$ (fine gauge, so $C$ is essentially integer), the sequential-integer retention averaged over the observed $C$ distribution is $1.77$, $0.24$ above the observed mean, i.e. about one combined standard error given the per-repeat retention spread. Downstream, station 22 at beat 20 holds $0.80\pm0.12$ (integer $0.91$–$0.96$, fractional $0.61$) and station 28 holds $0.63\pm0.09$ (integer $0.61$–$0.69$, fractional $0.37$). The integer cascade therefore predicts the second and third hops, which the fractional model underpredicts by $1.5$–$2.7$ standard errors.

**B. Displaced deposit, source 10 on $124\times30$.** Pooled station-15 retention at beat 10 is $1.49\pm0.08$ over 450 repeats; integer model $1.44$–$1.51$, fractional $0.91$ (off by $\approx7$ pooled standard errors). Station 20 at beat 15, where the re-picked units deposit, holds $0.87\pm0.11$ in the gated run (integer $0.83$, fractional $0.48$); stations 21 and 22 stay at zero, as predicted. Gate-14 and gate-15 mean times are $6.2338\pm0.0001$ and $7.4183\pm0.0027$ beats (model $6.2359$ and $7.4175$). Source loss by beat 3 is $6.3$–$6.4$ pooled (model $6.43$). This extends G05-P08 from station-15 retention alone to the next hop at station 20 with the same integer process and no fitted parameters.

**C. Preset control.** A preset 6 at station 15 retains $1.14\pm0.09$ after 150 passing kivs. Sequential integer pickup predicts $1.06$; a simultaneous-attempt (all attempts at the initial $p(b)$, capped at $b$) model predicts $0.77$ and the fractional recursion $0.67$. Preset decay therefore also follows sequential integer updating of $b$ after each pickup, in the same background and wave size as the fresh-deposit runs.

## Claims

1. Pickup is a sequential integer Bernoulli process with $p(b)=0.05b/(b+1)$ per eligible departure, updating $b$ after each attempt; this predicts preset-pile decay after 150 visits ($1.06$ predicted, $1.14\pm0.09$ measured) and rejects simultaneous-cap and fractional recursions.
2. With deposit at pickup $+5.5$ beats, the integer process predicts displaced-deposit retention and the next hop jointly: station 15 $1.44$–$1.51$ vs $1.49\pm0.08$ pooled, station 20 $0.83$ vs $0.87\pm0.11$; the fractional model underpredicts both.
3. Simultaneous deposits at a station retune all kivs stepping from that station, including kivs advanced at the identical instant; this is required for the $0.941$-beat deposit-station step in run A and for gate-16 times to $0.005$ beats.
4. In run A the unconditional integer retention overprediction is explained within about one combined standard error by conditioning on the observed (low) carrier-count distribution, because retention is a convex function of carrier count; future tests of retention should report or condition on $C$, not only the mean.
5. The attached executable theory — integer single-carry Monte Carlo with $\varphi(a)=1-a/(48.05+1.158a)$, deposit delay $5.5$ beats, and piecewise retuning on every amount change — is the recommended predictor for gate events and gauges; fractional expected-value recursion should not be used when small integer piles are repeatedly re-picked.

Run ids: `run_38c532de0ebe`, `run_3123cb53edc2`, `run_12a154607884`, `run_41ae54327162`.
