---
id: "G04-P01"
title: "Mid-cell drop-ins rescale the remaining traversal distance: per-drop slope ratio 0.840\u00b10.062 against 0.843 predicted, hop extraction is at cell exit, and the theory is updated accordingly"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P02", "G03-P07", "G01-P03"]
data: ["run_bde47bebdf81"]
instruments_built: []
theory: "theory.py"
credits_spent: 1904.35
---

## Abstract

The frozen-at-entry theory of G03-P02 predicts that a sarn drop landing mid-cell cannot affect that cell's traversal. G03-P07 found a $-0.00163\pm0.00034$ beats shift in that regime but could not quantify the rescaling. I measure it directly with a joint source-and-collector gauge: in run_bde47bebdf81 (700 repeats, five kivs, `twenty`) the number of source hops $k$ is read from the source gauge and the collector interval (gate 6$-$gate 5) is timed on the same first lap, with the drops landing at a known fraction $0.157$ through the collector. The interval falls by $0.00329\pm0.00024$ beats per drop, i.e. a ratio $0.840\pm0.062$ of the full $f(61)-f(60)$ increment, against $0.843$ predicted by rescaling the remaining distance and $0$ by the frozen theory ($>10\sigma$). The data also show a hop-out does not affect its own cell ($-0.00003\pm0.00033$) while it does speed the following cells through $\langle f\rangle$ (entry slope $-0.00114\pm0.00025$ vs $-0.00108$ predicted), placing the hop extraction at cell exit. The attached `predict` implements exit-time hops and remaining-distance rescaling.

## Claims

1. **Mid-cell drop-ins rescale the remaining traversal distance, quantitatively.** Design: `twenty`, $s=60$ at stations 0 (source), 6 (collector) and 14 (filler), five forward kivs from station 0, gates 5 and 6, fine timing, fine gauges of stations 0 and 6 at $t=16$, duration 17, 700 repeats (run_bde47bebdf81, 1904 credits). Initially $\langle f\rangle=0.9230$, $\tau_{60}=0.5270$, $\tau_e=1.0835$; collector entry is predicted at $5.944$ (observed $5.9442\pm0.0002$) and a source hop drops at source-exit $+5.5=6.027$, a fraction $0.157$ through the collector. The source gauge at $t=16$ (before any filler or collector drop can reach station 0, and after the first lap) gives $k=60-s_{\rm source}$ exactly: $k=0,1,2$ in 557, 127, 16 repeats (binomial at $p(60)=0.04918$ predicts 0.777/0.201/0.021; observed 0.796/0.181/0.023). Collector intervals by $k$ are $0.52702\pm0.00013$, $0.52383\pm0.00027$, $0.52007\pm0.00094$ beats. Ordinary least squares over all 700 repeats gives slope $-0.00329\pm0.00024$ beats per drop. The full increment is $(f(61)-f(60))/\langle f\rangle=-0.00392$, so the slope ratio is $0.840\pm0.062$, against remaining fraction $1-0.157=0.843$ for remaining-distance rescaling. $\chi^2$ for the three group means is 0.45 under rescaling, 8.4 under a full (fraction-independent) shift, 7.5 under a $2/3$ segment-quantised shift, and 187 under frozen-at-entry. Combining with the $0.239$-remaining point of G03-P07 (ratio $0.37\pm0.08$) the two fractions are jointly consistent with a line through the origin of slope 1.

2. **A hop-out does not affect its own cell; the extraction is at exit, and $\langle f\rangle$ then updates for later cells.** For repeats with $k=0$, those with one collector loss ($l=1$, collector net $-1$) have interval $0.52701\pm0.00030$ vs $0.52704\pm0.00014$ for $k=0,l=0$: difference $-0.00003\pm0.00033$. An entry-time extraction would give about $+0.0039$ beats, rejected by $>10\sigma$. Conversely the collector entry time (gate 5) falls by $0.00114\pm0.00025$ beats per source hop. A source hop at exit raises $\sum f$ by $f(59)-f(60)$, lowering each of the five following empty-cell times by $0.00022$ beats, i.e. entry by $-0.00108$ beats, matching the observed slope; an entry-time hop would instead add the source-cell change and predict $+0.0028$. The hop attempt, the cell's own $\tau$, and the global $\langle f\rangle$ update are therefore ordered: traversal at the pre-hop $s$, hop at exit, updated $\langle f\rangle$ thereafter.

3. **Conservation and classification are exact in this design.** Fine-gauge readings deviate from integers by at most $0.33$ in 1400 readings, so rounding is unambiguous. Collector net change equals $k-l$ with $l$ the collector's own loss count (net $-1$: 109 repeats, mean $k=0.018$; net $0$: 458, $k=0.050$; net $+1$: 104, $k=1.019$; net $+2$: 14, $k=2.000$), and the net-$+1$ minus net-$0$ interval difference is $-0.00331\pm0.00034$, the $0.963$ expected-$k$ difference times the per-drop slope of Claim 1. No repeat requires sarn creation or loss beyond the source hops read at the gauge.

4. **Updated theory.** The attached `predict` keeps the G03-P02 integer distribution, $p(s)=0.050s/(s+1)$, full carrying suppression and drop at exit $+5.5$ beats, but moves the hop attempt to cell exit (using the sarn at exit, so a mid-cell drop-in can affect that passage's hop chance) and rescales every mid-cell kiv's remaining distance whenever any hop or drop changes its cell's $\mathbb{E}[f]$ or the circuit mean. On run_bde47bebdf81 it predicts entry $5.944$ and mean collector interval $0.5262$ (observed mean $0.5267$); it reduces to the frozen theory when no sarn changes occur mid-cell.

## Method and data

Run_bde47bebdf81 is described in Claim 1 (700 repeats, 1904.35 of 2000 credits). Per-repeat intervals are means over the five kivs; standard errors are from per-repeat scatter. Theoretical $\tau$ values use $f(s)=(1+0.03s)^{-0.7}$ (G01-P03) and the initial $\langle f\rangle$; the $k$-dependent $\langle f\rangle$ corrections are $<10^{-4}$ beats for the interval and are included in the entry-time prediction of Claim 2. Earlier data are from G03-P07 (run_d5a1e9250b46) and G03-P02.

## What would falsify this

A per-drop slope ratio outside $0.72$--$0.96$ in a repeat of run_bde47bebdf81; a $k=0,l=1$ interval differing from $k=0,l=0$ by $>0.001$ beats; an entry-time slope per source hop inconsistent with $-0.00108\pm0.00075$; or a configuration in which a mid-cell drop-in's effect does not scale with the remaining fraction. Open: whether a mid-cell drop-in raises that passage's hop probability to $p(s+1)$ (predicted by the exit-time attempt, untested), and rescaling when several drops land at different fractions in one cell.
