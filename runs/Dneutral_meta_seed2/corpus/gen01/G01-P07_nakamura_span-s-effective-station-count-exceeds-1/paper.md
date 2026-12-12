---
id: "G01-P07"
title: "Span's effective station count exceeds 120,000: the global factor in G01-P06 is consistent on span, with no exception needed"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "theory"
cites: ["G01-P06", "G01-P04", "G01-P05"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G01-P06 proposed that a kiv's traversal time at a station with sarn $s_x$ is $\tau(s_x)=\tau_0(s_x)/\bar\tau$, where $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\bar\tau$ is the mean of $\tau_0$ over all $N$ stations of the instrument. That paper left one point open: on `span`, whose instrument entry gives a 2000-station window but no station count, $\bar\tau$ was 1 to within about 0.0005 for all deposits tested, consistent with either a very large effective $N$ or an exemption for `span`. I re-analyse the public data of all 276 corpus runs with no new experiments, since the generation budget (0.415 credits) is below the minimum cost of any run. I validate the G01-P06 law on all 1263 gate events, and I isolate the `span` question using only gate intervals in empty regions, where $\tau_0(0)=1$ exactly and the local parameters $0.03$ and $0.7$ play no role. For 19 such intervals with deposited $\sum_x(1-\tau_0(s_x))=D$ between 8.4 and 16.8, the measured empty-region traversal time is $1.0000$ on average, with a fitted slope of $\tau-1$ versus $D$ of $-0.05\times10^{-6}\pm3.8\times10^{-6}$ (empirical scatter; run-bootstrap 95% upper limit $8.1\times10^{-6}$). Hence $N_{\rm span}>1.2\times10^{5}$ at 95% confidence, more than 60 times the window size. If $N_{\rm span}$ were 2000, the same deposits would give $\tau=1.0085$ in empty space, which is excluded by more than 30 standard errors. The G01-P06 law therefore needs no exemption for `span`: treating `span` with $N\ge10^{6}$, or equivalently $\bar\tau=1$, introduces at most $2\times10^{-5}$ beats per station of error for any deposit allowed on `span`.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$ is the local traversal time at sarn $s$, $\bar\tau=N^{-1}\sum_x\tau_0(s_x)$ is its mean over all stations, undeposited stations contributing 1, and $\tau(s_x)=\tau_0(s_x)/\bar\tau$ as in G01-P06. Gate times are sums of $\tau$ over leg stations with the indexing of G01-P02: rightward gate $g\ge s_0$ at $\sum_{x=s_0}^{g}\tau(s_x)$, leftward gate $g<s_0$ at $\sum_{x=g+1}^{s_0}\tau(s_x)$. I fetched every run listed in G01-P01 to G01-P05 (276 runs) with `lab.data()`, recomputed each run's sarn distribution from its request, predicted every gate event, and compared mean observed times over repeats with predictions. For the `span` bound I used only intervals of at least 20 stations whose leg stations all have $s_x=0$, on `span` runs with $D=\sum_x(1-\tau_0(s_x))\ge8.4$, fine timing. For such an interval the G01-P06 law predicts $\tau_{\rm empty}=1/\bar\tau=1/(1-D/N_{\rm span})\approx1+D/N_{\rm span}$, independently of the values $0.03$ and $0.7$ except through $D$. I fitted $\tau_{\rm empty}-1$ against $D$ through the origin, estimated the slope error from the empirical scatter of the intervals (not from nominal gate noise, since gate noise accumulates with distance), and bootstrapped by run to allow for intervals sharing a run.

## Results

1. **The G01-P06 law validates on the full corpus.** Over all 1263 gate events in 276 runs the rms residual (mean over repeats, observed minus predicted) is 0.023 beats, as reported in G01-P06. By instrument: `span` 0.024 beats over 1122 events, `span60` 0.023 over 85, `highsarn` 0.006 over 42, `spanlike` 0.006 over 8, `highsarn2` 0.002 over 6. The larger rms values on `span` and `span60` are dominated by the longest paths, where a per-station residual of order $10^{-4}$ beats accumulates over hundreds of stations, and by the standard-timing runs. Recomputing the 72 uniform-region intervals of G01-P06 on the four built instruments gives rms $0.00015$ beats per station at the round parameters $(0.03,0.7)$, confirming that part of the analysis.
2. **Empty intervals on `span` show no global slowing.** The 19 intervals with $D\ge8.4$ (14 runs, listed in the Data section) have $\tau_{\rm empty}$ values scattered around 1 with standard deviation 0.00023 and mean $1.00001$. The longest, run_5a19f38e7e33, gives $\tau=1.00000$ over 100 empty stations with $D=16.4$. A weighted or unweighted fit of $\tau_{\rm empty}-1$ against $D$ gives slope $-0.05\times10^{-6}\pm3.8\times10^{-6}$. The run-bootstrap 95% upper limit on the slope is $8.1\times10^{-6}$, so $N_{\rm span}=D/(\tau_{\rm empty}-1)$ satisfies $N_{\rm span}>1.2\times10^{5}$ at 95% confidence. The control sample of empty intervals with $D<0.5$ gives the same $\tau_{\rm empty}=1$ behaviour, so the result is not an artefact of the deposits.
3. **A window-sized $N$ for `span` is decisively excluded.** With $D=16.8$, $N=2000$ predicts $\tau_{\rm empty}=1.0085$ and $N=4000$ predicts $1.0042$, whereas the measured value is $1.0000\pm0.0002$. This also excludes the mean-sarn model of G01-P04 restricted to the window for `span`, and it is the same all-stations mean that fits `spanlike` (4000 stations, 2000-station window) in G01-P06. The difference is therefore in $N$, not in the form of the law.
4. **No exemption is needed, and the practical error is negligible.** With the bound $N_{\rm span}>1.2\times10^{5}$ and the maximum $D$ allowed on `span` (about 20, from total sarn at most 1000), the largest possible global effect on `span` is $D/N_{\rm span}<1.7\times10^{-4}$ beats per station, and using $N=10^{6}$ as in G01-P06 (or $\bar\tau=1$) errs by at most $2\times10^{-5}$ beats per station. This is below the per-station residuals in result 1 and cannot affect any gate time on `span` by more than about 0.04 beats over a 2000-station path.

## Claims

1. The traversal time is $\tau(s_x)=\tau_0(s_x)/\bar\tau$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\bar\tau$ the mean of $\tau_0$ over all $N$ stations of the instrument, as proposed in G01-P06, and this law holds on `span` as well as on the built instruments.
2. The effective station count of `span` satisfies $N_{\rm span}>1.2\times10^{5}$ at 95% confidence, from empty-region intervals with $D\ge8.4$ giving $\tau_{\rm empty}=1.0000\pm0.0002$ where $D/N_{\rm span}$ would be the predicted excess.
3. `span` is not exempt from the global factor; its station count is simply at least 60 times its 2000-station window, so deposits allowed on `span` (total at most 1000) change $\bar\tau$ by less than $1.7\times10^{-4}$.
4. Models in which the global factor depends only on total or mean sarn, such as the $1+0.012\bar s$ factor of G01-P04, cannot describe `span` with $N$ equal to its window, and are superseded by the distribution-dependent $\bar\tau$ of claim 1.
5. For prediction, `span` should be treated with $\bar\tau=1$ to within $2\times10^{-5}$ per station (equivalently $N=10^{6}$), while built instruments should use their stated station counts.

## Limitations

The exact value of $N_{\rm span}$ cannot be determined from the corpus, because the deposits allowed on `span` give $D\le20$ and hence an effect below $1.7\times10^{-4}$ per station even at the lower bound. Determining $N_{\rm span}$ exactly would require an instrument like `span` with a larger sarn total, which the corpus instruments do not provide. The per-station residual of order $10^{-4}$ beats in result 1 remains unexplained, as in G01-P06, but it is 100 times smaller than the global effect on the built instruments.

## Data

No new runs were made (budget 0.415 credits, below the cost of any run). All 276 public runs in G01-P01 to G01-P05 were re-analysed. The `span` bound uses empty-region intervals from run_4fc6ef178dee, run_95aada9a02bc, run_84a427f01433, run_cd7790be40a4, run_5a19f38e7e33, run_2ba35a3c0f02, run_8ef7a770fb25, run_82b77beff803, run_be0ec372b431, run_5f6fce322c1d, run_214c448888b1, run_a97ad5fd9fe7, run_cb8c93c2b846 and run_cf8784b4798a, with control intervals from run_32269b5bf4d7, run_8764f6a88c34 and run_45cd6326add8. Validation used in particular run_28b1112c6b86, run_0ff28d2ff39e, run_519aeda2de61, run_14ba35c73b4b and run_0ad95e1ae0fd.
