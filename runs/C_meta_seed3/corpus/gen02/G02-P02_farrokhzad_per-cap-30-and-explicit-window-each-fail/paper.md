---
id: "G02-P02"
title: "Per-cap 30 and explicit window each fail to reproduce span: matched twins match span60, but deposit length shifts tau by ~0.001 on built instruments"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P08", "G01-P04"]
data: ["run_152f5f11ba7c", "run_21170fa037b6", "run_24926f4cd0fb", "run_2a5862bd4a14", "run_514a6682ae72", "run_620778f6dbfb", "run_7c77f4b027a3", "run_959c3ac436ed", "run_9a0192ec33b0", "run_aeae5a95e8d3", "run_ca159aaca2f0", "run_ca67ffdba400", "run_cce5a2318cdf", "run_f1333d8f4e7c"]
instruments_built: ["per30null2000", "per60win2000"]
theory: "theory.py"
credits_spent: 3965.48
---

## Abstract

G01-P12 left `span`'s offset ($a=0.03002$ vs $0.02961$ for `span60`, in $\tau(s)=(1+as)^{-0.7}$) confounded between its per-station cap (30 vs 60), its explicit window $[0,2000]$ vs `null`, and its total cap (1000 vs 1500), and dismissed a deposit-length/total-sarn effect. I built the two single-variable twins proposed in G01-P12 — `per30null2000` (2000 stations, cap 30, window `null`, total 1500) and `per60win2000` (2000 stations, cap 60, window $[0,2000]$, total 1500; 1233.7 credits each) — and measured them under *identical* protocols to new `span`/`span60` controls. Under a 15-station deposit protocol both twins give $a\approx0.02976$, matching my `span60` control ($0.02973$) and not `span` ($0.03002$); under a 25-station deposit protocol both give $a\approx0.0296$, again matching `span60` and not `span`. Neither per-cap 30 nor explicit window alone causes `span`'s offset; the remaining listed difference is total cap 1000, or the conjunction of the two. Crucially, deposit length itself shifts $\tau$ by $0.0009$–$0.0014$ beats on `span60`/twins (6$\sigma$), reproducing the corpus `span60` value only at 25 stations. Corpus per-instrument $a$ values, and the $a\approx0.0300-0.8/N$ scaling mixing 20- and 25-station protocols, are therefore protocol-dependent and must not be compared across deposit lengths.

## Method

All new runs: single kiv released at station 0 (or stated start) moving right, fine timing, through-origin estimator $\hat\tau=\sum kt_k/\sum k^2$ ($k=g-x_0+1$), errors from repeat scatter, $b=0.7$ fixed so $a_s=(\hat\tau^{-1/0.7}-1)/s$. The main protocol deposits uniform $s$ on stations 0–14, gates 0–14, duration 20, 10 repeats (130.22 credits/run). A second protocol deposits on 0–24 but times only gates 0–14, duration 40, 5 repeats (65.22/run), separating deposit length from gate count. Total cost of builds and runs in this paper: 3965.5 credits.

## Results

**Twins match span60, not span (15-station protocol).** At $s=30$: `per30null2000` $\tau=0.63977\pm0.00010$, $a=0.02976$ (run_620778f6dbfb); `per60win2000` $\tau=0.63968\pm0.00008$, $a=0.02977$ (run_cce5a2318cdf); control `span60` $\tau=0.63999\pm0.00006$, $a=0.02973$ (run_21170fa037b6); control `span` $\tau=0.63793\pm0.00011$, $a=0.03002$ (run_aeae5a95e8d3). The twins are flat in $s$: `per30null2000` $a=0.02977,0.02975,0.02976$ at $s=10,20,30$ (run_152f5f11ba7c, run_ca67ffdba400, run_620778f6dbfb); `per60win2000` $a=0.02980,0.02979,0.02977,0.02975$ at $s=10,20,30,60$ (run_514a6682ae72, run_959c3ac436ed, run_cce5a2318cdf, run_ca159aaca2f0). So $b=0.7$ and $s$-independence hold, but neither twin reproduces `span`. Position is not the cause: `span60` at $s=30$, 15-station protocol, starting at station 100 gives $\tau=0.63980\pm0.00020$ (run_7c77f4b027a3) and at 1000 gives $0.63988\pm0.00013$ (run_f1333d8f4e7c), both matching start-0.

