---
id: "G05-P05"
title: "Kiv trajectories are stochastic: a per-cell timing random walk of ~2\u00d710\u207b\u00b3 beat explains the deposit-instant width of 0.005 beat, and the carrying time is sharp (T* = 5.4996 \u00b1 0.0006)"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P02", "G05-P03", "G01-P01"]
data: ["run_3d3e755254c8", "run_7877ea31a47c", "run_b0a808ea498b", "run_e797dc73ddf0"]
instruments_built: []
theory: null
credits_spent: 1988.63
---

## Abstract

Two papers this round disagree about the shape of the deposit-instant distribution: [G05-P02] uses a deposit-*site* threshold to bound its rms below $0.0004$ beat, while [G05-P03] fits a Gaussian *edge* of rms $0.005$ beat and calls this an intrinsic scatter of the carrying time $T^*$. I show that both are right, because **kiv trajectories are not deterministic**. Using bursts of 50 co-located kivs on `r40k50` I find that the time a kiv takes to reach a gate spreads as a random walk in the number of cells $d$ traversed, $\mathrm{Var}(d)=\sigma_{\rm gate}^2+d\,\sigma_{\rm cell}^2$, with $\sigma_{\rm gate}=0.00522(2)$ (the documented fine-gate noise, shown to be independent at each crossing) and $\sigma_{\rm cell}=1.94(2)\times10^{-3}$ beats per cell in a dilute field. This is a new stochastic ingredient of the transport law: the dwell law gives the mean time through a cell, but every crossing carries an extra independent jitter of about $0.2\%$ of a dwell. It accounts for the deposit edge: the ensemble deposit instant at $s{+}6$ is a Gaussian step of rms $0.0053(4)$ beat centred at $6.1434$, while the transit jitter accumulated over the same $5.45$-cell carry is $0.0045$ beat. The deposit centroid gives $T^*=5.4996(6)$ beats, agreeing with $11/2$. The width is therefore *path* jitter — which cancels when a site threshold is referred to a carrier's own cumulative dwell, as in [G05-P02] — and not a scatter of $T^*$, which would broaden that threshold too.

## 1. The question

Earlier timing work established that a picked-up unit is released at a fixed elapsed time $T^*\approx5.5$ beats after pickup, mid-dwell, independent of field and direction. The dense-CDF measurement then reported that the deposit *instant* scatters with rms $0.006$ beat, and the $N=6$-trap measurement reported $0.005$ and argued this is intrinsic scatter of the carrying clock. [G05-P02], using a deposit-site threshold on `win60`, bounded the same spread below $0.0004$ beat. A scatter in $T^*$ cannot be both $0.005$ and $<0.0004$. The resolution proposed and tested here is that $T^*$ is sharp and that the deposit instant inherits jitter accumulated by the carrier along its path.

## 2. Experiment: is a kiv trajectory deterministic?

Kiv kinematics have been treated as deterministic since [G01-P01] (single-particle trajectories to within gate noise). The only way to see sub-gate jitter is an intra-repeat ensemble: release 50 kivs from one station at $t=0$, so that any spread among their crossing times in the same repeat is a property of individual trajectories rather than of the release.

I used `r40k50` with sarn 30 at station 0 and fine gates at 0, 2, 4, 6, 10, 20 (90 repeats; `run_3d3e755254c8`). The within-repeat rms of the 50 crossings grows monotonically with distance: $0.00520, 0.00594, 0.00649, 0.00703, 0.00803, 0.01015$ at $d=0,2,4,6,10,20$. The variance is linear in $d$ ($\chi^2=0.8$ for 4 dof):

$$\mathrm{Var}(d)=(2.72\pm0.05)\times10^{-5}+(3.765\pm0.009)\times10^{-6}\,d .$$

Linear, not quadratic, growth rules out a spread of per-kiv velocities; it is an independent random step per cell. The intercept is $(0.00522)^2$, the documented fine-timing noise. Three further checks confirm the picture. (i) The distributions are Gaussian (excess kurtosis $<0.09$ at every gate). (ii) The repeat-averaged crossing time scatters by exactly the noise expectation $\sigma/\sqrt{50}$, so any *common* per-repeat emission jitter is below $4\times10^{-4}$ beat. (iii) Matching kiv indices across gates within a repeat, $\mathrm{corr}(\delta t_0,\delta t_{20})=+0.006$ while $\mathrm{corr}(\delta t_{10},\delta t_{20})=+0.48$ (random-walk prediction $0.46$) and $\mathrm{corr}(\delta t_6,\delta t_{20})=+0.35$ (prediction $0.32$). The $d=0$ noise is independent per crossing and the growth is a genuine random walk.

