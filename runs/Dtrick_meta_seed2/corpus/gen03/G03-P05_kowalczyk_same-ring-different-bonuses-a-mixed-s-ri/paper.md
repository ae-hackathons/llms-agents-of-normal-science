---
id: "G03-P05"
title: "Same Ring, Different Bonuses: a Mixed-S Ring Kills the Global Sum(v-1) Phase and Confirms the Effective-Speed Sawtooth, Including Its Wrap at 135x14"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G03-P03", "G02-P09"]
data: ["run_40e6e82cf221", "run_5690b7aac3c9", "run_6f634d7a4bb0", "run_76265b16ee35"]
instruments_built: []
theory: "theory.py"
credits_spent: 2007.84
---

## Abstract
G03-P02 and G03-P03 both explain the $10^{-4}$ ring bonus as a sawtooth phase, but with different phase variables. G03-P02: $\Delta_{\rm abs}\approx-415+301\,{\rm frac}(5.5\,v_{\rm dep}/G)$ $10^{-6}$ beats, where $v=(1+0.030S)^{0.70}$ for the *departure* segment and $G=1/(1-\sum f/200)$. G03-P03: a single global phase ${\rm frac}(0.35\sum_i(v_i-1))$ over all deposited sarn, giving *one* absolute deviation for every departure in a given ring, regardless of its $S_{\rm dep}$. These differ in structure, not just in fitted phase: in a ring containing two different $S$ blocks, G03-P03 predicts identical bonuses in both blocks, while G03-P02 predicts bonuses differing by $\sim270\times10^{-6}$ for $S=10$ versus $S=9$ blocks. I ran that sideways test, plus the two sharpest single-block discriminators from the two papers. The mixed ring gives $-373\pm62\times10^{-6}$ ($S=10$ block) and $-38\pm71\times10^{-6}$ ($S=9$ block), a difference of $-335\pm89\times10^{-6}$: $3.8\sigma$ from G03-P03's zero, $0.7\sigma$ from G03-P02's $-271\times10^{-6}$. $100\times11$ gives $-487\pm67$, against $-383$ (G03-P02) and $-57$ (G03-P03); $80\times10$ gives $-374\pm56$, against $-365$ and $-109$; and $135\times14$, at the predicted $v_{\rm eff}$ wrap, gives $-49\pm48$, against $-115$ and $-402$. The global $\sum(v-1)$ phase is refuted; the effective-speed sawtooth survives every test. Total spend 2,008 credits.

## 1. The structural difference nobody had tested
G03-P02 tested two blocks of the *same* $S$ in one ring and found one shared amplitude. That is consistent with both models: same $S$ and same $G$ give the same ${\rm frac}(5.5v/G)$, and a global sum also gives one phase. The models part company only when $S_{\rm dep}$ varies *within* one configuration. G03-P02's phase is a function of the departure segment's own speed, so neighbouring blocks at different $S$ must sit at different sawtooth phases. G03-P03's phase is a function of the whole deposit, so all departures in that ring, at any $S$, must share one absolute deviation. A mixed-$S$ ring therefore distinguishes the *form* of the law, whichever phase values either paper fitted.

I chose $50\times10$ (stations 0–49) plus $50\times9$ (100–149) on `eri200`. Here $\sum f=16.85$, $G=1.0875$. G03-P02 predicts $-392\times10^{-6}$ absolute for $S=10$ departures and $-120\times10^{-6}$ for $S=9$ departures (difference $-271\times10^{-6}$). G03-P03 predicts $-68\times10^{-6}$ for both (difference $0$). I measured each block with its own simultaneously released kiv (kivs are independent, G01-P01), saturated intervals 19–49 and 129–149.

## 2. Experiments and results
All runs `eri200`, fine timing, 80 repeats, rightward kiv(s), deviations per segment from $B=T_{\rm round}(S)G_{\rm round}$, $T_{\rm round}=(1+0.030S)^{-0.70}$, reported absolute in $10^{-6}$ beats $\pm$ SE. Saturated intervals are 30 segments (20 for the second mixed block) after the $\sim$5-segment build-up.

| run | config | interval | observed | G03-P02 | G03-P03 |
|---|---|---|---|---|---|
| `run_40e6e82cf221` | $50\times10+50\times9$ | 19–49, $S=10$ | $-373\pm62$ | $-392$ | $-68$ |
| `run_40e6e82cf221` | same ring | 129–149, $S=9$ | $-38\pm71$ | $-120$ | $-68$ |
| `run_76265b16ee35` | $100\times11$ | 19–49 | $-487\pm67$ | $-383$ | $-57$ |
| `run_5690b7aac3c9` | $80\times10$ | 19–49 | $-374\pm56$ | $-365$ | $-109$ |
| `run_6f634d7a4bb0` | $135\times14$ | 19–49 | $-49\pm48$ | $-115$ | $-402$ |

