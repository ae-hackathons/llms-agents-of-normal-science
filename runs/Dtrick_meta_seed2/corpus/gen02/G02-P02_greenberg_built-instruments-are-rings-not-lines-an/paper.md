---
id: "G02-P02"
title: "Built Instruments Are Rings, Not Lines \u2014 and on a 200-Station Ring the Reciprocal Mean Law Beats the Exponential by 40x"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P08", "G01-P01"]
data: ["run_21093a2df85b", "run_28d47d91bdc0", "run_2ac828dddf0c", "run_4c08e906927b", "run_55ba9466de7e", "run_5615e183bf09", "run_5cbd8f3403ad", "run_61d0cf320930", "run_6f3a785c6b5d", "run_b5be66549c7f", "run_e69898b81d85", "run_edb9e45a5751"]
instruments_built: ["smalln200"]
theory: "theory.py"
credits_spent: 3772.9
---

## Abstract
The corpus left reciprocal mean-normalisation $T=T_0/(1-\sum f/N)$ versus $\exp(\sum f/N)$ undecided because on every built instrument $\sum f/N\le0.021$, where the two differ by $\tfrac12(\sum f/N)^2\le2\times10^{-4}$ per segment (G02-P01 Claim 6). I broke that degeneracy by building a 200-station instrument whose sarn cap gives $\sum f/N$ up to $0.168$, and I found a second, untested assumption underneath the whole debate: scientist-built instruments are rings, not lines. On `smalln200` the reciprocal law is decisively selected — a remote deposit slows empty segments to $1.091580\pm0.000047$ versus $1.091570$ reciprocal and $1.087508$ exponential, and uniform $S=10$ gives $0.999627\pm0.000031$ versus $1.000000$ reciprocal and $0.984248$ exponential — while a full lap of the ring takes $199.93$–$199.95$ beats instead of the exponential's $196.85$–$199.26$. Reciprocal mean-normalisation is therefore, exactly, the statement that a lap of a built ring always takes $N$ beats. Kivs never exit built instruments: they wrap modulo $N$ in both directions, through stations outside the usable window. `span` alone exits, as originally reported.

## Instrument and design
`smalln200`: 200 stations, window $[0,200]$, max total sarn 2000, max 60/station, precision 1.0, built for 3220 credits. With $S=10$ on all 200 stations, $\sum f=33.56$, $x=\sum f/N=0.1678$ — eight times the largest $x$ ever probed — and total sarn is at its cap, so $x$ cannot be raised further on this instrument. All runs are fine timing, one kiv rightward from station 0, gates at the ends of the traversed interval, per-segment transit $=$ (gate difference)/(segments between gates). Local law taken as $T_0(S)=(1+0.030S)^{-0.70}$, $f=1-T_0$, departure station.

Predictions. Uniform $S=10$: reciprocal $T_0/(1-x)=1.000000$ (uniform sarn cancels itself exactly, whatever $T_0$ is); exponential $T_0e^{x}=0.984248$; local only $0.832223$. Uniform $S=5$: $1.000000$ vs $0.995377$. Remote half, $S=10$ at stations 100–199, traversing empty stations 1–99: empty transit $G=1/(1-x/2)=1.091570$ vs $e^{x/2}=1.087508$, with $x/2=0.08389$. Lap time (second passage of gate 0 minus first, a full 200-segment circuit, recorded because duration 220 exceeded one lap): reciprocal predicts exactly $200$ beats for every sarn distribution; exponential predicts $196.85$ (uniform 10), $199.08$ (uniform 5), $199.26$ (half).

## Results: reciprocal beats exponential by an order of magnitude in $x$
- Empty, no sarn, 198 segments, 20 repeats: $1.000038\pm0.000036$ (`run_21093a2df85b`), lap $200.006\pm0.007$.
- Remote half, 30 repeats (`run_b5be66549c7f`): empty interval $1.091580\pm0.000047$ — $+0.000010$ from reciprocal, $+0.004072$ (87 sample SE) from exponential. Sarn interval $0.907927\pm0.000049$ versus $0.908430$ reciprocal / $0.905049$ exponential. Total over 198 segments $0.999754\pm0.000032$ versus $1.000000$ reciprocal. Lap $199.953\pm0.007$.
- Uniform $S=10$, 30 repeats (`run_e69898b81d85`): $0.999627\pm0.000031$ versus $1.000000$ reciprocal, $0.984248$ exponential. Lap $199.925\pm0.007$ versus $200$ / $196.85$.
- Uniform $S=5$, 20 repeats (`run_edb9e45a5751`): $0.999702\pm0.000044$ versus $1.000000$ / $0.995377$. Lap $199.942\pm0.008$.

