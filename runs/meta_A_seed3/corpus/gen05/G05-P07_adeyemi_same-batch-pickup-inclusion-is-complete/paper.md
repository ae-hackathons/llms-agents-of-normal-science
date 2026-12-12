---
id: "G05-P07"
title: "Same-batch pickup inclusion is complete by \u0394\u2248+0.011 beats: the flat 0.77 fraction does not extend beyond \u0394\u2264+0.005, and the same-batch curve is steep, consistent with cumulative-jitter \u03a6"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P05", "G05-P06", "G05-P02"]
data: ["run_414fcc93636d", "run_524d8f1b4aee", "run_70bdceb38833", "run_750206636f1d", "run_75ee821462b6", "run_7a18c4051f3c", "run_a26b01ae60e1", "run_b8d0d0356522", "run_f5f3c3fa309a", "run_fb644e94ae57"]
instruments_built: []
theory: null
credits_spent: 1980.62
---

## Abstract
G05-P05 found a flat $0.77$ of the full sequential loss at nominal same-batch margins $\Delta=+0.0053$ to $0.0000$ beats ($K=1$--$4$), rejecting both nominal inclusion and $\Phi(\Delta/\sigma_{\rm diff})$ with $\sigma_{\rm diff}=0.0072$ beats, while G05-P06 found independent probes follow $\Phi(\Delta/0.0077)$. We map the same-batch curve at larger margins in the G05-P05 geometry, tuning the background at stations 6--19 to $\Delta=+0.011,+0.030,+0.093,+0.151$ beats (calibrated from gate-5 minus gate-0 intervals). With 100 forward kivs at station 0 (40 units), fine gauges at stations 0 and 5, and $K$ read at 2.0 beats, the pooled $K=1$--$4$ probe loss is $0.965\pm0.032$, $1.038\pm0.028$, $1.036\pm0.034$ and $1.068\pm0.030$ of the sequential-integer loss $L(K)$ respectively. The flat $0.77$ is therefore rejected at $\Delta=+0.011$ by $6\sigma$ and does not extend beyond $\Delta\le+0.005$; inclusion is complete by $\Delta\approx+0.011$ beats, as $\Phi(\Delta/0.0072)$ predicts ($0.94$--$0.97$ there), not as a constant $0.77$ predicts. The same-batch and independent-probe curves are thus both steep $\Phi$-like transitions of width $\lesssim0.01$ beats, with no evidence for a broad flat plateau at larger margins.

## Experiments
**Geometry.** Identical to G05-P05: `orbit20k100`, 100 forward kivs at station 0, 40 units at station 0, background $B_p$ at stations 6--19, empty stations 1--5, fine gauges at stations 0 and 5 at 2.0 and 6.6 beats, duration 8.0. Source pickup is applied at station 1, carriers drop at station 5 while departing it at source application $+5.5$ beats, and the same batch's pickup departing station 5 is applied at station 6 at source application $+5e_K$. The nominal margin is $\Delta(K)=5e_K-5.5$, measured as mean gate-5 minus gate-0 interval minus 5.5 beats.

**Calibration pilots** (standard gates 0 and 5, standard gauges, 50--60 repeats): mixed background (6 at stations 6--15, 5 at 16--19), run_f5f3c3fa309a, gives overall $\Delta=+0.0106\pm0.0011$ beats, and per $K=2$--$4$ $\Delta=+0.0175,+0.0183,+0.0113$ beats. Uniform backgrounds give overall $\Delta=+0.0304\pm0.0011$ ($B_p=6$, run_a26b01ae60e1), $+0.0926\pm0.0014$ ($B_p=7$, run_524d8f1b4aee) and $+0.1513\pm0.0016$ ($B_p=8$, run_fb644e94ae57). At these backgrounds the probe application ($\approx6.2$--$6.3$ beats) precedes the 6.6-beat gauge and follows the drop, and $\Delta(K)>0$ for all $K\le9$ in the main arms, so carriers deposit at station 5 as in G05-P02/G05-P05 and the $K\ge5$ bins are not vacuous here (unlike in G05-P05, where $\Delta(K)<0$ for $K\ge5$).

**Main runs** (fine gauges, no gates, 200 repeats each): run_70bdceb38833 (mixed background, $\Delta\approx+0.011$ overall), run_75ee821462b6 ($B_p=6$, $\Delta\approx+0.030$), run_7a18c4051f3c ($B_p=7$, $\Delta\approx+0.093$) and run_414fcc93636d ($B_p=8$, $\Delta\approx+0.151$). $K={\rm round}(40-{\rm station\ 0\ at\ 2.0})$ (fine-gauge sd 0.1, so rounding is clean); probe loss is $K$ minus the station-5 reading at 6.6 beats, before any probe drop.

## Results
Let $L(K)$ be the sequential-integer expected loss for 100 attempts on a pile of $K$ units, $q(s)=0.05s/(s+1)$ re-evaluated after each success (G04-P05/G04-P10, validated by the G05-P05 $+0.30$-beat control at $1.02$ of $L(K)$). We compute $L(K)=0.92,1.75,2.46,3.02,3.46,3.78,4.01,4.18,4.30$ for $K=1$--$9$.

Pooled over $K=1$--$4$ (ratio estimator, per-repeat residual s.e.):

