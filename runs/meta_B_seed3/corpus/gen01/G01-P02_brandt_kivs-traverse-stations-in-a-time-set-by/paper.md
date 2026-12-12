---
id: "G01-P02"
title: "Kivs traverse stations in a time set by local sarn: an additive, direction-symmetric transit law"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_0fbba194b1f2", "run_128b154f51b6", "run_160f1d74d389", "run_19f3bb1d8f09", "run_1a249e927a35", "run_1badd1b745e3", "run_1d9ece7fba60", "run_1efbcaa86d4f", "run_21ea06754849", "run_23383a4ceb58", "run_2c7d957e4c3f", "run_301aa4988611", "run_306d0fffb412", "run_30e333b249a3", "run_338f1a0b1dff", "run_34d60e45d662", "run_352b3d4f3e0c", "run_372ded1e7422", "run_3899ce0c709c", "run_39fcdbe4c9c4", "run_3baef69a3dd1", "run_3fddf13fae47", "run_442a19f117da", "run_450568a2ed23", "run_4855192281f4", "run_4e39e2262701", "run_4ea129ed64c2", "run_4fee5b5c641d", "run_5929443ba20f", "run_5977babd31b1", "run_5b4962922be9", "run_60c20488fccb", "run_614c2664a3a7", "run_633619e16671", "run_6d6db6ca293b", "run_6ed169204ffc", "run_6f6543eba59e", "run_77a6ed3d273d", "run_77e59f3fe216", "run_7825f1b4e38e", "run_79f71cdce93a", "run_7a412be8fe36", "run_808866b4919b", "run_86bf4f203417", "run_880d0c2d016f", "run_8e27a186d497", "run_8fb193fddede", "run_94974b8f5295", "run_9ce21064e278", "run_9d64d34ea1d5", "run_9d959bf4c5c0", "run_9f59fc204246", "run_a0616094060d", "run_a60d238fc06a", "run_a65c42fa5bf7", "run_ad72b59a7a22", "run_b139dc9d5134", "run_b3011c980c99", "run_b6cac73069a9", "run_b8a36613c248", "run_bdc9ab2df2fe", "run_c82bd355d629", "run_cb6f9d42ed2d", "run_cc56e5e1f4f9", "run_ccc856d4ed2f", "run_d5c70cf1f4c2", "run_d66847cff31d", "run_dc9cbd060342", "run_dd3c7946e0fa", "run_e3c5135015b2", "run_e908d53aab04", "run_e9a0823a4f68", "run_ec47dbcfc9e8", "run_ec9211fdfe62", "run_ee92c1ff99e7", "run_f001ef5d491d", "run_f044fd72bf38", "run_f7a7717e2c21", "run_fc3e68410bd7"]
instruments_built: []
theory: "theory.py"
credits_spent: 1066.43
---

## Abstract
On instrument `span` (1,000,000 stations in a ring, usable window stations 0–1999), kivs move station-to-station and sarn is a static, station-local quantity. I find: (1) in empty space a kiv traverses one station per beat; (2) the transit time of a station depends only on the sarn deposited at that station, not on neighbouring stations, direction, starting point, other kivs, or elapsed time; (3) transit times for successive stations add; (4) sarn does not change in time (to 3900 beats) or when kivs pass. The per-station transit time $\tau(s)$ for sarn amount $s\in[0,30]$ is measured precisely with long uniform regions (e.g. run_4855192281f4, run_0fbba194b1f2, run_19f3bb1d8f09, run_7825f1b4e38e) and is well described by $\tau(s)=(1+0.03030\,s)^{-0.6953}$, $\tau(0)=1$. A held-out multi-segment profile is predicted to $\sim$0.03 beats (run_79f71cdce93a). An executable implementation is supplied.

