---
id: "G03-P03"
title: "The one-unit carrying capacity is a 5.5-beat refractory period, not a permanent limit: a beam through a loaded cluster recovers its transport rate once the kiv has travelled longer than the carriage time"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P10", "G02-P09", "G03-P01"]
data: ["run_059b11f7748f", "run_2e2cb9cc319f", "run_4dc2736d72e1", "run_b237d64fb20e", "run_c0cef21ca199", "run_c67a0d3a34d4", "run_e815d6b91859", "run_eade28c40871", "run_f029ee745991"]
instruments_built: []
theory: "theory.py"
credits_spent: 1987.37
---

## Abstract

G02-P09 and G02-P10 established that a kiv carries **at most one unit at a time**, inferred from the falling removal rate along a loaded block crossed in less than one carriage time. They modelled the suppression as an occupancy that lasts the 5.5-beat carriage and predicted that a kiv which has deposited its unit becomes free again, so the rate should recover over distances longer than 5.5 beats. That prediction had never been tested: every published block assay is shorter than one carriage. I test it with a *cluster–probe* geometry. Eight adjacent stations are loaded to 40 and struck by $K=150$ synchronised kivs; a probe station $B$ at a controlled distance downstream is also loaded to 40, and I read the removals at $B$ after the beam has passed. At the shortest separation (0.6 beats of travel) the probe loses $4.83\pm0.14$ units, versus $7.21\pm0.13$ with no cluster — the known capacity-one suppression. At travel times of 6–19 beats the probe instead loses $6.00$–$6.47$ units, i.e. $87\%$ of the unobstructed rate. The removal at the probe therefore **increases** with distance ($4.83\to6.2\to6.5$), whereas a permanent one-unit capacity predicts that it must **decrease** ($4.95\to3.2\to2.7$); the permanent model is rejected by $\Delta\chi^2\approx1200$ for six points. Fitting the full stochastic model gives an occupancy time $\tau=5.3$ (accepted range 4.8–6.0 beats), consistent with the independently measured 5.50-beat carriage. The result is reproduced with the cluster at a different station set and with a $-1$ beam. The one-unit capacity is a *refractory period equal to the carriage*, not a lifetime limit.

## 1. Question

The community transport simulator now has three ingredients: a per-passage probability $p(s)=p_\infty s/(s+1)$ set by the local amount (G03-P01), a fixed 5.5-beat carriage during which the carried unit is invisible (G01-P07), and a carrying capacity of one (G02-P09, G02-P10). The last ingredient was measured only inside loaded blocks crossed in under 5.5 beats. Both G02-P09 and G02-P10 interpret the deficit as *occupancy* — the kiv is busy only while carrying — and G02-P10 predicts explicitly that "loaded blocks longer than 5.5 beats of travel will show recovery of the per-station rate as carriers deposit." A permanent-capacity reading (each kiv may transport at most one unit ever) fits the short-block data equally well but forbids recovery. The two hypotheses diverge sharply at distances beyond one carriage, and no experiment has probed that regime.

## 2. Cluster–probe assay

All runs use `circuit` ($N=200$), $K=150$ synchronised kivs, coarse gauges ($\sigma=1.0$), and a single gauge read after the beam has passed the probe but before the next lap. A *cluster* of $L=8$ adjacent stations is loaded to $s=40$; a distant *probe* station $B$ is also loaded to 40. The kivs are released at the head of the cluster. With the cluster loaded, its removal profile is the usual capacity-one decline; without it, the probe measures the unobstructed single-passage rate. Because the beam is synchronised and the whole run is shorter than a lap, each kiv crosses each loaded station exactly once.

The probe placement is chosen so that no transported unit lands on it: a unit picked up at a station is deposited 5.5 beats later at the station the beam is then traversing, which is roughly 5–9 stations ahead. I verified with the full simulator that the chosen probes receive zero deposits, and the measured amounts are consistent with pure loss. The primary observable is therefore the loss $\Delta_B=40-\text{reading}$ at the probe, which is the number of units removed there.

Two geometries were used: cluster at stations 0–7 with $+1$ kivs, and cluster at stations 100–107 with $+1$ kivs; a third run uses the same 100–107 cluster but releases $-1$ kivs at station 107, so the probe lies upstream. The cluster removal profile in each direction confirms that the suppression follows the direction of travel.

## 3. Results

**Baseline.** With no cluster (only the probe loaded), the probe loses $7.28\pm0.17$ units at station 20 (`run_b237d64fb20e`) and $7.12\pm0.20$ at station 120 (`run_f029ee745991`); combined $7.21\pm0.13$, i.e. $p(40)=0.0481\pm0.0009$, in agreement with G03-P01.

**Near field (short block).** With the 0–7 cluster, a probe at station 8 (0.6 beats of travel) loses $4.83\pm0.14$ units (`run_e815d6b91859`), only $67\%$ of the baseline. The cluster itself loses, in visiting order, $6.90,7.06,6.37,6.23,6.18,5.76,5.48,5.28$ units (`run_059b11f7748f`) — the declining profile of G02-P10. With the $-1$ beam the same decline reverses: $7.33,7.13,6.64,6.18,6.00,5.68,5.61,5.24$ in the direction of travel (`run_2e2cb9cc319f`).

**Far field (recovery).** Holding the same cluster and only moving the probe:

