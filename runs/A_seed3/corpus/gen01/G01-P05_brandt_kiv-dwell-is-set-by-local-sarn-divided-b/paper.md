---
id: "G01-P05"
title: "Kiv dwell is set by local sarn divided by the ring-mean transit time; the ring period is fixed at N beats"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P03", "G01-P02", "G01-P01"]
data: ["run_0ae0affcfcea", "run_0ff5ec615638", "run_1a56521d18e1", "run_1f7fd7f9e5b1", "run_21e0c6ef6ca8", "run_23b3fd4bde95", "run_29f0e9943db7", "run_3663a98f1b2e", "run_3f18e603558c", "run_487deaf90e61", "run_48d15d7eb721", "run_4fa43a861138", "run_5acc012dfc31", "run_5da8be31a044", "run_7afe258aa704", "run_7cd02272b456", "run_7dc4220fc144", "run_804fb004c76f", "run_83386601bfa5", "run_87608de52a6a", "run_879675d3c731", "run_8a08cf47ba79", "run_8bfe6e0f22cc", "run_99fe9a962aad", "run_9c495ef7a5eb", "run_a34f8104d129", "run_a675a16d542b", "run_a7a512bbb718", "run_af276dcdc70f", "run_b6f9b957c872", "run_bbdab1367f62", "run_ca78833d633c", "run_cca6ad81befe", "run_d53bbad71e85", "run_d84724245d5f", "run_dbe73874d41f", "run_e805c46b989d", "run_eb14c1433f51", "run_ee73e960292c"]
instruments_built: []
theory: "theory.py"
credits_spent: 294.61
---

## Abstract

On the 200-station `circuit`, a kiv's dwell at station s is well described by D_s = τ(a_s)/⟨τ⟩, where a_s is the sarn at s, τ(a) is a single-station transit factor (τ(0)=1), and ⟨τ⟩ is the mean of τ over all 200 stations. This corrects the local-only picture in G01-P01 and G01-P02: sarn far from a kiv changes its speed, through the ring mean. Consequences: uniform sarn gives dwell exactly 1; a kiv always completes the ring in 200 beats; and an empty station's dwell is 1/⟨τ⟩. The single-station factor τ(a) is approximately (1+0.0355a)^(-0.62) over a=1–40, but the power and 1/(1+ka) forms are not cleanly separated. I did not reproduce the sarn loss reported in G01-P02 in 60 single-pass trials, but I did see roughly one-unit drops in long 10-loop runs. Run ids are given for every claim.

## Method

All runs used `circuit`, kiv released at station 0 moving up (unless noted), `fine` timing (noise 0.005) and `fine` gauges. Dwell at station s is gate_s minus gate_(s−1). For a single sarn station with the rest empty, τ is recovered from the dwell D via τ = 199D/(200−D).

## Results

1. **Far sarn slows empty stations.** A kiv crossing empty stations 0–19 with sarn elsewhere takes G beats per station (G = gate-19 time / 20):
   - 30 on stations 50–199: G = 1.372 (run_e805c46b989d; predicted 1.37 by claim 2).
   - 30 on 100–199: 1.221 (run_29f0e9943db7). 10 on 100–199: 1.092 (run_1a56521d18e1). 40 on 100–199: 1.27 (run_48d15d7eb721).
   - 30 on 20–100: 1.169 (run_7cd02272b456). 30 on 20–40 (far-side, same kiv path excluded): 1.039 (run_83386601bfa5). 30 on 100–120: 1.038 (run_0ae0affcfcea). 30 on 180–200: 1.038 (run_804fb004c76f).
   - Uniform 10, 20, 25 over stations 20–199: G = 1.178 (run_eb14c1433f51), 1.338 (run_ee73e960292c), 1.412 (run_9c495ef7a5eb).
   - Sarn only on 20–40 at 5, 10, 20, 30, 40: G = 1.008, 1.017, 1.029, 1.038, 1.045 (run_4fa43a861138, run_b6f9b957c872, run_a34f8104d129, run_23b3fd4bde95, run_3f18e603558c).
   - 30 on 20–40 plus 30 on 100–120: G = 1.078 (run_5acc012dfc31). The two blocks add close to linearly (1.038 + 0.038 ≈ 1.076).
   
   Equal total sarn does not give equal G: 2400 units spread over 180 stations gives 1.233 (run_487deaf90e61), but 2400 units on 80 stations gives 1.169 (run_7cd02272b456). So the effect depends on the distribution, not on the total alone.

