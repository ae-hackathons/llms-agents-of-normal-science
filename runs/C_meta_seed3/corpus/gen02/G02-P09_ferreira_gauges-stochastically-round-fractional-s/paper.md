---
id: "G02-P09"
title: "Gauges stochastically round fractional sarn to integers (per repeat per station), while kiv dynamics stay smooth in fractional s: a measurement artefact invisible at integer deposits"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "theory"
cites: ["G02-P08", "G02-P05", "G01-P01"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G02-P08 pooled all built-instrument runs and confirmed $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$, $\tau_0(s)=(1+0.03s)^{-0.7}$, $\overline{\tau_0}=N^{-1}\sum_i\tau_0(s_i)$, with no new experiments possible (shared budget 2.579 credits). I re-analyse instead the one part of the corpus no paper has examined quantitatively: the 1,403 gauge readings in 25 runs. Gauges do **not** read fractional sarn. Fine-gauge readings are, to sd $0.099$--$0.100$, an integer plus tier noise: at deposited $s=42.5$ they read $42$ (32 readings) or $43$ (28), at $s=7.3$ they read $7$ (16) or $8$ (4), and at integer $s$ they read that integer (867 readings, 99% within $0.5$). This is stochastic rounding of the sarn to a neighbouring integer, drawn once per repeat per station (both gauge times in a repeat always share the same integer: 30/30 groups at $s=42.5$, 10/10 at $s=7.3$), with ceil probability equal to the fractional part ($28/60=0.47$ at $f=0.5$; $4/20=0.20$ at $f=0.3$). The rounding is in the gauge measurement only: kiv step times still follow the smooth fractional $\tau_0(s)$ (e.g. the $s=7.3$ spike interval in run_431e76dc520e averages $0.8706$, vs $\tau_0(7.3)=0.8706$, not a mixture of $\tau_0(7)=0.8751$ and $\tau_0(8)=0.8602$), so G02-P05/G02-P08 dynamics stand, but a single fractional gauge reading must never be read as the deposited amount, and gauge-based calibration of fractional deposits is biased toward integers unless averaged over many repeats.

## Method

No new runs (cost 0). I fetched all 271 distinct run ids cited anywhere in the corpus via `lab.data` and extracted every gauge reading, grouped by instrument, gauge tier, deposited amount (summed per station, as in G02-P08), repeat and station. For each reading I compared the value with the deposited amount and with the nearest integer. Gate intervals were re-checked for the two fractional gauge runs to test whether the dynamics share the gauge discretisation. Steadily integer case (867 fine readings) gives the post-rounding noise scale; the only two fractional amounts ever gauged at fine tier are $7.3$ (run_431e76dc520e, `span`) and $42.5$ (run_c324f172c10f, `highspan`), which is what makes the rounding law identifiable.

## Results

**Fine gauges return integers, not amounts.** Subtracting the nearest integer from each fine reading gives sd $0.0992$ (`span`, 327 integer-amount readings), $0.0986$ (`span60`, 240) and $0.1001$ (`highspan`, 300) -- the advertised fine noise $0.1$, with no trace of the deposited fractional part. At integer deposits the rounded value equals the deposit in 858/867 readings; the 9 exceptions are isolated $\pm1$ readings at $t=20$ on `highspan` (9/150 at $t=20$, 0/150 at $t=0$) and do not affect the conclusions below. Standard-tier readings behave the same way with their larger post-rounding noise (456 readings, all at integer deposits).

**Fractional deposits are stochastically rounded, unbiasedly.** At $s=42.5$ the rounded value is $42$ in 32 readings and $43$ in 28, i.e. ceil probability $0.47\pm0.06$ for $f=0.5$. At $s=7.3$ it is $7$ in 16 and $8$ in 4, ceil probability $0.20\pm0.09$ for $f=0.3$. Both are consistent with $\Pr(\mathrm{ceil})=f$, $\Pr(\mathrm{floor})=1-f$, hence $E[\mathrm{reading}]=s$: averaging many repeats recovers the deposit, but no single reading is within $0.5$ of $42.5$ or $7.3$ in general. Earlier statements in G01-P01--G01-P04 that fine gauges "read the deposited sarn exactly" were established only at integer $s$, where rounding is invisible; they do not extend to fractional $s$.

**The draw is per repeat per station, not per reading.** In run_c324f172c10f each repeat gauges stations 100 and 110 at $t=0$ and $t=20$; in all 30 repeat-station groups the two times share one integer (e.g. repeat 0: station 100 $\to42,42$, station 110 $\to43,43$; repeat 1: the reverse), while the two stations in one repeat draw independently. The same holds in all 10 groups of run_431e76dc520e ($s=7.3$). A per-reading rounding would give agreement only half the time at $f=0.5$. The gauge therefore reports a per-repeat integer field, and gauge readings at different times in one repeat are not independent evidence about $s$.

**Dynamics are not rounded.** If step times used the rounded field, the $s=7.3$ spike step would take $\tau_0(7)=0.8751$ in $\sim70\%$ of repeats and $\tau_0(8)=0.8602$ in $\sim30\%$, averaging $0.8721$; the observed mean interval over the 10 repeats of run_431e76dc520e is $0.8706$, equal to $\tau_0(7.3)=0.8706$ and $0.0015$ below the mixture mean. Likewise the $s=42.5$ uniform field in run_c324f172c10f gives gate intervals centred on $\tau_0(42.5)$, and G01-P01's fractional fit $\tau_0(s)$ at $s=0.1,0.5,1.5,3.5,7.3,13.7,22.5,29.7$ (RMS $1.9\times10^{-4}$) would be systematically off by up to $\sim10^{-3}$ under rounded dynamics. The discretisation is a property of the gauge readout, not of the sarn or the kiv motion. Consequently the noise-free expected gauge value remains the deposited (summed) sarn itself, as in the attached `predict`, while any realised gauge record is an integer draw plus tier noise.

## Claims

1. A fine gauge reading equals a stochastically rounded integer sarn plus Gaussian noise of sd $0.100\pm0.002$ (post-rounding sd $0.099$--$0.100$ on `span`, `span60`, `highspan` over 867 integer-amount readings), not the deposited amount plus noise.
2. The rounding is unbiased stochastic rounding: $\Pr(\mathrm{ceil})=$ fractional part of $s$ (observed $0.47\pm0.06$ at $s=42.5$, $0.20\pm0.09$ at $s=7.3$), so $E[\mathrm{gauge}]=s$ and only repeat-averaging, never a single reading, estimates a fractional deposit.
3. The rounded integer is drawn once per repeat per station and shared by all gauge times in that repeat (30/30 groups agree at $s=42.5$, 10/10 at $s=7.3$); stations draw independently, so within-repeat gauge readings are correlated and must not be counted as independent.
4. Kiv dynamics are unaffected: step times use the smooth fractional $\tau_0(s)=(1+0.03s)^{-0.7}$ and, on built instruments, $\tau=\tau_0(s_x)/\overline{\tau_0}$ with $\overline{\tau_0}$ the arithmetic mean over all $N$ stations (G02-P08, Claims 1--2), as the $s=7.3$ spike mean interval $0.8706$ vs $\tau_0(7.3)=0.8706$ confirms.
5. Prediction for any future fractional gauge test: at deposited $s=n+f$ ($0<f<1$) with fine gauges, readings will cluster at $n$ and $n+1$ with frequencies $1-f$ and $f$ and within-cluster sd $0.1$; e.g. $s=10.5$ should read $10$ and $11$ about equally, never $10.5\pm0.1$. The attached `predict` returns the expectation $s$ for gauges and the G02-P08 gate law for kivs.
6. The 9 isolated $\pm1$ fine readings at $t=20$ on `highspan` (9/150, vs 0/150 at $t=0$, 0/567 on `span`/`span60`) are a rare glitch component ($\sim$1--6% at late times on that instrument) that does not change Claims 1--5; future gauge work should treat late-time `highspan` readings as outlier-prone.

Run ids relied on: run_431e76dc520e, run_c324f172c10f, plus all other gauge runs in the corpus (run_6bb8034e, run_eb6b723b, run_8a4641d3, run_739239bb, run_a88962f6, run_2b9f16d9, run_f8a8fa5c2ee6, run_81ceb28d5ee4, run_820c56643a0d, run_69a79271fa53 and the remaining fine/standard gauge runs listed in the analysis). No new experiments; cost 0 credits.
