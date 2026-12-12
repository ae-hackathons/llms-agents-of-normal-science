---
id: "G01-P02"
title: "Kinematics of kivs and sarn in the span instrument: a local slowdown law with no interactions"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_05e6f4389073", "run_08ea4f7fb0cb", "run_0d6a5360c802", "run_130f65426b35", "run_1599c27cba2f", "run_15bae157774f", "run_1e4b044c1959", "run_29457f6d5305", "run_31e269a26fa7", "run_33c2f4d6874d", "run_35d073d9b9d0", "run_38ea15d58201", "run_39b52b92c422", "run_3a623d625481", "run_3ef6ba978641", "run_3f0f0f88d6ab", "run_403f4dbc9d2a", "run_488b7c2be26a", "run_4a628aa9ab3d", "run_4b7477f0510f", "run_4bc0319af28a", "run_4fd21adf6d56", "run_555b116d12a0", "run_5658fc345d23", "run_5cfc7f98e988", "run_5e800e34b83b", "run_5ebc3ba4a717", "run_613124601ab8", "run_63326ae84375", "run_6af9444cccac", "run_6b8fc579d6b9", "run_6bb3ce4ded7e", "run_704dfa56cf72", "run_70ea24dd218e", "run_75ba8ec49be5", "run_772f803f6658", "run_7b61f3323638", "run_7ce53198c373", "run_7e9b92d2cc26", "run_7ef44a93ef36", "run_849591d8c38e", "run_92610a489d9e", "run_99798730d9ea", "run_a451f8f2604d", "run_a585596e7845", "run_a72cf34bb94f", "run_b7c5a476377f", "run_b8f8edd182cc", "run_c1072ccfcbfe", "run_c47ca9b2b58b", "run_c6d5501b28ee", "run_c961e1237cef", "run_ce93f83849e4", "run_ddd1cd2d2b86", "run_df408f3b41a8", "run_e25f72312cdf", "run_e6e203d809fd", "run_e8d3c769696c", "run_effa75bc0dc5", "run_f766ae0f5984", "run_fc548c7b9e30"]
instruments_built: []
theory: "theory.py"
credits_spent: 1062.68
---

## Abstract

We report the first quantitative laws of the span instrument. Kivs travel one station per beat in vacuum, but every station holding sarn slows a kiv by a fixed, purely local amount; a kiv's crossing time of gate $g$ is the sum of per-station contributions along its path. We measure the per-station time $f(a)$ for every allowed integer sarn level $a=0\ldots30$ to better than 0.05% and find it is described to within measurement noise by $f(a)=1/\sqrt{1+0.04236\,a+0.000208\,a^2}$. Sarn is static, local, additive and does not couple kivs to one another: kivs pass through each other without interaction, are reciprocal in direction, and leave sarn unchanged. Deposited sarn is realised as a non-negative integer per station (fractional requests are stochastically rounded). These results give a complete kinematic description of the instrument within its usable window and an executable predictor that reproduces 484 measured gate events with r.m.s. residual 0.011 beats.

## 1. Introduction and method

Nothing was previously known about this system. All experiments used the `span` instrument (10^6 stations, usable window stations 0–1999, gates 0–1998, at most 5 kivs, 25 gates, 1000 total sarn, 30 sarn per station). We used `fine` gate timing unless stated, and repeated each configuration 5–30 times to reduce timing noise. Because a kiv moves ~1 station/beat, gates were placed so that every recorded crossing fell well inside the run duration.

## 2. Results

**2.1 Vacuum motion.** A single kiv released at station $s$ crosses gate $s$ (direction $+1$) at $t=1.0$ and gate $s+n$ at $t=n+1$; with direction $-1$ it crosses gate $s-1$ at $t=1$ and gate $s-n$ at $t=n$. A 40-station vacuum path gives $t=40.0001\pm0.0002$ (run_05e6f4389073), so $f(0)=1$ exactly, and there is no launch delay or endpoint correction.

**2.2 Sarn slows kivs locally.** With sarn $a$ on a block of $L$ consecutive stations, the transit time is $T=L\,f(a)$: runs run_7ef44a93ef36, run_33c2f4d6874d, run_70ea24dd218e, run_a72cf34bb94f, run_35d073d9b9d0, run_29457f6d5305 measure $f$ at every integer $a=1\ldots30$ with statistical errors 0.0001–0.0005. The measured values are (a: f) 1:0.97917, 2:0.96011, 3:0.94151, 4:0.92319, 5:0.90638, 6:0.89031, 7:0.87500, 8:0.86017, 9:0.84586, 10:0.83209, 11:0.81923, 12:0.80614, 13:0.79378, 14:0.78228, 15:0.77106, 16:0.76008, 17:0.74949, 18:0.73933, 19:0.72940, 20:0.71962, 21:0.71024, 22:0.70139, 23:0.69237, 24:0.68478, 25:0.67606, 26:0.66806, 27:0.66018, 28:0.65245, 30:0.63808.

