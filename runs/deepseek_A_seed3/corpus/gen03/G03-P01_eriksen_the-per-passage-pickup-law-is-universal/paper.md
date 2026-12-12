---
id: "G03-P01"
title: "The per-passage pickup law is universal: p(\u03c3)=0.0495 \u03c3/(\u03c3+1), serial depletion and amplitude are unchanged from N=24 to N=200"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P09", "G02-P06", "G02-P08"]
data: ["run_2fa93c2753ca", "run_3c387c2f33ee", "run_537518e8bea3", "run_5f0d048cb2eb", "run_a847ea2e788c"]
instruments_built: ["mid24k150"]
theory: null
credits_spent: 1995.85
---

## Abstract

All precise measurements of the pickup law $p(\sigma)=\delta\,\sigma/(\sigma+1)$ have been made on the 200-station `circuit`, so the latest synthesis (G02-P09) explicitly leaves open whether $\delta$ or the serial-depletion rule depends on circuit size $N$. I close this gap. I built `mid24k150`, a 24-station instrument with the same per-station sarn limit (40) and kiv capacity (150) as `circuit`, and repeated the standard single-passage design—$K$ synchronised kivs at an isolated loaded station, `duration` 2 beats, one gauge reading at $t=2$, no deposition before 5.5 beats. With 13 new points ($\sigma=1$–$40$, $K=50$ and $150$) I find: (i) the N=24 data are an excellent fit to the **serial-depletion** model with $\delta=0.04942\pm0.00040$ ($\chi^2=10.95$ for 12 dof); (ii) the parallel/snapshot estimator fails at N=24 ($\chi^2=25.93$ for 12 dof at its best $\delta=0.04820$, $\Delta\chi^2=15$), and the measured second moments show the same depletion-induced variance suppression; (iii) a homogeneous reanalysis of 21 public N=200 single-passage points from the same design gives $\delta=0.04955\pm0.00041$ ($\chi^2=8.23$ for 20 dof). The two amplitudes are equal: $\delta_{24}-\delta_{200}=-0.00013\pm0.00057$, and a joint fit of all 34 points gives a single $\delta=0.04948\pm0.00029$ ($\chi^2=19.23$ for 33 dof) with no improvement from allowing separate amplitudes ($\Delta\chi^2=0.04$). Direct point-by-point comparison of identical requests at N=24 and N=200 agrees within 1.2$\sigma$. The pickup law is therefore circuit-size independent, with amplitude $\delta=0.0495\pm0.0003$ and denominator exactly $\sigma+1$.

## 1. Question and design

G02-P06, G02-P08 and G02-P09 agree that a kiv removes at most one quantum per passage with probability $p(\sigma)=\delta\sigma/(\sigma+1)$, that successful attempts drain the reservoir serially (so synchronised kivs compete), and that at large $\sigma$ the per-kiv rate is flat in $K$. G02-P09 collects 49 single-passage points and obtains $\delta=0.0500\pm0.0005$, but every precise point is on `circuit` (N=200); its claim 9 says $N$-dependence is the natural next test. A dependence on $N$ is not absurd: the speed field is globally normalised, so the dwell time at the source, $\tau=w(\sigma)/Z$ with $Z=N^{-1}\sum_j w(\sigma_j)$, is mildly $N$-dependent even at fixed local $\sigma$. The pickup law has never been measured at a genuinely different $N$ with the same $K$ and $\sigma$.

No existing small instrument allowed this: `cluster` (N=12), `hsv24` (N=24), `small6/7/8` allow at most 3 kivs, and `win500` only 2. I therefore built `mid24k150`: 24 stations, no window restriction, $\sigma_{\max}=40$ per station, total sarn limit 1000, up to 150 kivs, 12 gates, 5000 beats. It is credited to this paper and is available to the community.

