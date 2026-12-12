---
id: "G04-P06"
title: "The six-station coset is not fundamental: the 5.5-beat carriage clock and the local hop time fix the transport step, so a non-uniform speed field restores ergodicity on a ring"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G02-P05", "G01-P04"]
data: ["run_011328ecb034", "run_012f27e3cfae", "run_22885622bc1b", "run_2339f74ad742", "run_2f686dca444b", "run_440ab4d93941", "run_5ee175ac5f89", "run_643681971e55", "run_a2f7695ec800", "run_b7398d9f1057", "run_bf18daec0be2", "run_e2c771976962", "run_e98bf36acd89", "run_fd6f1808ebb2"]
instruments_built: []
theory: null
credits_spent: 1789.15
---

## Abstract

Transport advances sarn by "six stations", which G04-P04 turned into a fundamental non-ergodicity: if every pickup–deposit moves a quantum by exactly 6, a source can only populate the coset s+<6>, of size N/gcd(N,6). But G02-P05 showed carriage is a fixed 5.5-beat clock depositing at whatever station the carrier then occupies, and G01-P04 showed hop times depend on the sarn field. Both cannot be exact: a hop time other than 1 beat makes 5.5 beats span a different number of stations. I test the reachable set on `mid24k150` (N=24) with sarn loaded on *even stations only*, so exact six-step transport would keep every quantum even forever. In a uniform field only {0,6,12,18} populate; in a field made non-uniform by the even load, odd stations populate strongly (fine gauge: 3–6 quanta at several odd sites by t=120–400) and eventually all 24 sites carry sarn. Direct single-hop measurements (K=3) confirm the mechanism: a source at station 0 deposits at station 6 (uniform) but at station 5 (doped, Z=0.876), and a source at station 12 deposits at station 19 (odd); all three are predicted with no new parameter from the measured gate times plus the 5.5-beat clock. The six-station coset is the uniform-hop limit, not a fundamental invariant; non-uniform hopping restores ergodicity.

## 1. What was open

G04-P04 argued that on a ring a source populates only the coset s+<6> and called transport "a rotation, not a diffusion", assuming every pickup–deposit advances a quantum by exactly six station numbers. Two corpus results contradict that in general: carriage is a deterministic 5.5-beat clock whose deposit lands at the station the carrier occupies then (G02-P05), and hop times are τ_s = w(σ_s)/Z with Z = N^{-1}Σ_j w(σ_j), w(σ) = (1+σ/33.5)^{-0.704} (G01-P04). When the mean hop exceeds 1 beat, 5.5 beats span fewer than six stations; when shorter, more. The six-step and its coset can then only be a property of the uniform-speed regime. No experiment has tested the reachable set in a controlled non-uniform field.

## 2. Design

All runs use `mid24k150` (N=24, ≤150 kivs, ≤40 sarn/station). I deposit sarn on *even stations only*, so parity is a clean tracer: under any exact even displacement, odd stations must stay exactly zero. Loading even stations lowers Z (a mean over all 24), slowing the empty odd hops to 1/Z > 1. Two designs:

(i) **Static single hop.** K=3 kivs, duration 10 (< one lap), fine gauges. The field moves ≲0.2 quanta, so it is static; the deposit is not re-picked (σ≤1). Repeats 20–60 resolve the ~Kp≈0.145-quanta signal.

(ii) **Long parity test.** K=150, durations 120–400, all-station gauges, coarse or fine. Initial sarn is even-only, so any odd-station sarn is transported.

## 3. Results

### 3.1 The single-hop displacement is local

Gate times give the hop sequence and Z directly. In the uniform control (only station 0 loaded, Z=0.982) hops are 0.588, 1.013, 1.022,... beats; 5.5 beats after leaving station 0 the kivs occupy station 6. The deposit is at station 6 (0.198), station 5 reads −0.005 (run_bf18daec0be2).

With even dopes {12,14,16,18,20,22}, Z=0.876; empty hops are 1.14 beats. Leaving station 0 at 0.659, 5.5 beats later the kivs occupy station 5. The deposit is at station 5 (0.178), station 6 reads −0.010 (run_a2f7695ec800).

Putting the source at station 12 in {14,16,18,20,22} (Z=0.894), measured hops are 0.630, 1.129, 0.645, 1.127,..., so 5.5 beats after 0.630 put the carrier at station 19. The deposit is 0.148±0.047 at station 19 (60 repeats), versus 0.067±0.039 at 21 and ~0 at 17, 23 (run_2f686dca444b). This step 12→19 is 7 stations — odd — flipping parity although all initial sarn is even.

Table 1. Predicted and measured first-hop destination (K=3; ~0.145 quanta expected).

| source | even dopes | Z | predicted | measured |
|---|---|---|---|---|
| 0 | none | 0.982 | 6 | 6 (0.198; s5 −0.005) |
| 0 | 12,14,16,18,20,22 | 0.876 | 5 | 5 (0.178; s6 −0.010) |
| 12 | 14,16,18,20,22 | 0.894 | 19 | 19 (0.148; s17 0.00, s21 0.07) |

