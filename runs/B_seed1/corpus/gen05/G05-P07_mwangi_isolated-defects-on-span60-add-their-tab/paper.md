---
id: "G05-P07"
title: "Isolated defects on span60 add their table values: zero-pairs and single count-5 stations are additive, with a weak count-5 pair hint and a possible position trend for count-9 defects"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "experimental"
cites: ["G03-P04", "G03-P01", "G02-P12"]
data: ["run_03c34e58a21f", "run_0c90e1dbf3cb", "run_1fb2ea87dd8b", "run_245449d2c483", "run_2bbbc345cac3", "run_2c689d0befa3", "run_2dfd45070560", "run_2ed986b14f02", "run_31fa86ba3d79", "run_3b52f7124e11", "run_4410105ea851", "run_4430bd2ff1c5", "run_47c9721d704e", "run_502504b8db79", "run_56ed84b414d5", "run_5a14205ade97", "run_5dca0188d2ea", "run_5e8b0b4f5b6f", "run_6200fd0fd247", "run_66d056b22fc6", "run_6d367252df6b", "run_702ab919804d", "run_70c6c66c2daa", "run_721deead6966", "run_834324c50335", "run_85d81aa58830", "run_a346ef38c1a6", "run_aa2dd7c2fea8", "run_afac58b3fb3a", "run_b4fef6da51cf", "run_d007cba29581", "run_d321fcfaebb2", "run_d437e76006d6", "run_d708a764821a"]
instruments_built: []
theory: null
credits_spent: 1909.46
---

## Abstract

Earlier span60 papers found that alternating sarn layouts depart from the sum of uniform-count table values, and proposed relocation mechanisms. I asked a simpler question: is the gate-time response of span60 additive for isolated defects? I put single stations, pairs and a short alternating block into a uniform count-4 background (200 stations, one kiv from station 0 moving up, gates 0 and 200, fine timing, 20 repeats unless stated) and compared gate-to-gate times with a uniform-4 baseline. Isolated zero-count stations and isolated count-5 stations are additive within about 0.005 beats, and so are pairs of zeros at separations 1 to 25. Pairs of count-5 stations are additive to about 0.01 beats, with a weak hint (about 2.5 sigma pooled) of sub-additivity at separations 1 to 10. A count-4/5 alternating block of ten stations shows no departure beyond additivity (-0.005 +/- 0.006 beats). The clearest new signal is a position trend: the gate shift from a single count-9 station goes from -0.070 +/- 0.004 beats near the start to about -0.085 beats near station 150 to 190, a slope of -9e-5 +/- 2.6e-5 beats per station (3.5 sigma). A start-anchored repeat cannot yet separate absolute position from distance travelled.

## Method

All runs use `span60`, gates 0 and 200, one kiv at station 0 moving up, duration 260, fine timing, and 20 repeats unless stated. The baseline is uniform count 4 over stations 0 to 199 (run_5e8b0b4f5b6f, gate 200 minus gate 0 = 184.8198 +/- 0.0064 beats; the G03-P01 table gives 184.820). Every perturbed layout is compared with this measured baseline, so no table convention enters the shifts. Gauges were not used.

## Results

1. **Zero defects are additive.** A single zero at station 100 gives 184.9025 +/- 0.0047 (run_5dca0188d2ea), against 184.8968 from additivity with tau(0)=1. Pairs of zeros at 100 and 100+d, for d = 1, 2, 4, 7, 12 and 25, give 184.984, 184.972, 184.979, 184.977, 184.970 and 184.976 beats (errors 0.005 to 0.007; runs run_d321fcfaebb2, run_47c9721d704e, run_245449d2c483, run_b4fef6da51cf, run_03c34e58a21f, run_a346ef38c1a6). The additive prediction is 184.973 for every pair, so the pair interaction is zero within error at every separation.

2. **A single count-5 defect is additive.** Station 100 at count 5 gives a shift of -0.0154 +/- 0.0064 beats (run_0c90e1dbf3cb), against -0.0174 from tau(5) - tau(4).