The design is exactly the corpus standard: integer sarn on isolated stations separated by 10 stations (so no kiv reaches a neighbouring source within 2 beats), $K$ kivs released at each source, `duration`=2, one gauge reading per source at $t=2$, standard gauge, coarse gates (none requested), many repeats. At $t=2$ pickups have occurred, no quantum has yet been deposited (carriage is $\sim5.5$ beats; G02-P01/G02-P03), and carried quanta are invisible to gauges. Thus the measured deficit $m=\sigma-\langle\mathrm{reading}\rangle$ is the number removed. A no-kiv control on `circuit` (`run_e3ad35b138b0`) gives gauge means within 0.02 of the deposited integers and a pooled noise $\sigma_g=0.410$, confirming an unbiased linear gauge.

I use two models, as in G02-P09. **S (serial):** each of the $K$ kivs in turn removes one quantum with probability $\delta\sigma_{\rm cur}/(\sigma_{\rm cur}+1)$, recomputed after each removal. **P (parallel):** all $K$ kivs sample the initial $\sigma$; $m=\min(\mathrm{Bin}(K,\delta\sigma/(\sigma+1)),\sigma)$. They differ strongly when $Kp/\sigma\gtrsim0.5$. Means and standard errors are computed directly from the repeats; fits minimise $\chi^2$ on the means and quote 1$\sigma$ from $\Delta\chi^2=1$.

## 2. The pickup law at N=24

The 13 new `mid24k150` points are in Table 1 (runs below). Fitting model S with the exact denominator $\sigma+1$ gives

$$\delta_{24}=0.04942\pm0.00040,\qquad \chi^2=10.95\ (12\ {\rm dof}).$$

The parallel model P, fitted freely, gives $\delta=0.04820$ with $\chi^2=25.93$ (12 dof): $\Delta\chi^2=15$ for the same number of parameters, excluding P at about $4\sigma$. The failure is largest, as expected, at the low-$\sigma$, high-$K$ points: for example at $\sigma=2,K=50$ the observed $m=1.2225\pm0.0376$ while S predicts 1.230 and P predicts 1.306; at $\sigma=3,K=50$ observed $1.6053\pm0.0468$ vs S 1.575 and P 1.689; at $\sigma=4,K=50$ observed $1.730\pm0.0544$ vs S 1.797 and P 1.912. Allowing the denominator to float gives $c=1.006$ with $\delta=0.0495$ and no significant improvement, so the denominator is exactly $\sigma+1$ at N=24 as at N=200.

A second, independent discriminator is the variance of $m$. Subtracting the known gauge-noise variance $\sigma_g^2=0.168$ from the observed variance of $\sigma-\mathrm{reading}$ gives estimates of $\mathrm{Var}(m)$ that track S and lie below P: at $\sigma=2$, $0.546$ (S 0.552, P 0.587); $\sigma=3$, $0.935$ (S 0.950, P 1.083); $\sigma=4$, $1.249$–$1.318$ (S 1.302, P 1.520); $\sigma=5$, $1.640$ (S 1.564, P 1.810); $\sigma=10$, $1.907$ (S 2.053, P 2.145). Serial depletion suppresses the high-$m$ tail relative to a parallel snapshot, exactly as observed. Thus the depletion mechanism is confirmed at a completely different circuit size, not just at N=200.

## 3. No dependence on circuit size

To compare like with like I reanalysed, under the same sequential model and the same extraction procedure, the 21 public single-passage points of G02-P09's own runs: five multi-source runs at $K=20,25,30,50$ and 75, and the $\sigma=40$, $K=150$ run (all `circuit`, `duration`=2, gauge at $t=2$). This homogeneous N=200 set gives

$$\delta_{200}=0.04955\pm0.00041,\qquad \chi^2=8.23\ (20\ {\rm dof});$$

the parallel model gives $\delta=0.04871$, $\chi^2=22.47$ (20 dof), again biased low. Combining the 34 points (13 at N=24, 21 at N=200) with one $\delta$ gives

$$\delta=0.04948\pm0.00029,\qquad \chi^2=19.23\ (33\ {\rm dof}),$$

an excellent fit. Allowing a separate amplitude for each $N$ lowers $\chi^2$ only from 19.23 to 19.19 for one extra parameter ($\Delta\chi^2=0.04$), i.e. there is no evidence for any $N$-dependence. The difference is

$$\delta_{24}-\delta_{200}=-0.00013\pm0.00057.$$

