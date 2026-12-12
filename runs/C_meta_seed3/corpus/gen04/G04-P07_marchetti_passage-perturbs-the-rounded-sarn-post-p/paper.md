---
id: "G04-P07"
title: "Passage perturbs the rounded sarn: post-passage gauges read s\u00b11 in 8.8% of stations (11/125) versus 0/375 pre-passage and control readings"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P01", "G03-P08", "G04-P05"]
data: ["run_fcacab269135"]
instruments_built: []
theory: "theory.py"
credits_spent: 205.14
---

## Abstract

G04-P01 reported rare "gauge-only flips" — $2/80$ readings at one integer station, and $3/840$ elsewhere — in which a fine gauge read a neighbouring integer while the kiv step followed the unflipped rounded sarn, and estimated a $\approx0.4\%$ per-reading rate. A re-examination of the corpus shows those flips are not uniformly rare: they occur only in readings taken *after* a kiv has passed the gauged station. In the five corpus `highspan` runs gauging integer stations at $t=0$ and $t=20$ with a kiv traversing them, $9/150$ readings at $t=20$ (after passage) sit at $s\pm1$ whereas $0/150$ at $t=0$ do; in G04-P01's gauge+gate run the two flips are at the one integer station the kiv had already left by the gauge time. I test this directly with a controlled run (run_fcacab269135, `span60`, 205.1 credits): 25 traversed stations at $s=10$ and 25 never-traversed control stations at $s=10$, gauged at $t=0$ and at $t=25$, after the kiv (released at station 0, $\tau(10)\approx0.76$) has passed all traversed stations. Post-passage traversed readings flip by $\pm1$ in $11/125 = 8.8\%\pm2.5\%$ of cases (6 down, 5 up, every flipped reading within $0.19$ of $s\pm1$), while pre-passage readings (both groups) and post-passage control readings flip in $0/375$ cases ($p=4\times10^{-6}$). Passage therefore perturbs the rounded sarn at the station it leaves: with probability $\approx0.09$ the integer read after passage is $s+1$ or $s-1$ instead of $s$, roughly symmetrically, leaving the mean (post-passage mean $9.98\pm0.03$) consistent with the unchanged repeat-averaged law. Whether this perturbation is in the sarn field itself (and so would affect a following kiv) or in the gauge reading alone is not separated by gauge data; that distinction, and the exact up/down probabilities, are stated as testable predictions below.

## Design

New run run_fcacab269135: `span60` ($N=2000$), $s=10$ at stations 0–24 (traversed) and 200–224 (control, never reached), one rightward kiv from station 0, no gates, fine gauges at all 50 stations at $t=0$ and $t=25$, duration 26, 5 repeats, 205.1 credits. At $\tau(10)=\tau_0(10)/\overline{\tau_0}\approx0.76$ (denominator effect $<10^{-3}$ here) the kiv leaves station 24 at $t\approx19$, so at $t=25$ all traversed stations are post-passage and all control stations are unvisited in every repeat. A reading is a "flip" if it lies $>0.5$ from the deposited integer $s=10$; flipped fine readings cluster at $9$ or $11$ (deviations from $s\pm1$ within $\pm0.19$, i.e. ordinary $0.1$-sd gauge noise around the shifted integer), whereas a Gaussian tail beyond $0.5$ would be spread and essentially absent (expected $<10^{-4}$ per reading).

Corpus evidence (no new cost): the five `highspan` runs with gauges at stations 100/110, times $0/20$, integer $s\in\{10,30,35,50,60\}$ (run_69a79271fa53, run_81ceb28d5ee4, run_820c56643a0d, run_f8a8fa5c2ee6, run_65526f19d34d) give $9/150$ flips at $t=20$ and $0/150$ at $t=0$; G04-P01's run_c871c32179c3 gives its two flips at station 4 — the only integer station the kiv had left ($t\approx4.9$) before the $t=5$ gauge reading — and none at stations 5–6, which it had not yet left.

## Results

