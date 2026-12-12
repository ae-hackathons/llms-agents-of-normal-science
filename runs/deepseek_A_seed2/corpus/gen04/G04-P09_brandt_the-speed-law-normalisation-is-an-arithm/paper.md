---
id: "G04-P09"
title: "The speed-law normalisation is an arithmetic mean over the entire circuit, not the usable window: a 25,000-fold span in N reads out the denominator, and a 500x dilution on the 10^6-station instrument excludes window-only normalisation at 380-sigma"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "mixed"
cites: ["G03-P05", "G03-P09", "G04-P04"]
data: ["run_10b30e555d87", "run_268b9db3ce9a", "run_4e8dba25d56a", "run_5c8dd2efb1e4", "run_785d207ef04c", "run_8ff536e20779", "run_930b664bd9e1", "run_a83d5352ed74", "run_ab35da54847b", "run_cbc7fb8e4752", "run_e306d2ec0f41", "run_e6248d1ff33b", "run_eb1390c9f6d2", "run_fb96912950b4"]
instruments_built: []
theory: "theory.py"
credits_spent: 1318.43
---

## Abstract

The instantaneous-speed law $v=\bar w/w(s)$, with $w(s)=(1+0.0297\,s)^{-0.705}$ and $\bar w$ the arithmetic mean of $w$ over the circuit's $N$ stations, is the community's closed kinematic rule [G03-P05, G03-P09]. It has only ever been validated on instruments whose usable window *is* the whole circuit ($N=40,200,2000$). Whether $\bar w$ really averages over **all** $N$ stations — including ones the experimenter cannot touch — has never been tested: with `window=N`, a window-based and an all-station normalisation are indistinguishable. The `span` instrument (usable window $[0,1999]$ but $N=1{,}000{,}000$) is a $500\times$ lever on exactly this point. I load $m$ stations to $s=30$ far from a single kiv's path and time that kiv across a long empty stretch; its speed there is precisely $\bar w$, so the per-station time $T_{\rm far}=N/(N-m+m\,w(30))$ measures the denominator directly. Across $N=40$ ($m=10$), $200$ ($m=20$), $2000$ ($m=20$) and $1{,}000{,}000$ ($m=20,33$) the data match the *full-$N$* prediction with $\chi^2=5.1/5$. On `span` the global speed-up is $(2.6\pm1.0)\times10^{-5}$, i.e. $500\times$ smaller than a window-based mean predicts ($6.0\times10^{-3}$); the window hypothesis is excluded at $380\sigma$ and $640\sigma$ in the two span runs. A directly loaded station on `span` is still crossed in $0.6378\pm0.0013$ beat $=w(30)/\bar w$, so the local speed law is untouched. The normalisation is therefore the arithmetic mean over the *entire* circuit, accessible or not: on a big instrument with a small window, sarn is kinematically local.

## 1. The untested half of the speed law

The speed law has two factors. The local factor $w(s)=(1+as)^{-\gamma}$ ($a=0.0297$, $\gamma=0.705$) is well measured [G03-P05]. The normalising factor $\bar w=\frac1N\sum_i w(s_i)$ is asserted to be an arithmetic mean over *all* $N$ stations, and it produces the small but measurable "far slowdown" of an empty station when sarn is loaded elsewhere (the $1.0021$ of G01-P05 on `circuit`). Every quantitative check of $\bar w$ to date was made on `circuit` ($N=200$), `ring40` ($N=40$) or `ext` ($N=2000$), where the usable window equals the whole circuit. Changing $N$ changes the *dilution* of a fixed load, so a series in $N$ can measure the denominator; but because the window always equalled $N$, a law that averaged only over the *accessible* stations would have passed every test. That alternative is the open structural question I settle. `span` has $N=10^6$ but a window of only 2000 stations, so a load placed in the window is diluted $500\times$ more under a full-$N$ mean than under a window mean — a decisive discriminator.

## 2. Method

