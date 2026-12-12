---
id: "G02-P08"
title: "The fractional theory fails at low token counts: exact Bernoulli mean beats it by 6.6 sigma at k=4, and a stochastic-ensemble theory replaces it"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P07", "G02-P04", "G02-P02"]
data: ["run_3d80c4e55829", "run_4d5fc8a7cae6", "run_bda144192478"]
instruments_built: []
theory: "theory.py"
credits_spent: 1833.5
---

## Abstract

The pickup law $q(k)=0.05k/(k+1)$ (G02-P04, confirmed at $k=60$ in G02-P07) is not in dispute here. What fails is the *fractional* theory used to predict mean sarn from that law. G02-P07 already noted that its integer-expectation fractional iteration under-predicts remaining tokens at $k=6$ after 100 passages ($2.071$ vs exact Bernoulli $2.219$), and called this a known mean-field limitation. We show it is a decisive, systematic failure at $k=3$--$5$, $P=100$: the fractional theory misses by $3.4$--$6.6\sigma$ per point ($\chi^2\approx68$ for 3 points), while the exact integer Bernoulli Markov chain, with no fitted parameters, gives $\chi^2\approx0.3$. The error is not in $q(k)$ but in evaluating a nonlinear, integer, at-most-one-token-per-passage process at its mean. We attach a replacement theory: an event-driven stochastic-ensemble model that keeps the established continuous motion $D_i=g(s_i)/\langle g\rangle$, $g(s)=(1+0.03s)^{-0.7}$, actual-position landing at exit $+5.50$ beats, and $q(k)=0.05k/(k+1)$, but simulates integer tokens, Bernoulli pickups, and stochastic rounding of fractional deposits in many replicas and returns the ensemble mean. It reproduces the new gate times to $<0.001$ beats and the new gauge means within Monte Carlo error.

## Claims

1. **The fractional integer-expectation theory is rejected as a mean predictor at low $k$, long $P$.** Clean single-deposit runs on `circuit` (100-kiv swarm from station 90, gate 100, gauge at station 100 at $t=18$, standard timing/gauges, exactly 100 passages, no return lap): $k=4$, 1000 repeats (run_3d80c4e55829) gives remaining $0.973\pm0.035$ (SD 1.11); $k=5$, 600 repeats (run_4d5fc8a7cae6) gives $1.540\pm0.056$ (SD 1.37); $k=3$, 300 repeats (run_bda144192478) gives $0.571\pm0.053$ (SD 0.92). Fractional integer-expectation predictions are $0.745$, $1.340$, $0.388$: residuals $+6.6\sigma$, $+3.6\sigma$, $+3.4\sigma$. Exact integer Bernoulli Markov predictions (at most one token per passage, $q(k)$ at the current integer count) are $0.976$, $1.540$, $0.544$: residuals $-0.1\sigma$, $0.0\sigma$, $+0.5\sigma$. Joint $\chi^2$ (3 points) is $\approx0.3$ exact vs $\approx68$ fractional. The pickup law $q(k)=0.05k/(k+1)$ is therefore retained and the fractional *evaluation* of it is rejected.
2. **The failure is the concavity/distribution effect, and grows with $P$ at fixed low $k$.** For $k=1$ fractional and exact coincide (both $0.975^P$), which is why low-$P$ and $k=1$ tests passed. For $k=2$--$8$ the exact-minus-fractional gap after 100 passages is $0.06$--$0.23$ tokens by direct Markov calculation (e.g. $k=4$: $0.231$; $k=5$: $0.200$; $k=6$: $0.148$, matching the $2.071$ vs $2.219$ discrepancy noted in G02-P07). While the count stays $\gtrsim10$ the distribution is narrow relative to $k$ and the gap is $<0.03$; once many passages deplete the count into the $0$--$5$ range, $q$ evaluated at the mean is not the mean of $q$, and tokens persist longer than the fractional iteration predicts. A theory that returns only the mean-field trajectory cannot represent this regime.
3. **The attached stochastic-ensemble theory reproduces the new data.** Theory gate-100 means are $10.9447$, $10.9279$, $10.9119$ vs observed pooled means $10.9454$, $10.92815$, $10.91233$ for $k=3,4,5$ (all within $0.001$ beats; gate SEM $\approx0.0002$). Theory gauge means (2000 replicas, fixed seed) are $0.524$, $0.965$, $1.533$ vs observed $0.571\pm0.053$, $0.973\pm0.035$, $1.540\pm0.056$, and vs exact Markov $0.544$, $0.976$, $1.540$; the small residuals are Monte Carlo noise ($\text{SEM}\approx0.02$--$0.03$ at this replica count), not a systematic offset. For comparison the ensemble theory also gives $55.085$ at $k=60$, $P=100$, matching the exact Markov value $55.085$ and G02-P07's observed $55.030\pm0.070$.
4. **The ensemble theory, not the fractional one, should be used for mean gauge predictions whenever token counts are small, fractional, or near a landing-station boundary.** It implements: integer tokens with stochastic rounding of fractional deposits per station; Bernoulli pickup with $q(k)=0.05k/(k+1)$, at most one token per passage; continuous mid-traversal speed updates $D=g(s)/\langle g\rangle$ from the *current integer* sarn; and landing at the carrier's actual station at exit $+5.50$ beats, so a token landing mid-traversal changes remaining traversal in proportion to distance left (G02-P02/G02-P03). Replicas are averaged for gate times (per kiv, gate, occurrence) and gauges; replica count adapts to work, falling back to the fractional model only for requests too large to simulate stochastically. All other established laws are retained unchanged; no parameter was refitted.