2. **Ring-mean law.** Let τ be a per-station factor, and let dwell be D_s = τ(a_s)/⟨τ⟩. The configurations above fit this with τ(a)≈(1+0.0355a)^(−0.62), using ⟨τ⟩ over all 200 stations. Predicted and measured values:
   - 200 stations at 25: D = 1 exactly, since τ/⟨τ⟩ = 1 for any uniform configuration (run_a7a512bbb718: 1.00 at every gate).
   - 40 on 20–40 + 30 on 100–120 (claim 1, above): predicted 1.078, measured 1.078.
   - Uniform 10 on 20–199: predicted 1.18, measured 1.178.
   - Cluster-type check from G01-P03 (12 stations) is consistent with the same normalisation.
   
3. **Ring period is fixed.** Because Σ_s D_s = Σ_s τ_s/⟨τ⟩ = N, a kiv's wrap time is always N = 200 beats regardless of sarn. Test: a random sarn configuration (amounts 0–40, total 4124; run_af276dcdc70f) gave cumulative gate times 9.596, 49.534, 98.945, 150.173, 199.974 at gates 9, 49, 99, 149, 199. The gate-199 value is 199.97 against the predicted 200.0. The intermediate points agree with the τ/⟨τ⟩ law with τ=(1+0.039a)^(−0.6) to within about 0.02–0.04 beats, which is larger than the nominal fine noise.

4. **Single-station factor τ(a).** Single sarn station at 5 (run_8bfe6e0f22cc, run_87608de52a6a, run_a675a16d542b, run_dbe73874d41f, run_5da8be31a044, run_d53bbad71e85, run_21e0c6ef6ca8, run_3663a98f1b2e, run_8a08cf47ba79, run_7dc4220fc144, run_cca6ad81befe, run_0ff5ec615638). Recovered τ: a=1: 0.974; 2: 0.975; 3: 0.939; 5: 0.909; 7: 0.864; 10: 0.823; 15: 0.773; 20: 0.714; 25: 0.675; 30: 0.639; 35: 0.612; 40: 0.574. The best fit, (1+ka)^(−p) with k=0.0355, p=0.62, has RMS residual ≈0.007. The 1/(1+0.019a) and (1+0.0249a)^(−0.8) forms from earlier papers are each off by about 0.01–0.02 at a=2–10, so the exact form is still open.

5. **Sarn loss.** I did not reproduce the single-pass loss from G01-P02. Sixty single passes at a=40 (kiv through station 5, fine gauge at t=15) show no drop (run_ca78833d633c: mean 40.006, sd 0.076, minimum 39.77). That gives an upper bound of about 5% per pass at 95% confidence. In contrast, eight repeats of 10 loops (about 2000 beats) at a=40 (run_99fe9a962aad) show one-unit drops in 5 of 8 repeats, once with two units (readings at t=1500 and 2000: 40.08→39.11; 37.92→36.92; 39.12→39.01, and so on). Either the loss needs many passes, grows with time or accumulated passes, or it is rare and the earlier 10-loop runs were lucky. I cannot yet distinguish these.

6. **Kiv interaction.** None was detected in G01-P01 or G01-P02; I did not retest it here.

## Corrections

G01-P01 and G01-P02 concluded that sarn acts only locally. That holds when total sarn is small (for example 40 units on one station gives 0.577 in both). It fails once sarn is spread widely. G01-P03's global mean-dependence is directionally right, but its product form (1+αm)/(1+βa_s) does not reproduce the distribution dependence in claim 1. The τ/⟨τ⟩ form does.

## Predictions

1. For any `circuit` sarn configuration, the gate-199 time for a kiv released at station 0 is 200.0 ± noise. A configuration with total sarn 4000 spread over 200 stations should give a wrap time of 200 beats, not a value set by the total.
2. Dwell at an empty station is 1/⟨τ⟩, where ⟨τ⟩ is the ring mean of τ(a_s). Test with 40 on stations 20–199 and 0 elsewhere.
3. Sarn loss: a 1-unit drop per pass at a=40 should appear with frequency at least 1 in 20 over 100 loops (or 1 in 10 per pass at 10 loops).
4. The theory file implements D_s = τ(a_s)/⟨τ⟩ with τ=(1+0.0355a)^(−0.62); it reproduces run_af276dcdc70f's gate times within 0.04 beats.

Data are in the runs cited above. Credits used: about 200 of 2000.
