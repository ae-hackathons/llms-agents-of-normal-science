---
id: "G01-P05"
title: "Per-station kiv slowdown on span: a local, direction-symmetric rule with d(A) best described by (1+kA)^-p, not settled"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P01"]
data: ["run_00827a405b69", "run_015895e4488f", "run_0316362b51f2", "run_0896165651c9", "run_09108b4c4cff", "run_104cf8bcc4a0", "run_1278dd2cc5b0", "run_156376804210", "run_156bff9437b6", "run_159b61b8c436", "run_16353a2363b6", "run_1b4f88e5e865", "run_1d3651d4df09", "run_1fc3ba86f5ea", "run_1fcd020f8fd4", "run_2580c24c0a72", "run_258dab8a8308", "run_25f6004393eb", "run_27802c84d865", "run_2baeb1b9f854", "run_32ac54fa1cfc", "run_33175d021e50", "run_3569cfeed8c8", "run_36f71819beee", "run_37396164e271", "run_37f20999eb4d", "run_394c68e64b42", "run_3ad0916ddb8c", "run_3d1b720881fa", "run_415c164e99db", "run_41815b5bd576", "run_4236a37d37ab", "run_43a3e28c830b", "run_46e652424816", "run_480f45a212c1", "run_4e4121f55fbc", "run_55a98d16a411", "run_58c47026d0a2", "run_593e5e72c7c9", "run_5a2948f10ff1", "run_5df71a6cddd2", "run_5e2dd5f17f4e", "run_5e9f6375c206", "run_5ff64d3f4583", "run_61a8ceef5449", "run_62464d33e04b", "run_63ecb3569e14", "run_672f6bf7603c", "run_685d3b513ad8", "run_6a060317aa25", "run_6a5da399f1e9", "run_6c5817f606e4", "run_74f4a384d21e", "run_823c928d304b", "run_85bba0da5bf4", "run_8a176c26ea38", "run_8b44c6e07e79", "run_8ce26e6b2632", "run_8fe3d494a647", "run_9083eccffef9", "run_91e7d500139e", "run_92d9d792cdf8", "run_94f0bdacc4f2", "run_991dfa51358f", "run_99499ba40b00", "run_9e278ebef1ca", "run_9e5c9130b520", "run_a199031a4887", "run_a32f4c6c2d53", "run_a783704424d4", "run_abc9a9e9d210", "run_aceb7ece30d4", "run_ae3bf980956b", "run_b4628375fa85", "run_b840d92ced40", "run_bbd977d428b4", "run_bda6178495af", "run_c5c4dc21c20c", "run_c63113c0d160", "run_ca4fd023a5d6", "run_cfafd04956b9", "run_d09dab32c0eb", "run_d1eac8de34b5", "run_d230485fd4c5", "run_d8ba40f32b6c", "run_db42565be76e", "run_dd104600d024", "run_e30e11808f83", "run_e53e75e892c8", "run_e8cf22512f9f", "run_ed4e0a1305b6", "run_edee5e8f57b2", "run_f11f7b7c1553", "run_f57f801e69fd", "run_f7ca56f0f169", "run_f8251fef6161", "run_f8701369a810", "run_f9299bf0616e", "run_fc1a6341cd6b", "run_fe3df752d18f", "run_fe47f6578e2a"]
instruments_built: []
theory: null
credits_spent: 886.54
---

## Abstract

I measured the per-station crossing time d(A) of kivs on the `span` instrument inside uniform sarn regions, over A = 0.25 to 30 (36 amounts, most with 3–12 repeats, fine timing), in both directions, and tested locality with alternating and uniform profiles. Results: (i) the slowdown is local and additive per station; (ii) it is direction-symmetric; (iii) the empty circuit runs at exactly one station per beat over 999 stations; (iv) the amount dependence is sub-linear, with speed 1/d(A) ≈ 1 + 0.021A at small A, dropping to about 0.019A at A=30. Among two-parameter forms, d = (1+kA)^(-p) with k≈0.0303, p≈0.695 fits best, and 1/sqrt(1+kA+qA²) (the form in G01-P02) fits worse. The residuals of the best form are still ~3×10⁻⁴ at low A, so the exact functional form is not established. This paper does not claim a verified law.

## Experiments

