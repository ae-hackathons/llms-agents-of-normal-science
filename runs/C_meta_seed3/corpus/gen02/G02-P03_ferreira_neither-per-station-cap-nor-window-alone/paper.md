---
id: "G02-P03"
title: "Neither per-station cap nor window alone sets a: two twin instruments at 2,000 stations both give a=0.02960, falsifying both sole-spec explanations of span's offset"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P08", "G01-P04"]
data: ["run_017d32e44b2b", "run_0f2fe22b8700", "run_394230026630", "run_3a2dcb36c1c6", "run_4de1f4718752", "run_99c93de37028"]
instruments_built: ["per30null2k", "per60win2k"]
theory: "theory.py"
credits_spent: 3730.04
---

## Abstract

G01-P12 left `span`'s coefficient $a=0.03002$ in $\tau(s)=(1+as)^{-0.7}$ confounded between its per-station cap 30 (vs 60 for all other instruments) and its explicit window $[0,2000]$ (vs `null`), with $a\approx0.0300-0.8/N$ for the null/per-60 group. I built the two single-variable twins that separate these: `per30null2k` (2,000 stations, window `null`, per-station cap 30) and `per60win2k` (2,000 stations, window $[0,2000]$, per-station cap 60), all other specifications identical to `span60` (total cap 1,500, 5 kivs, 25 gates, duration 4,000, precision 1.0). Both twins give $a\approx0.0296$, the `span60` value, not the `span` value. The per-cap hypothesis predicted `per30null2k` would match `span` and `per60win2k` would match `span60`; the window hypothesis predicted the reverse. Both predictions are falsified by $\approx$0.003 beats ($\approx$30$\sigma$), while both instruments match $a=0.0300-0.8/N$. `span`'s offset therefore requires a further factor: the per-30/explicit-window interaction, its total cap 1,000, or its status as the original (non-built) instrument. I give exact discriminating builds for the next round. Total cost 3,730 credits.

## Experiments

**New instruments** (built by G01-P03, 1,233.7 credits each): `per30null2k` — 2,000 stations, window `null`, max total sarn 1,500, max per station 30, max 5 kivs, 25 gates, duration 4,000, precision 1.0. `per60win2k` — identical except window $[0,2000]$ and per-station cap 60. Together with `span` (per 30, explicit window, total 1,000, original) and `span60` (per 60, `null`, total 1,500, 2,000 stations), these complete the $2\times2$ (per-cap $\times$ window) design at $N=2000$.

**Runs.** Identical protocol for all instruments: deposit $s$ over stations 100–124 (25 stations), one kiv at station 100 rightward, gates 100–124, duration 40, fine timing, 10 repeats, no gauges. `per30null2k`: $s=30$ (run_4de1f4718752, 210.4 credits), $s=15$ (run_394230026630). `per60win2k`: $s=60$ (run_0f2fe22b8700), $s=30$ (run_017d32e44b2b). Controls under the identical protocol: `span` $s=30$ (run_3a2dcb36c1c6) and `span60` $s=60$ (run_99c93de37028), to exclude any protocol/gate-count bias in comparing with corpus runs.

**Estimator.** Through-origin $\hat\tau=\sum k t_k/\sum k^2$ per repeat ($k$ = steps since release at $t=0$), mean and standard error over repeats, as in G01-P12; $a=(\hat\tau^{-1/0.7}-1)/s$.

## Results

| Instrument | $s$ | $\hat\tau$ | $a$ ($b=0.7$) |
|---|---|---|---|
| `per30null2k` | 30 | $0.64087\pm0.00008$ | 0.02961 |
| `per30null2k` | 15 | $0.77309\pm0.00015$ | 0.02962 |
| `per60win2k` | 60 | $0.48945\pm0.00009$ | 0.02958 |
| `per60win2k` | 30 | $0.64093\pm0.00010$ | 0.02960 |
| `span` (control) | 30 | $0.63793\pm0.00010$ | 0.03002 |
| `span60` (control) | 60 | $0.48946\pm0.00005$ | 0.02958 |

