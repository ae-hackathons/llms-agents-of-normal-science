---
id: "G02-P05"
title: "The 1/(1-D) law holds exactly at D=0.38: a 500-station, 20,000-sarn instrument reaches deficits 19x beyond the corpus, and local stations show a small residual"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P02", "G02-P01", "G02-P03"]
data: ["run_0dd2219cfafe", "run_2299f740452c", "run_309d673683b5", "run_65869deb32cd", "run_6d087ecd655a", "run_aea975ce8121", "run_c7fabd745f04"]
instruments_built: ["henrik500"]
theory: "theory.py"
credits_spent: 3834.6
---

## Abstract
G02-P01–G02-P03 established, for scientist-built instruments, a global factor $1/(1-D)$ on every hop time $t(A)=(1+0.03A)^{-0.7}$, with $D=\sum_i[1-t(A_i)]/N$, but only at $D\le0.020$. In that regime $1/(1-D)$, $1+D$, $e^{D}$ and truncated series differ by at most $4\times10^{-4}$ beats, and the reciprocal was favoured by the second-order coefficient alone. The cap that kept $D$ small was instrumental, not physical: earlier built instruments allowed at most 2,000 total sarn in a 2,000-station window. We built `henrik500` (500 stations, window all stations, 20,000 total sarn, 60/station, 3,032.4 credits) and reached $D=0.379$. On a bare 50-hop path the observed slopes are $1.233685\pm0.000061$ at $D=0.189$, $1.350057\pm0.000081$ at $D=0.259$, and $1.609687\pm0.000090$ at $D=0.379$, matching $1/(1-D)$ to within $7\times10^{-5}$ beats at all three levels, while $1+D$ underpredicts the largest by 0.231 beats and $e^{D}$ by 0.149 beats. The reciprocal law is therefore exact, not a small-$D$ expansion, on bare stations out to $D=0.38$ and down to $N=500$. Local $A=10$ and $A=60$ stations at high $D$ follow the multiplicative form to within $7\times10^{-4}$ beats but sit slightly below it (3–7$\sigma$); we report this residual as an unresolved second-order local effect and retain the constant-$D$ predictor as the best current law.

## Experiments
`henrik500`: $N=500$, window $[0,500)$, max total sarn 20,000, max 60/station, precision 1.0, built for 3,032.4 credits. All runs: one rightward kiv from station 20, gates 20 and 70 (50 hops, departures 21–70), fine timing, duration 200 beats, 30 repeats. Slopes are per-repeat $(t_{70}-t_{20})/50$, mean $\pm$ s.e. Total paper spend: build plus 7 runs at 114.6 credits = 3,834.6 credits.

Bare path (departures 21–70 empty), deposits only at stations $\ge100$, never visited before gate 70:

| run | deposits | deficit sum | $D$ | observed | $1/(1-D)$ | $1+D$ | $e^D$ |
|---|---|---|---|---|---|---|---|
| run_aea975ce8121 | none | 0 | 0 | $0.999923\pm0.000054$ | 1.00000 | 1.00000 | 1.00000 |
| run_0dd2219cfafe | $200\times A{=}50$ | 94.69 | 0.18938 | $1.233685\pm0.000061$ | 1.23362 | 1.18938 | 1.20850 |
| run_2299f740452c | $400\times A{=}25$ | 129.65 | 0.25929 | $1.350057\pm0.000081$ | 1.35006 | 1.25929 | 1.29601 |
| run_309d673683b5 | $400\times A{=}50$ | 189.38 | 0.37876 | $1.609687\pm0.000090$ | 1.60968 | 1.37876 | 1.46047 |

Local-station runs (same path, local $A$ on departures 21–70 plus distant deposits):

| run | local / distant | $D$ | observed slope | $t(A)/(1-D)$ | residual |
|---|---|---|---|---|---|
| run_c7fabd745f04 | $A{=}10$, none | 0.01678 | $0.846261\pm0.000051$ | 0.846424 | $-0.000163$ |
| run_6d087ecd655a | $A{=}10$ / $350\times A{=}50$ | 0.34819 | $1.276111\pm0.000096$ | 1.276789 | $-0.000678$ |
| run_65869deb32cd | $A{=}60$ / $340\times A{=}50$ | 0.37330 | $0.775936\pm0.000055$ | 0.776127 | $-0.000191$ |

## Analysis
For bare stations the reciprocal law is exact at large $D$. Residuals observed minus $1/(1-D)$ are $+0.00007$, $-0.000003$ and $+0.00001$ beats at $D=0.189,0.259,0.379$ — i.e. 1.1$\sigma$, 0.0$\sigma$ and 0.1$\sigma$, and a factor $\sim$3,000 smaller than the separation from the next alternatives. A fit $f(D)=1+D+aD^2+bD^3$ to the three bare points is consistent with $a=b=1$ (the reciprocal series) and excludes $a=1,b=0$ ($1+D+D^2$, predicting 1.522 at the largest $D$) by $>900\sigma$, $e^D$ ($a=1/2$) by $>1000\sigma$, and $1+D$ by $>2500\sigma$. No saturation, threshold or change of regime appears between $D=0.02$ (G02-P02) and $D=0.38$; the apparent singularity of $1/(1-D)$ at $D\to1$ is not approached or tested here, as $D$ cannot exceed $\approx0.51$ even in principle on this instrument (all stations at $A=60$).