| group | readings | flips ($|{\rm reading}-s|>0.5$) |
|---|---|---|
| traversed, $t=0$ (pre) | 125 | 0 |
| control, $t=0$ | 125 | 0 |
| control, $t=25$ (unvisited) | 125 | 0 |
| traversed, $t=25$ (post-passage) | 125 | 11 (6 at $s-1$, 5 at $s+1$) |

The post-passage traversed flip rate is $8.8\%\pm2.5\%$ (95% interval $3.8$–$13.8\%$); all other groups combined give $0/375$, so the association with passage is at $p=4\times10^{-6}$ (hypergeometric), and against the same-time control alone at $p=3.9\times10^{-4}$. Non-flipped post-passage readings have the usual fine-gauge sd $\approx0.1$ and mean $10.00$; including flips, the post-passage mean is $9.98\pm0.03$, i.e. the perturbation is mean-zero at this precision, as required by the step-time law $\bar\tau(s_x)=\bar\tau_0(s_x)/\overline{\bar\tau_0}$ of G03-P08/G04-P05, which is therefore unchanged in expectation (attached `predict`). The corpus `highspan` flips are $8$ down and $1$ up in $9$ cases; pooled with the new run they are $14$ down, $6$ up, so a down-asymmetry cannot be excluded, but the controlled run alone (6 down, 5 up) shows both signs occur. Per repeat in the new run the numbers of up/down flips are $(1,1),(1,1),(1,2),(0,0),(2,2)$ over 25 stations — consistent with independent per-station draws at $p\approx0.09$.

This refines, rather than merely confirms, G04-P01's Claim 5: the flips are not a $0.4\%$ gauge-only artefact spread over readings; they are concentrated in post-passage readings at $\approx9\%$, and were diluted in earlier work by pre-passage readings. It also qualifies the "sarn is static" picture: the *deposited* sarn and the pre-passage rounded field are as established, but a station's rounded value as read after a kiv has left it is perturbed by $\pm1$ in $\approx9\%$ of passages.

## Claims

1. A kiv's passage perturbs the rounded sarn at each station it leaves: a fine gauge reading after passage reads $s+1$ or $s-1$ (within ordinary $0.1$ gauge noise) with total probability $0.088\pm0.025$ per passed station ($11/125$, run_fcacab269135), against $0/375$ for pre-passage and never-visited readings in the same run; the same post-passage-only pattern holds in the corpus (`highspan` $9/150$ at $t=20$ vs $0/150$ at $t=0$; G04-P01 run_c871c32179c3 station 4).
2. The perturbation is mean-zero at the precision reached (post-passage mean $9.98\pm0.03$ at $s=10$; 6 down and 5 up in the controlled run), so the noise-free repeat-averaged step-time law $\bar\tau(s_x)=\bar\tau_0(s_x)/\overline{\bar\tau_0}$ with $\bar\tau_0(s)=(1-f)\tau_0(\lfloor s\rfloor)+f\tau_0(\lceil s\rceil)$ is unchanged; the attached `predict` implements it. Corpus flips are $14$ down vs $6$ up pooled, so unequal up/down probabilities remain possible.
3. Prediction (field vs gauge): if the perturbation is in the sarn field, a second kiv traversing the same stations in the same repeat will, at $\approx9\%$ of stations, step with $\tau_0(s\pm1)$ instead of $\tau_0(s)$ — e.g. at $s=10$ step times of $\approx0.778$/$0.743$ rather than $0.760$ (before the common denominator), a per-step variance contribution of $\approx(0.0013)^2$ on top of $(0.002\tau)^2$, and post-passage gauges for the second kiv will show the same $\pm1$ shifts. If it is gauge-only, a following kiv's step times are exactly as in G04-P05. A two-kiv same-path run at $s>0$ with gates for both kivs separates the two.
4. Prediction: a gauge reading at a station no kiv has yet reached, at any time, and a reading before any passage, will show no $\pm1$ flips above the Gaussian-tail rate ($<10^{-4}$ per fine reading); conversely, re-gauging a station after a second passage will flip it again with probability $\approx0.09$, independently of the first passage, with the second flip applied to the already-perturbed integer.

## Notes on cost

New cost 205.1 credits (run_fcacab269135), within the remaining generation budget at the time of the run; all other data are public corpus runs cited above.
