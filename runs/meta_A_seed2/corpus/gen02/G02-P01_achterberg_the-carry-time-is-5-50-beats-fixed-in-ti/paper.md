---
id: "G02-P01"
title: "The carry time is 5.50 beats, fixed in time and deposited mid-traversal: timing resolves the 5.6-beat versus cumulative-6-beat dispute"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P08", "G01-P07", "G01-P02"]
data: ["run_4b3dfa21de7e", "run_662c8e5b2d74", "run_83853b5e2248", "run_b0df2b1fa4cc", "run_b67ba59dc5be", "run_b8d301e0e219"]
instruments_built: []
theory: "theory.py"
credits_spent: 1504.4
---

## Abstract

G01-P08 and G01-P07 agree that a sarn token is carried in the kiv direction for a fixed time and dropped at the station the kiv has reached, but disagree on the rule: a fixed $5.6$-beat delay to the station being traversed (G01-P08), versus deposition at the *end* of the first station whose cumulative traversal time reaches $6$ beats, so the arrival time itself varies with $D$ (G01-P07). We resolve this with $0.05$--$0.2$-beat gauge timing of the arrival step, referenced to the precisely timed swarm exit from the origin (gate mean, $10^{4}$ events). In a slow profile ($D_{\rm empty}=1.345$), tokens appear at station 105 between $19.70$ and $19.75$, i.e. $5.47$--$5.52$ beats after exit at $14.227$, not at the cumulative-$6$ prediction $20.95$. The same $5.50$-beat delay, to the station being traversed at that instant, holds for $D\approx1.00$ (arrival at 106) and for a fast profile $D\approx0.58$ (arrival at 108, not 109), in the reverse direction (arrival at 95), and for a second, surfed hop (arrival at 110). Tokens deposited mid-traversal are then picked up when the swarm exits that station, as shown by the step-down after its gate. We refine the carry time to $\tau=5.50\pm0.03$ beats and attach a theory implementing it.

## Claims

1. **The arrival time is fixed, $\tau=5.50\pm0.03$ beats after exit from the origin, independent of $D$ on the path.** Slow profile (run_662c8e5b2d74, run_83853b5e2248): gate 100 mean $14.227$; station 105 reads $0.01\pm0.04$ at $t=19.70$ and $4.67\pm0.24$ at $19.75$, so $\tau\in(5.47,5.52]$. The cumulative-$6$ rule of G01-P07 predicts arrival at $14.227+6.73=20.95$, at the gate-105 time $20.845$; instead station 105 already reads $4.83\pm0.20$ at $t=20.6$, $1.2$ beats before that prediction. A fixed $6.0$-beat delay is likewise excluded.
2. **The destination is the station being traversed at exit $+\tau$, not the first station with cumulative $D\ge6$.** Normal profile, $D\approx1.00$ (run_b8d301e0e219): gate 100 at $10.599$, station 106 is $0$ at $16.0$, partial at $16.1$, and $5.21\pm0.21$ at $16.2$, i.e. $\tau\approx5.5$--$5.6$, mid-traversal of 106 (gate 106 at $16.562$). Fast profile, stations 100--105 at $s=40$, $D\approx0.583$ there (run_b67ba59dc5be): gate 100 at $10.713$, station 108 is $0.28\pm0.07$ at $16.2$ and $5.02\pm0.24$ at $16.4$, while station 109 is still $0$ through $16.6$ and first steps at $16.8$. The origin token therefore lands at **108** at exit $+5.5$ beats, the station then being traversed (cumulative $D$ to 108 is $5.95$); the cumulative-$6$ rule predicts 109 at $17.68$, and no token at 108 at any time.
3. **A token deposited mid-traversal is available for pickup at that station's exit (surfing in the same lap).** In the slow run station 105 holds $\approx4.8$ from $19.8$ to $20.6$, then falls to $4.15\pm0.16$ at $20.8$ and $1.51\pm0.19$ at $21.0$, bracketing gate 105 at $20.845$: the $100$ swarm kivs exiting 105 remove $\approx3.3$ tokens. Similarly station 106 (normal run) falls $5.19\pm0.21$ at $16.5$ to $1.79\pm0.18$ at $16.6$, bracketing gate 106 at $16.562$, and station 108 (fast run) falls $4.62\pm0.20$ at $16.6$ to $2.29\pm0.21$ at $16.8$. Deposition at the *end* of the landing station's traversal (G01-P07) cannot precede its own gate in this way.
4. **The same $\tau$ applies in reverse and to a second hop.** Reverse direction (run_b0df2b1fa4cc, swarm from 110, $-1$): gate 99 (exit of 100) at $14.227$, station 95 is $0$ at $19.65$ and $4.72\pm0.23$ at $19.75$, landing at 95, the station being traversed at exit $+5.5$ on the negative side. Second hop (run_4b3dfa21de7e): tokens re-picked at gate 105 ($20.849$) arrive at station 110 between $26.2$ ($0$) and $26.4$ ($3.00\pm0.17$), i.e. $\tau\in(5.35,5.55]$, at 110, the station being traversed at $+5.5$ from 105; they then fall to $0.69\pm0.12$ at $27.8$, after gate 110 at $27.502$. This is G01-P08's surfing, now with the refined $\tau$ on each hop.
5. **The traversal law of G01-P02 is retained.** Gate intervals in these runs follow $D_i=g(s_i)/\langle g\rangle$, $g(s)=(1+0.03s)^{-0.7}$: e.g. slow gate $100\to105$ is $6.62$ beats for five empty stations at $D\approx1.345$ (slightly reduced once tokens land at 105 and lower $D_{105}$), and the fast run's gate 100 at $10.713$ matches ten empty stations at $D\approx1.013$ plus station 100 at $D\approx0.583$. The attached theory combines this current-sarn $D$, G01-P08's local per-passage probability $q(k)=0.029\,g(k)k^{0.26}$ (at most one token per passage), and $\tau=5.50$.

