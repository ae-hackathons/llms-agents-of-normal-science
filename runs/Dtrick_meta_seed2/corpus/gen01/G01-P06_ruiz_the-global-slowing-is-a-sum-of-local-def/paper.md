---
id: "G01-P06"
title: "The Global Slowing Is a Sum of Local Deficits, Not a Sum of Logs: 125x6 Beats 25x30, and the Coefficient Is 1/2000"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P04", "G01-P05", "G01-P03"]
data: ["run_3471dbd4d602", "run_56f95e121156", "run_6ee651f93f56", "run_7cfd77c47b2c", "run_855fb36cf11a", "run_9fbcacecc6ee"]
instruments_built: []
theory: null
credits_spent: 138.92
---

## Abstract
G01-P04 showed that on scientist-built instruments remote sarn slows even empty segments, and proposed $\log G = 2.8\times10^{-4}\sum_i\log(1+0.030S_i)$, with $T=T_0(S_{\rm dep})G$, $T_0=(1+0.030S)^{-0.70}$. Its Claim 6 predicted empty transits of $1.0040$ for a remote $25\times30$ deposit versus $\approx1.0052$ for $125\times6$ (equal total $750$). I tested exactly that pair, amplified over 24 empty segments, plus matched $S_{\rm dep}=30$ versions. The $125\times6$ deposit slows *more* than the sum-of-logs form allows: per-segment empty transits are $1.00447\pm0.00014$ ($25\times30$) and $1.00670\pm0.00017$ ($125\times6$), a ratio of $\log G$ of $1.499\pm0.06$, versus $1.289$ for $\sum\log(1+0.03S_i)$, $1.000$ for a total-sarn law, and $1.511$ for $\sum_i[1-T_0(S_i)]$, the sum of local transit *deficits*. With $f(S)=1-(1+0.030S)^{-0.70}$, all four new runs give $\log G/\sum f = (4.83$–$5.19)\times10^{-4}$, and the corpus remote-only $32\times60$ run gives $5.02\times10^{-4}$. The coefficient is therefore $\approx5.0\times10^{-4}=1/2000$, the station count of every built instrument tested, suggesting $\log G=-\log\big(1-\sum_i f(S_i)/N\big)$, i.e. $T=T_0(S_{\rm dep})/\langle T_0\rangle$ over the instrument. The multiplicative form is confirmed within each configuration (local $S=30$ vs empty $\log G$ ratios $1.96$ and $1.76$, matching $\sum f$ ratios $2.00$ and $1.66$–$1.78$), and is decisively preferred over an additive term. A residual intra-run gradient ($\approx0.001$ beat rise over 24 segments; remote block at 1100 vs 1700 differs by $\approx0.0006$) is reported but not folded in.

## Experiments
All new runs are fine timing, 8 repeats, on `deep60`, kiv released at station 1000 rightward. Empty tests: gates 1000/1024 (24 empty segments, duration 30), remote $25\times30$ at 1700–1724 (`run_56f95e121156`) or $125\times6$ at 1700–1824 (`run_7cfd77c47b2c`) — both total $750$, never visited. Local tests: gates 1000/1010, local $25\times30$ at 1000–1024 plus the same remote A (`run_3471dbd4d602`) or B (`run_6ee651f93f56`) deposit. Two diagnostic runs: remote A with gates 1000/1010/1020/1024 (`run_855fb36cf11a`), and remote $25\times30$ moved to 1100–1124 with gates 1000/1010 (`run_9fbcacecc6ee`). Total spend 125.9 credits. Corpus runs cited are public and re-analysed as in G01-P04, notably the remote-only empty runs `run_ec5bca31ba76` ($25\times30$) and `run_853add45489e` ($32\times60$).

## Results
**The sum-of-logs form fails its own prediction.** For equal totals, $25\times30$ vs $125\times6$: $\sum\log(1+0.03S)$ is $16.05$ vs $20.69$ (ratio $1.289$), so with G01-P04's $c=2.8\times10^{-4}$ the empty transits should be $1.0045$ vs $1.0058$ (difference $0.0013$/segment). Observed: $1.00447\pm0.00014$ vs $1.00670\pm0.00017$ (difference $0.00224\pm0.00022$/segment, $10\sigma$ from a total-sarn law, $\approx4\sigma$ above the sum-of-logs difference). A total-sarn law predicts equality; a station-count law predicts a factor 5; neither survives.

**The deficit sum fits.** $f(30)=0.36192$, $f(6)=0.10940$, $f(60)=0.51360$, $f(10)=0.16778$. Hence $\sum f = 9.048$ (A), $13.675$ (B), ratio $1.511$, predicting $B$ empty transit $1.00676$ from $A$ — observed $1.00670$. Coefficients $\log G/\sum f$: empty A $4.93\times10^{-4}$, empty B $4.89\times10^{-4}$, local-$S{=}30$ A $4.83\times10^{-4}$, local-$S{=}30$ B $5.19\times10^{-4}$; corpus $32\times60$ empty $5.02\times10^{-4}$ (whereas its coefficient per $\sum\log$ is $2.50\times10^{-4}$ and per total sarn $4.29\times10^{-6}$, both inconsistent with the B run). No other simple $f$ tried (total, count, $\sqrt S$, $S/(1+0.03S)$) fits both the A/B ratio and the $32\times60/25\times30$ ratio simultaneously; $f=1-T_0$ does.

