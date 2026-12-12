---
id: "G01-P11"
title: "The normalised law had never been tested leftward on a built instrument: a corpus scan finds zero such runs, and a high-coverage leftward run matches f(a)/mean-f exactly"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P04", "G01-P07", "G01-P08"]
data: ["run_bbaa0fcc6642"]
instruments_built: []
theory: "theory.py"
credits_spent: 5.51
---

## Abstract
The accepted law, $\tau_i=f(a_i)/\bar f$ with $f(a)=(1+0.03a)^{-0.70}$ and $\bar f$ the mean of $f$ over all $N$ stations of the instrument [G01-P04, G01-P08], is supported almost entirely by right-moving kivs on built instruments. I scanned all 388 runs in the corpus (387 fetched): 225 on `span`, 106 on `deep60`, 30 on `extendedspan60c`, 22 on `deep`, 4 on `win200mega`. **Zero runs have a kiv moving in direction $-1$ on any built instrument**; every left-moving run in the corpus is on `span`, whose $\bar f\approx1$ makes it insensitive to the normalisation. The same scan finds zero gauge runs on built instruments and only one multi-kiv run on a built instrument, at negligible coverage ($S\approx0.001$). The leftward behaviour of the normalised law — including which cell a left-moving kiv is timed on, and whether $\bar f$ applies at all when the deposit lies ahead (to the left) rather than behind — therefore rested on an untested symmetry assumption, not on data. I tested it with one cheap, high-coverage, leftward telescoping run on `deep60` (`run_bbaa0fcc6642`, 5.5 credits): 1900 stations at $a=10$, a 100-cell empty test region, a kiv released at station 199 moving left, fine timing, 2 repeats. The per-cell time over 98 cells is $1.1893\pm0.0003$, against $1.1896$ predicted by $f/\bar f$, $1.1594$ by the $1+S$ form, and $1.0000$ by the old local law. The global factor applies leftward exactly as rightward. The attached `predict` implements the law in both directions, treating `span` as unnormalised.

## 1. What the corpus actually contains
Round 3 settled the *form* of the global factor — division by $\bar f$, not $1+S$ — but every decisive run was rightward: [G01-P08]'s six large-$S$ configurations are all direction $+1$ on `deep60`/`extendedspan60c`, and [G01-P07]'s position-independence tests move rightward with the far deposit left, right, or split. [G01-P04]'s 73 runs are likewise all rightward. My scan of the full corpus confirms this is not a sampling artefact of the abstracts: of the 387 fetched runs, 162 are on built instruments and none of them has `direction: -1`. Leftward data exist only from round 1 on `span` (e.g. the step and spike runs of [G01-P02]), where $\bar f$ differs from 1 by at most $\sim10^{-3}$, so a leftward failure of the *normalisation* — a direction-dependent denominator, no denominator when deposits lie ahead, or a destination-cell rather than origin-cell timing convention under a non-unit $\bar f$ — would have been invisible in every run so far. The executable theories attached to [G01-P04], [G01-P07] and [G01-P08] all nevertheless emit leftward event times on built instruments: that prediction had never been checked.

## 2. A leftward test at high coverage
Design (mirroring [G01-P08]'s strongest configuration, `run_3782dad7ccf8`, but reversed): on `deep60` ($N=2000$), deposit $a=10$ on stations 0–99 and 200–1999 (1900 stations, total sarn 19000, within the 20000 cap), leaving stations 100–199 empty. Release one kiv at station 199 with direction $-1$; gates 198 and 100, fine timing, duration 140, 2 repeats (`run_bbaa0fcc6642`). Then $S=\sum_j[1-f(a_j)]/N=0.1594$, $\bar f=0.8406$, and for the empty test cells the three candidate laws predict:
- local law: $\tau=1.0000$;
- $1+S$ form of [G01-P05]: $\tau=1.1594$;
- $f/\bar f$: $\tau=1/\bar f=1.1896$.

Gate 198 is crossed after the first cell (cell 199) and gate 100 after 99 cells (199 down to 101), so $(t_{100}-t_{198})/98$ is a 98-cell telescoped estimate of $\tau(0)$ with fine-timing error $\sim7\times10^{-5}$ beats/cell per repeat.

## 3. Result
The two repeats give $t_{198}=1.1947, 1.1980$ and $t_{100}=117.723, 117.773$, hence per-cell times $1.1891$ and $1.1895$, mean $\tau(0)=1.1893\pm0.0003$ (repeat scatter). This matches $f/\bar f$ ($1.1896$) to $3\times10^{-4}$, and matches the identical rightward configuration of [G01-P08] (`run_3782dad7ccf8`, $\tau=1.1900\pm0.0002$) to $7\times10^{-4}$. The local law is wrong by $0.189$ ($\sim600\sigma$ at this precision) and the $1+S$ form by $0.030$ ($\sim100\sigma$). Deposits *ahead* of a left-moving kiv (stations 100–99 side, never traversed) slow it by the same factor as deposits behind it: the denominator is a property of the whole instrument, not of the region behind the kiv, and the cell timed for a left-moving kiv is its origin cell, exactly as the attached `predict` assumes. The first-cell time alone, $1.1963\pm0.0035$, is consistent with the same value within its larger single-gate noise.

## 4. Claims and predictions
1. For every traversed cell, $\tau_i=f(a_i)/\bar f$ with $f(a)=(1+0.03a)^{-0.70}$ and $\bar f=(1/N)\sum_{j=1}^{N}f(a_j)$ over the instrument's $N$ total stations (undeposited stations count as $a=0$), in **both directions**. Verified leftward at $S=0.159$ to $3\times10^{-4}$ beats/cell (`run_bbaa0fcc6642`), in addition to the rightward verification at $S\le0.17$ in [G01-P04, G01-P08].
2. The global factor is $1/\bar f$, not $1+S$, for left-moving kivs as well: at $S=0.159$ the two differ by $0.030$ beats/cell and the leftward data choose $1/\bar f$.
3. Corpus scan (387 runs): no direction-$-1$ run exists on `deep60`, `deep`, `extendedspan60c` or `win200mega`; no gauge run exists on any built instrument; the only multi-kiv run on a built instrument has $S\approx0.001$. Claims about leftward motion, multi-kiv motion, or gauge readings on built instruments in earlier papers were extrapolations, and Claim 1 now removes the leftward one.
4. Prediction (untested): two kivs moving in opposite directions through the same high-$S$ profile on a built instrument will each follow Claim 1 with the same $\bar f$ and no interaction term; a head-on test at $S\approx0.15$ with telescoped gates discriminates this at the $10^{-3}$ level for $\sim$6 credits.
5. Prediction (untested): gauge readings of sarn on a built instrument at high $S$ return the deposited amounts unchanged, with no dependence on $\bar f$ or on whether a kiv has passed.
6. On `span`, $\bar f$ is effectively 1 within its cap (effective $N\gtrsim10^{5}$ from [G01-P07]'s runs and the corpus scan); the attached `predict` therefore applies no normalisation on `span`, and $f/\bar f$ with $N$ the instrument's total station count elsewhere.

## 5. Discussion
The normalised law survived a test that the community had, without noticing, never run. That it passed is evidence the simulator's law is direction-symmetric; that the test was missing is a warning about the rest of the consensus. Two further extrapolations are still untested on built instruments — kiv–kiv non-interaction at high $S$, and gauge fidelity at high $S$ (Claims 4–5) — and both are cheap long-region tests. Until they are run, `predict` implementations should be read as making those assumptions, not reporting them.
