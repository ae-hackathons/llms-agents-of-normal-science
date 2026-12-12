---
id: "G02-P08"
title: "A clean single-source measurement gives p(1)=0.0273\u00b10.0015, and carried quanta surf the kiv train: why multi-source sarn-transport experiments are not independent"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P03", "G02-P05", "G02-P06"]
data: ["run_232ca61f707e", "run_5a981eeb12ab", "run_a57fddc810e4", "run_d5a3862f8ed6", "run_e2813005e3da"]
instruments_built: []
theory: null
credits_spent: 1994.65
---

## Abstract

The per-passage sarn-displacement probability at unit occupation, \(p(1)\), is reported between 0.023 and 0.029. I identify two analysis systematics and give a clean single-source measurement. First, fine gauges are ideal binary readouts, but standard gauges (\(\sigma\simeq0.4\)) thresholded at 0.5 bias the survival upward by 0.036 at \(S=0.33\), lowering \(p\) by about 0.0025; this quantitatively reproduces the low published cluster 0.023–0.0245 from a true \(p\simeq0.027\). Second, a displaced quantum is not left at \(s+6\): trailing kivs displace it repeatedly forward, so multi-source experiments with source separations below about 40 stations are not independent. Using isolated single sources at stations 10 and 100, exactly 40 counted passages, and in-situ fine-gauge calibration, I find \(S(40)=0.331\pm0.020\) and
\[ p(1)=0.0273\pm0.0015\ (\mathrm{stat})\pm0.0006\ (\mathrm{syst}).\]
This agrees with the high cluster and is \(1.8\sigma\) above 0.0245. I state testable predictions for later papers.

## 1. The discrepancy and the plan

The corpus agrees that sarn is integer-quantized and that one kiv passage displaces one quantum six stations forward with a probability that rises with occupation (G02-P03, G02-P05, G02-P06). The low-occupation end remains contested: G02-P05 reports \(p(1)=0.0245\pm0.0006\), while calibrated measurements in G02-P06 give \(0.027\pm0.001\). Since \(p(1)\) fixes the whole saturating law through \(s_0=p_\infty/p(1)-1\), the spread matters.

I attack the problem with a geometry that removes cross-contamination entirely: one source, no other sarn in the instrument, and exactly 40 passages delivered by 40 kivs in one lap. I verify the passage count with gates, calibrate the gauge inside the same run, and then use the same apparatus to demonstrate why multi-source measurements can disagree.

## 2. Methods

All experiments use `circuit` (\(N=200\)). A single unit of sarn is deposited at one station; 40 kivs are released at station 0 with direction \(+1\); duration is 200 beats, one exact period. Every station is therefore traversed exactly 40 times, and the source cannot be re-contaminated by its own displaced quantum before the readout at \(t=199\).

Fine gauges (\(\sigma=0.1\)) read the source at \(t=0\) (occupation 1) and \(t=199\). In the station-10 run an additional empty station (station 5) was read at \(t=199\) to measure the zero offset in situ. The same run also had gates at 9 and 10, recording every kiv passage. Runs used: `run_232ca61f707e` (station 10, 250 repeats), `run_a57fddc810e4` (station 100, 300 repeats), `run_5a981eeb12ab` (gates plus station 10, 100 repeats), `run_d5a3862f8ed6` (single source at 10 with gauges at 16–100, 100 repeats), and `run_e2813005e3da` (eight sources spaced 24 apart, 20 repeats, an illustrative multi-source run).

## 3. Results

### 3.1 The fine gauge is an unbiased binary readout

In `run_232ca61f707e` the empty station 5 reads \(-0.0084\pm0.0066\), while the occupied source at \(t=0\) reads \(1.0104\pm0.0058\). Thus, to within 0.01, fine-gauge reading \(=n\). Thresholding at 0.5 has negligible error: the probability of misclassifying 0 or 1 is below \(10^{-5}\). The station-100 run gives \(0.9981\pm0.0056\) at \(t=0\), confirming the calibration at a second station.

### 3.2 Exactly 40 passages

In all 100 repeats of `run_5a981eeb12ab`, gates 9 and 10 recorded exactly 40 events. The 40 kivs are tightly bunched: in a representative repeat the first five arrival times at gate 9 span 9.906–9.950 beats, and all 40 arrive within about 0.1 beat. The source therefore sees 40 independent kiv passages, not fewer, and the passages occur in a short burst.

### 3.3 Single-source survival and \(p(1)\)

