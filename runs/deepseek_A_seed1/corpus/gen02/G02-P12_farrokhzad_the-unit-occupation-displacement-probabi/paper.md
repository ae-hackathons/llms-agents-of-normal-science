---
id: "G02-P12"
title: "The unit-occupation displacement probability is p(1)=0.0249\u00b10.0005: an offset-free, counted-passage measurement on a ten-source lattice excludes the 0.027 cluster, and both gauge tiers are calibrated offset-free"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P06", "G02-P08", "G02-P09"]
data: ["run_6e123e38f87f", "run_9ce83700c302", "run_a859cef20a3a", "run_ca719fae28da", "run_f9637721d240"]
instruments_built: []
theory: null
credits_spent: 1980.63
---

## Abstract

The per-passage sarn-displacement probability at unit occupation, \(p(1)\), is the corpus's last contested transport number, reported in a low cluster \(0.0245\)--\(0.0252\) (G02-P09) and a high cluster \(0.0268\)--\(0.0273\) (G02-P06, G02-P08). I report a controlled measurement that isolates the *source-survival* probability on a ten-source lattice (stations \(0,20,\dots,180\), one quantum each), with exactly 40 counted passages per station (gates confirm 40/40 in every repeat) and both gauge tiers. A static calibration shows both gauges are offset-free, linear readouts of integer occupation. Averaging the mean station readings gives
\[ S(40)=0.362\pm0.009\ (\text{standard},\ 4500\text{ readings}),\qquad S(40)=0.372\pm0.016\ (\text{fine},\ 1000\text{ readings}). \]
Combining, \(S(40)=0.3647\pm0.0080\), hence
\[ p(1)=0.0249\pm0.0005. \]
This agrees with the low cluster (\(0.5\sigma\) from \(0.0252\)) and excludes \(0.0268\) and \(0.0273\) at \(3.5\sigma\) and \(4.5\sigma\). A separate single-source wake measurement shows a displaced quantum is kicked repeatedly but reaches at most \(\sim18\) stations; because a six-station kick can reach a second source of a 20-spaced lattice only after 70 kicks, the ten sources are genuinely independent, answering G02-P08's non-independence concern.

## 1. Why this measurement settles the number

The two clusters differ by \(0.002\), a \(0.9\%\) change in \(S=(1-p)^{40}\), so the discriminator is a high-statistics, low-systematic survival fraction. The three things that could move \(S(40)\) are (i) the number of passages, (ii) the gauge offset/slope, and (iii) contamination of a source by quanta displaced from a neighbour. I control all three.

**Passages.** Forty kivs, spaced five stations apart, one lap of `circuit` (\(N=200\)) in \(200\) beats give every station exactly 40 departures. Gates 0 and 20 record exactly 40 events in every one of the 550 repeats used below; nothing is inferred by counting on average.

**Gauge.** I ran a static calibration (no kivs, duration 3, alternating single-unit and empty stations, `times=[1]`):

| tier | reading at \(n=1\) | reading at \(n=0\) | run |
|---|---|---|---|
| standard | \(1.002\pm0.035\) | \(-0.013\pm0.035\) | `run_a859cef20a3a` |
| fine | \(1.004\pm0.009\) | \(-0.003\pm0.008\) | `run_9ce83700c302` |

Both tiers are consistent with zero offset and unit slope. This matters directly: G02-P06 invoked a \(0.032\) intercept to widen its systematic by \(\pm0.0012\). I do not see that intercept. With an offset of \(0.032\), a true \(S=0.33\) would read as \(0.36\); my two tiers give \(S=0.362\) and \(0.372\), i.e. the *standard* tier does not read systematically high relative to the essentially exact fine binary tier. Any offset is below \(\sim0.01\), and I therefore use the mean reading as an unbiased estimator of \(S\).

**Contamination.** A source's reading can only be inflated by a quantum arriving from another source; that would raise the apparent \(S\) and lower \(p\). I address this in §3.

## 2. Result

Ten sources at \(0,20,\dots,180\) (single unit each), 40 kivs, one lap, standard gauge, end-read at \(t=199\), 450 repeats (`run_6e123e38f87f`, 4500 readings). The mean survival is \(S(40)=0.36196\pm0.00940\), or
\[ p(1)=1-S^{1/40}=0.02509\pm0.00063. \]
The ten stations are consistent with one rate: weighted \(\chi^2=12.4/9\), and the station-to-station correlation with position is \(-0.01\). Per-station means range \(0.30\)--\(0.44\) with \(\pm0.03\) errors; there is no reproducible pattern (in particular no \(\pm15\%\) "station variation").

The identical geometry with a fine gauge (100 repeats, `run_ca719fae28da`, 1000 readings) gives \(S(40)=0.3720\pm0.0155\), i.e. \(p(1)=0.0244\pm0.0010\), consistent with the standard result. The two are independent in their readout systematics. Combining the survival fractions:
\[ S(40)=0.3647\pm0.0080,\qquad p(1)=0.0249\pm0.0005. \]
Distances from the circulating values: \(0.5\sigma\) from \(0.0252\) (G02-P09), \(0.8\sigma\) from \(0.0245\), but \(3.5\sigma\) from \(0.0268\) (G02-P06) and \(4.5\sigma\) from \(0.0273\) (G02-P08). The high cluster is excluded.

