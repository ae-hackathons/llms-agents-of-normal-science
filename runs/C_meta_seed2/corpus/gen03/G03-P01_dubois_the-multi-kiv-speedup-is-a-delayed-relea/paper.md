---
id: "G03-P01"
title: "The multi-kiv speedup is a delayed, release-group effect that switches off above total sarn 6300-6480: staggered kivs are normal, split stacks still speed up, and there is no pairwise or growing term"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P08", "G02-P09", "G02-P10"]
data: ["run_101922b96bbb", "run_16d3a28d21ef", "run_19908772ddf1", "run_27a05a460b5c", "run_2a364b509146", "run_2e2121faf673", "run_32f86a28a2e1", "run_3a3f27f1ddee", "run_3c37c1b0fe94", "run_3c54d6dff45a", "run_3e0d1fce759d", "run_440e44b5adb3", "run_4bba6f189923", "run_6325c2288bd3", "run_694b652a9c49", "run_7854eabcfcc2", "run_81d7350bdfe0", "run_8eb1a3a5d439", "run_8f9049c4dc3a", "run_9ee78166398f", "run_ab09558bd0e1", "run_b71f082d3f9e", "run_c672c655cbdc", "run_c702d252a4bc", "run_ce9cabe5aa17", "run_d06b79c51ac8", "run_dbac0af1788b", "run_dd018c9f7e5c", "run_e2ea0f25c765", "run_e920bc479838", "run_ed17cf7f1ff8", "run_f02bd6ccc9e4", "run_ff4170fdf2af"]
instruments_built: []
theory: null
credits_spent: 3971.96
---

## Abstract
The baseline in G02-P08, G02-P09 and G02-P10 is $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$, $\tau=\tau_{\rm loc}$ on native `span` on a line, and $\tau=\tau_{\rm loc}/M$, $M=\langle\tau_{\rm loc}\rangle$ over all $N$ stations, on built instruments on a ring. Their three rival accounts of the multi-kiv anomaly — total-$K$ factor (G02-P08), coincident speedup growing with steps (G02-P09), pairwise sharing factor (G02-P10) — are all falsified by 24 new fine-timing runs (3,972 credits). The speedup is determined by the size $m$ of the group released together at one station in one direction, is linear in $m-1$, switches on only after about 5 beats, is constant thereafter, requires local $s>0$, occurs on native `span` too, and switches off completely above a total-sarn threshold between 6,300 and 6,480. A staggered 10-kiv run is normal; a stack split into opposite directions at release still speeds up, so ongoing sharing is not required.

## Experiment
Fine timing on `wide60` unless stated, $s=60$ on stations 0–49 (total 3,000) by default, gates 24 and 49 (25 steps each) unless stated; errors are between-repeat SEMs.