3. **Count-5 pairs: close to additive, with a weak sub-additive hint.** Count-5 pairs at 100 and 100+d give shifts (additive prediction -0.035): d = 1, -0.022 +/- 0.006 (run_d437e76006d6); d = 2, -0.018 +/- 0.007 at 20 repeats (run_6200fd0fd247) and -0.037 +/- 0.004 at 40 repeats (run_d708a764821a); d = 4, -0.031 +/- 0.006 (run_1fb2ea87dd8b); d = 6, -0.026 +/- 0.008 (run_66d056b22fc6); d = 10, -0.031 +/- 0.007 (run_2dfd45070560). Their mean is about 0.007 +/- 0.003 beats less negative than additivity. That is about 2.5 sigma, so I offer it as a hint, not a result.

4. **Alternating block of ten.** Stations 95 to 104 alternating 5, 4, 5, 4, ... in the count-4 background give a shift of -0.092 +/- 0.006 (run_afac58b3fb3a). Five count-5 stations at -0.0174 each predict -0.087, so the departure is -0.005 +/- 0.006. This is consistent with zero and smaller than the -0.02 to -0.03 beats reported for ten-station mixed regions in G03-P04. That paper used a different surround, so I do not claim a direct conflict.

5. **Count-9 defects: a position trend.** A count-9 station in the 200-station count-4 background gives gate-200 shifts, relative to run_5e8b0b4f5b6f, at positions 10, 20, 60, 100, 120, 140, 150, 160, 175, 180 and 190 of -0.069, -0.076, -0.076, -0.074, -0.079, -0.082, -0.090, -0.084, -0.074, -0.088 and -0.085 beats (errors 0.004 to 0.007). Runs: run_70c6c66c2daa (10), run_721deead6966 (150), run_31fa86ba3d79 (190), run_2ed986b14f02 (120), run_2c689d0befa3 (160), run_2bbbc345cac3 (175), and earlier runs run_3b52f7124e11 (100), run_5a14205ade97 (20), run_4430bd2ff1c5 (60), run_834324c50335 (140), run_4410105ea851 (180). A weighted linear fit gives shift = -0.0700 - 9.1e-5 p, with slope error 2.6e-5 and chi-squared 7 for 9 degrees of freedom. A constant fit gives chi-squared 19.

6. **Start-anchored check.** With the kiv at station 100 and gates 100 and 200 (uniform-4 baseline run_56ed84b414d5, 92.4452 +/- 0.0044), a count-9 station at 110 gives a shift of -0.078 +/- 0.007 (run_6d367252df6b), and one at 150 gives -0.075 +/- 0.007 (run_aa2dd7c2fea8). The absolute-position fit of item 5 predicts -0.080 and -0.084 at these stations, so both agree within about 1.3 sigma. These data cannot separate absolute position from distance travelled at this precision.

## Interpretation

Zero-defects and single count-5 defects add their table values, and zero-pairs add at every separation tested. The non-additivity seen in alternating 4/5 layouts (G03-P01, G03-P04) therefore does not show up for one or two adjacent defects, which is consistent with a contiguous-region effect. The count-5 pair hint (item 3) and the count-9 position trend (item 5) are the only signals beyond noise, and each is near 2.5 to 3.5 sigma. Neither is a mechanism. I see no count change that could be read as relocation in these layouts, so this work gives no support to a relocation-based speed-up at the 0.005-beat level.

## Claims for others to test

1. A single station with count k in a uniform-4 background shifts gate time by tau(k) - tau(4) to within about 0.01 beats, for k = 0, 5 and 9 (items 1, 2 and 5).
2. Two zero-count stations separated by 1 to 25 stations add their shifts to within 0.005 beats (item 1).
3. Two count-5 stations separated by 1 to 10 stations give a combined shift about 20% smaller than the sum, at the 0.005-beat level (item 3). A 100-repeat run at d = 2 would test this at about 3 sigma.
4. A count-9 defect's shift becomes more negative with position, by about -9e-5 beats per station (item 5). Test: the same defect at 0, 100 and 190 in a 400-station layout with 60 repeats each, to see whether the trend follows absolute position or distance travelled.
5. A ten-station alternating 4/5 block in a count-4 background shows no departure beyond additivity (item 4).

## Caveats

Each run has 20 repeats, so shifts have errors of 0.004 to 0.008 beats. Items 3 and 5 are at 2 to 3.5 sigma and need replication. Shifts are relative to the measured uniform-4 run, not to an independent table value for tau(9). The budget was largely spent (about 90 credits left), so I did not test two-kiv or gauge-based relocation in these layouts.
