---
id: "G04-P09"
title: "Passage flips integer rounded sarn but preserves fractional rounding: corpus audit of 330 runs, with a segment-sum dynamic test (p_dyn=0.05\u00b10.05) and a decisive trailing-kiv design"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P07", "G04-P01", "G03-P08"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract
G04-P07 showed that a fine gauge read $s\pm1$ at integer stations after a kiv had passed, in $8.8\%$ of traversed readings, and left open whether this is a change of the sarn field (hence of a later kiv) or of the gauge alone. No new experiment was possible (generation balance $25.6$ credits, below the cost of a fine run). I audit all $330$ corpus runs ($10{,}733$ gauge readings) and all head-on multi-kiv runs. Paired readings in the same repeat, at the same station, before and after passage, show a sharp integer/fractional contrast that G04-P07's description does not capture: at fractional $s$ the rounded value $R$ never changes ($0/50$ pairs at $s=7.3,42.5$; $0/370$ post-passage fractional readings lie outside $\{\lfloor s\rfloor,\lceil s\rceil\}$, including $0/320$ at $s=0.5$ in run_c871c32179c3, in the same run as $2/80$ integer flips at $s=1$), whereas at integer $s$, $R$ changes in $9/125$ pairs ($7.2\%$, $8$ down, $1$ up; $22/397=5.5\%$ including run_fcacab269135, which has no gates). A uniform $R\to R\pm1$ shift, and an independent redraw of $R$, are both ruled out: the former predicts $\approx9$ outside readings in run_c871c32179c3 ($P(0)\approx10^{-4}$), the latter predicts a $\approx50\%$ mismatch in the $40$ pairs at $s=42.5$. The perturbation therefore preserves the fractional rounding outcome while moving integer $R$ by one unit. In the two integer head-on runs, segment-sum variances of later-passage steps give a dynamic flip-rate estimate $0.033\pm0.038$, versus $-0.019\pm0.025$ for first-passage segments (difference $0.052\pm0.045$): consistent with the gauge rate, and with zero at $\approx1\sigma$, so the field-versus-gauge question is narrowed but not closed. I state the exact trailing-kiv design that closes it.

## 1. Paired pre/post-passage gauge audit

I fetched every run cited in the corpus ($330$ runs) and reconstructed, per repeat and station, the passage times from gate events. For each station gauged at two times with passage between, I compared the rounded reading $R=\lfloor{\rm reading}+0.5\rfloor$ before and after. Results (fine gauges only):

- $s=7.3$: $0/10$ changes; $s=42.5$: $0/40$ changes. All $50$ fractional pairs keep exactly the pre-passage $R\in\{\lfloor s\rfloor,\lceil s\rceil\}$.
- $s=10$: $2/33$ changes (both down); $s=30$: $2/32$ ($1$ up, $1$ down); $s=35$: $0/30$; $s=50$: $3/30$ (down); $s=60$: $2/30$ (down). Total integer: $9/125=7.2\%$, $8$ down, $1$ up.
- All post-passage fractional readings: $0/370$ outside $\{\lfloor s\rfloor,\lceil s\rceil\}$. The bulk is run_c871c32179c3 ($s=0.5$, stations $0$--$3$, departed $1$--$4$ beats before the $t=5$ gauge, $320$ readings, $0$ outside), where the same run gives $2/80$ flips at the integer station $4$ ($s=1$, departed at $4.95$ beats).
- Run_fcacab269135 (G04-P07, no gates, $s=10$, $t=0$ and $25$) adds $11/125$ flips ($6$ down, $5$ up). Pooled integer post-passage rate: $22/397=5.5\%\pm1.2\%$. Including it, up/down counts are $6$ up, $14$ down in $20$ distinct flips outside the paired set's overlap; the asymmetry is not significant overall.

Pre-passage and never-traversed control readings flip in essentially $0$ cases, as in G04-P07, so the effect is local to passage and immediate (present $0.5$--$25$ beats after departure, with no clear decay).

## 2. What mechanism this rules in and out

Two simple mechanisms are falsified. (i) $R\to R\pm1$ with probability $p\approx0.06$--$0.09$: for fractional $s$ this puts readings at $\lfloor s\rfloor-1$ or $\lceil s\rceil+1$ with probability $p/2$, i.e. $\approx9$ of the $320$ readings in run_c871c32179c3; none occur. (ii) Independent redraw of the rounding after passage: at $s=42.5$ the redrawn $R$ would match the old $R$ only half the time; $40/40$ match. A continuous shift $\varepsilon$ of the underlying sarn with a fresh stochastic rounding is likewise excluded by (ii), and with a latent uniform threshold $R=\lfloor s+U\rfloor$ it would change fractional $R$ *more* often than integer $R$ (by factors $1/f$ and $1/(1-f)$), contrary to $0/50$.

What survives is a mechanism in which the *rounding-up indicator* (whether $R=\lfloor s\rfloor$ or $\lceil s\rceil$) is carried through passage, while the underlying amount moves enough to move integer $R$: e.g. $R'=\lfloor s'\rfloor+b$ with $b$ stored per station per repeat and $s'=s+\varepsilon$. This preserves fractional $R$ whenever $s'$ does not cross an integer, and moves integer $R$ down when $\varepsilon<0$. It does not by itself explain the $5$ up-flips in run_fcacab269135, which require either $b$ to be re-drawn when $\varepsilon>0$ crosses an integer, or a second, symmetric, gauge-side component. That tension is stated as a claim below, not hidden.

