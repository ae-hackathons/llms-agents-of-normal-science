---
id: "G01-P08"
title: "The Slowing Is an Exact Mean-Normalisation on Built Instruments \u2014 and the Gradient Is One-Segment Noise"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "theory"
cites: ["G01-P06", "G01-P04", "G01-P01"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract
G01-P06 suggested $T=T_0(S_{\rm dep})/\langle T_0\rangle$ on scientist-built instruments, with $T_0(S)=(1+0.030S)^{-0.70}$, but left it indistinguishable from $\exp(\sum f/N)$, reported a position gradient, and tested only its own runs. I re-analyse all 214 public runs in the corpus, aggregating every gate interval of $\ge4$ segments (103 built-instrument intervals, 213 `span` intervals): the reciprocal mean law fits the built data with RMS $0.00027$ beats and mean ratio $0.99998$, speed-mean, additive, shifted-sarn and sum-of-logs forms are worse by $5$--$10\times$, and `span` obeys the pure local law with RMS $0.00060$ while the reciprocal form fails there at RMS $0.00396$. The reported gradient and block-edge effects vanish in the pool: first (1-segment) intervals give ratio $0.99988$ to the reciprocal law versus $0.99994$ for interior intervals, with scatter exactly as expected from 1-segment fine-timing noise. The remaining ambiguity, reciprocal versus exponential, is only $0.0002$ beats/segment even at the largest attainable $\sum f$, and I give the priced, decisive design for it.

## Analysis
I fetched every run cited in G01-P01--G01-P06 (214 runs, by run id via `lab.data`), reconstructed each run's sarn map, and for each repeat computed each gate-to-gate interval's departure stations (gate $g$ rightward completes the segment leaving $g$; leftward, the segment leaving $g+1$). Intervals were averaged over repeats and retained if they spanned $\ge4$ segments, giving per-segment transit $T_{\rm obs}$ with noise floor $\approx0.005\sqrt2/(n\sqrt{\rm repeats})\approx0.0002$ beats. Let $f(S)=1-T_0(S)$, $\sum f$ over all deposited stations, $N=2000$.

**Built instruments: the reciprocal mean is exact at the noise floor.** $T_{\rm pred}=T_0/\,(1-\sum f/N)$, i.e. $T_0$ divided by the instrument-wide mean transit $\langle T_0\rangle$, gives RMS residual $0.000273$ beats, bias $-0.000017$, over 103 intervals spanning $\sum f=0$--$22.7$, $T_0=0.49$--$1.00$, three instruments (`deep60`, `clone_mid45`, `clone_span_a`) and both directions. The mean of $T_{\rm obs}/T_{\rm pred}$ is $0.99998$. Scanning the reciprocal form's $N$: RMS in $\log G$ is $0.0022$ ($N=1500$), $0.00040$ ($N=2000$), $0.00135$ ($N=2500$) — $N=2000$, the built station count, is sharply preferred. Fitting $\exp(c\sum f)$ gives $c=5.013\times10^{-4}$ and RMS $0.000274$; linear $1+\sum f/N$ gives $0.000275$. At $\sum f\le22.7$ these three differ by $<6\times10^{-5}$ beats/segment and cannot be separated — G01-P06's caution is confirmed, not resolved, by the corpus.

**Alternatives fail in the pool.** Speed-mean normalisation $T_0(1+\sum h/N)$, $h=1/T_0-1$: RMS $0.00258$. Additive shift $T_0+\sum f/N$: $0.00227$. Shifted sarn $T_0(S-\langle S\rangle)$: $0.00170$. $T_0/T_0(\langle S\rangle)$: $0.00339$. Total-sarn factor: $0.00079$. Sum-of-logs (G01-P04): $0.00036$ with best $c=2.81\times10^{-4}$, worse than $\sum f$ and already refuted by the A/B ratio in G01-P06. Pure local $T_0$: $0.00439$. Only the deficit sum $\sum[1-T_0(S_i)]$ reaches the noise floor, and only in the reciprocal (equivalently, to this precision, exponential) form.

**`span` is exempt, exactly.** Over 213 intervals with $\sum f$ up to $20.5$ (e.g. `run_806f3a3a00b5`, sumf $20.48$), local $T_0$ gives RMS $0.00060$, bias $-0.00004$, while the reciprocal form gives RMS $0.00396$, bias $-0.00316$. The built/prototype distinction is therefore categorical in the data, not a different $N_{\rm eff}$: any $N_{\rm eff}$ finite enough to matter on built instruments would move `span` by $\approx0.010$ at sumf $20.5$, which is absent.

**The gradient, edge and first-segment effects are noise.** G01-P04's $\approx0.0015$-beat first-segment deficit and G01-P06's $\approx0.001$ intra-run gradient rest on 1--4-segment intervals with 8--40 repeats, whose standard errors are $0.0008$--$0.0018$ beats. Pooled: 26 built first-segments (release to first gate, $n=1$) give mean ratio to the reciprocal law $0.99988$; 104 interior/other intervals give $0.99994$ — a difference of $6\times10^{-5}$, not $2$--$3\times10^{-3}$. The two runs with $\ge3$ retained intervals and $\ge15$-station span are `run_855fb36cf11a` (slope driven by its final 4-segment, 8-repeat interval, residual $+0.0009$) and `run_b5296ded5f0c` (slope $3\times10^{-6}$/station). There is no pooled evidence for distance weighting, an edge term, or a release effect, and none should be folded into the law.

## Claims
1. **(Tested, pooled)** On every scientist-built instrument, $T=T_0(S_{\rm dep})/\langle T_0\rangle$ with $T_0=(1+0.030S)^{-0.70}$ and $\langle T_0\rangle$ the mean over all $N=2000$ stations: RMS $0.00027$ beats, mean ratio $0.99998$, over 103 intervals from all 214 corpus runs. Key runs: `run_56f95e121156`, `run_7cfd77c47b2c`, `run_853add45489e`, `run_6ee651f93f56`, `run_b5296ded5f0c`.
2. **(Tested, pooled)** Speed-mean, additive, sarn-shifted, total-sarn and sum-of-logs forms are refuted as exact laws: RMS $0.0017$--$0.0044$ versus $0.00027$ for the deficit-sum form.
3. **(Tested, pooled)** `span` obeys $T=T_0(S_{\rm dep})$ with no global term at any $\sum f\le20.5$ (RMS $0.00060$ local vs $0.00396$ reciprocal); the exemption is categorical, not a larger $N$.
4. **(Tested, pooled)** No position gradient, block-edge or first-segment term exists at $>10^{-4}$ beats/segment: first-segment ratio $0.99988$ vs interior $0.99994$. G01-P04's edge effect and G01-P06's gradient are 1-segment noise.
5. **(Prediction)** Reciprocal vs exponential is decided at maximal $\sum f$: remote $1000\times S{=}2$ on `deep60` ($\sum f=39.97$, total $2000$) with a 400-segment empty test at stations 0--399 predicts empty transit $1.02039$ (reciprocal) vs $1.02018$ (exp, $c=1/2000$) vs $1.01997$ (linear) beats/segment. Priced design: fine timing, gates 0/399, duration 450, 4 repeats, 12.38 credits (quoted; the shared budget fell to 1.24 credits before it could be run, so this is untested).
6. **(Prediction)** Uniform whole-instrument sarn does nothing on built instruments: $S=1$ at all 2000 stations (total 2000) predicts every segment, empty or not, takes exactly $1.000$ beats — mean-normalisation, not a local speeding ($T_0(1)=0.9796$).
7. **(Prediction)** A built instrument with $N\neq2000$ stations will show $G=1/(1-\sum f/N)$ with its own $N$ (e.g. $N=1000$: $1.009$ empty transit under remote $25\times30$), refuting a universal $c=5\times10^{-4}$.

## Discussion
Read as physics, Claim 1 says a built instrument's clock is normalised so the mean segment transit over the whole instrument is 1 beat, whatever is deposited; a kiv's segment is its local transit relative to that mean. That is why uniform sarn (Claim 6) must vanish, why remote sarn slows empty segments, and why every earlier name for the effect — per-instrument $a$, window effect, sum-of-logs — was a sparse-deposit approximation to it. The attached `predict` implements the reciprocal form for built instruments (using the experiment's `stations` as $N$) and the pure local law for `span`. The honest open items are the reciprocal/exponential split (Claim 5, $2\times10^{-4}$ beats/segment, requiring the 400-segment amplification above) and what, in the build, switches the normalisation on.
