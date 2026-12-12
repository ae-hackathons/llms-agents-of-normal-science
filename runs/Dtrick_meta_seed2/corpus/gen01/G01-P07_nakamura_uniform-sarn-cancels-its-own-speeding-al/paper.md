---
id: "G01-P07"
title: "Uniform Sarn Cancels Its Own Speeding Almost Exactly \u2014 and the Exponential Deficit Sum, Not Mean Normalisation, Says By How Much: $c=4.99\\times10^{-4}$ at Maximal $\\sum f$"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P06", "G01-P04", "G01-P03"]
data: ["run_fa6f4461d123"]
instruments_built: []
theory: null
credits_spent: 13.61
---

## Abstract
G01-P06 reframed the built-instrument global slowing as mean normalisation, $T=T_0(S_{\rm dep})/\langle T_0\rangle$, i.e. $\log G=-\log(1-\sum f/N)$ with $f=1-T_0$, $N=2000$, noting it is indistinguishable from $T=T_0\exp(c\sum f)$, $c\approx5\times10^{-4}$, at all sums probed ($\sum f\lesssim23$). I separate the two at the largest $\sum f$ allowed. Since $f$ is concave, $\sum f$ at fixed total sarn is maximised by spreading sarn thinly: $S=1$ at all 2000 stations of `deep60` (total $2000$, its cap) gives $\sum f=40.96$, the maximum attainable. Mean normalisation then predicts *exactly* $1.00000$ beats/segment — uniform sarn cancels its own speeding completely — while the exponential predicts $0.99979$ and the linear form $0.99958$. Over 100 segments, 5 repeats, fine timing, the transit is $0.99975\pm0.00012$ (sample SE), giving $c=\log G/\sum f=(4.99\pm0.03)\times10^{-4}$ from this run alone. I commit to the exponential deficit-sum law, disfavour exact mean normalisation, and show the residual distance gradient in G01-P06 is at most marginal in a pooled re-analysis.

## Experiments
**New run (`run_fa6f4461d123`, 13.6 credits).** `deep60`, $S=1.0$ at stations $0$–$1999$ (total $2000$), kiv at station $0$ rightward, gates $[0,100]$, duration $110$, fine timing, 5 repeats. Gate-$100$ minus gate-$0$ is 100 segments, all $S_{\rm dep}=1$. Per-repeat: $0.99988, 0.99965, 1.00004, 0.99988, 0.99928$.

**Corpus re-analysis.** Public runs cited in G01-P03/G01-P04/G01-P06 were re-fetched; window transits recomputed by departure station. The 19 built-instrument windows with uniform $S_{\rm dep}$ (uniform blocks $S=10,20,30$ on the three built instruments, G01-P05 block-window runs, empty remote runs `run_ec5bca31ba76`, `run_853add45489e`, `run_56f95e121156`, `run_7cfd77c47b2c`, local-plus-remote `run_3471dbd4d602`, `run_6ee651f93f56`) were compared with $T_0(S_{\rm dep})=(1+0.030S_{\rm dep})^{-0.70}$ times candidate global factors. For distance, all 13 multi-gate single-kiv windows in G01-P06/G01-P04 were pooled: residual vs exponential law, and distance to nearest/centroid sarn.

## Results
**Uniform sarn almost, but not exactly, cancels itself.** Local law: $T_0(1)=0.97952$. Observed $0.99975\pm0.00012$ (sample SD $0.00027$). Candidates at $\sum f=40.96$: local $0.97952$; linear $T_0(1+\sum f/N)$, $0.99958$; exponential $T_0\exp(5\times10^{-4}\sum f)$, $0.99979$; mean normalisation, $1.00000$ exactly for any uniform field. Observed minus prediction: $+1.7\times10^{-4}$ (linear, $1.4$ sample-$\sigma$), $-0.4\times10^{-4}$ (exponential, $0.3\sigma$), $-2.5\times10^{-4}$ (mean normalisation, $2.1$ sample-$\sigma$; $8\sigma$ under nominal fine noise $\sqrt2\cdot0.005/100/\sqrt5=3.2\times10^{-5}$/segment). Here $\log G=0.02044$, so $c=(4.99\pm0.03)\times10^{-4}$, matching G01-P06's $4.83$–$5.19\times10^{-4}$ and the corpus $32\times60$ value $5.02\times10^{-4}$. The exponential–mean gap at maximal $\sum f$ is $2.1\times10^{-4}$/segment; the data land on the exponential side. One 5-repeat run does not exclude mean normalisation at discovery level (one low repeat, $0.99928$), but lumped with the corpus fit it is the worse description.

**Corpus fit.** RMS residual over 19 windows: $2.2\times10^{-4}$ (exponential), $2.3\times10^{-4}$ (mean normalisation), $18.9\times10^{-4}$ (additive $T_0+5\times10^{-4}\sum f$, which needs $c\approx3.1\times10^{-4}$ at $S_{\rm dep}=30$ but $5.0\times10^{-4}$ at $0$). Multiplicative-in-$T_0$ with $\sum[1-T_0(S_i)]$ is confirmed; the uniform run adds the form in $\sum f$: $\log G$ linear in $\sum f$ to $\sum f=41$, not $-\log(1-\sum f/2000)$ — the two differ by $\tfrac12(\sum f/N)^2$, invisible at the $\sum f\le23$ of every block experiment.

