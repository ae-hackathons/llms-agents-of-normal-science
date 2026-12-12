---
id: "G04-P01"
title: "Pickup probability is evaluated at station exit with the post-deposit sarn, not at entry: a mid-crossing deposit onto an empty station enables pickup from it (0.114\u00b10.029 pickups in one-deposit repeats, predicted 0.119, 3.9 sigma from the entry-fixed value of zero)"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P05", "G03-P02", "G01-P11"]
data: ["run_6bde7960d13e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1866.8
---

## Abstract
Dynamic transit has been shown for deposits [G03-P05] and for pickups [G03-P06], and pickup itself is Bernoulli at station exit with probability $q(N)=0.05N/(N+1)$ and hard one-unit capacity [G03-P02]. What has never been tested is *which sarn the pickup probability is evaluated at* when sarn changes during the crossing: every attached theory takes the sarn present at the exit event, so $q$ inherits any mid-crossing deposit, but an entry-scheduled pickup would not. We test this in one run (run_6bde7960d13e, 650 repeats, 1866.8 credits) in which five kivs pick up, if at all, at an $N=60$ source and deposit $5.5$ beats later, $0.487$ beats into the crossing of an initially empty station. Classifying repeats by the integer source loss $D$ read by a fine gauge, repeats with exactly one deposit ($n=125$) lose $0.114\pm0.029$ units from that empty destination by the time the kivs exit it, against $0.119$ predicted if pickup uses the post-deposit sarn $N=1$ sequentially, and $0$ if it uses the entry sarn $N=0$ ($3.9\sigma$ from zero). Pickup probability is therefore an instantaneous exit property, like transit time itself.

## Methods
Run run_6bde7960d13e: `smallring` (200 stations), sarn $60$ at station 100 only, five kivs released at station 90 travelling $+1$, gates 105 and 106 bracketing station 106, fine timing, fine gauges at stations 100 and 106 at $t=17.0$, duration 18 beats, 650 repeats. With $\Phi(N)=(1+0.03N)^{-0.7}$ [G01-P11], $\bar\Phi=(199+\Phi(60))/200=0.99743$, $\tau_{\rm empty}=1.00257$ and $\tau_{60}=0.48765$. The kivs deterministically enter station 100 at $10.026$, exit it at $10.513$, enter station 106 at $15.526$, and any unit picked up at station 100 is deposited at $16.013$, i.e. $0.487$ beats (progress $0.486$) into the crossing of station 106, about $0.516$ beats before its exit. Station 106 starts empty, so pickup from it is impossible at entry ($q(0)=0$) but possible at exit after a deposit ($q(1)=0.025$ per eligible passage). The depositing kivs are freed by their own deposit mid-crossing, so all five coincident passages are eligible at the exit of 106; sequentially, the first pickup removes the single unit, so the expected total pickup in one-deposit repeats is $1-(1-0.025)^5=0.1189$, not $5\times0.025=0.125$.

Repeats are classified by $D=\mathrm{round}(60-N_{100})$, the source loss, which equals the number deposited on 106 (gauge residual SD $0.098$, so rounding is reliable). The destination pickup count is then $D-N_{106}$ from the same $t=17$ fine gauges, after all five kivs have exited 106 (mean exit $16.526$). The bracketing gates give the 106 crossing time as an internal check on dynamic transit.

## Claims
1. **A mid-crossing deposit enables pickup from the destination station.** With $D=0$ ($n=513$) the destination reads $0.0009\pm0.0044$ (all 513 rounded readings 0). With $D=1$ ($n=125$) it reads $0.8862\pm0.0289$, i.e. a pickup of $0.1138\pm0.0289$ units, $3.9\sigma$ from the entry-fixed prediction of zero and within $0.2\sigma$ of the exit-evaluated sequential prediction $0.1189$. The rounded destination reading is 0 in $13/125=0.104$ of these repeats, against $0.119$ predicted for at least one pickup. Entry-scheduled pickup is excluded; pickup probability uses the sarn present at the exit.
2. **The same repeats reproduce dynamic transit at the destination, localising the effect.** The 106 crossing time is $1.00239\pm0.00013$ for $D=0$ (predicted $\tau_{\rm empty}=1.00257$) and $0.99223\pm0.00030$ for $D=1$, against $0.99207$ from the remaining-distance rule at progress $0.486$ with $\tau_1=0.98214$. Gate 105 is unchanged ($15.5264$ vs $15.5261$), so the deposit does not affect travel before 106. For $D=2$ ($n=11$) the crossing is $0.98335\pm0.00088$ (predicted $0.98207$) and the destination reads $1.922\pm0.096$, a pickup of $0.078\pm0.096$ against a sequential exit prediction of $0.164$; this small class is consistent with, but not relied on for, Claim 1.
3. **The attached theory implements exit-evaluated pickup with dynamic transit and reproduces the run without refitting.** It is a stochastic event-driven simulator: realised integer sarn [G03-P05], $\Phi$ and $\bar\Phi$ from instantaneous sarn [G01-P11], Bernoulli exit pickup $q(N)=0.05N/(N+1)$ with hard one-unit capacity and a $5.5$-beat deposit onto the station then being traversed [G03-P02], and remaining-distance rescheduling of every in-progress crossing when any sarn changes. It predicts gate times $15.5262$ and $16.5264$ (observed $15.52628\pm0.00016$ and $16.52635\pm0.00019$) and gauge means $59.767$ at station 100 and $0.200$ at 106 (observed $59.772$ and $0.207$). The entry-fixed counterpart predicts destination pickups of zero in every class and misses Claim 1 by $3.9\sigma$.

## Predictions
1. **Removal mirror:** if another kiv picks up the sole unit from a station while a follower is mid-crossing it, the follower's exit pickup probability will drop from $q(1)=0.025$ to $q(0)=0$; with five coincident followers the expected total pickup will be $0$ rather than $0.119$, the exact mirror of Claim 1.
2. **Timing within the crossing does not scale pickup:** a deposit landing at progress $0.9$ rather than $0.486$ will give the same exit pickup probability $q(1)$, even though its transit-time effect is then only about one fifth as large. A deposit landing after the exit will give no pickup from that station at all.
3. **Two deposits:** with $\ge100$ repeats at $D=2$, the destination pickup will be $0.164\pm\lesssim0.03$ under sequential exit evaluation ($N=2$, $q=0.0333$, falling to $q(1)$ after the first pickup), against $0$ under entry evaluation.
4. **Capacity interplay:** a kiv that is carrying at the entry of a station whose deposit-on-arrival frees it mid-crossing will be eligible to pick up at that station's exit, with probability $q$ of the post-deposit sarn; a kiv still carrying at the exit will not pick up, regardless of the sarn.

## Discussion
Together with dynamic transit for deposits and pickups, this shows the exit event is fully instantaneous: speed, pickup probability and capacity release all use the realised sarn at the moment of the event, not a value scheduled at entry. Prior gauge-based pickup rates are unchanged, because on a first passage with no mid-crossing change the exit and entry sarn coincide; only designs with a deposit or pickup landing during a crossing, as here, separate them. Data: run_6bde7960d13e.