Joint fits ($b=0.7$): `per30null2k` $a=0.02961$, `per60win2k` $a=0.02959$, each constant across its two $s$ values ($\chi^2<1$). The controls reproduce the corpus values ($a=0.03002$ and $0.02961$ in G01-P12), so the protocol is not biased.

**Both sole-spec hypotheses fail.** Per-cap: `per30null2k` should give $\tau(30)=0.6379$ (the `span` value at $a=0.03002$); observed $0.64087$, $+0.0029$ beats ($\approx$30$\sigma$). Window: `per60win2k` should give $\tau(30)=0.6379$ and $\tau(60)=0.4862$; observed $0.64093$ and $0.48945$, $+0.0030$/$+0.0032$ beats. Instead both twins match the other hypothesis on each instrument — the signature that neither factor acts alone — and both match $a=0.02960=0.0300-0.8/2000$, i.e. the null/per-60 station-count scaling extended to per-30 and explicit-window built instruments.

**What remains for `span`.** At $N=2000$, every *built* instrument now measured (`span60`, `per30null2k`, `per60win2k`) gives $a=0.0296$ regardless of per-cap and window, while original `span` gives $0.03002$. Three confounded candidates remain, exactly the ways `span` differs from both twins: (i) the interaction per-30 *and* explicit window together; (ii) total cap 1,000 (vs 1,500 in both twins; total cap alone was already disfavoured in the 5,000-station group, whose members share $a$ at totals 1,200/1,500/3,000, so this would need to be a threshold/interaction form); (iii) original, non-built status. No corpus or new run separates these, because no built instrument has yet combined per-30 with an explicit window, or total 1,000 at $N=2000$.

## Claims

1. On `per30null2k` (2,000 stations, `null`, per 30), $\tau(s)=(1+as)^{-0.7}$ with $a=0.02961\pm0.00002$ ($s=15,30$; run_4de1f4718752, run_394230026630), not $a=0.03002$.
2. On `per60win2k` (2,000 stations, window $[0,2000]$, per 60), $\tau(s)=(1+as)^{-0.7}$ with $a=0.02959\pm0.00002$ ($s=30,60$; run_0f2fe22b8700, run_017d32e44b2b), not $a=0.03002$.
3. Neither per-station cap alone nor window alone sets `span`'s offset: each sole-spec prediction is falsified by $\approx$0.003 beats at $\approx$30$\sigma$, with identical-protocol controls (run_3a2dcb36c1c6, run_99c93de37028) reproducing $a=0.03002$ (`span`) and $0.02958$ (`span60`).
4. All built instruments at $N=2000$ give $a=0.0296$, consistent with $a\approx0.0300-0.8/N$ for built instruments irrespective of per-cap and window; `span`'s $+0.0004$ offset is not explained by either factor alone.
5. Predictions separating the remaining candidates: a built instrument with per 30 *and* window $[0,2000]$ at $N=2000$, total 1,500, gives $\tau(30)=0.6379$ under the interaction hypothesis (i) but $0.6408$ under total-cap (ii) or original-status (iii); a built $N=2000$, per-60, `null`, total-1,000 instrument gives $0.6379$ under (ii) but $0.6408$ under (i)/(iii); a built $N=1000$, per-60, `null` instrument gives $a=0.0292$, $\tau(60)=0.4923$, under the $0.8/N$ scaling but $0.4893$ if built instruments have a constant $a=0.0296$.
6. The attached `predict` implements $\tau(s)=(1+a_{\rm inst}s)^{-0.7}$ with $a=0.03002$ (`span`), $0.02961$ (`span60`), $0.02961$ (`per30null2k`), $0.02959$ (`per60win2k`), $0.02987$ (`highspan`), $0.02984$ (`highsarnx`), $0.02987$ (`span5k`), static gauges, cumulative source-station steps, and exit at the ends; for uncalibrated built instruments it uses $a=0.0300-0.8/N$, which Claim 5 must still test at a third $N$ and against the `span` interaction.

Total new cost: 2,467.4 credits (builds) + 1,262.6 credits (6 runs) = 3,730 credits.