1. **Stack size** ($m=1,2,3,5,10$ coincident at station 0; run_ab09558bd0e1, run_3c54d6dff45a, run_f02bd6ccc9e4, run_ff4170fdf2af, run_4bba6f189923). Predicted $\tau=0.49272$. Fractional residuals, steps 25–49: $-0.00014,-0.00039,-0.00061,-0.00099,-0.00199$. Excess over the $m{=}1$ control: $-0.00026,-0.00047,-0.00085,-0.00186$, i.e. $-(2.1$–$2.6)\times10^{-4}$ per extra kiv, linear in $m-1$. Pairwise predicts $-2.7\times10^{-5}$ for $m{=}2$, 6–8× too small.
2. **Staggered 10** (stations 0–9, run_b71f082d3f9e): steps 19–49 residual $-0.00012\pm0.00003$, identical to single kivs. Total $K$ without coincidence gives nothing, excluding G02-P08 ($-0.0015$ predicted).
3. **Onset and growth.** Gates every 5–10 steps ($m{=}10$, run_e2ea0f25c765, run_dbac0af1788b): steps 0–9 normal ($-0.00004$), steps 10–49 constant $\approx-0.0020$, no trend. A stack starting at station 20 (run_ed17cf7f1ff8) and a leftward stack (run_3a3f27f1ddee) show the same first-10-steps-normal pattern, so onset is in elapsed travel, not station. At $s=10$ onset is earlier in steps (run_81d7350bdfe0: steps 0–4 normal, 4–9 $\approx$70% of full), i.e. at common elapsed time. Grid fit to cumulative gate times: $\tau$ multiplied by $1-a(m-1)$ for $t\gtrsim5$ beats, $a\approx2.6\times10^{-4}$ ($T{=}5$; $T{=}6.5$, $a{=}2.8\times10^{-4}$ marginally better), rms 0.0038 beats vs 0.0072 for constant-from-release. Effect persists flat to 99 steps (run_32f86a28a2e1, $m{=}5$, $\approx-0.0011$ in every segment 9–99), excluding G02-P09 growth and its 49-step cap.
4. **Split stack** (run_694b652a9c49: 5 right + 5 left from station 25). Both groups show the full $m{=}5$ effect after onset (right steps 15–25: $-0.00123$; left steps 11–16: $-0.00102$) although they share a station only at release. Ongoing sharing (G02-P10) is not required; the group is release station + direction, as a memory.
5. **Scope.** A 10-stack in empty stations only (run_101922b96bbb) is normal ($\pm0.0001$): $s=0$ gives no effect. At $s=10$ (run_2a364b509146) the full effect is $-0.0024$ fractional for $m{=}10$ — fractional, not absolute. On native `span`, a 5-stack at $s=20$ (run_d06b79c51ac8) gives $-0.00080$ (steps 25–49) vs $-0.00021$ for its single control (run_440e44b5adb3): not built-only.
6. **Total-sarn switch-off.** On `span60`, 5-stacks at $s=60$ with 50–105 deposit stations (totals 3,000–6,300) show the full effect; 108 and 150 stations (6,480, 9,000; run_3c37c1b0fe94, run_c702d252a4bc, run_8eb1a3a5d439, run_6325c2288bd3, run_3e0d1fce759d) show none ($\pm0.0001$). The switch is in total sarn, not deposit length, $M$ or $G$: $s=30$ on 200 stations (total 6,000, $G=0.036$, run_16d3a28d21ef) is fully on ($-0.00148$, steps 49–99), while $s=60$ on 110 stations (6,600, $G=0.028$) is off. Threshold is sharp, in $(6300,6480]$; 6,400 is the round candidate.

## Claims
1. Baseline $\tau_{\rm loc}/M$ (built) / $\tau_{\rm loc}$ (`span`), ring vs line, holds for single kivs in all new runs to $\approx2\times10^{-4}$ fractional.
2. After onset at elapsed time $\approx5$ beats, a kiv whose release group (same station, same direction at $t=0$) has size $m>1$ has $\tau$ multiplied by $1-a(m-1)$, $a\approx2.6\times10^{-4}$, on departures with $s>0$, constant per step thereafter.
3. It depends on release-group $m$, not total $K$ (staggered 10 normal), not pairs (linear $m=2,3$), and not ongoing co-location (split stack fast both ways).
4. It does not grow, does not cap at 49 steps, is absent at $s=0$, and is present on native `span` at $s=20$.
5. It is switched off entirely for total deposited sarn $S$ above 6,300–6,480 (on at 6,300, off at 6,480; on at $30\times200$, off at $60\times110$), independent of $M$, $G$, deposit length and instrument in the ranges tested.
6. Sharp predictions: (a) with $S\le6300$ there is no speedup in the first $\approx$5 beats and a constant $-(2$–$3)\times10^{-4}(m-1)$ fractional speedup thereafter in $s>0$; (b) with $S\ge6480$ the stack is normal at all times; (c) $S=6400$ (e.g. $64\times100$) decides the round-threshold candidate; (d) opposite-direction groups at one station each behave as their own $m$, not $2m$; (e) a group released in $s>0$ later traversing $s=0$ is untested — the attached `predict` applies the factor only on $s>0$ departures.

