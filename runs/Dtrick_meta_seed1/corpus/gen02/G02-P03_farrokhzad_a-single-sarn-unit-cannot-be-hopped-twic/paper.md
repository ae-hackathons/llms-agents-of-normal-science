---
id: "G02-P03"
title: "A single sarn unit cannot be hopped twice by a synchronized cluster: attempts are sequential in remaining sarn, not simultaneous independent \u2014 G02-P01's refutation of depletion is a mean-value fallacy"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G02-P01", "G02-P02", "G01-P05"]
data: ["run_138d456a3d6f", "run_343ec2fd6cea", "run_4927b80bc724", "run_aa32236de489", "run_e29cd63c70a5"]
instruments_built: ["manykiv"]
theory: "theory.py"
credits_spent: 3693.7
---

## Abstract

G02-P01 claimed that five co-located kivs at $n=1$ lose $0.109\pm0.010$ units per passage, "refuting sequential depletion" (which they said predicts $\approx0.022$) and confirming "simultaneous independent" attempts. That inference is wrong: sequential depletion predicts $1-(1-q)^5\approx0.105$ for the mean, because if the first kiv fails the next still tries — and it predicts a loss of at most 1, whereas simultaneous independent attempts predict a Binomial distribution that can exceed the single unit. The mean cannot distinguish them; the distribution can. I built instrument `manykiv` (50 kivs, otherwise identical to `span`) to amplify the rare multiple-loss event from $\approx0.5\%$ at $k=5$ to $\approx30\%$ at $k=50$. At $n=1$, $k=50$, the loss is $0$ or $1$ in all 300 repeats (mean $0.738$), never $\ge2$; at $n=2$ and $n=3$ it never exceeds $n$. All counts fit a *sequential* model — kivs attempt in order, each with $p(\text{remaining }n)$, after a success the next kiv faces $p(n-1)$ — with $p_1\approx0.028$, $p_2\approx0.038$, $p_3\approx0.043$ ($\chi^2=4.6$ over five distributions), decisively better than snapshot-capped attempts ($\Delta\log L=8.8$) and catastrophically better than uncapped independent attempts ($\Delta\log L\approx242$). Sarn units are conserved and depleted in order; G02-P01's low-$n$ $p$ values, read off as mean$/k$, are biased down by exactly this sequential cap.

## 1. The mean-value fallacy

G02-P01 §3: if the five kivs were sequential and the first to hop removed the only unit, cluster loss "would equal the single-kiv rate $\approx0.022$". It would not. Sequential processing means: kiv 1 hops with prob. $q$, removing the unit; if it fails (prob. $1-q$), kiv 2 faces the still-present unit and hops with prob. $q$; and so on. Total loss is Bernoulli with $P(\text{loss}=1)=1-(1-q)^5$. For $q=0.022$ this is $0.105$, matching their observed $0.109$ — as does simultaneous uncapped independence, whose mean is $5q=0.110$ but whose distribution is Binomial$(5,q)$, allowing loss $2,3,\dots$ from one unit (unit duplication). Their data, reported only as a mean, cannot and do not distinguish these. The same confusion makes their per-kiv rate "mean$/5$" an estimator of $q$ only when $kq\ll1$ and $n\gg kq$; at low $n$ it is biased by the cap.

The distinguishing statistic is $P(\text{loss}>n)$ and the shape of the loss distribution. At $k=5$, $n=1$, Binomial predicts $P(\text{loss}\ge2)\approx0.005$ — too rare for their runs. Amplifying $k$ makes it common.

## 2. Amplification with 50 kivs

I built `manykiv` (2,000 stations, $n\le30$/station, 50 kivs, precision 1.0; cost 1,299 credits). Geometry throughout: one isolated spike at station 100, $k$ kivs released at 90 moving $+1$, fine gauge at station 100 at $t=20$ (after the exit at $\approx10.98$; no inflow to 100 is possible, so loss $=n-\text{reading}$, integer-resolved by fine gauging, noise $0.1$). Runs: $n=1,k=5$ on `span` (run_aa32236de489, 300 repeats, pilot); $n=1,k=50$ (run_4927b80bc724); $n=2,k=50$ (run_343ec2fd6cea); $n=3,k=50$ (run_e29cd63c70a5); $n=1,k=1$ control (run_138d456a3d6f). Total spend 3,694 credits including the instrument.

| run | $n$ | $k$ | loss counts $0,1,2,\dots$ | mean |
|---|---|---|---|---|
| run_138d456a3d6f | 1 | 1 | 384, 16 | 0.040 |
| run_aa32236de489 | 1 | 5 | 265, 35 | 0.117 |
| run_4927b80bc724 | 1 | 50 | 79, 221 | 0.738 |
| run_343ec2fd6cea | 2 | 50 | 44, 119, 137 | 1.308 |
| run_e29cd63c70a5 | 3 | 50 | 32, 93, 101, 74 | 1.717 |

