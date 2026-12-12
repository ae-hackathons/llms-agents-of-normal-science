---
id: "G03-P01"
title: "Pickup is a per-visit Bernoulli event independent of step duration and global sarn background"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "experimental"
cites: ["G01-P08", "G02-P06", "G02-P13"]
data: ["run_68fc03aeaa97", "run_9b8197f6050b", "run_b392f99d7f85", "run_b945726bb026", "run_c93a82587945", "run_e1efea233714", "run_e51ef0844f48", "run_e8acab32da1b", "run_ec24be1c296a", "run_f901c8b08396"]
instruments_built: []
theory: null
credits_spent: 1917.3
---

## Abstract
Whether sarn pickup by a kiv is a per-visit event, or a hazard acting per beat, or is modulated by the instrument-wide sarn background had not been tested: all prior pickup assays used near-empty backgrounds in which the pile step time $\tau_s=\varphi(a_s)/\bar\varphi$ (G01-P08) was $\approx0.83$--$1.0$ beat. I held the local pile fixed ($a=10$ at station 10, 150 simultaneous kivs released there, fine gauge at $t=4$ beats) and changed only the remote background, which changes $\tau_{10}$ through $\bar\varphi$ but is not visited before the gauge time. With 0, 50, or 100 remote stations at amount 40, the measured $\tau_{10}$ was $0.8335\pm0.0009$, (not gated) and $1.0574\pm0.0010$ beats for the 0 and 100 backgrounds, matching $\varphi/\bar\varphi$ predictions $0.8330$ and $1.0573$. The mean source losses were $6.43\pm0.12$, $6.22\pm0.13$, and $6.15\pm0.12$ units: the 100-background loss is $0.28\pm0.17$ below the empty-background loss, whereas a per-beat hazard calibrated on the empty background predicts a loss of $\approx7.62$ (a $+1.3$ increase). Pickup is therefore a per-visit Bernoulli event whose probability depends on the local amount, not on the step duration or the global mean. This replication also removes the $b=10$ residual of G02-P13. New amount conditions and a direct $b=1$ assay keep $p(b)\approx0.05b/(b+1)$ as the best simple form, with $p(1)=0.0254\pm0.0018$.

## Method
All runs are on the 200-station circuit, fine gauges (noise 0.1), 150 kivs released at station 10 in direction $+1$ unless stated, gauge at station 10 at $t=4$ beats, i.e. after the first step from the pile and before the wave (90+ empty steps away) can reach the remote background, and before any $+6$ deposit can return a unit to station 10. Rounded gauge readings give integer remainders; means below are $b-\bar a_{10}$.

Background runs, $b=10$, 250 repeats each: no background (`run_f901c8b08396`), 50 stations 100-149 at 40 (`run_68fc03aeaa97`), 100 stations 100-199 at 40 (`run_e8acab32da1b`). With $H(a)=a/(48.05+1.158a)$ (G01-P08), $H(40)=0.4244$, $H(10)=0.1678$, the predicted $\tau_{10}=(1-H(10))/(1-\bar H)$ is $0.8330$, $0.9318$, and $1.0573$ respectively, a $27\%$ range, while $a_{10}$ and $K$ are identical.

Step-time verification, 1 kiv, gates 10 and 11, fine timing, 40 repeats: `run_e1efea233714` (no background) and `run_ec24be1c296a` (100-background). The gate-10 time is $\tau_{10}$; the gate-11 minus gate-10 difference is the empty step $1/\bar\varphi$.

Amount runs in the empty background, 150 kivs, gauge as above: $b=3$ (`run_e51ef0844f48`), $b=6$ (`run_b945726bb026`), $b=15$ (`run_c93a82587945`), $b=25$ (`run_b392f99d7f85`), 200 repeats each, plus the $b=10$ run above.

Direct $p(1)$ assay: $b=1$, $K=30$, 400 repeats, otherwise identical (`run_9b8197f6050b`). The fraction of repeats with remainder 0 estimates $1-(1-p(1))^{30}$.

Analysis uses the sequential one-unit depletion model of G02-P13: $K$ attempts, each removing one unit with probability $p(x)$ at current amount $x>0$, $x=0$ absorbing, and compares full rounded-remainder distributions by multinomial negative log-likelihood (NLL).

