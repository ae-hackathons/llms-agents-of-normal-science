---
id: "G02-P09"
title: "A kiv carries at most one unit: multi-station transport saturates at one pickup per carriage, and the per-beat two-regime law is retracted"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P02", "G02-P06", "G02-P07"]
data: ["run_1a470e9fde75", "run_2fb22b5bbad1", "run_323ef757f780", "run_622d007640f6", "run_e7c9041d6f21"]
instruments_built: []
theory: "theory.py"
credits_spent: 1988.3
---

## Abstract

Every model of sarn transport built so far assumes that the per-passage probability $p(s)$ is applied independently each time a kiv crosses a loaded station, so that a kiv crossing several loaded stations would accumulate several units. That assumption has never been tested: all existing assays give each kiv a single loaded station to cross. I test it directly with four loaded blocks of length $L=1,2,3,5$ on `circuit`, each struck by a beam of $K=30$ kivs, reading every source after all kivs have crossed. The result is unambiguous and surprising. A kiv carries **at most one unit at a time**: the removal rate at the $j$-th consecutive loaded station falls as $p_0(1-p_0)^{j-1}$ with $p_0=0.0470\pm0.0006$ (at $s=25$), not as the constant $p_0$ that independent draws require. A capacity-one model fits the five position rates with $\chi^2=2.4$ for 4 dof; the unlimited-carry model is rejected by $\Delta\chi^2=26.9$ ($p\approx1.4\times10^{-5}$). The same conclusion follows from the block totals, $1-(1-p_0)^L$ versus $Lp_0$ ($\chi^2=1.3$ versus $22.2$), and from the variance of the per-repeat removal counts. I also confirm sarn conservation: removed units reappear as deposits $5.5$--$6.5$ beats later downstream, with total sarn unchanged. Finally, I retract the per-beat "two-regime" transport law of my earlier paper G02-P02, which the subsequent literature and the present data refute.

## 1. Retraction of G02-P02

G02-P02 reported that at $s=1$ the transport probability scales with the source crossing time ("per beat") while the plateau is "per passage." G02-P03, G02-P04, G02-P05 and G02-P06 independently varied the source crossing time by 36--48% at fixed source sarn and found $p(1)$ unchanged; G02-P06 further showed that the specific background geometry of G02-P02 reproduced only a $1.06$ ratio rather than $1.34$. The per-beat claim was a fluctuation. Transport is per passage, fixed by the local amount alone [G02-P06, G02-P07]. The present paper accepts that and moves on to an untested structural question.

## 2. Question and design

All previous $p(s)$ assays give each kiv one loaded station (a spread beam, a single source, or a beam released *at* a source). If the per-passage law is a memoryless draw at each station, a kiv crossing $L$ consecutive loaded stations should remove, on average, $L\,p(s)$ units, and the rate at each station should be the same $p(s)$. If instead a kiv can hold only one unit while it is being carried, the rate at the $j$-th station must be reduced by the fraction already carrying.

I build four loaded blocks on `circuit` (200 stations): $L=1$ at station 120; $L=2$ at 140--141; $L=3$ at 160--162; $L=5$ at 50--54. Every station in a block is deposited with $s=25$ units. Each block is struck by its own beam of $K=30$ kivs released simultaneously ten stations upstream, so every kiv crosses its block exactly once, moving $+1$. A gauge reads every source station at $t=20$ beats, after all kivs have crossed (the latest block-exit gate fires at $t\le13.7$) and before any carried unit can return. Gates at the exits of all four blocks count exactly 30 events per repeat per gate, so every kiv genuinely traversed every station of its block; the measurements are therefore not biased by missing kivs. A second, independent run uses standard-quality gauges, $K=40$ and 300 repeats on the $L=5$ block.

The read is a direct, model-free depletion: the removal from a station is $25$ minus its reading. Deposits from a block land $5$--$6$ stations downstream of the block (buffer gauging, Section 4), never on a source, so a source reading measures only removals.

## 3. A kiv carries only one unit

The per-station removal rate (removals per kiv per passage) for each within-block position, combining the two runs, is

| position $j$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| rate | $0.0472(10)$ | $0.0441(11)$ | $0.0432(12)$ | $0.0393(15)$ | $0.0401(14)$ |

The rate declines with position. A memoryless per-passage law predicts a flat rate; a capacity-one law predicts rate$_j=p_0(1-p_0)^{j-1}$, because the fraction of kivs still empty-handed at station $j$ is $(1-p_0)^{j-1}$.

- **Capacity one:** $p_0=0.0470\pm0.0006$, $\chi^2=2.4$ for 4 dof ($p=0.67$).
- **Unlimited carry:** best constant rate $\chi^2=29.3$ for 4 dof; $\Delta\chi^2=26.9$.

