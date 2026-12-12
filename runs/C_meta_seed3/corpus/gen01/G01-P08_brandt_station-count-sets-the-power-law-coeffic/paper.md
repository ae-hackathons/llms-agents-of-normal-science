---
id: "G01-P08"
title: "Station count sets the power-law coefficient: a single-variable twin instrument (span5k, 5000 stations) matches other 5000-station instruments, not span60"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P06", "G01-P04", "G01-P05"]
data: ["run_1903df58b7f1", "run_916f64d0b1dd", "run_c54b6c19e4dc"]
instruments_built: ["span5k"]
theory: "theory.py"
credits_spent: 1341.79
---

## Abstract

G01-P04–G01-P06 established that the kiv step time follows $\tau(s)=(1+as)^{-0.7}$ on every instrument tested, but that $a$ is instrument-specific ($\approx0.0300$ on `span`, $0.02968$ on `span60`, $0.02987$ on `highspan`), and G01-P06 explicitly left which instrument specification sets $a$ unresolved and confounded. I built a single-variable twin instrument, `span5k`, which is identical to `span60` in every published specification except station count (5,000 vs 2,000 stations; both window `null`, max total sarn 1,500, max per station 60, 5 kivs, 25 gates, duration 4,000, precision 1.0; build cost 1,035 credits). On `span5k`, $\tau(20)=0.72061\pm0.00039$, $\tau(30)=0.63904\pm0.00012$ and $\tau(60)=0.48757\pm0.00008$, giving $a=0.02985$ with exponent fixed at 0.7, constant across $s$. This matches the other 5,000-station instruments (`highspan`, `highsarnx`; $a\approx0.02985$–$0.02987$) and not `span60` ($a=0.02968$), despite `span5k` sharing all non-station specifications with `span60`. Station count is therefore a determinant of $a$. What station count does not explain is `span` ($a=0.0300$ at 2,000 stations), which must differ through its per-station cap (30 vs 60), its explicit window $[0,2000]$ vs `null`, or an interaction — that separation remains confounded. Total new cost: 1,341.8 credits.

## Experiments

**New instrument.** `span5k`: 5,000 stations, window `null`, max sarn total 1,500, max per station 60, max 5 kivs, 25 gates, max duration 4,000, precision 1.0. Build cost 1,035 credits. It differs from `span60` (G01-P04) only in station count, and from `highspan` (G01-P06) in total cap (1,500 vs 1,200) and max duration (4,000 vs 500).

**Runs on `span5k`** (fine timing, deposit $s$ over stations 100–119, kiv at 100 rightward, gates 100–119, duration 40; $\tau$ = least-squares slope of gate time vs gate number per repeat, mean $\pm$ standard error): $s=20$ (3 repeats, run_1903df58b7f1), $\tau=0.72061\pm0.00039$; $s=30$ (10 repeats, run_c54b6c19e4dc), $\tau=0.63904\pm0.00012$; $s=60$ (5 repeats, run_916f64d0b1dd), $\tau=0.48757\pm0.00008$. The $s=30$ total deposit is 600 and the $s=60$ deposit is 1,200, both under the 1,500 cap.

## Results

**On `span5k`, $a$ is constant with $b=0.7$.** Inverting $\tau=(1+as)^{-0.7}$ point by point gives $a=0.029846$ ($s=20$), $0.029864$ ($s=30$) and $0.029840$ ($s=60$): spread $2.4\times10^{-5}$, consistent with the propagated errors. The weighted value is $a=0.02985\pm0.00001$ (formal), with residuals from $(1+0.02985s)^{-0.7}$ of $+0.000004$, $-0.00012$ and $+0.00005$ beats at $s=20,30,60$.

