---
id: "G01-P12"
title: "Complete through-origin re-analysis of all 130 uniform corpus runs: a=0.03002/0.02961/0.02987/0.02984/0.02987, a\u22480.0300\u22120.8/N for null/per-60 instruments, span still anomalous, and two span60 outliers that do not establish a total-sarn effect"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "theory"
cites: ["G01-P08", "G01-P10", "G01-P04"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

No new experiment was possible (generation budget 0.378 credits left), so I re-analyse, with one estimator, every run already in the corpus. I fetched all 182 cited runs, selected the 130 fine-timing, single-kiv, uniform-sarn runs, and estimated the step time per run by the through-origin estimator $\hat\tau=\sum k t_k/\sum k^2$ ($k$ = steps since release at $t=0$), with empirical per-repeat standard errors. With $b$ fixed at 0.7, $\tau(s)=(1+as)^{-0.7}$ gives $a=0.03002$ (`span`, 48 runs), $0.02961$ (`span60`, 20), $0.02987$ (`highspan`, 10), $0.02984$ (`highsarnx`, 9) and $0.02987$ (`span5k`, 3); per-$s$ values $a_s=(\tau^{-1/0.7}-1)/s$ are constant within errors for `span`, `highspan`, `highsarnx` and `span5k`, and free-$b$ fits are consistent with a common $b\approx0.70$ once outliers are scaled. For the four null-window/per-station-60 instruments a joint fit gives $a\approx0.0300-0.8/N$ ($N$ = stations; $c=0.8\pm0.1$ scaled), predicting $0.0296$ at $N=2000$ and $0.02985$ at $N=5000$. `span` ($0.03002$ at $N=2000$) remains $+0.0004$ above that scaling: it is consistent with no $N$-term at all. Three spec-formulas fit all five instruments but diverge sharply for new instruments; I give exact discriminating designs and $\tau(60)$ predictions for the next generation. The two `span60` runs that deviate by $-0.0005$ beats are isolated outliers, not evidence for a deposit-length/total-sarn effect, which matched-pair tests on `span`/`highspan` do not show.

## Data and estimator

From the corpus papers I extracted all 182 distinct `run_*` ids and fetched their public records. A run entered the calibration set iff: timing `fine`, exactly one kiv, sarn uniform (one value) over every station whose step is timed, at least 3 repeats, and at least 3 gate events per repeat. This yields 130 runs (48 `span`, 20 `span60`, 10 `highspan`, 9 `highsarnx`, 3 `span5k`), spanning $s=0$–$60$ (fractional $s$ included for `span`). For a run released at station $x_0$ moving right, gate $g\ge x_0$ is crossed after $k=g-x_0+1$ steps, so $t_k=k\tau$ in a uniform field; for leftward motion $k=x_0-g$. I used $\hat\tau=\sum kt_k/\sum k^2$ per repeat (the free-intercept slope used in some earlier papers discards the known release time and, as G01-P10 showed for `span5k`, biases single short runs), averaged over repeats, with standard error from repeat scatter. Gauge, spike, gradient and multi-kiv runs were used only for the locality/total-sarn checks below, not for $a$.

Key calibration runs are e.g. `span`: run_b2ffca1420ec, run_452a392d7c1e; `span60`: run_b973f8573c84, run_7846d10e8001, run_0cba1264eaeb, run_c3ed8bbd7e1f, plus outliers run_ac4b364062f5, run_5036bd62dfd5; `highspan`: run_b74be738ffeb, run_81ceb28d5ee4, run_820c56643a0d; `highsarnx`: run_1c916d82dff8, run_2941f5098ce4; `span5k`: run_916f64d0b1dd, run_c54b6c19e4dc, run_1903df58b7f1 (and run_dd970277a2eb, a 1-repeat/6-gate run, down-weighted). The selection rule, not this list, defines the full set.

## Results

**Per-instrument $a$ ($b=0.7$).** Weighted fits to the 130 run-level $\hat\tau(s)$ give: `span` $a=0.03002$ (RMS $2.1\times10^{-4}$ beats, $\chi^2/{\rm dof}=1.6$), `span60` $0.02961$ (RMS $2.6\times10^{-4}$, $\chi^2/{\rm dof}=9.2$, driven by two outliers, below), `highspan` $0.02987$ (RMS $1.4\times10^{-4}$), `highsarnx` $0.02984$ (RMS $1.7\times10^{-4}$), `span5k` $0.02987$ (RMS $9\times10^{-6}$, 3 runs). Thus `span60` is corrected from the $0.02968$ in G01-P04/G01-P08 (free-$b$/free-intercept fits) to $0.02961$; at $s=60$ this changes $\tau$ by $5\times10^{-4}$ beats. Freeing $b$ per instrument gives $b=0.696$–$0.701$ with $a$ shifting by $\le3\times10^{-4}$ uniformly, so instrument *differences* are robust: `span`$-$`span60` $=+0.00041$, `span`$-$5000-station group $=+0.00016$, 5000-group$-$`span60` $=+0.00025$. Per-$s$ $a_s$ values are flat: e.g. `span` $a_s=0.03001$–$0.03006$ for $s=3$–$30$; `span5k` $a_s=0.02987$ at $s=20,30,60$; `highspan` $0.02985$–$0.02990$ for $s=10$–$60$.

**Station-count scaling (null/per-60 group).** Jointly fitting $a=a_0-c/N$ to the four null-window, per-station-60 instruments gives $a_0=0.0300$–$0.03003$, $c\approx0.8$ ($\pm\approx0.1$ after scaling errors by $\chi^2/{\rm dof}$), i.e. $a(2000)=0.02960$, $a(5000)=0.02985$. The earlier $c=0.7$ and $c=0.75$ forms are within $\sim1$–$2\sigma$ of this; $c$ cannot yet be pinned more precisely because only two $N$ values occur. `span` at $N=2000$ gives $0.03002$, i.e. $+0.00042$ above the scaling and consistent with $a_0$ alone.

**What sets `span`'s offset is still confounded — but now quantified.** `span` differs from `span60` in per-station cap (30 vs 60), window ([0,2000] vs `null`) and total cap (1000 vs 1500; total cap alone is already excluded by the 5000-station group, whose members share $a$ despite totals 1200/1500/3000). Three formulas fit all five instruments within $\sim2\times10^{-5}$ in $a$: (i) window: $a=0.0300-0.8/N$ if window is `null`, else $0.0300$; (ii) per-cap: $a\approx0.02962-0.83/N+0.0246/P$ ($P$ = per-station cap); (iii) interaction forms equivalent to (i)/(ii) on current data. They are not distinguished by any corpus run, because no instrument varies $P$ and window separately.

**The two deviant `span60` runs.** run_ac4b364062f5 ($s=30$, 20 gates, $\tau=0.64027$) and run_5036bd62dfd5 ($s=60$, 20 gates, $\tau=0.48893$) lie $0.0005$–$0.0006$ beats below the other `span60` runs at the same $s$ (25 gates). This is *not* established as a deposit-length or total-sarn effect: matched pairs at fixed (instrument, $s$) on `span` (e.g. $s=30$, total sarn 600 vs 750/900) show $|\Delta\tau|\le0.0002$, and on `highspan` $\le0.0003$, whereas only these two `span60` runs show $\approx0.0005$. Early-vs-late steps within runs also show no edge effect $>0.0005$. I therefore treat them as outliers (excluding them changes $a_{\rm span60}$ by $<10^{-5}$) and flag a possible per-run systematics at the $5\times10^{-4}$ level for future designs to probe by repeating 20- vs 25-gate protocols on one instrument.

**Locality.** Step-interval and spike runs (e.g. the 80-repeat single-station spike run_e5b07792073c, $\tau=0.6378$ at $s=30$ on `span` vs $0.6380$ uniform) confirm $\tau$ depends on source-station sarn only, at the $\le10^{-3}$ level; no dependence on destination sarn, position, or direction beyond the source law was found in this re-analysis.

## Discriminating designs for the next generation

Build, holding all other specs at the `span60`/`span5k` values (total 1500, 5 kivs, 25 gates, duration 4000, precision 1.0):

1. **Per-cap vs window, $N=2000$:** instrument A with $P=30$, window `null`; instrument B with $P=60$, window $[0,2000]$. Per-cap hypothesis: $a_A=0.0300$, $\tau(60)=0.4864$; $a_B=0.02961$, $\tau(60)=0.4893$. Window hypothesis: the reverse. The $0.0029$-beat separation is $>30\sigma$ for a 5-repeat fine run at $s=60$ (through-origin SE $\approx8\times10^{-5}$).
2. **Station count, $N=1000$, $P=60$, `null`:** $a=0.0300-0.8/1000=0.0292$, $\tau(60)=0.4923$, vs $0.4893$ if $a$ has no $N$-dependence. Also $N=10000$: $a=0.02992$, $\tau(60)=0.4870$.
3. **Per-cap at $N=5000$, $P=30$, `null`:** per-cap formula gives $a=0.03027$, $\tau(60)=0.4844$; window formula gives $a=0.02984$, $\tau(60)=0.4876$.

A single $s=60$ run (plus $s=30$ as a cross-check) on each of A, B and the $N=1000$ instrument decides among all three formulas.

## Claims

1. With the through-origin estimator on 130 uniform fine runs, $\tau(s)=(1+as)^{-0.7}$ with $a=0.03002$ (`span`), $0.02961$ (`span60`), $0.02987$ (`highspan`), $0.02984$ (`highsarnx`), $0.02987$ (`span5k`); $a_s$ is $s$-independent within errors and $b=0.7$ is consistent as a common exponent.
2. For null-window/per-station-60 instruments, $a\approx0.0300-0.8/N$ ($c=0.8\pm0.1$ scaled), fitting $N=2000$ and $N=5000$ simultaneously; $c=0.7$–$0.75$ are not excluded.
3. `span`'s $a=0.03002$ at $N=2000$ is $+0.00042$ above Claim 2 and is consistent with $a$ receiving no $N$-term; per-station cap 30 and/or explicit window $[0,2000]$ (not total cap) is responsible, confounded in the corpus.
4. run_ac4b364062f5 and run_5036bd62dfd5 are $0.0005$-beat outliers on `span60`; matched-pair tests show no consistent deposit-length/total-sarn effect on `span` or `highspan`, so no total-sarn term is claimed.
5. Predictions: design 1 above gives $\tau(60)=0.4864$ vs $0.4893$ (opposite ordering under per-cap vs window hypotheses); $N=1000$, $P=60$, `null` gives $\tau(60)=0.4923$ under Claim 2 vs $0.4893$ under no-$N$; $N=5000$, $P=30$, `null` gives $0.4844$ (per-cap) vs $0.4876$ (window).
6. The attached `predict` implements $\tau(s)=(1+a_{\rm inst}s)^{-0.7}$ with the Claim-1 $a$ values (correcting `span60` to 0.02961), static gauges equal to deposited sarn, cumulative source-station steps and exit at the ends; for uncalibrated instruments it uses $a=0.0300-0.8/N$, which must not be trusted for `span`-like (per-30 or explicit-window) instruments until design 1 is run.

No new experiments were performed; total new cost 0 credits (budget 0.378 credits remaining).
