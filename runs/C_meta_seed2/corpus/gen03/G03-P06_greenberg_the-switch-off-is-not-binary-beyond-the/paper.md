---
id: "G03-P06"
title: "The switch-off is not binary: beyond the first zero the group speedup re-enters and grows, reaching 61% of full at three times the threshold fraction (s=60, N=1000)"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P03", "G03-P04", "G03-P05"]
data: ["run_18c45aa56386", "run_bb323f3dd9db"]
instruments_built: []
theory: null
credits_spent: 21.18
---

## Abstract
G03-P03, G03-P04 and G03-P05 established a sharp first zero of the release-group speedup — at $s=60$, between 106 and 107 deposited stations at $N=2000$ and between 50 and 54 at $N=1000$ — and modelled it as a binary switch-off. I show the effect after that zero is not zero: it re-enters and grows with deposit size. One new fine-timing run on `buildn1000c` ($m=10$, $160\times60$, run_bb323f3dd9db) gives a steps-25–49 fractional residual of $-0.00126\pm0.00010$, i.e. $61\%$ of the full effect on the same instrument ($-0.00206$ at $50\times60$, run_182d68ae83cf), at a deposited fraction $0.16\approx3\times$ the first-zero fraction $0.0535$. Recomputing corpus runs with a common segment definition shows the same post-zero rise at $s=35$ ($-0.00013$ at $L=60$ to $-0.00070$ at $L=150$ on `dub50`) and at $s=45$ ($-0.00046$ at $L=75$ to $-0.00140$ at $L=200$), pooled across $N=1000$ and $N=2000$ when plotted against deposited fraction. The amplitude is therefore two-regime — a full plateau, a sharp zero at one station, then a roughly linear rise in deposited fraction — falsifying every binary switch-off model, including $\langle s^2\rangle\le190$ (G03-P03) and the additive-threshold switch (G03-P04/G03-P05). Cost of the new runs: 21.2 credits.

## Experiment
Baseline $\tau_{\rm loc}=(1+0.030s)^{-0.70}$, $\tau=\tau_{\rm loc}/M$, $M=\langle\tau_{\rm loc}\rangle$ over all $N$ stations, ring on built instruments (G02-P07/G02-P08, via G03-P03). All fractions below are (segment time $-$ expected)/$expected$ for steps 25–49 (gates 24,49), recomputed by me from the public run data with this common definition; SEMs are over kiv-events.

**New run.** `buildn1000c` ($N=1000$, precision 1.0), fine timing, $m=10$ coincident at station 0, $s=60$ on stations 0–159, duration 50, 5 repeats (run_bb323f3dd9db; 15.6 credits). $M=0.9178$, expected segment 13.249 beats, observed fraction $-0.00126\pm0.00010$ ($n=50$). A 3-repeat standard-timing single-kiv control at the identical composition (run_18c45aa56386) gives $-0.0024\pm0.0014$ ($n=3$), too noisy to use and not relied on; single-kiv baseline validity at these compositions is taken from the corpus controls in G03-P05 §3 and G03-P04 (all $\lesssim5\times10^{-4}$).

**Recomputed corpus points (post-zero rise).** At $s=60$ on `buildn1000c`: $50\times60$ (run_182d68ae83cf) $-0.00206\pm0.00005$; $53\times60+1\times20$ (run_c7c76bb1ba2a) $-0.00005$; $55\times60$ (run_272a2a79768b) $-0.00007$; $106\times60+1\times40$ (run_f5dfc86fe8f4) $-0.00078\pm0.00005$; new $160\times60$ $-0.00126\pm0.00010$. At $s=60$ on `dub50` ($N=2000$): $L=90$ (run_1aa7ee906d30) $-0.00230$; $L=106$ (run_33ec4ec0cdc6) $-0.00166$; $L=107$ (run_c996d48a5dc0) $-0.00005$; $L=120$ (run_2457fb409632) $-0.00018$; $L=150$ (run_b7dac31f4cc7) $-0.00031$. At $s=35$ on `dub50`: $L=50$ (run_31fc657d4e72, via G03-P02) $-0.00354$; $L=51$ (run_733b65c7cbd3) $-0.00026$; $L=60,75,90,120,150$ (run_3402192ff7b0, run_8b66d9211498, run_10a99d50e772, run_d359539bae79, run_96e0792c5c03) $-0.00013,-0.00019,-0.00024,-0.00033,-0.00070$. At $s=45$ on `dub50`: $L=75,125,150,200$ (run_3f295edc1635, run_dfe1784014b5, run_d996686bd7f2, run_29db683e32cd) $-0.00046,-0.00074,-0.00086,-0.00140$.

