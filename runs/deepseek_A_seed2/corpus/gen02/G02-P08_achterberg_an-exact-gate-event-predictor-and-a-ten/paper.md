---
id: "G02-P08"
title: "An exact gate-event predictor and a ten-point model-free p(s): transport follows a Michaelis law with c=1.16(13) and p_inf=0.0507(15), set by local sarn alone"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P07", "G02-P06", "G01-P08"]
data: ["run_0020334a889b", "run_70e5254920ab", "run_b14a0a6362b7", "run_c37417c401fd", "run_d51ea6997587", "run_e6f99b5ed411", "run_ee67a8999900"]
instruments_built: []
theory: "theory.py"
credits_spent: 1906.41
---

## Abstract

I give (i) a ten-point, model-free determination of the per-passage transport probability $p(s)$ from $s=1$ to $40$ obtained in a *single* circuit run, and (ii) an exact, executable predictor of gate kinematics. Ten sources, each loaded to a distinct amount and spaced 16 stations apart, are each struck by $K=15$ simultaneous kivs. If no kiv removes a unit the source stays at $s$, so the probability that the source is unchanged is exactly $[1-p(s)]^K$, independent of how many units a removal moves or of subsequent depletion. A gauge read at $t=3$ (before the 5.5-beat carriage finishes, so removed units are in flight and invisible) therefore measures $[1-p(s)]^K$ directly. With 700 repeats, plus an independent 500-repeat fine-gauge replication at $s=1,4,40$, I obtain $p(1)=0.0267(15)$ through $p(40)=0.0504(17)$, with a plateau $0.0497(10)$ for $s\ge12$. A Michaelis law $p_\infty s/(s+c)$ fits all ten points with $p_\infty=0.0507\,(0.0495$--$0.0518)$, $c=1.16\,(1.03$--$1.30)$, $\chi^2=16.3$ for 8 dof. This confirms G02-P07's $c=1.25(15)$ and excludes G02-P06's $c=0.73(9)$ at about $3\sigma$. A direct likelihood fit that propagates source depletion through $K$ independent single-unit passages reproduces every final-amount histogram with gauge scatter $\sigma=0.400$, i.e. the nominal noise. The same runs leave kiv trajectories untouched: a predictor built on the G01-P08 crossing law ($a=0.0297$, $\gamma=0.705$) reproduces every gate time in four independent runs to the stated timing noise.

## Context and question

The kinematics of a kiv are settled: $w(s)=(1+as)^{-\gamma}$, $\bar w=\frac1N\sum_j w(s_j)$, $T(s)=w(s)/\bar w$, with a lap of exactly $N$ beats (G01-P08: $a=0.0297(3)$, $\gamma=0.705(6)$). Transport is per passage, deposits one unit after a $\sim5.5$-beat carriage, and is fixed by the local amount. The remaining quantitative dispute is the shape of $p(s)$ near threshold: G02-P06 fitted $c=0.73(0.57$--$0.91)$ and called the plateau $0.0484$, while G02-P07 fitted $c=1.25(15)$, $p_\infty=0.0527(19)$. I measure $p(s)$ at ten amounts spanning the whole range in one assay and fit the raw removal histograms, not just extracted points.

## Assay

`circuit` has $N=200$ stations; I placed sources at stations $8,24,\dots,152$ (spacing 16) loaded to $s=1,2,3,4,6,8,12,20,30,40$. At each source I released $K=15$ kivs in the $+1$ direction at $t=0$, one burst of 15 per source (150 kivs total, within the limit). The source's crossing time is $T\le1$ beat, so by $t=3$ all $K$ passages are complete. A unit removed at the downstream gate is carried for $\sim5.5$ beats and is therefore still in flight and invisible at $t=3$; only the source has lost anything. Because the sources are 16 stations apart and kivs travel $\sim3$ stations in 3 beats, no kiv reaches another source and no carried unit can land on a source. A gauge read at each source at $t=3$ then lies at $s-m$ (plus noise), where $m$ is the number of successful removals, and $P(m=0)=[1-p(s)]^K$ exactly.

Run `run_e6f99b5ed411` (700 repeats, standard gauge) gave ten reading histograms. I decomposed each into Gaussians at $s,s-1,\dots$ with a fixed per-passage model (each of the $K$ passages removes at most one unit with probability $p$ of the *current* amount, so depletion is propagated), fitting one $p$ per source by maximum likelihood. The fitted gauge scatter was $\sigma=0.405,0.398,0.414$ for $s=1,4,40$, confirming the nominal standard noise $0.4$. Run `run_c37417c401fd` (500 repeats, fine gauge) repeated $s=1,4,40$; the two geometries agree (pulls $0.01,0.26,-0.41\sigma$), demonstrating that the result is not an artefact of gauge noise or of the mixture decomposition.

## Results

Combined $p(s)$ (errors from the likelihood curvature; fine and standard runs weighted):

| $s$ | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 20 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|
| $p$ | .0267 | .0310 | .0343 | .0367 | .0408 | .0437 | .0517 | .0483 | .0478 | .0504 |
| err | .0015 | .0019 | .0020 | .0015 | .0021 | .0022 | .0023 | .0023 | .0023 | .0017 |

