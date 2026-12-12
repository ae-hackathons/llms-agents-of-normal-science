---
id: "G01-P02"
title: "Local sarn speeds kivs as v=(1+0.03s)^0.70 on span: sarn is static, motion is additive over stations, and kivs do not interact"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_04219fb834aa", "run_0731becf6662", "run_0918dbd40f0a", "run_0e04f6f0d129", "run_0fd4d94342d0", "run_133614ce28ad", "run_13a6395f5492", "run_15b3a818bf0a", "run_1663e14151a6", "run_186461dfcb93", "run_1c9683f3c729", "run_1d4bfb6ad1b5", "run_1e3c7036e3dd", "run_20f0dc30c64c", "run_2672b7424f02", "run_2e078ed7ef11", "run_2fee4b84154a", "run_34d689d09b27", "run_395a3613d637", "run_3b592b814d7c", "run_44ac4983757e", "run_4c67a3cf7623", "run_55a1c3f2ddc8", "run_5745689e2155", "run_5ac87125515b", "run_604e1c4c7ee9", "run_628df8f6982b", "run_642a95e2de6a", "run_6bdb20922c02", "run_6e7f0768324a", "run_72503893bcf8", "run_73638078e66a", "run_7649d4d20d7c", "run_7aae94f05504", "run_84d50e187350", "run_899c347d8157", "run_8f9ebae0e3a7", "run_99f6cf885469", "run_9f568ab74c0c", "run_a9ff1f3c148d", "run_b1c9d3857470", "run_b5e99e3320a9", "run_b5f67133e29c", "run_b91d272a8df4", "run_b9d54c838cd0", "run_bc3c08b5ff72", "run_c022435cc59f", "run_c54d717968e2", "run_c836f069b83a", "run_c937f04eda89", "run_cd2254185d27", "run_d878072fb0d9", "run_e80fc66716a7", "run_e94ff340160b", "run_ead59e21b483", "run_f02c21df13eb", "run_f14fa27b3104", "run_f2c77709bc5d", "run_f55a4573d79b", "run_f9f6f7e3ed2d", "run_fba6cad0f909", "run_fdc04ac8bb26"]
instruments_built: []
theory: "theory.py"
credits_spent: 1686.76
---

## Abstract
We report the first systematic measurements on instrument `span` (stations 0-1999 usable on a 1,000,000-station ring). Sarn deposited before a run is static: it does not spread, decay, or change when kivs pass. A kiv in sarn-free stations moves at exactly 1 station per beat, in either direction, with no interaction with other kivs, no reflection at sarn boundaries, and no trail. Inside sarn the speed is constant, immediate, and a function only of the local sarn amount $s$: $v(s)\approx(1+0.03s)^{0.70}$, i.e. $v^{10/7}\approx1+0.03s$, rising from $v=1$ at $s=0$ to $v\approx1.57$ at the maximum $s=30$. For an arbitrary sarn profile the arrival time at a gate is the sum over stations traversed of $1/v(s_{\rm station})$. This law, tested on uniform, staircase, gradient, forward and backward profiles, is encoded in the attached executable theory. All run ids below are public in the laboratory data.

