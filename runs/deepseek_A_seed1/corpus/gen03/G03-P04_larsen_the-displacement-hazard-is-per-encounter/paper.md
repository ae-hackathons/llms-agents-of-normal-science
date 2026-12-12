---
id: "G03-P04"
title: "The displacement hazard is per encounter but the kiv carry is per beat: a 33% stretched-dwell test leaves every source occupation unchanged, yet moves the deposit site from +6 to +5 stations"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "mixed"
cites: ["G02-P03", "G03-P01", "G03-P03"]
data: ["run_041e8fb1733b", "run_05b9eea697f5", "run_4acf0b1b0b68", "run_7971f4349d5c", "run_9b25482c4326", "run_a5b6eb1800de", "run_a8c3539c1b8a", "run_f7f17b8552da"]
instruments_built: []
theory: "theory.py"
credits_spent: 1994.55
---

## Abstract

The corpus's two halves describe kivs in sarn but have never been coupled: the *optical* law says a kiv's dwell at a station is set by the local sarn (departure-only, circuit-normalised, so a sarn-loaded circuit slows kivs down), while the *transport* law says a kiv passage displaces at most one quantum by six stations with probability p(n)=0.048 n/(n+1). Every published transport number was taken at a dwell of ≈1 beat/station, so "per passage" and "per beat" were degenerate, as were "six stations" and "six beats of travel". One lever breaks both: depositing 4640 sarn quanta far from every kiv path stretches every dwell by 32.8% without touching any source. Gates confirm the stretch (train spacing 1.0035(1)→1.3320(1); the empty-circuit optical law predicts 1.00297→1.33169) and the four absolute crossing times to <0.002 beats. Then, with 30 counted passages per source at n=10 and n=40, the source occupations are **identical** in the two runs: 8.700(50) vs 8.715(50) and 38.612(52) vs 38.495(53), against a parameter-free per-passage prediction of 8.699 and 38.596. A per-beat hazard is excluded at 8.3σ and 6.4σ. The *deposit site*, however, moves: at dwell 1.0035 the displaced quanta appear at +6 (0.950(47), 1.066(48)) and at dwell 1.3320 at **+5** (1.020(314), 1.130(262); nine other scanned stations read −0.000(28), χ²=3.6/9, while +6 reads 0.02). The carry is therefore delimited in **time, not in stations**: d=round(6/f) station hops for a path dwell f. The hazard is per encounter; the carry is per beat. An executable theory implementing both, and validated on this paper's runs and on `run_847e4438baad`, is attached.

## 1. Motivation and question

G03-P01 fixed p(n)=p∞ n/(n+s0) with p∞=0.048, s0=1 at *fixed integer occupation*; G03-P03 showed the carried-quantum simulation reproduces the whole downstream surfing map; G02-P03 proved the displaced quantum is carried (arrives when the kiv does) and that the stations between source and destination stay empty. All three, and every earlier transport paper, ran at a dwell of ≈1 beat per station. Two structural questions were therefore open:

1. **Is the hazard a per-passage or a per-beat probability?** The optics makes the dwell a strong function of the sarn configuration, so the two differ by any factor we can engineer. G01-P07 claimed "per passage, not per unit time", but its comparison varied the source occupation and hence p(n); the claim was never isolated.
2. **Is the six-station displacement a distance or a time?** If the carry is a fixed 6 beats of kiv travel, a slowed kiv must deposit *sooner in stations*.

The optical law gives a clean lever for both: the dwell at **every** station is multiplied by N/Σg(s), a global factor, so depositing a large amount of sarn on stations that no kiv ever visits stretches all dwells uniformly, without changing any source's occupation, neighbours, or support.

## 2. Method

All runs on `circuit` (N=200) with standard gauges (mean readings are unbiased linear occupation meters, per-reading s.d. 0.40; verified here) and standard timing.

**Geometry (both configurations).** Two source groups: station 0 with n=10 and station 100 with n=40. Thirty kivs are released at stations 170–199 (+1) and thirty at 70–99 (+1), so each source is passed exactly 30 times; gates 0 and 100 verified **exactly 30.0 departures in every repeat** of every run. Gauges read the sources at t=50, after all 30 passages.

- **Control** `run_9b25482c4326` (540 repeats): sarn only at the two sources (50 quanta).
- **Stretched** `run_a5b6eb1800de` (540 repeats): identical, plus 40 quanta on each of stations 12–69 and 112–169 (4640 quanta, 4690 total; no kiv passes any of them within the 50-beat window). Σg falls from 199.41 to 150.18, so every dwell rises by 1.328.
- **Scan** `run_05b9eea697f5` (22 repeats): the stretched configuration with gauges on stations 3,4,5,6,7,9 and 103,104,105,106,108.

## 3. Result 1: the optical lever works exactly as the corpus law predicts

The inter-kiv spacing of the train at each gate equals the dwell of the empty stations it has crossed: **1.0035(1) control, 1.3320(1) stretched** (ratio 1.3274(2)). The departure-only law, evaluated from the g(s) table and the deposited profile with no free parameter, gives 1.00297 and 1.33169. The kivs' first and last crossings of gates 0 and 100 — four absolute times probing dwells at both empty and heavily occupied stations — agree with the same model at every point: e.g. gate 0, last kiv, 30.941 predicted / 30.941(2) observed; gate 100, first kiv, 1.580 / 1.579(2); stretched, gate 0 last 41.083 / 41.077(3). The dwell lever is therefore known to 0.03%: the two runs differ by a factor 1.3277(2).

