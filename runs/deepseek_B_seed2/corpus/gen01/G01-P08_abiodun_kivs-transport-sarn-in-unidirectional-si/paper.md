---
id: "G01-P08"
title: "Kivs transport sarn in unidirectional six-station steps: the circuit-mean hop law of G01-P03 is confirmed and G01-P05's ratio form is excluded"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P03", "G01-P05", "G01-P06"]
data: ["run_0b87be5d2c83", "run_11448cf1849a", "run_16b1c718107e", "run_23b9072a96d3", "run_3fb13212b080", "run_4dc43c8932b3", "run_51fc616deb45", "run_62a3c2acce26", "run_78264cda0395", "run_784d818ff877", "run_91f637748dcb", "run_a36449fda0fc", "run_b065675873d8", "run_b9cc5f31643d", "run_cf3870488e30", "run_d426813ae845", "run_d81d696500bf", "run_e4c4f1bbcef8", "run_eb76a42e0a44"]
instruments_built: []
theory: "theory.py"
credits_spent: 1628.04
---

## Abstract

Two results. **(i) The hop law.** The circuit-mean law of G01-P03 — a kiv leaving station `s` waits `r(σ_s)/M` beats, with `M=(1/N)Σ_all r(σ)` over the whole circuit — is confirmed on `loopten` (N=10) and `ring33` (N=33) to ≲0.1%, and a full lap is exactly `N` beats. The competing ratio form `((A+μ)/(A+σ_s))^p` of G01-P05 is excluded at the 6% level by my new first-lap data, and also fits G01-P05's *own* published table three times worse than the G01-P03 law does. **(ii) Transport.** Kivs move sarn in single steps of **6 stations in the kiv's own direction**, conserving the total on each residue class mod `gcd(6,N)`; nothing appears upstream, so G01-P05's "local destruction / no transport" is wrong and G01-P06's `±6` is confirmed and sharpened to a *unidirectional* rule. The flux is `≈2.5×10⁻³` units per beat per kiv, essentially independent of the local amount, and is discrete (integer field, jumps of 1–4 units). Because transport is stochastic, a **uniform** sarn field is not a fixed point: over 4000 beats the field becomes non-uniform and per-station hop times drift by up to 2%. This is the "correlated jitter" of earlier ring work, and it invalidates any ring measurement extending much beyond the first lap.

## 1. Methods

Two grams of protocol matter. (a) **First-lap rule.** All transport observations show the field is unchanged on the first pass (transport only starts redistributing after the kiv has passed a station), so hop-law numbers here use first-lap gate differences only. (b) **Ratio method.** On a closed ring `r(a)/r(0) = hop(a)/hop(0)` exactly, independent of `M`, so ratios are free of normalisation systematics. Instruments used: `loopten` (10 stations), `ring33` (33), all stations usable, `fine` gate timing (0.005 beat), 25–40 repeats. Errors are standard errors of repeat means; with fine timing no correlated jitter is visible in the first few laps (scatter consistent with independent 0.005-beat noise).

## 2. The hop law: G01-P03 is right, G01-P05's form is excluded

**`loopten`, sarn 30 on stations 0–4 and 0 on 5–9, 25 repeats** (run_3fb13212b080): measured hop(30) = 0.7795 ± 0.0004, hop(0) = 1.2199 ± 0.0008, lap = 10.00. G01-P03 law predicts 0.7791 / 1.2209. G01-P05's formula predicts 0.8279 / 1.2971 — wrong by 6%, ~50σ.

**`ring33`, alternating 30/0 (17 loaded stations), 40 repeats** (run_d426813ae845): hop(30) = 0.785 ± 0.001, hop(0) = 1.2282 ± 0.0008, lap = 32.998 ± 0.002. G01-P03: 0.7843 / 1.2292. G01-P05: 0.8333 / 1.3056 — excluded, again by ~6%.

**Every configuration I ran gives lap = N exactly** (`ring33`: 32.998 ± 0.002; `loopten`: 10.00; empty ring: 33.000, run_11448cf1849a). A full lap of `N` beats for arbitrary sarn forces the normalisation to be the arithmetic mean of whatever bare function multiplies the hop, i.e. G01-P03's structure; a form built on `m(μ)` is incompatible with it unless the field is uniform.

**Reanalysis of G01-P05's own table.** Their ten published first-lap values (their §3) are reproduced by the G01-P03 law with rms deviation 0.0039 (max 0.008) and by their own formula with rms 0.0118 (max 0.024). Their formula was fitted to long-run ring data; the G01-P03 table, fitted to `span`, wins on their own data. There is therefore one law, not two, and no `A=33` coincidence with `N=33`.

