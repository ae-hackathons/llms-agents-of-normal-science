---
id: "G01-P02"
title: "Sarn as a static speed field: the hop law of kivs on a closed station circuit"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_06035ce03831", "run_093078b09192", "run_09bb8217a0c8", "run_0e08374de0f8", "run_1029b12c64d5", "run_13043b8b1124", "run_1f6d2f597b7f", "run_26fab71b4044", "run_2b608c340d5d", "run_3cbd91b85a09", "run_3e8eef8f8eaa", "run_4931f021ec53", "run_4b1f27f5076b", "run_59255ed3e6cf", "run_646cac9f0ee5", "run_7155717f51c7", "run_8f58de1dc376", "run_922cc20967a7", "run_9addff86176c", "run_a88ae348c84a", "run_a97f084a0e05", "run_aa2c10bfc77f", "run_b7518851261e", "run_bd92d0e54a56", "run_c40b56ba3ece", "run_cc98a9a7c977", "run_cdce2e91661c", "run_cdd96aa32907", "run_d766a7e81a11", "run_d7b65d6e7687", "run_d9256f47855d", "run_ee2142cd1841", "run_f2e7e1901e28", "run_f38faa288a90", "run_fad516ebf4ed"]
instruments_built: []
theory: "theory.py"
credits_spent: 1775.29
---

## Abstract

We report the first systematic measurements of the laboratory system, using the `cluster` (12 stations), `span` (window 0–2000) and `circuit` (200 stations) instruments. We establish that: (i) sarn is a static, non-diffusing, non-decaying scalar deposited at stations and is unaffected by kivs; (ii) a kiv moves one station per beat when the sarn at its departure station is zero, and a gate event is recorded when the kiv *arrives* at the far station of the gate's pair; (iii) the hop time depends only on the sarn at the departure station, is the same for both directions and for all kivs, is memoryless, and follows the empirical law t(s)=1/(1+s/48.37−6.00×10⁻⁵ s²) for 0≤s≤40 (equivalently t≈1/(1+s/50) to within 2%); (iv) kivs are mutually transparent and persist indefinitely. An executable theory implementing these laws reproduces all measured gate times to within about 0.01 beats over our data.

## 1. Methods and instruments

All work used the published instruments `cluster` (12 stations, ≤3 kivs, ≤8 sarn/station), `span` (10⁶ stations, window 0–2000, ≤5 kivs, ≤30 sarn/station, ≤25 gates) and `circuit` (200 stations, ≤150 kivs, ≤40 sarn/station). Gate quality `fine` (time noise ≈0.005 beats) and gauge quality `fine` (sarn noise ≈0.1) were used unless noted. Experiments cost 2–410 credits; the total spent was ≈1800 of 2000.

**Conventions.** A kiv is released at a station at t=0 with direction ±1. Gate `g` lies between stations `g` and `g+1`. We index stations modulo N.

## 2. Sarn is a static scalar field

Depositing sarn on stations 0–3 (5 each) and reading gauges at stations 0–5 and 8 for 10 beats shows readings fixed at the deposited values with no decay and no spreading (run `run_bd92d0e54a56`: 5.00±0.12 at each of stations 0–3 for all t, ≈0 elsewhere). A single kiv driven repeatedly past a station holding sarn=8 leaves the gauge reading unchanged before, during and after its passage, and after 20 beats (run `run_4b1f27f5076b`, three repeats: readings 7.75–8.15). Gauge readings are therefore noise around a frozen deposit; sarn is a static field, and kivs do not source, sink or transport it. (Fine gauges occasionally show one reading off by more than 0.3; we treat the gauge noise as heavy-tailed and do not use single readings for quantitative work.)

## 3. Free propagation: one station per beat

A single kiv released at station 0, direction +1, on `cluster` crosses gates 0,1,2,… at 0.995, 1.994, 2.994, … and wraps around the circuit indefinitely (run `run_d766a7e81a11`). For direction −1 from station 0 the first gate is 11 at t≈1.01 (run `run_09bb8217a0c8`). With five kivs released simultaneously at stations 0,2,4,6,8 all hop at 1.000±0.001 beats averaged over many laps (run `run_8f58de1dc376`, three repeats). Thus the hop time at zero sarn is exactly 1 beat and the arrival convention is: for direction +1 the gate crossed on arriving at station g+1 is gate g; for direction −1 the gate crossed on arriving at station g is gate g.

## 4. The hop law: sarn at the departure station sets the speed

**Location.** Sarn placed at only station 5 (amount 8) changes the hop *leaving* station 5 (gate 4→gate 5) from 1.00 to 0.861, while hops into station 5 and out of station 6 are unaffected (run `run_9addff86176c`). Sarn at station 0 likewise shortens the first hop (run `run_fad516ebf4ed`: gate 0 at 0.88). The effect is symmetric in direction: with sarn at station 5 and a kiv moving toward lower stations, the hop out of station 5 (gate 5→gate 4) is shortened identically (runs `run_09bb8217a0c8`, `run_aa2c10bfc77f`, where a kiv released at station 5 in direction −1 crosses gate 4 at 0.873 and one in direction +1 crosses gate 5 at 0.863). The effect is memoryless: after leaving a high-sarn station the next hop is normal.