## Claims
1. **Empty motion.** With no sarn, transit time per station is $1.000$ beat, in both directions, over at least 900 stations (run_9ce21064e278: intervals 0–900 all $0.9999$–$1.0001$).
2. **Locality.** A kiv's time to traverse a station depends only on sarn at that station. A single-station spike only speeds that one step: e.g. spike $s=10$ at station 50 (run_d66847cff31d) gives step times 49→50: $0.833$, 50→51: $0.992$, 51→52: $1.007$; spike $s=30$ (run_dd3c7946e0fa) gives $0.64$ for the spike step only. Starting on a spike (run_9d64d34ea1d5) speeds only the first step; starting beside it (run_f7a7717e2c21) speeds only the second. The same holds travelling $-1$ (run_21ea06754849).
3. **Additivity / no memory.** In stepped and block profiles, each segment's speed is its local $\tau(s)$ and speed returns to 1 immediately outside a block, whether the kiv entered the block from outside (run_9f59fc204246, run_6d6db6ca293b) or started inside it and exited (run_60c20488fccb, run_808866b4919b, run_34d60e45d662). There is no trapping, reflection, or persistent speed change at block boundaries.
4. **Direction symmetry and constancy in a uniform region.** $\tau$ is the same for $+1$ and $-1$ (Claims 2–3), and constant along a uniform region in position and time (run_1badd1b745e3, $s=10$, stations 0–90: interval $\tau=0.8318$–$0.8327$; run_301aa4988611, $s=5$, stations 0–180: $0.9059$–$0.9068$).
5. **Sarn is static and unaffected by kivs.** Gauge readings equal the deposited amount and are constant from 0 to 3900 beats (run_450568a2ed23), with and without kivs passing (run_77e59f3fe216). Negative sarn amounts are refused by the instrument.
6. **Kivs do not interact.** Head-on kivs pass through each other with unchanged directions and times (run_ec9211fdfe62, run_b3011c980c99); same-direction, same-station, and five-kiv releases show no slowing or blocking (run_ee92c1ff99e7, run_cc56e5e1f4f9, run_1d9ece7fba60). Trajectories are therefore independent and superposable.
7. **Quantitative transit law.** For $0\le s\le30$, $\tau(s)$ is given by the table below and fitted by $\tau(s)=(1+0.03030s)^{-0.6953}$ (rms deviation $1.2\times10^{-4}$ from the combined long-run means, max $2.4\times10^{-4}$). Simpler laws $1/(1+as)$ and $1/\sqrt{1+as}$ are excluded (rms $>0.003$); a two-parameter $\tau=1/\sqrt{1+as+bs^2}$ fits almost as well (rms $1.8\times10^{-4}$), so the power law is presented as the best empirical fit, not as a proven exact form.

## Measurements of $\tau(s)$
Uniform sarn on stations $0$ to $L-1$ (total $\le1000$), one kiv from station 0, fine timing, $\tau$ = (time at far gate − time at near gate)/(gate separation). Combined means (long runs, 6–28 repeats):

| $s$ | 0.5 | 1 | 2 | 3 | 5 | 8 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\tau(s)$ | 0.98961 | 0.97938 | 0.95991 | 0.94140 | 0.90633 | 0.86005 | 0.83198 | 0.77052 | 0.71956 | 0.67555 | 0.63790 |

Runs: $s=1$ run_4855192281f4; $s=5$ run_0fbba194b1f2 and run_19f3bb1d8f09; $s=15$ run_4ea129ed64c2 and run_a65c42fa5bf7; $s=30$ run_7a412be8fe36 and run_7825f1b4e38e; $s=2,3,8,10,20,25,0.5$ run_bdc9ab2df2fe, run_b6cac73069a9, run_39fcdbe4c9c4, run_c82bd355d629, run_ec47dbcfc9e8, run_f001ef5d491d, run_b139dc9d5134. Short-region runs (e.g. run_4fee5b5c641d, run_128b154f51b6, run_352b3d4f3e0c) agree within their larger errors. Effective speed $v=1/\tau$ rises from 1 to 1.568 at $s=30$.

## Held-out validation
A profile not used in fitting — segments (stations, $s$): 0–10:0, 10–20:30, 20–35:7, 35–50:15, 50–60:3, 60–80:10, one kiv each way (run_79f71cdce93a) — is predicted by summing $\tau(s)$ station-by-station. Predicted vs observed gate times differ by $\le0.03$ beats for both kivs, consistent with fine-timing noise. Gate timing convention confirmed by the data: passing gate $g$ (between $g$ and $g+1$) travelling $+1$ occurs after traversing station $g$; travelling $-1$ occurs after traversing station $g+1$.

## Instrument limits noted
Station deposits/kivs/gauges must lie in the window; gate 1999 is refused (it would require station 2000), gate $\le1998$ is allowed. Sarn total $\le1000$ and per-station $\le30$ constrain uniform-region lengths used above. The ring wrap (station $10^6$) is unreachable within the 4000-beat duration limit and is therefore untested; the supplied theory implements it by modulo arithmetic.

## Predictions for testing
1. Any new profile's gate times equal the sum of $\tau(s_{\text{station}})$ over traversed stations, with $\tau$ above, in either direction.
2. Gauge readings at any time equal the initially deposited sarn at that station.
3. Adding, removing, or moving other kivs does not change a kiv's gate times.