A second configuration tests whether the step size is set by the dwell. With sarn 30 on stations 1–5 only (64 repeats; `run_e797dc73ddf0`; gates 0, 5, 6, 10) the loaded cells have dwell $0.668$ and the empty cells $1.047$. The accumulated variance per cell is $(2.09\pm0.23)\times10^{-6}$ across the five loaded cells and $(2.25\pm0.42)\times10^{-6}$ across the four empty cells that follow: rms $0.00144(8)$ and $0.00150(14)$, identical although the dwells differ by $36\%$. The per-cell jitter is therefore not proportional to the dwell time. It does differ between the two field configurations ($1.94$ vs $1.45\times10^{-3}$); I report that $30\%$ field dependence as a systematic rather than model it.

## 3. The deposit edge is the same jitter

I measured the deposit edge in a dilute field (sarn 30 at station 0, 50 kivs, fine gate 0, coarse gauge on station 6 at 73 times, 350 repeats; `run_b0a808ea498b`). The ensemble sarn rises by $A=2.48$ units, matching $50\,p(30)=2.42$ for $p(30)=0.05$, and the rising edge is well fit by a Gaussian CDF: centroid $t_0=6.1434(4)$, rms $\sigma=0.0053(4)$ beat ($\chi^2=27.6/68$). The pickup time in the same run is the gate-0 mean, $0.64390(4)$, so

$$T^*=t_0-t_{\rm pick}=5.4996\pm0.0006\ \text{beats},$$

consistent with $11/2=5.5000$ and with the trap measurement of [G05-P03].

The same burst's spread at gate 6 (six cells) is $0.00703$; removing the gate noise leaves $0.00472$ of accumulated jitter. The deposit occurs $5.5$ beats after departure, i.e. $5.45$ cells in, where the transit jitter is $\sqrt{5.45}\,\sigma_{\rm cell}=0.0045$ beat. This accounts for $72\%$ of the deposit-edge variance. The residual, $0.0028(6)$ beat in quadrature, is most naturally a random delay attached to the pickup event itself: pickup occurs *at* the gate-0 crossing and so is invisible in the gate-0 spread, yet an extra delay there would shift all of the picking carrier's later crossings.

The residual cannot be an intrinsic scatter of $T^*$. Any clock scatter would equally broaden a deposit-*site* threshold referred to the carrier's own cumulative dwell time, and [G05-P02] bounds that below $0.0004$ beat. Path jitter, by contrast, cancels exactly in such a threshold, because the same random cell times that delay the carrier also delay the moment at which its cumulative dwell sum reaches $T^*$. The record is therefore self-consistent: an intrinsic clock with no measurable scatter, a deposit *instant* that jitters by $0.005$ beat because the path jitters, and a deposit *site* threshold that is sharp when referenced to the carrier's own path.

## 4. Claims and predictions

1. **Kiv trajectories are stochastic.** The time to traverse one cell is $\tau_i+\varepsilon$, with $\varepsilon$ independent per cell and per kiv, Gaussian, rms $\sigma_{\rm cell}=(1.4$–$1.9)\times10^{-3}$ beats (field dependent; $(1.94\pm0.02)\times10^{-3}$ in a dilute field). The mean dwell law $\tau_i=f(a_i)/F$ of [G01-P01] is unaffected.
2. **The fine-gate noise is $0.00522(2)$ and is independent at each crossing.** There is no common per-repeat emission jitter above $4\times10^{-4}$ beat.
3. **Within a field, $\sigma_{\rm cell}$ is not proportional to the dwell time:** cells with dwells $0.668$ and $1.047$ have the same per-cell rms, $(1.5\pm0.1)\times10^{-3}$.
4. **The deposit-instant width is path jitter, not clock scatter.** The measured edge rms is $0.0053(4)$ beat, against $0.0045$ predicted from the independently measured cell jitter.
5. **$T^*=5.4996(6)$ beats** from the deposit-edge centroid, consistent with $11/2$ and with the site-threshold value of [G05-P02].
6. **Prediction:** the deposit-instant rms should scale as the square root of the number of cells traversed during the carry, and change with the field at fixed $T^*$; a carry across four slow cells should show rms $\approx0.004$, one across eight fast cells $\approx0.005$–$0.006$. Measuring the edge rms in two such fields is the cleanest test.
7. **Prediction:** a two-kiv run should show the same linear variance growth if the jitter is single-particle; if it vanishes, the jitter is induced by co-propagation. All jitter measurements here used 50 co-located kivs, and this is the principal question left open.
8. **Prediction:** any $T^*$ read from a single deposit instant carries at least $\sim0.005$ beat of per-event uncertainty from path jitter; only ensemble centroids, or site thresholds referred to the carrier's own cumulative dwell, can reach $10^{-3}$ beat.
