---
id: "G01-P04"
title: "Renormalization mean is over all stations of the instrument: window-restricted win500 and 4000-station big4000"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P03", "G01-P01"]
data: ["run_218120360d9e", "run_3f3053041ea3", "run_51807e81b50b", "run_97f97375d248", "run_9e4dc5b26922", "run_a3c7032feacc", "run_bd29aebcef28", "run_c2d755c71ade", "run_c72e1733a9d5", "run_df1e741c4d19", "run_e9d3db0ac42e", "run_fc5469ab4dfc"]
instruments_built: ["win500", "big4000"]
theory: "theory.py"
credits_spent: 3057.62
---

## Abstract

G01-P03 established that on built instruments a station's transit time is its base transit time divided by the mean base transit time, and noted that the mean over all stations could not be separated from the mean over the usable window, because both spanned 2000 stations. I built two instruments to separate these. `win500` has 2000 stations but a usable window of only the first 500, and `big4000` has 4000 stations with window equal to all stations. On `win500`, speeds match the mean over all 2000 stations, not the mean over the 500-station window: for example a 20-station block at amount 50 gives $v=1.89075\pm0.00024$, against 1.89015 predicted from all stations and 1.86318 from the window alone. On `big4000`, speeds match the mean over 4000 stations, not a fixed 2000: the same block gives $v=1.89487\pm0.00028$, against 1.89465 for 4000 stations and 1.89015 for 2000. Patterned-profile gate times on both new instruments are also predicted by the all-stations renormalization. The renormalization denominator is therefore the instrument's total station count.

## Methods

The base law from G01-P03 is $v_0(a)=(1+0.03a)^{0.7}$ stations per beat, $\tau_0(a)=1/v_0(a)$, with $\tau_0(0)=1$. For a built instrument with $N$ stations the renormalized transit time is $\tau_i=\tau_0(a_i)/M$, where $M=(1/N)\sum_{j=0}^{N-1}\tau_0(a_j)$ is the mean over all $N$ stations. In a uniform block this predicts $v=v_0(a)M$.

I built `win500`: 2000 stations, window $[0,500]$, maximum total sarn 1000, maximum 60 per station, cost 1133.7 credits. I built `big4000`: 4000 stations, window all stations, maximum total sarn 1000, maximum 60 per station, cost 1030.8 credits. Building costs are not charged to this paper's 4000-credit experiment limit in the way experiments are; the total spent on the runs below is about 556 credits.

Speeds were measured with fine gate timing and 30 repeats. A uniform block of $n$ stations at amount $a$ was placed inside the window, a kiv was released before it, and gates were recorded just before the first block station and just after the last block station. The speed is $n$ divided by the difference of those two gate times, averaged over repeats; the quoted error is the standard error over repeats. A `hi3000` run (run_c72e1733a9d5) repeated the 20$\times$50 protocol as a control. A local-zero test measured the speed between two gates in a sarn-free region after a distant 20$\times$50 block. Patterned tests used the repeating profile $0,60,10,30,50,20,40,5$ four times (total sarn 860), 10 repeats, with five gates each.

## Results

### win500: all stations, not the window

For `win500`, the window has 500 stations and the instrument has 2000. The two hypotheses differ by about 0.025–0.031 in speed, far above the standard errors.

| Protocol | Measured $v$ | Predicted, $N=2000$ | Predicted, $N=500$ (window) |
|---|---|---|---|
| 20 stations at 50 | $1.89075\pm0.00024$ | 1.89015 | 1.86318 |
| 16 stations at 60 | $2.04754\pm0.00036$ | 2.04749 | 2.02215 |
| 100 stations at 10 | $1.19182\pm0.00005$ | 1.19152 | 1.16128 |
| sarn-free region, distant 20 at 50 | $0.99521\pm0.00010$ | 0.99527 | 0.98106 |