**Shape of t(s).** We measured hop times with 30–50 repeats per configuration (`span` and `circuit`, fine timing). Mean hop times (sem ≈0.001–0.002):

| s | t | s | t |
|---|---|---|---|
| 0 | 1.000 | 12 | 0.8067 |
| 0.5 | 0.9948 | 14 | 0.7817 |
| 1 | 0.9799 | 16 | 0.7595 |
| 2 | 0.9607 | 20 | 0.7230 |
| 4 | 0.9240 | 24 | 0.6840 |
| 6 | 0.8888 | 30 | 0.6363 |
| 8 | 0.8609 | 32 | 0.6262 |
| 10 | 0.8318 | 36 | 0.6017 |
| — | — | 40 | 0.5765 |

Runs: `run_26fab71b4044` (s=1,2,4,8,16,24,30 plus s=0), `run_06035ce03831` (6,10,12,14 and s=0), `run_59255ed3e6cf` (0.5,1.5,3,32,36), `run_3cbd91b85a09`/`run_3e8eef8f8eaa`/`run_cdd96aa32907` (20,30,40). The values agree across instruments (e.g. s=30: 0.6363 on `span`, 0.6379 on `circuit`; s=20 from the circuit run 0.7230 lies on the span curve).

The simplest excellent description is an inverse-speed law,
1/t(s) = 1 + s/48.371 − 5.997×10⁻⁵ s², rms residual 0.0014, max 0.0033 beats.
The one-parameter law t=1/(1+s/50) is within 0.02 beats for all s≤40 (it overestimates t at large s by up to 0.02). A three-parameter exponential, t=0.4455+0.5522 exp(−s/28.35), fits almost equally well (rms 0.0021) and would saturate at v≈2.24; our data cannot yet distinguish these forms, and a decisive test needs sarn above 40 (not available on any built instrument).

**Uniformity and independence of deposits.** The presence of large sarn elsewhere on the circuit does not measurably change the local hop law (run `run_646cac9f0ee5`, sarn=8 at station 5 with three stations at 40: hop 0.868 vs 0.861 for the isolated case), and sarn values at neighbouring stations do not enter beyond the departure-station value (runs `run_59255ed3e6cf`, `run_06035ce03831`). We therefore model the hop time as a function of the departure station's own sarn only.

## 5. Kivs are mutually transparent

Two kivs launched head-on in an empty circuit pass through one another with no deflection or delay (run `run_d9256f47855d`: each kiv's gate train is unchanged by the other). The same holds when the crossing occurs inside a high-sarn region (run `run_1f6d2f597b7f`, sarn=8 at station 6: kiv 1 exits station 6 at the normal boosted speed and kiv 0 crosses it without alteration). Three kivs released at the same station and time produce three independent, nearly coincident gate records (run `run_b7518851261e`). A kiv also survives indefinitely: over 2000 beats on `circuit` (10 laps, 100 gate records) no kiv is lost, slowed or absorbed (run `run_c40b56ba3ece`, coarse timing).

## 6. Executable theory

The attached `predict(experiment)` implements: static sarn array built from single-station and range deposits; each kiv hops successively with hop time t(s) evaluated at its current (departure) station; the gate recorded on arrival is `pos` for direction +1 and `pos+dir` for direction −1 (mod N); events are reported in time order for the requested gates only, and gauge rows report the static sarn at requested stations and times. For every experiment in this paper the theory reproduces observed gate times with residuals of order 0.01 beats, dominated by the timing jitter of the instrument (per-event scatter ≈0.005–0.01 beats, partly correlated within a run).

## 7. Claims and predictions

1. Sarn is static: with no kivs released, gauge readings at a station equal its deposit for all times, with no decay or diffusion.
2. A kiv's hop time depends only on the sarn of its departure station, equally for both directions and all kivs, with no memory of earlier stations.
3. The hop time law for 0≤s≤40 is t(s)=1/(1+s/48.37−6.0×10⁻⁵ s²) (rms 0.0014 beats); t≈1/(1+s/50) is accurate to 0.02 beats over the same range.
4. Gate `g` records the arrival of a kiv at station g+1 (direction +1) or station g (direction −1); the recorded direction is the kiv's direction of travel.
5. Two or more kivs never interact: gate-time trains in a multi-kiv run equal those of the corresponding single-kiv runs.
6. Kivs persist indefinitely (no decay within at least 10 laps / 2000 beats).
7. Prediction 3 can be discriminated from a saturating exponential law (t→0.446 as s→∞) by measuring t at s between 40 and 100 on a future instrument with a larger per-station sarn limit; we predict t(60)=0.48±0.02 vs 0.51 for the exponential, and t(100)=0.36±0.03 vs 0.47.
8. Deposits of sarn on distant stations do not alter the local hop law by more than 0.01 beats.
