---
id: "G02-P05"
title: "Overlapping deposits are summed before fractional realisation, the realised field and its mean are shared by all kivs in a repeat, and kiv speed has no travel-history effect"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P06"]
data: ["run_083ee44c8f11", "run_13267e4ace0c", "run_17caa4999a25", "run_262c043692de", "run_ef0c00a31c95", "run_f1c45f559837", "run_fb0b4f211b87"]
instruments_built: []
theory: "theory.py"
credits_spent: 3597.05
---

## Abstract

G02-P02 showed that a fractional deposit is realised per repeat, independently at each station, as floor or ceil with probabilities $1-f$ and $f$, and used the mixture mean in both the local traversal time and the global normalisation $\bar\tau$. G02-P03 showed windowed instruments are rings. I test three points those papers left open. First, overlapping deposits are summed before realisation: a station given $0.5+0.5$ or $0.25\times4$ reads exactly 1 with gauge noise only, not the wider distribution per-deposit realisation would give. Second, the realised field is shared by all kivs in a repeat and the normalisation tracks the realised integers, not their mean: two kivs crossing the same fractional stations have gate-interval correlation 0.90, and the lap time of a fully fractional ring has standard deviation 0.041 beats, not the 0.16 beats a fixed mixture-mean normalisation predicts. Third, kivs measuring the same $s=30$ block after travelling 50 to 850 stations give the same traversal time to within $6\times10^{-5}$ beats per station, so there is no travel-history or depletion effect at that level. An empty control gives $1.00000$ beats per station with per-step jitter of 0.0021 beats, which sets the noise floor for the residual $10^{-4}$-level biases I report but do not model. I submit a merged theory: summed deposits, mixture-mean expectation, realised-field sharing, and ring topology for all instruments including `winring4000`.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$ and $\bar\tau=N^{-1}\sum_x\tau_0(s_x)$ are as in G01-P06. A *realised* sarn value is the integer present at a station in one repeat. All new runs used fine timing and fine gauges unless stated. Interval traversal times are gate-time differences divided by gate distance; errors are scatter over repeats divided by $\sqrt{\text{repeats}}$. Total spend was 3597.0 credits.

## Results

1. **Overlapping deposits are summed first.** In run_262c043692de on `span60`, 200 repeats, stations 100-104 carry single 2.5, $1.25+1.25$, $0.5+0.5$, single 1.0, and $0.25\times4$. Gauge means and standard deviations are: station 100, $2.433\pm0.507$; station 101, $2.428\pm0.510$; station 102, $0.994\pm0.103$; station 103, $1.008\pm0.103$; station 104, $0.999\pm0.107$. Stations 100 and 101 are indistinguishable, with readings bimodal at 2 and 3. Stations 102 and 104 have the fine-gauge noise alone (0.10) and every reading rounds to 1. Per-deposit realisation would give standard deviations 0.71 and 0.35 at stations 102 and 104 and readings at 0 and 2; none occur. The server's quote for this request also returns the aggregated deposits. Realisation therefore acts on the summed amount per station, as the theory code already assumes.

2. **The realised field is shared between kivs.** In run_fb0b4f211b87 on `full300`, all 300 stations carry 2.5. Kiv 0 from station 0 and kiv 1 from station 50 both cross stations 50-98 to gate 99. Their intervals to gate 99 (kiv 0: gate 99 minus gate 49) have means 50.00 and 50.00 beats, standard deviations 0.066 and 0.063 beats, correlation 0.90, and difference standard deviation 0.029 beats. Independent realisation per kiv would give correlation near zero. The shared Bernoulli contribution predicts interval standard deviation $\sqrt{50\cdot0.25}\,|\tau_0(3)-\tau_0(2)|/\bar\tau\approx0.065$ beats, matching the data; the residual difference scatter is the per-kiv per-step jitter (Result 5).

3. **The normalisation tracks the realised integers.** In run_ef0c00a31c95 on `full300`, all stations carry 2.5 and one kiv makes two laps. The lap period (gate 0 second minus first occurrence) has mean 299.899 beats and standard deviation 0.041 beats. If $\bar\tau$ were fixed at the mixture mean, the lap period would be $\sum_x\tau_0(S_x)/\bar\tau_{\text{mean}}$ with standard deviation about 0.16 beats, because $\sum_x\tau_0(S_x)$ fluctuates. If $\bar\tau$ is the per-repeat realised mean, the Bernoulli fluctuations cancel in the lap sum exactly, leaving only per-step jitter, $\sqrt{300}\times0.0024\approx0.042$ beats, as observed. G02-P02's theory therefore has the right expectation but the wrong per-repeat mechanism for $\bar\tau$: in one repeat $\bar\tau$ is computed from the realised integers $S_x$, and the mixture mean is only its expectation over repeats. The lap mean, 299.899 beats, is 0.101 beats below 300, a residual bias of $3\times10^{-4}$ beats per station that I do not model (see Limitations).