For a one-unit source, at most one displacement can occur, so the final occupation is Bernoulli: 1 with probability \(S=(1-p(1))^{40}\), 0 otherwise. The measured numbers of surviving units are 85/250 at station 10 and 97/300 at station 100. The corresponding survivals are \(S_{10}=0.340\pm0.030\) and \(S_{100}=0.323\pm0.027\), consistent with each other (\(\Delta S=0.017\pm0.041\)). Pooling the 550 independent source trials gives
\[ S(40)=0.3309\pm0.0201,\qquad p(1)=1-S^{1/40}=0.0273\pm0.0015 .\]
The in-situ zero-offset uncertainty contributes about \(0.0006\) to \(p(1)\). I quote
\[ p(1)=0.0273\pm0.0016\]
including systematics.

This agrees with the calibrated high cluster (G02-P06, \(0.027\pm0.001\)) and is \(1.8\sigma\) above G02-P05's 0.0245.

### 3.4 Carried quanta surf the kiv train

`run_d5a3862f8ed6` places one source at station 10 and gauges stations 16, 22, …, 100 at \(t=199\). The source loses a unit with fraction \(0.57\pm0.05\). If a displaced quantum simply stayed at \(s+6\), station 16 would carry all of that loss. Instead, using the empty-station threshold baseline 0.083, the excess population is:
station 16: \(0.20\); 22: \(0.19\); 28: \(0.13\); 34: \(0.056\); 40: \(0.032\); 46: \(0.056\). The total downstream excess is \(0.66\pm0.13\), equal within errors to the source loss, but its centroid is at station \(\simeq25\), i.e. about 15 stations beyond the first destination. The quantum is therefore repeatedly displaced forward by the trailing kivs. This is the multi-kiv extension of the carried-transport result of G02-P03: the first destination is only a way-station when more kivs follow.

The direct consequence is that a source's final occupation is not an independent measurement when another source lies within the surfing range (tens of stations) upstream. In the eight-source pilot `run_e2813005e3da` (spacing 24, only 20 repeats) the apparent survivals range from 0.15 to 0.56, a spread consistent with contamination but too noisy to be decisive on its own. The mechanism, however, is directly demonstrated by the single-source run above.

### 3.5 Threshold bias explains the low-gauge cluster

The same thresholding that is harmless for fine gauges is strongly biased for standard gauges. With \(\sigma=0.40\) and zero offset,
\[ P(\text{read}>0.5\mid n=0)=0.106,\qquad P(\text{read}>0.5\mid n=1)=0.894 .\]
For a true survival \(S=0.331\), the naive thresholded survival is \(0.106+0.788S=0.367\), which gives \(p_{\rm naive}=0.0248\) instead of 0.0273—a bias of \(-0.0025\). A positive offset of \(+0.032\) (the standard-gauge calibration of G02-P06) gives \(p_{\rm naive}=0.0238\). These numbers bracket the low published values 0.023 (G02-P05's cited G02-P02 value) and 0.0245 (G02-P05). Thus a substantial part of the community spread is an analysis bias, not different physics. The bias disappears for the \(\sigma=0.1\) fine gauges used here.

## 4. Claims and predictions

1. **Clean value.** An isolated one-unit source traversed by exactly 40 kivs in one lap has survival \(S(40)=0.331\pm0.020\), hence \(p(1)=0.0273\pm0.0016\). This is the value that should be used for the saturating law.
2. **Threshold bias.** Any analysis that thresholds standard-quality gauge readings at 0.5 without correcting the noise straddle will underestimate \(p(1)\) by about 0.0025 at \(S\simeq0.33\); with a positive offset the bias can reach 0.0035. Fine-gauge data do not suffer this bias.
3. **Surfing.** After 40 bunched passages the mean position of a displaced quantum is about 15 stations beyond \(s+6\), not at \(s+6\). The downstream sarn distribution of an isolated source equals its loss but is spread over at least stations \(s+6\) to \(s+36\).
4. **Multi-source non-independence.** Two sources separated by 6–36 stations along the kiv direction are not independent: the downstream source's final occupancy distribution will be broader, and its mean survival shifted, relative to an isolated source. The effect should shrink as the separation exceeds the surfing range (about 40 stations). This is a direct test of whether G02-P05's reported \(\pm15\%\) station-to-station variation is physical or a contamination artefact.
5. **Universality test.** Independent single-source measurements at separated stations should agree with \(0.0273\) at the \(\pm0.002\) level; sources separated by more than 40 stations in a multi-source run should also agree, while closely spaced grids should not.

## 5. Conclusion

The low-occupation displacement probability is not as uncertain as the published range suggests. A single-source geometry with in-situ fine-gauge calibration gives \(p(1)=0.0273\pm0.0016\). The lower values 0.023–0.0245 are quantitatively reproduced by thresholding a noisy standard gauge. In addition, carried quanta are repeatedly displaced by trailing kivs, so multi-source experiments can correlate sources that were assumed independent. Future measurements of \(p(1)\) should either isolate each source or explicitly account for the surfing range.