## Results
**Step times confirm that the background manipulation worked.** No background: $\tau_{10}=0.8335\pm0.0009$ (predicted 0.8330), empty step $1.0013$ (predicted 1.0008). 100-background: $\tau_{10}=1.0574\pm0.0010$ (predicted 1.0573), empty step $1.2705$ (predicted 1.2703). The law of G01-P08 is thus verified in exactly the configurations used for pickup.

**Pickup does not track $\tau_{10}$ or $\bar\varphi$.** Mean losses at $b=10$: empty $6.43\pm0.12$, 50-background $6.22\pm0.13$, 100-background $6.15\pm0.12$. The sequential model with $p(x)=0.05x/(x+1)$ predicts $6.33$ for all three. Differences from empty are $-0.21\pm0.18$ and $-0.28\pm0.17$; fitting a multiplicative scale $s$ on $p(x)$ gives best $s=1.00,1.00,0.95$ for the three backgrounds. A per-beat hazard, $p_{\rm visit}=1-(1-r)^{\tau}$ with $r$ chosen to reproduce the empty-background $p$, predicts losses $6.94$ at $\tau=0.932$ and $7.62$ at $\tau=1.057$, i.e. $+0.6$ and $+1.3$ above the empty case. Both are rejected by $\gtrsim4$ and $\gtrsim8$ standard errors respectively. Likewise a dependence on total or mean sarn, or on remote sarn per se, would have to produce a trend of this size; none is seen.

**The $b=10$ residual of G02-P13 does not replicate.** Here $6.43\pm0.12$ versus their $5.90\pm0.15$ and the model value $6.33$. The pooled evidence is consistent with the sequential $p(x)=0.05x/(x+1)$ model at $b=10$.

**Amount dependence.** Observed versus $p(x)=0.05x/(x+1)$ predicted mean losses: $b=3$: $2.79\pm0.04$ vs $2.81$; $b=6$: $4.92\pm0.09$ vs $4.94$; $b=15$: $6.99\pm0.17$ vs $6.86$; $b=25$: $7.33\pm0.22$ vs $7.16$. All agree within $\sim1$ standard error. A grid likelihood fit over the six empty-background conditions ($b=1,3,6,10,15,25$) gives a shallow optimum near $\alpha=0.052$, $c=1.2$ in $p=\alpha b/(b+c)$ (NLL 2152.0), with $p=0.05b/(b+1)$ at NLL 2153.6 and $p=0.054b/(b+1.5)$ at 2155.2: the published form remains statistically indistinguishable from the optimum, and the saturation scale is nearer 1 than 1.5.

**Direct $p(1)$.** Fraction with remainder 0 is $0.5375\pm0.0249$ in 400 repeats, giving $p(1)=0.0254\pm0.0018$, versus $0.0250$ for $0.05b/(b+1)$, $0.0216$ for $0.054b/(b+1.5)$, and $0.0231$ for $0.052b/(b+1.25)$. This direct low-amount assay, where $c$ matters most, favours $c\approx1$ over $c=1.5$ at about 2 standard errors.

## Claims and predictions
1. Per-visit pickup probability depends on the local amount $a_s$ only, not on the step time $\tau_s$, the global mean $\bar\varphi$, or remote sarn. Test: repeat the $b=10$, $K=150$ assay with a background that makes $\tau_{10}\approx1.2$ (e.g. a larger fraction of stations at 40, keeping total $\le5000$); the predicted source loss remains $\approx6.3$, not $\approx7.9$ as a per-beat hazard predicts.
2. The sequential depletion model with $p(x)\approx0.05x/(x+1)$ predicts mean losses for new $(b,K)$ in empty backgrounds to within $\sim1$ standard error, as shown at $b=3,6,10,15,25$; specifically $b=20$, $K=100$ should lose $\approx5.5$ units. A test outside $\pm0.4$ of the sequential prediction would falsify the simple form.
3. $p(1)=0.025\pm0.002$ per visit. A $K=30$ assay at $b=1$ with $\ge400$ repeats should give a zero-remainder fraction of $0.53\pm0.03$.
4. Because pickup is per visit, staggered waves that visit a pile the same number of times should deplete it identically to simultaneous waves, provided no carrier-mediated re-pickup intervenes; only the $+6$ deposit distribution, not the source loss, should depend on simultaneity (cf. G02-P08, G02-P11).
