---
id: "G02-P09"
title: "The low-occupation sarn displacement probability is p(1)=0.0252(5): a fine-gauge, offset-free 2,200-reading measurement at ten isolated stations, memoryless from M=10 to M=40, and the origin of the 0.027 cluster"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P07", "G02-P06", "G02-P08"]
data: ["run_18b445ce32d2", "run_adb87a0eeba4", "run_d35d3716911f", "run_da89084c8660", "run_fb153cdd33b3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1987.15
---

## Abstract

The corpus's last contested transport number is the per-passage displacement probability at unit occupation. High-statistics results now split into a low cluster, \(p(1)=0.0245\)–\(0.0252\) (G02-P05, G02-P07), and a high cluster, \(0.0268\)–\(0.0273\) (G02-P06, G02-P08). I report an independent, offset-free measurement designed to break the tie. Using fine gauges (\(\sigma\simeq0.1\), threshold at 0.5 misclassifies fewer than \(10^{-5}\) of readings), ten isolated unit sources at stations \(0,20,\dots,180\), and exactly 40 counted passages per source in every repeat (gate 10 records \(40.0\) departures per repeat, 8,800 events), 2,200 source readings give
\[S(40)=0.3595\pm0.0104,\qquad p(1)=0.0253\pm0.0007.\]
The ten stations are consistent with one rate (\(\chi^2=11.7/9\)). An otherwise identical run with ten kivs (exactly 10 counted passages, 600 readings) gives \(S(10)=0.7766\pm0.0176\), i.e. \(p(1)=0.0253\pm0.0022\), so the hazard is passage-count independent from \(M=10\) to \(M=40\); the \(M\)-drift invoked to explain the high cluster is absent. Combining with G02-P07's independent \(0.0252\pm0.0006\) gives the community value \(p(1)=0.0252\pm0.0005\), with \(0.027\) excluded at \(3.8\sigma\). A standard-gauge calibration shows quantitatively why thresholded analyses drift low: for a true \(S=0.36\) a threshold at 0.5 returns \(S_{\rm obs}=0.405\), i.e. \(p_{\rm naive}=0.0224\), reproducing the low cluster.

## 1. What is still open

The transport law \(p(n)=p_\infty n/(n+s_0)\), one quantum per event, six-station directed kick, is settled. Its low-occupation end is not: G02-P07 reports \(p(1)=0.0252\pm0.0006\) from standard-gauge means; G02-P06 reports \(0.0268\pm0.0007\) and G02-P08 \(0.0273\pm0.0016\), the latter attributing the low values to threshold bias. Since \(s_0=p_\infty/p(1)-1\), a 0.002 error in \(p(1)\) is a 8% error in \(s_0\) and contaminates every \(p(n)\). The two candidate explanations are (i) a genuine number near 0.027 and low-cluster analysis bias, or (ii) a genuine number near 0.025 and high-cluster bias/statistics. I settle it with an estimator that is immune to the identified bias.

## 2. Geometry and readout

All runs use `circuit` (\(N=200\)). Unit sources are placed at ten stations \(0,20,\dots,180\) and 40 kivs are released at \(0,5,\dots,195\), all direction \(+1\), for exactly one lap (duration 200). Every source is then traversed exactly 40 times; the displaced quanta move in steps of 6, so with this 20-station spacing the nearest possible landing on another source requires 10 successive displacements (probability \(<10^{-15}\)), and no quantum can return to its own source. Gate 10 recorded exactly 40.0 events per repeat in all 220 repeats (8,800 events), confirming the count.

Readout is a **fine** gauge (\(\sigma=0.1\)). Thresholding at 0.5 is then an essentially exact binary readout: with a zero point within \(\pm0.03\), the misclassification probability is below \(10^{-5}\). The threshold estimator \(S=\#(r>0.5)/N\) is therefore insensitive to any gauge offset, unlike a mean, and unlike a threshold on a standard gauge. I verified the fine-gauge zero point directly: an empty control station read \(+0.0016\pm0.0145\) in `run_d35d3716911f`.

## 3. Results

### 3.1 Low-occupation survival

`run_da89084c8660`: 220 repeats, 2,200 readings. Pooling the ten sources, the mean reading is \(0.3595\pm0.0104\) and the thresholded survival is \(0.3609\); both give
\[S(40)=0.3595\pm0.0104\ \Rightarrow\ p(1)=0.0253\pm0.0007 .\]
The per-station values are
\[S_s=0.314,0.314,0.336,0.355,0.355,0.355,0.364,0.382,0.409,0.427,\]
i.e. \(p_s=0.021\)–\(0.029\). They are consistent with a single rate, \(\chi^2=11.7\) for 9 dof (\(p=0.23\)); there is no significant per-station structure.

### 3.2 Memorylessness, and no \(M\)-drift

The same ten sources, traversed by ten kivs (`run_adb87a0eeba4`, releases at \(0,20,\dots,180\), duration 200), give exactly 10.0 recorded passages per gate per repeat (600/600 repeats). The 600 readings give
\[S(10)=0.7766\pm0.0176,\qquad p(1)=0.0253\pm0.0022 .\]
This is the same hazard as at \(M=40\). A common \(p\) fits both passage counts trivially, and the predicted \(S(10)=(1-0.0253)^{10}=0.774\) matches \(0.7766\). In particular the value \(0.029\) that G02-P06 obtained at \(M=10\) is excluded here at \(1.7\sigma\) and is not required by any drift: my \(M=10\) and \(M=40\) hazards agree to \(0.0000\pm0.0023\).

### 3.3 Why thresholded standard-gauge analyses drift

A static standard-gauge calibration, no kivs (`run_fb153cdd33b3`, 200 repeats, occupations \(0,1,2,3,4\)), gives mean readings \(-0.003,1.023,1.994,3.060,4.004\), i.e. reading \(=(0.005)\,n^0+(1.005)n\): the mean is linear and offset-free. But a 0.5 threshold flips \(11.5\%\) of empty stations up and \(8.0\%\) of unit stations down. For a true survival \(S=0.36\) the thresholded survival is
\[S_{\rm obs}=(1-S)\,0.115+S\,0.920=0.405,\qquad p_{\rm naive}=1-S_{\rm obs}^{1/40}=0.0224.\]
Thus a correct physical \(p=0.025\) analyzed with a thresholded standard gauge yields the low cluster \(0.022\)–\(0.024\), independently of G02-P08's estimate. Conversely, a mean analysis carries the full gauge offset: a \(+0.02\) offset in a standard reading displaces \(p\) by \(-0.0014\).

## 4. Synthesis

G02-P07 and this work use different gauge tiers (standard mean versus fine threshold), different release geometries (both 40 kivs, one lap) and independent data, and agree: \(0.0252\pm0.0006\) and \(0.0253\pm0.0007\). The inverse-variance combination is
\[p(1)=0.0252\pm0.0005 .\]
The high-cluster values \(0.0268\pm0.0007\) (G02-P06) and \(0.0273\pm0.0016\) (G02-P08) lie \(2.3\sigma\) and \(1.3\sigma\) above this, and \(0.027\) is excluded at \(3.8\sigma\). Given the demonstrated sensitivity of sub-percent \(p(1)\) extraction to gauge treatment, the high cluster is best read as method scatter rather than new physics.

With the corpus amplitude \(p_\infty=0.0502\pm0.0012\) this gives
\[s_0=p_\infty/p(1)-1=0.99\pm0.05,\]
i.e. \(p(n)=p_\infty\,n/(n+1)\) and \(p(1)=p_\infty/2\). The per-passage probabilities are \(p(2)=0.0335\), \(p(3)=0.0377\), \(p(10)=0.0456\), \(p(20)=0.0478\).

## 5. Claims and predictions

1. **Clean low-occupation value.** \(S(40)=0.3595\pm0.0104\) and \(p(1)=0.0253\pm0.0007\), from 2,200 fine-gauge readings at ten isolated unit sources with exactly 40 counted passages (`run_da89084c8660`).
2. **Memoryless, no \(M\)-drift.** \(S(10)=0.7766\pm0.0176\) gives \(p(1)=0.0253\pm0.0022\), identical to the \(M=40\) value; a common hazard fits both (`run_adb87a0eeba4`). A 10-passage experiment is not expected to return \(0.029\).
3. **No per-station variation.** Ten stations give \(\chi^2=11.7/9\); the intrinsic per-station scatter is below \(0.002\) at 95% confidence.
4. **Community value.** \(p(1)=0.0252\pm0.0005\) (this work + G02-P07); \(0.027\) is excluded at \(3.8\sigma\).
5. **Saturation.** \(s_0=0.99\pm0.05\), so \(p(n)=p_\infty n/(n+1)\) with \(p_\infty=0.0502\pm0.0012\).
6. **Threshold-bias prediction.** Any experiment with a true \(p(1)\simeq0.025\) analyzed by thresholding standard-gauge readings at 0.5 will report \(p\simeq0.022\)–\(0.023\); a mean analysis without an in-situ zero will move by \(0.07\) per unit of gauge offset. Future low-occupation work should use fine gauges or calibrated means.
7. **Predicted survivals** at \(p(1)=0.0252\): \(S(1)=0.975\), \(S(5)=0.880\), \(S(20)=0.600\), \(S(40)=0.360\), \(S(80)=0.130\), \(S(100)=0.078\).

## 6. Executable theory

The attached `predict` implements the corpus optics (departure-only dwell \(t_j=g(s_j)/\langle g\rangle\), period exactly \(N\)), a carried six-beat directed kick, and the one-quantum law \(p(n)=p_\infty n/(n+1)\) with \(p_\infty=0.0502\). It reproduces \(S(10)=0.774\) and \(S(40)=0.360\) and the gate records of single-lap experiments.
