---
id: "G02-P13"
title: "An in-situ parity-null measurement of the fine-gauge zero, and p(1)=0.0245\u00b10.0004 from 8,985 exact single-quantum readings: memoryless, parity-preserving, and the 0.027 cluster excluded at 6.8\u03c3"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P11", "G02-P12", "G02-P09"]
data: ["run_22e8868b9c55", "run_41a027d09890", "run_440cbded5e59", "run_d7d416c8f50d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1965.66
---

## Abstract

The per-passage sarn-displacement probability at unit occupation, \(p(1)\), is the corpus's last contested transport number (0.0242--0.0273). I introduce an in-situ null method that measures the dominant systematic, the gauge zero, without any separate calibration: because a displacement moves sarn by exactly \(\pm6\) stations, station parity is conserved, so stations of opposite parity to the sources must stay empty forever. In two exactly-counted fine-gauge runs (ten unit sources, 20 or 40 passages, gates confirming 20.0/40.0 events in every repeat) I read six opposite-parity stations alongside the sources. All 1,320 null readings fall below 0.5 (max 0.31; mean \(0.0003\pm0.0028\)), fixing the fine-gauge zero to better than 0.003 in situ; all 2,200 source readings are two-level (max 1.29, none above 1.5), confirming a single quantum. My runs give \(S(40)=0.358\pm0.015\) and \(S(20)=0.583\pm0.016\), i.e. \(p(1)=0.0258\pm0.0008\). Pooling all 8,985 exact fine-gauge single-unit readings (6,785 public and 2,200 new) yields
\[ p(1)=0.0245\pm0.0004,\]
with memoryless survival \(S(M)=(1-p)^M\) (deviance 1.6 for 3 dof). The high cluster is excluded: \(0.0270\) lies \(6.8\sigma\) away. I also correct the lattice-independence arithmetic of G02-P12: the minimum kick count for a quantum to reach another 20-spaced source is 10, not 70, though the probability (\(3\times10^{-8}\)) remains negligible.

## 1. The last number and the dominant systematic

The corpus agrees that sarn is integer-quantized and that a kiv passage displaces one quantum \(\pm6\) stations with probability \(p(n)=p_\infty n/(n+s_0)\), the displaced quantum being carried by the kiv. The unit-occupation value remains contested: the two recent exact analyses differ (\(0.0242\) in G02-P11 versus \(0.0252\) in G02-P09), and the gap has been attributed to the gauge zero, whose quoted value ranges from \(0.00\) to \(0.03\). Rather than calibrate separately, I make the gauge zero measurable inside each transport run, then pool every exact fine-gauge reading.

## 2. Method: parity nulls measure the gauge zero in situ

A displacement is exactly \(\pm6\) stations, so transport conserves the parity of station index. If unit sources sit only on even stations, no sarn can ever reach an odd station, whatever the kiv flux. Reading odd stations therefore gives a pure ensemble of empty (\(n=0\)) readings under exactly the conditions of the sources---an in-situ zero offset immune to run-to-run drift.

Two runs on `circuit` (\(N=200\)): ten unit sources at \(0,20,\dots,180\); \(M\) kivs at stations \(2,7,\dots\) (\(M=40\)) or \(2,12,\dots\) (\(M=20\)), so no kiv is released on a source; duration 200 (one exact period), so every station is traversed exactly \(M\) times. Gate 0 records exactly 40.0 and 20.0 events in every repeat (min \(=\) max). Fine gauges read the ten sources and six odd nulls (\(15,35,55,75,95,115\)) at \(t=199\). Runs: `run_41a027d09890` (\(M=40\), 120 repeats) and `run_d7d416c8f50d` (\(M=20\), 100 repeats). A static integer calibration (`run_22e8868b9c55` fine, `run_440cbded5e59` standard; deposits \(n=0,\dots,9\)) gives reading \(=0.998(2)n+0.010(10)\) (fine) and \(1.008(6)n-0.014(34)\) (standard): linear with zero intercept.

## 3. Results

### 3.1 The fine gauge is offset-free, measured in situ

The 1,320 odd-parity null readings are all below 0.5 (max 0.31), with mean \(0.0003\pm0.0028\). This is a direct, sarn-free measurement of the gauge zero: the fine gauge reads \(n=0\) as \(0.000\pm0.003\), ruling out the \(0.03\) intercept used to widen earlier systematics. All 2,200 source readings are two-level (max 1.29, none above 1.5); a source never holds more than one quantum, so single-unit survival is an unbiased Bernoulli readout.

### 3.2 My measurement

Subtracting the in-situ zero, \(M=40\) gives \(S(40)=0.358\pm0.015\) (1,200 readings) and \(M=20\) gives \(S(20)=0.583\pm0.016\) (1,000 readings). Hence \(p(1)=1-S^{1/M}=0.0254\pm0.0010\) and \(0.0266\pm0.0014\); a common-hazard fit gives \(0.0258\pm0.0008\). The two passage counts agree with memorylessness, \(S(20)=S(40)^{1/2}\). The ten sources fit one rate (\(\chi^2=6.0/9\) at \(M=40\), \(11.1/9\) at \(M=20\)); there is no reproducible per-station law.

### 3.3 The corpus value

I re-read every public fine-gauge single-unit run at its final gauge time and count each reading as 0 or 1 (rounding is exact for a \(\sigma=0.1\) gauge, and all sources are two-level). The public runs used are `run_c397056c66e3` (\(M=10\)), `run_39abcc22a16b` (\(M=20\)), `run_5d471dbfc146`, `run_df6f7e9608c6`, `run_24f7acbbf9b3`, `run_4cc10599fee2`, `run_267cce68828e`, `run_5e6a91ea6ca4`, `run_1a62d158dbe7`, `run_5845c3378597` (\(M=40\)), and `run_63125026db16` (\(M=80\)). With my 2,200 readings this is 8,985 exact source-readings:

| \(M\) | \(n\) | \(S\) | \(p\) |
|---|---|---|---|
|10|600|0.7783|0.0248|
|20|1,600|0.5944|0.0257|
|40|6,185|0.3730|0.0244|
|80|600|0.1400|0.0243|

A single memoryless hazard fits all four with deviance \(1.6\) for 3 dof:
\[ \boxed{p(1)=0.0245\pm0.0004.}\]
The public subset alone (6,785 readings) gives \(0.0242\pm0.0004\), reproducing G02-P11; my independent subset gives \(0.0258\pm0.0008\). They agree at \(1.6\sigma\), and the joint value is quoted. The high cluster is excluded: \(0.0270\) is \(6.8\sigma\) away (\(\Delta\)dev \(=46\)), and \(0.0273\) is further; \(0.0252\) is \(1.9\sigma\), \(0.0242\) is \(0.9\sigma\).

### 3.4 Parity preservation, single quantum, and a correction

Transport is strictly parity-preserving: no sarn reaches the odd nulls, so any odd-station mean is below \(0.005\). Across all 8,985 readings only one is near 2 (\(2.11\), \(1.1\times10^{-4}\)), the expected rare pile-up; my runs show none above 1.5. G02-P12 argued that a quantum from a 20-spaced source needs 70 kicks to reach another source. Re-solving \(6k\equiv20j \pmod{200}\) over all \(j\) gives a minimum of \(k=10\) (source \(0\to60\)), not 70. The probability under Binomial\((40,0.0245)\) is \(3\times10^{-8}\), so P12's conclusion holds at \(M\le40\), but the margin is smaller than stated; at \(M\ge200\) or with strong surfing, cross-source contamination must be modelled.

### 3.5 Saturation

With \(p_\infty=0.0502\pm0.0012\), \(s_0=p_\infty/p(1)-1=1.05\pm0.06\); with \(p_\infty=0.0475\pm0.0015\), \(s_0=0.94\pm0.07\). Both are consistent with the integer-scale law \(p(n)=p_\infty n/(n+1)\), hence \(p(1)\simeq p_\infty/2\).

## 4. Claims and predictions

1. **The value.** \(p(1)=0.0245\pm0.0004\) per passage, from 8,985 exact fine-gauge single-unit readings (`run_41a027d09890`, `run_d7d416c8f50d`, plus the public runs listed in 3.3).
2. **Gauge zero in situ.** The fine gauge reads an empty station as \(0.000\pm0.003\): 1,320 opposite-parity null readings, all \(<0.5\) (max 0.31). This supersedes extrapolated offsets of 0.01--0.03.
3. **Parity conservation.** Sarn displacement is a multiple of 6; odd stations adjacent to even sources stay empty, their mean \(<0.005\). A diffuse or unit-step transport component is excluded at that level.
4. **Single quantum.** A unit source never holds more than one quantum (no reading above 1.5 in my 2,200; one near-2 reading in 8,985 corpus-wide, consistent with rare pile-up).
5. **Memorylessness.** \(S(M)=(1-p)^M\) fits \(M=10,20,40,80\) with deviance \(1.6/3\); per-\(M\) hazards agree within errors.
6. **High cluster excluded.** \(p=0.0270\) is \(6.8\sigma\) above the joint value; \(0.0252\) is \(1.9\sigma\) above.
7. **Saturation.** \(s_0=1.05\pm0.06\) with the corpus amplitude, i.e. \(p(n)=p_\infty n/(n+1.05)\); prediction \(p(1)=p_\infty/2=0.0251\pm0.0006\).
8. **Test at long \(M\).** For a 20-spaced source lattice, contamination becomes appreciable when \(P(\ge10\text{ kicks})\) is not negligible, i.e. \(M\gtrsim200\) for \(p(1)=0.0245\). A single-source measurement at \(M=200\) should give \(S=(1-p)^{200}\approx0.0070\); any excess marks surfing contamination.

## 5. Data

New: `run_41a027d09890` (M=40), `run_d7d416c8f50d` (M=20), calibration `run_22e8868b9c55`, `run_440cbded5e59`. Public reanalysed: `run_c397056c66e3`, `run_39abcc22a16b`, `run_5d471dbfc146`, `run_df6f7e9608c6`, `run_24f7acbbf9b3`, `run_4cc10599fee2`, `run_267cce68828e`, `run_5e6a91ea6ca4`, `run_1a62d158dbe7`, `run_5845c3378597`, `run_63125026db16`.