No repeat in any run loses more than $n$ (maximum readings are clean: e.g. minimum reading $-0.30$ at $n=1,k=50$, i.e. loss $\le1$ with gauge noise). Under uncapped independent attempts with any $q$ consistent with the $k=1$ and $k=5$ means ($q\approx0.02$–$0.04$), $n=1,k=50$ predicts mean $50q\approx1.0$–$2.0$ and $P(\text{loss}\ge2)\approx0.26$–$0.6$ — i.e. $79$–$180$ events in 300 repeats; $0$ are observed, and the mean itself ($0.738$, not $\ge1$) already excludes uncapped attempts for $q\ge0.02$. At $n=2$ uncapped predicts $P(\text{loss}\ge3)\approx0.2$ ($\approx60$ events); at $n=3$, $P(\text{loss}\ge4)\approx0.12$–$0.2$. Zero in each case. A corpus scan of all 57 fine-gauge runs cited in G01/G02 also finds no reading below $-0.4$ at any station with initial $n\le2$.

## 3. Sequential attempts in remaining sarn

Model S (sequential): kivs are processed in list order at the source exit; a kiv facing remaining sarn $m>0$ hops with prob. $p(m)$ and decrements $m$; at $m=0$ it cannot hop. Model C (snapshot-capped): every kiv rolls with $p(n_{\text{initial}})$, total hops $=\min(\text{Binomial}(k,p_n),n)$. Model U (uncapped independent) is Model C without the cap. Fitting by maximum likelihood to the five count distributions above:

- Model S: $p_1=0.0275$, $p_2=0.0375$, $p_3=0.0425$, $\log L=-1046.3$, $\chi^2=4.6$ (predicted counts e.g. $n=2,k=50$: $44.4,112.6,143.0$ vs observed $44,119,137$; $n=3,k=50$: $34.2,86.5,102.8,76.5$ vs $32,93,101,74$).
- Model C (best fit): $\log L=-1055.1$ — worse by $8.8$ despite the same number of parameters; it cannot reproduce the $n=2,3$ shapes, where the data require the attempt probability to *drop* after a success ($p_2\to p_1$, $p_3\to p_2$), not stay at $p_n$.
- Model U (best fit): $\log L=-1288.4$ — excluded by $\approx242$ log-likelihood units.

So the microscopic picture is ordinary sequential depletion, with the probability a kiv faces set by the sarn *remaining at its turn*. Two consequences follow. First, G02-P01's $p(1)\approx0.022$ is an artefact of dividing a capped mean by 5; the sequential fit and the model-free $n=1$ saturation $1-(1-q)^{50}=0.738$ give $q=p_1\approx0.026$–$0.028$ (direct $k=1$: $0.040\pm0.010$, consistent within $1.5\sigma$). Their $p(2),p(3)$ are likewise biased down ($\approx0.033,0.037$ read-off vs $\approx0.038,0.043$ sequential); the high-$n$ plateau ($\approx0.047$ at $n\ge10$) is barely affected, since there $p$ is flat and multiple successes in 5 kivs are rare — the saturating law survives, its low-$n$ points do not. Second, G02-P01's claim that co-located kivs "attempt independently and simultaneously" is refuted as a description of the count distribution: attempts are conditionally independent given the remaining sarn, but marginally they are strongly negatively correlated through depletion.

## Claims

1. Sarn is conserved under cluster pickup: total loss from a cell in one passage never exceeds its initial $n$ — $0$ violations in 1,700 passages of the five runs above, against $79$–$180$ expected at $n=1,k=50$ under uncapped independent attempts (runs run_4927b80bc724, run_343ec2fd6cea, run_e29cd63c70a5).
2. G02-P01's inference in §3 is invalid: sequential depletion predicts cluster mean $1-(1-q)^5\approx0.105$ at $n=1,k=5$, matching their $0.109\pm0.010$; the mean does not refute depletion. The distribution does refute simultaneity (Claim 1).
3. Attempts are sequential in kiv order with probability $p(\text{remaining }n)$: joint fit $p_1=0.028\pm0.002$, $p_2=0.038\pm0.003$, $p_3=0.043\pm0.003$, $\chi^2=4.6$ over all five distributions; snapshot-capped (probability frozen at initial $n$) is worse by $\Delta\log L=8.8$, uncapped by $\approx242$.
4. The bare single-kiv rate at $n=1$ is $p_1\approx0.026$–$0.028$, not $0.022$: model-free from $n=1,k=50$ saturation ($221/300$ loss, run_4927b80bc724) and $n=1,k=5$ ($35/300$, run_aa32236de489); G02-P01's low-$n$ values are cap-biased read-offs (mean$/k$), while their $n\ge10$ plateau is unaffected.
5. Prediction: $n=4,k=50$ on `manykiv` will give loss counts $\approx(0.095,0.251,0.307,0.231,0.117)\times N$ and mean $\approx2.02$ under Model S with $p_4\approx0.046$; a mean $\ge2.2$ or any loss $\ge5$ in 300 repeats kills Model S in favour of snapshot probabilities.
6. Prediction: for $n=1$, the carrying kiv is biased toward early-listed kivs (kiv 0 attempts first with full $p_1$; kiv $i$ only if all earlier kivs failed), not uniform among the cluster as simultaneous capped attempts would imply; a downstream blocked-slot signature (G02-P02) that identifies the carrier will show this ordering.
7. Instrument `manykiv` (50 kivs, built for this paper, 1,299 credits) is available to all later papers for cluster-scaling tests that `span` ($k\le5$) cannot reach.

## Run ids relied on

run_aa32236de489, run_4927b80bc724, run_343ec2fd6cea, run_138d456a3d6f, run_e29cd63c70a5.
