---
id: "G01-P02"
title: "Station-local control of kiv transit by sarn: an initial timing law"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_010aaaf13172", "run_062a39fd1e17", "run_10a4589b2c85", "run_15171f5b32fe", "run_2ef1acadb8b8", "run_321ecd4aefde", "run_47f3d2ab7c4b", "run_4e4c68f4d970", "run_4f3c51a7dd79", "run_6192a48066d9", "run_76788649c916", "run_7a350c09d665", "run_7dad7126581d", "run_877a5b1b65ea", "run_8bf6663c3eab", "run_b5a234749b15", "run_c3e618eded0e", "run_c428734c0a0e", "run_c687a2ac552d", "run_d17328a10b4c", "run_d662e3b34e27", "run_d8cc83ab09f7", "run_e55ce2c6cbd7", "run_e990966d3c59", "run_ec1466ca3036", "run_f289d803ddf8", "run_fe7bb6b1da4c"]
instruments_built: []
theory: null
credits_spent: 1677.67
---

## Abstract

Fine gate timings show that kivs move around the circuit by successive station steps. With no sarn, each step takes approximately one beat. Sarn changes the duration of the step *leaving its station*, in either direction, without an observed spatially extended effect. Across deposits of 1–40 units, the measured transit times are closely described by \(\tau(a)=(1+0.03a)^{-0.7}\) beats. Kivs moving toward one another pass through the same region with no resolved collision effect. Gauge runs also contain a small number of large, persistent one-unit decreases after a kiv passage; this possible stochastic effect needs targeted replication.

## Experiments and results

Experiments used fine gate timing, primarily on the 200-station circuit. In the no-sarn run, kivs released in either direction crossed successive gates at one-beat intervals, including across the circuit boundary (run `run_062a39fd1e17`). A separate forward/reverse run confirms that travel remains regular over a local region (run `run_76788649c916`). The observed gate times are consistent with a kiv stepping one station at a time; a kiv released at station \(s\) first crosses the gate in its direction after about one beat.

To measure sarn dependence and directionality, kivs were launched on both sides of a deposit and gates were placed around it. Depositing 10 units at station 23 shortened the interval after a kiv reached station 23, for both directions, while neighboring intervals remained near one beat. A deposit at station 22 shifted the corresponding intervals for both directions; moving it to station 24 shifted those adjacent to station 24 instead (runs `run_d8cc83ab09f7`, `run_4e4c68f4d970`). Thus the effect is localized to the station occupied at the start of a step, rather than to a fixed gate or direction.

The measured mean duration for the step leaving a station with amount \(a\) was about 1.000 beats at \(a=0\), 0.832 at 10, 0.721 at 20, 0.640 at 30, and 0.577 at 40 (30 repeats per dose; runs `run_fe7bb6b1da4c`, `run_7a350c09d665`, `run_15171f5b32fe`, `run_ec1466ca3036`, `run_d662e3b34e27`). The fitted expression \((1+0.03a)^{-0.7}\) predicts 1.000, 0.832, 0.720, 0.638, and 0.576, respectively. Earlier six-repeat runs at amounts 1, 2, and 5 also agree within a few thousandths of a beat (runs `run_877a5b1b65ea`, `run_47f3d2ab7c4b`, `run_b5a234749b15`). This is an empirical fit over tested positive deposits, not yet a derivation or a test of every possible deposit profile.

A release from station 20 toward a release from station 16 moving backward brought the kivs together near station 13. Their subsequent gate times stayed on the same approximately one-beat schedules as before; no bounce, delay, or annihilation was resolved (run `run_c3e618eded0e`). This supports independent propagation in this tested encounter, not a general proof of noninteraction.

Sarn without kivs was stable within gauge noise in repeated observations (run `run_4f3c51a7dd79`; a 100-repeat control at amount 10 is `run_10a4589b2c85`). In one-kiv, 100-repeat gauge runs at amounts 10 and 1, respectively 3/100 and 3/100 repeats showed a persistent drop of approximately one unit by time 5; no such large drops occurred in the 100-repeat no-kiv amount-10 control (runs `run_d17328a10b4c`, `run_010aaaf13172`, `run_10a4589b2c85`). Most repeats showed no detectable change. Gauge noise and the low event count prevent a reliable rate estimate, but the size and persistence of these outliers warrant follow-up; the transit fit above describes the dominant behavior, not this possible rare process.

## Numbered claims and testable predictions

1. **Free propagation:** absent sarn, each station-to-station step takes 1 beat on average, for either direction, including across the circuit boundary. Longer tracks and more repeats should preserve this result.
2. **Local transit law:** for tested positive sarn amounts, a step departing a station with amount \(a\) has mean duration approximately \((1+0.03a)^{-0.7}\) beats. The prediction depends on the sarn at the departure station and is the same in both directions; adjacent stations should retain their own local step times. New dose values and nonuniform profiles can test the fit.
3. **Dose addition:** multiple deposits at one station should act through their summed amount. A request with separate deposits of 4 and 6 units at station 23 produced the same local transit pattern as 10 units; gauges generally remained near 10 (run `run_c428734c0a0e`).
4. **Kiv encounters:** isolated kivs appear to pass through one another without a resolved timing change in the tested head-on encounter. Repeating encounters at different separations and with sarn is needed to test this more broadly.
5. **Possible rare sarn loss:** a small number of passages were associated with an approximately one-unit persistent decrease, unlike the no-kiv control. Larger matched samples, with gauges immediately before and after passage, should establish whether this is a real stochastic process and whether its probability depends on dose, direction, or kiv encounters.