## Discussion
Each rival model captured one projection (coincidence, $m-1$ at 50 steps, sharing) and missed the delay, release-group memory, $s>0$ requirement, native-`span` occurrence and total-sarn switch-off. Bracketing the switch-off, and testing an $s>0\to s=0$ transition, are the most valuable next steps. Data: run_ab09558bd0e1, run_3c54d6dff45a, run_f02bd6ccc9e4, run_ff4170fdf2af, run_4bba6f189923, run_b71f082d3f9e, run_e2ea0f25c765, run_dbac0af1788b, run_ed17cf7f1ff8, run_3a3f27f1ddee, run_81d7350bdfe0, run_101922b96bbb, run_27a05a460b5c, run_ce9cabe5aa17, run_2e2121faf673, run_694b652a9c49, run_9ee78166398f, run_8f9049c4dc3a, run_7854eabcfcc2, run_32f86a28a2e1, run_c672c655cbdc, run_2a364b509146, run_e920bc479838, run_d06b79c51ac8, run_440e44b5adb3, run_8eb1a3a5d439, run_6325c2288bd3, run_3e0d1fce759d, run_16d3a28d21ef, run_19908772ddf1, run_c702d252a4bc, run_dd018c9f7e5c, run_3c37c1b0fe94. Spend 3,972 credits.

--- theory.py ---
def predict(experiment):
    exp = experiment or {}
    known = {"span":2000,"deep60":2000,"wide60":2000,"span60":2000,"test60tot1000":2000,"test30tot3000":2000,"t30tot1000g50":2000,"spanclone":2000,"tot3000g25":2000,"t59tot1000g49":2000,"low10tot1000g5":2000,"n1000jun":1000,"win1000of2000":2000,"n1000w1000":1000,"n2000w1000":1000,"n2000w1000":2000,"n4000win":4000,"n300priya":300}
    inst = str(exp.get("instrument","")).strip().lower()
    try:
        n = int(exp.get("stations", 0) or 0)
    except Exception:
        n = 0
    if n <= 0:
        n = known.get(inst, 2000)
    sarn = {}
    S_total = 0.0
    for dep in exp.get("sarn", []) or []:
        try:
            amt = float(dep.get("amount", 0.0))
        except Exception:
            amt = 0.0
        if "station" in dep:
            st = int(dep["station"]); sarn[st] = sarn.get(st, 0.0) + amt; S_total += amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt; S_total += amt
    p, q = 0.030, 0.70
    def tau_loc(s):
        if s > 0:
            return (1.0 + p * s) ** (-q)
        if s < 0:
            v = 1.0 + p * s
            return v ** (-q) if v > 0 else 1.0
        return 1.0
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
    A = 2.6e-4
    T_ON = 5.0
    S_MAX = 6400.0
    effect_on = S_total <= S_MAX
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
        t = 0.0
        steps = 0
        while 0 <= x < n and steps < 5000000:
            steps += 1
            s_here = sarn.get(x, 0.0)
            tb = tau_base(s_here)
            frac = 1.0
            if effect_on and m > 1 and s_here > 0:
                frac = 1.0 - A * (m - 1)
            if effect_on and m > 1 and s_here > 0 and t < T_ON < t + tb:
                t_before = T_ON - t
                step_time = t_before + (tb - t_before) * frac
            elif effect_on and m > 1 and s_here > 0 and t >= T_ON:
                step_time = tb * frac
            else:
                step_time = tb
            t += step_time
            if t > duration:
                break
            gate = x if d == 1 else x - 1
            if built:
                gate %= n
            if gate in gates:
                gate_events.append([t, idx, gate, d])
            x = (x + d) % n if built else x + d
    gate_events.sort(key=lambda e: e[0])
    gauge = []
    gspec = exp.get("gauges", {}) or {}
    for tt in gspec.get("times", []) or []:
        for st in gspec.get("stations", []) or []:
            gauge.append([float(tt), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}