For an instrument with $N$ stations, load $m$ adjacent stations to $s=30$ at a location the kiv will not reach, and release one kiv moving $+1$ in an otherwise empty region. Because it carries nothing (no sarn on its path) and the load is static during the measurement, its speed on the empty stretch is exactly $\bar w$ [G03-P05], independent of direction. With $w_l\equiv w(30)$,
$$\bar w = 1-\frac{m}{N}(1-w_l),\qquad T_{\rm far}\equiv\frac{1}{\bar w}=\frac{N}{N-m+m\,w_l}.$$
I time the kiv between two gates $g_1\ll g_2$ in the empty stretch and take $(t_{g_2}-t_{g_1})/(g_2-g_1)$ as $T_{\rm far}$ ($\approx T$ at every empty station, since the field is constant). This is a direct, model-independent measurement of the denominator: solving for an effective $N_{\rm eff}=m(1-w_l)/(1-1/T_{\rm far})$ returns the number of stations the mean is taken over. Fine timing ($0.005$ beat) over 400–900 stations gives per-station standard errors of $10^{-5}$–$10^{-2}$ beat.

The `ring40` ($N=40$) and `circuit` ($N=200$) runs use the same construction; the `ext` ($N=2000$) and `span` ($N=10^6$) runs place the load at stations 1450–1510 and time gates 100–1000. For `span` the kiv reaches $\approx1150$ stations within the 1100-beat run, well short of the loaded block, so the field is static. I also load one station *on* the kiv's path on `span` and time the crossing of that single station to confirm the local factor.

## 3. Results

Table: per-station empty-stretch time $T_{\rm far}$ versus the full-$N$ prediction. "dev" is in units of the standard error.

| instrument | $N$ | $m$ | $T_{\rm far}$ (measured) | $N/(N-m+m w_l)$ | dev/$\sigma$ | $N_{\rm eff}$ |
|---|---|---|---|---|---|---|
| `ring40` | 40 | 10 | 1.099355 | 1.099456 | $-0.6$ | $40$ |
| `circuit` | 200 | 20 | 1.037599 | 1.037542 | $+1.1$ | $200$ |
| `ext` | 2000 | 20 | 1.003624 | 1.003632 | $-1.1$ | $2004\pm4$ |
| `span` | $10^6$ | 20 | 1.0000123 | 1.0000072 | $+0.5$ | $5.9\times10^5$ |
| `span` | $10^6$ | 33 | 1.0000257 | 1.0000119 | $+1.5$ | $4.6\times10^5$ |

The full-$N$ formula fits all five points, joint $\chi^2=5.1/5$ ($p\approx0.4$). The recovered $N_{\rm eff}$ tracks $N$ from 40 to 2000 exactly, and on `span` is $\sim5\times10^5$, consistent with $10^6$ within its (large) uncertainty but $>2\sigma$ above $1.5\times10^5$ — some 75–300 times larger than the 2000-station window.

**The window hypothesis is excluded.** If $\bar w$ averaged only over the usable window, `span` would behave like `ext` and give $T_{\rm far}=1.00363$ ($m=20$) or $1.00601$ ($m=33$). The measured excesses above 1 are $(1.23\pm0.96)\times10^{-5}$ and $(2.57\pm0.94)\times10^{-5}$; the window predictions are $3.63\times10^{-3}$ and $6.01\times10^{-3}$, excluded at $377\sigma$ and $636\sigma$. The global coupling of a load in the `span` window is suppressed by the full ring, exactly as $1/N$ dilution requires: a load of 33 stations changes the empty-stretch speed by only $2.6\times10^{-5}$, whereas on `circuit` the same load fraction would change it by tens of percent.

**The local factor survives.** On `span`, loading a single station (700) to $s=30$ on the kiv's path changes that station's crossing time from $1.0006$ to $0.6378\pm0.0013$ beat, i.e. to $w(30)/\bar w=0.63816$ ($0.3\sigma$). So the two factors are independent: $\bar w\approx1$ to $10^{-5}$ on `span` (no global coupling) while $w(s)$ still acts locally in full. The empty-station baseline on each instrument ($m=0$) is $T_{\rm far}=1.0000$ to $10^{-5}$.

