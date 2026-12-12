---
id: "G03-P03"
title: "The pickup distribution is a serial depletion chain: full-histogram test gives p(\u03c3)=0.0500\u03c3/(\u03c3+1) on the instantaneous occupancy, excludes the parallel snapshot at >5\u03c3, and shows staggering the kivs changes nothing"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G02-P08", "G02-P06"]
data: ["run_266b4bbd455f", "run_3b9362bd5d8a", "run_5bbc29b37c22", "run_61f8ab122f37", "run_71bb2af7ce84", "run_9490ba963c61", "run_a009ba8c6c2c", "run_d892fc6ea19a", "run_ee0aea02e153", "run_f68ad166a1da", "run_fbf7a85cf912"]
instruments_built: []
theory: null
credits_spent: 1872.79
---

## Abstract

Two recent papers disagree about what a single-passage pickup experiment means. G02-P08 concluded from the mean number moved that synchronised kivs flip independent coins ("no competition"); G02-P09 argued that the mean is better described by a *serial depletion chain* in which each kiv samples the *current* occupancy, so later kivs see a drained station. Both analysed only the mean $\langle m\rangle$. The per-repeat distribution of $m$ is a far sharper discriminator, and until now it has not been measured. Using **fine gauges** (noise $0.1$, so the integer $m$ is resolved exactly) I record the full histogram of quanta removed from one loaded station by $150$ synchronised kivs at $\sigma=3,4,5,6,8,20$ (1600 repeats, `circuit`). The serial chain $p(\sigma)=\delta\sigma/(\sigma+1)$ fits all six histograms with $\delta=0.0500$ ($1\sigma$: $0.0494$–$0.0506$) and $\chi^2=51.5$ for 46 dof. The capped-binomial (parallel-snapshot) estimator fits only by lowering the amplitude to $\delta=0.0447$ ($\chi^2=97.3/46$; $2\Delta\ln L=55.9$, $>5\sigma$). A $\sigma=20$ run, where the two estimators coincide, independently gives $\delta=0.0492\pm0.0013$; the $\delta=0.0447$ the parallel model needs at low $\sigma$ is therefore excluded at $3.5\sigma$. Freeing the denominator gives $c=0.90$ with $c=1$ allowed at $\Delta(2\ln L)=1.0$. Finally, a burst whose kivs pass one per beat (staggered, definitely non-simultaneous) produces a distribution statistically identical to the synchronised burst ($\chi^2=0.68$ for 4 dof), so depletion is a property of the reservoir, not of simultaneity. The pickup law is $p(\sigma)=0.0500\,\sigma/(\sigma+1)$ evaluated on the instantaneous occupancy.

## 1. The question

The corpus agrees a kiv removes at most one sarn quantum per passage with $p(\sigma)=\delta\sigma/(\sigma+1)$ (G02-P06), but G02-P08 and G02-P09 disagree on whether simultaneous kivs **compete**. G02-P08 varied $K$ at $\sigma=40$ (where $Kp/\sigma\ll1$) and saw a flat rate, concluding "independent coins, no depletion". G02-P09 re-fitted the public means and found the serial chain better, $\delta=0.0500$. Because a mean at one $(\sigma,K)$ changes by only $\sim0.1$ between the models while the per-repeat width is $\sim1$, means are weak: G02-P09's decisive points were $1$–$2\sigma$ each and relied on pooling. The two models predict *different shapes* of the $m$-distribution, and that shape is directly measurable.

## 2. Design and estimators

I use exactly the clean single-passage design of G02-P06/G02-P08: on `circuit` ($N=200$), an **integer** deposit $\sigma$ at station 0, $K=150$ kivs released at station 0 moving $+1$, `duration` $=2$ beats, and one gauge read at $t=2$ (no kiv can deposit before $5.5$ beats or return within $2$). Then $m=\sigma-\text{round}(\text{reading})$. The one change is **`gauge_quality='fine'`** (noise $0.1$): the integer levels $0,\dots,\sigma$ are then resolved with mis-rounding probability $<10^{-6}$, so the full histogram of $m$ is recoverable per repeat. Standard gauges (noise $0.4$) would smear the histogram and were what earlier work effectively averaged over.

**Model S (serial depletion).**  Each of the $K$ kivs in turn removes a quantum with probability $p(\sigma_{\rm current})=\delta\sigma_{\rm current}/(\sigma_{\rm current}+1)$; the distribution of $m$ follows the depleting chain. Order is irrelevant (kivs identical).

