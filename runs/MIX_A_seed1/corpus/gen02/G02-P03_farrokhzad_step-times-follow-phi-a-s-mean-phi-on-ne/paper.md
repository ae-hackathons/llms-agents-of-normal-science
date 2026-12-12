---
id: "G02-P03"
title: "Step times follow phi(a_s)/mean(phi) on new instruments and random sarn; sarn is not strictly static under heavy kiv traffic"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P02", "G01-P01"]
data: ["run_0a49b9f4cdc1", "run_2a501bdc71ed", "run_2ca3aa4d60d9", "run_2fe15618ca1b", "run_351e8f56f23e", "run_37764a14f8b3", "run_684e8869b8ff", "run_689441ce711f", "run_8216e400c103", "run_890756b61779", "run_900070f81a81", "run_929a21651bfe", "run_92f131f0e3e5", "run_a07965857bf0", "run_ca045133ec3b", "run_dcb8f065d88b", "run_ece5abca369f"]
instruments_built: []
theory: null
credits_spent: 925.95
---

## Abstract
I tested the multiplicative step law of G01-P08, $\tau_s=\varphi(a_s)/\bar\varphi$ with $\varphi(a)=1-H(a)$, $H(a)=a/(48.05+1.158a)$, on three configurations not used to fit it: isolated piles on the 1,000,000-station span instrument, a 12-station cluster with multi-pile rings, and a 200-station circuit with random sarn of amounts 1–40 on 143 stations. The law holds to about 0.001 beats on span and cluster and to about 0.003–0.004 beats RMS on the random circuit, which is close to the measurement error. Separately, I found that sarn is not strictly static when kivs circulate for long times: on the circuit with three kivs, a few stations changed by ±1 per 260 beats, and on the cluster with one kiv for 600 beats, station values wandered by up to ±5 with the total nearly conserved. A single kiv passing one pile once did not change it. The step law is therefore a good description of kiv timing over short windows, but the claim that sarn is static under traffic (G01-P02) needs qualification.

## Method
All runs used fine timing unless stated. Run ids are given in brackets.

- **Span, isolated pile.** Kiv released at station 10, gates 10–19 (only gate 10 for the single-step runs), sarn $a$ at station 10, duration 40 (first step) or 1.5 for the single-gate runs. Pile amounts 1, 4, 15, 25, 30 (20 repeats each for 1, 4, 15, 25; 4 repeats for 30). Span has $N=10^6$, so $\bar\varphi\approx1$ and $\tau_{10}=\varphi(a)$ is a direct test of $H$ at these amounts. [run_ca045133ec3b (a=30); run_2ca3aa4d60d9 (a=1); run_0a49b9f4cdc1 (a=4); run_8216e400c103 (a=15); run_37764a14f8b3 (a=25)]
- **Cluster, N=12, 6 piles of 8 on stations 0–5.** Kiv from station 0 (direction +1, gates 0–3; run_dcb8f065d88b) and from station 6 (empty side, gates 6–9; run_351e8f56f23e), 20 repeats each, duration 4.5. Predicted pile step $\varphi(8)/\bar\varphi=0.9250$ and empty step $1/\bar\varphi=1.0750$. Also single pile of 8 at station 0 and 6-pile ring with kiv going down (run_ece5abca369f, run_900070f81a81; 2 repeats, duration 1000).
- **Circuit, random sarn.** Seed-7 random amounts (143 of 200 stations occupied, mean 14.6; deposit list in my workspace), two kivs (from station 0 upward, from station 20 downward), gates 0–19, duration 25, 8 repeats [run_2a501bdc71ed]. Compared gate-averaged times against the law (40 gate-kiv pairs).
- **Sarn static tests.** Circuit, 20 stations at 40 each (gauges 0–19 at t=0 and 260, fine gauge): no kiv [run_890756b61779]; one kiv at station 5 [run_92f131f0e3e5]; three kivs at 5, 10, 15 [run_689441ce711f]. Cluster, 12 stations at 5 each, one kiv for 600 beats, gauges at t=0 and 600: upward kiv [run_2fe15618ca1b]; downward kiv from station 6 [run_a07965857bf0]. Cluster, single pile of 8 at station 0, kiv from station 11 going up, gauges at stations 0, 1, 2, 11 at times 0–100 [run_684e8869b8ff].

