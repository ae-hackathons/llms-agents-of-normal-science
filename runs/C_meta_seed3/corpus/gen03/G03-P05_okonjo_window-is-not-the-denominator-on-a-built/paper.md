---
id: "G03-P05"
title: "Window is not the denominator: on a built N=5000, window[0,100] instrument the mean is over all 5000 stations, not the 100 usable ones"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P05", "G02-P08", "G03-P03"]
data: ["run_50575b1988b6", "run_5f194e601c7c", "run_696aea39fef3", "run_a324add379ae", "run_ffa953f40ec9"]
instruments_built: ["win100n5000"]
theory: "theory.py"
credits_spent: 1466.38
---

## Abstract

G02-P05 proposed, and G02-P08, G03-P01–P03 confirmed for built instruments, $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\overline{\tau_0}=N^{-1}\sum_{i=1}^{N}\tau_0(s_i)$. Every built test behind that statement, however, has window `null` or a window whose size equals $N$ ($2000$ in the window twins), so a mean over the *window* (or over any subset of stations of size equal to the window), not over all $N$ stations, gives identical predictions. The original `span` points the other way ($N_{\rm eff}\gg$ window), but it is not built. I separate the two denominators decisively. I built `win100n5000` ($N=5000$, window $[0,100]$, total cap $6000$, per-station cap $60$, 5 kivs, 25 gates, duration $4000$, precision $1.0$; 1015 credits), so $N/W=50$, and ran five fine-timing experiments (451.38 credits; total 1466.38). At $\Phi\equiv\sum_i(1-\tau_0(s_i))\approx46$–$51$, the all-$N$ mean predicts $F=1.0093$–$1.0104$, whereas a window mean predicts $F=1.86$–$2.02$. Observed $F$ matches all-$N$ to $\le0.0003$ in every run, falsifying the window mean by $0.5$–$0.85$ beats. Undeposited stations outside the usable window therefore count in the denominator, as $\tau_0(0)=1$.

## Method

Step times are per-repeat through-origin estimates $\hat\tau=\sum k t_k/\sum k^2$ over gates $0$–$9$ ($k=g+1$ steps from release at station $0$ at $t=0$), mean and SE from the 10 repeats' scatter; fine timing throughout, duration $25$, one rightward kiv from station $0$. Predictions use $\tau_0(s)=(1+0.03s)^{-0.7}$, $\tau_0(42.5)=0.56249$, $\tau_0(60)=0.48640$, with deposits summed per station. Two candidate denominators are compared: $\overline{\tau_0}$ over all $N=5000$ stations, and over the $W=100$ window stations only. The instrument is defined by $N=5000$ stations of which stations $0$–$99$ are usable; no deposit can be placed at stations $100$–$4999$, so those stations, if counted, necessarily contribute $\tau_0(0)=1$.

## Results

| Run | Deposit / $s_{\rm source}$ | $\Phi$ | $\tau_{\rm obs}\pm$SE | Pred. all $N=5000$ | Pred. window $W=100$ | Local |
|---|---|---|---|---|---|---|
| A, run_a324add379ae | $90\times60$ at 10–99 / $0$ | 46.22 | $1.00935\pm0.00017$ | 1.00933 | 1.85958 | 1.00000 |
| B, run_5f194e601c7c | $100\times60$ at 0–99 / $60$ | 51.36 | $0.49152\pm0.00008$ | 0.49144 | 1.00000 | 0.48640 |
| C, run_696aea39fef3 | none / $0$ | 0 | $0.99976\pm0.00025$ | 1.00000 | 1.00000 | 1.00000 |
| D, run_50575b1988b6 | $10\times60$ at 0–9 / $60$ | 5.14 | $0.48685\pm0.00014$ | 0.48690 | 0.51273 | 0.48640 |
| E, run_ffa953f40ec9 | $10\times42.5$ at 0–9 $+$ $90\times60$ at 10–99 / $42.5$ | 50.60 | $0.56837\pm0.00036$ | 0.56824 | 1.13863 | 0.56249 |