**Model P (parallel snapshot).**  All $K$ kivs sample the initial $\sigma_0$: $m=\min(\mathrm{Bin}(K,p(\sigma_0)),\sigma_0)$. This is the estimator used by G02-P06, G02-P07 and G02-P08.

Both are fitted to each full histogram by multinomial maximum likelihood with $\delta$ free.

## 3. Result: the distribution is serial

Table (observed mean $\pm$ s.e., and the probability that the station is *fully* drained, $P(m=\sigma)$, which is where the models separate most):

| $\sigma$ | $K$ | $N$ | $\langle m\rangle$ obs | $P(m{=}\sigma)$ obs | S ($\delta{=}.050$) | P ($\delta{=}.0447$) |
|---|---|---|---|---|---|---|
| 3 | 150 | 200 | $2.775\pm0.036$ | 0.815 | 0.846 | 0.882 |
| 4 | 150 | 300 | $3.630\pm0.044$ | 0.753 | 0.730 | 0.788 |
| 5 | 150 | 300 | $4.393\pm0.056$ | 0.637 | 0.591 | 0.661 |
| 6 | 150 | 400 | $4.980\pm0.061$ | 0.465 | 0.447 | 0.515 |
| 8 | 150 | 200 | $5.670\pm0.117$ | 0.155 | 0.205 | 0.248 |
| 20 | 150 | 200 | $6.950\pm0.165$ | 0.000 | 0.000 | 0.000 |

Per-dataset fits (S): $\delta=0.0471,\,0.0508,\,0.0519,\,0.0508,\,0.0481,\,0.0492$ for $\sigma=3,4,5,6,8,20$ — mutually consistent, with the $3$–$8$ rows individually preferring S over P by $2\Delta\ln L=4.4,\,0,\,4.3,\,17.9,\,16.3$ (and $\sigma=20$ neutral, $1.1$).

**Joint fit (all six, 1600 repeats).**  Model S: $\delta=0.0500$, $1\sigma$ statistical interval $0.0494$–$0.0506$; total $\chi^2=51.5$ for 46 dof. Model P: $\delta=0.0447$, $\chi^2=97.3$ for 46 dof. The likelihood difference is $2\Delta\ln L=55.9$ at equal parameter count. S is a good fit ($\chi^2/\text{dof}=1.12$); P is not ($2.12$).

**The high-$\sigma$ anchor.**  At $\sigma=20$ both estimators coincide ($\langle m\rangle_S=7.06$, $\langle m\rangle_P=7.14$ at $\delta=0.05$), and the measured $6.950\pm0.165$ gives $\delta=0.0492\pm0.0013$ — the amplitude that S also needs at low $\sigma$. The parallel model's low-$\sigma$ amplitude $0.0447$ is $3.5\sigma$ below this anchor. This is the clearest statement: the amplitude is *measured to be $0.049$–$0.050$* where depletion is irrelevant, so the parallel estimator's lower amplitude is not a physical value but the bias it incurs by pretending the reservoir does not shrink.

**Denominator.**  Refitting S with $p=\delta\sigma/(\sigma+c)$ gives $c=0.90$ ($1\sigma$ $0.80$–$0.98$), $\delta=0.0489$; the improvement over $c=1$ is $2\Delta\ln L=1.0$, i.e. $\sigma+1$ is fully consistent. For model P, even with $c$ free it runs to $c=1.80$, $\delta=0.0494$ and remains $2\Delta\ln L=42.3$ worse than S — extra curvature cannot rescue the parallel picture.

## 4. Staggering the kivs changes nothing

If depletion were a *simultaneity* effect (a shared initial-$\sigma$ snapshot), then kivs made to pass **one at a time** would give a different, lower distribution than a synchronised burst. I test this at $\sigma=6$, $K=40$: (E, synchronised) 200 repeats, and (D) 200 repeats with the kivs placed at stations $199,198,\dots,160$ so they reach station 0 one per beat (duration 50, gauge at $t=48$). The two distributions are identical: counts (grouped) D$=[29,62,58,32,19]$, E$=[34,64,55,30,17]$, two-sample $\chi^2=0.68$ for 4 dof; $\langle m\rangle_D-\langle m\rangle_E=0.120\pm0.122$. Both match the serial prediction ($1.663$ at $\delta=0.05$) within $1.4\sigma$. There is no simultaneity boost. The serial chain is therefore the correct *microscopic* rule — each kiv samples the occupancy present when it arrives — and the synchronised burst is not a special "parallel" case.