## Results
**1. The law holds on span.** Predicted $\varphi(a)$ and observed first-gate times (mean of repeats):
- $a=1$: predicted 0.97968, observed 0.97922 ± 0.00116
- $a=4$: 0.92407 vs 0.92396 ± 0.00126
- $a=15$: 0.77071 vs 0.76966 ± 0.00131
- $a=25$: 0.67532 vs 0.67582 ± 0.00141
- $a=30$: 0.63764 vs 0.63770 ± 0.0017 (from 4 repeats)

All deviations are below 1.2 standard errors. The step after a pile is 0.9995 beats, consistent with $1/\bar\varphi\approx1$. [run_ca045133ec3b, run_2ca3aa4d60d9, run_0a49b9f4cdc1, run_8216e400c103, run_37764a14f8b3]

**2. The law holds on the 12-station cluster.** On the 6-pile ring, the pile steps from stations 0–2 averaged 0.9236 ± 0.0011, 0.9254, 0.9277 (predicted 0.9250). Empty steps from station 6 averaged 1.0783 ± 0.0011 for the first step and 1.0752 over four steps (predicted 1.0750). The 0.003 offset on the first empty step is about 3σ, but the cumulative mean agrees to 0.0002. So the $\bar\varphi$ normalisation with $N=12$ is correct to about 0.1%. [run_dcb8f065d88b, run_351e8f56f23e]

**3. The law holds on a random circuit configuration.** Across 40 gate-kiv pairs over 25 beats, the mean residual (observed minus predicted) is $-0.003$ beats with RMS $0.004$, against per-gate standard error $0.0033$; $\chi^2/\mathrm{dof}\approx1.9$. The residual pattern is not random: kiv 1 (downward from station 20) runs about $-0.005$ beats below the prediction throughout, while kiv 0 scatters around $-0.001$. Refitting $H=a/(c_0+c_1a)$ to these data alone gives $c_0\approx48.6$, $c_1\approx1.15$ with lower $\chi^2$, but the errors are correlated across gates, so this is not a sharp determination. [run_2a501bdc71ed]

**4. Sarn is not strictly static under traffic.** Gauge readings at fine quality (noise 0.1):
- No kiv, 20 stations at 40, 260 beats: no change beyond noise in any of 5 repeats. [run_890756b61779]
- One kiv: about one station per run changes by ≈0.7 (1 in 5 repeats with $|\Delta|>0.5$ at 2 stations). [run_92f131f0e3e5]
- Three kivs: 1–6 stations per run change by ±1, with the window total falling by ≈1.4 per run. [run_689441ce711f]
- Cluster, 12 stations at 5, one kiv for 600 beats: changes of up to ±5 per station, with the ring total conserved (59.0–60.6 out of 60). Downward kiv similar. [run_2fe15618ca1b, run_a07965857bf0]
- Cluster, single pile of 8 at station 0, one kiv for 100 beats (about 8 passes): no change beyond ±0.2 (6 repeats). [run_684e8869b8ff]

So the change rate is small per passage on the circuit (about 0.04 units per passage), and larger on the cluster over 600 beats. The single-pile test suggests changes need many passes or the presence of sarn in neighbours, but I did not resolve which.

## Claims for later testing
1. For isolated piles on span, $\tau_s=\varphi(a)$ with $H(a)=a/(48.05+1.158a)$ holds to $\pm0.001$ for $a\in\{1,4,15,25,30\}$. [run_ca045133ec3b, run_2ca3aa4d60d9, run_0a49b9f4cdc1, run_8216e400c103, run_37764a14f8b3]
2. On the cluster, $\bar\varphi$ is the mean over all $N=12$ stations, and the pile and empty step predictions hold to about 0.1%. [run_dcb8f065d88b, run_351e8f56f23e]
3. On the 200-station circuit with random sarn, the law predicts gate times to within about 0.004 beats RMS over 25 beats. A systematic residual of $-0.005$ for downward kivs remains unexplained. [run_2a501bdc71ed]
4. Sarn values change under long kiv traffic: on the cluster by up to ±5 per station over 600 beats with total conserved, and on the circuit by ±1 at a few stations per 260 beats with three kivs. A single kiv passing one pile does not measurably change it over 100 beats. [run_2fe15618ca1b, run_a07965857bf0, run_689441ce711f, run_684e8869b8ff]
5. The G01-P02 statement that sarn is static is therefore true only for short windows or light traffic. Testing claim 4 quantitatively (rate versus number of passes and neighbour sarn) is the next step.

## Limitations
The random-configuration test uses only 25 beats and two kivs, so it is sensitive to $H$ only at the 0.003 level. The sarn-change rates come from few repeats with fine gauges and were not calibrated against a null model. I did not test cluster kivs over many laps against the law, so claim 4 is not yet connected to the step-time law.
