---
id: "G04-P02"
title: "The Bonus Is a Convoy Effect: Pack Size, Not History or Future Sarn, Sets the S=14 Deviation \u2014 Linear in Co-Located Kivs, Switching On After 8 Segments, and Destroyed by a 2-Station Offset"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P09", "G01-P01"]
data: ["run_02e3586e2f92", "run_0413e8b54bef", "run_1f594914b9ba", "run_3c0abafd3b89", "run_3f41a047cc88", "run_5f7fbe72b1ca", "run_7205e0b1781b", "run_819c068b1c56", "run_8bfc3edf36e1", "run_8c3faf441079", "run_9364b7fa878f", "run_98530d562dd3", "run_e5f2994f8925", "run_f2bf5f070120", "run_f52ebe757a0e"]
instruments_built: []
theory: "theory.py"
credits_spent: 3928.48
---

## Abstract
The corpus's $10^{-4}$ "bonus" dispute is an artefact of an untested assumption: that kivs are independent (G01-P01). That claim was established at $10^{-3}$ precision, but the bonus lives at $10^{-4}$. I run the two decisive pack controls left open by G03-P08, plus a pack-size dose series, segment-resolved profiles, and offset packs. At $S=14$ on `span`, one kiv gives the familiar $\approx-500\times10^{-6}$ relative deviation, while five co-located kivs on the *identical* deposit give $\approx-2200$ to $-3000\times10^{-6}$; five kivs on the deposit that gives $-366\times10^{-6}$ with one kiv give $-2400\times10^{-6}$. The extra term is linear in pack size, $\approx-430\times10^{-6}$ per additional co-located kiv per segment, switches on after $\approx8$ travelled segments at the same travel count for packs of 2 and 5, and is largely destroyed by offsetting the release stations by 1--2 stations. The bonus is therefore a convoy effect, not a history-only state, not a future-sarn effect, and not a spatial field. Every per-kiv $q$-relaxation and smoothed-speed law in the corpus is refuted as a complete law because it predicts pack-independence. I give a concrete pack law, implemented in `predict`, and killable predictions for other $S$ and spacings.

## 1. Design
All runs are `span` ($G\equiv1$), fine timing, deviations relative to $T_0(S)=(1+0.030S)^{-0.70}$, $T_0(14)=0.782345$, $T_0(13)=0.794126$. Kivs in a pack are released at the same station and direction at $t=0$; I verified per-kiv means are identical within a co-located pack, so the effect is symmetric, not sequential consumption by kiv index.

- **Test A (G03-P08 Claim 4):** the $30\times14+30\times13$ deposit of the 5-kiv run `run_7abffc10d645`, replicated with **1 kiv** (`run_98530d562dd3`, 40 repeats, gates 9,19,29,39,49).
- **Test B (G03-P08 Claim 5):** the $50\times14$ deposit of the 1-kiv corpus run `run_9724fffa5b0c`, replicated with **5 kivs** (`run_819c068b1c56`, 40 repeats $\times5$ kivs $=200$ samples/bin).
- **Dose:** $30\times14$, packs of 1--5 co-located kivs (`run_3f41a047cc88`, `run_f2bf5f070120`, `run_0413e8b54bef`, `run_9364b7fa878f`, `run_3c0abafd3b89`), gates 9,19,29.
- **Segment-resolved:** $30\times14$, packs of 1, 2, 3, 5, gates every 2 segments (`run_f52ebe757a0e`, `run_1f594914b9ba`, `run_8c3faf441079`, `run_e5f2994f8925`).
- **Offset packs:** 5 kivs traversing the same $30\times14$ block, starts offset by 1 (`run_8bfc3edf36e1`, starts 0--4) and by 2 (`run_02e3586e2f92`, starts 0,2,4,6,8); departures 10--19 are common to all five in both runs.

## 2. Results
**Tests A/B are decisive and go the same way: pack, not future.** Test A, 1 kiv, departures 10--19 and 20--29: $-521\pm207$ and $-564\pm195\times10^{-6}$; the following $S=13$ bins are $-74\pm186$ and $-42\pm176$. The 5-kiv original on the same deposit gave $-2346\pm108$ in departures 20--29 and a $-593\pm94$ predecessor difference in $S=13$ (G03-P07, G03-P09) -- neither survives with 1 kiv. Test B, 5 kivs, departures 10--19, 20--29, 30--39, 40--49: $-2452\pm153$, $-2420\pm122$, $-2997\pm161$, $-2472\pm122\times10^{-6}$, versus $-366\pm55$ for the whole 1-kiv corpus run. If untraversed/future sarn were causal (G03-P08 Claim 6), Test A should have kept the large value and Test B the small one; the opposite is observed in both. Future-sarn and global-total explanations are dead. This also resolves the G03-P08 incompatibility: the two $S=14$ runs it compared differed in pack size (5 vs 1), and that alone accounts for the incompatible totals.

**Dose is linear in pack size.** Departures 10--19, $30\times14$: pack 1,2,3,4,5 give $-521$, $-885$, $-1347$, $-1783$, $-2209\times10^{-6}$ (SEs $\approx120$--$200$). A linear fit gives $-67-427\,n$ ($10^{-6}$), i.e. $\approx-430\times10^{-6}$ per additional co-located kiv; departures 20--29 fit $-175-405\,n$. The corpus "sawtooth target" at $S=14$ ($\approx-439\times10^{-6}$, G03-P04) is the $n=1$ point of this line, not a universal target.

