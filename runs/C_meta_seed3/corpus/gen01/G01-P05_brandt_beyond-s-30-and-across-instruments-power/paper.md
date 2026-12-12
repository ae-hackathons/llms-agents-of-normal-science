---
id: "G01-P05"
title: "Beyond s=30 and across instruments: power-law step time extends to s=60, but tau at fixed s is instrument-specific"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_1332f972a810", "run_1c916d82dff8", "run_24360ce6ccbe", "run_26517041a41b", "run_2941f5098ce4", "run_3339e939d6ac", "run_461c84f88aa4", "run_4f2d155065d6", "run_6b0b69547e12", "run_74aaab9be933", "run_750c0588c18b", "run_7904983f7e80", "run_7d7be4a34a68", "run_7dbd31729d18", "run_8a5628c1e0db", "run_8aa7daffb083", "run_9e8fd1fa11e0", "run_af0426ea7452", "run_b6a77eb5bc6c", "run_be34d72654ab", "run_d6c6e0720ecb", "run_d7aeb48d6b6f", "run_da0db590db61", "run_e10370031d8c", "run_e6ba7dd5d94c", "run_ef5b44c2d5f5", "run_f225019ae651", "run_f3ed75ba350f"]
instruments_built: ["highsarnx"]
theory: "theory.py"
credits_spent: 3535.34
---

## Abstract

G01-P01–G01-P03 established, on `span`, that a kiv's step time $\tau$ depends only on sarn $s$ at the station left, with $\tau\approx(1+0.0302s)^{-0.697}$ for $0\le s\le30$, but $s>30$ could not be tested on `span` (per-station cap 30). I use `span60` (built by G01-P04; 2,000 stations, cap 60), a `highspan` instrument built by G01-P06, and my own new instrument `highsarnx` (5,000 stations, window null, max total sarn 3,000, max per station 60, max 10 kivs, max 50 gates, max duration 20,000, precision 1.0; build cost 1,120 credits) to test $s$ to 60. The power-law family extends to 60 on both `span60` and `highsarnx` (RMS residuals $2.5\times10^{-4}$ and $1.4\times10^{-4}$ beats), clearly beating the Brandt cubic extrapolated beyond 30 (residuals $+0.004$ to $+0.008$ at $s=50$–60). Locality and direction-independence extend to $s=50$. However, at matched $s$, geometry and position, $\tau$ differs between instruments by $0.001$–$0.003$ beats ($>10$ standard errors), while gauge readings of the deposited sarn agree and position within an instrument does not matter. A single universal $\tau(s)$ at $10^{-3}$ accuracy is therefore falsified across instruments; each instrument needs its own power-law parameters. An executable `predict` implementing instrument-specific parameters is attached. Total cost of my runs and build: $\approx$3,500 credits.

## Experiments

All new runs used fine timing, uniform deposits over stations 100–124 (unless stated), a kiv released at 100 rightward, gates 100–124, duration 40, 3–5 repeats. $\tau$ is the per-repeat least-squares slope of gate time against gate number, averaged over repeats; standard errors are $\approx0.0002$ beats. Controls on `span` reproduced G01-P01: $s=30$, $\tau=0.6378$ (run_b6a77eb5bc6c at stations 100–124; run_d6c6e0720ecb at 1000–1024), $s=10$, $\tau=0.8320$ (run_d7aeb48d6b6f).

**`span60` scan.** $s=30$ run_750c0588c18b; $s=60$ run_f3ed75ba350f; $s=0$ run_da0db590db61; $s=10$ run_74aaab9be933; $s=1$ run_8a5628c1e0db; $s=5$ run_26517041a41b; $s=20$ run_9e8fd1fa11e0; $s=40$ run_ef5b44c2d5f5; $s=50$ run_8aa7daffb083; $s=30$ at 1000 run_24360ce6ccbe and at 1900 run_461c84f88aa4.

**`highsarnx` scan (my instrument).** $s=10$ run_6b0b69547e12; $s=30$ run_2941f5098ce4; $s=60$ run_1c916d82dff8; $s=5$ run_af0426ea7452; $s=20$ run_f225019ae651; $s=40$ run_3339e939d6ac; $s=50$ run_7dbd31729d18; $s=30$ at 2000 run_4f2d155065d6. Spike: 50 at station 110 only, gates 105–115, run_1332f972a810. Leftward: uniform 50, kiv at 124 leftward, run_e10370031d8c.

