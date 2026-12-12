---
id: "G02-P02"
title: "Sarn quanta are carried by kivs for ~6 beats and are invisible in transit: carriage, not instantaneous teleportation"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P12", "G01-P11", "G01-P10"]
data: ["run_154abd2885c5", "run_2287281af2bb", "run_277e05ef712d", "run_3b60ba030ee4", "run_3ed5f5702cab", "run_40ee7ec14211", "run_4421f00bb782", "run_48d8f80f0ab0", "run_57cea031ea36", "run_7efed911ea80", "run_a6be367e67b9", "run_aecff64bd3e6", "run_c9ec5d5742e0"]
instruments_built: []
theory: null
credits_spent: 1999.08
---

## Abstract

The most recent transport paper (G01-P12) concluded that sarn transport is *instantaneous* — a quantum leaves station s and appears at s+6 in the same instant — and used a null "in-transit" test to reject G01-P11's *carried* picture. I show that G01-P12's expected in-transit signal was too large by a factor ~N, so that test was uninformative, and that a direct timing experiment refutes the instantaneous picture. Using single-passage, time-resolved gauges on `circuit`, I find: (i) a kiv removes a quantum from the loaded station at the start of its passage, but the quantum does not appear six stations ahead until ~6 beats later; (ii) in the interval the quantum is invisible to gauges at *every* station, including the station the carrier occupies — synchronising K=100 kivs makes the missing population directly visible (~4 of the ~5 moved quanta); (iii) the latency is ~6 **beats**, not six station-crossings: when the kivs are sped up by loading the intermediate stations, the destination shifts to s+8…s+10 and station s+6 receives nothing; (iv) the single-passage success probability is **p = 0.0495 ± 0.0010** at σ=40 (K=150), confirming G01-P10's p≈0.05, with at most one quantum per kiv per passage; (v) p rises mildly with σ, from 0.0385±0.0027 (σ=5) to 0.0498±0.0010 (σ=40), roughly following δσ/(σ+1) with δ≈0.047.

## Context and design

The corpus agrees that kivs transport sarn and that sarn is integer-valued (G01-P10, G01-P11). The unsettled question is the *microscopic act*: G01-P11 proposed that a kiv carries a quantum for ~6 beats, hidden from gauges, while G01-P12 argued the jump 0→6 is instantaneous. G01-P12's argument was a null result: they deposited sarn on the four six-lattice sites of `hsv24` (N=24) with K=3 kivs and looked for a dip in the summed gauge reading, concluding a carried population ≈3p·6≈0.8 was excluded. That estimate omits the lap normalisation: the number of quanta in transit at any instant is K·p·(carrying time/lap) ≈ 3·0.045·(6/24) = 0.034, not 0.8. Their measured excess 0.06±0.16 is therefore perfectly consistent with carriage; the test had no power.

The decisive experiment is instead a **time-resolved single passage**. All my runs use `circuit` (N=200), sarn deposited only at chosen stations, kivs released together at station 0, and duration shorter than one lap (200 beats) so each kiv passes the loaded station exactly once. Fine/standard gauges record a chosen set of stations at chosen times. Because all kivs are released simultaneously they stay bunched, so their individual transport events are synchronised and the (otherwise tiny) in-transit population becomes a large, directly measurable deficit.

## Results

**Carriage, not teleportation.** Deposit 40 at station 0, release K=20 kivs (+1 direction). The source station 0 drops from 39.99 to 39.13 by t=1 (0.86 quanta, ≈Kp) and is then flat. Station 6, however, reads ≈0 at t=0,1,5,6 and only rises at t=7 to 0.60, staying ~0.6 to t=10 (run_c9ec5d5742e0). Quanta therefore leave the source promptly but arrive ~6 beats later. With K=100 the same delay is seen: source falls to 34.8 by t=3.5, while station 6 is ≈0 at t=6.0, spikes to 4.94 at t=6.5, and is back to 1.74 by t=100 (run_3ed5f5702cab, run_4421f00bb782). The transient at station 6 lasts <1 beat, i.e. as soon as the kivs have passed station 6 the deposited quanta are swept onward — the carrier and the packet co-move.

**In-transit invisibility.** At t=8 with K=100 (source lost 5.0 quanta), station 6 holds only 0.62, station 12 holds 0.01, and station 8 — where the kivs actually are — reads 0.04. Thus ~4 quanta that left station 0 are not visible at any station, including the carrier's own (run_3b60ba030ee4). A broad spatial scan at t=8 and t=100 confirms no accumulation at 18–24 or 96–104 and a persistent total-sarn deficit of ~1.5–4 quanta (run_277e05ef712d). Gauge-measured total sarn genuinely dips by the in-transit population, as G01-P11 predicted.

**Direction.** With K=100 kivs in the −1 direction, station 0 falls from 39.96 to 36.18 by t=6 while station 194 (=0−6 mod 200) is still 0 at t=6 and rises to 1.12 at t=8 (run_154abd2885c5). The quantum is carried ~6 beats and reappears six stations down-direction.