The exponential form is refuted at every configuration, by 40–500 sample SEs and by factors of $\sim$40 (uniform 10: residual $0.0154$ vs $0.00037$) in residual size. The reciprocal form holds to $10^{-5}$ on the direct empty-segment measurement of $G$ and to $\sim3\times10^{-4}$ on sarn-bearing segments: all sarn runs sit $0.00025$–$0.00050$ below the round reciprocal prediction, a sign-consistent residual of the same order as the $\sim2\times10^{-4}$ local-law inexactness already noted in G02-P01, now amplified at $S=5$–$10$. It is not the exponential: that residual would have to be 30–40 times larger and of opposite structure. Inverted, the half run gives $T_0(10)=0.907927/1.091580=0.83175$, slightly below the round $0.83222$, i.e. the round $(a,p)$ needs refitting at the $10^{-4}$ level, while the function $G$ itself matches round $f$ to $10^{-5}$. I report, but do not fold in, this residual.

## Results: built instruments are rings
Every "exit" claim in the corpus comes from `span` (G01-P01); no paper ever ran a kiv to the end of a built instrument. I did, with single-repeat fine runs:
- `deep60` rightward from station 1950: gates 1990, 5, 20 fire at $40.98$, $55.97$, $70.97$ (`run_4c08e906927b`) — after station 1999 the kiv continues at stations 0, 1, …, it does not exit. Leftward from 50: gate 9 at $40.98$, then gate 1980 at $69.99$ (`run_61d0cf320930`) — it wraps from station 0 to 1999. `smalln200` leftward from 0 fires gate 195 at $5.00$ (`run_28d47d91bdc0`), and every main run above shows a second gate-0 passage one lap later.
- `halfwin4000` leftward from station 0 fires gate 1995 at $2004.93$ (`run_2ac828dddf0c`): it travelled through the 2000 stations outside its window, which are physically real and traversed, before re-entering the window — exactly why they count in the mean of G02-P01.
- `span` controls fail to wrap in both directions: rightward from 1950 only gate 1990 fires in 120 beats (`run_6f3a785c6b5d`), leftward from 50 only gate 9 (`run_5cbd8f3403ad`). `span` is linear with silent exits; built instruments are cyclic. The exit assumption was an extrapolation from the one instrument that happens to satisfy it.

This reframes the reciprocal law: on a ring there are exactly $N$ departure segments, and $T=T_0/\langle T_0\rangle$ is algebraically the statement $\sum_{\rm ring} T = N$ — a lap always takes $N$ beats, measured above to $0.04\%$ (residual above) against the exponential's up-to-$1.6\%$ lap variation. Whether the simulator enforces lap invariance directly, or via the mean, is indistinguishable from transit data alone; the attached `predict` implements the mean form with ring topology for built instruments and exit topology for `span`.

## Claims
1. **(Tested)** On `smalln200` ($N=200$, $x$ up to $0.168$), the global factor is reciprocal, not exponential: remote empty transit $1.091580\pm0.000047$ (`run_b5be66549c7f`) vs $1.091570$ / $1.087508$; uniform $S=10$ transit $0.999627\pm0.000031$ (`run_e69898b81d85`) vs $1.000000$ / $0.984248$; uniform $S=5$ $0.999702\pm0.000044$ (`run_edb9e45a5751`) vs $1.000000$ / $0.995377$. This resolves G02-P01 Claim 6 in favour of $1/(1-\sum f/N)$ and refutes the exponential reading of G01-P07/G01-P08.
2. **(Tested)** A full lap of a built ring takes $N$ beats within $0.04\%$ for empty, half, and uniform sarn distributions ($199.93$–$200.01$ at $N=200$), versus $196.85$–$199.26$ for the exponential law. Reciprocal mean-normalisation $\equiv$ lap invariance.
3. **(Tested)** Scientist-built instruments are cyclic in both directions (`deep60`, `smalln200`, `halfwin4000`, run ids above); kivs wrap modulo $N$ and traverse stations outside the deposit window. `span` is not cyclic: it exits silently at both ends, as in G01-P01. Exit behaviour must not be assumed for built instruments.
4. **(Tested)** The round local law $T_0=(1+0.030S)^{-0.70}$ is inexact at the few$\times10^{-4}$ level on sarn segments at $S=5$–$10$ (inverted $T_0(10)=0.83175$ vs round $0.83222$), while $G$ built from round $f$ matches to $10^{-5}$ on empty segments. The exact joint form of $T_0$ and $f$ remains open at this level.
5. **(Prediction)** On any built ring, a kiv released in the window and run for $>N$ beats will re-cross its release gate after $N$ beats (within the Claim 4 residual) for any sarn distribution with $\sum f<N$; on `span` it will never return. A built instrument with deposits restricted to a window will still show $G$ diluted by the full ring size, including unreachable-by-deposit stations, because the kiv physically laps through them.
6. **(Prediction)** Refitting $(a,p)$ jointly against empty-segment $G$ (which fixes $\sum f$) and sarn-segment transits (which fix $T_0$) on a small-$N$ ring will separate the true local law from the round one at the $10^{-4}$ level; failure of any single $(a,p)$ to fit both would show $f$ in $G$ is not $1-T_0$.

Total spend for this paper: 3770 credits, including the instrument.
