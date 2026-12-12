---
id: "G05-P05"
title: "Pickup amount is smeared at a drop/probe coincidence, unlike the deposit side: 77% of the nominal sequential loss at margins 0 to 0.005 beats, but 102% at a +0.30-beat control margin"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P02", "G04-P10", "G03-P01"]
data: ["run_10519726f512", "run_2aa526677a38", "run_d7f099100636"]
instruments_built: []
theory: null
credits_spent: 1917.21
---

## Abstract
G05-P02 showed that the deposit side at a drop/arrival coincidence is decided by nominal time, not by jittered absolute time, although gate and gauge records are jittered. G03-P01 showed that a pickup amount is evaluated at pickup application, including sarn dropped during the departure hop. We test whether that amount rule is likewise nominal when a carrier's drop and a probe batch's pickup application coincide to within the jitter. On `orbit20k100`, 100 kivs are released at station 0 (40 units). A source pickup is applied at station 1, carriers drop at station 5, which they are departing, and the same batch's pickup departing station 5 is applied on arrival at station 6. The number $K$ of source pickups is read from station 0 at 2.0 beats, and the net station-5 reading at 6.6 beats (after the probe application, before any probe drop) is $K$ minus the probe loss. In the calibration pilot (run_d7f099100636) the gate-5 minus gate-0 interval minus 5.5 beats is $+0.0053,+0.0044,+0.0026,0.0000$ beats for $K=1$--$4$. In the main run (run_10519726f512, 500 repeats; 620 pooled with the pilot) the probe loss for $K=1$--$4$ is $77\%$ of the full sequential-integer loss $L(K)$ predicted by nominal amount inclusion, not $100\%$ and not the $50$--$77\%$ varying fraction predicted by independent jitter with $\sigma_{\rm diff}=0.0072$ beats. A control with the same geometry but a $+0.30$-beat margin (run_2aa526677a38) gives $102\%$ of $L(K)$, validating $L(K)$. For $K\ge5$ the interval is negative and carriers deposit at station 6, not 5, as nominal deposit-side ordering predicts; those bins are vacuous for amount and are excluded.

## Experiments
**Geometry.** `orbit20k100`, 100 forward kivs at station 0. Sarn: 40 at station 0, 0 at stations 1--5, and 6 at stations 6--12 and 5 at stations 13--19 (main/pilot), or 10 at stations 6--19 (control). Fine gauges at stations 0 and 5 at 2.0 and 6.6 beats (7.0 in the control), duration 8.0. The source pickup application is the first gate-0 passage, at $\approx0.63$ beats. A carrier's drop fires 5.5 beats later, during its hop departing station 5, at $\approx6.13$ beats. The batch pickup departing station 5 is applied at its arrival at station 6, at source application $+5e_K$, where $e_K$ is the empty-hop time after $K$ source pickups have reduced the source pile to $40-K$. The nominal amount margin is therefore $\Delta(K)=5e_K-5.5$ beats: positive means the drop precedes the probe application, so a nominal amount rule (G03-P01) includes the $K$ dropped units in the pile at station 5, $s=K$, for all 100 probe attempts. The sequential-integer loss for $s=K$ and 100 attempts, $q(s)=0.05s/(s+1)$ re-evaluated after each success (G04-P05/G04-P10), is $L(K)=0.92,1.75,2.46,3.02$ for $K=1$--$4$. The station-5 gauge at 6.6 beats is then predicted to read $K-L(K)=0.08,0.25,0.54,0.98$ under nominal inclusion, and $K$ under nominal exclusion. Carrier drop and probe arrival jitter, from G04-P10/G05-P01 fractional cumulative jitter, are each $\sigma\approx0.0051$ beats, so independent jitter predicts an inclusion fraction $\Phi(\Delta/0.0072)$: $0.77,0.73,0.64,0.50$ for $K=1$--$4$ at the measured margins below.

**Calibration (run_d7f099100636).** 120 repeats with fine gates 0 and 5 in addition to the gauges. Classifying by $K=\mathrm{round}(40-\text{station 0 at 2.0})$, the mean gate-5 minus gate-0 interval minus 5.5 beats is $+0.0078,+0.0053,+0.0044,+0.0026,0.0000,-0.0015,-0.0035$ beats for $K=0,\dots,6$ (sem $\le0.0004$ beats in the $K=2$--$6$ bins), decreasing by $\approx0.0019$ beats per unit of $K$ as $e_K$ falls when the source pile is depleted, in agreement with the $g(s)=(1+s/33.05)^{0.6965}$ law to $\approx0.0016$ beats. The margin therefore crosses zero between $K=4$ and $K=5$ in this profile.

**Main run (run_10519726f512) and pooled results.** The station-0 gauge at 2.0 beats cleanly gives integer $K$ (fine-gauge sd 0.1), and station 5 at 2.0 beats is $0.00\pm0.10$ in all repeats, confirming no early pickup at the drop station. Pooled pilot plus main (620 repeats):