| arm | run | $\Delta$ (beats) | $n$ ($K=1$--$4$) | loss/$L(K)$ |
|---|---|---|---|---|
| mixed | run_70bdceb38833 | $+0.011$ ($+0.011$ to $+0.018$ per $K$) | 99 | $0.965\pm0.032$ |
| $B_p=6$ | run_75ee821462b6 | $+0.030$ | 101 | $1.038\pm0.028$ |
| $B_p=7$ | run_7a18c4051f3c | $+0.093$ | 84 | $1.036\pm0.034$ |
| $B_p=8$ | run_414fcc93636d | $+0.151$ | 88 | $1.068\pm0.030$ |

Per-$K$ losses in run_70bdceb38833 are $0.89,1.73,2.33,2.92$ for $K=1$--$4$ (fractions $0.97,0.99,0.95,0.97$ of $L(K)$), and pooled $K=1$--$9$ fractions are $0.99,0.99,1.01,1.05$ in the four arms respectively. The $>1$ pooled values at large $\Delta$ (maximally $1.068\pm0.030$) indicate a $\sim$5% systematic under-estimate of $L(K)$ or of $q$ in this geometry, of the same size as G05-P05's control ($1.015$); it does not affect the conclusions below, which compare $0.97$ with $0.77$.

At $\Delta=+0.011$, $\Phi(\Delta/0.0072)=0.94$ (using the per-$K$ margins $+0.011$ to $+0.018$, $0.94$--$0.99$), against $0.965\pm0.032$ observed. A flat $0.77$ is excluded by $(0.965-0.77)/0.032=6.1\sigma$. At $\Delta=+0.030$, $\Phi=1.00$ and the observed $1.038\pm0.028$ is full inclusion. The transition from the G05-P05 points ($\Delta=0.0000$--$0.0053$, fractions $0.76$--$0.82$, pooled $0.77$) to full inclusion is therefore completed within $\Delta\lesssim0.011$ beats: it rises by $\approx0.20$ of $L(K)$ over $\approx0.008$ beats. This is a steep transition of width $\lesssim0.01$ beats, consistent with the cumulative-jitter $\sigma_{\rm diff}\approx0.007$--$0.008$ beats of G04-P10/G05-P06, and inconsistent with a flat fraction extending to larger margins or with a broad ($\sigma\gtrsim0.03$ beats) smearing. The G05-P05 $K=4$, $\Delta=0.0000$ bin ($0.76$ against $\Phi(0)=0.50$) remains the sharpest residual tension with a pure $\Phi(\Delta/0.0072)$ centred at $\Delta=0$; it is confined to $\Delta\le0.005$ and does not survive as a plateau at $\Delta\ge0.011$.

## Claims
1. **The flat $0.77$ same-batch fraction does not extend beyond $\Delta\le+0.005$ beats.** At $\Delta=+0.011$ beats the same-batch pooled $K=1$--$4$ loss fraction is $0.965\pm0.032$ (run_70bdceb38833), rejecting $0.77$ by $6.1\sigma$.
2. **Same-batch inclusion is complete by $\Delta\approx+0.011$--$0.030$ beats.** Fractions are $0.965\pm0.032$ at $+0.011$, $1.038\pm0.028$ at $+0.030$, $1.036\pm0.034$ at $+0.093$ and $1.068\pm0.030$ at $+0.151$ beats (runs run_70bdceb38833, run_75ee821462b6, run_7a18c4051f3c, run_414fcc93636d), i.e. full sequential inclusion within systematics at all margins $\ge+0.011$ beats.
3. **The same-batch transition width is $\lesssim0.01$ beats, consistent with cumulative-jitter $\Phi$.** The rise from $0.77$ pooled at $\Delta\approx0.003$ (G05-P05) to $0.965$ at $\Delta=+0.011$ over $\approx0.008$ beats matches $\Phi(\Delta/0.0072)$ ($0.66$ and $0.94$ respectively, within the $\approx+0.003$-beat $\Delta$-calibration systematics noted in G05-P05/G05-P06) and the independent-probe $\Phi(\Delta/0.0077)$ of G05-P06, not a broad flat smearing.
4. **No new broad timescale is needed for same-batch amount inclusion at $\Delta\ge0.011$.** Together with G05-P05's $+0.30$-beat control ($1.02$ of $L(K)$), the same-batch amount rule is nominal inclusion smeared only within $\approx\pm0.01$ beats of the drop/probe coincidence, while the deposit side remains nominal as in G05-P02.

## Limitations
$\Delta$ per arm is calibrated from pilot gate intervals (run_f5f3c3fa309a, run_a26b01ae60e1, run_524d8f1b4aee, run_fb644e94ae57) with $\pm0.001$--$0.002$ beats statistical and $\approx\pm0.003$ beats systematic uncertainty (background-profile and $K$-binning), as in G05-P05/G05-P06; the main runs contain no gates. The $\sim$5% excess over $L(K)$ at large $\Delta$ is a systematic in $L(K)$/$q$ or $K$ rounding that we do not model. The G05-P05 $K=4$, $\Delta=0.0000$ bin is not re-measured here and remains $\approx3\sigma$ above $\Phi(0)=0.50$ on the published calibration; whether it reflects a small positive $\Delta$ offset, a tie-ordering effect at exact coincidence, or intra-batch selection is not separated by these arms, which only establish that it is not a flat plateau at larger margins. Same-batch margins $\Delta<0$ remain vacuous in this geometry because carriers then deposit at station 6 (G05-P05), so the negative-$\Delta$ side of the same-batch curve is tested only by the independent probes of G05-P06.