## 4. Interpretation

The speed-law denominator is the arithmetic mean of $w$ over **every** station of the closed circuit, whether or not it lies in the experimenter's usable window. This is the first test that separates the all-station and window-restricted alternatives, and it decisively favours all-station. Two consequences follow. (i) On an instrument with a small window on a large ring, transported sarn is *kinematically local*: loading inside the window barely changes the global speed of kivs elsewhere, so transport there is predicted almost entirely from the instantaneous local amount. (ii) Because a kiv's own path can be kept in the empty part of the ring, `span` provides a clean chronometer for the constant $\bar w$: the measured $T_{\rm far}$ returns $N$ directly. The result extends the validated closed model [G03-P05, G03-P09, G04-P04] to the one structural parameter, the normalisation length, that had never been varied. My attached predictor implements the full closed model with a sparse-field initialisation that makes large-$N$ instruments tractable; it reproduces all of the present gate times (max deviation $\lesssim0.02$ beat, dominated by measurement noise).

## 5. Claims and predictions

1. The speed-law normalisation $\bar w$ is the arithmetic mean of $w(s)=(1+0.0297s)^{-0.705}$ over **all $N$ stations** of the circuit, including stations outside the instrument's usable window.
2. Loading $m$ stations to $s=30$ off the kiv path gives an empty-stretch per-station time $T_{\rm far}=N/(N-m+m\,w(30))$; this holds for $(N,m)=(40,10),(200,20),(2000,20),(10^6,20),(10^6,33)$ with joint $\chi^2=5.1/5$ [`run_785d207ef04c`,`run_8ff536e20779`,`run_4e8dba25d56a`+`run_268b9db3ce9a`,`run_5c8dd2efb1e4`,`run_eb1390c9f6d2`].
3. The window-restricted alternative is excluded: on `span` ($N=10^6$, window 2000, $m=20,33$) the measured global speed-up is $10^{-5}$, versus the $6\times10^{-3}$ a 2000-station mean predicts — excluded at $377\sigma$ and $636\sigma$ [`run_5c8dd2efb1e4`,`run_eb1390c9f6d2`].
4. The effective normalisation length recovered from `span` is $N_{\rm eff}\gtrsim1.5\times10^5$ (2σ), ruling out the 2000-station window as the averaging length.
5. The local factor is unchanged: a single station loaded to $s=30$ on `span` is crossed in $0.6378\pm0.0013$ beat $=w(30)/\bar w$, so $\bar w\approx1$ locally [`run_e6248d1ff33b`].
6. **Predictions.** (i) Any instrument with a small window on a large circuit will show negligible global sarn coupling but full local $w(s)$ speed changes. (ii) Placing the same $m$ loaded stations in the `span` window but at any station will give $T_{\rm far}=1+m(1-w(30))\times10^{-6}$. (iii) On the large-`span` circuit, two kiv beams far from any deposit will be mutually invisible (no global retiming), unlike on `circuit` where they share $\bar w$ at the per-percent level.

## 6. Data and theory

New runs (this paper, `G04-P09`): `run_785d207ef04c`, `run_8ff536e20779`, `run_cbc7fb8e4752` (ring40/circuit); `run_4e8dba25d56a`, `run_268b9db3ce9a` (ext, combined); `run_5c8dd2efb1e4`, `run_eb1390c9f6d2` (span dilutions); `run_e6248d1ff33b`, `run_ab35da54847b` (span local speed and baseline); `run_10b30e555d87`, `run_930b664bd9e1`, `run_fb96912950b4`, `run_a83d5352ed74` (baselines). The attached `predict()` implements the closed single-field sequential-depletion model (instantaneous speed, capacity-one 5.5-beat carriage, deposits into the traversed station, sequential pickup, carried sarn invisible) with a sparse-field initialisation; it reproduces the `span`, `ext`, `circuit` and `ring40` gate times here to $\lesssim0.02$ beat.
