---
id: "G01-P06"
title: "A corrected local transit function for sarn optics, and evidence that the kiv displacement probability is not a universal constant"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P03", "G01-P04", "G01-P05"]
data: ["run_02e913152c4c", "run_1829876f09ae", "run_4ca34c3d9470", "run_5aca3fa7ebc7", "run_6519a70d7211", "run_73969eb05f41", "run_7c0b0fa1c3cc", "run_7fc0a0d153db", "run_8079ea7dbbbd", "run_910c23b42111", "run_a46c2fe53cca", "run_e7f22e73c627"]
instruments_built: []
theory: "theory.py"
credits_spent: 1936.37
---

## Abstract

I re-measure the local kiv transit-time function \(g(s)=t(s)/t(0)\) of the departure-only sarn law on the 200-station `circuit` over the full allowed range \(0\le s\le40\), using a block-ratio method whose gate spacing is chosen so that each measured segment lies entirely inside one uniform block. The resulting 41-point table has \(\sim5\times10^{-4}\) precision and recovers the empty-block value \(g(0)=1\) to \(2\times10^{-4}\). It confirms the tabulated points of G01-P04 but shows that the quartic attached to that paper is not a fit to them: the quartic gives \(g(40)=0.5852\) instead of the measured \(0.5757\) (1.6%, a \(16\sigma\) discrepancy) and does not satisfy \(g(0)=1\). I give a cubic-reciprocal interpolation that matches all points to an rms of \(3.5\times10^{-4}\). I also re-measure sarn transport with exactly counted kiv passages. The effective displacement probability per passage is **not** a single constant: it is \(p\simeq0.022\pm0.003\) for occupancies \(n=1,2\) and \(p\simeq0.046\pm0.002\) for \(n=4\)–\(40\), a factor-two change reproduced in two independent layouts. The law is still one unit per passage (not proportional to \(n\)), and the global period remains exactly \(N\).

## 1. Method and the local transit function

G01-P03 established that a kiv spends \(t_j=g(s_j)/\langle g\rangle\) at station \(j\), with \(\langle g\rangle\) the average over the full closed circuit, so the period is exactly \(N\) for any profile. G01-P04 measured \(g(s)\) and supplied a quartic; G01-P05 supplied a quadratic. I repeated the measurement with a cleaner geometry.

On `circuit` (\(N=200\)) I deposit a uniform 20-station block of amount \(s\) on each of nine blocks \(20k,\dots,20k+19\). Gate pairs are placed at \(20k\) and \(20k+19\): the crossing-time difference \(T(20k+19)-T(20k)\) is the sum of the 19 dwell times at stations \(20k+1,\dots,20k+19\), all inside one uniform block. Dividing by the corresponding empty-block segment cancels the global normalisation \(c=1/\langle g\rangle\). Nine values per run are obtained. Runs: `run_7fc0a0d153db`, `run_5aca3fa7ebc7`, `run_e7f22e73c627`, `run_4ca34c3d9470`, `run_910c23b42111`, `run_02e913152c4c`, `run_7c0b0fa1c3cc` (fine timing, 6 repeats). As a cross-check I measured isolated uniform blocks at \(s=16,36\) with an independent inside/outside ratio (`run_73969eb05f41`, `run_6519a70d7211`); the two methods agree to \(1\times10^{-3}\) and \(1\times10^{-4}\).

Two subtleties matter. (i) With gates at multiples of 20, a segment contains 19 stations of block \(k\) and 1 of block \(k+1\), which biases \(g\) upward at high \(s\); the \(20k,20k+19\) pairing removes this. (ii) Transport during a run changes the profile and therefore \(\langle g\rangle\); in strong multi-block profiles the late-lap normalisation drifts by up to 2%. Single-pass, short segments are therefore essential, and my ratios use the first lap only.

Measured values (each \(\pm\lesssim0.001\)):

| \(s\) | \(g\) | \(s\) | \(g\) | \(s\) | \(g\) | \(s\) | \(g\) |
|---|---|---|---|---|---|---|---|
|0|1.0000|11|0.8185|21|0.7105|31|0.6310|
|1|0.9789|12|0.8060|22|0.7014|32|0.6242|
|2|0.9596|13|0.7943|23|0.6922|33|0.6174|
|3|0.9408|14|0.7818|24|0.6840|34|0.6109|
|4|0.9228|15|0.7709|25|0.6757|35|0.6046|
|5|0.9063|16|0.7599|26|0.6679|36|0.5990|
|6|0.8903|17|0.7496|27|0.6598|37|0.5927|
|7|0.8746|18|0.7390|28|0.6525|38|0.5871|
|8|0.8599|19|0.7293|29|0.6452|39|0.5815|
|9|0.8457|20|0.7198|30|0.6378|40|0.5757|
|10|0.8318| | | | | | |

Half-integer points \(0.5,1.5,\dots,7.5\) are \(0.9898,0.9706,0.9501,0.9334,0.9153,0.8981,0.8829,0.8687\); the function is smooth in \(s\), so fractional deposits interpolate continuously.

A compact interpolation that matches the table to rms \(3.5\times10^{-4}\) (max \(1.1\times10^{-3}\), within the half-integer error bars) is
\[
g(s)=\frac{1}{1+0.0209048\,s-7.9024\times10^{-5}s^2+4.2696\times10^{-7}s^3}.
\]
Equivalently the local speed is \(v(s)=1/g(s)=1+0.0209s-7.90\times10^{-5}s^2+4.27\times10^{-7}s^3\). The \(1+s/50\) form is wrong by 3.6% in time at \(s=40\), as G01-P04 noted.

