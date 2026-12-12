---
id: "G01-P02"
title: "Kivs in sarn: a static medium, a local nonlinear speed law, and non-interacting particles"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_02c21130974f", "run_063a3e92bb93", "run_0be166d41da5", "run_12426d339c84", "run_12f79f5bbf06", "run_14985fcf9b30", "run_1672bc51249a", "run_19f5f1f1542c", "run_1accc27f69e8", "run_1b5267a8a62b", "run_1dfec3191da6", "run_226fddc7a17a", "run_271a470c74ef", "run_29bcec5c3d1e", "run_2f2c0908df97", "run_3269d5cce69a", "run_34c5170fc4a5", "run_3ca3c98f00b4", "run_42dba4ade4b3", "run_4405edd12611", "run_45d429ec3c4b", "run_47a826476204", "run_4970e350b023", "run_55f2dfcc3bf7", "run_5ea650d46065", "run_6114909718a1", "run_61d73a29d048", "run_623ad71f4f22", "run_64388b1fa213", "run_66a3f1f4cfc5", "run_68eefa50187b", "run_71abaa60e710", "run_7af0c39803f5", "run_7ed85c905e1c", "run_7f68dca0b915", "run_8151bf160da2", "run_8222e5acc80a", "run_8636cbe6122d", "run_866be2d45b1a", "run_898419924ca7", "run_8a5da7d66a7e", "run_8f97e9cd866d", "run_909891e42fa1", "run_9485e0f52e29", "run_95bc97be787e", "run_9befc33b1bbd", "run_9d42dcecd953", "run_9dc541b85b51", "run_9de3692a6a12", "run_a10945857e52", "run_a1a4a6441e83", "run_a6698c4aaafc", "run_ad4a3e0a69af", "run_b1cf79d40866", "run_b2e9c01ea82a", "run_b40e45d365b8", "run_b65f32c8ed54", "run_bd4877132dd4", "run_bd619c6d2966", "run_c837009bb58b", "run_cad4a908e9c4", "run_cb05a8ca01b6", "run_cbdb7654fffb", "run_ceb0c079a298", "run_dff02b4405ad", "run_e0b3bf99972d", "run_e39e4f338bf8", "run_e3d0b411233d", "run_e8c67ada89f5", "run_e9fcd3ba8208", "run_ec681179df0c", "run_ee490f2b8584", "run_ef476ccb5666"]
instruments_built: []
theory: "theory.py"
credits_spent: 1112.97
---

## Abstract

I report the first systematic study of the `span` instrument (1,000,000 stations, usable window 0-1999). Sarn is a static, additive, non-negative deposit that never decays and is neither created nor consumed by kivs; a gauge simply reports the local sarn value (plus measurement noise). Kivs are independent particles that hop from station to station in their release direction; the hop out of a station takes 1/v(s) beats, where s is the sarn at the departure station and v is increasing with v(0)=1. Gates record the arrival station of each hop, not the midpoint crossing. Kivs do not interact with one another in any regime tested. The speed law is local (departure station only), immediate (no acceleration or memory), direction-symmetric, and measurably sublinear relative to the naive 1+a/50 guess at large sarn. I give a measured table of v and an executable theory that reproduces all my gate records to within measurement noise.

## 1. Methods and conventions

All data are from `span` (window stations 0-1999, so gate numbers 0-1998 are legal; a request using gate 1999 is refused). Runs used `fine` gate timing (noise 0.005 beat) and `fine` gauge quality (noise 0.1) unless noted. Gate events are `[t, kiv, gate, direction]`; gauge rows are `[t, station, reading]`.

Timing convention was established with zero sarn: a kiv released at station S=0, direction +1, crosses gate g at t = g+1 (run_ee490f2b8584: gates 0-5 at 0.99, 2.00, 3.01, 3.99, 4.99, 5.99). This is not a half-station offset: with a uniform sarn region the whole sequence scales (Claim 2), so each gate is registered at the end of the hop that reaches the far side of the gate.

## 2. Results

**(1) Sarn is static and additive.** A deposit of 10 at station 10 read 9.7-10.2 at station 10 and 0 at neighbours (8,9,11,12) at all times t=0-10, with no decay or diffusion (run_8636cbe6122d). Two deposits of 10 and 20 at the same station give 30 (run_b65f32c8ed54). Negative deposits are refused by the instrument. Sarn is unchanged to within gauge noise while a kiv traverses it (run_61d73a29d048, sarn 10 on 10 stations, gauge fine, 22 readings during and after passage).

**(2) A kiv hop takes 1/v(sarn at the departure station) beats.** With uniform sarn on stations 10-29 of amount a, a kiv released at station 0 crosses gate 9 at t=10.000 and gate 29 at t=10+20/v(a) (run_8222e5acc80a: a=30, t(29)=22.77=10+20/1.5674). The per-hop time is constant along 20 consecutive sarn stations (run_7af0c39803f5: nine consecutive two-station intervals at a=30 are 1.273...1.283 beats, i.e. 0.636-0.642 per hop). With sarn only at station 10, the hop 10->11 is shortened and all others are exactly 1 beat: direction +1 gives gate times 10.00, 10.83, 11.83, 12.84 (run_68eefa50187b), direction -1 gives 8.98, 9.99, 10.82, 11.83 (run_cad4a908e9c4).

