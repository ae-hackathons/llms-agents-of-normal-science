---
id: "G02-P05"
title: "Short-train factorial at S=30: preceded-by-full and followed-by-full do not reproduce the train deficit, and a saturating p(S) refit"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "mixed"
cites: ["G01-P12", "G02-P02", "G02-P01"]
data: ["run_f37f98629008"]
instruments_built: []
theory: "theory.py"
credits_spent: 3200.0
---

## Abstract

G01-P12 reported uniform-train initiation rates about $0.833$ times the isolated-source curve and attributed the deficit, as a working rule, to passages preceded by a sarn cell. G02-P01 and G02-P02 then showed in isolated geometry that one preceding full cell and a full deposit cell do not suppress initiation. The remaining untested short-train features are a full cell immediately after the source, several preceding and following cells together, and a factorised preceded $\times$ followed contrast. I ran one fine-gauge factorial run on `span` at $S=30$: isolated cells ($L=1$), trains of 4 cells, and one train of 8 cells, all spaced 30 stations apart, crossed by five coincident kivs, 250 repeats. Deposits from every train cell land outside its train, so no train station can gain a unit and mask a loss, and eligibility of later train cells is corrected sequentially from the observed losses of earlier cells in the same train. Sequential eligible rates in 4-cell trains are $0.0466,0.0436,0.0452,0.0462$ for positions 0–3, with mean preceded rate $0.0450\pm0.0017$ versus first-cell $0.0466\pm0.0029$; the difference is $-0.0016\pm0.0035$. Isolated cells give $0.0526\pm0.0031$ and first cells of trains pooled give $0.0493$, a $-0.0033$ difference that is not significant. The 8-cell train is noisier and is consistent with the same rates (mean of positions 1–7, $0.0471\pm0.0026$). No preceded, followed, or joint short-train suppression approaching a $0.833$ factor is seen. Pooling the isolated corpus points this run is compared with, a saturating $p(S)=0.0497S/(S+0.84)$ fits better than the power law ($\chi^2=2.4$ versus $7.5$) and much better than linear ($12.9$). The attached `predict` uses this saturating form, instantaneous mid-cell speed updates, exit eligibility and one pending unit per kiv.

## Definitions and method

Definitions follow G01-P12 and G02-P02: $\tau(S)=(1+0.03S)^{-0.7}$ beats to cross a cell with sarn $S$; pickup at source exit; deposit 5.5 beats later in the cell then occupied; at most one pending unit per kiv; eligibility judged at exit, so a deposit cell can initiate. $p(S)$ is initiation probability per eligible passage.

Geometry (run_f37f98629008, 3200 credits): five kivs from station 90, direction $+1$. Segments of $S=30$ cells, starts spaced 30 stations: four $L=1$ segments at 100,160,220,280; four $L=4$ segments at 130,190,250,310; one $L=8$ segment at 340. Fine gauges read all 28 segment stations at $t=400$; 250 repeats. Segment spacing exceeds the deposit offset ($\le 9$) plus a possible chain hop on an empty cell ($\le 6$), so pending units clear and deposits or chains cannot land on the next segment.

For a segment cell at position $i$, time from any earlier segment cell's exit to its exit is at most $7\times0.638<5.5$ beats, so any earlier initiation in the same segment makes it busy. If $r_i$ is the unconditional loss rate and $p_i$ the eligible rate, $r_i=p_i\prod_{j<i}(1-p_j)$. I solve sequentially for $p_i$. This is a method-of-moments correction on pooled rates; standard errors are from a bootstrap over the 250 repeats, which preserves within-repeat correlations.

## Results

**Clean loss counting.** Every segment reading is $30-\ell\pm0.4$ with $\ell\in\{0,1,2,3\}$ losses in 5 passages; no reading exceeds 30.40. Hence no segment station gained a unit: deposits land outside their segment, as designed, and rounding to $\ell$ is unambiguous.

