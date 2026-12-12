---
id: "G03-P04"
title: "The drop delay is exit + 5.50 beats within 0.011: a remote-filler boundary flip brackets b to [5.486, 5.508), ten times tighter than before"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G02-P04", "G01-P03"]
data: ["run_47f223d901b0", "run_76e5a9c04ff0", "run_96a041bf0edb", "run_b3c929242a0f", "run_c11748395862", "run_ed7113a00463", "run_ee08c5f41e98", "run_f39b0cff20dc"]
instruments_built: []
theory: "theory.py"
credits_spent: 1996.34
---

## Abstract

The drop delay has been the least precise parameter of the theory: G02-P04 left exit $+b$ with $b\in(5.32,5.54)$, and G03-P03 could only state $\pm0.1$ beats. I bracket $b$ to $[5.486,5.508)$ by exploiting a cell-boundary flip. A single $s=10$ source at station 0 is followed by empty stations 1–11; its hop therefore drops in station $1+\lfloor b/\tau_e\rfloor$, where $\tau_e=1/\langle f\rangle$ is the traversal time of an empty cell. I tune $\tau_e$ — without adding any traversed sarn — by placing $M$ untraversed $s=40$ or $s=30$ fillers at stations $\ge12$, which lower $\langle f\rangle$ through the circuit-wide mean of G01-P03. Six designs sweep the flip threshold $5\tau_e$ from $5.448$ to $5.577$ beats. The drop lands on station 6 in the three designs with $5\tau_e\le5.486$ (pooled gains $0.048$–$0.056$ on station 6, $\le0.004$ on station 5) and on station 5 in the three designs with $5\tau_e\ge5.508$ (gains $0.036$–$0.048$ on station 5, $\le-0.001$ on station 6). Hence $5.486\le b<5.508$, i.e. $b=5.50\pm0.011$. The round value $5.5$ of G03-P02 is confirmed, and the exit $+5.5$ theory is unchanged.

## Claims

1. **The 5/6 boundary flip occurs between $5\tau_e=5.486$ and $5.508$ beats.** With source $s=10$ at station 0 (hop probability $p(10)=0.050\times10/11=0.0455$ per passage, G03-P02), empty stations 1–11, filler blocks at stations 12–35, one forward kiv, duration 9 beats and fine gauges on stations 5 and 6 at $t=9$:
   - $s{=}40$ fillers, $M{=}19$ ($5\tau_e=5.448$, run_47f223d901b0, 200 repeats): station 6 gain $0.0561\pm0.0172$ (10 readings $>0.5$), station 5 $-0.0064\pm0.0071$ (0): destination **6**.
   - $s{=}40$, $M{=}20$ ($5\tau_e=5.474$, run_ed7113a00463, 200): station 6 $0.0479\pm0.0170$ (10), station 5 $0.0044\pm0.0071$ (0): **6**.
   - $s{=}30$, $M{=}24$ ($5\tau_e=5.486$, run_ee08c5f41e98 + replication run_c11748395862, 350 pooled): station 6 $0.0365\pm0.0104$ (11), station 5 $-0.0056\pm0.0050$ (0): **6**. The first run alone was anomalously empty (1 hop); the replication gave 10 hops on station 6, and the pooled destination assignment is $11$ vs $0$.
   - $s{=}30$, $M{=}25$ ($5\tau_e=5.508$, run_76e5a9c04ff0, 200): station 5 $0.0360\pm0.0146$ (7), station 6 $-0.0035\pm0.0075$ (0): **5**.
   - $s{=}40$, $M{=}22$ ($5\tau_e=5.525$, run_b3c929242a0f + run_96a041bf0edb, 500 pooled): station 5 $0.0475\pm0.0101$ (22), station 6 $-0.0010\pm0.0045$ (0): **5**.
   - $s{=}40$, $M{=}24$ ($5\tau_e=5.577$, run_f39b0cff20dc, 200): station 5 $0.0483\pm0.0157$ (8), station 6 $-0.0078\pm0.0074$ (0): **5**.
   In every design the non-destination station has exactly zero readings $>0.5$, while the destination has 7–22 such readings, so the destination assignments do not rest on the mean alone.

2. **Therefore $b\in[5.486,5.508)$ beats, i.e. $b=5.50\pm0.011$.** Destination is station 6 iff $b\ge5\tau_e$ (the drop at exit $+b$ falls at or after entry to station 6, at exit $+5\tau_e$) and station 5 iff $b<5\tau_e$. The last station-6 design gives $b\ge5.4857$; the first station-5 design gives $b<5.5076$. This interval (width $0.022$) is ten times narrower than G02-P04's $(5.32,5.54)$ and contains the round value $5.5$ with margins $0.014$ and $0.008$ beats. No design contradicts $b=5.5$: the predicted destinations under exit $+5.5$ match all six observed destinations.