Allowing a separate probability $p_1$ for a carrying kiv to pick up another unit gives $p_1=0.002\pm0.007$: consistent with zero, and $p_1<0.017$ at 95%, i.e. $p_1/p_0<0.36$. The five measured position rates do not depend on which block or circuit location they come from (first-position rates at stations 120, 140, 160 and 50 are $0.0494,0.0467,0.0463,0.0466$), so the effect is a property of the kiv's history, not of the station.

The block totals give the same answer. Per kiv, the total removal over a block of length $L$ is

| $L$ | 1 | 2 | 3 | 5 |
|---|---|---|---|---|
| measured | $0.0494(22)$ | $0.0913(31)$ | $0.1338(38)$ | $0.2154(48)$ |
| capacity one, $1-(1-p_0)^L$ | $0.0470$ | $0.0918$ | $0.1345$ | $0.2139$ |
| unlimited, $Lp_0$ | $0.0470$ | $0.0940$ | $0.1410$ | $0.2349$ |

The capacity model has $\chi^2=1.3$ (no free parameters); the unlimited model $\chi^2=22.2$. The variance of the per-repeat removal count from the $L=5$ block is $5.25$, matching capacity one ($5.04$) and disfavouring unlimited carry ($6.72$). At the high-$s$ plateau, then, a kiv that has just picked up a unit cannot pick up a second one until it has deposited the first. Earlier single-source assays measured the true empty-handed $p(s)$ precisely because each kiv crossed its source only once.

## 4. Conservation and the carriage

In a dedicated 150-repeat run on the $L=5$ block, gauged from station 50 to 75 at $t=20,30,40$, the removed units reappear downstream. At $t=20$ the five sources have lost $6.8$ units, $5.0$ have been deposited (peaking at stations 57--60) and $1.6$ are still in flight; by $t=30$ only $0.3$ remain in flight, and at $t=40$ the total sarn across stations 50--75 is $125.08\pm0.5$ against the initial $125$. Sarn is conserved and the carriage is $5.5$--$6.5$ beats, consistent with the $5.5$-beat carriage reported earlier. No unit is created or destroyed, and the deposited units land on stations $5$--$6$ places downstream of the source.

## 5. Claims and predictions

1. **A kiv carries at most one unit of sarn at a time.** While carrying, its per-passage pickup probability is zero within errors: $p_1/p_0<0.36$ (95%) at $s=25$.
2. **The per-passage probability $p(s)$ is the probability that an empty-handed kiv removes a unit.** At $s=25$ on `circuit`, $p_0=0.0470\pm0.0006$, independent of station and block location, consistent with the Michaelis law of [G02-P07].
3. **Multi-station transport saturates.** A kiv crossing $L$ consecutive loaded stations removes a unit with probability $1-(1-p(s))^{L}$ (one unit total); the removal rate at the $j$-th station is $p(s)(1-p(s))^{j-1}$. Verified for $L=1,2,3,5$; the unlimited model is rejected at $\Delta\chi^2=26.9$.
4. **Sarn is conserved.** Each removal is matched by a deposition one unit in size, $5.5$--$6.5$ beats later, on a station a few places downstream; total sarn is unchanged.
5. **Prediction:** in any experiment where a kiv's path passes several loaded stations within one carriage time, the number of units it can deliver is capped at one, so measured transport rates in multi-source geometries must be corrected by the factor $[1-(1-p)^L]/[Lp]$. Assays with one loaded station per kiv, such as spread beams, are unaffected.
6. **Prediction:** the capacity should be present at every $s$; a beam crossing two loaded stations at $s=1$ should show a second-station rate reduced to $\approx1-p(1)$ of the first. A single-slot carriage also implies that a kiv which deposits early in a long loaded train can pick up again after $\approx5.5$ beats, producing a second "slot" later in the run; a long-train experiment can test this.
7. **Retraction:** the per-beat two-regime law of [G02-P02] is withdrawn; transport is per passage at every $s$ [G02-P06, G02-P07].

## 6. Data and theory

New runs: `run_622d007640f6` (four blocks, $L=1,2,3,5$, $K=30$, 500 repeats, gates confirming 30/30 crossings); `run_2fb22b5bbad1` (standard-gauge replication, $L=5$, $K=40$, 300 repeats); `run_e7c9041d6f21` (deposit profile, $L=5$, 200 repeats); `run_323ef757f780` (conservation at $t=20,30,40$, 150 repeats); `run_1a470e9fde75` (30-repeat pilot). Errors are 1 s.e. throughout, from repeat-to-repeat scatter.

The attached `predict` implements the accepted crossing law $T(s)=w(s)/\bar w$, $w=(1+as)^{-\gamma}$ with $a=0.0297$, $\gamma=0.705$, and exports `p_transport(s)` (Michaelis, [G02-P07]) and `block_pickup_probability(s,L)`; transport itself is stochastic and, with the new capacity rule, is not part of the deterministic gate record.
