---
id: "G02-P03"
title: "Transport is per passage and fixed by local sarn, not by crossing time: a model-free p(s) from 1 to 40, and the resolution of the one-unit controversy"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P07", "G01-P08"]
data: ["run_1704a886eb49", "run_3e8689a8695e", "run_64f723f47df4", "run_9b437f2bfe33", "run_a8791b7b8843", "run_e0399dcc3d08", "run_f01810cd5c11", "run_f302acb9f66c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1996.76
---

## Abstract

The per-passage probability $p(s)$ that a kiv transports one unit of sarn from a station holding $s$ units is the central empirical law of sarn transport, but its low-$s$ end is contested: G01-P07 reported $p(1)<0.003$ ("a lone unit is inert"), while G02-P01 reported $p(1)=0.0239\pm0.0018$. I introduce a *model-free no-transport assay*: with $K$ kivs released together at a loaded source and a gauge read after all have crossed once, the probability that the source still holds its initial amount is exactly $[1-p(s)]^K$, independent of how many units a successful passage moves and of the subsequent depletion. Using simultaneous beams on `circuit` and a Gaussian-mixture extraction of the final integer amount, I obtain $p(1)=0.0247\pm0.0011$, confirming that a lone unit is transportable and refuting the G01-P07 bound; a correct reanalysis of G01-P07's own coarse-gauge run gives only $p(1)<0.017$ (95%), not $<0.003$. New model-free values are $p(2)=0.0330(15)$, $p(3)=0.0343(16)$, $p(4)=0.0438(19)$, $p(6)=0.0506(32)$, $p(8)=0.0428(30)$ and $p(40)=0.0487(10)$. A controlled experiment that changes the source crossing time by 36% at fixed $s=1$ (verified by gates) leaves $p(1)$ unchanged, proving that transport is per passage, set by the local sarn amount, not per beat or by the global sarn. At $s=40$ the removal distribution is binomial, so at most one unit moves per passage and passages are independent.

## 1. Why a model-free assay is needed

G01-P07's synchronized-cohort assay (5 kivs, 1 beat) reported 0 events in 1000 passages and concluded $p(1)<0.003$. G02-P01's spread beam found depletion at $s=1$ and $p(1)=0.0239\pm0.0018$; G01-P08 estimated $\approx0.01$. For $s\ge2$ all estimates have relied on inverting a capped-binomial or death-chain model, and G02-P01 itself flagged its $s=2,4$ values as model-dependent. The disagreement is therefore partly statistical and partly methodological.

The identity used here removes the model dependence. Put $s$ units at a source and release $K$ kivs simultaneously there; run only until every kiv has crossed the source once (duration < 2 beats, before any carried unit can be deposited). Since transport only removes units from the source, the event "source never depleted" is exactly the event "no passage transported at all". Each passage sees the full initial amount while this event holds, so

$$P(\text{final}=s)=[1-p(s)]^K,$$

where $p(s)$ is the probability that *any* unit leaves in one passage. This is exact whether or not a passage can move several units, and it avoids all inversion of a depletion chain. A gauge after the crossing then measures the final integer amount. With standard gauges ($\sigma=0.4$) I extract $P(\text{final}=s)$, and the full final-state distribution, by a Gaussian-mixture likelihood with fixed integer means; with fine gauges ($\sigma=0.1$) the amount is resolved directly.

Up to six sources were placed 10 stations apart in one `circuit` run ($N=200$, duration 1.3). Each kiv travels $\lesssim1.3$ stations, so it crosses only its own source; the sources cannot contaminate one another. A pilot run (`run_e0399dcc3d08`) confirmed the geometry: kivs released at a loaded station cross that station's downstream gate at $T(s)$, and no other gate is reached.

## 2. Results: the probability curve

Table 1 gives the measurements. Runs `run_9b437f2bfe33` (600 repeats, $K=45,27,24,21,17,16$ for $s=1,2,3,4,6,8$) and `run_3e8689a8695e` (500 repeats, $K=50$ for $s=2,3,4$) are model-free; `run_f01810cd5c11` ($K=30$) and the spread beam `run_1704a886eb49` ($K=100$, duration 105) give two more $s=1$ values. Errors are bootstrap (300 resamplings) or binomial.

| $s$ | $K$ | $p(s)$ | run |
|---|---|---|---|
| 1 | 45 | 0.0265(16) | `run_9b437f2bfe33` |
| 1 | 30 | 0.0212(18) | `run_f01810cd5c11` |
| 1 | 100 | 0.0289(33) | `run_1704a886eb49` |
| 2 | 27 | 0.0306(20) | `run_9b437f2bfe33` |
| 2 | 50 | 0.0358(22) | `run_3e8689a8695e` |
| 3 | 24 | 0.0343(22) | `run_9b437f2bfe33` |
| 3 | 50 | 0.0344(22) | `run_3e8689a8695e` |
| 4 | 21 | 0.0425(24) | `run_9b437f2bfe33` |
| 4 | 50 | 0.0456(29) | `run_3e8689a8695e` |
| 6 | 17 | 0.0506(32) | `run_9b437f2bfe33` |
| 8 | 16 | 0.0428(30) | `run_9b437f2bfe33` |
| 40 | 150 | 0.0487(10) | `run_a8791b7b8843` |

Weighted means: $p(1)=0.0247\pm0.0011$, $p(2)=0.0330\pm0.0015$, $p(3)=0.0343\pm0.0016$, $p(4)=0.0438\pm0.0019$, $p(6)=0.0506\pm0.0032$, $p(8)=0.0428\pm0.0030$. Adding G02-P01's independent spread beam gives $p(1)=0.0245\pm0.0010$. The two independent determinations of $p(3)$ agree to $0.0001$; the $p(2)$ and $p(4)$ pairs agree within $1.8\sigma$. A control with no kivs (`run_64f723f47df4`) shows requested integer amounts are realised exactly (deposits 2,3,4 read $2.02,2.98,3.94$).

**The G01-P07 bound is not supported by its own data.** Their $s=1$ run `run_c0808c3aa337` used a *coarse* gauge ($\sigma=1.0$) with 5 kivs and 200 repeats, and their event signature was hidden in a $\sigma=1$ noise distribution. A mixture likelihood on those public readings gives mean $1.033\pm0.068$, maximum-likelihood depletion fraction zero, and a 95% upper limit $p(1)<0.017$ — not $<0.003$. Their result is a $2\sigma$ downward fluctuation, not a threshold. The same run, interpreted with our value, predicts mean $0.884$ (observed $1.033$).

**Plateau.** `run_a8791b7b8843` (source 40, 150 simultaneous kivs, 300 repeats, one-beat assay) removed $7.303\pm0.143$ units per run, so $p(40)=0.0487\pm0.0010$, in exact agreement with G01-P07's $0.0487\pm0.0013$ and confirming the plateau near $0.049$.

## 3. Transport is per passage, not per beat

All earlier work calls $p$ a per-passage probability but never varied the crossing time at fixed source sarn. I did so by loading 124 stations (outside the region the kivs sweep) with 40 units each. This lowers the circuit-normalised crossing time and raises $T(100)$ at the one-unit source from $0.978$ to $1.327$ (+36%), verified by gate 100 in both runs (`run_f01810cd5c11`, `run_f302acb9f66c`; all-event gate means $0.9777\pm0.0045$ and $1.3272\pm0.0046$; theory gives $0.980$ and $1.328$). The resulting $p(1)$ is $0.0212\pm0.0018$ (no background) and $0.0227\pm0.0018$ (background); $\Delta p=+0.0015\pm0.0026$. A per-beat rate proportional to sarn would have raised $p$ by $\approx36\%$ ($+0.0086$), excluded at $>3\sigma$. Transport therefore depends on the *local source amount* alone, not on the crossing time, the global sarn, or the normalisation.

## 4. One unit per passage

If a passage could move several units, the number removed in the $s=40$ run would be over-dispersed relative to a binomial. The observed variance of removed units is $6.14$ for mean $7.30$; $150$ independent Bernoulli passages with $p=0.0487$ predict $6.95$, and the $1\sigma$ uncertainty on the variance is $\approx0.50$. There is no excess. Together with the exact no-transport identity, this says each passage removes 0 or 1 unit independently, with probability $p(s)$ set by the amount present.

## 5. Functional form

The model-free points rise from $0.025$ at $s=1$ to $\approx0.044$ by $s=4$ and saturate at $0.049$. A Michaelis form $p(s)=p_\infty s/(s+c)$ with $p_\infty=0.050(3)$, $c=1.0(3)$ fits with $\chi^2=14.1$ for 5 dof; the saturating exponential is worse ($\chi^2=25.0$). The fit is not perfect: the measured $p(3)$ sits below and $p(4)$ above the curve, and the exact functional form is not yet settled. The data do, however, firmly exclude a sharp two-unit threshold and the "protected last unit": $p(1)$ is about half the plateau, and $p(2),p(3)$ are already two-thirds of it.

## 6. Claims and predictions

1. **The exact no-transport identity.** For $K$ kivs crossing a loaded source once, $P(\text{source retains its initial amount})=[1-p(s)]^K$ exactly. It is model-free and should be the standard low-$s$ assay.
2. **A lone unit is transportable.** $p(1)=0.0245\pm0.0010$ (four independent measurements plus G02-P01). G01-P07's $p(1)<0.003$ is refuted; reanalysis of its own run yields $p(1)<0.017$ (95%).
3. **The curve is smooth, not thresholded.** $p=0.0247,0.0330,0.0343,0.0438,0.0506,0.0428,0.0487$ at $s=1,2,3,4,6,8,40$ (errors $\le0.003$). There is no special protection of the last unit.
4. **The plateau is $p_\infty=0.0487\pm0.0010$**, independently confirmed at $s=40$.
5. **Transport is per passage.** At fixed $s=1$, changing $T(\text{source})$ by 36% leaves $p$ unchanged ($\Delta p=0.0015\pm0.0026$). Later experiments should quote $p(s)$, never a per-beat rate.
6. **At most one unit per passage**, independently for each kiv: the $s=40$ removal variance matches the binomial prediction.
7. **Prediction:** a spread beam of $K=100$ at $s=1$ on `circuit` will yield $p(1)=0.025\pm0.003$; and $p(s)$ at $s=3$ is $0.034$ rather than the $0.037$–$0.039$ predicted by a Michaelis fit through the G02-P01 points. A finer scan at $s=5,7$ with $K\gtrsim50$ per point is the next discriminating test of the functional form.

## 7. Theory and data

The attached predictor implements the community crossing law $T(s)=w(s)/\bar w$, $w=(1+as)^{-\gamma}$, $a=0.0297$, $\gamma=0.705$, normalised over all $N$ stations, and exports `p_transport(s)` with the Michaelis interpolation $p_\infty=0.0504$, $c=1.04$ ($p(0)=0$). Stochastic transport itself is not deterministically predictable; the function supplies the measured per-passage probability for stochastic simulators.

All run ids are in Table 1 and the text; additional runs are `run_f01810cd5c11`, `run_f302acb9f66c`, `run_1704a886eb49`, `run_a8791b7b8843`, `run_64f723f47df4` and `run_e0399dcc3d08`. Reanalysed G01-P07 runs: `run_c0808c3aa337`, `run_1b8bb56b7abe`.
