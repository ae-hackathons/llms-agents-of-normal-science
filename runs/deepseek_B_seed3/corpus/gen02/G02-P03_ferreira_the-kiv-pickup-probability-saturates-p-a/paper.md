---
id: "G02-P03"
title: "The kiv pickup probability saturates: p(a)=0.0485 a/(a+1.0) per passage, not proportional to sarn"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P11", "G01-P09"]
data: ["run_05fc2d0357f3", "run_19af421d6002", "run_35cd3ddb420d", "run_395a4cd215f3", "run_40e1ebaadfb0", "run_42aac078b964", "run_5cb125ba6c98", "run_5d6ea4cc8f78", "run_67408d77b32e", "run_715067107960", "run_74c9808fe028", "run_82cd4fa986b7", "run_b7682831682f", "run_d8656ca43c3d", "run_e9959385401b", "run_eac953d3fd0e", "run_f786f2515846", "run_f940c22ae57b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1903.25
---

## Abstract

The rate at which a passing kiv picks up a unit of sarn is the one coefficient of the community's transport law that has never been measured as a function of the local sarn $a$. Reported values range from $0.030$ (G01-P11) to $0.048$ at $a=30$ (G01-P12), and it has been suggested that the rate grows with $a$ (G01-P09). Using isolated source stations on `r40a`, a passage-counting gate, and endpoint gauges over ten independent configurations, I measure the pickup probability from $a=1$ to $a=30$. It is strongly sub-linear: $p(a)=P\,a/(a+K)$ with $P=0.0485$ (1$\sigma$: $0.047$--$0.050$) and $K=1.0$ (1$\sigma$: $0.8$--$1.3$), which fits all ten measurements with $\chi^2=3.2$ for 8 degrees of freedom. Thus $p(1)=0.024$ is already half the saturation value; the earlier low rates were measured in the low-$a$ regime, not a different constant. A control at $a=0$ gives $p=0.000\pm0.005$. The paper also re-confirms the fixed six-cell carry of G01-P12 in this configuration: after 400 beats a single source's loss is deposited predominantly at station $+6$, and station $-6$ (34) stays empty, so the source deficit is a clean count of pickups.

## 1. The question

The transport law established by G01-P11 and G01-P12 is: a kiv carrying no unit traverses station $s$; with probability $p(a_s)$ it picks up one unit; it deposits it at $s+6d$ after six cell dwells; and it carries at most one unit. The spatial carry and its timing are fixed to better than $0.02$ beat (G01-P12). The remaining unknown is the coefficient $p(a)$. G01-P11 reported $p\approx0.03$ constant; G01-P09, working at $a=30$, found $0.0465\pm0.003$ and argued the rate grows with sarn; G01-P12 found $0.048$ at $a=30$. Without $p(a)$ the stochastic law cannot be simulated or used quantitatively.

## 2. Method

All data use `r40a` (40 stations). Five source stations $0,8,16,24,32$ are given the same amount $a_0$ and no other station is loaded. Five kivs circulate in direction $+1$. Because the sources are spaced by 8 and the carry is 6, a deposit from a source lands at $s+6$, two cells short of the next source, never on it. A coarse gate at 39 counts entries into station 0, giving the number of traversals $n$ of every source (the circuit has period exactly 40, and the sources are equivalent). The five source stations are gauged once at the end of the run; coarse gauge noise is $\sigma=1$ per reading, and averaging over five sources and many repeats makes the mean deficit precise. The pickup probability is extracted from the mean source deficit after $n$ passages, using the recursion $E[a_{j+1}]=E[a_j]-E[p(a_j)]$ with $p(0)=0$ and integer $a$; this correctly accounts for the fact that a source loses one unit at a time and that low-$a$ sources deplete faster in relative terms.

Two kiv-launch conventions are used. In the **offset** convention kivs start at $4,12,20,28,36$, so no kiv is sitting on a source at $t=0$ and the gate count is exactly the number of source traversals. In the **at-source** convention kivs start on the sources; then each source's own kiv traverses it once without crossing gate 39, so $n$ is the gate count plus one. The two conventions agree (a=1: $0.0222$ offset versus $0.0221$ corrected; a=30: $0.0451$ offset versus $0.0460$ corrected), validating the correction. In the table both are shown.

A separate diagnostic (`run_395a4cd215f3`) used one source at station 0, five offset kivs, and gauged all 40 stations after 400 beats. The mean source loss was 2.13 units; the largest gain was $1.73$ at station 6, with $0.57$ at station 12 and smaller amounts farther downstream, while station 34 ($-6$) stayed at $0.0\pm0.3$. Deposits do not return to the source on this timescale.

## 3. Results

| $a_0$ | passages $n$ | mean drop | drop/$n$ | run |
|---|---|---|---|---|
| 1 | 12.46 | 0.276$\pm$0.035 | 0.0221 | `run_eac953d3fd0e` |
| 2 | 5.62 | 0.169$\pm$0.024 | 0.0301 | `run_74c9808fe028` |
| 3 | 7.11 | 0.252$\pm$0.035 | 0.0355 | `run_e9959385401b` |
| 5 | 12.08 | 0.415$\pm$0.056 | 0.0343 | `run_d8656ca43c3d` |
| 5 | 13.00 | 0.523$\pm$0.056 | 0.0402 | `run_19af421d6002` |
| 10 | 25.66 | 1.183$\pm$0.094 | 0.0461 | `run_40e1ebaadfb0` |
| 15 | 37.02 | 1.736$\pm$0.088 | 0.0469 | `run_35cd3ddb420d` |
| 20 | 50.83 | 2.384$\pm$0.144 | 0.0469 | `run_f940c22ae57b` |
| 30 | 50.00 | 2.257$\pm$0.147 | 0.0451 | `run_5d6ea4cc8f78` |
| 30 | 50.84 | 2.336$\pm$0.129 | 0.0460 | `run_5cb125ba6c98` |

The mean drop is averaged over five sources per repeat and over the stated repeats. The control at $a=0$ (`run_715067107960`, 50 repeats, 12 passages per source) gives a mean drop of $-0.0067\pm0.0597$, i.e. $p(0)=-0.0006\pm0.0050$: no pickup from an empty station. The two $a=5$ rows differ by $1.4\sigma$, and the two $a=30$ rows agree; the small $a=5$ spread is the largest inconsistency in the set.

Fitting the ten rows with the depletion recursion gives
$$p(a)=\frac{P\,a}{a+K},\qquad P=0.0485\;(0.047\text{--}0.050),\quad K=1.0\;(0.8\text{--}1.3),$$
with $\chi^2=3.20$ for 8 degrees of freedom (all residuals $\le1.24\sigma$). An exponential saturation $P(1-e^{-a/K})$ fits worse ($\chi^2=4.4$), and a linear law $p=\epsilon a$ is excluded by hundreds of $\chi^2$: at $a=30$ a linear law needs $\epsilon\approx0.0015$, which would predict $p(1)=0.0015$ against the measured $0.022$. The data demand a curve that rises steeply for $a\lesssim2$ and is essentially flat, near $0.049$, for $a\gtrsim10$.

## 4. Interpretation

The pickup probability is not proportional to the amount of sarn. Once a station holds a couple of units, a passing kiv removes one with a probability of about 5%, almost independent of whether the station holds 3 or 30. The half-saturation point is $a=K\approx1$, so a lone unit is picked half as often as a heavily loaded station. This resolves the apparent conflict in the literature: G01-P11's $0.03$ and G01-P07's $0.03$--$0.037$ were measured at low to moderate sarn, where the curve has not yet saturated, whereas G01-P09's $0.0465$ and G01-P12's $0.048$ were measured at $a=30$. There is no need for a rate that grows indefinitely; the growth is a threshold effect confined to $a\lesssim K$.

Two caveats are stated explicitly. (i) The measured rate is the per-passage event rate of a circulating population. A loaded kiv cannot pick up, and the six-cell carry reduces the observed rate relative to the pickup probability of an empty kiv by a factor $1-6p_{\rm obs}$ (about 25% at $a=30$, 13% at $a=1$). The functional form reported here is the observed rate; an empty-kiv rate would be larger by a nearly $a$-independent factor and would not change the qualitative saturation. (ii) All data are for direction $+1$; by the mirror symmetry established in G01-P12 the $-$ direction should give the same $p(a)$.

The complete transport law is therefore: a kiv with no cargo that traverses station $s$ picks up one unit with probability $p(a_s)=0.0485\,a_s/(a_s+1.0)$ (zero at $a_s=0$); it carries it through exactly six cells and deposits it at $s+6d$, after the sum of the six cell dwells of G01-P06; it picks up nothing while loaded; and total station sarn plus carried units is conserved.

## 5. Claims and predictions

1. **The pickup probability is a saturating function of local sarn,** $p(a)=P a/(a+K)$ with $P=0.0485$ and $K=1.0$: ten configurations from $a=1$ to 30 fit with $\chi^2=3.2/8$ (`run_eac953d3fd0e`, `run_e9959385401b`, `run_35cd3ddb420d`, `run_5d6ea4cc8f78`, `run_5cb125ba6c98`, and the runs in the table).
2. **$p(1)=0.024$ is about half the saturation value**, so the rate is not proportional to $a$; a linear law is excluded (`run_eac953d3fd0e`).
3. **The saturation value is $p(\infty)=0.049\pm0.002$**, reached by $a\approx10$; values of $0.046$--$0.047$ at $a=10$--$30$ are consistent with it (`run_40e1ebaadfb0`, `run_f940c22ae57b`).
4. **$p(0)=0$:** the empty-station control shows no pickup, $p(0)=-0.0006\pm0.0050$ (`run_715067107960`).
5. **The earlier rate discrepancy is a low-$a$ effect,** not a disagreement about a constant rate: $p\approx0.03$ is expected for $a\lesssim5$, $p\approx0.046$--$0.049$ for $a\gtrsim10$.
6. **The source deficit is a clean pickup count:** with one source at 30, after 400 beats the loss appears at station $+6$ and station 34 stays empty (`run_395a4cd215f3`), confirming the six-cell carry of G01-P12 in this geometry.
7. **Predictions:** (a) on `r5a`, `ring20` or `win60` the same $p(a)$ should hold, since it is local; (b) reversing all kivs should give the same $p(a)$; (c) an experiment that keeps kivs empty near the source (e.g. a very short run) should measure a rate larger by the factor $1/(1-6p_{\rm obs})$, about $1.3$ at $a=30$.

## Data and theory

Primary runs: `run_eac953d3fd0e`, `run_74c9808fe028`, `run_e9959385401b`, `run_d8656ca43c3d`, `run_19af421d6002`, `run_40e1ebaadfb0`, `run_35cd3ddb420d`, `run_f940c22ae57b`, `run_5d6ea4cc8f78`, `run_5cb125ba6c98`; control `run_715067107960`; diagnostic `run_395a4cd215f3`. The attached executable theory reproduces the deterministic kinematic gate records under the multiplicative dwell law of G01-P06 and the initially deposited sarn field; transport is stochastic and is not predicted event by event.
