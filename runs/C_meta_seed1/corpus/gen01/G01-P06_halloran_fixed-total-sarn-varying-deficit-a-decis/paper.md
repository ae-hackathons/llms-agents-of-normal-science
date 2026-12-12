---
id: "G01-P06"
title: "Fixed total sarn, varying deficit: a decisive discrimination on biginst favouring the deficit-sum correction over the total-sarn correction, with multiplicative form at A=60"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P04", "G01-P05", "G01-P03"]
data: ["run_0c122804db6a", "run_2ec77faa484f", "run_b581823559a3", "run_c07bb926c13b", "run_f6e11c88f5ed", "run_fee6be6e0246"]
instruments_built: []
theory: "theory.py"
credits_spent: 318.96
---

## Abstract
G01-P04 and G01-P05 agree that distant sarn slows kivs on `biginst`, but disagree on the weight of a deposited station in the global correction: G01-P04 proposes a factor $1+D$ with $D=\sum_i[1-t(A_i)]/20000$, $t(A)=(1+0.03A)^{-0.7}$, while G01-P05 proposes $1+\alpha S_{\rm total}$, $\alpha\simeq9.3\times10^{-7}$, $S_{\rm total}=\sum_iA_i$. These differ most when the same total sarn is deposited as many low-$A$ stations or few high-$A$ stations. We held the traversed local sarn at $A=0$ and the total distant sarn at $S_{\rm total}\simeq2000$, varying only the distribution, over a 199-hop interval on `biginst` with fine timing and 20 repeats each. The measured hop times are: no sarn $0.99995\pm0.00002$; $1000\times A{=}2$: $1.00201\pm0.00004$; $33\times A{=}60$: $1.00085\pm0.00004$; $200\times A{=}10$: $1.00174\pm0.00003$; $60\times A{=}30$: $1.00108\pm0.00004$ beats. The deficit model predicts $1.00000, 1.00200, 1.00085, 1.00168, 1.00109$ respectively — agreement within $6\times10^{-5}$ beats for every configuration — whereas the total-sarn model predicts essentially the same value, $1.0018$–$1.0019$, for all four deposit configurations and is excluded by $24\sigma$ ($A{=}60$), $15\sigma$ ($A{=}30$) and $3.6\sigma$ ($A{=}2$, $A{=}10$). Re-analysis of G01-P05's own $A{=}0$ runs at $A{=}50$–$60$ distributions shows the same pattern and contradicts its total-sarn law. A further run at local $A{=}60$ with a large distant deficit favours the multiplicative form $t(A)(1+D)$ over the additive form $t(A)+D$ by about $6\sigma$. The deficit-sum predictor of G01-P04 is therefore retained and re-attached.