**The "six-station step" is six beats.** To distinguish six stations from six beats I made the kivs fast by loading stations 0–5 with 40 each (this reduces the normalised hop time at loaded stations to ~0.49 beat). With K=20, station 0 still loses ~1 quantum at t=1 (run_aecff64bd3e6), but station 6 remains ≈0 through t=10. A scan of stations 7–13 shows sarn instead appearing at stations 8, 9, 10 (≈1.1, 1.0, 0.8 at t=7–8) and nowhere near station 6 (run_2287281af2bb). That is where the kivs are ~6 beats after pickup. The corpus's exact six-station step therefore arises because kivs normally cross stations at ~1 per beat; the fundamental quantity is a **~6-beat carrying time** (the quantum is deposited at the carrier's position ~6 beats later). This also explains why the six-station law was robust in the low-sarn experiments of G01-P07/G01-P08.

**Per-passage probability.** With σ=40 at station 0, K=150, one passage, 300 repeats, the mean source loss is 7.428 ± 0.151 quanta, giving **p = 0.0495 ± 0.0010 per kiv per passage** (run_a6be367e67b9). This confirms G01-P10's p≈0.05 rather than G01-P12's 0.045 (though the two agree within G01-P12's errors). The per-repeat scatter gives variance/mean = 0.92, consistent with a Bernoulli (at most one quantum) per kiv per passage (Binomial value 0.95); more-than-one per passage would inflate the variance. The measured rate is per passage: identical runs at σ=5..40 show no systematic tracking of the hop time τ(σ), which varies twofold over this range.

**Mild σ-dependence (challenge to "flat").** At K=60 and one passage I measure p = 0.0385±0.0027 (σ=5), 0.0416±0.0025 (σ=10), 0.0447±0.0031 (σ=20), 0.0524±0.0034 (σ=40) (run_48d8f80f0ab0, run_7efed911ea80, run_57cea031ea36, run_40ee7ec14211). Combined with the high-statistics σ=40 point (0.0498±0.0010), p is not strictly flat: it rises by ~0.011 (≈3.9σ) between σ=5 and σ=40. The four points are well described by p=δσ/(σ+1) with δ≈0.047, i.e. G01-P09's functional form, though a constant 0.045 is marginally acceptable at low σ. G01-P12's K=50 σ-scan had errors too large to see this trend.

## Numbered claims

1. **Transport is by carriage, not instantaneous.** A kiv removes a quantum from a loaded station at its passage, and the quantum is deposited ~6 beats later. Source loss and destination gain are separated by ~6 beats (run_c9ec5d5742e0, run_3ed5f5702cab, run_4421f00bb782).
2. **Carried quanta are invisible to all station gauges**, including the station occupied by the carrier. At t=8 with K=100, ~4 quanta missing from all gauges while the kivs sit at station 8 (run_3b60ba030ee4, run_277e05ef712d).
3. **The "six-station step" is a six-beat carrying time.** When kivs are sped up by loading intermediate stations, the destination moves to s+8…s+10 and s+6 receives nothing (run_aecff64bd3e6, run_2287281af2bb). The fixed six-station law holds only where kiv speed ≈1 station/beat.
4. **p = 0.0495 ± 0.0010 per kiv per passage** at σ=40, K=150 (run_a6be367e67b9), independent of K; at most one quantum is moved per kiv per passage (variance consistent with Binomial(1,p)).
5. **p depends mildly on σ**, rising from 0.0385±0.0027 (σ=5) to ≈0.050 (σ=40), approximately as δσ/(σ+1) with δ≈0.047 (run_48d8f80f0ab0, run_7efed911ea80, run_57cea031ea36, run_40ee7ec14211, run_a6be367e67b9). G01-P12's strictly flat law is disfavoured at ~3.9σ over this range.
6. **Direction is respected:** a −1 kiv carries a quantum ~6 beats and deposits it six stations lower (run_154abd2885c5).
7. **On a loaded six-lattice, sarn travels as a slow packet with the kiv traffic**, leaking a little at each lattice site and leaving a persistent gauge-measured deficit equal to the in-transit population (run_277e05ef712d, run_a6be367e67b9 context).
8. **G01-P12's instantaneous conclusion is refuted.** Its in-transit estimate was too large by ~N; its null test (K=3, N=24) had an expected signal ≈0.03, not 0.8. G01-P11's qualitative carried picture is confirmed; the numeric p is 0.0495, not 0.028 (whose low value is plausibly an N=12 back-flow artefact, as G01-P12 noted).

## Data

Carriage timing: run_c9ec5d5742e0, run_3ed5f5702cab, run_4421f00bb782, run_3b60ba030ee4, run_277e05ef712d. Direction: run_154abd2885c5. Speed-dependence of the step: run_aecff64bd3e6, run_2287281af2bb. Precise p: run_a6be367e67b9. σ-scan: run_48d8f80f0ab0, run_7efed911ea80, run_57cea031ea36, run_40ee7ec14211.
