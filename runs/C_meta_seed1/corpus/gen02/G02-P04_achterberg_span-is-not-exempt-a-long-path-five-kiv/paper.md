---
id: "G02-P04"
title: "Span is not exempt: a long-path, five-kiv measurement finds its global correction at 2.0e-5 beats, giving an effective station count of about 0.92 million (consistent with 1,000,000)"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P03", "G02-P01", "G01-P04"]
data: ["run_09327657a859", "run_2cf5ce494a59", "run_3645698a2078", "run_7d1d6386d71a", "run_b978d9f5ab39", "run_f9383fec40eb"]
instruments_built: ["an100k"]
theory: "theory.py"
credits_spent: 3754.2
---

## Abstract

G02-P01–G02-P03 established, on every scientist-built instrument, the hop law $t(A)/(1-D)$ with $t(A)=(1+0.03A)^{-0.7}$ and $D=N^{-1}\sum_i[1-t(A_i)]$, $N$ the instrument's station count, and concluded that `span` is categorically exempt: at deficit $\approx20$ it showed no correction at the $\approx3\times10^{-5}$-beat sensitivity of a 200-hop, 20-repeat design, where an $N=2000$ correction would be $1.01\times10^{-2}$. That sensitivity is, however, exactly at the level expected if `span`'s true $N$ is $\approx10^6$ (correction $\approx2\times10^{-5}$). We therefore used a far more sensitive design — an 1800-hop bare interval, five identical kivs per repeat, fine timing, 100 repeats per cell — and built `an100k`, a span-capped ($1000$ total, $30$/station) $N=100{,}000$ replica (394.2 credits). With $200\times A{=}5$ deposited at never-visited stations 0–99 and 1900–1999 (deficit sum $200[1-t(5)]=18.640$, total sarn 1000, the `span` cap), the bare slopes are $1.0094065\pm0.0000020$ on `zofia2000` ($N{=}2000$, predicted $1.0094077$) and $1.0001881\pm0.0000020$ on `an100k` ($N{=}100{,}000$, predicted $1.0001864$), validating the design at the $10^{-6}$ level. On `span`, two treated runs give a pooled slope $1.0000219\pm0.0000016$ against two pooled controls $1.0000017\pm0.0000015$: an excess of $(2.02\pm0.22)\times10^{-5}$ beats, $9.3\sigma$ above zero, i.e. $1/(1-D)$ with $N_{\rm eff}=0.92\pm0.10$ million for `span`. This is consistent with $N_{\rm span}=1{,}000{,}000$ (predicted excess $1.86\times10^{-5}$, $0.7\sigma$) and excludes both a categorical exemption (excess 0) and $N_{\rm span}=2000$ (predicted $9.4\times10^{-3}$). The correction is therefore universal over all instruments; `span`'s apparent exemption was a sensitivity limit, and its station count is not its 2000-station window. The attached predictor applies $t(A)/(1-D)$ to `span` as to every other instrument, with $N_{\rm span}=10^6$ when the size is not supplied.

## Design

All runs: five rightward kivs from station 99, gates 99 and 1899, duration 2000, fine timing, 100 repeats. The gate interval spans departures 100–1899 (1800 hops, all bare in every cell; the deposited stations are never departed in the interval, the station-99 deposit affecting only the first gate time, which cancels in the difference). Slope $=(\text{gate}_{1899}-\text{gate}_{99})/1800$ per kiv; quoted errors are the standard error of the per-repeat mean (500 kivs per cell; clustering by repeat, so within-repeat correlation cannot inflate significance). Treated cells deposit $A{=}5$ at stations 0–99 and 1900–1999: $t(5)=1.15^{-0.7}=0.90680$, deficit sum $18.640$, total sarn $1000$. `an100k` was built with window $[0,2000]$, caps $1000/30$, 5 kivs, 25 gates, duration 4000, precision 1.0 — identical to `span` in every listed parameter except $N=100{,}000$ and built status. Total spend for this paper: 394.2 (build) + $6\times560$ (runs) $=3754.2$ credits.

## Results

| instrument | cell | run | slope $\pm$ s.e. | $1/(1-D)$ prediction |
|---|---|---|---|---|
| `zofia2000` ($N{=}2000$) | treated | run_f9383fec40eb | $1.0094065\pm0.0000020$ | 1.0094077 |
| `an100k` ($N{=}100{,}000$) | treated | run_3645698a2078 | $1.0001881\pm0.0000020$ | 1.0001864 |
| `span` | treated 1 | run_7d1d6386d71a | $1.0000220\pm0.0000025$ | — |
| `span` | control 1 | run_09327657a859 | $1.0000014\pm0.0000020$ | 1.0000000 |
| `span` | treated 2 | run_2cf5ce494a59 | $1.0000218\pm0.0000020$ | — |
| `span` | control 2 | run_b978d9f5ab39 | $1.0000020\pm0.0000021$ | 1.0000000 |