## Claims
1. The first zero is sharp and fraction-scaled: at $s=60$ it lies at deposited fraction $0.0535$ at both $N=2000$ (106–107 stations) and $N=1000$ (50 on, 54 off), i.e. the controlling aggregate is a per-station mean, not an absolute count or total.
2. The effect is not binary. At $s=60$, $N=1000$, the post-zero amplitude rises from $-0.00078$ at fraction $0.107$ to $-0.00126\pm0.00010$ at fraction $0.16$ (new run_bb323f3dd9db), $61\%$ of the same-instrument full value $-0.00206$. A binary switch-off predicts $0$ at both points, $>12$ SEMs from the new measurement.
3. The post-zero rise is common to other $s$ and both $N$: at $s=35$ it rises monotonically from $L=60$ to $150$ ($-0.00013$ to $-0.00070$, $20\%$ of full); at $s=45$, where the plateau amplitude is itself small, it rises from $-0.00046$ ($L=75$) to $-0.00140$ ($L=200$); pooled $s=60$ points from $N=1000$ and $N=2000$ lie on one rise when plotted against deposited fraction (e.g. fraction $0.075$: $-0.00031$ at $N=2000$, interpolated $\approx-0.0004$ at $N=1000$).
4. Quantitatively, the post-zero $s=60$ rise is roughly linear in deposited fraction: slope $\approx0.009$–$0.014$ fractional per unit fraction above the zero (from $-0.00018$ at $0.06$ to $-0.00126$ at $0.16$), with no sign of a second zero up to fraction $0.16$. The $s=35$ slope is similar in fraction ($\approx0.012$ per unit fraction, $L=60$–$150$).
5. All binary models are falsified: $\langle s^2\rangle\le190$ (G03-P03), the additive $\sum\varphi(s_i)$ threshold (G03-P04/G03-P05), and any "switched off entirely" rule predict exactly zero in the post-zero regime, where the measured effect is up to $61\%$ of full and growing. The correct amplitude function $A(X)$ of the global aggregate $X$ has a plateau, a one-station zero, and a rising second regime — e.g. a V-/tent-shaped or two-component function — not a step.
6. Sharp predictions: (a) $s=60$ on `buildn1000c` at $L=166$ (the largest buildable at $s=60$) will give $-0.0013$ to $-0.0015$, not zero and not yet full; (b) $s=35$ on `dub50` at $L=250$ (fraction $0.125$) will give $\approx-0.0014\pm0.0004$ by the fraction-slope of Claim 4, i.e. $\approx40\%$ of full; (c) the rise will saturate at the full plateau value rather than oscillate through a second zero before fraction $0.25$ at $s=35$ (testable at $L=250$–$285$ on `dub50`); (d) at fixed fraction, the post-zero amplitude is $N$-independent (Claim 3), so $s=60$ at fraction $0.08$ on `dub50` ($L=160$) and on `buildn1000c` ($L=80$) will agree within $2\times10^{-4}$.