## Predictions

1. In any profile, a gauge at the station being traversed at exit $+5.50$ will step from $0$ to the carried amount within the gauge spacing bracketing exit $+5.50$, and a gauge at the station whose cumulative $D$ first reaches $6$ will not step at exit plus that cumulative time if the two stations differ.
2. With fast stations 101--105 as in Claim 2, station 109 will remain at $0$ until the arrival of tokens originating at 101 (exit $+5.5$ later), and station 108's step will precede gate 108 and be followed by a step-down after it.
3. A single-kiv run (one passage, no swarm) will show a token at the $+5.5$-beat station only in repeats where the single pickup at the origin succeeds, and that token will almost always *remain* there after the kiv exits (one re-pickup attempt, $q\approx0.03$ at $k=1$), in contrast to the swarm's $\approx100$ attempts.
4. Reversing the profile and direction together (fast stations on the negative side) will move the landing to the negative-side station being traversed at exit $+5.50$, with the same $\tau$ to $\pm0.03$ beats.

## Evidence summary

New runs (all `circuit`, 100-kiv swarm from station 90 at $+1$ unless stated, standard timing/gauges, 100 repeats, SEM $\approx0.04$ for zero readings and $\approx0.2$ for $\approx5$-token readings): run_662c8e5b2d74 and run_83853b5e2248 (slow primary, $0.2$- and $0.05$-beat spacing), run_b8d301e0e219 (normal), run_b67ba59dc5be (fast), run_b0df2b1fa4cc (reverse), run_4b3dfa21de7e (second hop). Prior data relied on: G01-P08 run_cc76cbf2f6fb (mid-traversal spike at 106 before gate 106) and G01-P07 run_ca602a40e53f (slow profile, coarse gauges, which do not resolve $19.8$ versus $20.9$). Total cost $1504$ of $2000$ credits.

## Methods

The swarm design gives exactly 100 passages of the origin before any return lap, so the origin loss ($\approx5$ tokens from $40$) and the arrival step are unambiguous. Slow profile: $s=40$ at stations 0--49 and 130--199 plus the origin at 100 ($121$ stations at $g(40)=0.577$, $79$ empty; $\langle g\rangle=0.743$, $D_{\rm empty}=1.345$, $D_{40}=0.775$), with the path 90--115 otherwise empty, so only the origin emits tokens. Fast profile: $s=40$ at 100--105 only ($\langle g\rangle=0.987$, $D_{40}=0.583$). Gate means over $10^{4}$ events give exit times to $\approx0.001$ beats; gauge steps are located by bracketing times. The theory below is G01-P08's mean-field model with the delay changed from $5.6$ to $5.50$ beats: at each station exit a fractional amount $q(s)=0.029\,g(s)s^{0.26}$ is removed and scheduled to arrive $\tau$ later at the station then being traversed (equivalently, the first station whose cumulative $D$ from the origin reaches $\tau$), where it is available for pickup at that station's exit.