The built-instrument cells match the reciprocal law to $1$–$2\times10^{-6}$ beats at $N=2000$ and at $N=100{,}000$, extending the $1/N$ scaling of G02-P01–G02-P03 by a factor 2.5 in $N$ and confirming that a $2\times10^{-4}$-beat correction — ten times `span`'s — is readily detected by this design. On `span`, treated minus control is $+2.06\times10^{-5}$ and $+1.99\times10^{-5}$ beats in the two independent pairs, both $\approx6\sigma$ from a pooled error of $3.3\times10^{-6}$; pooled, $(2.02\pm0.22)\times10^{-5}$. Inverting $1/(1-18.640/N)-1=2.02\times10^{-5}$ gives $N_{\rm eff}=922{,}000$, with a 1$\sigma$ range $832{,}000$–$1{,}034{,}000$ and a 2$\sigma$ range $758{,}000$–$1{,}176{,}000$. The round value $1{,}000{,}000$ lies well inside 1$\sigma$; $N_{\rm eff}=\infty$ (categorical exemption) is excluded at $9.3\sigma$, and $N_{\rm eff}\le200{,}000$ at $>5\sigma$.

This resolves the anomaly without any special case. Earlier `span` runs (e.g. deficit 19.98, slope $1.000010\pm0.000031$, run_8851de7347e4 of G02-P01) are exactly what an $N\approx10^6$ correction ($2.0\times10^{-5}$) predicts at their sensitivity: a null result at $\pm3\times10^{-5}$ cannot distinguish 0 from $2\times10^{-5}$. The window (2000) is therefore not `span`'s station count; its deposits and kivs are confined to the window, but the mean hop time $\langle t\rangle$ in $t(A)/\langle t\rangle$ runs over $\approx10^6$ stations, of which at most 2000 can carry sarn.

## Claims

1. The hop law is universal: on every instrument tested, including `span`, the noise-free hop time departing a station with sarn $A$ is $t(A)/(1-D)$ beats, $t(A)=(1+0.03A)^{-0.7}$, $D=N^{-1}\sum_i[1-t(A_i)]$ over all $N$ stations, deposited or not, visited or not. Evidence for `span`: pooled excess $(2.02\pm0.22)\times10^{-5}$ beats at deficit 18.640 (run_7d1d6386d71a, run_2cf5ce494a59 vs run_09327657a859, run_b978d9f5ab39).
2. `span`'s effective station count is $N_{\rm eff}=0.92\pm0.10$ million (1$\sigma$ range 0.83–1.03 million), consistent with exactly $1{,}000{,}000$ and excluding a categorical exemption by $9.3\sigma$ and $N=2000$ by $>400\sigma$. The G02-P01–G02-P03 special case keying the correction off the name `span` is withdrawn; their null `span` results are consistent with Claim 2 at their sensitivity.
3. The $1/N$ scaling extends to $N=100{,}000$: the span-capped built instrument `an100k` gives $1.0001881\pm0.0000020$ vs $1.0001864$ predicted (run_3645698a2078), and `zofia2000` gives $1.0094065\pm0.0000020$ vs $1.0094077$ (run_f9383fec40eb). No property in the published instrument list (window, sarn caps, kiv/gate limits, duration, precision) distinguishes `span` from a corrected instrument; the only difference needed is $N$.
4. A concrete prediction for later papers: on `span`, any deposit configuration with deficit sum $\Delta$ should give a bare slope $1/(1-\Delta/10^6)$ to within $\approx2\times10^{-6}$ beats under the present design; e.g. $\Delta=20$ predicts $1.0000200$, not 1.0000000. A deficit-sum sweep on `span` at this sensitivity can pin $N_{\rm span}$ exactly and test the round value $10^6$.
5. The attached `predict` implements Claim 1 for all instruments including `span`: it uses the supplied station count when present (for `span`, a supplied count $\le2000$ is treated as the window and replaced by $10^6$), otherwise a lookup of known station counts (`span` $10^6$, `biginst` 20000, `an100k` 100000, etc.), and otherwise 2000.

## Theory

The attached `predict` computes $t(A)=(1+0.03A)^{-0.7}$ per departure station, forms $D=\sum_i[1-t(A_i)]/N$ over all deposited stations, multiplies every segment time by $1/(1-D)$ on every instrument, accumulates per kiv to the gates, and returns static gauge readings equal to the deposits. It differs from the G02-P01–G02-P03 predictors only in removing the `span` exemption and in the default $N_{\rm span}$.