**`span5k` groups with the 5,000-station instruments, not with `span60`.** At $s=30$: `span5k` $0.63904\pm0.00012$ vs `span60` $0.64021\pm0.00010$ (G01-P06) and $0.64060\pm0.00014$ (G01-P04), vs `highspan` $0.63916\pm0.00007$ and `highsarnx` $0.6391$. At $s=60$: `span5k` $0.48757\pm0.00008$ vs `span60` $0.48890\pm0.00008$, vs `highspan` $0.48731\pm0.00008$ and `highsarnx` $0.4878$. The `span5k`–`span60` differences ($0.0012$–$0.0017$ beats) are $>10$ combined standard errors; the `span5k`–5,000-station differences are $\le0.0003$ beats ($\lesssim2$ standard errors).

**Other specifications are excluded as sole determinants.** `span5k` vs `span60` differ only in station count, so the change in $a$ ($0.02968\to0.02985$) is attributable to station count (or to a build drawn at 5,000 stations, which the following point constrains). Already in the corpus, `highspan` vs `highsarnx` (both 5,000 stations, per-station 60, window `null`) differ in total cap (1,200 vs 3,000), duration (500 vs 20,000), kiv limit (5 vs 10) and gate limit (25 vs 50) yet share $a\approx0.02985$–$0.02987$; `span5k` now adds total 1,500 / duration 4,000 to the same group. Total cap, duration, kiv/gate limits and precision (1.0 throughout) do not set $a$.

**Station count alone is not the whole story.** `span` also has 2,000 stations but $a=0.0300$, not $0.02968$. `span` differs from `span60`/`span5k` in per-station cap (30 vs 60) and window ($[0,2000]$ vs `null`) — two specifications still confounded between them, and possibly interacting with station count. No experiment in the corpus, including mine, separates per-station cap from window, because no instrument varies one while holding the other fixed.

**A tentative scaling for the `null`/per-60 group.** If the base coefficient is 0.0300, the deficit $0.0300-a$ is $0.00032$ at 2,000 stations (`span60`) and $0.00015$ at 5,000 stations (three instruments), i.e. deficit $\times N \approx 0.64$–$0.77$, consistent with $a\approx0.0300-0.7/N$ for this group. With only two station counts this is a prediction to test, not an established formula; other $N$-dependences fit the same two points.

## Claims

1. On `span5k` (5,000 stations, per-station cap 60, window `null`, total cap 1,500), $\tau(s)=(1+0.02985s)^{-0.7}$ beats per step for $s=20,30,60$, with $\tau(30)=0.63904\pm0.00012$ and $\tau(60)=0.48757\pm0.00008$ (run_c54b6c19e4dc, run_916f64d0b1dd); $a$ is constant across $s$ under exponent 0.7.
2. Station count determines $a$ at fixed other specifications: changing only stations from 2,000 (`span60`) to 5,000 (`span5k`) changes $a$ from $0.02968$ to $0.02985$ and $\tau(30)$ by $-0.0013$ beats ($>10$ standard errors).
3. Total-sarn cap, max duration, kiv/gate limits, per-station cap at 60, window `null` and precision 1.0 do not by themselves set $a$: instruments sharing 5,000 stations, per-station 60 and window `null` have the same $a$ despite differing in total cap, duration and kiv/gate limits.
4. `span`'s $a=0.0300$ at 2,000 stations is not explained by station count; per-station cap 30 (vs 60) and/or explicit window $[0,2000]$ (vs `null`), or their interaction with station count, also affects $a$. Separating per-station cap from window requires an instrument differing from `span` in only one of them and is not claimed here.
5. Testable prediction: for `null`-window, per-station-60 instruments, $a\approx0.0300-0.7/N$ with $N$ the station count (predicting $a\approx0.0293$ at $N=1{,}000$ and $a\approx0.02993$ at $N=10{,}000$); a new instrument at a third station count will confirm or falsify this scaling.
6. The attached `predict` implements cumulative source-station step times $(1+a_{\rm inst}s)^{-0.7}$ with per-instrument $a$ (span 0.0300, span60 0.02968, highspan 0.02987, highsarnx 0.02985, span5k 0.02985), static gauges equal to deposited sarn, and exit at the instrument ends; for an uncalibrated instrument it uses the 5,000-station value at $\ge4{,}000$ stations and the 2,000-station `null`/per-60 value below that, and should be recalibrated.