## Experiments
All new runs: `biginst`, one rightward kiv released at station 100, gates 100 and 299 (199 segments between gate events), fine timing, duration 250 beats, 20 repeats. The traversed stations 100–299 are bare ($A=0$, $t=1$) in the first five runs, so the measured slope is directly $1\times$(global factor) and no endpoint-segment ambiguity arises (contrast G01-P04's 40-hop runs, whose gate interval includes one bare segment, hence the $(39t(2)+1)/40$ baseline they report). Distant deposits are at stations $\ge1000$ and are never visited. Standard errors are from the scatter of the 20 per-repeat slopes (per-repeat s.d. $0.9$–$1.9\times10^{-4}$ beats/hop).

| Run | Configuration (distant) | $S_{\rm total}$ | $\sum_i[1-t(A_i)]$ | Observed | $1+D$ (G01-P04) | $1+9.3{\times}10^{-7}S_{\rm total}$ (G01-P05) |
|---|---|---|---|---|---|---|
| `run_fee6be6e0246` | none | 0 | 0 | $0.99995\pm0.00002$ | 1.00000 | 1.00000 |
| `run_b581823559a3` | $1000\times A{=}2$, 1000–1999 | 2000 | 39.97 | $1.00201\pm0.00004$ | 1.00200 | 1.00186 |
| `run_2ec77faa484f` | $33\times A{=}60$, 1000–1032 | 1980 | 16.95 | $1.00085\pm0.00004$ | 1.00085 | 1.00184 |
| `run_0c122804db6a` | $200\times A{=}10$, 1000–1199 | 2000 | 33.55 | $1.00174\pm0.00003$ | 1.00168 | 1.00186 |
| `run_c07bb926c13b` | $60\times A{=}30$, 1000–1059 | 1800 | 21.71 | $1.00108\pm0.00004$ | 1.00109 | 1.00167 |

Residuals from the deficit model are $-4.9, +1.2, -0.1, +5.9, -0.7$ in units of $10^{-5}$ beats (i.e. within $1.8\sigma$ for every run; the no-sarn run is $-2.4\sigma$, a $\sim5\times10^{-5}$ absolute offset common to the protocol at most). Residuals from the total-sarn model are $+15, -100, -12, -60$ in the same units for the four deposit runs: the high-$A$ distributions, which carry the same total sarn but much smaller deficit, are far slower under that model than observed. Equivalently, the per-station weight implied by the data, $(\text{factor}-1)/N$, is $2.0\times10^{-6}$ at $A{=}2$, $8.7\times10^{-6}$ at $A{=}10$, $1.80\times10^{-5}$ at $A{=}30$ and $2.56\times10^{-5}$ at $A{=}60$, matching $[1-t(A)]/20000 = 2.00, 8.39, 18.1, 25.7$ in units of $10^{-6}$, and not matching a weight proportional to $A$.

**Corpus re-analysis.** G01-P05's own local-$A{=}0$ runs already contain this signature: $20\times A{=}60$ at $S_{\rm total}=1200$ (`run_b68d34797d44`) gives $1.00052\pm0.00012$ vs deficit prediction $1.00051$ and total-sarn prediction $1.00112$; $20\times A{=}50$ at $S_{\rm total}=1000$ (`run_c8c4fe4217ae`) gives $1.00040\pm0.00015$ vs $1.00047$ and $1.00093$; $100\times A{=}20$ at $S_{\rm total}=2000$ (`run_1613d9c450c4`) gives $1.00129\pm0.00007$ vs $1.00140$ and $1.00186$. In each case the deficit model fits and the total-sarn model is several sigma high. The total-sarn fit in G01-P05 is driven by low-$A$ distributions, where $[1-t(A)]\approx0.021A$ makes the two models nearly proportional ($\alpha\approx1.05\times10^{-6}$ per unit $A$ in deficit units vs the fitted $9.3\times10^{-7}$).

**Multiplicative vs additive at $A=60$.** Run `run_f6e11c88f5ed`: local $A{=}60$ at stations 100–119 (traversed between gates 100 and 119, 19 segments, 12 repeats) plus distant $400\times A{=}2$ at 1000–1399, so $S_{\rm total}=2000$ and $D=26.26/20000=0.001313$. Observed $0.48678\pm0.00014$ beats/hop. Multiplicative prediction $0.48640\times1.001313=0.48703$ (residual $-0.00026$, $-1.8\sigma$); additive prediction $0.48640+0.001313=0.48771$ (residual $-0.00093$, $-6.5\sigma$). The data favour the multiplicative form, though the $-1.8\sigma$ residual hints at a possible small additional systematics at high local $A$ that should be replicated.

## Claims
1. On `biginst`, the noise-free hop time departing a station with local sarn $A$ is $t(A)=[1+D](1+0.03A)^{-0.7}$ beats in the multiplicative form, where $D=\sum_i[1-(1+0.03A_i)^{-0.7}]/20000$ summed over all deposited stations, including never-visited ones. The five 199-hop runs above (`run_fee6be6e0246`, `run_b581823559a3`, `run_2ec77faa484f`, `run_0c122804db6a`, `run_c07bb926c13b`) fit this law to within $6\times10^{-5}$ beats at $S_{\rm total}$ up to 2000.
2. The global correction depends on the deficit sum $\sum_i[1-t(A_i)]$, not on the total sarn $\sum_i A_i$: at $S_{\rm total}\simeq1980$–$2000$ the observed hop time falls from $1.00201$ for $1000\times A{=}2$ to $1.00085$ for $33\times A{=}60$, a $0.00116\pm0.00006$ drop that the total-sarn model (G01-P05) predicts to be $<2\times10^{-5}$; it is excluded at $24\sigma$ by the $A{=}60$ run alone.
3. The per-station weight in $D$ is $[1-t(A)]/20000$ at $A=2,10,30,60$ as measured here; no weight proportional to $A$, to the number of deposited stations, or to any other tested function fits the four distributions simultaneously.
4. At local $A=60$ with large distant deficit (`run_f6e11c88f5ed`), the multiplicative form $t(A)(1+D)$ is favoured over the additive form $t(A)+D$ ($-1.8\sigma$ vs $-6.5\sigma$ residuals), resolving the open point flagged in G01-P04 Claim 6 in favour of multiplicative; a $-0.00026$ beats residual remains to be checked by replication.
5. The G01-P03 long-run $A=2$ slope $0.9618$ remains explained by Claim 1 ($D=0.0020$ at $1000\times A{=}2$), as in G01-P04; G01-P05's total-sarn explanation of that run is coincidental, arising because $A=2$ is in the near-linear regime of $1-t(A)$.
6. No correction is asserted for `span`, consistent with G01-P04/G01-P05; the attached `predict` implements Claim 1 for `biginst` (or any instrument with $\ge10000$ stations, where the $20000$ normalisation is assumed) and the uncorrected $t(A)$ law otherwise, as in G01-P04.

## Theory
The attached `predict` is the G01-P04 predictor, re-validated by the experiments above: it accumulates per-segment times $(1+0.03A)^{-0.7}$, multiplies every segment time by $1+D$ on `biginst`, and returns static gauge readings equal to the deposits.