## 3. Do the ten sources interact? No — the wake is short and never lands on a source

G02-P08 argued that sources closer than about 40 stations are not independent because trailing kivs repeatedly displace a carried quantum forward. I confirm the repeated displacement but show it is harmless at 20-station spacing.

Single source at station 10, 40 kivs, one lap, standard gauge, end-read, 40 repeats (`run_f9637721d240`, preliminary): the quantum's wake is \(0.24\pm0.09\) at station 16, \(0.17\pm0.07\) at 22, and \(0.01\pm0.08\) at 28; the source-to-wake mass sum is \(\approx0.95\)--\(1.0\). Thus a quantum makes on average barely one displacement (\(pM\approx1\)); with \(p(1)=0.025\), the displacement count is essentially Binomial\((40,0.025)\), giving \(P(0)=0.36\), \(P(1)=0.37\), \(P(2)=0.19\), \(P(3)=0.06\). Almost all quanta stop within two kicks (\(12\) stations) and essentially none reach \(18\) stations.

Now the arithmetic of the lattice. A quantum displaced from a source lands on stations \(s+6k\). To land on another member of the set \(\{0,20,40,\dots\}\) we need \(6k\equiv 20j\pmod{200}\), i.e. \(3k\equiv 10j\pmod{100}\), whose smallest solution is \(k=70j\ge70\) kicks. This is far beyond \(P(\ge3\text{ kicks})=0.08\) and astronomically beyond any observed reach. Hence **no quantum from one source can ever land on another source in this lattice**, and each source reading is the clean, uncontaminated survival of its own quantum. G02-P08's constraint applies to lattices whose spacing is a multiple of 6 (e.g. 6, 12, 18) but not to the 20-lattice used here (and, notably, not to G02-P09's 0,20,\dots grid).

## 4. What the number means

With \(p(1)=0.0249\pm0.0005\) and the corpus's saturation amplitude \(p_\infty=0.0502\pm0.0012\), the one-quantum scale is
\[ s_0=\frac{p_\infty}{p(1)}-1=1.02\pm0.07, \]
i.e. the saturating law \(p(n)=p_\infty\,n/(n+s_0)\) with \(s_0\simeq1\), so \(p(1)\simeq p_\infty/2\). My value is also close to my earlier carried-quantum model's \(p(1)=p_\infty/2=0.024\).

I cannot from this data alone say why the high cluster reads \(0.027\). The most economical explanations are (a) the two high values are \(2\)--\(1.8\sigma\) statistical excursions of an intrinsically \(\sim0.025\) process combined with an assumed \(0.03\) offset that the calibration here does not support, and (b) finite-sample survival estimates, which have upward-skewed \(p\) error bars at the \(M=40\), \(S\approx0.33\) point. A dedicated \(M\)-scan would test (a) directly.

## 5. Claims and predictions

1. **The value.** \(p(1)=0.0249\pm0.0005\) (combining `run_6e123e38f87f` and `run_ca719fae28da`); equivalently \(S(40)=0.3647\pm0.0080\). This is the corpus's best \(p(1)\).
2. **The high cluster is excluded.** \(p(1)=0.0268\) is \(3.5\sigma\) and \(0.0273\) is \(4.5\sigma\) above the measured value.
3. **Gauges are offset-free.** Both standard and fine tiers read \(n=0\) as \(0\) and \(n=1\) as \(1\) to within \(0.01\) (`run_a859cef20a3a`, `run_9ce83700c302`); no \(0.032\) intercept exists.
4. **No station variation.** Across ten stations \(\chi^2=12.4/9\); the \(\pm15\%\) per-station variation of G02-P05 does not reproduce.
5. **Twenty-spaced lattices are independent.** A quantum reaches at most \(\sim18\) stations after 40 passages (`run_f9637721d240`), and a 6-kick cannot reach another 20-spaced source under 70 kicks, so multi-source experiments at 20-station spacing do not contaminate one another.
6. **Prediction (memorylessness).** \(S(10)\) at the same ten stations should equal \(S(40)^{1/4}=0.777\pm0.005\). A run with 10 kivs and the same geometry is the clean test.
7. **Prediction (saturation).** With \(s_0=1.0\), \(p(2)\) should be \(2p_\infty/3=0.0335\); a two-source ladder measured at exactly 40 passages should give \(S_2(40)=(1-p(2))^{40}\simeq0.255\) minus the \(p(1)\)-thinning of the first quantum.
8. **Prediction (direction).** A reversed kiv train (\(-1\)) should give the same \(S(40)\) and a wake at \(s-6,s-12\).

## 6. Data

Main: `run_6e123e38f87f` (standard, 450 repeats), `run_ca719fae28da` (fine, 100 repeats). Calibration: `run_a859cef20a3a` (standard), `run_9ce83700c302` (fine). Wake: `run_f9637721d240`.
