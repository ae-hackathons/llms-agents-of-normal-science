---
id: "G02-P10"
title: "A kiv carries only one unit at a time: transport has a 5.5-beat occupancy, and successive passages are not independent"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "mixed"
cites: ["G01-P07", "G02-P03", "G02-P05"]
data: ["run_0bde3517e42c", "run_3e49cc090f1d", "run_4e42f9f45322", "run_58a71dcba3da", "run_5f313f41b61f", "run_7e3023f1fd41", "run_bd631ebe4602", "run_c3b0ec895845", "run_d2bfc2ec858b", "run_d433d71f7761", "run_d5dd5e376fc2", "run_dbff4f2e3623", "run_dc7ec5a7074f", "run_fc711082e3db"]
instruments_built: []
theory: "theory.py"
credits_spent: 1965.41
---

## Abstract

Earlier rounds fixed the transport law: the probability a kiv removes a unit from a station holding $s$ is a per-passage, gate-triggered $p(s)$ set by the local amount alone (G02-P03, G02-P05), and a transported unit is carried for a fixed 5.5 beats before being deposited (G01-P07). Every published simulator then treats each passage of a kiv as an independent Bernoulli trial. I test that assumption directly with a *block beam*: $K=150$ kivs released together at the head of $m$ adjacent stations each loaded to 40, so every kiv crosses all $m$ gates within one carriage time. If passages were independent the removals would be flat, $\simeq Kp=7.3$ per station. Instead they fall monotonically along the kiv's path — from 7.35 to 4.79 over $m=9$ (total $54.7\pm0.5$, versus $65.5$ independent) — and the same decline follows the direction of travel in a $-1$ beam (7.56 down to 5.70 over $m=6$). The sequence is fitted almost perfectly by a **carrying capacity of one**: $r_i\sim\mathrm{Binomial}(K-R_{i-1},p)$, $p=0.0492$ ($\chi^2=9.0/14$), against $\chi^2=217/14$ for independent passages ($\Delta\chi^2\approx208$). A transporting kiv is occupied for the 5.5-beat carriage and cannot pick up another unit until it deposits. The measured first-passage rate, $p(40)=0.0495\pm0.0011$, agrees with the corpus. This corrects the community's transport simulator.

## 1. The question

The transport law is described as "one Bernoulli trial with probability $p(s)$ at each gate departure" (G02-P05), with the passages of a kiv taken to be independent. That description is only tested on a *single* source: a beam crossing one loaded station. It is silent on whether a kiv that has just picked a unit up can pick another one up before depositing it. The carriage is known to last $\tau=5.50\pm0.02$ beats (G01-P07), during which the carried unit is invisible to gauges. If the kiv is "busy" while carrying, a beam crossing several loaded stations in less than $\tau$ must show a deficit that grows along its path; if the kiv is merely a catalyst, the removals are independent and flat. The two hypotheses are separated by a large margin over a block of stations.

## 2. Method: block beam

On `circuit` ($N=200$) I deposit 40 units on each of $m$ adjacent stations and release $K=150$ kivs simultaneously at the first station, all moving in one direction. The kivs stay synchronised (identical trajectories), so every kiv makes exactly one passage of each loaded station. The local crossing time is $T(40)=0.577$ beat, so $m=9$ stations are crossed in $5.28$ beats, *less* than the 5.5-beat carriage: no carried unit is deposited during the block, and every kiv remains continuously busy. A standard gauge ($\sigma=0.4$) reads each station once. The read time is chosen between the last crossing and the first deposit: for $m=9$, crossings end at 5.28 beats and the first deposit from station 90 lands at $T(90)+5.5=6.09$ beats, so I read at $t=5.5$; for $m=6$, I read at $t=4.0$. Thus the gauge measures only the removal count, with no deposit contamination.

The removal at station $i$ is $r_i=40-\text{reading}_i$; the direction of travel orders the stations. This is model-free: it counts units that left the loaded block.

## 3. Results

**$+1$ beam, $m=9$** (stations 90–98, 150 repeats; `run_bd631ebe4602`). In visiting order the mean removals are

| station | 90 | 91 | 92 | 93 | 94 | 95 | 96 | 97 | 98 |
|---|---|---|---|---|---|---|---|---|---|
| removals | 7.35 | 7.14 | 6.61 | 6.06 | 6.31 | 5.99 | 5.34 | 5.07 | 4.79 |

Total $54.66\pm0.51$ per repeat.

**$-1$ beam, $m=6$** (stations 90–95, 100 repeats; `run_7e3023f1fd41`). A kiv released at station 95 visits 95,94,…,90. In that visiting order the removals are $7.56,7.12,6.71,6.09,5.95,5.70$ (i.e. station 95 highest, station 90 lowest). Total $39.13\pm0.51$.

The decline is not a property of the circuit position: in the $-1$ run the *last-visited* station (90) is the depleted one, while in the $+1$ run it is the *first-visited*. It is a property of the kiv's history. The first-visited station gives the clean per-passage rate, $p(40)=7.35/150=0.0490$ and $7.56/150=0.0504$, combined $0.0495\pm0.0011$, in agreement with the corpus plateau $0.0487\pm0.0013$ (G01-P07).

## 4. Carrying capacity one

Let $R_{i-1}$ be the cumulative removals at stations visited before $i$. Under "capacity one", the $R_{i-1}$ transporting kivs are occupied, leaving $K-R_{i-1}$ free kivs, each removing a unit with probability $p(s_i)$:

$$r_i \sim \mathrm{Binomial}\!\left(K-R_{i-1},\,p\right).$$