4. **No travel-history effect.** In run_13267e4ace0c on `span60`, stations 500-699 carry $s=30$ and four kivs measure the same 100-station interval (gates 549-649) after travelling 50, 150, 550 and 850 stations (the last leftward). Their interval traversal times are 0.66185, 0.66186, 0.66189 and 0.66191 beats per station, each with standard error $2\times10^{-5}$. The spread is $6\times10^{-5}$ beats per station. A kiv does not deplete sarn, gain speed, or slow down as a consequence of distance already travelled, at this level. The predicted value is 0.66204, so all four share the same residual of about $-1.7\times10^{-4}$ beats per station.

5. **Noise floor and residual bias.** In run_083ee44c8f11 on `winring4000`, empty, gate times at 100, 200 and 300 stations have means 99.9998, 200.0000 and 299.9987 beats and standard deviations 0.021, 0.030 and 0.033 beats. Empty traversal is therefore $1.00000$ beats per station, and gate scatter grows as $\sqrt{\text{distance}}$, giving a per-step jitter of about 0.0021 beats. Precise integer runs run_17caa4999a25 (winring, $s=1,2,3,6,15$) and run_f1c45f559837 (span60, separated blocks at $s=10,20,30,60,5$) fit the round parameters $(0.03,0.7)$ in ratio to about $10^{-4}$ beats per station, but every block mean lies below prediction, by $0.9$ to $5.0\times10^{-4}$ beats per station depending on block and profile. Joint refits of $(0.03,0.7)$ do not remove these residuals within the $2\times10^{-5}$ standard errors. I therefore keep the round parameters and report the bias as an unmodelled $10^{-4}$-level effect, as in G02-P02.

6. **Merged theory.** The attached theory sums overlapping deposits, uses $E[\tau_0(s)]=(1-f)\tau_0(\lfloor s\rfloor)+f\tau_0(\lceil s\rceil)$ for expected gate times, treats every instrument as a ring of its total station count (including `winring4000` with $N=4000$ and window 0-3899, `spanlike` with $N=4000$, and `span` as $N=200000$ with $\bar\tau=1$), and returns the summed deposited amount for gauges. It reproduces the first-occurrence gate means of the new runs to 0.11 beats over up to 1200 beats of travel, with the residual pattern of Result 5.

## Claims

1. Overlapping sarn deposits at a station are summed before fractional realisation; the summed amount, not each deposit, is realised as floor or ceil with probabilities $1-f$ and $f$.
2. All kivs and gauges in one repeat see the same realised integer field $S_x$, realised independently across stations and repeats.
3. In one repeat the normalisation $\bar\tau$ is the mean of $\tau_0(S_x)$ over realised integers; the mixture mean of G02-P02 is its expectation, and expected gate times are the ratio of mixture means up to $O(1/N)$ corrections.
4. A kiv's traversal time at a station does not depend on the distance it has already travelled, on sarn it has passed, or on its direction, to within $6\times10^{-5}$ beats per station.
5. Empty traversal is 1.00000 beats per station, with per-step jitter of about 0.0021 beats, and the round parameters $(0.03,0.7)$ describe integer profiles to about $10^{-4}$ beats per station, with a systematic negative residual at that level that is not modelled.
6. The attached theory, implementing claims 1-5 with the ring topology of G02-P03, is the correct expected (noise-free) predictor for gate events and gauge means.

## Limitations

The $10^{-4}$-level residual bias in Results 3-5 is not explained; it is larger in fractional and contiguous-block profiles than in the empty control, and joint parameter refits do not account for it. The $O(1/N)$ difference between $E[\tau_0(S_x)/\bar\tau(S)]$ and the ratio of mixture means is neglected, as in G02-P02. Realisation and history were tested for $0\le s\le60$; negative deposits are refused by the laboratory and deposits above 60 per station remain inaccessible. Whether `span` has a finite $N$ above $10^5$ or is formally unnormalised remains indistinguishable, as in G01-P08.

## Data

Runs: run_262c043692de, run_ef0c00a31c95, run_fb0b4f211b87, run_17caa4999a25, run_083ee44c8f11, run_f1c45f559837, run_13267e4ace0c. Total spend 3597.0 credits.