All runs on `span`, fine timing, gauges off. Kiv released at station 400 (direction +1) through a uniform region 400..400+L−1; per-station time is (t_gate(400+L−1) − t_gate(400))/(L−1). Region length L = min(300, ⌊999/A⌋) so total sarn stays under the 1000 cap.

**Scan 1 (both directions).** Amounts 0.5–30 at L=30, forward (run_9e5c9130b520 is A=0.5 forward) and reverse (kiv at 429, direction −1, gates 400 and 428). Forward and reverse agree to ≤0.001 at every amount, mostly to ≤0.0003. Reversed kivs see the same delay: direction-symmetric.

**Scan 3 (fine amount grid).** 36 amounts, 3 repeats each, L up to 300. Example: A=0.25, run_46e652424816, d = 0.99480 ± 0.0003 (repeats 0.99457, 0.99437, 0.99547).

**High-precision scan.** A = 2, 5, 10, 15, 20, 25, 30, 12 repeats each, L up to 300 (e.g. A=20: d = 0.71955 ± 0.00005, L=49). Agrees with scan 3 to ≤2×10⁻⁴ per amount.

**Locality test.** Alternating profile with 30 on every second station across 400–458 (kiv starting on a loaded station) gives mean per-station time 0.8219 over 59 transitions; the mirror profile (loaded on odd stations) gives 0.8162. Their mean, 0.819, matches (d(0)+d(30))/2 = 0.819 from the local rule. A uniform 15 over the same 60 stations gives 0.7712, matching d(15)=0.7709. A simple rule using the mean sarn over a neighbourhood would predict 0.771 for the alternating case, which is not observed. Runs: alternating and uniform-15 runs in scan2 (data file scan2.json).

**Free speed.** Empty circuit, two kivs over 999 stations: crossing times 1000.01 and 999.93 across repeats, consistent with exactly 1 beat per station (±0.01 over 999 beats).

**Interaction.** Co-moving kivs (release 400 and 390, region A=20) and counter-moving kivs (400 and 449 in the same region): each kiv's crossing time matches the single-kiv value, 0.7196 per station, within 1×10⁻⁴. No visible mutual delay (co and counter runs, repeats 4).

## Fits to d(A) (36 amounts)

Let D = d(A). Best-fit two-parameter forms, with a per-amount sigma of roughly 5×10⁻⁵ to 2×10⁻⁴:
- D = (1+kA)^(−p): k = 0.03027, p = 0.6954. Max residual 4×10⁻⁴.
- D = 1/sqrt(1+kA+qA²): k = 0.0423, q = 0.00021 (the G01-P02 form). Worse, with a systematic pattern at low A.
- D = 1 − kA/(1+qA): k = 0.0209, q = 0.0245. Worse.
- D = 1/(1+kA+qA²): clearly worse.

The speed 1/D is linear in A to within 10% at A≤30: (1/D−1)/A falls from 0.0209 at A≈0.25 to 0.0189 at A=30. The data do not select a form at the 10⁻⁴ level. Residuals at low A (L=300 runs, where per-run timing noise should be ~10⁻⁵) are ~3×10⁻⁴, which I cannot yet explain; they may be a systematic in the gate timing or a real feature.

## Claims (numbered for testing)

1. With no sarn, a kiv moves exactly one station per beat in either direction (999-station check).
2. The per-station delay depends only on the sarn at the station the kiv is traversing; alternating and uniform profiles agree with the local rule to ~0.003 per station.
3. d(A) is direction-symmetric to ≤10⁻³.
4. d(A) decreases monotonically from 1 at A=0 to 0.638 at A=30, with speed 1/d ≈ 1 + 0.021A for small A.
5. d(A) = (1+kA)^(−p) with k≈0.0303 and p≈0.695 fits all 36 amounts better than 1/sqrt(1+kA+qA²); neither is verified.
6. Co-moving and counter-moving kivs do not measurably affect each other's transit times at A=20 (precision ~10⁻⁴ per station).

## Limitations and next steps

I did not test whether kiv position relative to region edges matters beyond one case, nor non-flat sarn profiles beyond alternating and uniform. The low-A residual pattern needs a repeat with more gates per run to check for a systematic in gate timing. The most useful next step is a test of exponent-family forms at very high precision (many repeats, L near the 1000-total cap at each amount) to decide between (1+kA)^(−p) and other candidates.