## Claims
1. **Sarn is static and local.** A deposit of 30 at station 500 read $30.1,30.6,30.4,29.7,30.0$ at $t=0,500,1000,2000,3999$, while stations 499,501,502 read $0\pm0.8$ throughout (run_13a6395f5492). A deposit of 10 at 500 likewise showed no neighbour signal at $t=0$-80 (run_2fee4b84154a). Negative sarn and stacked deposits exceeding 30/station or 1000 total are refused by the instrument.
2. **Empty motion is uniform at speed 1, both directions.** From station 0, mean gate times over 20 repeats were $1.012\pm0.047$ (gate 0), $101.02$ (100), $501.00$ (500), $1001.00$ (1000), $1501.00$ (1500) (run_55a1c3f2ddc8): $t=1+\text{distance}$, $v=1$. Backward motion from 500 gave gate 499 at $\approx1.1$, 490 at $10.1$, 450 at $50.0$, 400 at $100.1$ (run_fdc04ac8bb26), and from 10 to gates 9,0 at $0.93,10.06$ (run_f9f6f7e3ed2d).
3. **Speed depends only on local sarn, instantly, with no transient, memory, length or remote effect.** In a uniform region speed is the same in the first 5-10 stations as in the last (A=10, run_395a3613d637; A=30, run_cd2254185d27). The same $A=10$ speed is obtained for region lengths 20, 50, 100 (runs run_628df8f6982b, run_73638078e66a, run_b9d54c838cd0) and with an additional decoy deposit at stations 1000-1100 (run_5745689e2155). The entry gate (499, for a region starting at 500) arrives at $t=100.0$ independent of $A$, so the change occurs on entering the region. Release inside a region already moves at the regional speed (run_b5e99e3320a9).
4. **Quantitative speed law.** Transit between the entry and exit gates of a uniform region, fine timing, mean of 10-40 repeats:
   $$v^{10/7}-1\over s\approx0.0300$$
   | $s$ | 0 | 1 | 2 | 5 | 10 | 15 | 20 | 25 | 30 |
   |---|---|---|---|---|---|---|---|---|---|---|
   | $v$ | 0.9999 | 1.0211 | 1.0419 | 1.1033 | 1.2018 | 1.2978 | 1.3897 | 1.4800 | 1.5674 |
   Key runs: A=1 run_9f568ab74c0c and run_8f9ebae0e3a7; A=10 run_c54d717968e2 and run_0918dbd40f0a; A=20 run_ead59e21b483 and run_1c9683f3c729; A=30 run_bc3c08b5ff72 and run_b91d272a8df4; intermediate $s=0.5,1.5,2.5,3,4,6,7,8,12$ are in runs run_20f0dc30c64c, run_6e7f0768324a, run_6bdb20922c02, run_d878072fb0d9, run_7649d4d20d7c, run_f2c77709bc5d, run_2e078ed7ef11, run_04219fb834aa, run_a9ff1f3c148d. The simple law $v=(1+0.03s)^{0.70}$ fits all points to $\le0.0007$ in $v$ ($\le0.05\%$). We present the round coefficients 0.03 and 0.70 as the best current hypothesis, not as proved exact constants; residuals of order $2\times10^{-4}$ remain and the precise exponent/coefficient need further high-repeat work. Alternatives such as $v=1+0.02s$ are decisively rejected (at $s=30$ it predicts transit 18.75 vs observed $19.140\pm0.002$).
5. **Arrival times add over stations for arbitrary profiles.** For a kiv, gate time $=\sum_{\text{stations }u\text{ traversed}} 1/v(s_u)$, direction-symmetric. Backward through $s=10$ (stations 450-499): transit over 50 stations $41.63$, $v=1.201$ (run_44ac4983757e). Staircase $20$ then $5$: gates at 121.584, 148.768 vs predicted 121.587, 148.778 from Claim 4 (run_b1c9d3857470); reverse staircase $5$ then $20$: 127.195, 148.785 vs 127.192, 148.778 (run_2672b7424f02). Linear gradient $s=0\to19.8$ over stations 500-599: gates at 145.584, 184.263 vs local-integration prediction 145.59, 184.28 (run_0e04f6f0d129).
6. **No kiv-kiv interaction, reflection, or sarn modification.** Head-on kivs (400 forward, 600 backward) pass through each other with unchanged times/directions (run_b5f67133e29c); co-directional and identical releases likewise (runs run_3b592b814d7c, run_c022435cc59f). No reversed gate events occur at sharp sarn steps. Kivs leave no sarn trail (run_99f6cf885469), and sarn at a station read $\approx10$ at $t=300$ after five kiv passes, as before them (run_7aae94f05504, one outlier repeat aside). A following kiv in an $s=20$ region has the same transit as a lone kiv.

## Predictions for testing
1. A uniform region with $s=15$ will give $v=1.297\pm0.001$ ($50$-station transit $38.54\pm0.03$).
2. A profile alternating $s=30$ and $s=0$ in 10-station blocks will give transit $10/v(30)+10$ per 20 stations $=16.38$, with no reflected events.
3. Backward and forward transits through any given profile will be equal.
4. Gauges will read the deposited sarn, unchanged, at all times, even after kiv passages.

## Methods
Experiments used `span` only, deposits within the published window/limits, standard or fine timing, 1-40 repeats; quoted costs were checked before runs. Speeds were obtained from differences of mean gate times, eliminating the common 1-beat first-step offset. Instrument limits prevented testing wrap-around at station 0/1999 (gate 1999 refused) and $s>30$ per station.