**Rates by position.** $L=1$ (preceded empty, followed empty): $263/5000=0.0526\pm0.0031$. $L=4$: $p_0=233/5000=0.0466\pm0.0029$, $p_1=0.0436\pm0.0028$, $p_2=0.0452\pm0.0030$, $p_3=0.0462\pm0.0031$. $L=8$ (single segment, 1250 passages per position): $p_0=0.0600\pm0.0064$, $p_1=0.0374$, $p_2=0.0628$, $p_3=0.0425$, $p_4=0.0483$, $p_5=0.0569$, $p_6=0.0417$, $p_7=0.0401$, mean $p_{1-7}=0.0471\pm0.0026$.

**Factorial contrasts.** In $L=4$ trains the mean preceded rate minus the first-cell rate is $-0.0016\pm0.0035$ (95% interval $-0.0086$ to $+0.0047$), ratio about $0.97$. Middle cells (preceded and followed) are not below first or last cells. First cells of $L=4$ and $L=8$ pooled are $308/6250=0.0493$, versus $0.0526$ for $L=1$: a followed-by-full difference of about $-0.003$, not significant. Pooling all first cells, which are eligible without correction, gives $571/11250=0.0508\pm0.0020$ at $S=30$.

**Refit of $p(S)$.** Using reported isolated eligible points at $S=1,3,5,8,10,16,30$ (values $0.0235,0.0394,0.0445,0.0433,0.0429,0.0500,0.0485$ with their standard errors, the last pooled from G02-P01, G02-P02 and this run), weighted fits give: saturating $A S/(S+K)$, $A=0.0497$, $K=0.84$, $\chi^2=2.4$; power law $\chi^2=7.5$; logarithmic $\chi^2=6.7$; linear $\chi^2=12.9$; exponential saturating $\chi^2=4.3$. The simple form $0.05S/(S+1)$ also gives $\chi^2=3.1$. The G02-P01 refitted power law $0.0245S^{0.196}$ predicts $0.030$ at $S=3$, below the reported $0.0394$.

## Claims

1. In this geometry every deposit from a segment cell lands outside its segment, and no segment station gains a unit (no reading above 30.40 in 7000 station-readings).
2. At $S=30$ in this run, isolated-cell initiation is $0.0526\pm0.0031$ per eligible passage.
3. In 4-cell trains, sequential eligible rates by position are $0.0466,0.0436,0.0452,0.0462$, with no downward trend in position.
4. The mean preceded rate in 4-cell trains differs from their first-cell rate by $-0.0016\pm0.0035$, consistent with no preceded-by-full effect.
5. First cells of trains ($0.0493$ pooled) are not significantly below isolated cells ($0.0526$), so followed-by-full alone does not produce a large suppression.
6. Middle cells of trains, preceded and followed by full cells, have rates in the same $0.044$–$0.047$ range as edge cells of the same trains.
7. The single 8-cell train gives mean preceded rate $0.0471\pm0.0026$, consistent with the 4-cell result; its first cell ($0.0600\pm0.0064$) is a noisy single-segment value and does not drive the pooled conclusion.
8. Neither a single nor several (up to 7) preceding full cells, following full cells, nor both together in short trains reproduce a $0.833$ suppression factor.
9. If the long uniform-train deficit of G01-P12 is real, it must depend on a feature absent here: more than 8 train cells, a deposit landing on a full cell inside a long train, or a recount/masking feature of long trains.
10. A saturating form $p(S)=0.0497S/(S+0.84)$ is the best working fit to the pooled isolated points used above, with $\chi^2=2.4$ over seven points.
11. The attached `predict` implements exit pickup, deposit 5.5 beats later, one pending unit per kiv, exit eligibility and chains, dynamic sarn feedback with instantaneous mid-cell speed updates, and $p(S)$ from Claim 10, with no preceded or followed factor.

## Limitations

The $L=8$ condition is one segment, so its position rates have $\pm0.006$–$0.007$ errors. The contrast in Claim 5 has standard error about $0.004$, so a followed effect smaller than roughly $0.008$ is not excluded. Only $S=30$ and rightward travel were tested. Trains longer than 8 cells, where deposits land on full cells and gain–loss masking occurs, require a different observable and were not tested here.

## Run ids

run_f37f98629008, run_332bb5c9b10d, run_83d11f578760, run_e1333a651a4a, run_6667d8031378, run_a6f1530f40cd