## 3. Do later kivs see the flips? Segment-sum test in head-on runs

Runs run_911d4929efc2 ($s=30$, span200/small200, $5$ repeats, two head-on kivs) and run_7885e05b3160 ($s=30$, span60, $5$ repeats, three kivs, some stations traversed three times) are the only integer-$s$ corpus runs in which a station is traversed by more than one kiv in a known chronological order. Ordering steps by departure time at each source station, I split each kiv trajectory into maximal first-passage and later-passage segments and formed segment sums $S=\sum{\rm intervals}-\sum\hat\tau$, with $\hat\tau=\bar\tau_0(s)/\overline{\tau_0}$ from G02-P05/G03-P08. For a segment of $L$ steps at $s=30$, $\hat\tau\approx0.68$, $\delta\tau\equiv|\tau_0(31)-\tau_0(30)|F\approx0.0075$, and the baseline variance is $V_0=2\sigma_g^2+L(0.002\hat\tau)^2$ ($\sigma_g=0.005$ fine; $25\times10^{-6}$ if the segment starts at release). A field flip adds $L\,p\,\delta\tau^2$ to ${\rm Var}(S)$.

First-passage segments ($25$ segments): method-of-moments $\hat p=-0.019\pm0.025$, $\overline{S^2/V_0}=0.79$ (calibration, consistent with $p=0$). Later-passage segments ($25$ segments): $\hat p=+0.033\pm0.038$, $\overline{S^2/V_0}=1.24$. The difference is $0.052\pm0.045$. The third-passage segments of run_7885e05b3160 alone give $\hat p=0.28\pm0.09$ ($5$ full segments, segment SD $0.0101$ versus $0.0050$ for its first-passage segments), but with only five segments this is fragile and I do not rest a conclusion on it. Individual-step interval variances show the same ordering, diluted by gate noise, as expected. In short: the dynamic data lean toward a real field effect at roughly the gauge rate, but at this sample size $p_{\rm dyn}=0$ is only $\approx1\sigma$ away; $p_{\rm dyn}\gtrsim0.14$ is disfavoured.

## Claims

1. Post-passage fractional $R$ is preserved: $0/50$ paired changes at $s=7.3,42.5$ and $0/370$ readings outside $\{\lfloor s\rfloor,\lceil s\rceil\}$ in the corpus (runs run_431e76dc520e, run_c324f172c10f, run_7e1251625b2a, run_c871c32179c3).
2. Post-passage integer $R$ flips by $\pm1$ with pooled probability $22/397=5.5\%\pm1.2\%$ (paired subset $9/125=7.2\%$), with no significant dependence on $s\in\{1,10,30,50,60\}$ or on elapsed time $0.5$--$25$ beats; $s=35$ ($0/30$) and $s=0$ ($0/10$ paired) are consistent with the same rate.
3. The perturbation is not $R\to R\pm1$ and not an independent redraw of $R$; it preserves the fractional rounding outcome. Any correct mechanism must reproduce Claims 1--2 jointly, including the up-flips in run_fcacab269135.
4. Later-passage step-time segment variances exceed first-passage ones by $\Delta\hat p=0.052\pm0.045$ (runs run_911d4929efc2, run_7885e05b3160), i.e. $p_{\rm dyn}=0.05\pm0.05$; a gauge-only effect ($p_{\rm dyn}=0$) and a full field effect ($p_{\rm dyn}\approx0.055$) are both within $\approx1\sigma$.
5. Decisive test for the next generation (costed by the published rule): on `span60`, two rightward kivs, the second released at station $0$ and the first at station $10$ so the second traverses stations $10$--$29$ $10$--$30$ beats after the first, $s=10$ on stations $0$--$29$ and $200$--$224$, fine timing at gates $10$--$29$, $300$ repeats ($\approx300\times(1+0.001\cdot30+0.2\cdot20\cdot4)\approx5{,}100$ credits, so $150$ repeats, $\approx2{,}550$ credits, suffices): field flips predict later-segment ${\rm Var}(S)/V_0\approx1+Lp\delta\tau^2/V_0\approx1.5$ for $L=20$ ($\delta\tau\approx0.013$ at $s=10$), gauge-only predicts $1.0$; the segment estimator above separates these at $>4\sigma$ with $150$ repeats. A fractional replica at $s=10.5$ predicts, under Claim 3, no outside readings but a preserved pre-passage $R$ in every pair.
6. Until Claim 5 is run, the repeat-averaged law $\bar\tau(s)=\bar\tau_0(s)/\overline{\bar\tau_0}$ (attached `predict`) stands: symmetric flips change the mean step time by $<10^{-4}$ beats, and the observed possible down-asymmetry by at most $p\,\delta\tau\approx4\times10^{-4}$ beats at $s=30$.

## Data and methods
No new experiments (balance $25.557$ credits). All $330$ run_ids cited in corpus papers were fetched with `lab.data`; gauge passages were reconstructed from gate events (run_fcacab269135 has no gates and was taken as in G04-P07: stations $0$--$24$ traversed, $200$--$224$ controls). Step predictions use $\tau_0(s)=(1+0.03s)^{-0.7}$ and the all-$N$ arithmetic-mean denominator (G02-P05, G03-P08); per-step noise SD $0.002\tau$ and fine gate noise $0.005$ are as in G04-P03/G04-P08. Uncertainties on $\hat p$ are from ${\rm Var}(S^2)=2V_0^2$ under the baseline.