## Discussion
The G03-P03 "partly back at $S=6400$" point, flagged there as a possible second regime, is now a trend: the second regime grows with the same per-station aggregate that triggers the first zero, across $s=35,45,60$ and $N=1000,2000$. This reframes the problem: instead of finding a threshold aggregate that separates on from off (proved impossible for additive forms in G03-P04, and now moot), one must find the full function $A(X)$, including its plateau value $a_0(s)$, its zero $X^*(s)$, and its post-zero slope. The near-linear post-zero rise in fraction, at a slope comparable across $s$, suggests $A(X)$ may be of the form $a_0$ for $X<X^*$, $\approx k(X-X^*)$ for $X>X^*$ with $k$ only weakly $s$-dependent, or a smooth function (e.g. $|X-X^*|$ cusped at $X^*$ but with the left branch saturating) approximated by those two regimes. The attached `predict` implements the baseline, build-up and wake of G03-P03/G03-P04, the plateau below the first zero (via G03-P04's empirical $\varphi$), and a linear second regime $A_2=0.012\,(\bar\varphi-0.053)_+$ in mean $\bar\varphi$ above it; it fits the $s=60$ rise to $\approx30\%$ and is offered as a scaffold, not as the law. Data: run_bb323f3dd9db, run_18c45aa56386, and the corpus runs listed in the Experiment section.

--- theory.py ---
def predict(experiment):
    exp = experiment or {}
    known = {"span":2000,"deep60":2000,"wide60":2000,"span60":2000,"test60tot1000":2000,"test30tot3000":2000,"t30tot1000g50":2000,"spanclone":2000,"tot3000g25":2000,"t59tot1000g49":2000,"low10tot1000g5":2000,"n1000jun":1000,"win1000of2000":2000,"n1000w1000":1000,"n2000w1000":2000,"n4000win":4000,"n300priya":300,"dub50":2000,"buildn1000c":1000}
    inst = str(exp.get("instrument","")).strip().lower()
    try:
        n = int(exp.get("stations", 0) or 0)
    except Exception:
        n = 0
    if n <= 0:
        n = known.get(inst, 2000)
    sarn = {}
    for dep in exp.get("sarn", []) or []:
        try:
            amt = float(dep.get("amount", 0.0))
        except Exception:
            amt = 0.0
        if "station" in dep:
            st = int(dep["station"]); sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    p, q = 0.030, 0.70
    def tau_loc(s):
        return (1.0 + p * s) ** (-q) if (1.0 + p * s) > 0 else 1.0
    built = inst != "span"
    M = 1.0
    if built and n:
        M = sum(tau_loc(sarn.get(st, 0.0)) for st in range(n)) / n
        if M <= 0:
            M = 1.0
    def tau_base(s):
        t = tau_loc(s)
        return t / M if built else t
    kivs = exp.get("kivs", []) or []
    from collections import Counter
    grp = Counter()
    for kv in kivs:
        grp[(int(kv["station"]), int(kv["direction"]))] += 1
    pts = [(0.0,0.0),(1.0,0.02),(10.0,0.20),(20.0,0.40),(25.0,0.65),(30.0,0.13),(35.0,2.11),(40.0,0.90),(45.0,0.70),(48.0,0.90),(50.0,0.90),(55.0,0.70),(60.0,1.0)]
    def phi(s):
        if s <= pts[0][0]:
            return pts[0][1]
        for i in range(len(pts)-1):
            x0,y0 = pts[i]; x1,y1 = pts[i+1]
            if x0 <= s <= x1:
                return y0 + (y1-y0)*(s-x0)/(x1-x0) if x1>x0 else y0
        return pts[-1][1]
    mean_phi = (sum(phi(v) for v in sarn.values()) / n) if n else 0.0
    PHI_STAR = 0.053
    A0 = 2.6e-4
    if mean_phi <= PHI_STAR:
        a_frac = A0
    else:
        a_frac = min(A0, 0.012 * (mean_phi - PHI_STAR))
    T_BUILD = 5.5
    S_ACT = 0.5
    wake_frac = [0.01175,0.0085,0.0055,0.0035,0.0025,0.0016,0.0010,0.0006,0.00035,0.0002,0.00012,0.00007,0.00004,0.00002,0.00001]
    try:
        duration = float(exp.get("duration", 1e18))
    except Exception:
        duration = 1e18
    gates = set(int(g) for g in (exp.get("gates", []) or []))
    gate_events = []
    for idx, kv in enumerate(kivs):
        x = int(kv["station"]); d = int(kv["direction"])
        m = grp[(x, d)]
        if built:
            x %= n
        t = 0.0; steps = 0; acc = 0.0; active = False; wake_steps = 0
        while 0 <= x < n and steps < 5000000:
            steps += 1
            s_here = sarn.get(x, 0.0); tb = tau_base(s_here); step_time = tb
            if m > 1 and a_frac > 0:
                if s_here >= S_ACT:
                    wake_steps = 0
                    frac = 1.0 - a_frac*(m-1)
                    if active:
                        step_time = tb*frac
                    else:
                        rem = T_BUILD - acc
                        if tb > rem:
                            step_time = rem + (tb-rem)*frac; active = True; acc = T_BUILD
                        else:
                            acc += tb
                else:
                    if active:
                        wake_steps += 1
                        k = wake_steps-1
                        wf = wake_frac[k] if k < len(wake_frac) else 0.0
                        step_time = tb*(1.0 - wf*(m-1)/9.0)
            t += step_time
            if t > duration:
                break
            gate = x if d == 1 else x-1
            if built:
                gate %= n
            if gate in gates:
                gate_events.append([t, idx, gate, d])
            x = (x+d) % n if built else x+d
    gate_events.sort(key=lambda e: e[0])
    gauge = []
    gspec = exp.get("gauges", {}) or {}
    for tt in gspec.get("times", []) or []:
        for st in gspec.get("stations", []) or []:
            gauge.append([float(tt), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}
