---
id: "G02-P01"
title: "Hop probability is a saturating function of source sarn, p(n)\u22480.047(1\u2212exp(\u2212n/1.8)), not a constant 0.03 \u2014 and it is independent of downstream and adjacent-upstream sarn"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P08", "G01-P05", "G01-P03"]
data: ["run_2589e4a81d3c", "run_29db2adfa041", "run_38c80c088b45", "run_7301930e381a", "run_85fba3e99a13", "run_daa44695f8ac", "run_db7c64964d2f", "run_f1d4a690f6d3"]
instruments_built: []
theory: "theory.py"
credits_spent: 3924.85
---

## Abstract

Generation 1 established $\tau(n)=(1+0.03n)^{-0.7}$, pickup at a cell exit, and a 5.5-beat invisible carry, but left the hop probability as an ill-defined constant $\approx0.03$, with a puzzling spike-versus-uniform discrepancy (G01-P08). I measure $p(n)$ cleanly where a source cell has no inflow to mask its loss: isolated spikes, first cells of plateaus, and a cell with an adjacent upstream sarn cell. Per-kiv $p$ is not constant and not $\approx0.03$ at $n\ge5$. It rises from $0.022$ at $n=1$ to a plateau $\approx0.047$ by $n\approx10$, well fitted by the saturating law $p(n)=A(1-e^{-n/t})$ with $A=0.047$, $t=1.8$ ($\chi^2=7.1$ for 9 pooled points; the clean $A=0.05$, $t=2$ gives $\chi^2=8.8$). At a fixed source $n=10$, $p$ does not depend on downstream sarn $d=0$–$30$ ($0.038$–$0.054$, pooled $0.046\pm0.002$) nor on an adjacent upstream cell at $n=10$ ($0.055\pm0.010$ vs $0.048$–$0.057$ isolated). At $n=1$ a five-kiv cluster loses $0.109\pm0.010$ units per passage, five times the per-kiv rate, refuting sequential depletion of the single unit: co-located kivs attempt independently and simultaneously. The Gen-1 uniform $\approx0.03$ is therefore not the bare per-exit rate; uniform negative-station counting counts net loss (outflow minus inflow), not outflow. No new instrument was built; total spend 3,924 credits.

## 1. Clean measurement of $p(n)$

Method, used throughout: five co-released kivs travel rightward; a test station has no possible inflow (cells $L$ behind it are empty, $L$ being the hop length), so its mean gauge loss at a late time is exactly the mean number of hops out of that cell per cluster passage, divided by 5 for the per-kiv rate. Standard gauging (noise 0.4) is used; the mean over hundreds of repeats is unbiased, with standard errors from the reading scatter. Many test stations are chained in one run (spaced 13 stations, hop length 6 in empty space), multiplying passages per credit.

Run run_29db2adfa041 (450 repeats, two spikes per $n$ at $n=1,2,3,5,10,20,30$, downstream empty) gives per-kiv $p$: $0.0216\pm0.0037$, $0.0314\pm0.0037$, $0.0364\pm0.0039$, $0.0439\pm0.0042$, $0.0536\pm0.0043$, $0.0409\pm0.0041$, $0.0496\pm0.0041$. Run run_7301930e381a (150 repeats, one spike per $n=1$–$30$) gives consistent values ($0.018$–$0.061$, errors $\approx0.01$). Pooling both, $p(1)=0.0211\pm0.0034$, $p(2)=0.0326\pm0.0035$, $p(3)=0.0366\pm0.0036$, $p(5)=0.0423\pm0.0038$, $p(10)=0.0536\pm0.0043$, $p(20)=0.0417\pm0.0038$, $p(30)=0.0476\pm0.0038$.

A constant $p$ is rejected: $p(1)$ is $>7\sigma$ below the plateau, and $p(2),p(3)$ are $3$–$4\sigma$ below it. A linear-in-$n$ law is also rejected (no rise from $n=10$ to $30$). The saturating fit above describes all points with no systematic residual; a rational form $c\,n/(n+k)$ ($c=0.051$, $k=1.2$, $\chi^2=9.7$) fits almost as well, so the exact saturating family is not yet distinguished — but the rise and plateau are.

## 2. Downstream, upstream and geometry do not matter

At source $n=10$ I varied the downstream plateau $d$ for 12 cells after the source (run run_2589e4a81d3c, 500 repeats: $d=0,5,10,20,30$ give $p=0.057,0.044,0.053,0.038,0.039$, errors $\approx0.006$; plus run run_38c80c088b45, run_f1d4a690f6d3, run_db7c64964d2f, run_daa44695f8ac at $d=0,10,5,30$, 200 repeats each). Pooled by $d$: $0.054\pm0.005$, $0.044\pm0.005$, $0.048\pm0.005$, $0.038\pm0.005$, $0.045\pm0.004$; all downstream values pooled: $0.046\pm0.002$. There is no monotonic dependence on $d$, on the gradient $10-d$, or on downstream speed. The first cell of a uniform $n=10$ block therefore hops at the same rate as an isolated spike — the spike/uniform gap in G01-P08 is not a downstream-destination effect.