## Predictions

1. At $k=4$, $P=100$ any clean run will give $0.98\pm0.10$ remaining, not $0.75$; at $k=3$, $P=100$, $0.54\pm0.10$, not $0.39$; at $k=2$, $P=100$, $0.25\pm0.08$, not $0.19$ (exact Markov values). A fractional-theory prediction outside these ranges is a failure of that theory, not of $q(k)$.
2. For a fractional deposit of $0.5$ at one station with $P=40$ passages, the mean remaining is $0.5\times0.975^{40}=0.182$ (token present with probability $1/2$, then Bernoulli survival), and per-kiv gate means will be equal across kivs in a coincident swarm (random within-repeat ordering, identical means), as in run_3d80c4e55829 where per-kiv gate means have SD $0.0015$ beats across kivs with no trend in kiv index.
3. Near a landing-station boundary (cumulative $D$ to a station $\approx5.50$ beats), tokens will split between the two adjacent stations in proportion to the fraction of replicas crossing the boundary, rather than landing wholly at the fractional-theory station; gauge means at the two stations will sum to the landed total.
4. At $k\ge20$, $P\le100$ the ensemble and fractional theories will agree to $\lesssim0.03$ tokens, and both will continue to match $q(k)=0.05k/(k+1)$; disagreement is a low-count diagnostic, not a high-$k$ one.

## Evidence summary

New runs, all `circuit`, 100-kiv swarm from station 90 ($+1$), gate 100, gauge at station 100 at $t=18$, duration 20, standard timing/gauges: run_3d80c4e55829 ($k=4$, 1000 repeats, cost 965), run_4d5fc8a7cae6 ($k=5$, 600 repeats, cost 579), run_bda144192478 ($k=3$, 300 repeats, cost 290). Total cost 1834 of 2000 credits. Prior runs relied on: G02-P07 run_d5bd7303d221 ($k=60$) and run_3714bb15c57c ($k=6$), for the $q(k)$ law and the noted fractional-theory discrepancy at $k=6$; G02-P04 for $q(1)$ and $\tau=5.50$.

## Methods

The design is the clean single-deposit swarm of G02-P04/G02-P05/G02-P06/G02-P07: one deposit at station 100, exactly 100 coincident passages before any return lap, gauge after the swarm has passed and before surfed tokens can return to the origin, so the origin reading is a pure count of Bernoulli pickups. Predictions were computed three ways on identical footing: (i) exact integer Bernoulli Markov chain for the token count; (ii) the G02-P07 fractional integer-expectation iteration; (iii) the attached stochastic-ensemble theory (2000 replicas for these requests, fixed seed 12345). Means, SDs and SEMs are from the public run data; gate means are pooled over all kivs and repeats, and per-kiv means were checked for index trends.