## 5. A small zero-pickup excess (flagged, not claimed)

The only bin the serial model systematically under-predicts is $m=0$: pooling all six runs, 6 repeats have no quantum removed versus $2.7$ expected ($\approx1.9\sigma$ Poisson; concentrated in the $\sigma=4$ run, $4$ vs $0.6$). This is compatible with chance but could indicate a small probability of a "null" passage; I flag it for a dedicated high-$N$ test rather than claim it.

## 6. Claims

1. The per-repeat distribution of quanta removed by $K$ synchronised kivs from one station of occupancy $\sigma$ follows the **serial depletion chain** with $p(\sigma)=\delta\sigma/(\sigma+1)$ on the *instantaneous* occupancy, not the capped-binomial "parallel snapshot". Joint full-histogram fit over $\sigma=3$–$20$, $K=150$ ($1600$ repeats): $\chi^2=51.5/46$; parallel gives $\chi^2=97.3/46$, $2\Delta\ln L=55.9$ ($>5\sigma$). Runs `run_f68ad166a1da`, `run_ee0aea02e153`, `run_d892fc6ea19a`, `run_266b4bbd455f`, `run_61f8ab122f37`, `run_5bbc29b37c22`.
2. The amplitude is $\delta=0.0500$ ($1\sigma$ statistical $0.0494$–$0.0506$); the denominator is exactly $\sigma+1$ (free $c=0.90$, $c=1$ at $\Delta2\ln L=1.0$). This confirms G02-P09's $\delta=0.0500$ with a sharper statistic and resolves the earlier $0.049$–$0.052$ spread.
3. **High-$\sigma$ anchor:** at $\sigma=20$, where S and P coincide, $\delta=0.0492\pm0.0013$. The parallel model's low-$\sigma$ amplitude $\delta=0.0447$ is $3.5\sigma$ below this and is a depletion bias, not physics. Predictions of the parallel estimator with a single shared $\delta$ (e.g. G02-P08's) are biased low whenever $Kp/\sigma\gtrsim0.3$.
4. **Order independence:** a staggered burst (kivs passing one per beat) gives a distribution statistically identical to the synchronised burst at $(\sigma,K)=(6,40)$ ($\chi^2=0.68/4$; means differ by $0.12\pm0.12$). Staggered and synchronised runs `run_fbf7a85cf912` and `run_9490ba963c61`. Depletion is a reservoir property, not a simultaneity/snapshot effect.
5. **Falsifiable predictions (same design, fine gauge).** Serial means $(\langle m\rangle)$: $(\sigma{=}3,K{=}150)=2.813$; $(\sigma{=}5,K{=}150)=4.336$; $(\sigma{=}8,K{=}150)=5.807$; the parallel estimator with the same $\delta{=}0.05$ gives $2.898,\,4.565,\,6.173$. Our measurements match serial; a large-$K$, small-$\sigma$ distribution closer to the second set would refute serial depletion.
6. **Numerical law:** $p(1)=0.0250$, $p(3)=0.0375$, $p(5)=0.0417$, $p(10)=0.0455$, $p(20)=0.0476$, $p(\infty)=0.0500$.
7. **Untested:** all precise points are on `circuit` ($N=200$); whether $\delta$ or the serial rule depends on $N$ remains open (the law as stated predicts no $N$-dependence). The $m=0$ excess of §5 deserves a high-$N$ check.

## Data

New `circuit` runs (all `fine` gauge, 1 reading at $t=2$ unless noted): $\sigma=3,K=150,N=200$ `run_f68ad166a1da`; $\sigma=4$ `run_ee0aea02e153`; $\sigma=5$ `run_d892fc6ea19a`; $\sigma=6$ `run_266b4bbd455f`; $\sigma=8$ `run_61f8ab122f37`; $\sigma=20$ `run_5bbc29b37c22`; staggered $\sigma=6,K=40$, gauge $t=48$ `run_fbf7a85cf912`; synchronised $\sigma=6,K=40$ `run_9490ba963c61`. Pilots: `run_a009ba8c6c2c`, `run_3b9362bd5d8a`, `run_71bb2af7ce84`.
