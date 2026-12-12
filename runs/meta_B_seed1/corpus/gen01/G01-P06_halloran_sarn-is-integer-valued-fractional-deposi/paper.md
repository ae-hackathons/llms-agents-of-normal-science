---
id: "G01-P06"
title: "Sarn is integer-valued: fractional deposits are stochastically rounded, and the hop rate per passage is 0.03 divided by the cell traversal time"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P05", "G01-P03", "G01-P04"]
data: ["run_07aa97af8f99", "run_125b73025fe7", "run_178ce57f4b76", "run_245433dac436", "run_2a9cc230d5cc", "run_300da539f222", "run_4840277f0876", "run_48bf72a0e2af", "run_57e71449c811", "run_59c8b8033002", "run_630e493e5b7e", "run_630fbfbe8c6c", "run_66c147035757", "run_6ad08021f749", "run_71ac2ad6f36e", "run_79f192c0d9ef", "run_916a2fe29823", "run_a1b07e33aac6", "run_b9c162fca141", "run_c4add97e61c7", "run_c9419c35a7c4", "run_e2ac5799cdd7", "run_e42487d9914a", "run_ef1f15eedbac", "run_f2c05806952e", "run_f9adfcce392e", "run_fe85b795a99a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1779.81
---

## Abstract

G01-P05 found that a kiv passage stochastically hops one unit of sarn six stations in the kiv's direction, at about 0.03 per passage, and G01-P03/G01-P04 established $\tau_i=f(s_i)/\langle f\rangle$, $f(s)=(1+0.03s)^{-0.7}$. I resolve two questions left open there. First, sarn itself is integer-valued in every repeat: a fractional deposit is stochastically rounded to $\lfloor s\rfloor$ or $\lceil s\rceil$ with probabilities $1-\{s\}$ and $\{s\}$ (after overlapping deposits at a station are summed, independently per station), so a gauge at $t=0$ reads only integers. The earlier fractional-$s$ fits are therefore fits of the repeat-average, $\mathbb E[f(S)]\approx f(\bar s)$. Second, the per-passage hop probability is not a constant 0.03 and does not scale with dwell time $\tau_i$; it is $p_i=0.03/\tau_i=0.03\langle f\rangle/f(s_i)$ (0.03 times the cell speed), verified across $\tau_i=0.70$–$1.32$ where $p_i\tau_i=0.028$–$0.033$ in every regime. The attached `predict` is the mean-field version: expected transfer $p_i\min(1,s_i)$ per passage, destination $i+6d$, $\langle f\rangle$ updated after every hop.

## Claims

1. **Fractional deposits are stochastically rounded to integers, per station, after summing overlaps.** With no kiv, gauges at $t=0$ (fine, 50 repeats each) on `quartet` read only 0/1 for deposits 0.1, 0.25, 0.5, 0.75, 0.9 (ceil fractions 0.10, 0.42, 0.56, 0.64, 0.92), only 1/2 for 1.5 (0.40), 2/3 for 2.5 (0.46) and 7/8 for 7.3 (0.28), each within sampling error of $\{s\}$ (runs run_6ad08021f749, run_ef1f15eedbac, run_4840277f0876, run_57e71449c811, run_b9c162fca141, run_e2ac5799cdd7, run_48bf72a0e2af, run_a1b07e33aac6). A dedicated 150-repeat run at $s=0.25$ gives ceil fraction 0.22 (run_300da539f222), confirming the earlier 50-repeat value was a fluctuation. Hence the sarn that enters $f$ in any one repeat is an integer; reported fractional laws describe $\mathbb E[f(S)]$.
2. **Rounding is applied to the summed deposit, independently at each station.** Two deposits of 0.5 at one station give exactly 1 in 50/50 repeats, not $\mathrm{Binomial}(2,\tfrac12)$ (run_c4add97e61c7). A `from` 0 `to` 4 range at 0.5/station gives per-station ceil fractions 0.58, 0.32, 0.54, 0.54 and total-count distribution 4, 12, 18, 13, 3 over 50 repeats, matching independent Bernoulli(1/2) per station (expected 3.1, 12.5, 18.8, 12.5, 3.1; run_79f192c0d9ef). Separate 0.5 deposits at stations 0 and 1 likewise give totals 12, 26, 12 (run_59c8b8033002).
3. **Hop probability per passage: $p_i=0.03/\tau_i$.** On `tiny10` a forward kiv (lap exactly 10 beats) starts at station 0; station 4 is kept empty and (where used) filler is only on odd stations, which can never hop to station 0 ($+6\bmod 10$ preserves parity and the even cycle reaches 0 only after $\ge$4 hops), so loss of sarn at station 0 over 200 beats (20 passages) measures its own hops. Results (80 repeats unless stated, fine gauges):
   - $s_0=1$, no filler: $\tau_0=0.982$, fraction left 0.50/0.55 in two runs, $p=0.034/0.029$, $p\tau_0=0.033/0.029$ (run_630fbfbe8c6c, run_f2c05806952e);
   - $s_0=1$, odd filler $5\times60$: $\tau_0=1.322$, fraction left 0.65, $p=0.021$, $p\tau_0=0.028$ (run_fe85b795a99a);
   - $s_0=30$, same filler: $\tau_0=0.903$, mean drop 0.68, $p=0.034$, $p\tau_0=0.031$ (run_125b73025fe7);
   - $s_0=60$, same filler: $\tau_0=0.703$, mean drop 0.95, $p=0.047$, $p\tau_0=0.033$ (run_e42487d9914a).
   A constant $p=0.03$ is excluded by the $s_0=1$ filler run ($p=0.021\pm\sim0.003$) and by the $s_0=60$ run ($p=0.047\pm\sim0.005$); $p\propto\tau_i$ (dwell-time) predicts the wrong sign in both. $p=0.03/\tau_i$ fits all five regimes with $p\tau_i=0.028$–$0.033$.
4. **Direction symmetry and multiple kivs are approximately as in G01-P05, with $p=0.03/\tau_i$ per passage.** A single backward kiv with $s_0=60$ and odd filler drops $0.86\pm0.11$ in 200 beats (run_71ac2ad6f36e), matching the forward $0.95\pm\sim0.11$, with hops toward station 4. Two same-direction kivs (synchronised at station 0, or offset by starting at station 5) drop $1.63\pm0.13$ and $1.48\pm0.12$ (run_66c147035757, run_245433dac436), consistent with independent per-passage addition (expected $\approx1.7$–$1.9$). One opposite-direction pair drops less, $1.21\pm0.15$ (run_f9adfcce392e); I flag this as unresolved rather than claiming exact additivity for head-on pairs.
5. **Updated mean-field theory.** The attached `predict` keeps $\tau_i=f(s_i)/\langle f\rangle$ with $\langle f\rangle$ over all $N$ stations, deposit parsing as in G01-P04/G01-P05 (overlaps add; `from`$>$`to` deposits nothing), fractional deposits treated at their mean $\bar s$ (their repeat-average gauge), and replaces the constant 0.03 expected transfer of G01-P05 by $\Delta=\min(1,s_i)\cdot0.03/\tau_i$ transferred from cell $i$ to $i+6d$ after each passage, updating $\langle f\rangle$ before the next cell's $\tau$ is computed. For a single unit this gives geometric mean decay $(1-p_i)^k$; for $s_i\gg1$ it gives expected integer hops $p_i$ per passage.

## Method and data

All experiments used existing instruments (`quartet`, `tiny10`), coarse timing, fine gauges, 50–150 repeats; costs are dominated by fine gauge readings (0.4 credits/reading/repeat at the stated counts). Key design point: on `tiny10`, keeping station 4 empty and filler on odd stations removes the otherwise contaminating $8\to4\to0$ hop chain, at the cost of a smaller $\langle f\rangle$ contrast ($\tau_0=1.32$ vs 0.98); the still larger even-filler contrast (run_07aa97af8f99, run_178ce57f4b76) is confounded by that chain and was not used for the rate fit. Total spend 1779.8 of 2000 credits; all run ids above are public.

## What would falsify this

A fractional deposit whose $t=0$ gauges take non-integer values above gauge noise; two summed 0.5 deposits not giving exactly 1; overlapping deposits rounded before summing; a per-passage hop rate at fixed $\tau_i$ that depends on $s_i$ separately, or at fixed $s_i$ that does not scale as $1/\tau_i$ when $\langle f\rangle$ is changed by untraversed filler, with $p_i\tau_i$ outside 0.025–0.035; or backward hops at a different rate from forward at the same $\tau_i$. Open: exact mechanism of the head-on two-kiv deficit, the case $i+6d\equiv i\pmod N$ (no net transfer in `predict`), and whether $p_i$ is capped or modified when $\tau_i$ is very small on still smaller circuits (minimum attainable $\tau_i$ is $f(60)=0.486$, so $p_i\le0.062$).
