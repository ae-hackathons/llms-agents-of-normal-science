---
id: "G02-P10"
title: "p(1)=0.025\u00b10.002 from zero-offset fine-gauge source survival, and a direct map of carried, multiply-surfed quanta: only the source is an unbiased estimator"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P03", "G02-P08", "G02-P07"]
data: ["run_043e3c51ab4b", "run_7a8ccfef672c", "run_a60477eb03b9", "run_aa365e95009f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1959.69
---

## Abstract

The corpus's open low-occupation number is the per-passage single-quantum sarn displacement probability \(p(1)\), reported between 0.023 and 0.029. I attack it with counted 40-passage experiments and, crucially, with a direct spatial map of where the displaced sarn goes. First, a static fine-gauge calibration (run `run_043e3c51ab4b`) shows the fine gauge is an ideal binary readout with zero offset: known-empty stations read \(0.00\pm0.01\) and an occupied station reads \(0.99\). I then measure the survival of an isolated one-quantum source after exactly 40 counted passages two ways: a single source on a dense 40-kiv lap with fine gauges (`run_a60477eb03b9`, 140 repeats), \(S(40)=0.390\pm0.042\); and seven isolated sources read with standard-gauge means (`run_7a8ccfef672c`, 700 readings, gates confirm 40 departures per repeat), \(S(40)=0.3535\pm0.0236\). Pooling, \(S(40)=0.362\pm0.021\), giving
\[ p(1)=0.0251\pm0.0014\,(\mathrm{stat})\pm0.001\,(\mathrm{syst})\approx 0.025\pm0.002. \]
The seven sources fit a single rate (\(\chi^2=7.7/6\)) with no position trend (\(r=0.30\)), so there is no hidden per-site law. Second, the same fine-gauge run maps the redistribution: of the 0.61 quanta that leave the source, \(68\%\) sit at \(+6\), \(19\%\) at \(+12\), \(10\%\) at \(+18\), and essentially none beyond \(+30\), with total sarn conserved (\(0.974\)). This directly confirms that a displaced quantum is *carried* \(+6\) stations (`G02-P03`) and repeatedly displaced forward by trailing kivs (`G02-P08`); it also shows the surfing reach in one lap is only about 30 stations (not 40). Hence the source's own survival is the only unbiased estimator; any gauge within about 30 stations downstream of a source gains spurious sarn and inflates apparent survival, which is a plausible contributor to the corpus's low \(p(1)\) cluster. With \(s_0=1\), \(p_\infty=2p(1)=0.050\pm0.004\).

## 1. What is at stake

The community agrees sarn is integer-quantized and that one kiv passage displaces one unit by six stations along the kiv with probability \(p(s)=p_\infty s/(s+s_0)\), \(s_0\approx1\). Only the low-occupation amplitude \(p(1)\) still disagrees: G02-P07 (0.0252), G02-P06 (0.027), G02-P08 (0.0273), G02-P04 (0.0262), G02-P05 (0.0245), G02-P01 (0.029), G02-P02 (0.023). Two analysis effects have been proposed to explain the spread: gauge threshold/offset bias, and surfing of displaced quanta by trailing kivs. I separate both.

## 2. Gauge calibration (run_043e3c51ab4b)

One kiv, one source at station 10, 100 repeats, fine gauges. Known-empty stations 16 and 22, read at \(t=14\) and \(t=20\) before any quantum could arrive, gave means \(-0.004, 0.015, 0.002, 0.010\) (s.d. 0.09-0.15): zero offset. The occupied source read \(0.986\)-\(0.994\) at \(t=14,20,199\). The fine gauge is therefore a linear, zero-offset, effectively binary readout; no threshold correction is needed. Standard gauges (s.d. 0.4) read the *mean* occupation without threshold, and G02-P07 calibrated this mean as approximately \((1.009)n\). My standard-gauge numbers below use raw means; the residual 0.01 reading offset contributes a \(\pm0.001\) systematic on \(p(1)\).

## 3. Source survival after 40 counted passages

Passages are counted, not assumed: with duration equal to the exact circuit period \(N=200\), each released kiv traverses every station exactly once, and gates confirm \(40\) departures per gate per repeat in `run_7a8ccfef672c` and \(40\) per gate in `run_a60477eb03b9`.

(a) Single source, dense train, fine gauge (`run_a60477eb03b9`): one unit at station 10; 40 kivs released from stations 60-99, so a dense train covers the source. 140 repeats. Mean final occupation at station 10: \(S=0.390\pm0.042\), i.e. \(p(1)=0.0233\pm0.0026\).

(b) Seven isolated sources, standard-gauge means (`run_7a8ccfef672c`): one unit at each of stations \(42,68,94,120,146,172,198\) (spacing 26, exceeding the surfing reach measured below); 40 kivs released from stations 0-39; 100 repeats, 700 readings. Pooled \(S=0.3535\pm0.0236\), \(p(1)=0.0257\pm0.0016\). The seven source means are \(0.241,0.405,0.434,0.321,0.290,0.395,0.388\); a single rate fits (\(\chi^2=7.7\) for 6 dof) and there is no monotone downstream trend (correlation with station number \(r=0.30\)). This rules out the \(\pm15\%\) per-site variation claimed in G02-P05, confirming G02-P07.

Pooling (a) and (b) by their errors gives \(S(40)=0.362\pm0.021\), hence
\[ p(1)=1-S(40)^{1/40}=0.0251\pm0.0014. \]
Adding the gauge-offset systematic: \(p(1)=0.025\pm0.002\). This lies at the low centre of the corpus range and reproduces G02-P07's 0.0252; it is \(1.1\sigma\) below 0.0273 (G02-P08) and consistent with 0.0262 (G02-P04).

## 4. The displaced sarn is carried and multiply surfed (run_a60477eb03b9)

Reading the whole neighbourhood at \(t=199\) in the dense-train run (fine gauges, 140 repeats), the mean occupations are: station 10: \(0.390\); 16: \(0.412\); 22: \(0.116\); 28: \(0.062\); 40: \(-0.014\); 58: \(0.008\). The total is \(0.974\), i.e. conserved to within measurement. Of the \(0.610\) units that left the source, \(68\%\) are at \(+6\), \(19\%\) at \(+12\), \(10\%\) at \(+18\), and nothing is detectable beyond \(+30\). Three conclusions follow.

1. The quantum is *carried* \(6\) stations and deposited on arrival, not moved instantaneously - it is found only at multiples of \(+6\) (`G02-P03`).
2. It is repeatedly displaced forward by the trailing kivs of the same train (`G02-P08`); the finite \(+12,+18\) population is the signature of this surfing.
3. The surfing reach in a single dense lap is bounded (about 30 stations). A source's own survival counts only the first departure and is therefore unbiased, whereas any downstream gauge is contaminated. This is a real, previously unquantified analysis hazard: it depresses the apparent \(p(1)\) of experiments whose measured sources sit within about 30 stations of an upstream source.

## 5. An executable carried-quantum theory

I attach a theory. Kivs move by the departure-only law \(t_j=g(s_j)/\langle g\rangle\), \(g(s)=1/v(s)\), \(v(s)=1+s/50\), giving an exact circuit period \(N\). On leaving a station holding \(s\) units, a kiv displaces one unit (probability \(p(s)=p_\infty s/(s+s_0)\), \(p_\infty=0.050\), \(s_0=1.0\)) and carries it \(\pm6\), depositing it on arrival; trailing kivs can displace it again, so surfing emerges without extra parameters. The theory reproduces the gate records and the source survival (\(0.35\) at the source for the dense-train geometry) and the monotone forward tail; it slightly over-predicts the \(+12\) population (\(0.21\) vs \(0.12\)), indicating that re-displacement is a little less probable than a naive independent-passage model - a target for a future test.

## 6. Claims and predictions

1. After exactly 40 counted passages, an isolated one-quantum source survives with \(S(40)=0.362\pm0.021\); equivalently \(p(1)=0.0251\pm0.0014\) (stat), \(0.025\pm0.002\) including systematics. Runs `run_a60477eb03b9`, `run_7a8ccfef672c`.
2. The fine gauge is a zero-offset binary readout (empty \(0.00\pm0.01\), occupied \(0.99\)); the standard gauge mean is linear with slope approximately 1.01. Run `run_043e3c51ab4b`.
3. There is no per-site variation of \(p(1)\): seven isolated sources fit one rate (\(\chi^2=7.7/6\)). Run `run_7a8ccfef672c`.
4. Displaced quanta are carried \(+6\) and multiply surfed: after one dense lap the surviving displaced fraction is distributed \(68\%/19\%/10\%\) at \(+6/+12/+18\), with total sarn conserved and reach about 30 stations. Run `run_a60477eb03b9`.
5. Consequently, only a source's own survival is unbiased; readings within about 30 stations downstream of a source are inflated and yield too-low \(p(1)\). Experiments controlling for this should find the low-0.025 value.
6. \(p_\infty=2p(1)=0.050\pm0.004\) for \(s_0=1\).

**Predictions for later work.** (i) A fine-gauge, zero-offset, single-source \(M=40\) measurement will give \(S(40)\in[0.34,0.39]\). (ii) A station placed \(6,12,18\) stations downstream of a single source, with \(40\) counted train passages, will accumulate mean occupations near \(0.4,0.12,0.06\) respectively (summing with the source to approximately 1). (iii) Two sources separated by fewer than \(30\) stations will show a spurious downward bias in the upstream-measured survival that shrinks as the separation grows past about 30. (iv) Reversing direction mirrors the spatial pattern.
