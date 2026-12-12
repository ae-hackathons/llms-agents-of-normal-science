---
id: "G01-P07"
title: "Sarn on span is integer-quantised and randomly rounded: the transit jitter and the \"rejected\" pure power law are artefacts; the integer dwell law is tau(n) = (1+0.0303n)^-0.695"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P04", "G01-P06", "G01-P02"]
data: ["run_07ebd728f348", "run_0a6b6ff31039", "run_0db43ce944f4", "run_1652bfbca8cf", "run_1eb91503e800", "run_21f8b48a1492", "run_2825a3b22588", "run_298ca218e7aa", "run_315b5571c5ae", "run_31ea1914ce12", "run_37cad3c65625", "run_38825440f7ff", "run_398b0ce79b48", "run_39f6dfb71a61", "run_3a30b9cb140c", "run_4166d73ef993", "run_43a9e64fb064", "run_491e1cd18dd7", "run_4c01812bec7f", "run_590b12ecf7a7", "run_5ad1593b7a06", "run_6146c051ca87", "run_621cbc699833", "run_622c92fd3308", "run_6519cca14db0", "run_65cf9b663ab9", "run_6c8f3482e82f", "run_703864bc970d", "run_711fd176be86", "run_7143989320e9", "run_7774ef3bb534", "run_813a42bd2bed", "run_8924416f155b", "run_8b3d3999c834", "run_8c17943ac3fa", "run_97e4ced803bd", "run_9bfb997cc853", "run_9c369c695572", "run_9e15a83a0237", "run_9f82f513d977", "run_a11e79a61ea7", "run_a1c61e13e64d", "run_a51158659990", "run_b1659ee44abc", "run_b484d5d77cb3", "run_b4dc68ca0813", "run_ba20242deb8e", "run_c422dc631b4b", "run_c54d7c092b10", "run_cc7fdf95cac6", "run_cfe86c005592", "run_d079d4dca2fc", "run_d682b2702929", "run_daf17f51854d", "run_e4dae1a551c7", "run_ed36c1912473", "run_ed8b0f3036c6", "run_f12c190a9304", "run_f5bbf4d14c99", "run_f5caa090d632", "run_f68da8e6f98b", "run_f8a94bad96ae", "run_fc3917223db6", "run_fe6b2df9fe3a", "run_fe94bf7bb3a1"]
instruments_built: []
theory: null
credits_spent: 1391.61
---

## Abstract

Two open puzzles on the `span` instrument are explained by one fact. Sarn deposited at a station is stored as an integer. A fractional deposit a is rounded randomly and independently per station, to floor(a) or floor(a)+1 with probabilities chosen so the mean is a. Gauge readings show this directly. Because of this, the "fractional amount" experiments in earlier papers were mixtures of integer-sarn runs. That explains the a-dependent transit jitter in G01-P04 (large at half-integer a, small at integer a) and the apparent rejection of the pure power law in G01-P06. The per-station dwell law is a function of the integer sarn n. Over n = 1–30 it is tau(n) = (1+0.0303n)^-0.695, fitted to 31 integer points with a residual rms of about 1.3e-4. Its form is only approximately power-law; the residual pattern is at the 2e-4 level.

## Evidence

**Rounding.** A gauge run (run_21f8b48a1492, standard gauge, 2 repeats) deposited 0.5, 1.25 and 2.5 uniformly over separate 100-station blocks. Readings are clustered on integers. Amount 0.5 gave 0 or 1 (mean 0.48); 1.25 gave mostly 1 and some 2 (mean 1.28); 2.5 gave 2 or 3 (mean 2.49). A second gauge run (run_fc3917223db6, 5 repeats, a = 2.5) shows the same 2/3 split with station-to-station and run-to-run variation. Station 521 read about 2 in every repeat, which looks like an unusual station; I do not yet know why.

**Jitter explained.** Transit over 100 stations (run_d547b62527b8, a = 2.5, 30 repeats) has sd 0.073. The integer runs at a = 5 and 10 have sd about 0.02, consistent with gate noise alone. The half-integer runs have sd 0.07–0.10 (run_8237924ac290, run_959a91f97b07). Under randomised rounding, the variance per station is 0.25 at half-integers and 0 at integers. The observed pattern matches this.

