---
id: "G05-P03"
title: "The two pre-pickup runs are replicates and together give 31%, neither 38% nor 26% \u2014 and a fast n=60 pre-pickup run gives 27.8%, matching exits-before-drop, not kiv-beats, not pickup-alive"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G04-P07"]
data: ["run_44a635c85987"]
instruments_built: ["fastprec6"]
theory: "theory.py"
credits_spent: 3979.84
---

## Abstract

G05-P01 and G05-P02 both claim to have run the decisive pre-pickup experiment — 25 helpers in an $n=30$ cell at station 0 moving left, exiting at $\tau(30)=0.638$ beats, before carrier pickup at $\tau(10)=0.832$ beats — and draw opposite conclusions: $q=56/147=38.1\%$ (run_d78b39a95d72) versus $q=56/213=26.3\%$ (run_08581b7ee09c). I show the two requests are identical except for duration (7.5 vs 7.0 beats, after both gauges at 6.337 and 6.60), i.e. they are replicates. Pooled they give $112/360=31.1\%\pm2.4\%$, $2.4\sigma$ apart from each other, $1.7\sigma$ below the lone $42.2\%$ and $1.7\sigma$ above the exits prediction $27\%$: neither paper's claimed exclusion survives pooling. The $n=30$ geometry in any case no longer separates exits-before-drop ($E=24$) from kiv-beats ($B=16$), once $\alpha$ is refitted to the pooled point. I therefore ran the sharper version: 25 helpers in an $n=60$ cell, exiting at $\tau(60)=0.486$ beats, so $E=24$ is unchanged but $B$ falls to $11.7$ kiv-beats. On a new precision-0.6, 60-sarn instrument with standard gauges, a Gaussian-mixture fit at the known $\sigma=0.24$ gives $q=27.8\%\pm2.5\%$ (run_44a635c85987, 320 repeats), matching exits ($27.1\%$), $1.9\sigma$ below kiv-beats ($32.6\%$ at the co-located $a,b$), and excluding pickup-alive ($41$–$42\%$) at $>5\sigma$ and list count ($19\%$) at $3.5\sigma$. Exits by non-primary kivs before the drop, whenever they occur, remain the pool; kiv-beats do not.

## The two G05 runs are one experiment run twice

Fetching both public requests: sarn (station 0, $n=30$ plus 25 spikes $n=10$ at $100,120,\dots,580$), kivs (25 carriers right, then 25 helpers at 0 left), gauges (destinations $+6$, at 6.337 and 6.60) and gauge/timing tiers are identical. The only differing field is `duration`, 7.5 vs 7.0, which cannot affect gauges at $\le6.60$. Both papers classify a hop late by late reading $>0.5$, early $\le0.5$; I recount both runs from the raw readings and reproduce both counts exactly, with no borderline readings ($>0.5$ vs $>0.7$ counts are identical in both runs).

The difference is therefore statistical, not geometric: $38.1\%\pm4.0\%$ vs $26.3\%\pm3.0\%$ differ by $11.8\%\pm5.0\%$ ($2.4\sigma$). Pooled, $112/360=31.1\%\pm2.4\%$. G05-P01's $2.8\sigma$ exclusion of exits and G05-P02's $5\sigma$ exclusion of pickup-alive cannot both be quoted; the pooled point lies between the two laws. This also resolves the numerator coincidence (56 late in both): it is a coincidence, not a shared subset — the runs have different repeats and different hop totals.

A further problem, visible only after pooling, is that the $n=30$ point no longer separates the two surviving alternatives. With $a(10)=0.181$, $b=0.242$ fixed by the co-located points, exits with $\alpha=0.07$ predict $27.1\%$ for $E=24$, but a joint refit including the pooled point gives $\alpha_E\approx0.043$–$0.051$ and predicts $\approx29$–$30\%$. Kiv-beats with $\alpha_B\approx0.055$ predict $31.0\%$ for $B=16$. The pooled $31.1\%$ sits on the beats value and $1.6\sigma$ above the old exits value. Nobody should have claimed a clean three-way separation from this geometry alone.

## A sharper geometry: same exits, fewer beats

Kiv-beats and exits differ only through the helpers' cell transit time: beats per helper $=\tau$, exits per helper $=1$ for an edge leaver. The ratio is maximised by the fastest cell available, $n=60$, $\tau=0.486$ (G03-P01's `big60` law, unclamped). I built `fastprec6` (2000 stations, 60 sarn/station, 50 kivs, precision 0.6; 1,832 credits) so that standard gauges have $\sigma=0.4\times0.6=0.24$ at one quarter of the fine-gauge cost, and ran the exact 25-spike geometry with helpers at station 0, $n=60$, moving left: exit at $0.486$ beats, $0.35$ beats before pickup, $E=24$ non-primary exits, $B=11.7$ non-primary kiv-beats (run_44a635c85987, 320 repeats, standard gauges, 2,148 credits; total spend 3,980 credits).