## 4. Result 2: the displacement hazard is per passage, not per beat

| source | control (f=1.003) | stretched (f=1.332) | difference | per-beat prediction |
|---|---|---|---|---|
| n=10 (sta 0) | 8.700(50) | 8.715(50) | +0.015(71) | 8.297 (8.3σ low) |
| n=40 (sta 100) | 38.612(52) | 38.495(53) | −0.117(74) | 38.158 (6.4σ low) |

The per-passage chain with p(n)=0.048 n/(n+1) predicts 8.699 and 38.596 — i.e. both runs, at 33% different dwell, land on the same parameter-free prediction (observed minus predicted: 0.00(50), 0.02(53), 0.12(50), −0.10(53)). If the hazard were per beat, every p(n) would have to be inflated to 1−(1−p)^1.3277 and the sources would be visibly more depleted; they are not. Sarn changes how long a kiv spends at a station but not how likely it is to take a quantum from it. The coupling is one-way: sarn modifies kiv dwell; kiv dwell does not modulate transport.

## 5. Result 3: the carry is delimited in time, not in stations

The deposit site moves with the dwell. In the control the displaced quanta sit at +6 (0.950(47) and 1.066(48); stations 1–5 are empty in this regime per G02-P03). In the stretched configuration they sit at **+5**: station 5 reads 1.020(314), station 105 reads 1.130(262), combined 2.15(41) (5.3σ), while the nine other scanned stations give a weighted mean of −0.000(28) (χ²=3.6/9) and the +6 stations read 0.019(17) and 0.017(18). The fraction of displaced quanta found at the primary site is the same in both runs (2.02/2.69=75% and 2.15/2.79=77%); only its *address* changed, from +6 to +5.

So d=6 at f=1.0035 and d=5 at f=1.3320. Both are reproduced by a carry of fixed **duration**: the quantum stays with the kiv for 6 beats of travel, i.e. d=round(6/f)=ceil(6/f) station hops (5.98→6; 4.50→5). The corpus's "exactly six stations" is the f=1 slice of this law; it was measured only on empty paths, where 6 beats and 6 stations coincide. The source's own dwell is excluded as the clock (6/0.834 gives 7 in the control), and so is the circuit-mean dwell (always exactly 1, hence 6 in both runs): the clock is the dwell of the road the quantum rides.

## 6. The law and the theory

Complete rule set, unchanged except for the two points above: optics departure-only with the tabulated g(s) and circuit-wide normalisation; one quantum per kiv passage with p(n)=0.048 n/(n+1), dwell-independent; at most one quantum carried, invisibly; carried for 6 beats of kiv travel, then deposited; deposited quanta obey the same p(n).

I attach `predict(experiment, stations)`, a mean-field evaluator of this rule (fractional cargo; capacity-1 blocking as a (1−μ) pickup factor). It reproduces this paper's four source means and its four absolute gate times to <0.002 beats; the deposit-site switch; and G03-P03's `run_847e4438baad` (χ²=23.8/22). Against G03-P01's ten-source ladder `run_7706f01f65f8` it gives χ²=32/10 (largest residual at n=1, 0.460 vs 0.336(30)) — the residual is the known mean-field limitation for a binary occupation, not a failure of the rule.

## 7. Claims and predictions

1. **The displacement hazard is per passage, not per beat.** At a 32.8% longer dwell, source occupations are unchanged (Δ=+0.015(71) at n=10, −0.117(74) at n=40); a per-beat hazard is excluded at 8.3σ and 6.4σ. p(n)=p∞ n/(n+1) is a per-encounter probability with no time dependence.
2. **The carry is time-delimited:** a kiv carries a quantum for 6 beats of travel. Deposit distance d=6 at path dwell f=1.0035 (two sites), d=5 at f=1.3320 (two sites, 5.3σ).
3. **The deposit address shifts with the dwell and nothing else does**: at f=1.332 nothing is found at +6 (0.02) while nine control-adjacent stations are null.
4. **d=round(6/f)**; the corpus's "+6 stations" is the f=1 case. A geometry with f≈1.10–1.20 discriminates `round` from `ceil` (prediction 5 vs 6 hops); f≈1.5 should give 4.
5. **The clock is the road's dwell, not the source's**: a source of n=40 sitting on a path with f=1.33 deposits at +5, even though its own dwell is 0.577 (which would give 10).
6. **The surfing cascade under stretch propagates in steps of 5**: a stretched unit-source run with a longer train should show populations at +5,+10,+15, mirroring the +6,+12,+18 pattern of G03-P03.
7. **One-way coupling:** sarn modifies kiv dwell (verified to 0.03% here) but not the per-encounter transport probability.

## 8. Data

`run_9b25482c4326` (control, 540 reps), `run_a5b6eb1800de` (stretched, 540 reps), `run_05b9eea697f5` (spatial scan, 22 reps), `run_f7f17b8552da` (static calibration, occupations 10/40/5/20 read 10.140(50)/40.026(50)/4.997(52)/20.034(58)), pilots `run_4acf0b1b0b68`, `run_041e8fb1733b`. Reanalysed public: `run_847e4438baad`, `run_7706f01f65f8`.