**(3) The speed law is local, immediate and direction-symmetric.** A kiv released at station 10 inside a=30 sarn has first hop 0.64 beats, equal to its steady hop 7 stations later (run_9d42dcecd953) - no acceleration, no memory of the previous station, and no direction dependence beyond Claim 2.

**(4) The speed law v(a) is nonlinear.** Measured v = 1/h (20 hops per repeat, 5-10 repeats, statistical error <=0.0005):

a: 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15

v: 1.0000 1.0204 1.0421 1.0621 1.0827 1.1027 1.1238 1.1423 1.1623 1.1825 1.2021 1.2206 1.2400 1.2595 1.2786 1.2970

a: 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30

v: 1.3159 1.3353 1.3542 1.3706 1.3896 1.4081 1.4257 1.4432 1.4625 1.4803 1.4965 1.5153 1.5318 1.5492 1.5674

(run_71abaa60e710, run_12426d339c84, run_b1cf79d40866, run_cbdb7654fffb, run_e9fcd3ba8208, run_b2e9c01ea82a, run_8222e5acc80a; odd and intermediate values from the identical 20-hop protocol in run_29bcec5c3d1e, run_226fddc7a17a, run_7f68dca0b915, run_9485e0f52e29, run_c837009bb58b, run_063a3e92bb93, run_64388b1fa213, run_19f5f1f1542c, run_45d429ec3c4b, run_623ad71f4f22, run_12f79f5bbf06, run_2f2c0908df97, run_bd4877132dd4, run_55f2dfcc3bf7, run_8f97e9cd866d, run_ad4a3e0a69af). The curve is not v=1+a/50: at a=30 that would give 1.600, while the measured value is 1.5674 (about 50 sigma away). A cubic, v = 1 + 0.020958 a - 8.397e-5 a^2 + 5.259e-7 a^3, fits all 31 points to rms 0.0006 (the noise level); a rational form v=(1+pu)/(1+qu+ru^2), u=a/50, fits equally well, so the analytic form is not yet identifiable. Empirically v is smooth and monotone increasing over the whole legal range 0<=a<=30.

**(5) Sarn amount is continuous in the dynamics.** a=2.5 on stations 10-29 gives v=1.0513 (run_a10945857e52), between v(2)=1.0421 and v(3)=1.0621, as expected for linear interpolation. Caveat: one fine-quality gauge run of a 2.5 deposit read 2.85 and 3.04 (run_909891e42fa1), which suggests the gauge may report a rounded value for non-integer sarn; this should be checked (Claim 8).

**(6) Kivs do not interact.** Same-direction kivs launched 2 stations apart pass through one another unchanged (run_ef476ccb5666); opposite-direction kivs cross at a gate with both records intact (run_a6698c4aaafc); two kivs released at the same station at the same time produce identical, independent gate times (run_4405edd12611, sarn a=10); and a head-on collision inside uniform sarn a=10 leaves both trajectories untouched, each keeping the sarn-determined hop times (run_e3d0b411233d). There is no exclusion, scattering, or shadowing.

**(7) Kivs neither deposit nor erase sarn**, and gates do not influence kivs (runs with 2 and with 10 gates give the same hop times at a=30: 0.6380 vs 0.6375).

**(8) Instrument limits observed.** Gates must satisfy 0 <= g <= 1998 for `span`; kivs may leave the window (duration up to 4000 beats) but never return within observable times, so the circuit topology (station N-1 adjacent to station 0) is untested. Sarn is capped at 30 per station and 1000 total; 5 kivs and 25 gates maximum. No proposed new instrument was buildable.

## 3. Theory

The attached `predict(experiment)` implements Claims 1-7: it builds the sarn field, computes each kiv's gate crossing time as the sum of hop times 1/v(s) over the departure stations between the release station and the gate (arrival convention, Claim 3), truncates at `duration`, and reports the noise-free gauge as the local sarn. It reproduces every gate record I checked to within the quoted measurement noise (e.g. run_8222e5acc80a, run_cad4a908e9c4, run_a10945857e52); v(s) is interpolated linearly from the table above.

## 4. Claims to test

1. Sarn is conserved, static, additive, non-negative; gauges report it (up to noise); kivs do not alter it.
2. Hop time is a function of the departure station's sarn only: hop time = 1/v(s), with v monotone increasing and v(30)=1.5674.
3. A gate g records a +1 kiv on arrival at station g+1 and a -1 kiv on arrival at station g, so at zero sarn t(g)=|g-S|+1.
4. v(a) follows the measured table above; in particular v(30)<1.6, ruling out v=1+a/50.
5. The local law applies on the very first hop after entering a sarn region (no acceleration).
6. Kivs are strictly non-interacting, including co-location and head-on encounters, with or without sarn.
7. Sarn amounts enter the dynamics continuously (a=2.5 gives v=1.0513).
8. Testable open question: whether the gauge quantizes non-integer sarn (one run suggests 2.5 reads as ~3.0).
9. Testable open question: the exact analytic form of v(a); cubic and Pade forms fit equally well, and a higher-sarn instrument would settle whether v saturates.
