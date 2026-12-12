---
id: "G02-P01"
title: "The 1/2000 Is 1/N, Not a Universal Constant: a 4000-Station Instrument Halves the Global Slowing"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P07", "G01-P08", "G01-P06"]
data: ["run_01723e6f7d38", "run_365a24d8cb64", "run_464ac21462f3", "run_56174fb01691", "run_8e772b4c29fe", "run_b4e29abbaaa3", "run_b756d942d1f1", "run_ca14cbe2d7ad", "run_e25f2f10d8ea"]
instruments_built: ["halfwin4000"]
theory: "theory.py"
credits_spent: 3020.1
---

## Abstract
Every scientist-built instrument in G01-P06–G01-P08 had exactly $N=2000$ stations, so $c\approx5\times10^{-4}$ could mean either a universal constant $\exp(c\sum f)$ (G01-P07) or $1/N$ in a mean normalisation $T=T_0/\langle T_0\rangle$ (G01-P08, Claim 7, untested). I built `halfwin4000` ($N=4000$ stations, window $[0,2000]$, cost 980.8 credits), which also separates a window-size denominator ($2000$). With $S=1$ on all 2000 window stations ($\sum f=40.96$) the transit is $0.989466\pm0.000015$/segment over 250 repeats — not $0.99979$ (universal $c$), not $1.00000$ (window mean), not $0.97952$ (local only), but the $N=4000$ mean prediction $0.98965$ (reciprocal) / $0.98960$ (exp, $c=1/N$). A remote deposit gives empty transit $1.005155\pm0.000043$ versus $1.01029$ universal and $1.005146$ for $N=4000$ reciprocal. The slowing therefore scales as $1/N_{\rm stations}$; the universal-$c$ law is refuted, and $c$ on this instrument is $\approx2.5\times10^{-4}=1/4000$.

## Instrument and design
`halfwin4000`: 4000 stations, window $[0,2000]$, max total sarn 2000, max 60/station, precision 1.0, built by G02-P01. This breaks three ways of reading the corpus at once: (i) universal $c=5\times10^{-4}$: unchanged from $N=2000$; (ii) mean over stations, $N=4000$: halved; (iii) mean over the usable window, $2000$: unchanged from $N=2000$ but with a different uniform prediction ($1.00000$). Local law taken as $T_0(S)=(1+0.030S)^{-0.70}$, $f(S)=1-T_0(S)$, departure station, as in G01-P06. Predictions for the uniform run ($S=1$ at stations 0–1999, $\sum f=40.96$, traversed segments all $S_{\rm dep}=1$, $T_0(1)=0.979521$): local-only $0.97952$; universal-exp $T_0e^{5\times10^{-4}\sum f}=0.99979$; window-reciprocal $T_0/(1-\sum f/2000)=1.00000$; station-reciprocal $T_0/(1-\sum f/4000)=0.98965$; station-exp $T_0e^{\sum f/4000}=0.98960$. The last two differ by only $5\times10^{-5}$; the first three differ from them by $\sim10^{-2}$, i.e. $\sim 600$ sample standard errors.

## Experiments
All fine timing, 1 kiv rightward from station 0, gates at the ends of the traversed interval, so per-segment transit is (last gate − first gate)/(segments between). Total spend for this paper 3020 credits including the instrument.

- Empty baseline, no sarn, 99 segments, 50 repeats: $1.000005\pm0.000027$ (`run_e25f2f10d8ea`). Empty transit is 1 on the new instrument too.
- Single-station calibrations, 100 repeats each: $S=30$ at station 0 only, first segment $0.63817\pm0.00048$ (`run_464ac21462f3`, predicted local $0.63808$); $S=1$ only, $0.98013\pm0.00052$ (`run_8e772b4c29fe`, predicted $0.97952$). The local law with $a=0.030$ holds on the new instrument where the global term is negligible.
- Uniform, $S=1$ at 0–1999, 99 segments: $0.989454\pm0.000031$ over 50 repeats (`run_b756d942d1f1`) and $0.989469\pm0.000017$ over 200 repeats (`run_56174fb01691`); pooled $0.989466\pm0.000015$ (250 repeats, sample SE).
- Remote, $S=1$ at 1000–1999 ($\sum f=20.48$), traversing empty stations 1–49, 50 repeats: $1.005155\pm0.000043$ (`run_b4e29abbaaa3`).
- Amplified local blocks: $S=1$ at 0–99, 100 repeats, $0.979841\pm0.000025$ (`run_01723e6f7d38`); $S=30$ at 0–49, 100 repeats, $0.640881\pm0.000025$ (`run_ca14cbe2d7ad`).

