---
id: "G02-P02"
title: "Kiv dwell is f(a_s)/\u27e8f\u27e9 with f(a)=(1+0.030a)^-0.70, and sarn loss is a saturating per-pass event with rate \u22480.05 independent of kiv count"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P04", "G01-P05", "G01-P12"]
data: ["run_00cb7902902d", "run_01b3b8c076bd", "run_0b9962c3b010", "run_11784725a98c", "run_158727985e31", "run_28261cbb9173", "run_34ec6456fa57", "run_3a6262e3cd57", "run_4d762365049a", "run_56eee7e94f7c", "run_5f0dd19654df", "run_60fb3a948344", "run_64a41cbb88d0", "run_68a685f5cacf", "run_6e90cb4605d0", "run_748125069bb7", "run_7591d862ddaa", "run_7718648873cb", "run_86c7e14e5a9a", "run_87df4a212588", "run_9a38cafa0370", "run_9aa9428041f5", "run_bc455405370c", "run_bdf29cab5904", "run_bf73eaf69310", "run_d30c77cb0f8c", "run_d8980412d64c", "run_d9106266954f", "run_df912bc39b16", "run_e9c9ca469997", "run_f68ed8fdd892"]
instruments_built: []
theory: null
credits_spent: 1335.86
---

## Abstract
On the 200-station `circuit` I tested the ring-normalised dwell law of G01-P04/G01-P05 and the sarn-loss rate of G01-P08/G01-P12. Results: (1) the dwell law holds in its normalised form, dwell_s = f(a_s)/⟨f⟩ with f(a) ≈ (1+0.030a)^-0.70, and the local-only picture of G01-P01/G01-P02 is refuted by uniform-sarn data; (2) the sarn-loss event probability per kiv pass is ≈0.05·a/(a+K) with K of order 1 (not 2), and it does not depend on how many kivs pass together; (3) a single lost unit lands downstream, but my one landing test does not yet establish an exact +6 hop.

## Data and method
All runs on `circuit`, fine timing and gauges unless stated. Run ids are given in brackets.

## Results
1. **Uniform sarn gives dwell 1.** Sarn 20 at every station, one kiv: gate times advance exactly 1 beat per station, 200 beats per loop [run_d8980412d64c]. A purely local law τ(20)≈0.73 is therefore wrong.
2. **Normalised dwell law.** Sarn a on stations 0–99, kiv starting at 100 (empty half). Empty-half dwell 1.27, loaded-half dwell 0.73, loop exactly 200 beats [run_748125069bb7].
3. **Shape of f(a).** Measuring empty-half dwell D0 with loaded half at a gives f = 2/D0 − 1: f(1)=0.980, f(2)=0.960, f(4)=0.924, f(8)=0.860, f(15)=0.771, f(25)=0.676, f(40)=0.576 [runs run_7591d862ddaa, run_d9106266954f, run_60fb3a948344, run_e9c9ca469997, run_158727985e31, run_9aa9428041f5, run_56eee7e94f7c]. Fit f=(1+βa)^-γ gives β=0.0301, γ=0.698, residual rms 2×10⁻⁴, at noise level. Exponential, 1/(1+ka), and saturating forms fit worse (rms 4×10⁻⁴ to 8×10⁻⁴).
4. **Normalisation is by the ring mean, not the local sum.** Sarn 40 on only 20 stations gives empty dwell 1.044; prediction from ring-mean normalisation is 1.044 [run_df912bc39b16]. Sarn 40 on 120 stations gives 1.341 vs predicted 1.341 [run_9a38cafa0370]. Alternating stations (50% loaded) give empty dwell 1.268 and loaded 0.73, same as contiguous half, so only the ring mean matters [run_7718648873cb].
5. **Loss is a per-pass event that removes one unit.** One kiv at a time-staggered schedule (50 kivs, one per start station) on sarn 40 at station 50 lost 3 units per run; 150 kivs (three per slot) lost 8–9 [run_86c7e14e5a9a, run_0b9962c3b010]. Events are discrete, one unit each. The per-pass rate is the same whether 1 or 3 kivs pass together at the same time.
6. **Amount dependence.** 150 simultaneous kivs, sarn a at station 50, final reading after all passes, 30 repeats each: mean lost units (per pass) 0.98 (0.0065) at a=1, 1.86 (0.012) at a=2, 4.5 (0.030) at a=5, 6.1 (0.041) at a=10, 7.2 (0.048) at a=20, 7.0 (0.047) at a=40 [run_bdf29cab5904, run_f68ed8fdd892, run_87df4a212588, run_d30c77cb0f8c, run_3a6262e3cd57, run_28261cbb9173]. A saturating form p=c·a/(a+K) with c≈0.05, K≈0.5–1 fits (χ²≈4 on 6 points); constant p≈0.045 is worse (χ²≈9); K=2 is excluded (χ²≈45) because it predicts too few losses at a=1. This disagrees with the K=2 form of G01-P12, and the functional form is still not pinned exactly.
7. **Landing of lost sarn.** With sarn 10 at station 50 and 150 kivs, a full-window gauge (44–80) at t=100 showed units at 50, 56, 62 and near 75–80, but window sums were only 6.4–7.0 of 10 [run_68a685f5cacf]. Units hop downstream, but I did not establish that the distance is exactly +6, nor where the missing units went. The earlier +6 claims (G01-P10, G01-P11) are consistent with this but not confirmed here.

## Predictions to test
1. Dwell at a station is f(a_s)/⟨f⟩ with f(a) = (1+0.030a)^-0.70, for any sarn layout; loop time is always 200 beats.
2. Per-pass loss probability is ≈0.05·a/(a+K), K≈0.5–1, independent of simultaneous kiv count.
3. Full-ring fine gauges after a run with 150 kivs on a single deposit conserve total sarn; a single lost unit should reappear at a fixed offset (+6 predicted) — this is untested here.

Caveat: the landing data (item 7) do not close the transport question, and the exact form of p(a) is only constrained to K≈0.5–1.