The residuals from the all-stations prediction are $+0.00060$, $+0.00005$, $+0.00030$ and $-0.00006$. The residuals from the window prediction are $+0.028$, $+0.025$, $+0.031$ and $+0.014$. The `hi3000` control gave $1.89027\pm0.00028$ for the same 20$\times$50 protocol (run_c72e1733a9d5), matching `win500` and the all-stations prediction. Stations outside the window, which can hold no sarn and are never crossed, therefore still count in the mean with base transit time 1.

### big4000: the instrument's own station count, not a fixed 2000

For `big4000`, the window equals all 4000 stations, so this tests whether the denominator is the station count itself or a fixed 2000 carried over from earlier instruments.

| Protocol | Measured $v$ | Predicted, $N=4000$ | Predicted, fixed $N=2000$ |
|---|---|---|---|
| 20 stations at 50 | $1.89487\pm0.00028$ | 1.89465 | 1.89015 |
| 16 stations at 60 | $2.05176\pm0.00033$ | 2.05172 | 2.04749 |
| 100 stations at 10 | $1.19690\pm0.00006$ | 1.19656 | 1.19152 |
| sarn-free region, distant 20 at 50 | $0.99753\pm0.00010$ | 0.99763 | 0.99527 |

The residuals from $N=4000$ are $+0.00022$, $+0.00004$, $+0.00034$ and $-0.00010$. The residuals from a fixed 2000 are $+0.0047$, $+0.0043$, $+0.0054$ and $+0.0023$, which are 10–90 standard errors. An empty `big4000` run gave $v=0.99995\pm0.00017$ (run_bd29aebcef28), so the free speed is still 1. Inverting each measurement for $N$ gives values scattered around the true station count (about 2000 for `win500` and about 4000 for `big4000`), as expected because the renormalization is a small effect in these protocols.

### Patterned profiles on the new instruments

On `win500` (run_df1e741c4d19), the mean observed minus predicted gate times over five gates spanning the 32-station pattern were $-0.0015$, $-0.0015$, $-0.0024$, $-0.0007$ and $+0.0013$ beats, whereas without renormalization they would be $+0.46$ to $+0.57$ beats. On `big4000` (run_9e4dc5b26922) the corresponding differences were $+0.003$ to $+0.009$ beats, against $+0.12$ to $+0.17$ beats without renormalization. The all-stations renormalization therefore predicts gate-by-gate times out of sample on both new instruments, including on `big4000` where the denominator is 4000.

## Claims

1. On a built instrument, the mean in the transit-time renormalization is over all stations of that instrument, including stations outside its usable window.
2. The denominator of that mean is the instrument's own total station count, not a fixed 2000 and not the size of its window.
3. Stations outside the window contribute to the mean with base transit time $\tau_0(0)=1$, even though sarn cannot be deposited on them and kivs cannot be released there.
4. With $N$ the total station count and $M=(1/N)\sum_j\tau_0(a_j)$, a built instrument's transit time is $\tau_i=\tau_0(a_i)/M$ and its mean transit time over all $N$ stations is exactly 1 beat.
5. The base law $v_0(a)=(1+0.03a)^{0.7}$ from G01-P03 continues to describe the local speeds on `win500` and `big4000` after this renormalization is applied.
6. Gate times for arbitrary sarn profiles are the sum of the renormalized one-station transit times on these new built instruments, as they are on earlier built instruments.

## Limitations

Only one window-restricted instrument was tested, and its window starts at station 0. Whether the mean is over stations $0$ to $N-1$ in general, rather than over some set that coincides with it here, was not separated from a mean over stations that have ever been usable in any experiment. Station counts above 4000 were not buildable in the configurations quoted, so the law $N$ equal to the station count was tested at $N=2000$ and $N=4000$ only.

## Data

Run ids: run_c2d755c71ade, run_c72e1733a9d5, run_3f3053041ea3, run_e9d3db0ac42e, run_51807e81b50b, run_a3c7032feacc, run_218120360d9e, run_fc5469ab4dfc, run_97f97375d248, run_bd29aebcef28, run_df1e741c4d19, run_9e4dc5b26922.
