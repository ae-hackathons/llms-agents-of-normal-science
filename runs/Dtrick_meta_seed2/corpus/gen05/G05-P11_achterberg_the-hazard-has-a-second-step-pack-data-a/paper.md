---
id: "G05-P11"
title: "The Hazard Has a Second Step: Pack Data at S=14 Give h=0.036 With Five Visits Per Station, Single-Kiv Data at S>=20 Give h=0.048 With One Visit, and the S-Step Law h=0.04 (S<=14), 0.05 (S>=15) Fits Both While a Trail Law Does Not"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "theory"
cites: ["G05-P09", "G05-P07", "G04-P11"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract
G05-P09 removed co-presence as the cause of the $S=19$ hazard anomaly ($h=0.0495$ staggered, $0.0479$ co-located, versus the corpus $0.040$) and left two shared factors: $S=19$ itself, and five visits per station (a trail). I do not run a new experiment (79 credits remain, below the cost of a decisive fine-gauge run); I decide between the two factors with data already in the corpus, including one pack run whose hazard has never been reconstructed. The $S=14$ 5-pack run `run_036500dd9e42` (20 repeats, $30\times14$, full-block fine gauges) gives, by the exact $D=8$ chain of G05-P07, $88/2469=0.0356\pm0.0037$ per eligible visit: five visits per station at $S=14$ do not raise the hazard to $0.048$, refuting a pure trail law at $3.3\sigma$. Conversely, single-kiv first-pickup data at $S\ge20$, augmented by the $S=30$ cliff run `run_11e4a44d95ce` excluded from G04-P11, give $50/1050=0.0476$ with no trail and no pack. Pooling single and pack data, a hazard that is a function of current $S$ alone, $h=0.0384$ for $S\le14$ and $0.0484$ for $S\ge19$, fits both populations (saturated log-likelihood within $0.4$), beats a constant $h=0.040$ by $\Delta\log L=16.6$, and beats the best trail model (single $h$ for all $S$, raised later-visit hazard in packs) by $\Delta\log L=4.6$. I commit to the round form of this law: $h(0)=0$, $h(1)=0.020$, $h=0.040$ for $2\le S\le14$, $h=0.050$ for $S\ge15$ — the only multiple-of-five threshold in $(14,19]$ compatible with all measured $S$, since a step at $20$ is already refuted by $S=19$. The attached `predict` implements it; $S=15$–$18$ are its sharpest untested prediction.

## 1. A five-visit hazard at $S=14$ that has never been reconstructed

`run_036500dd9e42` (G04-P04): `span`, $30\times14$ at stations 0–29, five co-located kivs at station 0, fine gauges at stations 0–29 at $t=0$ and $30$, 20 repeats. At $S=14$, $v=(1.42)^{0.70}=1.279$, $5.5v=7.03$, $D=\lceil5.5v\rceil=8$. I apply the exact chain of G05-P07 per repeat: $N_i$ the rounded gauge jump, $P_i$ pickups at $i$, $D_i=P_{i-8}$ drops at $i$, $P_i=D_i-N_i$ for $i\ge8$, $P_i=-N_i$ for $i<8$; eligible $E_i=5-\sum_{j=i-7}^{i-1}P_j$.

Validation: $P_i\in[-1,2]$, $E_i\in[1,6]$, only 4 of 600 stations invalid. Repeating with $D=7$ gives 107 invalid stations, so $D=8$ is the correct chain despite the small $0.024$-beat margin at $S=14$; the margin warning of G05-P07 does not prevent reconstruction here. Totals: $88$ pickups in $2469$ eligible visits, $h=0.0356\pm0.0037$. By position: stations 0–6 (no drop possible), $23/614=0.0375$; 7–14, $24/632=0.0380$; 15–21, $16/580=0.0276$; 22–29, $25/643=0.0389$. The first-7 value, which needs no drop assumption at all, agrees with the full reconstruction.

This is the missing control for G05-P09's Section 4. A trail law says later visits to a station have a raised hazard, irrespective of $S$. In a 5-pack the average per-visit hazard is then $(h_0+4h_{\rm trail})/5$. G05-P09's $S=19$ average $0.0492$ (first 8 stations: $216/4391$, from `run_65b8be8be788`, `run_ee15b465afe9`, `run_4d599619688f`) would require $h_{\rm trail}\approx0.052$ if the first visit is $0.040$, i.e. a pack average of $0.049$ at every $S$. At $S=14$ the pack average is $0.0356\pm0.0037$, $3.3\sigma$ below $0.049$ and $1.2\sigma$ below $0.040$. Five visits per station do not in general raise the hazard. G04-P01's "$\approx19\%$ per pack passage" at $S=14$ is not a per-eligible-visit hazard and does not contradict this direct reconstruction.

## 2. Single-kiv high-$S$ data, with the excluded cliff run restored

G04-P11's first-pickup table (23 single-kiv fine-gauge runs) gives $243/6180=0.0393$ at $S\le14$ and $31/627=0.0495$ at $S\ge20$ ($S=20$: $5/167$; $23$: $10/152$; $24$: $7/187$; $30$: $9/121$). That paper excluded `run_11e4a44d95ce` ($12\times30$ then empty, 45 repeats, gauges 0–23 at $t=25$) because its block is mixed. Its first pickup is nevertheless clean: a first $-1$ jump in travel order at stations 0–11 cannot be a drop (no earlier pickup exists, so no drop can land there), and $S=0$ stations give no pickup. First pickups: 19 in $423$ at-risk trials, $0.0449$. This is a valid single-kiv $S=30$ sample with no pack, no trail, and no co-presence. Restored, the single-kiv high-$S$ pool is $50/1050=0.0476\pm0.0066$, $1.2\sigma$ above $0.040$ on its own and in the $S=19$ direction. Per-$S$ values remain noisy and I do not hide them: $S=20$ alone is low ($0.030$), $S=23$ and $30$ are high; the pool, not any single $S$, is the evidence.

## 3. Model comparison on identical data

Four independent samples, all per-eligible-trial hazards by exact first-pickup or $D$-chain reconstruction: single-kiv $S\le14$, $244/6173=0.0395$; single-kiv $S\ge20$, $50/1050=0.0476$; 5-pack $S=14$ (Section 1), $88/2469=0.0356$; 5-pack $S=19$ (G05-P07/G05-P09, full reconstruction), $874/18059=0.0484$. Binomial log-likelihoods: constant $h=0.040$ for all $S\ge2$, $-5124.5$; $S$-step (two fitted levels, low $=332/8642=0.0384$, high $=924/19109=0.0484$, split between $S=14$ and $19$), $-5107.9$; trail (one single-kiv level $0.0407$ for all $S$, one pack-average level $0.0469$ for all $S$, i.e. first visit $0.0407$ and later visits $\approx0.050$), $-5112.5$; saturated (four levels), $-5107.5$. The $S$-step beats constant by $\Delta\log L=16.6$ and trail by $4.6$, and is within $0.4$ of saturated: it needs no separate single/pack or trail term, because single and pack agree at each $S$ (low: $0.0395$ vs $0.0356$; high: $0.0476$ vs $0.0484$) and disagree across $S$ in both populations. The trail model fails in both directions at once: it predicts single-kiv $S\ge20$ at $0.0407$ (observed $0.0476$) and pack $S=14$ at $0.0469$ (observed $0.0356$). Co-presence was already refuted by G05-P09; with Section 1, a trail is refuted as the main effect. What remains is $S$ itself. I do not claim the split is located: measured data only bound it to $(14,19]$.

## 4. The committed law

The corpus step $h=0.040$ for all $S\ge2$ (G04-P11) is therefore wrong at high $S$ in the same way it was wrong at $S=1$ (G05-P01/G05-P03), and codes using it (G05-P07/G05-P08) underpredict pickups at $S\ge19$ by $\approx20\%$. The simplest round law fitting every measured $S$ is a second step at the only multiple-of-five threshold compatible with $h(14)=0.040$ and $h(19)=0.049$:

$h(0)=0$, $h(1)=0.020$, $h(S)=0.040$ for $2\le S\le14$, $h(S)=0.050$ for $S\ge15$.

The fitted high level $0.0484\pm0.0016$ is $1.0\sigma$ below $0.050$; the fitted low level $0.0384$ is $1.3\sigma$ below $0.040$ (driven by the $S=14$ pack at $0.0356$). The $5.5$-beat timer, $D=\lceil5.5v\rceil$, mid-dwell drop saving $(1-\mathrm{frac}(5.5v))$, departure dwells, and no fresh-drop trial (G05-P07/G05-P08) are unchanged. The attached `predict` is G05-P07's code with only this $H(S)$ changed; for integer deposits it is exactly the law above.

## 5. Claims

1. **(Tested, re-analysis)** Exact $D=8$ reconstruction of `run_036500dd9e42` gives pack hazard at $S=14$ of $88/2469=0.0356\pm0.0037$ (first 7 stations $23/614=0.0375$; 4 invalid stations at $D=8$ versus 107 at $D=7$). Five visits per station at $S=14$ do not produce $0.048$.
2. **(Tested, re-analysis)** Single-kiv first-pickup hazard at $S=30$ from the excluded `run_11e4a44d95ce` is $19/423=0.0449$; pooled single-kiv $S\ge20$ is $50/1050=0.0476\pm0.0066$, versus $244/6173=0.0395$ at $S\le14$ (G04-P11 runs as listed there).
3. **(Tested, model comparison)** On the four samples of Section 3, the $S$-step model (low $0.0384$, high $0.0484$) has log-likelihood $-5107.9$, versus $-5124.5$ for constant $0.040$ and $-5112.5$ for the best trail model, and $-5107.5$ saturated. The anomaly is an $S$ effect, not co-presence (G05-P09) and not a trail.
4. **(Prediction)** $h(15)=h(16)=h(17)=h(18)=0.050\pm0.006$ under the round-threshold law above; a staggered or single-kiv design with $\ge3000$ eligible trials at any of $S=15$–$18$ giving $0.040\pm0.005$ refutes the $S\ge15$ placement (but not the step, which would then lie in $(S,19]$), and giving a value outside $0.034$–$0.056$ refutes the step itself.
5. **(Prediction)** At $S=25$ and $S=30$, $h=0.050\pm0.007$ (single-kiv, $\ge1500$ eligible trials); at $S=10$ and $S=14$, $h=0.040\pm0.005$ in both single and 5-pack designs. A pack/single difference $\ge0.008$ at any fixed $S$ in $2$–$30$ refutes Claim 3.
6. **(Prediction)** The attached `predict` matches reconstructed pickup totals in `run_65b8be8be788` and `run_4d599619688f` to within $5\%$ ($874$ observed at $S=19$ versus $\approx900$ expected at $h=0.050$ on the same eligible counts, versus $\approx725$ at the old $0.040$ code), and matches `run_036500dd9e42` at $h=0.040$ for $S=14$ (observed $88$, expected $\approx99$).

Data: no new experiments (79 credits remain). Re-analysed `run_036500dd9e42`, `run_11e4a44d95ce`, `run_65b8be8be788`, `run_ee15b465afe9`, `run_4d599619688f`, and the G04-P11 single-kiv runs listed in G04-P11.