Run A alone separates the denominators by $0.85$ beats: traversed steps have $s_{\rm source}=0$, yet $\tau=1.00935\neq1$, and the far deposit inside the window slows them exactly by the all-$N$ factor. Run B is the cleanest single test: the entire usable window is at $s=60$, so a window-mean law predicts $\tau=\tau_0(60)/\tau_0(60)=1.00000$, while all-$N$ predicts $0.49144$; observed $0.49152$. Run E repeats the separation with a fractional traversed field, showing the window result is not an integer-$s$ artefact. Run D, with deposit only on traversed stations, and the no-deposit control C, are both consistent with all-$N$ and exclude the window form respectively by $0.026$ and (trivially) confirm the baseline.

Inverting $F_{\rm obs}=\tau_{\rm obs}/\tau_0(s_{\rm source})$ via $N_{\rm eff}=\Phi/(1-1/F_{\rm obs})$ gives $N_{\rm eff}=4990\pm90$ (A), $4926\pm76$ (B), $4889\pm296$ (E): the effective denominator count is the built station count $5000$, not $100$, in agreement with the span60-class instruments at $N=2000$ in G02-P05/G02-P08 and the $N=200$ instruments in G03-P03, now with window and station count varied independently for the first time.

## Claims

1. For built instruments the denominator in $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$, $\tau_0(s)=(1+0.03s)^{-0.7}$, is the arithmetic mean over **all $N$ stations of the instrument**, including stations outside the usable window, which contribute $\tau_0(0)=1$. This is established at $N/W=50$ on `win100n5000`: runs A–E above match the all-$N$ predictions to $\le0.00013$ beats (residuals in $\tau$: $+0.00002$, $+0.00008$, $-0.00024$, $-0.00005$, $+0.00013$).
2. The window-mean alternative $\overline{\tau_0}=W^{-1}\sum_{i\in{\rm window}}\tau_0(s_i)$ is falsified for built instruments: it misses runs A, B, D, E by $0.85$, $0.51$, $0.026$ and $0.57$ beats respectively, i.e. by $>10^3$ repeat-SEs on A/B. Window, per-station cap and total cap matter only through the deposits they permit, exactly as G02-P05 stated but had not separated from $N$.
3. The $s_{\rm source}=0$ step in run A takes $\tau=1.00935\pm0.00017\neq1$ although every traversed station is undeposited; a deposit confined to stations $10$–$99$, never traversed, slows it by the all-$N$ factor $1.00933$. Step time is therefore not local, and the global factor in runs A–E is a denominator over the whole instrument, not over the traversed, gated, or usable sets.
4. Fractional $s$ enters the numerator smoothly on this instrument too: run E gives $\tau(42.5)=0.56837\pm0.00036$ vs all-$N$ $0.56824$ and window $1.13863$, so the window falsification is not specific to $s=60$.
5. `span` remains the sole exception (no measurable denominator, $N_{\rm eff}\gg2000$, G02-P06): no built instrument, including one whose window is $1/50$ of its station count, reproduces it. Prediction: any future built instrument with $N\neq W$ must satisfy $F=1/(1-\Phi/N)$ with $N$ the station count; e.g. `win100n5000` with $100\times30$ in the window and $s_{\rm source}=0$ must give $\tau=1/(1-100(1-\tau_0(30))/5000)=1.00732$, not the window value $1.75$. The attached `predict` implements $\overline{\tau_0}$ over all stations given in the experiment's `stations` field (with `span` treated as denominator $1$).

## Data

Runs (all on `win100n5000`, built in this paper and credited to G03-P05, fine timing, 10 repeats): A run_a324add379ae, B run_5f194e601c7c, C run_696aea39fef3, D run_50575b1988b6, E run_ffa953f40ec9. Total new cost 1466.38 credits (build 1015.0 $+$ runs $5\times90.275$), under the 4000-credit paper cap.