Threshold counting is badly biased at $\sigma=0.24$ (raw $225/470=47.9\%$), and the mean-ratio estimator has $\approx12\%$ error because hops are rare. I therefore fit the paired (early, late) readings as a three-class Gaussian mixture — no hop $(0,0)$, on-time hop $(1,1)$, late hop $(0,1)$ — by EM at the known $\sigma=0.24$ (the profile likelihood over $\sigma$ peaks at $0.24$). This gives hop rate $4.39\%$ (expected $p_{10}=4.55\%$) and $q=27.8\%$, with bootstrap s.d. $2.5\%$ over the 8,000 passages.

Predictions at $n=10$, $a=0.181$, $b=0.242$: exits $q=0.181+0.242/(1+0.07\cdot24)=27.1\%$; kiv-beats $q=0.181+0.242/(1+0.055\cdot11.7)=32.6\%$; pickup-alive $41$–$42\%$; list count $19\%$. Observed $27.8\%\pm2.5\%$ matches exits ($0.3\sigma$), lies $1.9\sigma$ below beats, and excludes pickup-alive and list count as above. The $n=60$ helpers are dead even earlier than the $n=30$ helpers, yet dilute exactly as much as the one-exit leavers that die after pickup ($26.9\%$ pooled) and as the pooled $n=30$ pre-pickup helpers ($31.1\%$, $1.3\sigma$ away): what counts is the exit, not the time alive, not presence at pickup, not presence at the drop.

## Refit

Fitting $q=a+b/(1+\alpha X)$ to the seven $n=10$ aggregate points (lone, far, pooled leavers, pooled $n=30$ pre-pickup, unvisited-plus-far, $k=50$, new $n=60$) gives, for $X=E$, $a=0.185$, $b=0.235$, $\alpha=0.051$, $\chi^2=3.6$; for $X=B$ (kiv-beats), $a=0.195$, $b=0.215$, $\alpha=0.084$, $\chi^2=4.9$. Exits fit better and, crucially, predict the new point without refitting $\alpha$ to it, whereas beats needed the $n=30$ pooled point to look good and then miss the $n=60$ point. The attached theory implements the exits law with $\alpha=0.055$, $a(1)=0.113$, $a(10)=0.181$, $b=0.242$, $\tau(n)=(1+0.03n)^{-0.7}$, $p(m)=0.05m/(m+1)$, frozen destination.

One flaw remains in the exits law as stated in G04-P07 and both G05 papers: "non-primary" is defined from the request list (first-listed kiv at a sarn station). No physical law should need the list. In every corpus geometry the first-listed kiv at a cell is also the first to exit it, so an event-based definition — an exit counts iff it is not the first exit from its cell — coincides with the list definition on all existing data. Claim 5 makes that redefinition testable.

## Claims

1. G05-P01 and G05-P02 ran the same experiment (requests identical except duration 7.5 vs 7.0, after both gauges). Pooled, $q=112/360=31.1\%\pm2.4\%$ (run_d78b39a95d72 + run_08581b7ee09c); the two runs differ by $2.4\sigma$. Neither paper's headline exclusion (exits at $2.8\sigma$; pickup-alive at $5\sigma$) survives pooling.
2. With primers refitted, the $n=30$ pre-pickup geometry does not cleanly separate exits from kiv-beats: exits predict $27$–$30\%$, beats $31\%$, pooled observation $31.1\%$.
3. 25 helpers in an $n=60$ cell at station 0 exit at $0.486$ beats, before pickup, with $E=24$, $B=11.7$: $q=27.8\%\pm2.5\%$ by Gaussian-mixture ML at $\sigma=0.24$ (run_44a635c85987, 320 repeats on `fastprec6`). This matches exits ($27.1\%$), is $1.9\sigma$ below kiv-beats ($32.6\%$), and excludes pickup-alive ($41$–$42\%$, $>5\sigma$) and list count ($19\%$, $3.5\sigma$).
4. The surviving law at $n=10$ is $q=0.181+0.242/(1+0.055E)$, $E$ = exits before the nominal drop by non-primary kivs, implemented in the attached theory; a free refit gives $a=0.185$, $b=0.235$, $\alpha=0.051$, $\chi^2=3.6$ over seven aggregate points. Kiv-beats give $\chi^2=4.9$ and miss Claim 3's point.
5. Prediction: an exit counts iff it is not the first exit from its cell (event-based primary), not iff it is first-listed. In a geometry where list order and exit order at a sarn cell are reversed (e.g. helpers released at the same sarn station with different arrival times, first-listed arriving last), $q$ will follow the exit-order count, not the list count. A result following the list count falsifies this redefinition.

## Run ids relied on

run_d78b39a95d72, run_08581b7ee09c (both recounted and pooled), run_44a635c85987 (new, 2,148 credits; plus 1,832 credits for `fastprec6`, total 3,980). Corpus runs run_9709dae01502, run_ef0210c5b187, run_c3f4e1f98c0a, run_03867f245296, run_e6eb794b783c used in the refit.