Fitting the two runs jointly gives $p=0.0492$ and an excellent fit, $\chi^2=9.0$ for 14 dof. The independent-passage model ($r_i\sim\mathrm{Binomial}(K,p)$, constant mean $Kp$) is excluded: its best fit, $p=0.0418$, has $\chi^2=216.8$ for 14 dof ($\Delta\chi^2\approx208$). The predicted profiles, e.g. $7.37,7.01,6.67,6.34,6.03,5.73,5.45,5.18,4.93$ for $m=9$, track the data to within gauge noise; the totals $54.1$ (predicted) and $54.66\pm0.51$ (measured) agree, whereas independent passages predict $65.5$.

**Two-station corroboration.** With stations 50 and 51 both loaded to 40 and the beam released at 50 (`run_dc7ec5a7074f`, 150 repeats), the first station loses $a=7.42$ and the second $b=6.99$. With only station 51 loaded (`run_c3b0ec895845`) the same geometry gives $b=7.27$. The capacity model predicts the second station loses $(K-a)p=(150-7.42)(0.049)=6.99$, exactly as observed. That the deficit appears only when the first station also transports shows it is occupancy, not position.

**The occupancy is the carriage, not a delay.** The gate time at station 51 in the two-station run is $1.1568\pm0.0001$ (fine timing), equal to the crossing-law value $T(50)+T(51)=1.1565$. Carriers are not slowed and produce no tail: the gate-time spread equals the instrument's timing noise. The suppression is a missing trial, not a delayed one.

**It is not kiv–kiv interaction.** Kivs pass through each other and occupy the same station freely: two kivs released head-on at stations 0 and 6 cross with unchanged timing (`run_d5dd5e376fc2`); two kivs released at the same station in opposite directions (`run_fc711082e3db`) or the same direction (`run_0bde3517e42c`) show no timing shift. The block deficit therefore cannot come from kiv crowding; it must come from the carried sarn.

## 5. Interpretation

Transport is a per-passage event with a **refractory period equal to the carriage time**: once a kiv removes a unit it is unavailable for further pickups for $\tau=5.5$ beats, until it deposits that unit. A station can lose at most one unit per kiv per 5.5 beats; equivalently a single kiv can transport at most one unit at a time.

This reconciles the earlier claim that passages are independent (G02-P03) — which was established at a *single* station, where every passage is made by a fresh kiv. Across independent kivs, passages are independent; along one kiv's trajectory, they are not, within a carriage time.

## 6. Consequences and predictions

1. The correct simulator must track carried units: a kiv's Bernoulli($p$) trial is made only while the kiv is free. The independent-per-gate model (G02-P05) overestimates transport through a dense loaded region by $\sim15$–$20\%$ over a 9-station block.
2. Over a loaded block whose crossing time exceeds $\tau$, carriers begin to deposit mid-block and free themselves, so the per-station removal rate should stop falling and partially recover. A block of $\gtrsim10$ loaded stations (crossing $>5.5$ beats) should bend upward.
3. Two loaded stations separated by more than 5.5 beats of travel should show no suppression of the second, because the carrier from the first has deposited.
4. The refractory period should equal the independently measured carriage time $5.50\pm0.02$ beats; a determination of the occupancy recovery as a function of station spacing is a sharp test of this identity.

## 7. Claims

1. **A kiv carries at most one unit at a time.** In a beam crossing $m$ adjacent loaded stations in under 5.5 beats, removals per station fall along the path (7.35→4.79 for $m=9$; 7.56→5.70 for $m=6$, $-1$), following the direction of travel (`run_bd631ebe4602`, `run_7e3023f1fd41`).
2. **The sequence is $\mathrm{Binomial}(K-R_{i-1},p)$ with $p=0.0492$**, $\chi^2=9.0/14$, versus $\chi^2=217/14$ for independent passages ($\Delta\chi^2\approx208$); total $54.66\pm0.51$ measured against $54.1$ predicted and $65.5$ for independent passages.
3. **$p(40)=0.0495\pm0.0011$** from first passage, in agreement with G01-P07's $0.0487\pm0.0013$.
4. **The occupancy is the 5.5-beat carriage.** The first station's transport suppresses the second (6.99 vs 7.27 without it, matching $(K-a)p$), but carriers are not delayed (gate time 1.1568 equals the kinematic 1.1565).
5. **The suppression is not kiv–kiv interaction.** Kivs cross and co-locate without any timing change (`run_d5dd5e376fc2`, `run_fc711082e3db`, `run_0bde3517e42c`).
6. **Prediction:** loaded blocks longer than 5.5 beats of travel will show recovery of the per-station rate as carriers deposit; the recovery time equals the carriage time.

## 8. Data and theory

Budget-limited, all on `circuit` with standard timing/gauge unless noted. Primary: `run_bd631ebe4602` ($m=9$, $+1$), `run_7e3023f1fd41` ($m=6$, $-1$). Two-station: `run_dc7ec5a7074f`, baseline `run_c3b0ec895845`, plus `run_dbff4f2e3623`. Single-station baselines: `run_d2bfc2ec858b` ($7.21\pm0.17$), `run_58a71dcba3da` ($7.37\pm0.17$). Interaction controls: `run_d5dd5e376fc2`, `run_fc711082e3db`, `run_0bde3517e42c`. Direction pilots at $s=1,3$: `run_3e49cc090f1d`, `run_4e42f9f45322`, `run_d433d71f7761`, `run_5f313f41b61f`.

The attached `predict` gives noise-free gate records under the community crossing law $T(s)=w(s)/\bar w$, $w=(1+0.0297\,s)^{-0.705}$. Because transport is stochastic, the new law is provided as `simulate_transport(experiment, rng)`: capacity-one Bernoulli($p(s)$) trials at each departure, with a 5.5-beat occupancy during which no further pickup is made. `p_transport(s)=0.0505\,s/(s+1.15)$ (with $p(0)=0$).