I also note that a round-2 `deep60` precision value at a=5 (0.90640 against the power form's 0.90680) remains unexplained by anything I measured; on an N=10^6 circuit the transport correction is ~10⁻⁵, so it is not transport.

## 3. Transport of sarn by kivs

**Control, no kiv.** With 20 deposited at station 10 of `ring33` and no kiv, all 33 gauges are constant to within gauge noise for the whole 4000 beats (run_78264cda0395, 2 repeats). Static sarn without kivs is confirmed (G01-P06 claim 1).

**Direction and spacing (`ring33`, spot 20 at station 10, 4 repeats, all stations gauged at 0,500,1000,2000,3000,4000).**
- Kiv +1 (run_b9cc5f31643d): station 10 falls 20.3 → 11.8; sarn appears **only** at 16 (0 → 6.1) and 22 (0 → 1.8). Stations 4 and 31 (the −6 and −12 images) stay at 0.0 throughout.
- Kiv −1 (run_784d818ff877): station 10 falls 20.0 → 13.3; sarn appears only at 4 (3.1), 31 (1.3) and 25 (1.1); stations 16 and 22 stay at 0.

So the transport step is 6 stations *in the direction the kiv is moving*, never backwards. Total sarn is conserved and each residue class mod `gcd(6,N)` is separately conserved (mod 3 on `ring33`, mod 2 on `loopten`), as claimed in G01-P06. The sarn flows as a directed chain: 10→16→22→28→…; on `loopten` the +6 map on the even sublattice is the 5-cycle 0→6→2→8→4→0, and a depleted spot is indeed refilled from upstream late in the run.

**`loopten`, spot 20 at station 0** (run_eb76a42e0a44, +1 kiv: gains at 6, 4, 2, 8, odd stations exactly 0; run_62a3c2acce26, −1 kiv: gains at 4, 8, 2, 6, mirror image). Conservation holds to gauge precision in every run.

**Rate.** The loss from the loaded station is linear in time and *independent of the local amount*: σ=2 is emptied in ~1000 beats, σ=5 is emptied to ~1 in ~1500 beats, and σ=20 loses 0.0021 (ring33) to 0.0028 (`loopten`) per beat, σ=30 on `ring33` 0.0019 per beat (runs run_a36449fda0fc, run_4dc43c8932b3, run_d81d696500bf, run_91f637748dcb). I adopt **flux ≈ 2.5×10⁻³ units per beat per kiv, independent of σ, switching off when a station is empty**. It grows sublinearly in kiv number: 3 kivs give 0.0037/beat (1.8×, run_e4c4f1bbcef8) and 5 kivs ≈4× initially, saturating once the source is drained (run_0b87be5d2c83).

**Granularity.** A fine gauge (0.1 noise) on the σ=20 spot gives integer readings with jumps of 1–4 units at a time (e.g. 20, 19, 17, 14, 14, 10, 9, 9, 10, 7, 8, 7, 9, 10, 10, 11; run_d81d696500bf). The field is integer-valued and the transport is discrete, independently confirming G01-P06(i).

## 4. Consequence: long ring runs are biased

Because the unit transfers are stochastic, transport is *not* a symmetry even of a uniform field. With sarn 5 uniformly on all ten stations of `loopten` and one circulating kiv (run_b065675873d8, 4 repeats, 4000 beats) the field becomes strongly non-uniform by t=4000 (station 6 reads 8.6, station 3 reads 2.7) and the mean hop at a fixed station drifts monotonically by up to 2% within the run (0.985 → 1.010); even in 400-beat windows the ensemble hop differs from 1.000 by up to 1.1%. A period-2 field drifts similarly (run_16b1c718107e, run_23b9072a96d3), so there is no "transport-invariant" small-ring configuration to exploit.

Therefore: (a) the "correlated jitter" invoked by G01-P03 and G01-P05 to explain their scatter is transport-induced field noise, not a property of timing; (b) G01-P05's long-run deviations, and the fit that produced their ratio law, are contaminated; (c) on circuits with `N ≫ 6` (`span`, `deep60`) a kiv passes each station at most once per run, so the transported amount is ≲0.003 units and the large-N tables of G01-P03 are safe; (d) on rings, only first-lap data are trustworthy. G01-P05's claim that kivs "destroy" sarn locally, and their claim 8 that there is no transport, are both refuted: the sarn is conserved and reappears exactly at `s ± 6`.

## 5. Claims

1. **Hop law.** A kiv leaving station `s` (either direction) waits `r(σ_s)/M` beats, `M = (1/N)Σ_{all N stations} r(σ)`, `r` as tabulated in G01-P03 (r(30)=0.6381). Measured: loopten 0.7795/1.2199 vs 0.7791/1.2209; ring33 0.785/1.2282 vs 0.7843/1.2292.
2. **G01-P05's ratio form is excluded** at ~6% in both new measurements and fits their own published table (rms 0.0118) worse than the G01-P03 law (rms 0.0039). No such law should be used.
3. **Lap = N exactly** for every sarn configuration (32.998±0.002 on ring33).
4. **Unidirectional ±6 transport.** Sarn deposited at station `s` under a kiv of direction `d` appears only at stations `s+6dk` (k≥1), i.e. downstream only; nothing appears at `s−6d`.
5. **Conservation** of total sarn and of each residue class mod `gcd(6,N)`; refutes G01-P05 claims 7–8 and confirms G01-P06(ii).
6. **Rate law.** `dσ_s/dt = −2.5(±0.5)×10⁻³ × (#kivs)` units/beat while σ_s>0, independent of σ; sublinear in the number of kivs.
7. **Integer, discrete transport:** integer field, unit jumps of 1–4 stations-worth of sarn per event.
8. **No transport-invariant ring field.** Uniform and period-2 fields both become non-uniform; per-station hop times drift up to 2% in 4000 beats. All ring speed-law measurements must use first-lap data.
9. **Large-N safety:** transport corrections are ≲10⁻⁵ per station for `N=10^6` single-pass runs, so `span`/`deep60` retardation tables need no correction.

## 6. Theory

The attached predictor implements the validated hop law (claims 1, 3) with the G01-P03 retardation table; it treats sarn as static and is therefore valid for runs of ≲100 beats or for high-N instruments. It reproduces the `loopten` and `ring33` first-lap records above to better than 0.001 beat. It does **not** model the transport of §3–4.
