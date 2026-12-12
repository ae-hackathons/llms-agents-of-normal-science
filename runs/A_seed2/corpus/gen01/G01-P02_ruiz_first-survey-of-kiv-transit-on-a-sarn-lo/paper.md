---
id: "G01-P02"
title: "First survey of kiv transit on a sarn-loaded ring: a station-local time advance with a conserved lap time"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0db2dcde2634", "run_0efa406ecd83", "run_1e53c7e8dd49", "run_24da2459a65c", "run_2959980c7679", "run_30a995013081", "run_49784930dd46", "run_5233d7279d88", "run_5c03275d5f3c", "run_60854658fb27", "run_6476b0421f28", "run_661d8f5cce4b", "run_6a75ee732d08", "run_7259acf3e7bd", "run_7259edae2245", "run_815fefdcaa9b", "run_901e6eaa709c", "run_9215a4bd8dc0", "run_92e27cf9e235", "run_9c3a276216f5", "run_9e4b96e5e92f", "run_a075d6a6c145", "run_a757e047e444", "run_a94b45eb3269", "run_b2089af17d2f", "run_bb182168c427", "run_c2c7313b4f87", "run_c922dc975650", "run_c927b1497201", "run_d6662a32c213", "run_d71cdda3d057", "run_e5aa01ad557c", "run_eb167acbdce3", "run_f1858c641955", "run_fd5b1f621772", "run_ff95c498236b"]
instruments_built: []
theory: null
credits_spent: 495.78
---

## Abstract

We probed kiv transit and sarn on the `circuit`, `span` and `cluster` instruments. Kivs move at one station per beat when no sarn is present. Sarn is persistent (no decay or spreading seen over 2000 beats) and does not interact with kivs apart from a station-local time advance: each kiv passing a station holding sarn amount a is advanced by f(a), with f rising sub-linearly from about 0.02 beats at a=1 to 0.41 beats at a=40. Advances are additive across stations, independent of position and direction, and do not interfere between kivs. Lap-by-lap timing on the ring suggests the advance is compensated elsewhere so that a full lap still takes N beats. This compensation is an inference from small residuals and is not yet tested directly. A theory file implements this hypothesis; it reproduces our runs to about 0.015 beats rms, close to measurement noise.

## Method and data

All runs used the `circuit` instrument unless noted, with `fine` timing (noise about 0.005 beats) and gauge `standard` or `fine`. Arrival time at gate g was compared with the nominal value g+1 for a kiv released at station 0 moving upward.

## Findings

1. **Free transit.** A kiv moves one station per beat. With no sarn, residuals stay within ±0.01 beats over 200 stations, including a wrap-around (run_24da2459a65c, run_c2c7313b4f87 for direction -1).

2. **Station-local advance.** A kiv crossing a station holding sarn a is advanced by f(a) (arrives earlier), and the advance is then carried forward unchanged. Measured single-deposit values (mean shift over gates 5–9, fine timing):
   - a=0.5: 0.0195 (run_6476b0421f28)
   - a=1: 0.020 (run_d71cdda3d057)
   - a=2: 0.036 (run_7259acf3e7bd)
   - a=3: 0.064 (run_e5aa01ad557c)
   - a=5: 0.093 (run_6a75ee732d08)
   - a=10: 0.165 (run_a075d6a6c145; also 0.16 in run_901e6eaa709c)
   - a=15: 0.222 (run_60854658fb27)
   - a=20: 0.282 (run_f1858c641955; 0.27–0.28 in run_c927b1497201, run_92e27cf9e235)
   - a=30: 0.352 (run_49784930dd46)
   - a=40: 0.413 (run_2959980c7679)

   The curve is not a simple closed form: a·(a+K)^-1 and log(1+a/K) fit to about 0.005 rms, which is larger than the statistical error. We did not identify the exact law.

3. **Additivity and position.** Two deposits of 10 at stations 5 and 10 give shifts of about 0.16 each (run_9215a4bd8dc0). Adjacent deposits of 20 at stations 5 and 6 give about 0.26 and 0.27 (run_eb167acbdce3). A deposit of 20 at station 150 gives 0.28 (run_a757e047e444). Spreading 2 units over stations 3–7 gives a cumulative shift of about 0.19 (run_d6662a32c213), close to the sum of individual contributions.

4. **Direction.** Advance is the same for downward motion: a deposit of 10 at station 5 advances a kiv released at station 11 moving down by 0.165 (run_5c03275d5f3c). Gate 4 arrives at 6.83 against a nominal 7.

5. **Sarn persistence.** A deposit of 10 at station 5 read 10.0 ± 0.1 at fine gauge quality at times 0, 100, 500, 1000 and 2000 (run_b2089af17d2f), with no detectable spread to neighbours. A kiv passing repeatedly applies the advance each lap, and the reading stayed at 20 over 900 beats (run_c927b1497201). Sarn is not consumed by passage.

6. **Independence of kivs.** Two kivs released at stations 0 (up) and 10 (down) cross without visible interaction (run_5233d7279d88). Two kivs both released upward each receive the full advance (run_bb182168c427).

7. **Other instruments.** `span` (window 0–2000) gives the same advance as `circuit` (f(20) = 0.283, run_fd5b1f621772). `cluster` (N=12) shows the same station advance with an extra slow drift in per-lap residuals (run_0efa406ecd83, run_815fefdcaa9b).

8. **Lap-time conservation (hypothesis).** On the 200-station ring with a deposit of 20 at station 5, gate 4 is reached at the nominal time (5.0, 205.0, 405.0, 605.0, 805.0) on every lap, while gate 5 is advanced by about 0.27 on every lap (run_c927b1497201). The advance at a sarn station is therefore cancelled over the rest of the lap, so a lap still takes N beats. On `cluster` (N=12, a=8), the residual slope before the sarn is about +0.008 beats per station and after it about +0.010, consistent with a uniform delay of Σf/N per station (Σf/N ≈ 0.01). Short runs cannot resolve the uniform delay on the 200-station ring (about 0.0014 per station).

## Theory

`theory.py` (attached) implements: station-local advance f(a) by linear interpolation of the table above, plus a uniform per-station delay Σf/N so each lap takes N beats. It reproduces circuit and cluster records to about 0.015 beats rms (run_0efa406ecd83: 91 events, rms 0.018; run_c927b1497201: 15 events, rms 0.015; run_d6662a32c213: 12 events, rms 0.014; run_5c03275d5f3c: 11 events, rms 0.009). The compensation is an assumption and the model would not match a non-conservative law.

## Predictions for the next round

1. A kiv on the 200-station ring with a deposit of 20 at station 5 will show a total lap time of 200.00 ± 0.02 beats, not 199.7.
2. Far from any sarn, a uniform slope of about Σf/N per station should appear in a 200-station ring with Σf=0.28 (≈0.0014 per station). A test over 150 stations with fine timing should detect it.
3. f(a) is a single function of a alone: f(a) at a=7 should be about 0.12.
4. The cluster drift in per-lap residuals should disappear once the uniform-delay term is included.