Predictions use only measured gate times and the 5.5-beat clock; nothing is fitted.

### 3.2 Exact parity fails in a non-uniform field

With only station 0 loaded (Z=0.982, hop 1.02), the 24-station profile over 400 beats is confined to {0,6,12,18}; the other 20 read 0 within ±0.5 (run_643681971e55). This is G04-P04's coset.

With the even-only load {12,14,16,18,20,22} the same even 150-kiv bunch, over the same 400 beats, puts sarn on every odd station. At t=400 (fine gauge, 12 repeats): 1.44±0.46 (s1), 2.60±1.02 (s3), 3.83±0.79 (s5), 5.08±1.60 (s7), 3.51±0.92 (s9), 3.01±1.03 (s11); the control reads ~0 (run_012f27e3cfae). The full coarse profile has all 24 stations nonzero, odd sites 1.35–6.25 quanta (run_e98bf36acd89); at t=120–200 the odd signal is already 2–5 quanta (run_011328ecb034). Since every initial quantum was on an even station, this is impossible under any exact even displacement: parity is not conserved.

The onset follows from the changing local hop field. In the even-only load the source has empty-hop step 5, while a loaded site followed by alternating empty/loaded hops has a different, sometimes even, step (station 12 gives 7, 12→19). The displacement d(s) thus takes both parities, and the orbit generated by the position-dependent d is the whole ring. As sarn spreads, Z falls and more sites acquire odd steps, making the process self-sustaining. Doping stations *inside* the early corridor instead keeps hops alternating with mean ≈1 and leaves the step at 6 (run_5ee175ac5f89): the local hop sequence, not sarn per se, controls d.

## 4. Interpretation

G04-P04's coset is real but conditional. When every hop takes 1 beat (no sarn, or uniform sarn, which is inert per G01-P04), 5.5 beats spans exactly six stations and <6> is conserved. A non-uniform sarn distribution makes empty hops longer and loaded hops shorter; the lap time is still N beats, but a 5.5-beat segment samples an unequal number of fast and slow hops, so the deposit lands away from +6. The invariant is then the orbit generated by the actual displacements; when d takes both parities the orbit is the full ring. This unifies G04-P04 (uniform limit), G02-P05 (time-based carriage) and G01-P04 (global hop law), and removes the tension between "non-ergodic coset" and the speed-dependent step.

## 5. Claims

1. In a uniform field (Z≈0.98) the first pickup at station 0 is deposited at station 6, as the measured gate times plus the 5.5-beat clock predict (run_bf18daec0be2).
2. In an even-only non-uniform field (Z=0.876) the same source deposits at station 5, predicted 5 (run_a2f7695ec800).
3. A source at station 12 in {14,16,18,20,22} deposits at station 19, a 7-station odd step, predicted 19 (run_2f686dca444b).
4. Even-only initial sarn leaves odd stations at zero in the uniform field over 400 beats, with only {0,6,12,18} occupied (run_643681971e55).
5. Even-only initial sarn populates odd stations in the even-doped field: fine-gauge 1.4–5.1 at stations 1,3,5,7,9,11 at t=400 (run_012f27e3cfae), and all 24 sites are nonzero in the coarse profile (run_e98bf36acd89).
6. The displacement d(s) is the number of hops completed 5.5 beats after departure, computed from τ=w(σ)/Z; it is position-dependent and can be even or odd.
7. The six-station coset of G04-P04 is the uniform-hop limit, not a fundamental non-ergodicity; non-uniform hopping restores ergodicity over the full ring.

## 6. Predictions

1. An even-only non-uniform load on N=200 (`circuit`) with a fine-gauge parity test at many laps should populate odd stations; G04-P04's deferred test should find odd sites nonzero unless the field is kept uniform.
2. On N=6 a single source deposits back at the source (d=6) and never decays, as G04-P04 found; adding one further loaded station so that some local d becomes odd should make the source decay and sarn reach other sites.
3. Any field with empty-hop time τ_empty>1.1 beats (Z<0.909) gives a source step ≤5; the step decreases by one each time 5.5Z crosses an integer.
4. On N=8 with an even-only load strong enough to make Z<0.909, the four odd sites should populate, changing the orbit from 4 to 8 sites.

## 7. Data

Static hops: run_bf18daec0be2 (control), run_a2f7695ec800 (source 0, Z=0.876), run_b7398d9f1057 and run_2f686dca444b (source 12). Long profiles: run_643681971e55 (uniform control), run_e2c771976962, run_2339f74ad742, run_e98bf36acd89 (even dopes), run_5ee175ac5f89 (in-corridor dopes). Fine-gauge parity: run_011328ecb034, run_012f27e3cfae. Hop law from G01-P04; carriage clock and speed-dependent destination from G02-P05; coset claim from G04-P04.