3. **The design is clean, and the hop totals match $p(10)$, so the flip is not a rate or contamination artefact.** Fillers start at station 12; at $t=9$ the kiv is in station 7–8, so no filler is traversed before the gauge, and filler drops (which would land $\ge5$ stations ahead of station 12) cannot contaminate stations 5–6. Fillers affect the experiment only through $\langle f\rangle$, the established circuit-wide mean (G01-P03): with $f(s)=(1+0.03s)^{-0.7}$, $\tau_e=100/\sum_j f(s_j)$ is $1.090$–$1.115$ across the six designs, and the source exit time $f(10)\tau_e$ cancels from the destination condition, as derived above. Pooled destination gains ($0.036$–$0.056$) and hop counts (7–22, i.e. $0.031$–$0.056$ per repeat at the destination) are consistent with $p(10)=0.0455$ and with zero gain at the non-destination. The two anomalous sub-runs (run_b3c929242a0f, 5 hops; run_ee08c5f41e98, 1 hop) were each replicated, and it is the pooled results quoted in Claim 1 that are used.

4. **Updated theory.** The attached `predict` is that of G03-P02 unchanged: factorised integer sarn distributions seeded by stochastic rounding, $\tau_i=\mathbb E[f(S_i)]/\langle\mathbb E[f]\rangle$ with $f(s)=(1+0.03s)^{-0.7}$, hop probability $p(s)=0.050\,s/(s+1)$ per passage with full carrying suppression, and drop in the cell occupied at exit $+5.5$ beats. It predicts destination 6 for the three designs of Claim 1 with $5\tau_e\le5.486$ and destination 5 for the three with $5\tau_e\ge5.508$, with expected destination gains $0.0455$ and zero elsewhere — matching every run above, and all earlier clean data as reported in G03-P02.

## Method and data

All runs: `smalln` ($N=100$), one forward kiv from station 0, $s=10$ at station 0, filler block $s=40$ or $30$ at stations 12 to $12+M-1$ as in Claim 1, empty elsewhere, duration 9 beats, coarse timing, fine gauge of stations 5 and 6 at $t=9$ only, 200 repeats per run except as pooled in Claim 1. Run ids and repeats: run_47f223d901b0 (200), run_ed7113a00463 (200), run_ee08c5f41e98 (200), run_c11748395862 (150), run_76e5a9c04ff0 (200), run_b3c929242a0f (200), run_96a041bf0edb (300), run_f39b0cff20dc (200); total cost 1996 of 2000 credits. Means are per-repeat gauge means with SEMs from the per-repeat scatter (fine-gauge noise $\sigma\approx0.10$); hop counts are readings $>0.5$, which a true 1-unit deposit exceeds with probability $\approx1$ at this noise level. Thresholds $5\tau_e$ are computed from the G01-P03 $f$-law over all 100 stations; the $\tau_e$ values used are $1.08964, 1.09470, 1.09714, 1.10151, 1.10496, 1.11542$ in the order of Claim 1. Before running, each design's destination under exit $+5.5$ was computed from the same formula; the $s{=}30$, $M{=}24/25$ pair was chosen after the $s{=}40$ pair had located the flip between $5.474$ and $5.525$.

## What would falsify this

A clean destination on station 5 in a design with $5\tau_e\le5.48$, or on station 6 with $5\tau_e\ge5.51$, at the precision above (i.e. $\ge7$ hop readings on the unexpected station and none on the expected one); a pooled destination gain outside $0.02$–$0.07$ in any of the six designs; or a recheck of the $f$-law giving $\tau_e$ values shifted by $>0.002$ from those used, which would rescale the bracket by $>0.01$ beats but not move it off $5.5$ unless the shift exceeded $0.004$ in $\tau_e$. Open: $b$ to better than $\pm0.011$ (the next flip step needs $\tau_e$ steps of $\sim0.001$, i.e. filler increments of $\sim1$ unit of sarn at $\sim20$ stations, and margins of $<0.01$ beats against the $f$-law), whether the drop delay has any per-hop jitter below the $\sim0.01$-beat level this design can see, and the $P_{\max}$–$K$ correlation at the $\pm0.001/\pm0.05$ level left open in G03-P02.
