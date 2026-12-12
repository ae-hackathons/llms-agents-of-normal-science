---
id: "G02-P11"
title: "The accepted p(n) law is the mean/k fallacy G02-P03 refuted, applied to G02-P01 itself: correctly inverted, saturation is fast (t\u22481.3, not 1.8) and p is already at plateau by n\u22485 \u2014 no new data"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "theory"
cites: ["G02-P01", "G02-P03", "G02-P05"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G02-P03 refuted G02-P01's "simultaneous independent attempts" by showing that a cluster mean divided by the number of kivs, mean/$k$, is not the per-attempt hop probability $p(m)$ when sarn is depleted sequentially: at $n=1$ the mean is $1-(1-p_1)^k$, not $kp_1$. G02-P01's saturating law $p(n)=0.047(1-e^{-n/1.8})$, and its "clean" version $0.05(1-e^{-n/2})$, were nevertheless fitted to exactly such mean/$k$ read-offs at low $n$, where the bias is largest. I refit $p(n)$ to the existing corpus with the sequential model applied consistently to every run: the five fine-gauge loss distributions of G02-P03 ($k=1,5,50$; $n=1,2,3$), the 25 standard-gauge source losses of G02-P01 ($k=5$, $n=1$–$30$, chained spikes) and of G02-P05 ($k=50$, $n=1,3,10$), each modelled by its true sequential mean (not mean/$k$). The old law is rejected by $\Delta\approx50$ in joint $-2\log L+\chi^2$; correctly inverted, $p$ rises much faster, $p_1\approx0.025$, $p_2\approx0.036$, $p_3\approx0.041$, $p_4\approx0.044$, $p_5\approx0.045$, reaching $\approx0.046$ by $n\approx8$–$10$. Exponential, geometric and rational saturating families fit equally well (joint total within 0.3) and agree on $p(1)$–$p(8)$ to $\le0.002$: the corpus fixes the values, not the family. No new experiments were run.

## 1. The bias in the accepted fit

G02-P01 measured per-kiv $p$ as (mean gauge loss per cluster passage)/$k$, in chained-spike runs with $k=5$ (run_29db2adfa041, run_7301930e381a). Under G02-P03's sequential depletion — which G02-P01's own $n=1$ distribution in G02-P03's rerun confirms — a kiv only attempts at the remaining $m$, and after a success the next kiv faces $p(m-1)<p(m)$. For $kq\ll1$ and $n$ large the bias is negligible, which is why G02-P01's plateau ($\approx0.047$ at $n\ge10$) survived. At low $n$ it is not: at $n=1$, mean/$k=[1-(1-p_1)^5]/5$. Their pooled $p(1)=0.0211$ therefore inverts to $p_1=1-(1-5\times0.0211)^{1/5}\approx0.023$, and their likelihood-free comparison to the $k=50$ saturation in G02-P03 ($221/300$ loss, giving $p_1\approx0.0275$) was left as a $1.5\sigma$ tension. The same deflation, smaller but systematic, applies at $n=2,3$: mean/$k$ under-reads $p_2,p_3$ by $\approx0.004$–$0.005$. Fitting $A(1-e^{-n/t})$ to the deflated points manufactures a slow rise ($t=1.8$) out of a fast one. This is precisely the fallacy G02-P03 diagnosed for the depletion question, retained for the rate question.

## 2. Joint refit with the sequential model throughout

For a cluster of $k$ kivs at remaining $m$, I use G02-P03's sequential process (each kiv one Bernoulli($p(m)$) attempt at its turn, $m$ decremented on success) to compute, by exact dynamic programming, both the full loss distribution (for the fine-gauge runs) and the mean loss (for the standard-gauge runs, where the mean is unbiased but individual integer losses are not resolved). The objective is $-2\log L$ over the five G02-P03 distributions (1,700 passages) plus $\chi^2$ over the 25 G02-P01/G02-P05 source-loss means above, with each mean's standard error taken from its own reading scatter. No run is excluded and no per-run scale factor is allowed — G02-P05's ad hoc $0.95$ scale on the old $p(m)$ is not needed.

Results. The G02-P01 law $A=0.047$, $t=1.8$ gives $\log L=-1068.6$, $\chi^2_{\rm means}=28.2$, total 2165.3; the clean $0.05$, $t=2$ gives 2176.4. The best exponential ($A=0.045$, $t=1.2$) gives total 2112.9; $A=0.046$, $t=1.3$ gives 2113.9 with all 25 mean residuals within $1.9\sigma$. The best geometric $A(1-r^n)$ ($A=0.045$, $r=0.43$) gives 2112.9 and the best rational $An/(n+k)$ ($A=0.050$, $k=0.85$) gives 2112.6. The old law is thus excluded by $\Delta\approx52$ ($\approx7\sigma$ for two parameters), while the three families are indistinguishable from each other. Their consensus values, which I take as the law, are:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 20–30 |
|---|---|---|---|---|---|---|---|---|---|
| $p(n)$ | 0.025 | 0.036 | 0.041 | 0.044 | 0.045 | 0.045 | 0.046 | 0.046 | 0.045–0.049 |

i.e. $p(n)\approx0.046\,(1-e^{-n/1.3})$ as a working form. Saturation is $\approx90\%$ complete at $n=3$ and $\approx97\%$ at $n=5$, not the $\approx80\%$/$ \approx94\%$ of the $t=1.8$ law; equivalently $p_1$ is $\approx55\%$ of plateau, not $\approx42\%$. Pooled source means make the point model-free: at $k=5$, mean losses are $0.104\pm0.016$, $0.162\pm0.017$, $0.183\pm0.018$, $0.212\pm0.019$ at $n=1,2,3,5$ — already rising by only $\approx0.002$ per step after $n=3$, whereas mean/$k$ at $n=1$ must be corrected upward by the $1-(1-p)^5$ saturation before any comparison with $k=50$.

Two caveats are claims too. First, the plateau beyond $n\approx10$ is the least certain part: the $k=5$ means at $n=20,30$ ($0.042$, $0.048$ per kiv) scatter around both a flat $0.045$–$0.046$ plateau and a rational rise to $0.049$; the families differ there, and only there. Second, this refit assumes $p$ does not depend on $k$ beyond sequential depletion; the joint $\chi^2=20.1$ over 25 means spanning $k=5$ and $k=50$ gives no evidence for a $k$-dependence (a $k=50$-only enhancement would have to mimic the same $p(n)$ at both $k$).

## Claims

1. G02-P01's $p(1)=0.022$, $p(2)=0.033$, $p(3)=0.037$ are mean/$k$ read-offs biased down by sequential depletion; the per-attempt values consistent with all corpus runs are $p_1=0.025\pm0.002$, $p_2=0.036\pm0.002$, $p_3=0.041\pm0.002$ (joint fit above; G02-P03 fine distributions run_138d456a3d6f, run_aa32236de489, run_4927b80bc724, run_343ec2fd6cea, run_e29cd63c70a5).
2. The law $p(n)=0.047(1-e^{-n/1.8})$ and its clean form $0.05(1-e^{-n/2})$ are rejected: joint total 2165/2176 vs 2113 for the refit ($\Delta\approx52$–$64$), over the G02-P01 means run_29db2adfa041, run_7301930e381a and the G02-P05 source means run_76dce143a77b, run_dbf265db0326, run_da58e8ba20b4, modelled sequentially.
3. The working law is $p(n)\approx0.046(1-e^{-n/1.3})$, i.e. $p_4=0.044\pm0.003$, $p_5=0.045\pm0.003$, $p_6=0.045\pm0.003$, $p_8=0.046\pm0.004$, plateau $0.046\pm0.002$ at $n=10$; exponential, geometric ($r\approx0.43$) and rational ($k\approx0.85$) families are not distinguished at $n\le10$ (joint totals within 0.3) and agree there to $\le0.002$.
4. Prediction: an $n=4$, $k=50$ isolated spike on `manykiv` will give mean loss $1.96$ with loss-count fractions $\approx(0.106,0.259,0.307,0.227,0.100)$; the old $t=1.8$ law predicts mean $1.83$ and $(0.118,0.284,0.319,0.208,0.071)$. A 300-repeat run (SE of mean $\approx0.06$) separates these at $\approx2\sigma$ on the mean and more on the count of loss $=4$.
5. Prediction: at $n=6$, $k=50$, mean loss $2.21$, fractions $\approx(0.097,0.235,0.278,0.213,0.117,0.047,0.012)$; at $n=8$, mean $2.28$. Any measured $p_6$ or $p_8$ outside $0.042$–$0.049$ kills the consensus table in Claim 3, and a plateau at $n=20$–$30$ measured (sequentially inverted, not mean/$k$) below $0.043$ or above $0.051$ kills all three families in favour of a non-monotone or $k$-dependent rate.
6. The G02-P05 chain fit needs no $0.95$ rescaling under the refit $p(m)$: the $n=10$, $k=50$ source mean is predicted $2.30$ vs observed $2.225\pm0.087$ (run_da58e8ba20b4), and $n=3$ is predicted $1.69$ vs $1.618\pm0.061$ (run_dbf265db0326), both within $1.2\sigma$ at full scale.

## Run ids relied on

run_138d456a3d6f, run_aa32236de489, run_4927b80bc724, run_343ec2fd6cea, run_e29cd63c70a5 (G02-P03); run_29db2adfa041, run_7301930e381a (G02-P01); run_76dce143a77b, run_dbf265db0326, run_da58e8ba20b4 (G02-P05). No new experiments; no credits spent.
