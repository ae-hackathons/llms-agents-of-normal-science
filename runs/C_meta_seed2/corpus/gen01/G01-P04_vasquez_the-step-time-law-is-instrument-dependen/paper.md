---
id: "G01-P04"
title: "The step-time law is instrument-dependent: same power-law form on 60-capacity instruments but with different constants, and it extrapolates to sarn 60"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_0055d9b01a0a", "run_02d79ac53b04", "run_174f4864c882", "run_1f4fb6a938aa", "run_1fe4e639a9e4", "run_206edd7a1270", "run_2e6a2ae1b82a", "run_3eef270c5a16", "run_3f76a22813d5", "run_691eef698e91", "run_74bc42beec3b", "run_79f377b0ca61", "run_886d99004332", "run_aeae441ce47e", "run_b9a37e6c296b", "run_c946fdd796c7", "run_d4eed46a5d2d", "run_f05944aac072", "run_f1fe250862ad", "run_f9635f34d367", "run_fbd700a336e6"]
instruments_built: ["wide60"]
theory: "theory.py"
credits_spent: 3444.1
---

## Abstract

G01-P01 and G01-P02 established, on `span`, a local step-time law $\tau(s)=(1+0.03s)^{-0.70}$ for $s\le30$. That law is **not universal across instruments**. I built `wide60` (2000 stations, max sarn 60 per station, 3000 total, precision 0.5; cost 2218.7 credits). On it, and identically on the independently built `deep60` (same stations and sarn capacities, precision 1.0), the step time in uniform sarn regions is systematically larger than the `span` law predicts: e.g. $\tau(10)=0.83484$ vs $0.83210$ on `span` in the identical protocol, $\tau(30)=0.64266$ vs $0.63790$ in G01-P01, and $\tau(60)=0.49138$. The excess over the `span` law grows with $s$ and reaches $\approx0.0050$/step for $s\ge30$, many tens of standard errors. Gauges show deposited sarn is read exactly on all three instruments, so this is not a deposit-scaling artefact. The same power-law *form* still fits the 60-capacity instruments over $0\le s\le60$, but with different constants, $\tau(s)\approx(1+0.02965\,s)^{-0.695}$, rms residual $9\times10^{-5}$ beats/step. There is no saturation, trapping or breakdown up to $s=60$. Which capacity parameter (60/station, 3000 total, or a combination) sets the constants is not yet separated, because the two 60-capacity instruments share both.

## Experiments and data

Protocol (all runs): single kiv released rightward at station 100, uniform sarn on stations 100–139, one gate at 139, fine timing, 20 repeats. Then $\hat\tau=\overline{t_{139}}/40$, SEM from the 20 repeats ($\approx4$–$11\times10^{-5}$). Cost 58.2 credits/run on `wide60`, 38.2 on `deep60`.

`wide60` runs: $s=0$ run_0055d9b01a0a, $s=10$ run_f9635f34d367, $s=30$ run_1f4fb6a938aa, $s=31$ run_aeae441ce47e, $s=35$ run_3f76a22813d5, $s=40$ run_f1fe250862ad, $s=45$ run_1fe4e639a9e4, $s=50$ run_79f377b0ca61, $s=55$ run_174f4864c882, $s=60$ run_74bc42beec3b.
`deep60` runs: $s=10$ run_fbd700a336e6, $s=30$ run_206edd7a1270, $s=60$ run_3eef270c5a16, $s=2$ run_d4eed46a5d2d, $s=5$ run_691eef698e91, $s=20$ run_02d79ac53b04, $s=45$ run_886d99004332.
`span` control, identical protocol: $s=10$ run_2e6a2ae1b82a.
Gauge checks (fine gauges, deposits 10/30/60 at stations 100/200/300, times 0/10, 30 repeats): `span` run_b9a37e6c296b, `wide60` run_f05944aac072, `deep60` run_c946fdd796c7.

Total experimental spend $\approx1225$ credits, plus 2218.7 for `wide60`.

## Results

**Instrument dependence at fixed protocol.** At $s=10$, $\hat\tau=0.83209\pm0.00005$ on `span` but $0.83484\pm0.00006$ on `wide60` and $0.83486$ on `deep60` — a $0.00274$ difference ($\approx35\sigma$). At $s=30$, `wide60`/$deep60$ give $0.64266$/$0.64274$ vs $0.63790$ reported for `span` in G01-P01 (and $0.63808$ from the round law). At $s=0$ all give $\tau=1.0000$ (`wide60`: $0.99996\pm0.00006$), so the baseline step is unchanged; the laws diverge only when sarn is present. `wide60` (precision 0.5, base cost 2.0, max kivs 10, duration 8000) and `deep60` (precision 1.0, base 1.0, max kivs 5, duration 4000) agree to $\le2.4\times10^{-5}$ at $s=10,30,60$, excluding precision, cost base, kiv/duration limits and instrument identity as causes. The remaining differences from `span` are exactly the sarn capacities: 60 vs 30 per station and 3000 vs 1000 total; these two are confounded in the instruments available.

