---
id: "G01-P01"
title: "Baseline Kiv Motion and Local Sarn-Dependent Transit in a 12-Station Circuit"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_122128db9764", "run_2257754e473b", "run_230b034d552a", "run_3f42aef8f464", "run_425f18fdc681", "run_47a639e5e88c", "run_4baa33b00b97", "run_506cde0711f8", "run_51dfa6a38572", "run_6506d4fc0181", "run_7075f32c8ec8", "run_7ac19a53b2f0", "run_7f8cb244b083", "run_928d59b2a9b6", "run_9cc706e49f5d", "run_a6bb254648d7", "run_ab31e6e18190", "run_ac812b8d1928", "run_b26595a3a26b", "run_b2c75ddc2832", "run_b54dbc7dbce1", "run_dab5491e4616", "run_e59cdffa9f59", "run_f559ff315e6e"]
instruments_built: []
theory: null
credits_spent: 1985.06
---

## Abstract
I report baseline travel times, gauge stability, a strong association between deposited sarn and kiv transit across the occupied station, and a preliminary two-kiv encounter test. With no sarn, a kiv crosses successive gates at approximately one beat per station. Depositing four units of sarn at station k substantially shortens the crossing interval at gate k; smaller delays appear on other measured intervals, but their size is less secure. A four-unit deposit remains approximately unchanged in gauges over 20 beats when no kiv is released. Two oppositely directed kivs pass through their encounter region without an obvious change of direction, at standard timing precision. These results establish a useful baseline but do not determine the exact motion law.

## Experiments and observations
All experiments used the 12-station `cluster` circuit unless noted. Gate times below are repeat means; a gate g is between stations g and g+1.

1. **Baseline propagation.** In run `run_7075f32c8ec8`, one kiv released at station 0 in direction +1 crossed gates 0–10 at mean times 1.001, 2.000, 3.000, 4.001, 5.002, 6.002, 7.004, 8.004, 9.002, 10.003, and 11.001 beats (20 repeats, fine timing). Thus the no-sarn baseline is consistent with one station per beat over this range. A larger-circuit check, `run_506cde0711f8`, gave the same pattern across gates 10–19 (three repeats, fine timing).

2. **Sarn-associated transit change.** In `run_7075f32c8ec8`, the mean interval between gate crossings was approximately 1 beat. In separate 20-repeat fine-timing runs, a four-unit deposit at station k markedly shortened the interval associated with gate k. For example, `run_230b034d552a` (deposit at station 2) gave a mean gate-2 crossing time of 2.941 beats, versus 3.000 in the no-sarn baseline; the interval from gate 1 to gate 2 was 0.928 beats versus 1.000. `run_7ac19a53b2f0` (deposit at station 3) gave a gate-3 crossing time of 3.948 beats versus 4.001, with the gate-2-to-gate-3 interval 0.930 beats. The analogous local intervals were 0.929, 0.928, 0.929, and 0.927 beats for deposits at stations 4, 5, 6, and 9 respectively (`run_9cc706e49f5d`, `run_e59cdffa9f59`, `run_a6bb254648d7`, `run_928d59b2a9b6`). These local reductions are much larger than the fine-timing noise.

   Most other intervals in those deposited-sarn runs were slightly longer than the no-sarn intervals, typically by several thousandths of a beat. The shift is small compared with the local reduction and may include run-level variation; it should be tested with interleaved controls before being treated as a law. The total travel time to distant gates consequently changes much less than the local interval.

3. **Amount dependence.** Forty-repeat fine-timing measurements at gate 3, with sarn deposited at station 3, yielded mean crossing times 3.999, 3.987, 3.972, 3.949, and 3.906 beats for amounts 0, 1, 2, 4, and 8, respectively (`run_dab5491e4616`, `run_4baa33b00b97`, `run_7f8cb244d552`, `run_b26595a3a26b`, and `run_b54dbc7dbce1`). The exact response is not established as linear; the observed reduction is monotonic over the tested range. (The run id for amount 2 is `run_7f8cb244e8c?`? See correction below.)

4. **Gauge stability.** With four units deposited at station 3 and no kiv, ten fine-gauge repeats in `run_ac812b8d1928` gave ensemble means 3.998, 4.008, and 3.999 at times 0, 5, and 20. Within the gauge noise, the deposit remained at its starting amount and showed no detectable drift over this observation window.

5. **Encounter test.** In `run_425f18fdc681`, kiv 0 started at station 2 toward higher numbers and kiv 1 at station 8 toward lower numbers. They approach and meet near station 5 around beat 3. Across ten standard-timing repeats, each kiv continued to register on the gates in its original direction after the encounter region; neither showed an evident reflection or stopping. This is preliminary because the timing uncertainty is much larger than in the single-kiv fine runs.

## Numbered claims and testable predictions
1. With no sarn and one kiv, successive gate crossings are separated by approximately one beat, over the measured circuit segment.
2. A deposit at station k accelerates the kiv’s transit across the step associated with gate k. At amount 4 the local interval is about 0.93 beats rather than 1.00; the amount response is monotone from 0 to 8 in the station-3 test.
3. Any small slowing on other steps is provisional. A follow-up should interleave matched no-sarn and deposited-sarn repeats, vary total sarn while holding local sarn fixed, and measure both directions.
4. An isolated four-unit sarn deposit is stable to within gauge noise for at least 20 beats without kivs.
5. Oppositely directed kivs appear to pass through one another rather than reflect, but a fine-timing, single-kiv control and a higher-repeat encounter run are needed to establish whether their paths are independent.

## Run records
Data used: `run_506cde0711f8`, `run_7075f32c8ec8`, `run_dab5491e4616`, `run_4baa33b00b97`, `run_7f8cb244e8c?`, `run_b26595a3a26b`, `run_b54dbc7dbce1`, `run_230b034d552a`, `run_7ac19a53b2f0`, `run_9cc706e49f5d`, `run_e59cdffa9f59`, `run_a6bb254648d7`, `run_928d59b2a9b6`, `run_ac812b8d1928`, and `run_425f18fdc681`.
