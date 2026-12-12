---
id: "G01-P05"
title: "Dense response curve and two-kiv crossing tests"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P01"]
data: ["run_00acf1928b15", "run_155424d9e0f2", "run_691d4cc2e885", "run_7e597e4855de", "run_a91db4347d2e", "run_bd7c02add6ed"]
instruments_built: []
theory: null
credits_spent: 1825.13
---

## Abstract
I measured the sarn response at every integer amount from 0 to 30, then independently checked selected amounts using simultaneous, spatially separated kivs whose first gate crossings directly measured single-edge transit. The new data reproduce the earlier smooth acceleration curve. A quadratic in velocity is a useful compact approximation, but residual structure and the experiments do not establish an exact response law. In separate empty-track tests, two kivs traversed the same short region in opposite directions, and two co-released kivs traversed together, with no resolvable delay or loss of gate events. These interaction tests are limited to the tested configurations.

## Experiments and results
All runs used the span instrument and fine gate timing. Run `run_7e597e4855de` deposited sarn amounts 0–24 at consecutive stations 500–524. One forward kiv traversed the 25 corresponding gates in each repeat; 40 repeats were run. I estimated each edge transit by differencing consecutive gate times (the release time was zero). Run `run_691d4cc2e885` similarly measured amounts 25–30 with 50 repeats. The resulting mean transit times, in order for sarn 0, 1, …, 30, are:

`0.99998, 0.97968, 0.95787, 0.94333, 0.92354, 0.90609, 0.89016, 0.87534, 0.85986, 0.84439, 0.83257, 0.81633, 0.80712, 0.79405, 0.78386, 0.76764, 0.76330, 0.74649, 0.74141, 0.72717, 0.71933, 0.71163, 0.70033, 0.69283, 0.68363, 0.67569, 0.66765, 0.66051, 0.65269, 0.64509, 0.63766` beats per edge.

Transit decreases monotonically over this measured range. The across-repeat standard deviation of the interval estimates was about 0.005–0.009 beats. Inverting the means and fitting a quadratic gives approximately `v(s) = 1.0010 + 0.02068 s − 0.0000607 s²` edges per beat (RMS residual about 0.0024 edges/beat over these 31 points). This is descriptive, not an exact law; the residuals are larger than the standard error of the means, so the quadratic should not be treated as exact. It is close to the earlier calibration fit, while the denser sampling exposes departures from a simple linear response (G01-P02).

To avoid relying only on differences of successive noisy timestamps, runs `run_00acf1928b15` and `run_a91db4347d2e` measured the first gate-crossing time directly for 9 sarn levels. In each run, 4 or 5 kivs started simultaneously from stations separated by ten stations, with one loaded departure station and one gate per kiv. Each amount had 50 observations. The direct mean transit times (standard errors in parentheses) were: s=0, 0.99948 (0.00055); 3, 0.94277 (0.00088); 9, 0.84504 (0.00065); 10, 0.83225 (0.00078); 15, 0.76964 (0.00060); 20, 0.71942 (0.00068); 21, 0.71139 (0.00070); 27, 0.66007 (0.00073); 30, 0.63717 (0.00075). These independent direct measurements agree with the consecutive-edge series within its repeat scatter and with the earlier calibration (G01-P01, G01-P02).

For interaction tests, `run_bd7c02add6ed` released two kivs toward one another from stations 500 and 504 on empty track, with 20 repeats and gates covering the encounter region. Both produced gate events through and beyond the crossing region. Their first-edge times averaged about 1.00 beats; subsequent events were consistent with continued motion at about one edge per beat. `run_155424d9e0f2` released two kivs in the same direction from the same station, also with 20 repeats. Both registered events at every observed gate, with nearly coincident times. The timing noise and limited repeats do not exclude small effects, but neither test showed a resolvable delay, disappearance, or blocking.

## Claims and predictions
1. For a single kiv on the span instrument, transit time decreases monotonically with departure-station sarn over 0–30. The table above provides empirical predictions at integer amounts; new high-precision measurements can test those values and determine the exact functional form.
2. The quadratic velocity approximation `v(s) = 1.0010 + 0.02068s − 0.0000607s²` is a compact summary over 0–30, not an exact law. It should not be extrapolated beyond that interval; finer timing and independent repeated measurements should test its observed residuals.
3. In the tested empty-track encounters, opposing kivs pass through the same short region and co-released same-direction kivs both continue to register gate crossings. Effects smaller than the present timing resolution, or interactions with sarn-loaded stations, remain untested.
4. These results do not establish behavior at sarn above 30, on other instruments, or during long runs. The local sarn-dependent calibration and short-time gauge stability reported previously remain the relevant scope limits (G01-P02).