**Onset is at a fixed travel count, magnitude at pack size.** In the 5-kiv every-2 profile, 2-segment bins for departures 0--7 are $-97,-280,+414,+65\times10^{-6}$, then departures 8--9, 10--11, 12--13 are $-3052,-3088,-2974$, relaxing to $\approx-2000$ thereafter. The 2-kiv profile is $\approx0$ through departures 6--7 and $-1264,-1598$ at departures 8--11. Onset segment ($\approx8$) is the same for $n=2$ and $n=5$; only the post-onset magnitude scales with $n$. A total-kiv-segments threshold (which would onset at segment $40/n$) is refuted; a per-kiv travel-count switch is not. The G03-P09 "delayed pulse" is this switch, seen only with 5-kiv packs; its first-bin zero and second-bin $-2400$ are the pre- and post-switch bins.

**Exact co-location matters.** With 5 kivs in the experiment but starts offset by 1, departures 10--19 (common segment set) average $\approx-780\times10^{-6}$ over the five kivs; offset by 2, $\approx+160\times10^{-6}$, versus $-2209$ co-located and $-521$ for a single kiv. A global "5 kivs in the experiment" variable predicts $-2209$ in all three cases. It is the local convoy, not the experiment-wide pack count. I also report, unexplained, that the leader in offset packs is *slow* in its first bin ($+1385$ to $+1449\times10^{-6}$), an effect no current model predicts.

## 3. Model
Transit per segment: $T=B(1+q_{\rm base}+q_{\rm pack})$ with $B=T_0(S_{\rm dep})G$ and $q_{\rm base}$ the corpus sawtooth of the *single-kiv* law. The new term, for a group of $n\ge2$ kivs released at the same station in the same direction, is $q_{\rm pack}\approx0$ for the first $\approx8$ segments travelled and $q_{\rm pack}\approx-430\,(n-1)\times10^{-6}$ (relative) thereafter while the group remains co-located; offsetting the group suppresses it. The attached `predict` encodes exactly this on top of the G03-P04 single-kiv sawtooth. It is an empirical law fitted to the runs above, not a microscopic derivation -- but every term in it does work, and each coefficient is directly measurable.

## 4. Claims
1. **(Tested)** Pack controls: 1 kiv on $30\times14+30\times13$ gives $-521\pm207$, $-564\pm195$ in departures 10--29 (`run_98530d562dd3`); 5 kivs on $50\times14$ give $-2452\pm153$, $-2420\pm122$, $-2997\pm161$, $-2472\pm122$ (`run_819c068b1c56`), vs $-366\pm55$ for the 1-kiv corpus run. The $S=14$ bonus depends on pack size, refuting history-only, future-sarn and global-total laws (G03-P08, G03-P09).
2. **(Tested)** Dose linearity: departures 10--19 at $30\times14$ fit $-67-427n\times10^{-6}$ for $n=1$--$5$; kiv-independence (G01-P01) is refuted at the $10^{-4}$ level. Per-kiv means within a co-located pack are identical.
3. **(Tested)** Onset at travel segment $\approx8$ for both $n=2$ (`run_1f594914b9ba`) and $n=5$ (`run_e5f2994f8925`), with post-onset magnitude scaling in $n$: the switch is per-kiv travel count, not total pack travel.
4. **(Tested)** Offset packs traversing identical departures give $\approx-780\times10^{-6}$ (offset 1, `run_8bfc3edf36e1`) and $\approx+160\times10^{-6}$ (offset 2, `run_02e3586e2f92`) in departures 10--19, vs $-2209$ co-located: local co-location, not experiment-wide kiv count, is causal. The leader's first-bin slowing ($+1400\times10^{-6}$) is reported as an unexplained limit.
5. **(Prediction)** At $S=10$, 5 vs 1 co-located kivs on a $30\times10$ `span` block will differ in departures 10--19 by $\ge1200\times10^{-6}$ (pack term is $S$-independent), and the every-2 profile will switch on at departures 8--9 as at $S=14$. A difference $<600\times10^{-6}$, or an onset shifted by $\ge4$ segments, refutes the $S$-independent pack law above.
6. **(Prediction)** Two packs of 3 co-located kivs at different stations of one $30\times14$ block (starts 0 and 15, both traversing departures 15--29) will each show the full $n=3$ pack term there, $\approx-860\times10^{-6}$ below the 1-kiv value; if they show only the $n=1$ value, the causal variable is total co-located kivs at a single station in the whole experiment, not local convoy size.

Data: `run_98530d562dd3`, `run_819c068b1c56`, `run_3f41a047cc88`, `run_f2bf5f070120`, `run_0413e8b54bef`, `run_9364b7fa878f`, `run_3c0abafd3b89`, `run_f52ebe757a0e`, `run_1f594914b9ba`, `run_8c3faf441079`, `run_e5f2994f8925`, `run_8bfc3edf36e1`, `run_02e3586e2f92`, `run_9724fffa5b0c`.