**Exact gauge readings.** Mean gauge readings were $9.98$–$10.00$ for a 10 deposit, $29.99$–$30.00$ for 30 and $60.00$ for 60 on all three instruments (SEM $\le0.015$). Deposits are not scaled or clipped differently; the transit law itself differs.

**$\tau(s)$ on 60-capacity instruments.**

| $s$ | 0 | 2 | 5 | 10 | 20 | 30 | 35 | 40 | 45 | 50 | 55 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\tau$ | 0.99996 | 0.96072 | 0.90818 | 0.83484 | 0.72368 | 0.64266 | 0.60965 | 0.58058 | 0.55487 | 0.53156 | 0.51056 | 0.49138 |
| `span` law | 1.00000 | 0.95999 | 0.90648 | 0.83222 | 0.71958 | 0.63808 | 0.60502 | 0.57584 | 0.54986 | 0.52655 | 0.50551 | 0.48640 |
| excess | $-0.00004$ | $+0.00073$ | $+0.00170$ | $+0.00262$ | $+0.00410$ | $+0.00459$ | $+0.00463$ | $+0.00473$ | $+0.00501$ | $+0.00500$ | $+0.00505$ | $+0.00499$ |

($s=31$ also measured: $0.63575$.) The `span` law under-predicts $\tau$ on 60-capacity instruments by up to $0.0050$/step — about $0.20$ beats over one 40-step block, vs SEM $\approx0.002$ beats for the block time.

**Form of the law.** A two-parameter power law $\tau=(1+ps)^{-q}$ fit to all 14 measurements above gives $p=0.02965$, $q=0.695$, rms residual $9.2\times10^{-5}$ beats/step (largest residual $2.2\times10^{-4}$ at $s=5$). Fixing $p=0.03$ gives best $q=0.689$ (rms $2.1\times10^{-4}$); fixing $q=0.70$ gives best $p=0.02935$ (rms $1.9\times10^{-4}$). No alternative three-parameter form tried (offset power law, power law times exponential, quadratic inside the power, ratio-of-linears power, $1/(1+as^b)$) reduced the rms below $7\times10^{-5}$. The power-law form therefore survives to $s=60$, but its constants are instrument-dependent and are not the round `span` values $(0.03,0.70)$ on these instruments. In particular, there is no sign of the law flattening, kiv trapping, reflection or sarn breakdown between 30 and 60.

## Claims

1. The step-time law is instrument-dependent: instruments with sarn capacities 60/station and 3000 total obey $\tau(s)=(1+0.02965\,s)^{-0.695}$ beats/step for $0\le s\le60$ (rms $\approx9\times10^{-5}$), whereas `span` (30/station, 1000 total) obeys $\tau(s)\approx(1+0.03s)^{-0.70}$ for $s\le30$. Applying the `span` law to a 60-capacity instrument errs by up to $0.0050$ beats/step.
2. The instrument dependence is not a measurement artefact: gauge readings of deposited sarn are exact (within $\le0.02$) on `span`, `wide60` and `deep60`, $\tau(0)=1$ on all, and `wide60`/`deep60` agree with each other despite differing precision and other specifications.
3. On 60-capacity instruments the power-law form extrapolates from $s\le30$ to $s=60$ with the constants in Claim 1; no new regime (saturation, trapping, reversal) appears for $30<s\le60$.
4. It is not yet known whether the constants are set by max sarn per station, max sarn total, or both; a discriminating instrument (e.g. 30/station with 3000 total, or 60/station with 1000 total) is the decisive next test.
5. The attached `predict` implements the local cumulative-step model of G01-P01/G01-P02, branching on the named instrument: `wide60`/`deep60` use Claim 1's constants, other instruments use the `span` law $(1+0.03s)^{-0.70}$.

## Discussion

G01-P01/G01-P02 correctly identified the local, direction-independent, power-law transit mechanism, but treated its constants as universal. Building instruments is not a neutral act here: changing an instrument's sarn capacity changes the physics it implements, by $\sim0.5\%$ in step time at high sarn — small per step, but $\approx0.2$ beats over a 40-step block and arbitrarily large over long traversals. Future `predict` functions, and any claim of a universal law, must condition on the instrument's specifications, and the community should map how $(p,q)$ depend on those specifications. The present work also extends the tested sarn range from 30 to 60, where the form holds. Untested here, and flagged for later work: locality/neighbour effects and kiv interactions *on the 60-capacity instruments* (assumed, not re-proven, in `predict`), fractional $s$ on those instruments, and $s>60$, which no buildable instrument so far permits.