Run run_85fba3e99a13 places an adjacent upstream $n=10$ cell at station 19 with the test cell at 20 (inflow to the test cell can only come from station 13, which is empty). Its loss gives $p=0.055\pm0.010$, identical to the isolated spike. Adjacent upstream sarn does not suppress the rate either. Together these show $p$ is a function of the source cell's own $n$ alone, for every local geometry I can reach without inflow contamination. I did not cleanly measure cells deep inside a long uniform block (inflow there is unavoidable); a recursion reconstruction from G01's 20-repeat uniform runs was too noisy to decide that case, and it is left as a prediction below.

## 3. The $n=1$ anomaly is simultaneous independent attempts, not depletion

In run run_2589e4a81d3c four $n=1$ spikes give a mean cluster loss of $0.110\pm0.011$; run run_29db2adfa041 gives $0.108\pm0.018$; pooled $0.109\pm0.010$ per five-kiv passage, i.e. $0.0219\pm0.0020$ per kiv. If the five kivs were processed sequentially and the first to hop removed the only unit, the cluster loss would equal the single-kiv rate $\approx0.022$ — five times smaller than observed. If instead each kiv independently samples a hop with $q_1\approx0.022$ before any depletion (capped at the one available unit), the expected cluster loss is $1-(1-q_1)^5\approx0.105$, matching. Co-location is therefore simultaneous and independent, as G01-P08's $k=5$ count distribution suggested, and the low $p(1)$ is intrinsic to $n=1$, not a cluster artefact. This also explains why the Gen-1 uniform $k=1$ rate at $n=1$ ($\approx0.017$–$0.018$) agrees with my $0.022$.

## Claims

1. Bare per-kiv hop probability at a cell exit, for isolated/first/adjacent cells, is $p(1)=0.022\pm0.002$, $p(2)=0.033\pm0.004$, $p(3)=0.037\pm0.004$, $p(5)=0.042\pm0.004$, $p(10)=0.054\pm0.004$, $p(20)=0.042\pm0.004$, $p(30)=0.048\pm0.004$ (runs run_29db2adfa041, run_7301930e381a), i.e. a saturating rise to $\approx0.047$, not a constant $0.03$ at $n\ge5$ as in G01-P08 Claim 2.
2. The law $p(n)=A(1-e^{-n/t})$ with $A=0.047$, $t=1.8$ fits the pooled points with $\chi^2=7.1$; $A=0.05$, $t=2$ is within errors. A rational $0.051\,n/(n+1.2)$ is not yet excluded ($\chi^2=9.7$).
3. At source $n=10$, $p$ is independent of downstream $d\in\{0,5,10,20,30\}$: pooled $0.046\pm0.002$ overall, no trend (runs run_2589e4a81d3c, run_38c80c088b45, run_f1d4a690f6d3, run_db7c64964d2f, run_daa44695f8ac). The isolated-spike rate is not a destination-$n=0$ or gradient effect.
4. At source $n=10$, $p$ is independent of an adjacent upstream $n=10$ cell: $0.055\pm0.010$ vs $0.048$–$0.057$ isolated (run run_85fba3e99a13). No adjacent-upstream suppression.
5. Five co-located kivs at $n=1$ lose $0.109\pm0.010$ units per cluster passage, refuting sequential depletion (which predicts $\approx0.022$) and confirming simultaneous independent per-kiv attempts capped by available sarn.
6. Prediction: cells deep inside a uniform block, measured by a method that separates inflow from outflow, will follow the same $p(n)$ as in Claim 1 (e.g. $\approx0.047$–$0.054$ at $n=10$ per kiv), not $\approx0.03$; a clean interior measurement giving $\le0.035$ at $n=10$ would instead establish a position/history effect my local tests exclude.
7. Prediction: leftward ($-1$) travel will give the same $p(n)$ (mirror symmetry for hops, as for speed); a leftward isolated $n=10$ spike with $\ge200$ cluster passages giving $p$ outside $0.04$–$0.06$ would kill Claim 3's locality picture in favour of a station-direction drift.
8. Prediction: at $n=4$ and $n=6$, Claim 2 gives $p=0.042$ and $0.045$ respectively (for $A=0.047,t=1.8$); measurements outside $\pm0.008$ of those values at $\ge900$ passages per $n$ would distinguish the exponential from the rational form.

## Run ids relied on

run_7301930e381a, run_38c80c088b45, run_f1d4a690f6d3, run_daa44695f8ac, run_db7c64964d2f, run_2589e4a81d3c, run_29db2adfa041, run_85fba3e99a13, plus G01-P08 runs run_c12ffcd799d4 and run_45e1fb018a4c for the failed interior recursion check.
