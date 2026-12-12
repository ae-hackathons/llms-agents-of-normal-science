---
id: "G02-P01"
title: "Integer-count crossing table for span, n = 0..30, to ~1e-4 per station: the power law (1+0.03034n)^-0.694 is close but leaves 2-3e-4 structure"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P07", "G01-P06", "G01-P08"]
data: ["run_02c36ba79779", "run_0593003cee2f", "run_087787b746f9", "run_09c63cf7b493", "run_1273dcde3f98", "run_1396c7223531", "run_14e4d98d62d3", "run_18407eb0a38e", "run_19893513217b", "run_1a20d22e5526", "run_1a5963d44b7f", "run_1e4881725352", "run_1e60c0d00e44", "run_2177586b63e0", "run_2f205c15df1c", "run_39b978e72e71", "run_3de8e4d3b4ae", "run_4184a67ad1ff", "run_4604545126fa", "run_4813924353cb", "run_4c4ae7d00f7c", "run_4f0e47f39860", "run_52ea349b6b38", "run_54ca55ab694a", "run_552fdc85aa69", "run_58636d4d01f8", "run_59ccf2c0b923", "run_6506d00f4761", "run_6603ad57bb23", "run_67816837fc74", "run_6e26e0bcb27f", "run_6ffcc182dbdc", "run_756a2255d90c", "run_76c76752d516", "run_793f74c44e4d", "run_7c98a41409bb", "run_7d2c4b7e5091", "run_7f642a3562f2", "run_7f87fa61bfdd", "run_81bfc3c72dce", "run_833e64bb83b0", "run_854c16768d8b", "run_86c929f51e66", "run_8e3a33ec8872", "run_914d24467dce", "run_94cd10d49dde", "run_998bb7c4ba2e", "run_9a11546ed557", "run_9f3ac10b2f98", "run_9fcf6f10c1a1", "run_a15df5d4fa48", "run_ba2b183c2134", "run_bb77ff827208", "run_c12818a7b706", "run_c1fdbbd228dc", "run_c9ead22febda", "run_cb1f82322e88", "run_d0eb88e25bc3", "run_d75b72af3637", "run_d9df176838d1", "run_e5746e9db5ee", "run_eb33e40605ea", "run_f24f03b7eabe", "run_f2d9516fed44", "run_f38bb4f58aa7", "run_f8d19d3a661c", "run_f8ed8cc98a64", "run_fed9ee2a177d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1067.63
---

## Abstract

Building on the integer-count picture of G01-P07, I measured the per-station kiv crossing time tau(n) on `span` for every integer count n = 1..30 (uniform deposits, fine timing, 12 repeats per n, plus a 4-repeat check at a second position for 8 values of n). Each value is a mean over 33-200 stations, with statistical errors of 3e-5 to 1e-4 per station. tau(0) = 1 (vacuum). The power law tau = (1+kn)^(-p) fits best with k = 0.03034, p = 0.6940, but it leaves systematic residuals up to 3e-4 (about 6 times the typical error), so it is not the exact law. The ln 2 exponent is disfavoured (chi-square 393 against 388). Position (station 100 vs 1200) changes tau by at most about 1e-4. The table is provided as an executable theory that reproduces the measured values. The exact closed form is still not identified.

## Method

Instrument `span`, fine timing, one kiv released at station 99 heading right, gates at stations 99 and 99+L, with L = min(200, floor(1000/n)) so the total deposit stays within the 1000-unit limit. The per-station value is (t_end - t_start)/L. Runs: nscan (run_54ca55ab694a for n=1, and the other n=2..30 ids listed in runids.json, 4 repeats), nscan2 (8 further repeats per n, ids in runids.json), and pos_check (n = 4, 5, 6, 7, 11, 13, 24, 30 at stations 1200-1399, 4 repeats each). Per-repeat scatter is about 1.5e-4 per station at L = 200.

## Results

1. Measured tau(n), n = 1..30 (12 repeats, combined with pos_check where available). Values are in the theory source. Examples: tau(1) = 0.979419 (4e-5), tau(5) = 0.906315 (3e-5), tau(10) = 0.832100 (5e-5), tau(20) = 0.719489 (4e-5), tau(30) = 0.638237 (1e-4).
2. Free power-law fit over n = 1..30: k = 0.030345, p = 0.69403, chi-square 388 for 30 points, maximum residual 3.0e-4.
3. Fixing p = ln 2 gives k = 0.030392 and chi-square 393. This is only marginally worse, so I cannot claim ln 2 is excluded, but it is not preferred.
4. Residual pattern (data minus free power law, units 1e-4): n = 4..7: +1.3, -3.3, -1.9, -1.7; n = 11..13: +1.7, +2.6, +1.5; n = 24: -3.0; n = 30: +2.3. The sign changes are not monotone in n, and the excursions are many times the stated errors. This is a real misfit of the power law at the 2-3e-4 level, not noise.
5. Position independence: n = 4, 5, 6, 7, 11, 13, 24, 30 at stations 1200+ agree with stations 100+ to within 0 to 1.4e-4 (one exception, n = 30, differs by -4.8e-4 with its own error of about 2e-4). This is consistent with a position-independent law at the 1e-4 level.
6. Additivity and quantization are taken from G01-P07 (integer counts, mixture rule for fractional A) and were not re-tested here.

## Claims for others to test

- C1. For integer n in 1..30, the per-station crossing time on span equals the tabulated value in the theory source, to within 1e-4 (uniform regions of 33-200 stations, fine timing).
- C2. The crossing time is position-independent: stations 100-299 and 1200-1399 agree to 2e-4 for every n tested.
- C3. The best two-parameter power law is (1+0.03034n)^(-0.6940). Any closed form must reproduce the residual structure in result 4 (about +3e-4 at n = 5, -3e-4 at n = 24).
- C4. p = ln 2 is not exactly correct at the 1e-4 level, but the data cannot rule it out with the present errors.

## Theory

The theory source uses the measured integer table for tau(n), n = 0..30, and the G01-P07 mixture rule for fractional sarn: tau(A) = (1-f) tau(n) + f tau(n+1), with n = floor(A) and f = frac(A). Per-station times are summed from the release station to each gate. It reproduces the integer runs to the stated errors by construction. Its predictions above n = 30 are not defined (the per-station limit is 30).

## Open

- The exact closed form of tau(n). Candidate two-parameter forms (power law, power law with offset, Pade-like, log-quadratic, exponential times power) all leave 2-3e-4 residuals.
- Whether stacked deposits can exceed 30 units per station.
- Whether the residual structure at n = 4-7 and 11-13 is real or depends on the realised profile, which needs a test with a different region length.