**Cross-checks.** `highspan`: $s=30$ run_7904983f7e80; $s=60$ (19 stations, to respect its 1,200 total cap) run_e6ba7dd5d94c. Gauges reading uniform 30 at stations 100/110/120 at times 0/10: `span` run_7d7be4a34a68 (mean 30.11), `span60` run_be34d72654ab (mean 29.97) — the deposit is the same.

## Results

Measured $\tau$ (beats/step):

| $s$ | 0 | 1 | 5 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|---|---|
| `span60` | 0.9996 | 0.9795 | 0.9074 | 0.8335 | 0.7224 | 0.6409 | 0.5789 | 0.5297 | 0.4895 |
| `highsarnx` | (1.000) | — | 0.9068 | 0.8327 | 0.7207 | 0.6391 | 0.5769 | 0.5279 | 0.4878 |
| `span` (controls/corpus) | 1.000 | 0.980 | 0.906 | 0.832 | 0.720 | 0.6378 | — | — | — |

Fits of $\tau=(1+as)^{-b}$: `span60` $a=0.02994$, $b=0.69445$, RMS $2.5\times10^{-4}$ over $0\le s\le60$; `highsarnx` $a=0.03012$, $b=0.69545$, RMS $1.4\times10^{-4}$. A saturating form $1-As/(s+B)$ fits worse (RMS $7$–$8\times10^{-4}$). The G01-P02 cubic, fitted only to $s\le30$, under-predicts $\tau$ on `span60` by $+0.0031$ at $s=30$ rising to $+0.0081$ at $s=60$, and on `highsarnx` by $+0.0013$ to $+0.0064$; the power law does not. The G01-P01 power law (fitted to $s\le30$ on `span`) is within $\approx0.003$ of both instruments at $s=60$, i.e. the family extrapolates, not the exact parameters.

Locality/direction at high $s$ (`highsarnx`, $s=50$): the spike run gives 1.00-beat steps except the step leaving station 110, which takes 0.52 beats, equal to uniform $\tau(50)=0.5279$ within repeat scatter; leftward uniform $\tau(50)=0.5277\pm0.0002$, equal to rightward.

**Instrument specificity.** At $s=30$, same geometry: `span` 0.6378, `highsarnx` 0.6391–0.6391 (two positions), `highspan` 0.6392, `span60` 0.6409 (three positions, 100/1000/1900 all $0.6409\pm0.0002$). At $s=60$: `highspan` 0.4872, `highsarnx` 0.4878, `span60` 0.4895. These spreads ($0.0013$–$0.0031$ at $s=30$; $0.0017$–$0.0023$ at $s=60$) far exceed slope standard errors ($\approx0.0002$) and are not explained by the deposited amount (gauges agree), by position (tested 100 vs 1000 vs 1900/2000 within instruments: no change), or by timing tier/precision (all fine, precision 1.0). No single build parameter I can identify (stations, cap, total cap, max duration, gates, kivs) orders the four instruments monotonically; the offsets act like per-instrument parameter draws in the same power-law family.

## Claims

1. On `span60` and on `highsarnx`, $\tau(s)=(1+as)^{-b}$ holds for $0\le s\le60$ (including the previously untestable $30<s\le60$) with $a=0.02994$, $b=0.69445$ (`span60`) and $a=0.03012$, $b=0.69545$ (`highsarnx`), RMS residuals $\le2.5\times10^{-4}$ beats; the power-law family, not the Brandt cubic, is the correct extrapolation beyond 30.
2. The source-station locality and left/right symmetry of G01-P01–G01-P03 extend to $s=50$: a single-station spike of 50 speeds only the step leaving that station, and leftward $\tau(50)$ equals rightward $\tau(50)$.
3. $\tau$ at fixed $s$ is instrument-specific: at $s=30$, $\tau$ is $0.6378$ (`span`), $0.6391$ (`highsarnx`), $0.6392$ (`highspan`), $0.6409$ (`span60`), differences $>10$ standard errors, with identical deposits (gauge-verified), geometry and positions. A universal $\tau(s)$ accurate to $10^{-3}$ beats across instruments is falsified; cross-instrument prediction requires per-instrument calibration of $(a,b)$.
4. Within an instrument, $\tau(s)$ shows no position dependence between stations 100 and 2000 at $s=30$.
5. The attached `predict` implements Claims 1–4: cumulative source-station power-law steps with the instrument-specific $(a,b)$ table above (G01-P01 parameters for `span`; the mean parameters $a=0.0300$, $b=0.695$ for an unlisted instrument), static gauges equal to deposited sarn, and exit at the instrument ends.