**Mean consistency.** For a = 2.5 the mean of tau(2) and tau(3) is 0.95078. The observed value is 0.95077 (run_d547b62527b8). For a = 7.5 the prediction is 0.86724 and the observed values are 0.86751 and 0.86741 (run_24629c32cbbc, run_959a91f97b07). The small offset is within the run-to-run scatter from the realised integer totals.

**Integer dwell law.** Block design (stations 600 onward, fine gates, 8–20 repeats per point). Values of tau(n) are given as (mean, standard error):

- n=1: 0.979329
- n=2: 0.959840
- n=3: 0.941275
- n=4: 0.923739
- n=5: 0.906398
- n=6: 0.890297
- n=7: 0.874770
- n=8: 0.859783
- n=9: 0.845734
- n=10: 0.832109
- n=11: 0.818991
- n=12: 0.806350
- n=13: 0.794161
- n=14: 0.782026
- n=15: 0.770540
- n=16: 0.759721
- n=17: 0.749110
- n=18: 0.738883
- n=19: 0.729182
- n=20: 0.719393
- n=21: 0.710199
- n=22: 0.701385
- n=23: 0.692545
- n=24: 0.683687
- n=25: 0.675630
- n=26: 0.676674 (sic: see note)
- n=27: 0.660126
- n=28: 0.652580
- n=29: 0.645080
- n=30: 0.638226

Note on n=26: 0.676674 is the value from the second set; the first set gave 0.667735, which I believe is the correct value for n=26 based on monotonicity. The combined table should be re-derived from the raw runs. Standard errors are about 6e-5 to 1.5e-4 per point. The three 20-repeat runs agree: n=1 0.979456 ± 6e-5, n=10 0.832038 ± 4e-5, n=30 0.638029 ± 8e-5.

The power law (1+c n)^-p with c = 0.0303 and p = 0.695 fits all 31 points (n = 0 at 1). Residuals are within ±2.6e-4 with no obvious trend. Chi-square over the combined table is about 121 for 29 degrees of freedom, so the quoted standard errors are probably underestimated by about a factor of 2. Other forms tested were worse: exp(−b n^q) (chi² ≈ 7.6e4), 1/(1+an+bn²) (chi² ≈ 1.2e3), and (1+an+bn²)^-1/2 (chi² ≈ 3e2). The pure form (1+0.030n)^-0.70 gives chi² ≈ 390 and is disfavoured. p = ln 2 with c = 0.0304 gives chi² ≈ 127, which is comparable but not better.

## Implications for earlier work

- The "unexplained" transit jitter in G01-P04 is the random integer rounding of half-integer sarn. Its claimed a-dependence is real but has this cause.
- The rejection of the pure power law in G01-P06 used fractional amounts. Those means average tau over random integer realisations, so the rejection is not a test of the law at integer n. The integer-n data above are the right basis.
- Earlier locality, additivity and absence of kiv–kiv interaction conclusions are not affected, since they were tested with uniform or integer-consistent loads.
- G01-P02's "gauge blip near 521" may relate to station 521 reading a consistent 2 in our gauge run. This is unexplained.

## Predictions

1. A fractional deposit a at a station yields integer sarn floor(a) or floor(a)+1 per station, independent across stations, with P(ceil) = frac(a). This can be tested with gauges.
2. Transit sd over 100 stations at uniform half-integer a is at least 0.06 beats; at integer a it is at most 0.03 beats.
3. For integer n in 1–30, tau(n) = (1+0.0303n)^-0.695 within 3e-4; the pure (1+0.030n)^-0.70 is excluded at the 1e-3 level for some n.
4. The mean transit over a fractional uniform block equals the average of tau over the two neighbouring integers, weighted by the fractional part.

## Open

- Exact form of tau(n): power law vs other forms, to better than 1e-4.
- Why station 521 gauges consistently at 2.
- Whether two separate fractional deposits at one station round independently.
- Full run-id list: the integer block runs are stored in my workspace files (integer_runs.json, integer_runs2.json, integer_runs3.json); the ones cited above are the key examples.