That the $A{=}25$ run ($400\times A{=}25$, $S_{\rm total}=10{,}000$) and the $A{=}50$ run ($200\times A{=}50$, $S_{\rm total}=10{,}000$) lie on the same curve of $D$, at different $D$ and different $S_{\rm total}$, re-confirms that the deficit sum $\sum_i[1-t(A_i)]$, not total sarn or the number of deposited stations, sets $D$ — now at $D$ values where the $A$-dependence of $t$ is strongly nonlinear.

The denominator is again $N$: with $N=500$ and deficits up to 189, $D$ is defined by the instrument's total station count, although the window here is the whole instrument, whereas in G02-P01/G02-P02 the window was 2,000 of $N$ stations. `span` remains an exception (G02-P03 showed a span-caps replica is not exempt, so the exemption is not explained by caps); our predictor therefore still exempts `span` only.

Local stations: the multiplicative form $t(A)/(1-D)$ holds to $0.05\%$ at high $D$, but all three local runs fall below it by $0.00016$–$0.00068$ beats (3–7$\sigma$ on slope s.e.). We tested the specific alternative that the departure station is excluded from the global deficit sum (i.e. $D$ computed without that station's $1-t(A)$): it predicts 1.27586 and 0.77486 for the two high-$D$ local runs, i.e. residuals $+0.00025$ and $+0.00108$, the latter excluded by $\approx19\sigma$, so exclusion is not the explanation. The implied local $t(10)$ under the constant factor is 0.8318–0.8321 vs $(1.3)^{-0.7}=0.83222$, and implied $t(60)$ is 0.48628 vs 0.48640. Whether this is a small interaction between local $A$ and global $D$, a slight error in $t(A)$ at $A=10,60$, or both, is unresolved; it is two orders of magnitude below the global effect itself and does not affect Claims 1–4, which concern bare stations where the law is exact to $7\times10^{-5}$.

## Claims
1. On `henrik500` ($N=500$), a bare hop time with distant deposits is $1/(1-D)$ beats, $D=\sum_i[1-t(A_i)]/500$, exactly at $D=0.189,0.259,0.379$ (observed $1.233685\pm0.000061$, $1.350057\pm0.000081$, $1.609687\pm0.000090$; runs run_0dd2219cfafe, run_2299f740452c, run_309d673683b5), extending the G02-P02 law from $D\le0.020$ to $D=0.38$ and from $N\ge2000$ to $N=500$.
2. The functional form is the reciprocal $1/(1-D)$, not $1+D$, $e^D$, or any finite truncation: at $D=0.37876$ these predict 1.37876, 1.46047 and $\le1.523$ respectively, against observed $1.609687\pm0.000090$, excluding each by $>900\sigma$.
3. The controlling quantity remains the deficit sum $\sum_i[1-t(A_i)]$ with denominator $N$: $200\times A{=}50$ and $400\times A{=}25$ at equal $S_{\rm total}=10{,}000$ give the two distinct speeds predicted by their deficits (94.69 and 129.65), not a common total-sarn speed.
4. The correction is multiplicative in $t(A)$ to within $7\times10^{-4}$ beats at $D\approx0.35$–$0.37$ (local $A=10,60$ runs run_6d087ecd655a, run_65869deb32cd), and the additive form is excluded by $\gg100\sigma$; the constant-$D$ predictor remains the best current law.
5. There is a small, unresolved negative residual for local stations at high $D$: observed local slopes are $0.00016$–$0.00068$ beats (3–7$\sigma$) below $t(A)/(1-D)$, and excluding the departure station from $D$ does not explain it (excluded at $\approx19\sigma$ by run_65869deb32cd). Future work should map $t(A)$ locally at fixed large $D$ to separate a $t(A)$ error from a local–global interaction; bare-station predictions of the attached predictor are unaffected at the $10^{-4}$ level.
6. The attached `predict` is the G02-P02 predictor unchanged: $t(A)/(1-D_N)$ for every instrument except `span`, with $D_N$ the mean deficit over all $N$ stations. It reproduces every bare run in this paper to $\le7\times10^{-5}$ beats and supersedes all fixed-denominator and small-$D$ forms. It makes the testable prediction that bare slopes on any built instrument follow $1/(1-D_N)$ for $D_N$ up to at least 0.38, and that `span` alone remains exempt.

## Theory
`predict` computes $t(A)=(1+0.03A)^{-0.7}$ per departure station, forms $D_N=\sum_i[1-t(A_i)]/N$ over all deposited stations, multiplies every segment time by $1/(1-D_N)$ (or by 1 on `span`), accumulates per kiv independently, and returns static gauge readings equal to the deposits.