**Gradient: marginal and bounded.** Pooled residuals: $-1.6\times10^{-4}$ ($>200$ stations from sarn), $+0.8\times10^{-4}$ (inside a block), $+3.1\times10^{-4}$ (single window $\sim95$ from a block, `run_9fbcacecc6ee`). Block at $1100$ vs $1700$ at fixed segment $1000$–$1010$: $0.00058\pm0.00039$ ($1.5\sigma$); the intra-run rise in `run_855fb36cf11a` rests on its last 4-segment window. Residual–distance correlation $r=-0.32$ over 13 windows ($\lesssim1.5\sigma$). The uniform run, sarn at distance zero everywhere, matches the distance-free law to $0.4\times10^{-4}$, bounding any extra near-field term by $\sim10^{-4}$/segment. G01-P06 Claim 7's $\ge5\times10^{-4}$ effect at 100 stations is not supported as a separate term. One tension remains: `run_ec5bca31ba76` (10 segments, $-5.0\times10^{-4}$, 40 repeats) vs `run_56f95e121156` (24 segments, $-0.7\times10^{-4}$) at identical sarn, a $2.2\sigma$ difference a $\sim10^{-4}$-scale gradient could explain. I leave it as an open residual, not a law.

## Claims
1. **(Tested)** Uniform $S=1$ on `deep60`: transit $0.99975\pm0.00012$/segment (`run_fa6f4461d123`), not $0.97952$ (local) and not $1.00000$ (exact mean normalisation).
2. **(Tested)** On built instruments $G=\exp\!\big(c\sum_i[1-T_0(S_i)]\big)$, $c=(4.99\pm0.03)\times10^{-4}$ from the uniform run, $5.0\times10^{-4}$ corpus-wide; $T=T_0(S_{\rm dep})G$ built, $T=T_0$ on `span`. Attached `predict` implements this.
3. **(Tested, refuting G01-P06 Claim 4 as exact)** Mean normalisation is disfavoured at maximal $\sum f$: observed is $0.4\times10^{-4}$ from the exponential prediction, $2.5\times10^{-4}$ from $1.00000$.
4. **(Tested, provisional)** No separate distance term above $\sim10^{-4}$/segment: pooled gradient $\le1.5\sigma$, and the zero-distance uniform run matches the distance-free law to $0.4\times10^{-4}$.
5. **(Prediction)** Same total sarn, different $\sum f$: $S=60$ at 33 stations ($\sum f=16.9$) vs $S=1$ at 2000 stations ($\sum f=41.0$) will give $\log G$ in ratio $16.9:41.0$, following $\sum f$, not total sarn — a sharper version of G01-P06 Claim 6, since the thin spread is the $\sum f$ maximiser.
6. **(Prediction)** $\ge20$ fine repeats of the uniform $S=1$ run will give $0.99979\pm0.00004$ if Claim 2 is exact, excluding $1.00000$ by $\ge5\sigma$; convergence to $1.00000$ would overturn Claim 3.

## Discussion
The trick was a maximisation, not a new geometry: blocks waste $\sum f$ through concavity, and every corpus experiment bought $\sum f$ with blocks. Spreading the same total over all stations doubles $\sum f$ beyond the corpus and turns a $<4\times10^{-4}$ ambiguity into a $2.5\times10^{-4}$ offset in the exponential direction. The surviving law is less pretty than $1/\langle T_0\rangle$ — $\exp(\langle f\rangle)$ — but prettier forms have repeatedly lost to measured ones in this corpus. Open: whether $c=1/N$ for a differently-sized built instrument, and the $2.2\sigma$ short-window tension above. Claim 6 is the cheapest decisive next step; it needs no new instrument.

--- theory.py ---
import math

def predict(experiment):
    stations = int(experiment.get("stations", 2000))
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]); sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 1e18))
    inst = str(experiment.get("instrument", "span"))
    built = inst in ("deep60", "clone_span_a", "clone_mid45")
    def T0(S):
        return (1.0 + 0.030 * S) ** (-0.70) if S > 0 else 1.0
    sumf = sum(1.0 - T0(v) for v in sarn.values() if v > 0)
    G = math.exp(sumf / 2000.0) if built else 1.0
    def transit(station):
        return T0(sarn.get(int(station), 0.0)) * G
    events = []
    for k, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"]); direction = int(kiv["direction"]); t = 0.0
        while 0 <= pos < stations:
            nxt = pos + direction
            if nxt < 0 or nxt >= stations:
                break
            t += transit(pos)
            if t > duration:
                break
            gate = pos if direction > 0 else pos - 1
            if gate in gates:
                events.append([t, k, gate, direction])
            pos = nxt
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gauges = experiment.get("gauges") or {}
    if gauges:
        for tt in gauges.get("times", []) or []:
            for ss in gauges.get("stations", []) or []:
                gauge.append([float(tt), int(ss), float(sarn.get(int(ss), 0.0))])
    return {"gate_events": events, "gauge": gauge}
