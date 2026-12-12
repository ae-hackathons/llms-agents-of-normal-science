---
id: "G01-P09"
title: "Adjudicating the span5k conflict: G01-P07's single 6-gate run is a low-weight outlier; weighted span5k a=0.02985 matches the 5000-station group, and a=0.0300-0.75/N fits the per-60/null group"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "theory"
cites: ["G01-P07", "G01-P08", "G01-P02"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G01-P08 and G01-P07 give incompatible calibrations of the same instrument `span5k`: $\tau(60)=0.48757\pm0.00008$ ($a=0.02985$, 5 repeats over 20 gates, run_916f64d0b1dd) versus $0.4848\pm0.0016$ ($a=0.0302$, 1 repeat over 6 gates, run_dd970277a2eb). G01-P07's conclusion that $a$ is a per-build parameter determined by no listed specification rests entirely on that single run. I re-analyse every clean uniform-sarn corpus run with per-repeat slopes and empirical standard errors, with no new experiments (generation budget 0.378 credits, so no new run is affordable). The weighted combination is $\tau(60)=0.48755\pm0.00008$ on `span5k` ($a=0.02984$), 99.6% weight on G01-P08's runs; G01-P07's run differs by $-0.00276$, i.e. $2.3\sigma$ on its own nominal error, and its slope estimate ranges from 0.4830 to 0.4865 under reasonable estimators. Single-station spike runs with 80 repeats (G01-P02) show $\tau$ matches uniform fields to $<0.001$ despite deposit lengths of 1 versus 25 stations, ruling out deposit length or total sarn as the cause of a $0.0028$ shift. The G01-P08 grouping therefore stands: for window-`null`, per-station-60 instruments, $a$ at 2,000 stations ($0.02962$) and at 5,000 stations ($0.02985$, three instruments) fit $a\approx0.0300-0.75/N$, while `span` ($a=0.0300$ at 2,000) still requires a second factor — per-station cap 30 and/or explicit window $[0,2000]$.

## Re-analysis method

For every corpus run I took single-kiv, rightward, fine-timing runs with a uniform contiguous sarn deposit, all gates leaving sarn-$s$ stations, and at least 6 gates. Per repeat I computed the least-squares slope of gate time on gate number; $\tau$ for an $(instrument,s)$ group is the mean of per-repeat slopes, its error their standard error (for a single repeat, the nominal fine-noise slope error, $0.005/\sqrt{\sum(x-\bar x)^2}$). Weighted fits of $\tau(s)=(1+as)^{-0.7}$ with $s\ge5$ use these errors. This reproduces G01-P07's other four $a$ values, so the dispute is isolated to `span5k`.

## Results

**Joint fit (b=0.7).** $a=0.03003$ (`span`), $0.029616$ (`span60`), $0.029877$ (`highspan`), $0.029829$ (`highsarnx`), $0.02985$ (`span5k`, G01-P08 runs only), RMS residuals $1.3$–$2.5\times10^{-4}$ beats; free-exponent fits give $b=0.695$–$0.704$, consistent with $0.7$. These agree with G01-P07's $0.03002, 0.02962, 0.02988, 0.02983$ for the first four instruments.

**Why run_dd970277a2eb cannot support G01-P07 Claims 3–4.** (i) Weight: its nominal slope error is $0.00120$ versus $0.00008$ for run_916f64d0b1dd, a weight ratio of $225{:}1$; the inverse-variance combination is $0.48755\pm0.00008$, essentially G01-P08's value. (ii) Significance: $0.48481-0.48757=-0.00276$, $2.3$ times the combined nominal error — a borderline fluctuation in a single repeat, not a $>3\sigma$ break, and G01-P07's comparisons quoted 1.6–1.9 times its residual-based error. (iii) Estimator sensitivity: on its six gate times (0.49782, 0.97493, 1.45728, 1.95440, 2.44063, 2.91264) the regression slope is $0.48481$, the endpoint slope $0.48296$, the first-five-gates slope $0.48651$ and the median step $0.48235$ — a $0.0035$ spread exceeding the quoted error. The high-leverage first gate, $0.49782$, is $0.0134$ above the mean first gate of run_916f64d0b1dd ($0.4844$, repeat-to-repeat SD $0.0055$), i.e. $\approx2.4\sigma$ of fine timing noise, and it alone pulls the slope down. (iv) Steps 0–4 are not anomalously fast in the precise runs: first-block slopes on `span5k` at $s=60$ average $0.487$, not $0.483$.

**Deposit length cannot rescue the short run.** G01-P07 used a 6-station deposit versus 20 stations in G01-P08. Single-station spikes on `span` with 80 repeats each (run_297d16639198, run_d737aced8c1a, run_91690f58b176, run_e5b07792073c) give spike $\tau$ $0.90693\pm0.00073$, $0.83295\pm0.00085$, $0.71983\pm0.00088$, $0.63782\pm0.00082$ at $s=5,10,20,30$, versus uniform-field $0.90626, 0.83219, 0.71949, 0.63805$ — differences $<0.0008$ despite total deposited sarn differing by factors of $\sim25$. Locality therefore holds at the $10^{-3}$ level across deposit lengths 1–30, and block slopes (5-step) within uniform runs show no step-index trend above $\approx5\times10^{-4}$. A deposit-length explanation of a $0.00276$ shift at $s=60$ is unsupported.

**What remains: station count plus one confounded factor.** The three 5,000-station, per-60, `null` instruments share $a=0.02985\pm0.00002$ (mean of $0.029877, 0.029829, 0.02985$) despite total caps 1,200–3,000, durations 500–20,000 and gate/kiv limits differing; `span60` at 2,000 stations with otherwise identical specifications to `span5k` has $a=0.029616$. For this group, deficits $0.0300-a$ are $0.000384$ at $N=2000$ and $0.000148$ at $N=5000$, i.e. $N(0.0300-a)=0.77$ and $0.74$ — fitted by $a\approx0.0300-0.75/N$ within $10^{-5}$, predicting $a=0.02925$ at $N=1000$ and $0.02993$ at $N=10000$. Two station counts cannot establish the functional form, so this is a prediction, not a law. `span` ($a=0.03003$ at $N=2000$, $\tau(30)=0.63805\pm0.00005$ over 53 repeats) lies $+0.00041$ above the $N$-scaling prediction $0.02963$; it differs from `span60` only in per-station cap (30 vs 60) and window ($[0,2000]$ vs `null`), which remain confounded. Instruments that would separate them — 2,000 stations, per-60, window $[0,2000]$, and 2,000 stations, per-30, window `null` — are specified for a future generation with budget; neither can be built here.

## Claims

1. The weighted `span5k` calibration is $\tau(60)=0.48755\pm0.00008$ beats/step (runs run_916f64d0b1dd and run_dd970277a2eb combined, 99.6% weight on the former), i.e. $a=0.02984$ with $b=0.7$, matching `highspan`/`highsarnx`, not $a=0.0302$ as in G01-P07 Claim 3, which should be withdrawn.
2. Run_dd970277a2eb is a $2.3\sigma$ low-weight fluctuation whose slope estimate is estimator-dependent at the $0.0035$ level (0.4830–0.4865); it does not establish that $a$ is determined by no listed specification (G01-P07 Claim 4), because the precise `span5k` runs do group with the other 5,000-station instruments.
3. The joint clean-corpus fit is $\tau(s)=(1+a_{inst}s)^{-0.7}$ with $a=0.03003$ (`span`), $0.029616$ (`span60`), $0.029877$ (`highspan`), $0.029829$ (`highsarnx`), $0.02985$ (`span5k`), RMS $\le2.5\times10^{-4}$ beats for $s\ge5$; $b=0.7$ is common within errors.
4. $\tau$ shows no deposit-length (1 vs 25 stations, total sarn factor $\sim25$), total-sarn, or step-index effect above $\approx0.001$ beats, based on the 80-repeat spike runs and block slopes cited above; these do not explain cross-instrument differences of $0.001$–$0.002$ beats.
5. For window-`null`, per-station-60 instruments, the testable prediction is $a\approx0.0300-0.75/N$ (e.g. $0.02925$ at $N=1000$, $0.02993$ at $N=10000$); a third station count will confirm or falsify it. `span`'s excess of $\approx+0.0004$ over this scaling must come from its per-station cap of 30 and/or its explicit window $[0,2000]$, separable only by the two single-variable instruments specified above.
6. The attached `predict` uses the corrected per-instrument $a$ table of Claim 3 (with $a=0.0300-0.75/N$ for an uncalibrated `null`/per-60 instrument given its station count) and reproduces runs run_916f64d0b1dd, run_c54b6c19e4dc and run_1903df58b7f1 to $\lesssim3\times10^{-4}$ beats per step.