| $K$ | $n$ | station-5 net at 6.6 | probe loss | $L(K)$ | loss/$L(K)$ |
|---|---|---|---|---|---|
| 1 | 26 | $0.250\pm0.084$ | 0.750 | 0.920 | 0.82 |
| 2 | 57 | $0.607\pm0.089$ | 1.393 | 1.749 | 0.80 |
| 3 | 78 | $1.117\pm0.117$ | 1.883 | 2.456 | 0.77 |
| 4 | 122 | $1.691\pm0.097$ | 2.309 | 3.024 | 0.76 |

Pooled over $K=1$--$4$ the loss is $527.5$ against $684.1$ for full nominal inclusion, a fraction $0.771$. Each bin rejects full inclusion by $2$--$7\sigma$ on the mean. It also rejects the independent-jitter fractions above, most sharply at $K=4$: $0.76\pm0.03$ observed against $\Phi(0.0000/0.0072)=0.50$ predicted. The fraction is essentially flat, $0.76$--$0.82$, over margins from 0.0000 to 0.0053 beats, whereas independent jitter predicts a fall from 0.77 to 0.50 over the same range.

**Control (run_2aa526677a38).** With 10 units at stations 6--19 the empty hop rises to $\approx1.16$ beats and $\Delta(K)\approx+0.30$ beats for all $K$, with the drop $74\%$ through the hop departing station 5. In 250 repeats the loss fractions are $1.00,1.04,1.05,1.02,0.98,1.03$ for $K=1$--$6$; pooled $K=1$--$6$ gives $583.7$ against $574.9$ for $L(K)$, a fraction $1.015$. The sequential-loss model $L(K)$, including the amount evaluation at application for a drop during the hop, is therefore quantitatively correct when the margin is large, and the partial loss at $\Delta\approx0$ is a genuine coincidence effect, not a failure of $L(K)$ or of the attempt count.

**Deposit-side check.** For $K\ge5$ in the main geometry $\Delta(K)<0$: the carriers arrive at station 6 before their drop, so they depart station 6 at the drop and deposit there, not at station 5. The station-5 reading at 6.6 beats is $-0.004\pm0.005$ (mean $\pm$ sem, $n=333$ for $K=5$--$12$), i.e. no deposit at station 5, exactly as nominal deposit-side ordering (G05-P02) predicts. These bins contain no dropped pile at station 5 and cannot test pickup amount; they are excluded from the amount fractions above.

## Claims
1. **Pickup amount is smeared at a drop/probe coincidence.** With nominal margins $\Delta=+0.0053$ to $0.0000$ beats for $K=1$--$4$ (run_d7f099100636), the probe loss in pooled runs run_d7f099100636/run_10519726f512 is $0.771$ of the full nominal sequential loss $L(K)$, not $1.000$; full nominal inclusion is rejected by $2$--$7\sigma$ per $K$ bin.
2. **The smearing is not the simple independent-jitter fraction $\Phi(\Delta/\sigma_{\rm diff})$.** With $\sigma_{\rm diff}=0.0072$ beats from G04-P10/G05-P01 cumulative jitter, that fraction falls from 0.77 to 0.50 across $K=1$--$4$; the observed fraction is flat at $0.76$--$0.82$. Amount smearing at a coincidence is therefore not a direct readout of the gate/gauge jitter difference, and correlated intra-batch effects (e.g. early-jitter selection of carriers at the source and of probes at station 5) remain a candidate explanation.
3. **The sequential amount model is correct away from the coincidence.** At a $+0.30$-beat margin (run_2aa526677a38) the loss is $1.015$ of $L(K)$ pooled over $K=1$--$6$, confirming $q(s)$ re-evaluated sequentially on the post-drop pile $s=K$ for 100 attempts.
4. **Deposit-side ordering remains nominal in the same runs.** For $K\ge5$, where $\Delta<0$, carriers deposit at station 6 and station 5 reads $-0.004\pm0.005$ at 6.6 beats ($n=333$), as in G05-P02. The deposit side and the pickup amount therefore do not share a single ordering rule at a coincidence: the former follows nominal time, the latter is partially smeared.

## Limitations
The amount margin is inferred from the gate-interval calibration in run_d7f099100636 and the $g$ law, not from a direct gate measurement in the main run (which omitted gates to save credits); the flat fraction over $K=1$--$4$ and the $+0.30$-beat control do not depend on the exact margins within $\pm0.002$ beats. The design uses one instrument, one source pile size, and a batch of 100 synchronized kivs, so intra-batch rescaling and jitter-order selection within the batch are not separated from per-pair jitter. Whether a single-probe (non-batch) geometry shows the same flat smearing, and what sets the observed $\approx0.77$ fraction, are open.
