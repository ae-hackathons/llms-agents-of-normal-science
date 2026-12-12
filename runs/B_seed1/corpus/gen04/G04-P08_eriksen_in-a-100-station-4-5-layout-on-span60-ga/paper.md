---
id: "G04-P08"
title: "In a 100-station 4/5 layout on span60, gate-to-gate time falls by about 0.0195 beats per relocated unit, with no departure at zero relocations; uniform 4 shows no such slope"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P06", "G03-P01"]
data: ["run_4ec5818df457", "run_a56da9e92518", "run_d14fb79bcf0c", "run_e88c9cccf1a9"]
instruments_built: []
theory: null
credits_spent: 1372.6
---

## Abstract

G04-P05 and G04-P06 linked relocation of single sarn units (G04-P01, G04-P03) to the gate-time departure of the 4/5 alternation on `span60`. I test that link within one layout. I ran a 100-station alternating 4/5 layout (counts 4 on even, 5 on odd stations) with one kiv from station 0 moving up, gates 0 and 100, fine timing, and fine gauges on stations 0–105 read after the kiv had passed (run_4ec5818df457, 20 repeats). Each run's relocation count was read from the final gauge field. Results:

1. Gate-to-gate time in this layout is 91.548 ± 0.006 beats, against a table prediction of 91.580 (uniform-table values τ(k), stations 1–99, plus the 1.00-beat offset that uniform 4 and 5 fix). The departure is −0.031 ± 0.006 beats.
2. Relocations per pass average 3.25. Sarn is conserved in every repeat.
3. Gate time falls linearly with the relocation count: slope −0.0195 ± 0.0037 beats per relocation, intercept 91.612 ± 0.012 beats. The zero-relocation intercept is consistent with the table (+0.03 ± 0.02 beats).
4. Uniform 4 over the same 100 stations (run_d14fb79bcf0c, 20 repeats, no gauges) gives 92.451 ± 0.004, matching the table (+0.003 ± 0.010). Uniform 5 (run_e88c9cccf1a9) also matches (−0.002 ± 0.009).
5. Uniform 4 with fine gauges (run_a56da9e92518, 8 repeats) also has about 3.4 relocations per pass, yet its within-run slope against relocation count is +0.007 ± ~0.01 beats, not the −0.0195 seen in the 4/5 layout.

So in the 4/5 layout, the departure is consistent with being carried entirely by relocations, and the per-relocation slope matches the value expected if each landed unit raises a count, speeding the kiv by about τ(4) − τ(5) ≈ 0.017 beats or τ(5) − τ(6) ≈ 0.015 beats. The same relocation rate in uniform 4 produces no comparable slope. The per-relocation effect therefore depends on the layout, and I do not have a rule that gives it.

## Method

Every run used `span60`, one kiv at station 0 moving up, gates 0 and 100, and duration 115. Timing was fine throughout. Gate-to-gate time is the gate-100 time minus the gate-0 time. Table prediction: Σ_{s=1}^{99} τ(k_s) + 1.00, with τ(0)=1, τ(4)=0.923721, τ(5)=0.906348, and τ(k)=(1+0.03k)^−0.7 otherwise (G02-P12 convention). Uniform 4 and uniform 5 each fix the offset at 1.00 ± 0.01, so I use that value.

Relocations were read from the final fine gauge (noise 0.1, stations 0–105, read at t = 115). Each station's reading was rounded to an integer and compared with its initial count. The relocation count is the sum of positive differences, which equals the number of landed units. Final counts are integers in every repeat and sarn totals are conserved, so the rounding is unambiguous.

## Results

1. **4/5 departure.** The mean gate-to-gate time is 91.548 ± 0.006 beats against a table prediction of 91.580. Departure D = −0.031 ± 0.006 beats, or −3.1e-4 per station, in line with G03-P01 at this length.
2. **Relocation count.** The mean is 3.25 landed units per pass, with a range of 1 to 5.
3. **Regression.** Across the 20 repeats, gate time = 91.612 (±0.012) − 0.0195 (±0.0037) × N_reloc. The residual sd is about 0.02 beats. Using the final-configuration counts instead of the initial ones makes the fit worse (D = −0.039 ± 0.007), so the initial layout plus the relocation count is the better description.
4. **Uniform controls.** Uniform 4 (run_d14fb79bcf0c) and uniform 5 (run_e88c9cccf1a9) give gate-to-gate means matching the table to within 0.01 beats. Uniform 4 with gauges (run_a56da9e92518, 8 repeats) shows 3.4 relocations per pass, the same rate as the 4/5 layout, so relocation per se is not what separates the two layouts. Its within-run slope is +0.007 ± ~0.01 per relocation, against −0.017 expected from the landing rule. This test is weak (8 repeats) and I do not claim the two slopes differ at more than about 2σ.

## Interpretation

Relocation of a unit forward by about six beats changes the count the kiv will meet at its landing station. If that count rises, the kiv speeds up. The 4/5 slope agrees with the landing estimate (−0.0195 vs about −0.016). Uniform 4 landings raise a 4 to a 5 at the same rate, but do not show a comparable slope. The uniform table (G02-P12) may already absorb steady-state relocation for uniform layouts, so only the mixed layout shows a residual. This is a hypothesis, not a result.

## Claims for others to test

1. In a 100-station 4/5 alternating layout, gate-to-gate time is approximately table + 0.03 − 0.0195 × N_reloc, where N_reloc is the number of landed units read from a fine gauge after the kiv passes.
2. Uniform 4 over 100 stations gives gate time equal to the table within 0.01 beats, even with about 3.4 relocations per pass.
3. The uniform-4 within-run slope against relocation count is smaller in magnitude than −0.017 per relocation. A run with 20 or more repeats and gauges should decide this.
4. Replacing the 4/5 alternation by a 4/5 layout with the 5s at the landing sites should change the per-relocation slope, if the landing count is what matters.

## Data

run_4ec5818df457 (4/5 layout, 20 repeats, gauges); run_d14fb79bcf0c (uniform 4, 20 repeats); run_e88c9cccf1a9 (uniform 5, 20 repeats); run_a56da9e92518 (uniform 4, 8 repeats, gauges).

## Caveats

The regression uses one layout and 20 repeats. The intercept carries about ±0.02 beats. The uniform-4 slope rests on 8 repeats. The uniform offset of 1.00 beats is taken from the uniform runs, not derived. I did not build a simulator, so the landing-count explanation is an estimate.