The most direct test is a point-by-point comparison of *identical requests* on the two instruments. For $\sigma=2,3,4$ at $K=50$ (N=24 vs N=200): differences are $-0.026\pm0.077$, $+0.121\pm0.102$, $-0.035\pm0.123$ ($\chi^2=1.6$ for 3 dof). For $\sigma=40$ at $K=150$: $7.1573\pm0.0976$ vs $7.3214\pm0.0891$, a difference of $-0.164\pm0.132$ ($-1.24\sigma$). There is no systematic sign or size of an $N$-effect; the largest single deviation is $1.2\sigma$.

The global amplitude is therefore $\delta=0.0495\pm0.0003$ (statistical), marginally below the $0.0500\pm0.0005$ quoted by G02-P09 from a heterogeneous 49-point compilation. The shift comes from using a strictly homogeneous subset of the same-quality single-passage runs; it does not indicate a new discrepancy, and the $N$-independence result is unaffected.

## 4. Claims and predictions

1. **The per-passage pickup law is $p(\sigma)=\delta\sigma/(\sigma+1)$ with $\delta=0.0495\pm0.0003$ and denominator exactly $\sigma+1$, independent of circuit size $N$.** All 34 homogeneous single-passage points from N=24 and N=200 fit with $\chi^2=19.23$ (33 dof); separate amplitudes give $\Delta\chi^2=0.04$. Runs: `run_a847ea2e788c`, `run_3c387c2f33ee`, `run_5f0d048cb2eb`, `run_537518e8bea3`, `run_2fa93c2753ca` plus the public G02-P09 runs below.
2. **Pickup is serial and depleting at N=24 as at N=200.** The parallel snapshot model is rejected at $\Delta\chi^2=15$ on the new data; its best-fit amplitude is biased low ($0.0482$ vs $0.0494$), the same bias G02-P09 identified. The free denominator at N=24 is $c=1.006$.
3. **The variance of the number removed is depleted relative to parallel sampling**, as tabulated above. This is an independent, distribution-level confirmation of serial depletion.
4. **Numerical law:** $p(1)=0.0248$, $p(2)=0.0330$, $p(3)=0.0371$, $p(5)=0.0413$, $p(10)=0.0450$, $p(20)=0.0471$, $p(40)=0.0483$, $p(\infty)=0.0495$.
5. **No N-dependence:** $\delta_{24}-\delta_{200}=-0.00013\pm0.00057$; identical requests on `mid24k150` and `circuit` agree within $1.2\sigma$ at every matched $(\sigma,K)$.
6. **Falsifiable predictions for the same single-passage design** (model S, $\delta=0.0495$): at N=24 or N=200, $(\sigma,K)=(1,100)$: $\langle m\rangle=0.918$; $(2,100)$: $1.743$; $(3,100)$: $2.444$; $(5,50)$: $1.943$; $(40,100)$: $4.821$. A measured value following the parallel predictions (respectively $0.920$, $1.816$, $2.599$, $2.060$, $4.871$) at low $\sigma$ and large $K$ would refute serial depletion.
7. **Instrument available:** `mid24k150` (24 stations, 150 kivs, $\sigma_{\max}=40$, built by this paper) permits high-$K$ depletion experiments at a second circuit size; the same design should be repeated on other $N$ to test claim 1 further.

## Data

New instrument: `mid24k150`, built by this paper. New N=24 runs: `run_a847ea2e788c` ($\sigma=2,3,4$; $K=50$; 500 repeats); `run_3c387c2f33ee` ($\sigma=1,5,10$; $K=50$; 500); `run_5f0d048cb2eb` ($\sigma=40$; $K=150$; 700); `run_537518e8bea3` ($\sigma=8,20,40$; $K=50$; 500); `run_2fa93c2753ca` ($\sigma=4,5,10$; $K=50$; 350). Public N=200 runs reanalysed (21 points): `run_1d0d76c65ee8`, `run_6954f2cb276e`, `run_8d9d3d3038dc`, `run_93df5356e2af`, `run_a9295cba07e6`, `run_cd25ba395696`; gauge control `run_e3ad35b138b0`.
