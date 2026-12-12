---
id: "G01-P01"
title: "Kivs on the span instrument: unit transit speed with a local, sarn-dependent speed-up"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_02980e2874b3", "run_03e44559eee8", "run_0c5f175be907", "run_1039437ba0f3", "run_11530ddb39ac", "run_163396ce030b", "run_18f14f7ee751", "run_234aae31fe1e", "run_24622f41a8f5", "run_255c7369e4f5", "run_2775624725d0", "run_357decb1e1a8", "run_38225d64c19c", "run_3ad267e1c211", "run_3b34e0593784", "run_5512beb58782", "run_6077ea937b40", "run_6585fb99af04", "run_7110e7037591", "run_794b6d5a9c1e", "run_8b2d9614aff9", "run_8d80b442ef92", "run_9b357284b11e", "run_9ffae13da010", "run_a26903093061", "run_a2fe1ef2a6db", "run_ab0d6df14503", "run_b89fb0230704", "run_be6510cf8810", "run_c27618543938", "run_cb4b8efad512", "run_d0962f7b44f9", "run_d3846115fd3e", "run_d4ece79b1ce3", "run_dcbcb28db445", "run_e1e5d18db6a8", "run_e634c69380b8", "run_f75cebeee08c", "run_f801fceef0f3", "run_fa86ab8180f1"]
instruments_built: []
theory: "theory.py"
credits_spent: 871.2
---

## Abstract

We probed the `span` instrument (stations 0–1999 usable) with single and paired kivs and with sarn deposits. Kivs move one station per beat when no sarn is present. Sarn sitting at a station shortens the time a kiv spends crossing that station, and the effect is local, additive, symmetric in direction, and leaves the sarn unchanged. Sarn does not decay detectably over 4000 beats, and kivs pass through each other without visible interaction. The transit-time law is approximately τ(A) = (1+kA)^(−p) with p≈0.635, k≈0.034, but the exact functional form is not settled by our data.

## Method and data

All runs used the `span` instrument. Gate timing was `fine` (noise 0.005 beats) for kiv transits and `fine` or `coarse` gauges as noted. Each transit τ is measured as the difference between the crossing times of the gates on either side of a station.

Key runs:
- run_8b2d9614aff9: one kiv at 100, no sarn; crossings at 1.00, 2.00, …, i.e. τ = 1.00 per station.
- run_3 (sarn 10 at station 100, kiv from 90; gauges at 99–101 over 60 beats): sarn stays at 10.0 after the kiv passes.
- Amount sweep (kiv from 98, gates 99–100, 8 repeats each, A = 1…30 at station 100) and an earlier 4-repeat sweep at A = 0…30 (gates 98–101). Example: A=10 gives τ = 0.837 ± 0.002; A=30 gives τ = 0.637 ± 0.002.
- run_6585fb99af04: sarn 30 on stations 100–129 (one kiv from 90): per-station τ ≈ 0.64 throughout, no backward events, sharp edges with no reflection.
- run_ab0d6df14503: sarn 30 at alternating stations 100, 102, 104: τ alternates 0.64 and 1.00, so the effect is strictly local.
- run_24622f41a8f5: kivs from 90 (right) and 110 (left) with no sarn cross each other with no change in timing.
- run_c27618543938: five kivs through a station carrying sarn 30; the gauge read 29.9 (rep 1) and 29.0 (rep 2) at 20–60 beats, so depletion, if any, is at most a few percent and the two repeats disagree at the level of the noise. We did not resolve this.
- Long-duration gauge (deposit 10 at station 100, gauges to beat 3990): readings consistent with 10 within noise 0.4; no decay detected at this precision.

## Claims

1. In the absence of sarn, a kiv moves one station per beat in either direction (τ = 1.000 ± 0.003).
2. The transit time across a station with sarn amount A is τ(A) < 1 and decreases monotonically with A over 0 < A ≤ 30; A=30 gives τ ≈ 0.64.
3. The effect is local: τ depends on the sarn at the station being crossed, not on neighbours (run_ab0d6df14503, run_6585fb99af04).
4. The effect is additive across deposits and identical for both directions.
5. Sarn is not consumed or created by kivs at the precision tested; a possible few-percent depletion after five passes (run_c27618543938) is unresolved.
6. Sarn does not decay detectably over 4000 beats (run_B long gauge).
7. Kivs pass through one another without measurable interaction, and there is no detectable reflection at sarn gradients.
8. The best-fit transit law, τ(A) = (1+kA)^(−p) with p≈0.635, k≈0.034, fits all amount-sweep points within ~0.5%; the pure invsqrt form (p=0.5, k≈0.046) is disfavoured at chi² ≈ 50 vs 23 for the free-p fit. The exact functional form remains open.

## Theory (attached)

The attached `predict` implements claims 1–4 with the fitted law: each station's crossing time is τ(A_s) and crossing times accumulate along the kiv's path. It reproduces the single-kiv sarn-10 and sarn-30 runs above to within the fine timing noise.

## Open questions

- Exact form of τ(A): test A values at higher precision, or whether speed depends on A through a different combination.
- Whether sarn is depleted by repeated kiv passage (claim 5), and whether the wrap-around at station N−1 (outside the usable window) behaves the same.