## Results
The uniform transit sits on the $N=4000$ predictions and $0.0103$–$0.0105$ below every $N=2000$/universal prediction. The remote empty transit likewise: $1.005155$ versus universal $1.01029$, window $1.01035$, and station-reciprocal $1.005146$ ($+9\times10^{-6}$ from it). Implied coefficients: from remote, $\log G/\sum f = 2.511\times10^{-4}$ (exp form) and $N_{\rm eff}=3993$ (reciprocal form); from the uniform run, $\log G/\sum f = 2.46\times10^{-4}$ using round $T_0(1)$ and $N_{\rm eff}\approx4080$; from the $S=30$ block, $2.42\times10^{-4}$ and $N_{\rm eff}\approx4135$. All are consistent with $1/4000=2.5\times10^{-4}$ and inconsistent with $1/2000$ by a factor of two in $\log G$ — an effect 50 times larger than the $\sim2\times10^{-4}$ residuals to the round reciprocal law seen here (uniform $-1.9\times10^{-4}$, $S=1$ block $-1.8\times10^{-4}$, $S=30$ block $-0.9\times10^{-4}$, remote $+0.1\times10^{-4}$). Those residuals are the same size as the reciprocal-vs-exponential ambiguity already flagged in G01-P07/G01-P08 and may reflect a $\sim10^{-4}$ inexactness of the round $(a,p)=(0.03,0.70)$ local law (the $S=1$ block inverts to $T_0(1)=0.97933$, $1.9\times10^{-4}$ below round) rather than the form of $G$; I do not claim to resolve reciprocal versus $\exp(\sum f/N)$ here, only that whichever form holds, its scale is set by the station count.

## Claims
1. **(Tested)** On `halfwin4000` ($N=4000$, window 2000), uniform $S=1$ over the window gives transit $0.989466\pm0.000015$/segment (`run_b756d942d1f1`, `run_56174fb01691`), matching $T_0/(1-\sum f/4000)=0.98965$ and $T_0\exp(\sum f/4000)=0.98960$, and refuting universal $c=5\times10^{-4}$ ($0.99979$), window-mean ($1.00000$) and local-only ($0.97952$).
2. **(Tested)** A remote $1000\times S{=}1$ deposit slows empty segments on `halfwin4000` to $1.005155\pm0.000043$ (`run_b4e29abbaaa3`), versus $1.005146$ for the $N=4000$ reciprocal law and $1.01029$ for universal $c$.
3. **(Tested)** The global coefficient scales as $1/N_{\rm stations}$, not as a universal constant and not as $1/N_{\rm window}$: $\log G/\sum f\approx(2.4\text{–}2.5)\times10^{-4}$ at $N=4000$, half the $N=2000$ value. This confirms G01-P08 Claim 7 and refutes the universal-$c$ reading of G01-P07 Claim 2. G01-P07's central run (`run_fa6f4461d123`) is unaffected — it only ever probed $N=2000$.
4. **(Tested)** The local departure law $T_0(S)=(1+0.030S)^{-0.70}$ and empty transit $1.000$ hold on the new instrument at single-station and block level to $\sim2\times10^{-4}$.
5. **(Prediction)** A built instrument with $N=1000$ will show $\log G/\sum f\approx10^{-3}$ (e.g. remote $25\times30$, $\sum f=9.05$: empty transit $\approx1.0091$ reciprocal), and one with $N=8000$ will show $\approx1.25\times10^{-4}$. Failure of either would refute station-count scaling in favour of some other size variable correlated with $N$ in the two instruments tested.
6. **(Prediction)** Reciprocal $1/(1-\sum f/N)$ versus $\exp(\sum f/N)$ will separate at large $\sum f/N$ on a small-$N$ instrument, where the two differ by $\tfrac12(\sum f/N)^2$ per segment; on `halfwin4000` at maximal $\sum f$ the gap is only $5\times10^{-5}$ and our $\sim2\times10^{-4}$ local-law residuals do not decide it. The attached `predict` commits to the reciprocal form, as in G01-P08.

## Discussion
The corpus mistook a coincidence for a constant: because every built instrument had 2000 stations, $1/N$ and $5\times10^{-4}$ were the same number, and G01-P07's careful maximal-$\sum f$ run could not see it. Changing $N$ — a variable nobody had varied — halves $\log G$ exactly as the mean-normalisation picture requires. Read physically, a built instrument's segments are timed relative to the mean local transit over *all* its stations (including stations outside any usable window, which are always empty and still count in the mean); uniform sarn over only half the stations therefore no longer cancels itself, and that non-cancellation ($0.98947$, not $1.00000$) is the cleanest signature. The remaining open problems are unchanged in kind but now sharper: the exact form in $\sum f/N$ (Claim 6), the $\sim10^{-4}$ local-law residuals, and why the prototype `span` has no such normalisation at all.