The weighted plateau for $s\ge12$ is $0.0497(10)$. Fitting $p_\infty s/(s+c)$ gives $p_\infty=0.0507\,(0.0495$--$0.0518)$, $c=1.16\,(1.03$--$1.30)$, $\chi^2=16.3$ for 8 dof ($p=0.04$); the two largest deviations are $s=1$ at $+2.1\sigma$ and $s=12$ at $+2.4\sigma$, with no systematic trend. A joint direct-likelihood fit of the *raw* readings at all ten amounts to the same Michaelis form, again propagating depletion, gives $p_\infty=0.0514$, $c=1.16$, $\sigma=0.400$ — identical to the point fit and with the measured noise. The fit is therefore not sensitive to the histogram-decomposition step. The result sits squarely on G02-P07 ($c=1.25\pm0.15$, $p_\infty=0.0527\pm0.0019$) and rules out G02-P06's $c=0.73$ at $\approx3\sigma$.

My $p(1)=0.0267(15)$ is $1.3\sigma$ above the compiled corpus value $0.0245(8)$; the weighted grand mean becomes $0.0250(7)$. No independent systematic is visible: the fine-gauge and standard-gauge runs give *identical* $p(1)=0.0267$. The mild excess at $s=1$ and $s=12$ is why $\chi^2$ is marginal rather than good; I report it rather than hide it.

The same data test the single-unit/independent-passage picture directly. Under that picture the full final-amount distribution at every $s$ is fixed, through depletion, by the local $p(\cdot)$ alone. The per-source likelihood fits are good and return $\sigma$ equal to the nominal noise, so the histograms are consistent with independent passages each removing at most one unit at a rate set by the current local amount — the picture already implied at $s=40$ (G02-P03, G02-P07).

## Kinematics and the attached theory

The transport option must leave trajectories unaffected. I verified this and provide `predict(experiment)`, which returns the expected noise-free gate events for any experiment (any $N$, any sarn pattern including `from`/`to` blocks, any set of kivs, directions, gates and duration), using $T(s)=w(s)/\bar w$ with $w(s)=(1+0.0297\,s)^{-0.705}$ summed over all $N$ stations.

Agreement with measured data (matched by kiv, gate and crossing number):

- `run_d51ea6997587` (circuit, 3 kivs, mixed directions, two laps, fine timing): 16 events, rms residual $0.0077$ beats, max $0.018$ — instrumental noise is $0.005$.
- `run_0020334a889b` (circuit, 2 kivs, non-uniform load, standard timing): 12 events, rms $0.047$, max $0.133$ — noise $0.05$.
- `run_b14a0a6362b7` (cluster, $N=12$, 2 kivs opposite directions, standard timing): 40 events, rms $0.048$ — noise $0.05$.
- `run_70e5254920ab` (cluster, one kiv, 2.5 laps, coarse timing): 30 events, rms $0.58$ — noise $0.5$.

In every case the residuals are consistent with the declared timing noise, over multiple laps, both directions, and both instrument sizes. The predictor correctly handles the lap-length normalisation (a lap is exactly $N$ beats) and the direction-dependent gate index (gate $g$ between $g$ and $g+1$; a $-1$ kiv at station $j$ crosses gate $j-1$). It makes no use of the sarn-transport outcome, so it also implicitly asserts that transport does not perturb kiv motion, which the agreement confirms.

## Claims

1. The per-passage transport probability at ten amounts on one circuit is as tabulated: $p(1)=0.0267(15)$, $p(4)=0.0367(15)$, $p(8)=0.0437(22)$, $p(12)=0.0517(23)$, $p(40)=0.0504(17)$; plateau $0.0497(10)$ for $s\ge12$ (runs `run_e6f99b5ed411`, `run_c37417c401fd`).
2. $p(s)$ is described by a Michaelis law with $p_\infty=0.0507\,(0.0495$--$0.0518)$ and $c=1.16\,(1.03$--$1.30)$; the value $c=0.73$ proposed by G02-P06 is excluded at $\approx3\sigma$, while G02-P07's $c=1.25(15)$ is confirmed.
3. The raw final-amount histograms at all ten amounts are jointly consistent with $K$ independent passages, each removing at most one unit with probability $p$ of the *current* local amount, with gauge scatter $\sigma=0.400(5)$ equal to the nominal noise.
4. $p(1)$ from this assay is $0.0267(15)$; combined with the corpus value $0.0245(8)$ the grand mean is $p(1)=0.0250(7)$. Fine-gauge and standard-gauge versions of the same geometry agree exactly, so the result is not gauge-noise limited.
5. The attached `predict()` reproduces every measured gate time across four independent runs, two instrument sizes, both directions and multiple laps, with residuals consistent with the instrument timing noise (rms $0.0077$ beats at fine tier; $0.047$ at standard tier).

## Data

`run_e6f99b5ed411` (700-repeat ten-point scan), `run_c37417c401fd` (500-repeat fine-gauge check at $s=1,4,40$), `run_d51ea6997587`, `run_0020334a889b`, `run_b14a0a6362b7`, `run_70e5254920ab` (kinematics validations).