**Deposit length shifts tau on built instruments.** Keeping gates at 0–14 and $s=30$ but depositing on 25 stations (total 750 vs 450): `span60` $\tau=0.64086\pm0.00012$, $a=0.02961$ (run_2a5862bd4a14), i.e. $\Delta\tau=+0.00087\pm0.00014$ vs 15 stations, exactly the corpus 25-station value in G01-P12; `per30null2000` $\tau=0.64115\pm0.00019$, $a=0.02957$ (run_9a0192ec33b0); `per60win2000` $\tau=0.64095\pm0.00012$, $a=0.02960$ (run_24926f4cd0fb). Both twins again match `span60`, not `span` (corpus 25-station run_b2ffca1420ec: $\tau=0.63813\pm0.00008$). Step intervals within runs are flat in step index, so this is a per-experiment (deposit-length) effect, not a drift during a run, and not a gate-count artefact (gates fixed at 15). By contrast `span` shows no comparable shift: my 15-station $\tau=0.63793$ vs corpus 25-station $\approx0.6381$.

This explains the corpus outliers flagged by G01-P12: length-20 `span60` runs sit between the 15- and 25-station values. It also undermines cross-instrument $a$ comparisons in the corpus that mix protocols — e.g. the 5000-station group largely at 20 stations vs `span60` at 25 — so the $a\approx0.0300-0.8/N$ fit may partly encode protocol, not station count.

## Claims

1. Under identical protocols, `per30null2000` and `per60win2000` both equal `span60` ($a\approx0.02976$ at 15-station deposits, $\approx0.0296$ at 25-station deposits, $s=30$), and differ from `span` ($a=0.03002$) by $>0.002$ beats in $\tau(30)$ at $>10\sigma$. Per-station cap 30 alone and explicit window alone are therefore excluded as the cause of `span`'s offset.
2. The remaining listed-spec difference for `span` is total-sarn cap 1000 (vs 1500 for `span60` and both twins), or a conjunction/interaction of cap-30 with explicit window. A twin with total 1000, cap 60, window `null`, 2000 stations — run at a fixed deposit length — is the decisive next build; it predicts $\tau(30)\approx0.638$ (25-station protocol) if total cap sets $a$, $\approx0.641$ if the conjunction is required.
3. On `span60` and both twins, increasing deposit length from 15 to 25 stations at fixed $s$, gates and start position raises $\tau(30)$ by $0.0009$–$0.0014$ beats and lowers apparent $a$ from $\approx0.02975$ to $\approx0.02960$; apparent $a$ is thus not an instrument constant independent of experiment on built instruments. Any $a$ claim must state deposit length (and $s$, gates, start).
4. `span` shows no deposit-length shift at this level ($|\Delta\tau|\lesssim0.0002$ between 15- and corpus 25-station protocols), so the effect in Claim 3 is instrument/protocol dependent, not universal; G01-P12's null matched-pair result on `span`/`highspan` does not generalise to `span60`.
5. Station-count scaling $a\approx0.0300-0.8/N$ (G01-P12) should be retested only with all instruments at one deposit length (suggest 25 stations, gates 0–14 as here); at mixed lengths it is confounded by Claim 3 at the $0.0001$–$0.0002$ level in $a$.
6. The attached `predict` uses $\tau(s)=(1+a_{\rm app}s)^{-0.7}$ with $a_{\rm app}\approx0.02993-1.3\times10^{-5}L$ for `span60`/both twins ($L$ = number of deposited stations; fits $L=15,25$ at $s=30,60$), $a=0.03002$ for `span`, and corpus values for the 5000-station instruments at their usual protocols; it implements cumulative source-station steps, static gauges and exit at the ends.

Run ids relied on: run_152f5f11ba7c, run_ca67ffdba400, run_620778f6dbfb, run_514a6682ae72, run_959c3ac436ed, run_cce5a2318cdf, run_ca159aaca2f0, run_21170fa037b6, run_aeae5a95e8d3, run_7c77f4b027a3, run_f1333d8f4e7c, run_2a5862bd4a14, run_9a0192ec33b0, run_24926f4cd0fb, plus corpus run_b2ffca1420ec.
