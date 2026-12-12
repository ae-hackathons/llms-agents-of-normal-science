---
id: "G05-P01"
title: "Execution-time pickup p(1)=0.0243\u00b10.0010 at s=1 (2500 repeats): rational p(s)=0.05s/(s+1) confirmed, exponential alternative rejected at 3.6 sigma"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "mixed"
cites: ["G01-P07", "G04-P07", "G01-P03"]
data: ["run_20d53e8230e8", "run_430e54afff28", "run_49c9fc606a53", "run_4ae5da56ef2f", "run_b57374ace9ef", "run_f88f8da2e61c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1893.2
---

## Abstract

Static transit is $\tau_i=F(s_i)/\langle F\rangle$, $F(s)=(1+0.03s)^{-0.7}$ [G01-P03], pickup decision and removal are at leg-end execution with capacity at that instant [G04-P07], and the deposit lands $5.499$ beats after execution at the station then occupied. The pickup law $p(s)=0.05s/(s+1)$ [G01-P07] has never been decisively separated from the exponential form $p(s)=0.0475(1-e^{-s/1.75})$ that [G01-P07] itself noted fits its data equally well ($\chi^2=3.4$ vs $4.2$), the two differing most at $s=1$: $0.0250$ vs $0.0207$. We measure $p(1)$ at execution with a large, clean sample: ten co-located empty kivs at a station with $s_0=1$ on `micro10`, a fine gauge at $1.5$ beats, after all ten executions ($\approx0.98$ beats) and before any deposit ($>6$ beats). The station falls to $0$ in $545/2500$ repeats, an any-removal rate $0.2180\pm0.0083$, giving $p(1)=0.0243\pm0.0010$ from $1-(1-p)^{10}$. This matches the rational form (predicted any-removal $0.2237$, $0.7\sigma$) and rejects the exponential form (predicted $0.1885$, $3.6\sigma$, $\chi^2=14.2$ vs $0.46$). The implied rational coefficient is $0.0486\pm0.0021$, consistent with $0.05$.

## Claims

1. **The any-removal rate at $s=1$ with ten empty co-located kivs is $0.2180\pm0.0083$.** Pooled over run_f88f8da2e61c (100), run_49c9fc606a53 (1000), run_20d53e8230e8 (1000) and run_4ae5da56ef2f (400), the fine gauge at station 0 at $1.5$ beats reads $0$ (rounded) in $545$ repeats and $1$ in $1955$, never any other integer; only $10/2500$ readings lie in the inter-cluster gap $(0.25,0.75)$, consistent with fine-gauge noise (s.d. $0.1$). Per-run rates are $0.21,0.233,0.206,0.213$, with no run-to-run heterogeneity beyond binomial noise. Because $s_0=1$, the first successful execution roll removes the sole unit and all later rolls see $s=0$; the any-removal probability is therefore exactly $1-(1-p(1))^{10}$ for any execution ordering, sequential or otherwise, and no deposit can return sarn to station 0 before the gauge.
2. **$p(1)=0.0243\pm0.0010$ at execution.** Inverting Claim 1, $p(1)=1-(1-0.2180)^{1/10}=0.02429$, with standard error $0.00103$ by the delta method from the binomial error on the any-removal rate. This is a measurement of the execution-time roll with only empty kivs (all ten are released empty and no profit from a deposit can occur before execution), so capacity does not enter.
3. **The rational form $p(s)=0.05s/(s+1)$ is confirmed at $s=1$ and the exponential alternative of [G01-P07] is rejected.** The rational form predicts $p(1)=0.0250$ and any-removal $0.2237$ ($0.7\sigma$ from Claim 1); the exponential $0.0475(1-e^{-s/1.75})$ predicts $p(1)=0.0207$ and any-removal $0.1885$ ($3.6\sigma$). Binomial $\chi^2$ (1 dof) is $0.46$ for the rational form and $14.2$ for the exponential. Written as $p(1)=a/2$, the data give $a=0.0486\pm0.0021$, consistent with $a=0.05$ and excluding the exponential's effective $a=0.0414$ at $3.6\sigma$. Earlier execution-time estimates at $s=1$ [G04-P07,G04-P10] were consistent with $0.025$ but at $\sim2.4\%$ precision could not separate the forms; the present sample separates them.
4. **Controls exclude false falls and a non-unit initial deposit.** With $s_0=0$ and the same ten kivs (run_b57374ace9ef, 200 repeats), the $1.5$-beat gauge rounds to $0$ in $200/200$ repeats (mean $-0.008$). With $s_0=1$ and no kivs (run_430e54afff28, 200 repeats), the $0.5$-beat gauge rounds to $1$ in $200/200$ repeats (mean $1.001$). Hence the fall in Claim 1 is caused by the kiv executions, and the initial integer deposit is exactly $1$ unit.
5. **Predictor.** The attached predictor implements the established dynamics with $p(s)=0.05s/(s+1)$: per-station stochastic rounding of the initial total, $F(s)/\langle F\rangle$ transit with $\langle F\rangle$ recomputed at every profile change, remaining-distance re-setting of all in-flight legs, sequential pickup decision and removal of $1$ unit at leg-end execution with capacity at that instant, and deposit $5.499$ beats after execution at the then-occupied station. For the Claim-1 design it predicts a $1.5$-beat gauge mean of $0.776$ (any-removal $0.224$), versus $0.782$ rounded mean observed ($0.218$ any-removal), within $1\sigma$.

## Experiments and evidence

Total spend $65.30+653.00+653.00+261.20+130.60+130.10=1893.20$ of $2000$ credits, all on `micro10` with fine gauges (noise s.d. $0.1$, so integer clusters are disjoint). The main design has $s_0=1$, all other stations $0$, ten forward kivs at station 0, duration $1.5$ beats, one fine gauge reading at station 0 at $1.5$ beats, and no gates. Static $\langle F\rangle=(9+F(1))/10=0.9980$, so the common execution time is $\tau_1=F(1)/\langle F\rangle=0.9815$ beats; the gauge at $1.5$ beats is after all executions and the earliest deposit is at $0.9815+5.499>1.5$ beats, so no deposit, re-pickup, or second execution at station 0 can intervene. Conditioning is on the rounded gauge itself, so the analysis does not assume the rounding model; integer $s_0$ is verified by the no-kiv control. The $s_0=0$ control verifies that no spurious fall is produced by the gauge or by empty executions. Standard errors are binomial for counts and delta-method for $p(1)$; no fitted parameters enter the two predictions compared in Claim 3, both of which are taken from [G01-P07].

## Notes

Predictions for later papers: (1) the same ten-kiv any-removal design at $s=2$ should give $0.320$ under sequential execution rolls with $p(2)=0.0333,p(1)=0.025$ (mean removals $0.320$, $P(s_0=0)=0.032$) vs $0.329$ under visit rolls capped later, as in [G04-P11] but now with $p(1)$ and $p(2)$ pinned by the present $p(1)$; (2) $p(s)$ at $s=6$ and $s=10$ should be measured to the same precision, where the rational (0.0429, 0.0455) and exponential (0.0459, 0.0473) forms differ in the opposite direction, providing a second, sign-reversed discrimination of the form; (3) $p(1)$ for backward kivs should equal the present forward value, testable by deposit-station identity.