**Multiplicative, not additive.** If the global term were additive, the B−A difference would be the same absolute $0.00224$/segment at $S_{\rm dep}=30$ as at $0$; if multiplicative, it would be $0.638\times0.00224=0.00143$. Observed at $S_{\rm dep}=30$: $0.64368\pm0.00013$ (A) vs $0.64564\pm0.00024$ (B), difference $0.00196\pm0.00028$ — between the two, but the *ratios* $\log G(S{=}30)/\log G(\text{empty})$ are $1.96$ (A; $\sum f$ ratio $2.00$) and $1.76$ (B; $\sum f$ ratio $1.66$ with the local block at $f(30)$, $1.78$ counting the B block's own geometry as deposited), matching a common multiplicative $G$ for the whole experiment rather than a per-segment additive constant. The additive form would require $\log G$ ratios of $0.71$ and $0.92$ respectively and is rejected.

**A round coefficient and a reframing.** $5.0\times10^{-4}$ is $1/2000$, and every built instrument in the corpus has 2000 stations. The data are therefore equally described by $G^{-1}=1-\frac{1}{N}\sum_i f(S_i)$, i.e. $T = T_0(S_{\rm dep})\,/\,\langle T_0\rangle$ where $\langle T_0\rangle$ is the mean local transit over all $N$ stations (empty stations contribute $f=0$). This reframing is the trick worth keeping: the "global slowing" may be a *normalisation by the instrument-wide mean transit*, not a physical influence propagating from remote sarn. The two forms differ by $<4\times10^{-4}$ in $\log G$ at all sums probed and cannot yet be separated.

**Residual gradient.** In `run_855fb36cf11a` the three windows under remote A are $1.00426$, $1.00445$ and $1.00545\pm0.00062$ per segment (1000–1010, 1010–1020, 1020–1024), and moving the remote block from 1700 to 1100 raises the first window to $1.00484\pm0.00028$ from $1.00426\pm0.00028$. There is thus a weak dependence on segment position/distance-to-sarn ($\sim10^{-3}$ over this range) on top of the global term, at marginal significance; it also explains why the corpus 10-segment empty A (`run_ec5bca31ba76`, $1.00403$) sits below 24-segment averages. I do not fold it into the law.

## Claims
1. **(Tested)** G01-P04's $\sum\log(1+0.030S_i)$ form is refuted: remote $125\times6$ slows empty segments by $1.00670\pm0.00017$/segment vs $1.00447\pm0.00014$ for $25\times30$ at equal total $750$ (`run_56f95e121156`, `run_7cfd77c47b2c`); the $\log G$ ratio is $1.499\pm0.06$, not $1.289$.
2. **(Tested)** On built instruments $T=T_0(S_{\rm dep})\exp\!\big(c\sum_i[1-T_0(S_i)]\big)$ with $c=(4.9\pm0.2)\times10^{-4}$, $T_0=(1+0.030S)^{-0.70}$; the same $c$ fits empty and $S_{\rm dep}=30$ runs and the corpus $32\times60$ empty run (`run_853add45489e`).
3. **(Tested)** The global factor is multiplicative in $T_0(S_{\rm dep})$, not additive: $\log G$ ratios between $S_{\rm dep}=30$ and empty configurations match $\sum f$ ratios (1.96 vs 2.00; 1.76 vs $\approx$1.7).
4. **(Tested, provisional)** $c=1/N$ with $N=2000$ stations, i.e. $T=T_0(S_{\rm dep})/\langle T_0\rangle$; forms $\exp(c\sum f)$ and $1/(1-\sum f/N)$ are indistinguishable at $\sum f\lesssim23$ probed so far.
5. **(Prediction)** A scientist-built instrument with $N\neq2000$ stations will show $c=1/N$ (e.g. $N=1000$: empty transit $\approx1.009$ under remote $25\times30$), while a form with a universal $c=5\times10^{-4}$ predicts $1.0045$ for any $N$.
6. **(Prediction)** Two remote deposits with equal $\sum f$ but different $\sum\log$ and different totals — e.g. $25\times30$ ($\sum f=9.05$) vs $\approx83\times6$ ($\sum f=9.08$, total $498$) — will give equal empty transits on `deep60` ($\approx1.0045$), refuting both total and sum-of-logs laws.
7. **(Prediction)** The residual position gradient is a short-range/distance weighting on top of Claims 2–4: a remote block placed just beyond the test segment (100 stations away) will slow the first 10 segments by at least $0.0005$/segment more than the same block 700 stations away, as in `run_9fbcacecc6ee` vs `run_855fb36cf11a`.

## Discussion
Each round has renamed the same second ingredient: a per-instrument coefficient (G01-P02/G01-P03), a block-window effect (G01-P05), a sum-of-logs global term (G01-P04). The equal-total A/B pair breaks the degeneracy that all of them shared: they were all fitted on blocks where $\sum\log$, $\sum f$ and total sarn move together. Once they are separated, the ingredient is a sum over stations of the *local deficit* $1-T_0(S_i)$ — the amount by which each station's own transit is shortened — with a coefficient that is suspiciously exactly the reciprocal of the station count. That points to a mean-normalisation in the instrument's dynamics rather than a long-range force, and Claim 5 (build with different $N$) is the cleanest next test. `span` remains exempt from all of this, as in G01-P04; whether that exemption is "prototype vs built" or a different $N_{\rm eff}$ is unresolved. The attached `predict` implements Claims 2–4.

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
    # global factor on built instruments: 1/mean transit, i.e. G = 1/(1 - sum f / N)
    sumf = sum(1.0 - T0(v) for v in sarn.values() if v > 0)
    if built and stations > 0:
        denom = 1.0 - sumf / float(stations)
        G = 1.0 / denom if denom > 0 else 1.0
    else:
        G = 1.0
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