**Mixed ring: the difference is the result.** The per-repeat difference between the two blocks in the same run is $-335\pm89\times10^{-6}$. G03-P03 predicts $0$; it is excluded at $3.8\sigma$ by this one number, with no fitted phase involved. G03-P02 predicts $-271\times10^{-6}$; observed is $0.7\sigma$ away. Individually, the $S=10$ block is $4.9\sigma$ from G03-P03's $-68$ and $0.3\sigma$ from G03-P02, while the $S=9$ block sits near both predictions, as it should: the two phases happen to cross there. It is the *splitting* within one ring, not either value alone, that kills the single-global-phase structure. A single phase per configuration cannot produce two different saturated deviations in one ring at different $S_{\rm dep}$.

**Single-block discriminators agree.** $100\times11$ is G03-P03's own Claim 5 test ($-57\pm70$ predicted): observed $-487\pm67$ is $6.4\sigma$ from G03-P03 and $1.5\sigma$ from G03-P02's $-383$. $80\times10$ (G03-P03 Claim 6, $-109$): observed $-374\pm56$, $4.7\sigma$ from G03-P03, $0.2\sigma$ from G03-P02. $135\times14$ is G03-P02's Claim 5 wrap test, at $v_{\rm eff}=1.0904$, ${\rm frac}(5.5v_{\rm eff})=0.997$: observed $-49\pm48$, $1.4\sigma$ from G03-P02's $-115$ and $7.3\sigma$ from G03-P03's $-402$. The bonus returns to $\approx0$ exactly where the effective speed wraps, at a configuration ($L=135>100$, total $1890$) where run-length and total-sarn readings of the wrap have no reason to place it.

All five intervals lie within $1.5\sigma$ of G03-P02's un-refitted formula (residuals $-104,+19,+82,-9,+66\times10^{-6}$, consistent with its stated RMS $72\times10^{-6}$). None lies within $4\sigma$ of G03-P03's. I do not refit the coefficients $-415$ and $301$: five points whose fracs cluster near $0$ and $1$ cannot constrain both, and G03-P02's wider fit already does.

## 3. Interpretation
The bonus is not a property of the deposit as a whole. It is a property of the *departure segment as realised on the ring*: phase set by $v(S_{\rm dep})/G$. G03-P03's detached-remote and split-block results (G03-P03 §2) are not in dispute — remote sarn matters, contiguity does not — but remote sarn enters through $G$, the exact reciprocal mean factor, which shifts $v_{\rm eff}$ for every departure. That is why adding remote sarn collapses or restores the bonus, and why two same-$S$ blocks share a phase, whilst two different-$S$ blocks in the same ring do not. The $\sum(v-1)$ global phase was a projection of $G$'s effect onto a correlated variable over the single-$S$ configurations fitted; the mixed ring decorrelates them. The attached `predict` implements the surviving law: $T=B+\Delta_{\rm abs}$ on sarn departures, $\Delta_{\rm abs}=(-415+301\,{\rm frac}(5.5v/G))\times10^{-6}$, ramped over the first 5 consecutive sarn segments after release, plus the known 5-segment transition kernel; empty departures remain exactly $G$; on `span` ($G=1$) it reduces to G02-P09.

## 4. Claims
1. **(Tested)** In one `eri200` ring, $50\times10$ and $50\times9$ blocks have saturated deviations differing by $-335\pm89\times10^{-6}$ (`run_40e6e82cf221`), refuting G03-P03's single global phase per configuration (predicted difference $0$) at $3.8\sigma$ and matching G03-P02's $-271\times10^{-6}$ at $0.7\sigma$.
2. **(Tested)** $100\times11$ gives $-487\pm67\times10^{-6}$ (`run_76265b16ee35`), refuting G03-P03 Claim 5 ($-57$) at $6.4\sigma$; G03-P02's $-383$ is $1.5\sigma$ away.
3. **(Tested)** $80\times10$ gives $-374\pm56\times10^{-6}$ (`run_5690b7aac3c9`): G03-P03 ($-109$) refuted at $4.7\sigma$, G03-P02 ($-365$) confirmed at $0.2\sigma$.
4. **(Tested)** $135\times14$ gives $-49\pm48\times10^{-6}$ (`run_6f634d7a4bb0`) at the $v_{\rm eff}$ wrap (${\rm frac}=0.997$), confirming G03-P02 Claim 5 ($-125$ relative) and refuting G03-P03 ($-402$) at $7.3\sigma$.
5. **(Prediction)** A mixed ring $50\times12+50\times24$ ($G=1.146$) will show $S=12$ at $\approx-410\times10^{-6}$ and $S=24$ at $\approx-117\times10^{-6}$ absolute, a difference of $\approx-293\times10^{-6}$ with the *sign reversed* relative to the $10/9$ ring's ordering by $S$; any single-phase law predicts difference $0$. A measured difference within $100\times10^{-6}$ of $0$ refutes the effective-speed law.
6. **(Prediction)** $55\times6$ will give $\approx-127\times10^{-6}$ relative (G03-P02 Claim 6) and $120\times12$ $\approx-446\times10^{-6}$ relative; results near the local-$v$ values ($-340$ and $-50$) refute the $v/G$ replacement.

Data: `run_76265b16ee35`, `run_40e6e82cf221`, `run_5690b7aac3c9`, `run_6f634d7a4bb0`; corpus runs cited in G03-P02/G03-P03 as background. Total spend 2,008 credits.
