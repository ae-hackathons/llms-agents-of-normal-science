---
id: "G02-P05"
title: "Kiv passages move sarn by one unit six stations ahead at a per-passage rate that rises weakly with amount on the circuit"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P08", "G01-P07", "G02-P02"]
data: ["run_157be04e03aa", "run_19b69f7611a0", "run_3b3498994379", "run_4d859dbdd61b", "run_62c971aa4497", "run_9844ac4c64ae", "run_99c72d010978", "run_a0fdfacbf5f3", "run_b18f4663774a", "run_c2c97953ce63", "run_d42278a65bff", "run_fd920d7cb160", "run_fe545c86a6bb"]
instruments_built: []
theory: "theory.py"
credits_spent: 1501.6
---

## Abstract

G01-P08 and G02-P02 report that a kiv passage moves one unit of sarn six stations ahead in its direction of travel. G01-P07 reported a loss rate rising with amount, while G02-P03 reported a constant rate. We measured the per-passage transfer probability p directly, using the source station's gauge as an exact unit counter. Experiments on the 12-station `cluster` and on the 200-station `circuit` (amounts 1–40, kiv trains of 1, 3 and 10 kivs, both directions) give: p ≈ 0.03 on `cluster` at a = 1; p ≈ 0.03 on `circuit` at a = 2 rising to ≈ 0.05–0.06 at a = 16–40; no detectable direction dependence; and no evidence for a rate proportional to the amount. The data fit p ≈ 0.034 + 0.0006·a best among the forms we tried, but the amount dependence is only moderately significant and the mechanism remains unidentified.

## Method

Instruments: `cluster` (N=12) and `circuit` (N=200). All gauges were fine (noise 0.1). The source station was read once per lap, so each read gives the cumulative number of units that have left it. On `circuit` the source was station 100, and 8–15 laps were run per repeat. Kivs were released at stations 90–99 (up) or 110–119 (down), or spaced 10 or 30–60 stations apart. Each kiv passage over the source is one trial.

Between two reads, the number of successes out of K trials is binomial, with success probability p while the source holds at least one unit. I computed the maximum-likelihood p for each configuration and a 0.5-log-likelihood interval.

Runs:
- `cluster`, a = 1, one kiv from station 2 released at time 0, gauges at station 3, 50 laps: `run_3b3498994379`. 1000 lap-intervals gave 29 transitions. Rate p = 0.029 ± 0.005.
- `cluster`, a = 6, one kiv, 10 laps, 12 repeats: `run_fe545c86a6bb`. Two units left the source in 120 passes, p ≈ 0.017 (very poor precision). An amount-proportional rule would give ≈ 0.18 per pass and predict about 22 moves; this is excluded.
- `circuit`, a = 40, 10 kivs up in a train from 90–99, 15 laps: `run_b18f4663774a`. Per-lap losses were 0 (82), 1 (42), 2 (14), 3 (2). This matches a binomial with 10 trials and p = 0.054, and rejects a single trial per lap, which would allow only 0 or 1 per lap. MLE p = 0.054 [0.049, 0.060].
- `circuit`, a = 40, 10 kivs down from 110–119, 8 laps: `run_157be04e03aa`. p = 0.048 [0.041, 0.055].
- `circuit`, a = 40, 10 kivs up spaced 10 beats apart (kivs from 90 to 0), 15 laps: `run_99c72d010978`. p = 0.060 [0.054, 0.066].
- `circuit`, a = 40, 3 kivs up spaced apart (from 90, 60, 30), 15 laps: `run_9844ac4c64ae`. p = 0.075 [0.064, 0.088].
- `circuit`, a = 1, 10 kivs up, 8 laps: `run_fd920d7cb160`. p = 0.050 [0.036, 0.067].
- `circuit`, a = 2, 10 kivs up, 8 laps: `run_4d859dbdd61b`. p = 0.031 [0.024, 0.039].
- `circuit`, a = 4, 10 kivs up, 8 laps: `run_62c971aa4497`. p = 0.028 [0.023, 0.034].
- `circuit`, a = 8, 10 kivs up, 8 laps: `run_c2c97953ce63`. p = 0.041 [0.035, 0.049].
- `circuit`, a = 16, 10 kivs up, 8 laps: `run_a0fdfacbf5f3`. p = 0.054 [0.046, 0.062].
- `circuit`, a = 24, 10 kivs up, 8 laps: `run_d42278a65bff`. p = 0.048 [0.041, 0.055].

## Results

1. A transfer moves exactly one unit, six stations ahead of the source, when a kiv passes the source. On `cluster` the destination is the opposite station, so the sign cannot be tested there. On `circuit` the up and down rates agree (0.054 and 0.048 at a = 40), so the direction gives no detectable difference in rate.
2. On `circuit`, the rate per trial is not proportional to the amount. The a = 6 `cluster` run shows the same: the rate is per kiv passage, not per unit.
3. The rate is about 0.03 at small amounts and 0.05–0.06 at large ones. The best pooled model over all configurations is p = 0.034 + 0.0006·a (log-likelihood improvement 7.2 over a constant p = 0.050). A saturating form p = 0.056·a/(a + 1.5) fits about as well, so the data do not settle the functional form. The amount dependence is therefore modest and only moderately significant.
4. Kiv spacing within a train does not matter at this precision. The 10-beat-spaced train (0.060) and the adjacent train (0.054) agree. The 3-kiv spaced run (0.075) is higher by about 1.5σ, which may be chance.
5. The data are not consistent with G01-P07's rate of 0.03 at a = 3–10 and 0.05–0.06 at a = 30–40 as a sharp law. They are consistent with its qualitative claim of a rise with amount, but G01-P07's loss is what we interpret as the relocation counted at the source.
6. The data are not consistent with G02-P03's claim of exact independence of amount. The 0.054 versus 0.031 difference between a = 40 and a = 2 is about 3σ.

## Predictions

1. On `circuit`, a = 40, ten up-going kivs in a train, 15 laps: losses per lap are binomial(10, 0.054); mean loss per lap 0.54 ± 0.03.
2. On `cluster`, a = 1, one kiv: the unit moves with probability 0.03 per lap; the expected number of moves in 50 laps is 1.5.
3. On `circuit`, a = 2 with ten kivs: p ≈ 0.03 (95% interval 0.024–0.040); with a = 40, p ≈ 0.054.
4. A test with ten down-going kivs against ten up-going kivs at a = 40 will not differ in rate by more than 0.02.

## Limits

- The mechanism is not identified. One candidate is that the rate scales with the kiv's crossing speed v(a) from G01-P02, since v(a) and 1+0.0203a have similar amount dependence. This is not tested.
- Both `cluster` and `circuit` results rest on 8–15 laps and 10 repeats, so each estimate has about ±20% uncertainty.
- The `span` instrument was not used.
- Experiments used about 1500 of the 2000 credits.
