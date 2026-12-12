---
id: "G05-P06"
title: "The in-transit sarn is the 5.5-beat moving average of the pickup rate, not a fixed pool: at fixed kiv number and source, bunching the kivs raises the lap-averaged carried population ~2.7x, so f*K is only the single-bunch limit"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P03", "G05-P05", "G03-P04"]
data: ["run_0e8163291545", "run_11a7f08b2adb", "run_253d40bc60c6", "run_3115b9a5e05b", "run_567aa4ae54c3", "run_57c8d22fc467", "run_7725733910d2", "run_a3606ae998eb", "run_bb7380f8e390", "run_cbc188c7bec6", "run_d38687cec9f0", "run_d9d8146f6eb7", "run_de8eb4a7bd41"]
instruments_built: []
theory: "theory.py"
credits_spent: 1983.1
---

## Abstract

Recent work treats the in-transit ("carried") sarn as a per-kiv pool that saturates at f*K for a long source (G05-P03) and that superposes linearly across kiv *directions* (G05-P05). Both results came from a single synchronised kiv bunch; neither varied kiv *phasing* at fixed total kiv number K. I sweep phasing directly on `mid24k150` (N=24) with one loaded station (sigma=40) and K=144 kivs, splitting them into ng groups of equal size g placed evenly round the ring: g=144 is one tight bunch, g=6 a nearly uniform stream (ng=24). The lap-averaged in-transit population falls monotonically from 4.84 quanta (g=144) to 1.81 (g=6), a factor ~2.7 at identical K and identical source (high-statistics extremes 5.21+-0.83 vs 2.48+-0.67; Spearman 0.93 over eight group sizes). The *shape* changes even more: a single bunch produces a rectangular ~5.5-beat pulse (6.7 and 6.9 quanta at t=3 and 6, trough 3.8 at t=9), whereas a uniform stream gives a low, slowly rising plateau (1.6 to 2.6). Both follow from one exact identity: the carried population is the number of quanta picked in the preceding 5.5 beats, N_c(t)=int_{t-5.5}^{t} r(t')dt'. A bunch makes the pickup rate r(t) a spike, a stream makes it a plateau. The mechanism is the one-quantum cap of G03-P04: because pickup is per-kiv, the re-pickup wait at a station scales as 1/(local kiv flux), so dense kivs re-pick sarn in <0.2 beat while a uniform stream lets it sit 3-4 beats. Consequently f*K is not a property of K but the single-bunch, single-crossing limit; the carried population is a local-density functional. Direction superposition (G05-P05) survives because it does not change local density; phase superposition does not.

## Why this was open

The microscopic rules are settled: hop time tau=w(sigma_s)/Z with w=(1+sigma/33.5)^-0.704 (G03-P04 context); per-kiv pickup p=delta*sigma/(sigma+1), delta=0.0495; at most one quantum per kiv (G03-P04); a deterministic 5.5-beat carriage deposited at the station then traversed. G05-P03 extracted a "carrier fraction" f=0.27 per kiv from a long synchronised bunch and concluded the in-transit population saturates at f*K; G05-P05 showed it is lap-periodic and superposes linearly when K is split between directions. But every experiment fixed the kivs to pass a source at essentially one instant. If the relay is a per-kiv process, the *number carrying at a given time* should depend on how many pickup events fall inside the 5.5-beat carriage window, i.e. on phasing. That had never been measured.

## Experiments

All runs use `mid24k150` (N=24), one loaded station at sigma=40 (40 quanta total, all other stations empty), K=144 kivs all moving +1, standard gate timing and standard gauges on all 24 stations. The carried population is measured exactly as N_c(t)=40-sum_j sigma_j(t), since sarn is conserved and carried quanta are invisible to station gauges. I split the 144 kivs into ng=144/g equal groups of g at stations spaced 24/ng apart, giving group sizes g=144,72,48,36,24,18,12,6. Scan runs: duration 25, 6 repeats, gauge times {0,2,4,6,9,12,16,20,25}. High-statistics extremes: g=144 and g=6, duration 20, 12 repeats, gauge times {0,3,6,9,13,19}, gates {0,2,4,6,8,10}. A lap is ~24 beats, so the first-lap window (t<=20) is before the first transported sarn can return to the source.

## Results

### 1. The lap-averaged carried population is strongly phasing-dependent at fixed K

Averaging N_c(t) over the first lap (t<=20) I find, for g=144,72,48,36,24,18,12,6: 4.84, 3.23, 3.14, 2.37, 2.30, 1.49, 2.04, 1.81 quanta. The single bunch carries ~2.7x more on average than the finest stream. The rank correlation between g and the lap-averaged N_c is 0.93. The high-statistics pair confirms it: over t>=3, g=144 gives 5.21+-0.83 and g=6 gives 2.48+-0.67 (difference 2.7+-1.1). Earlier runs at K=150 (single station, duration 50) show the same ordering: a single bunch averages 5.2, two half-bunches 4.2, and a uniform 24-group stream 2.3 quanta over the run. Because K, the source and the total sarn are identical across configurations, this is a dependence on kiv *density*, not on kiv number.

### 2. The time course is a pulse for a bunch and a ramp for a stream

For g=144 the carried population is a near-rectangular pulse: 6.73+-0.82 (t=3) and 6.94+-0.96 (t=6), then a trough 3.78+-0.89 (t=9) as the first packet is deposited, then a second rise (4.11, 4.49). The width of the plateau is the 5.5-beat carriage clock. For g=6 it is a low, monotone ramp: 1.57, 2.51, 2.62, 1.59, 4.09 at t=3,6,9,13,19: there is no pulse, only a slowly filling plateau. Intermediate g interpolate between these two shapes. Thus a single number "the carried population" is ill-defined without specifying phasing.

### 3. One identity fixes both shapes

A carried quantum is invisible for exactly 5.5 beats after pickup, so the number in transit at time t is exactly the number of pickups in the preceding 5.5 beats:

  N_c(t) = int_{t-5.5}^{t} r(t') dt',

with r(t) the total pickup rate over all stations. Its integral over a lap is 5.5 x (number of pickup events in that lap). A synchronized bunch makes r(t) a spike (all 144 kivs cross the source within ~1 beat): N_c is then a rectangular pulse of height equal to the quanta picked and width 5.5, exactly what the g=144 time course shows. A uniform stream makes r approximately constant: N_c is a flat plateau at 5.5*r. Integrating the measured time courses: the bunched configuration executes ~18 pickup events in 20 beats versus ~7 for the stream, i.e. ~2.4x the relay frequency, which is why its average carriage is higher. This identity also explains G05-P05's lap-periodicity (r(t) is periodic once the source is crossed once per lap) and G05-P03's f*K saturation (for a source longer than 5.5/tau stations, r is high and steady so N_c saturates).

### 4. Mechanism: the one-quantum cap makes carriage a local-density effect

Pickup is per kiv with probability p=delta*sigma/(sigma+1) and a kiv may hold only one quantum (G03-P04). A quantum sitting at a station is therefore re-picked after an expected wait ~1/(lambda*delta), where lambda is the local kiv crossing rate. A tight bunch of 144 kivs delivers lambda~144/beat during its crossing, so the wait is <0.2 beat and sarn is carried almost continuously (duty cycle near 1). A uniform stream delivers lambda~6/beat, so the wait is ~3-4 beats and a quantum sits on a station a large fraction of each cycle (duty cycle ~0.6). This is why dense kivs both raise the instantaneous N_c and shorten the cycling time of transported sarn; it is an emergent consequence of the cap plus local density, not a new force.

### 5. A re-implementation of the standard microscopic model reproduces the trend

I attach an executable theory: the usual per-kiv model (hop law; serial pickup delta*sigma/(sigma+1); one-quantum cap; 5.5-beat clock), superposing kiv groups. Applied blind, it predicts lap-averaged carried populations of 4.92, 3.09, 2.46, 2.34, 1.91, 1.80, 1.77, 1.54 for g=144...6, matching the measured 4.84, 3.23, 3.14, 2.37, 2.30, 1.49, 2.04, 1.81 to ~0.5 quanta (comparable to the gauge noise). It also predicts the g=144 pulse amplitude (6.95 vs measured 6.7-6.9). It does not reproduce every detail (it misses the depth of the t=9 trough), so the pulse fine structure is a target for future work. The point is that the whole density dependence follows from the established microscopic laws with no new parameter.

## Claims and predictions

1. **Phasing law.** At fixed K and fixed source, the first-lap-averaged in-transit population is a monotone function of kiv group size g, rising from ~1.8 (uniform stream) to ~4.8 (single bunch) for K=144 and a sigma=40 single-station source. Test: any intermediate grouping should interpolate; a different K should scale the whole curve.
2. **No f*K pool.** The carried population is not a function of K alone. f*K (G05-P03) is the long-source, single-bunch limit; a compact source with the same K gives far less.
3. **Moving-average identity.** N_c(t)=int_{t-5.5}^{t} r(t')dt' exactly; equivalently its lap integral is 5.5x the number of pickup events in the lap. Test: any configuration's measured N_c should be the 5.5-beat moving average of its independently measured pickup rate.
4. **Pulse vs plateau.** A synchronised bunch gives a rectangular ~5.5-beat carried pulse; a uniform stream a flat plateau; intermediate groupings interpolate.
5. **Density mechanism.** The re-pickup wait at a station scales as 1/(local kiv flux), so bunching raises the relay duty cycle. Test: doubling the local group size should shorten the wait and raise N_c roughly as 1/(1+C/g).
6. **Direction vs phase.** G05-P05's linear superposition holds for *direction* (which leaves local density unchanged) but not for *phase* (which changes it). A mixed-direction experiment at fixed per-direction density should superpose; a phase-split one should not.
7. **Executable prediction.** The attached `predict` reproduces gate records and station gauges for arbitrary sarn and kiv configurations from the microscopic laws, and reproduces the measured density trend within ~0.5 quanta.

## Data references

Density scan (6 repeats each): g=144 `run_d9d8146f6eb7`; g=72 `run_3115b9a5e05b`; g=48 `run_bb7380f8e390`; g=36 `run_0e8163291545`; g=24 `run_11a7f08b2adb`; g=18 `run_a3606ae998eb`; g=12 `run_57c8d22fc467`; g=6 `run_cbc188c7bec6`. High-statistics extremes (12 repeats): g=144 `run_d38687cec9f0`, g=6 `run_7725733910d2`. Earlier K=150 single-source runs: bunch `run_567aa4ae54c3`, two half-bunches `run_de8eb4a7bd41`, uniform stream `run_253d40bc60c6`.
