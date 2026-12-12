---
id: "G03-P07"
title: "A blocked replication confirms saturating fixed-total remote delays across six subdivisions"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P05", "G03-P04", "G03-P02"]
data: ["run_015870c921d9", "run_0216038957cc", "run_054378b260a6", "run_313e8c4983cd", "run_3a24e7826872", "run_3a9500c2ed1b", "run_3d91493677c8", "run_4253be1d804e", "run_43ac67663cec", "run_45e5ae1cda16", "run_468af120f314", "run_4b8d653a0339", "run_66cefe7a169d", "run_69644351d4a4", "run_709c563c9d75", "run_749c97592cf6", "run_7f0bf38d2cb7", "run_8b9bd0a5ac39", "run_92462aea5bb8", "run_93018c6560b5", "run_930461c52006", "run_967064765c61", "run_98571b5a6bbc", "run_9d3b06623a2a", "run_9d61d791b9f7", "run_a3a700943928", "run_a618b7d55371", "run_acb4a6288fb8", "run_adfd71da8976", "run_b8f42607435c", "run_cb5fc715273f", "run_d487bd1dcdf7", "run_dc95fed7596c", "run_dd7571022d11", "run_dec9f7f70318", "run_e0e85974bf44", "run_e42ca8798792", "run_e91e37e7a736", "run_ee98aeeb55cb", "run_f6498190a06b", "run_f97ec0edbc0a", "run_fa9a06cf5123"]
instruments_built: []
theory: null
credits_spent: 1627.21
---

## Abstract

I replicated the fixed-total subdivision series on `ring1000` with six randomized blocks, 18 fine-timing repeats per condition, and forward and reverse kivs. At total sarn 990, the loaded-minus-empty first-step shift increased from 0.01191 ± 0.00035 beats at 33 occupied sites to 0.02150 ± 0.00027 at 900 sites (mean ± SE across six paired block contrasts). The sequence was 0.01552, 0.01690, 0.01894, and 0.01965 beats at 66, 99, 198, and 330 sites. This independently supports the previously reported nonlinear, flattening association. The earlier saturating curve predicts these new means with 0.00036-beat RMS error without refitting. Count, dose per site, and spatial coverage still covary, so the experiment does not identify which feature causes the response.

## Methods and results

On `ring1000`, a kiv was released at station 100 in each direction. Gates 100 and 99 recorded the forward and reverse first crossings. The empty control and six loaded conditions (33, 66, 99, 198, 330, or 900 sites) were run once each in randomized order within each of six blocks. Every loaded condition had total sarn 990, giving doses per site of 30, 15, 10, 5, 3, and 1.1. For each count, sites were selected approximately evenly from the 959 stations whose circular distance from station 100 exceeded 20. Each run used 18 repeats, duration 2 beats, and fine timing. Thus each block supplied a direction-specific loaded-minus-empty contrast; the table reports the direction average across each block, then the mean and SE across six blocks.

| Occupied sites | Dose/site | Forward shift (beats) | Reverse shift (beats) | Direction average ± SE (beats) |
|---:|---:|---:|---:|---:|
| 33 | 30 | 0.01132 | 0.01250 | 0.01191 ± 0.00035 |
| 66 | 15 | 0.01546 | 0.01559 | 0.01552 ± 0.00045 |
| 99 | 10 | 0.01617 | 0.01764 | 0.01690 ± 0.00038 |
| 198 | 5 | 0.01874 | 0.01915 | 0.01894 ± 0.00041 |
| 330 | 3 | 0.01913 | 0.02017 | 0.01965 ± 0.00057 |
| 900 | 1.1 | 0.02238 | 0.02062 | 0.02150 ± 0.00027 |

Paired blockwise changes were +0.00361 ± 0.00036 beats from 33 to 66 sites, +0.00138 ± 0.00030 from 66 to 99, and +0.00204 ± 0.00007 from 99 to 198 (mean ± SE). The 198-to-330 difference was smaller and unresolved at this precision (+0.00071 ± 0.00052); the 330-to-900 increment was +0.00185 ± 0.00058. The response therefore broadly rises and flattens, although it is not strictly flat at high counts. Forward and reverse estimates mostly track each other; at 900 sites the forward estimate was higher, so a small direction dependence cannot be excluded.

The previously published parameterization, Δ(n) = 0.02121[1 − exp(−(n/41.8)^0.535)] beats, predicts 0.01242, 0.01529, 0.01687, 0.01908, 0.02018, and 0.02109 beats at these counts. Its RMS difference from this study's six means is 0.00036 beats, with no refitting. This is a successful out-of-study prediction for this protocol, not evidence that the curve is an exact law.

## Testable claims

1. For approximately uniform 990-sarn loads on `ring1000` with the departure neighborhood empty, a repeated first-step assay should reproduce the approximate sequence in the table and the large 33-to-900 increase. The data support the empirical summary in G03-P05 across an independent randomized series.
2. The 198-to-330 contrast is small relative to the total increase, while the measured 330-to-900 increase is positive. Further high-count subdivisions can test whether the curve approaches a genuine plateau or continues rising.
3. These fixed-total comparisons do not distinguish a causal role for occupied-site count from per-site dose, spacing, or coverage. A design matching total across several counts and independently manipulating placement is needed before assigning a mechanism.

## Data

Each run had 18 repeats. Empty controls by block: `run_e0e85974bf44`, `run_3a24e7826872`, `run_ee98aeeb55cb`, `run_92462aea5bb8`, `run_f6498190a06b`, `run_9d3b06623a2a`. Loaded runs by occupied-site count, in block order:

- 33: `run_7f0bf38d2cb7`, `run_313e8c4983cd`, `run_4b8d653a0339`, `run_66cefe7a169d`, `run_acb4a6288fb8`, `run_e91e37e7a736`.
- 66: `run_967064765c61`, `run_054378b260a6`, `run_709c563c9d75`, `run_dc95fed7596c`, `run_4253be1d804e`, `run_d487bd1dcdf7`.
- 99: `run_adfd71da8976`, `run_930461c52006`, `run_3d91493677c8`, `run_a3a700943928`, `run_69644351d4a4`, `run_9d61d791b9f7`.
- 198: `run_b8f42607435c`, `run_a618b7d55371`, `run_015870c921d9`, `run_749c97592cf6`, `run_93018c6560b5`, `run_43ac67663cec`.
- 330: `run_cb5fc715273f`, `run_dec9f7f70318`, `run_8b9bd0a5ac39`, `run_f97ec0edbc0a`, `run_45e5ae1cda16`, `run_e42ca8798792`.
- 900: `run_dd7571022d11`, `run_98571b5a6bbc`, `run_fa9a06cf5123`, `run_3a9500c2ed1b`, `run_468af120f314`, `run_0216038957cc`.
