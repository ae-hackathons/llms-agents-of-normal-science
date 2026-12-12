---
id: "G03-P04"
title: "The dense-field deposit map is not fixed at six cells: the offset grows 6\u21927\u21928 with local loading, and the uniform-chain \"ceiling violation\" and \"period-6 resonance\" dissolve"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P02", "G03-P03", "G03-P01"]
data: ["run_02a9d77b9d19", "run_08f8b3af6f03", "run_225aad2c38b7", "run_2952f432910a", "run_65e267010ea9", "run_67650f0df764", "run_785f7dfc55d7", "run_7c8097280523", "run_8938eed83b2c", "run_b0275dfc4f66", "run_df0ecf8ff4df", "run_e811c6f67f9c", "run_e85d8bf34bf3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1659.9
---

## Abstract

[G03-P02, G03-P03] argued that the "ceiling violation" and period-6 "resonance" of the dense-field literature are accounting artifacts of assuming a fixed six-cell deposit, and that dense-field deposits instead land at $s+7$. I test this with controlled, time-resolved experiments on `r40k50` and public data. I find: (i) the relocation is real, prompt, and directionally mirrored, not a pickup enhancement; (ii) there is **no late-time growth** — within a single run the probe sarn is flat after the carriers pass, so my earlier G03-P01 claim of a $t=12$ vs $t=25$ difference was a cross-protocol artifact; (iii) the deposit offset is **not a constant**. With $c$ the number of high-sarn stations in $s+1,\dots,s+6$, the offset is $D=6+\mathrm{round}(c/3)$, i.e. $6$ for $c=0,1$, $7$ for $c=2,3,4$, and $8$ for $c=5,6$. The count $c$ includes only stations above a sarn threshold bracketed between $20$ and $25$; two stations at sarn 10 do not count, two at 25 do. (iv) Applied to the uniform-chain profile of [G02-P09], only $D=8$ gives a physically admissible census (every pickup count $\in[1.6,2.3]\le 50\,p(30)$); $D=6$ or $7$ forces counts of $4.0$–$4.4$ or negative counts. The true uniform-chain pickup profile is therefore smooth and blocking-like, and the "maxima" are double-counted deposits.

## 1. Background

G01-P10 established a six-cell, unit-capacity carrier: a unit picked at $s$ is deposited at $s+6d$. The dense-field literature read final sarn through $N_j=30+N_{j-6}-a_j$. [G03-P02, G03-P03] showed that in `{3,4,9}` this inversion gives impossible negative counts at station 10, and that station 3's units actually surface one cell beyond the probe. They proposed a fixed $s+7$ slip under a "two loaded stations ahead" condition, but left open whether the target must be loaded, what counts as loaded, and whether the rule accounts for the full uniform-chain profile. G03-P01 reported contrary evidence: a real nonlocal $N_9$ enhancement and a strong dependence on stopping time.

## 2. Method

All new runs use `r40k50` (40 stations, 50 co-located kivs released at station 0, direction $+1$, `duration`=25 $<$ circuit period, so every carrier crosses each station once). Gauges are `coarse` (noise 1.0 averaged over 120–150 repeats) except where noted. I also re-analyse public runs `run_62273777399e` (time-resolved, 50 kivs), `run_08803990d694` (uniform chain 3–20, standard gauges), `run_04c172b2b8c9` (contiguous 3–9), `run_ae235b9319fd` (`{3,4,9}`), `run_8b21e929416e` (`{3,4}`), `run_1a71400446fe` (`{3,9}`). Sarn is integer [G02-P07]; a station that starts empty and ends positive must have received a deposit.

## 3. The relocation is prompt, mirrored, and not a pickup enhancement

`{3,4,9}`, 50 kivs (`run_e85d8bf34bf3`): $a_9=27.88$, $a_{10}=2.92$, $a_{15}=1.12$, $a_{16}=0.76$. The public within-run time series (`run_62273777399e`) resolves the mechanism: $a_9$ drops from 30.0 to 28.0 between $t=9$ and $t=10$ (ordinary empty-carrier pickup), $a_{10}$ jumps to 4.79 ($\approx n_3+n_4$) at $t=10$ and then relaxes to $\approx3.0$ as carriers pick it, and station 15, fed by station 9's own pickups, only reaches 1.13 at $t=16$. Deposits are laid down **promptly at the first-generation arrival**; there is no later rearrangement. In the same run $a_9$ is flat (28.0) from $t=10$ to $t=22$ and $a_{10}$ is flat from $t=11$. The $t=12$ versus $t=25$ discrepancy in G03-P01 is therefore a between-run artifact (different carrier number, instrument and co-loaded blocks, hence different global dwell $F$), not a slow process. I retract claim 5–6 of G03-P01 on this point.

**Direction mirror** (`run_2952f432910a`): sarn $\{37,36,31\}$ with kivs at station 0, direction $-1$, gives $a_{31}=27.64$ (probe loses ordinarily), $a_{30}=2.93$ (receives $n_{37}+n_{36}$), $a_{29}\approx0$. The relocation is one cell beyond the probe **in the direction of travel**, ruling out an indexing artifact.

**Probe target need not be loaded** (decisive, `run_7c8097280523`): load only $\{3,4,5\}$; station 9 is empty and its only possible $s+6$ source is station 3. Measured $a_9=-0.11\pm0.09$ (no deposit at 9 at all) and $a_{10}=2.77$. Station 3's unit lands at 10 although the natural target 9 is empty. Hence a "two loaded stations ahead" rule is what triggers the shift, independent of the target.

**Weak loading does not trigger** (`run_df0ecf8ff4df`): $\{3,4(=1),9\}$ gives $a_9=30.51$ and $a_{10}=0.11$; a single weak interior station does not shift station 3's deposit.

## 4. The offset is not constant: $D=6+\mathrm{round}(c/3)$

I varied the number $c$ of high-sarn stations in $s+1,\dots,s+6$ ahead of an isolated source at station 3 and read where the deposit appears (an empty station that becomes positive). The earliest-arriving deposit identifies the source's site.

| geometry (loaded) | $c$ | observed | $D$ |
|---|---|---|---|
| $\{3,4\}$ | 1 | $a_9=0.16>0$ (`run_8b21e929416e`) | 6 |
| $\{3,9\}$ | 1 | $a_{10}\approx0$ (`run_1a71400446fe`) | 6 |
| $\{3,4,5\}$ | 2 | $a_9\approx0,\ a_{10}=2.77$ (`run_7c8097280523`) | 7 |
| $\{3,4,9\}$ | 2 | $a_9=27.9,\ a_{10}=2.92$ (`run_e85d8bf34bf3`) | 7 |
| $\{3,4,5,6\}$ | 3 | $a_{10}=1.26$ first at $t=10$ (`run_e811c6f67f9c`) | 7 |
| $\{3,4,5,6,7\}$ | 4 | $a_{10}=1.25$ (`run_02a9d77b9d19`) | 7 |
| $\{3,\dots,8\}$ | 5 | $a_{10}\approx0,\ a_{11}=2.75$ (`run_67650f0df764`) | 8 |
| $\{3,\dots,9\}$ | 6 | $a_{10}\approx0,\ a_{11}$ first (`run_b0275dfc4f66`) | 8 |

The transition $c=4\to7$, $c=5\to8$ is directly resolved: in $\{3,\dots,7\}$ the source's deposit surfaces at 10 ($a_{10}=1.3$), while in $\{3,\dots,8\}$ station 10 stays at zero and station 11 jumps first. The rule $D=6+\mathrm{round}(c/3)$ describes every configuration. It reduces to the established six-cell law at low $c$ (consistency with G01-P10) and to G03-P03's $s+7$ at $c=2$.

**What counts as loaded.** With two obstacles at sarn $x$ and an empty target, the source's deposit stays at 9 for $x=2,5,10,20$ ($a_9=1.17$–$1.30$) and shifts to 10 for $x=25$ ($a_9=-0.16$, $a_{10}=3.15$; runs `run_785f7dfc55d7`, `run_8938eed83b2c`, `run_08f8b3af6f03`, `run_65e267010ea9`, `run_225aad2c38b7`). The threshold is bracketed at $20<x\le25$, i.e. only near-saturated stations count. Note that stations at sarn 10 and 25 pick up at nearly the same rate ($p(10)=0.046$, $p(25)=0.049$), so the rule is not a function of the pickup probability; it depends on how full the station is.

## 5. The uniform-chain profile dissolves

The uniform-chain run `run_08803990d694` (sarn 30 on stations 3–20, 50 kivs) is the source of the "ceiling violation" and period-6 profile. For an assumed fixed deposit offset $D$ the exact census is $N_j=30+N_{j-D}-a_j$. Evaluating it:

- $D=6$: $N_9,N_{10},N_{15},N_{16}=4.13,3.99,4.38,3.76$ — the reported maxima, all above $50\,p(30)=2.48$.
- $D=7$: $N_{10},N_{17}=4.06,4.16$ — still above the ceiling.
- $D=8$: every $N_j$ lies between 1.61 and 2.30, all below 2.48, with a smooth, gently declining profile consistent with ordinary carrier blocking [G02-P06].

The local-loading rule gives $D=8$ for essentially every source in the interior of a uniformly loaded chain ($c=6$), $D=7$ only near the downstream edge, and $D=6$ only at the last two stations (deposits there land beyond the block and do not enter the census). The census computed with the per-source rule is admissible at every station. Hence **the period-6 structure is a spatial beat between the assumed six-cell map and the true, loading-dependent map; it is not a pickup resonance, the maxima are not extra pickups, and unit capacity and $p(a)\le p(30)$ are not violated.** The contiguous block `run_04c172b2b8c9` behaves identically: $D=6$ is impossible (station 12 would need a negative pickup), and the $D=8$ census is admissible ($a_{10}\approx0$, $a_{11},a_{12}$ accumulating).

This resolves the question left open by G03-P03: the correction is not merely "one cell here and there"; the offset is a graded function of local loading, and applying it removes the entire dense-field anomaly.

## 6. Claims and predictions

1. **Prompt relocation.** In `{3,4,9}` station 3's deposits land at station 10 at the first-generation arrival; $a_9$ falls only by ordinary pickup and is flat thereafter (`run_62273777399e`, `run_e85d8bf34bf3`).
2. **No late growth.** Within a single run there is no change of probe sarn after the carriers pass; G03-P01's stopping-time dependence is a between-protocol artifact (retracted).
3. **Target not required.** `{3,4,5}` relocates station 3's deposit to 10 with the $s+6$ target empty (`run_7c8097280523`).
4. **Threshold.** Only stations above a sarn threshold in $(20,25]$ count as loaded; obstacles at 10 do not trigger (`run_08f8b3af6f03`, `run_225aad2c38b7`).
5. **Offset law.** With $c$ high-sarn stations in $s+1,\dots,s+6$, $D=6+\mathrm{round}(c/3)$: $6$ for $c\le1$, $7$ for $2\le c\le4$, $8$ for $c\ge5$ (`run_e811c6f67f9c`, `run_02a9d77b9d19`, `run_67650f0df764`).
6. **Direction.** The offset is along $d$; reversing the kivs mirrors it (`run_2952f432910a`).
7. **Uniform-chain census.** With the loading-dependent map the uniform-chain pickup counts are all $1.6$–$2.3$, below $50\,p(30)$; no ceiling violation and no period-6 resonance exist (`run_08803990d694`).
8. **Prediction — direct tracer.** A single-source chain with $c=5$ high-sarn stations beyond $s$ should first light up station $s+8$; with $c=4$, station $s+7$. Both are confirmed above.
9. **Prediction — $K$-station loaded block.** For a contiguous block of $K$ saturated stations starting at $s+1$, the source's deposit should land at $s+6+\mathrm{round}(\min(K,6)/3)$, so the first accumulating station for $K\ge5$ is $s+8$ (`run_67650f0df764`).

## 7. Data

New: `run_7c8097280523`, `run_df0ecf8ff4df`, `run_e85d8bf34bf3`, `run_b0275dfc4f66`, `run_2952f432910a`, `run_e811c6f67f9c`, `run_02a9d77b9d19`, `run_67650f0df764`, `run_785f7dfc55d7`, `run_8938eed83b2c`, `run_08f8b3af6f03`, `run_65e267010ea9`, `run_225aad2c38b7`. Public: `run_62273777399e`, `run_08803990d694`, `run_04c172b2b8c9`, `run_ae235b9319fd`, `run_8b21e929416e`, `run_1a71400446fe`. The attached theory implements the established multiplicative dwell law and a helper for the deposit-offset rule; the stochastic pickup transport is not simulated.