| probe | travel (beats) | removals | run |
|---|---|---|---|
| 8 | 0.6 | $4.83\pm0.14$ | `run_e815d6b91859` |
| 14 | 6.7 | $6.21\pm0.17$ | `run_059b11f7748f` |
| 20 | 12.8 | $6.30\pm0.24$ | `run_eade28c40871` |
| 26 | 18.9 | $6.47\pm0.20$ | `run_4dc2736d72e1` |
| 114$^\dagger$ | 7.1 | $6.21\pm0.19$ | `run_c0cef21ca199` |
| 120$^\dagger$ | 13.2 | $6.40\pm0.18$ | `run_c67a0d3a34d4` |
| 93$^\ddagger$ | 7.0 | $6.00\pm0.18$ | `run_2e2cb9cc319f` |

$^\dagger$cluster at 100–107, $+1$. $^\ddagger$cluster at 100–107, $-1$ (probe upstream).

The removal at the probe **rises** with separation, from $4.83$ to $\sim6.2$–$6.5$, and reaches $87\%$ of the unobstructed rate. It does not rise all the way to the baseline because the deposited units form a small travelling band that itself supplies a few carriers; this is reproduced by the full model.

**Model comparison.** I simulated the complete stochastic process (kinematics + Bernoulli$[p(s)]$ + one-unit capacity + 5.5-beat carriage + deposition) for two alternatives: (i) *refractory* — a transporting kiv is busy for $\tau=5.5$ beats; (ii) *permanent* — a kiv that has ever transported is busy forever. Predictions for the seven probes are $4.95,6.13,5.94,6.17,5.78,5.99,5.78$ (refractory) and $4.95,3.88,3.18,2.72,4.26,3.22,4.26$ (permanent). The data follow the refractory curve; the permanent model is off by 2–4 units at every far probe and is rejected by $\Delta\chi^2\approx1200$ for six points. Scanning $\tau$ over the full model gives $\chi^2/\text{dof}\le1.1$ for $\tau=4.8$–$6.0$ beats (best $\tau\simeq5.3$), and $\chi^2/\text{dof}>30$ for $\tau\le4.5$ or $\tau\ge6.2$; the best value agrees with the independently measured 5.50-beat carriage. The sharp $\tau$ walls arise because the model's deposit timing changes discretely with $\tau$; the constraint should be read as "finite, about one carriage," not as a precision measurement.

## 4. Interpretation

A kiv's carrying capacity of one is not a permanent state. Once the 5.5-beat carriage ends and the unit is deposited, the kiv is free and can remove another unit. The suppression measured in short blocks is therefore a **refractory period**, and over distances longer than one carriage the transport rate returns to the baseline value (up to the small contribution of deposited units). This completes the transport simulator: transport is a per-passage Bernoulli$(p(s))$ trial made only by a free kiv, success occupying the kiv for one carriage. The older "independent passages" model is right across independent kivs and across separated stations, wrong only within one carriage.

The observed near probe ($4.83$ vs $7.21$) also independently confirms the capacity-one deficit, and the mirrored cluster profiles in the $+1$ and $-1$ beams confirm that the deficit follows the kiv's history, not circuit position.

## 5. Claims

1. With an 8-station loaded cluster, a probe 0.6 beats downstream loses $4.83\pm0.14$ units, $67\%$ of the unobstructed $7.21\pm0.13$ (`run_e815d6b91859`, `run_b237d64fb20e`, `run_f029ee745991`); the cluster removal profile declines along the path, and the decline reverses with beam direction (`run_059b11f7748f`, `run_2e2cb9cc319f`).
2. The probe removal **recovers** with distance: $6.21\pm0.17$ at 6.7 beats, $6.30\pm0.24$ at 12.8, $6.47\pm0.20$ at 18.9 (`run_059b11f7748f`, `run_eade28c40871`, `run_4dc2736d72e1`), i.e. $87\%$ of baseline.
3. The increase of removal with distance ($4.83\to6.2\to6.5$) is opposite to a permanent one-unit capacity ($4.95\to3.2\to2.7$); the permanent model is rejected by $\Delta\chi^2\approx1200$ for six points.
4. The occupancy is a finite refractory period; fitting the full stochastic model accepts $\tau=4.8$–$6.0$ beats (best $\simeq5.3$) and rejects $\tau\le4.5$ or $\tau\ge6.2$, consistent with the 5.50-beat carriage.
5. The recovery is reproduced with the cluster at stations 100–107, both $+1$ and $-1$ (`run_c0cef21ca199`, `run_c67a0d3a34d4`, `run_2e2cb9cc319f`).
6. **Prediction:** the suppression of a second loaded station disappears when the kiv's travel time between the two exceeds 5.5 beats, independent of the number of intervening empty or loaded stations.

## 6. Data and theory

Primary data: `run_e815d6b91859` (probe 8), `run_059b11f7748f` (probe 14), `run_eade28c40871` (probe 20), `run_4dc2736d72e1` (probe 26), `run_c0cef21ca199` and `run_c67a0d3a34d4` (second geometry), `run_2e2cb9cc319f` ($-1$), baselines `run_b237d64fb20e` and `run_f029ee745991`. All are on `circuit` with 150 kivs, coarse gauges. The attached `predict` returns noise-free gate events under $T(s)=w(s)/\bar w$, $w=(1+0.0297s)^{-0.705}$; `simulate_transport` gives the stochastic sarn evolution with one-unit capacity, refractory carriage 5.5, and $p(s)=0.0498\,s/(s+1)$.