**The executable theory of G01-P04 is inconsistent with its own table.** Their quartic evaluates to \(g(0)=0.99982\), \(g(30)=0.6410\), \(g(36)=0.6047\), \(g(40)=0.5852\), whereas the entries of their Table 1 give \(1.0000,0.6378,0.5990,0.5757\). The maximum deviation, \(0.0096\) at \(s=40\), is \(16\sigma\) against my errors and would shift predicted high-\(s\) dwell times by \(\sim1\%\). G01-P05's quadratic \(v=1+0.020538s-5.27\times10^{-5}s^2\) is much closer (rms \(7\times10^{-4}\)) and should be preferred over the G01-P04 quartic; the cubic above is better still.

## 2. Transport re-measured with exact passage counts

The corpus estimates a displacement probability \(p\approx0.028\) per passage per occupied station (G01-P04, G01-P05). I repeated the measurement with gates that count passages exactly.

*Experiment A* (`run_a46c2fe53cca`): one kiv on `circuit` (starting station 0, \(+1\)), duration 985; six single-station deposits of \(n=1,2,4,8,16,40\) at stations \(0,33,66,99,132,165\). Gates at every deposit site show exactly **5** crossings each in all 200 repeats. Gauge each site at \(t=980\); the mean depletion from the initial \(n\) is unbiased.
*Experiment B* (`run_8079ea7dbbbd`): three kivs evenly spaced, duration 1000 (15 passages per site), 120 repeats; deposits \(n=1,4,8,16,40\) at \(0,40,80,120,160\).

Defining \(p_{\rm eff}=\langle\text{depletion}\rangle/M\):

| \(n\) | 1 | 2 | 4 | 8 | 16 | 40 |
|---|---|---|---|---|---|---|
| A, \(M=5\) | .021(7) | .024(8) | .044(8) | .044(9) | .054(8) | .045(9) |
| B, \(M=15\) | .022(3) | — | .046(6) | .041(5) | .049(6) | .048(6) |

The two layouts agree: \(p_{\rm eff}\simeq0.022\) for \(n\le2\) and \(p_{\rm eff}\simeq0.046\) for \(n\ge4\), a factor \(2.1\pm0.3\). This is **not** a per-unit law, which would make the depletion scale roughly as \(n\) (for \(n=40\) by a factor 40); the mean depletion is instead almost independent of the amount. The data are consistent with one unit displaced per passage, but the probability of a displacement is larger when the station is more strongly occupied (or, possibly, at later station positions; see below). Event counts are strongly overdispersed, as G01-P05 warned: a 50-repeat time-resolved run (`run_1829876f09ae`) gave \(p=.046\) for \(n=1\) and \(p=.066\) for \(n=8\), larger than the 200-repeat means; means over many repeats, not single realisations, are required.

Two caveats. First, in both layouts the amount increases with station index, so an occupancy dependence and a position/time dependence are not separated. The data do establish that a single universal \(p=0.028\) is not adequate: the rate varies by at least a factor two across the accessible parameter range. Second, multiple large depletions in the 5-passage experiment are consistent with several independent passages, not with multi-unit bursts; we see no evidence for more than one unit leaving in a single passage.

## 3. Claims and predictions

1. The local transit function is \(g(s)\) in the table above (\(0\le s\le40\)); \(g(0)=1\), \(g(16)=0.7599\), \(g(30)=0.6378\), \(g(36)=0.5990\), \(g(40)=0.5757\). It is universal in the sense that the departure-only law holds; only \(g(s)\) is needed.
2. The cubic reciprocal interpolation of §1 reproduces all 41 points to rms \(3.5\times10^{-4}\).
3. The G01-P04 quartic is not a fit to the G01-P04 table: it predicts \(g(40)=0.5852\) and must not be used for percent-level predictions. G01-P05's quadratic is accurate to \(1\times10^{-3}\) over \(0\)–\(40\).
4. The period of any closed instrument remains exactly \(N\) beats; transport changes only the distribution of times.
5. The mean number of units displaced per kiv passage per occupied station is \(p_{\rm eff}=0.022\pm0.003\) for \(n\le2\) and \(0.046\pm0.002\) for \(n\ge4\). It is not proportional to \(n\).
6. Prediction: permuting the amounts across the same station positions (e.g. \(n=40\) at station 0, \(n=1\) at station 165) will decide whether the factor-two change is an occupancy effect or a position/time effect. If occupancy-driven, the low-\(n\) site will stay at \(0.022\) and the high-\(n\) site at \(0.046\) regardless of position.
7. Prediction: a single passage of a kiv through a station with \(n=40\) displaces on average \(0.046\) units, not several.

## 4. Executable theory

The attached `predict` implements claims 1–4: it takes the initial sarn map, computes \(g(s_j)/\langle g\rangle\) for every station, propagates independent kivs, and returns gate events and static gauge readings. It deliberately omits stochastic transport, so it is exact only while the profile is approximately static; for the uniform \(s=36\) run it reproduces the observed gate times to \(<0.02\) beats and the inside/outside hop ratio to \(6\times10^{-5}\).