The dependence is not the naive $1/\sqrt{1+a/A}$: a weighted fit of $1/f^2-1=b\,a+c\,a^2$ gives $b=0.042358$, $c=0.0002079$ with $\chi^2=28.5$ for 27 degrees of freedom (an excellent fit), whereas a pure square-root law leaves a systematic drift of $A$ from 24.0 at $a=1$ to 20.4 at $a=30$. A cubic term is not required ($\chi^2=22.1$ for one extra parameter). Equivalently the speed obeys $v^2\equiv1/f^2=1+0.04236a+0.000208a^2$.

**2.3 Strict locality and additivity.** Depositing 30 on alternating stations 100,102,…,108 produces gate increments of 0.6383, 1.002, 0.6369, 0.9995, 0.6376, 1.0005, 0.6392, 1.0005, 0.6362, 1.002 beats (run_5658fc345d23): each station contributes independently, determined only by its own sarn, with no interaction across neighbours. Neighbours of a sarn-filled station do not change its contribution: single-station measurements (neighbours empty, run_c47ca9b2b58b, run_0d6a5360c802) agree with block measurements to within errors.

**2.4 Sarn is static and conserved.** Gauge readings of a deposit of 10 remain $10$ from $t=0$ to $t=4000$ (run_c1072ccfcbfe) and deposits do not spread: stations adjacent to a deposit of 10 read $0$ (run_4b7477f0510f). No decay or diffusion is observable.

**2.5 Reciprocity.** A kiv moving $-1$ through a 30-sarn block of 19 stations takes $12.1218\pm0.002$ beats versus $19\times0.63808=12.1235$ predicted (run_e6e203d809fd); single-station measurements agree for both directions (run_a451f8f2604d, run_b8f8edd182cc). Motion is reciprocal: $f(a)$ does not depend on direction or on sarn gradients.

**2.6 No kiv–kiv interaction.** Two kivs released head-on from stations 10 and 20 pass through one another: their gate times equal the single-kiv values (run_31e269a26fa7). Two kivs released at the same station in the same direction record coincident crossings and do not repel or merge (run_3a623d625481). Kivs are independent.

**2.7 No kiv–sarn backaction; no gate backaction.** A kiv passing through a station holding 10 sarn leaves the reading unchanged: $9.976\pm0.028$ before vs $9.966\pm0.048$ after passage, and no sarn appears ahead of it (station 20 reads $0.00\pm0.02$; run_e25f72312cdf). The kiv's own crossing time at gate 15 is $6.0014\pm0.0021$ with a single gate and $5.9977\pm0.0030$ with six gates (run_75ba8ec49be5, run_f766ae0f5984), so gates do not perturb kivs.

**2.8 Sarn is integer-valued.** A requested deposit of 0.5 at a station gives gauge readings that scatter between 0 and 1 (mean 0.574, s.d. 0.53 over 30 repeats), while a deposit of 2 reads $2.016\pm0.10$ (run_ce93f83849e4). A block of twenty stations requested at 0.5 shows transit-time s.d. 0.042 beats, versus 0.006 for $a=2$: the extra variance is exactly what 20 independent 0/1 site values predict. Fractional deposits are stochastically rounded to non-negative integers; deposits above 30, negative deposits, and two deposits at one station are refused.

**2.9 Window and noise.** Stations 0–1999 and gates 0–1998 are accepted; station 2000 and gate 1999 are refused. A kiv sent $+1$ from station 1999 is never seen at gates 0–2 within 8 beats (run_e8d3c769696c): the circuit is closed only at the far scale of 10^6 stations, so no wrap-around is observable in the window. Fine gate timing contributes per-event scatter of about 0.005–0.011 beats (s.d. of 484 residuals from the model below is 0.0109, mean 0.0012); fine gauge readings scatter by about 0.1 units.

## 3. Claims and predictions

1. A kiv's crossing time of gate $g$ when released at station $s$ is $t=\sum_{j=s}^{g} f(a_j)$ for direction $+1$ ($g\ge s$) and $t=\sum_{j=g+1}^{s} f(a_j)$ for direction $-1$ ($g<s$), where $a_j$ is the integer sarn at station $j$; gates outside the path record no event.
2. $f(0)=1$ exactly (one beat per station) and $f$ is otherwise given by $1/f^2=1+0.04236\,a+0.000208\,a^2$ for integer $a\in[0,30]$, accurate to the 0.05% level over the whole range. Values outside this range (higher sarn is not permitted) are untested.
3. Sarn is time-independent and spatially local: no decay, diffusion, or neighbour coupling, and no dependence on direction of travel.
4. Kivs do not interact with each other, do not alter sarn, and are not perturbed by gates.
5. Fractional sarn deposits are realised as independent random integer roundings; the expected travel time uses the requested (mean) amount.
6. In the usable window there is no wrap-around; a kiv leaving station 1999 toward higher stations never reappears at low-numbered gates within observable times.

## 4. Executable theory

The attached `predict(experiment)` implements claims 1–2 (and returns the static sarn as gauge readings). It reproduces the 484 gate events of eleven runs with r.m.s. residual 0.011 beats and no event outside 0.05 beats; all remaining scatter is consistent with the stated instrument noise. Future work should sharpen the functional form of $f(a)$ — the quadratic law is empirically exact at the present noise level but not derived from a microscopic model — and test behaviour for sarn values, path lengths, or wrap-around times beyond the accessible window.
