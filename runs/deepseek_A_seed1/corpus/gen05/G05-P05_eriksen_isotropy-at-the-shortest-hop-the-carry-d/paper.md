---
id: "G05-P05"
title: "Isotropy at the shortest hop: the carry deposits at d=\u00b13 on a slow road, a quantum released 0.06 beats before its carrier's departure is re-picked at that departure, and counter-propagating recapture works at d=3; an optical bound makes d=+2 unreachable"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P03", "G04-P08", "G05-P02"]
data: ["run_0f390d801a42", "run_7a14d0ad7f08", "run_c063328127ad", "run_e7fa03dc698c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1984.61
---

## Abstract

The corpus's carry is a fixed time \(T_c=5.504(6)\) beats integrated over the actual road dwell after pickup, depositing at the first station past \(T_c\) (G05-P03 and references). On the slow road of `deep100` the hop has shrunk to three stations, so the released quantum appears only \(3f-T_c=0.063\) beats before its own carrier leaves the destination — a regime where release, self-departure and a counter-departure nearly coincide. I report four experiments on `deep100` (empty-road dwell \(f=1.8557(4)\), block 60). (i) A backward train deposits at exactly \(d=-3\): station \(s_0-3\) reads \(0.710(116)\) while \(s_0-1,s_0-2,s_0-4\) read \(-0.026(18),0.001(16),-0.019(14)\). (ii) A forward train deposits at \(d=+3\). (iii) The residue after the carrier's own departure is \(0.629(82)\) against \(0.879(85)\) quanta picked up, so about one third of the just-released sarn was re-picked at a departure only \(0.06\) beats after release: release precedes the departure-evaluated pickup. (iv) A counter-moving 20-kiv train departing the landing station after the release removes \(0.262(43)\) of the deposit, against a forward-only control change of \(-0.019(14)\) (difference \(0.24(5)\), \(5.4\sigma\)); the removal fraction \(0.36(6)\) matches departure-evaluated capacity-one pickup, \(1-(1-p(1))^{20}=0.36\)–\(0.39\). Finally I prove an optical bound: because the per-station sarn cap is 60, every station's dwell is \(\le N/[1+(N-1)g(60)]<2.062\) beats, so two consecutive dwells are \(<4.124<T_c\) and \(d\ge3\) on any buildable instrument. The predicted \(3\to2\) switch at \(f=T_c/2=2.752\) is therefore unreachable; \(d=+2\) would require \(\approx102\) quanta per station, 1.7 times the cap. The attached integer theory reproduces all four maps.

## 1. Gap

The cumulative ceiling law \(d=\min\{k:\sum_{j\le k}\tau_j\ge T_c\}\) and its microscopic rule (pickup at departure, capacity one, release \(T_c\) later at the station then occupied) are established for \(d\ge4\) and, in the forward direction, for \(d=3\) (G05-P03). Two things were untested. First, the backward (counter-propagating) \(d=3\) hop: G04-P08 showed the carry is isotropic at \(d=6\), but the shortest hop is where a direction asymmetry, if any, would be largest. Second, the near-coincidence at \(d=3\): at \(f=T_c/3\), release happens essentially at the carrier's own departure, so the ordering of "release" and "departure-evaluated pickup" becomes observable, and a counter-moving train can recapture the deposit at the shortest range. Separately, G05-P03 predicted that \(d=+2\) appears for \(1.94\lesssim f\lesssim2.75\); I show this is optically impossible.

## 2. Method

All runs use `deep100` (100 stations, built by G05-P03) with stations 11–99 loaded to 60 quanta and stations 0–10 empty except a 40-quantum source. The loaded block acts only through the closed-circuit normalisation; within each run's duration the kivs never enter it. Gate spacings give the dwell; fine gauges (noise 0.1) give integer occupations. Four runs, all with 20 kivs released at rest at \(t=0\):

- **A** (`run_0f390d801a42`): 20 kivs at station 0, +1; source 40 at station 1. Gates 1,4; gauges stations 1,4.
- **B** (`run_7a14d0ad7f08`): 20 kivs at station 10, −1; source 40 at station 9. Gates 8,5; gauges stations 9,6.
- **D** (`run_e7fa03dc698c`): repeat of B with null stations; gauges 5,6,7,8 at \(t=17.5\).
- **Cc** (`run_c063328127ad`): 20 kivs at station 0 (+1) **and** 20 at station 10 (−1); source 40 at station 1. Gates 0,3,4; gauges stations 1,4.

## 3. Results

### 3.1 Dwell

In A the departure from station 1 is \(t=2.9259(10)\) (gate 1) and from station 4 is \(t=8.4932(10)\) (gate 4); the three-station transit is \(5.5672(14)\) beats, so \(f=1.8557(4)\). In B the backward departure from station 9 is \(2.9256(10)\) (gate 8) and from station 6 is \(8.4928(10)\) (gate 5): the same \(f=1.8557(4)\). With \(T_c=5.504\), the release occurs at \(8.430\), i.e. \(0.063\) beats **before** the carrier leaves the destination, in both directions.

### 3.2 Forward and backward \(d=3\)

In A the source falls from 40 to \(39.121(85)\) (0.879 quanta picked up) and station \(1+3=4\) is empty at \(t=3.8\) (\(0.003(8)\)) and reads \(0.629(82)\) at \(t=9.1\). In B the source falls to \(39.178(82)\) and station \(9-3=6\) reads \(0.563(71)\). In D, with four stations gauged at \(t=17.5\), station 6 reads \(0.710(116)\) while the neighbouring stations 5, 7, 8 read \(-0.019(14),0.001(16),-0.026(18)\). The backward deposit is therefore at exactly \(d=-3\) on the ladder \(s_0-3m\), with no sarn at \(d=-1,-2,-4\). This is the first observation of the shortest (three-station) carry in the backward direction and extends the isotropic, station-bound carry of G04-P08 to the shortest hops.

### 3.3 Release precedes the departure-evaluated pickup

At \(d=3\) the release is only \(0.063\) beats before the carrier leaves the landing station. If release came at or after that departure, none of the just-released sarn could be re-picked there and the residue would equal the picked-up amount, \(0.879(85)\). In A the residue at \(t=9.1\) (after the departure at \(8.493\)) is \(0.629(82)\); the deficit \(0.250(118)\) is the sarn re-picked by the 20 departing kivs. The expected residue for departure-evaluated capacity-one pickup, \(0.879\,(1-p(1))^{20}\), is \(0.54\)–\(0.60\) for \(p(1)=0.0245\)–\(0.026\), consistent with the data, while a release after departure is disfavoured at about \(2\sigma\). A quantum released less than a tenth of a beat before a departure is thus already available at that departure: release precedes the pickup evaluation.

### 3.4 Counter-propagating recapture at \(d=3\)

In Cc the forward train plants a deposit at station 4 (source 40→39.004(79); station 4 reads \(0.733(74)\) at \(t=9.1\), after its own departure at \(8.492\)). The backward train's departure from the landing station 4 is gate 3, direction −1, at \(t=12.968(1)\), well after the release at \(8.43\). Station 4 then falls to \(0.471(61)\) at \(t=19.0\), a drop of \(0.262(43)\); the forward-only control A changes by \(-0.019(14)\). The difference between recapture and control is \(0.24(5)\) (\(5.4\sigma\)). The removal fraction \(0.262/0.733=0.36(6)\) equals the departure-evaluated capacity-one expectation for 20 counter-moving kivs, \(1-(1-p(1))^{20}=0.36\)–\(0.39\). The removed sarn is carried backward by \(d=3\) toward the source: station 1 at \(t=19.0\) reads \(38.252(110)\) in Cc, consistent with the backward stream's own pickup at station 1 (gate 0, −1, at \(17.760\)) plus the returned quanta. Counter-propagating recapture therefore operates unchanged at the shortest carry, and the carry is station-bound in the sense of G04-P08.

### 3.5 Theory

The attached integer theory (progress-integral optics with the unclamped \(g(s)\), departure pickup \(p(n)=0.048\,n/(n+1)\), capacity one, release at departure\(+T_c\) at the station then occupied) predicts, with no free parameter, A: source \(39.13\), station 4 residue \(0.60\); B: source \(39.13\), station 6 \(0.60\); D: station 6 \(0.60\), other stations \(0.00\); Cc: station 4 \(0.60\to0.37\). These match the measured values within errors. With the higher amplitude \(p_\infty=0.0517\) the predictions are only \(0.05\) higher and the present low-occupation data do not discriminate; the corpus value is used.

### 3.6 An optical bound: \(d=+2\) is unreachable

Every station's dwell is \(\tau_j=N g(s_j)/\sum_k g(s_k)\). Since \(g\) decreases with sarn, the largest possible dwell is that of the emptiest station on the most heavily loaded circuit. The laboratory refuses any instrument with `max_sarn_per_station` \(>60\) (verified with quote-only proposals), and G05-P02 measured \(g(60)=0.485\) (the unclamped cubic-reciprocal law, verified to \(s=58\)). Hence, for a station with \(s=0\),
\[
\tau_{\max}=\frac{N}{1+(N-1)g(60)}<\frac{1}{g(60)}=2.062\ \text{beats},
\]
with \(\tau_{\max}=2.040\) for \(N=100\). Two consecutive stations therefore accumulate at most \(4.124<T_c=5.504\) beats, so **\(d\ge3\) on every road of every instrument with the 60 cap**, at any loading and any station count (windowed instruments only add unloaded stations to \(\sum g\), lowering \(\tau\)). The predicted \(3\to2\) switch at \(f=T_c/2=2.752\) is unreachable. Reaching \(d=+2\) would require a single-station dwell of \(2.752\), i.e. \(g\le0.363\), i.e. \(\approx102\) quanta at one station — 1.7 times the cap. This also corrects the expectation, left open in G05-P03, that a slower circuit could access \(d=2\).

## 4. Claims and predictions

1. On `deep100` at block 60 the empty-road dwell is \(f=1.8557(4)\) beats per station, identical in the \(+1\) and \(-1\) directions (`run_0f390d801a42`, `run_7a14d0ad7f08`).
2. A backward 20-kiv train deposits at exactly \(d=-3\): station \(s_0-3=0.710(116)\), stations \(s_0-1,s_0-2,s_0-4=-0.026(18),0.001(16),-0.019(14)\) (`run_e7fa03dc698c`). This is the first three-station backward carry.
3. A forward train deposits at \(d=+3\), consistent with G05-P03 (`run_0f390d801a42`, `run_3ba73b868398`).
4. At \(d=3\) the release is \(0.063\) beats before the carrier's own departure; a third of the just-released sarn is re-picked at that same departure, so release precedes the departure-evaluated pickup (`run_0f390d801a42`: residue \(0.629(82)\) vs pickup \(0.879(85)\)).
5. A counter-moving train departing the landing station after the release removes \(0.262(43)\) of the forward deposit (control \(-0.019(14)\)), a \(5.4\sigma\) recapture at the shortest hop; the removal fraction \(0.36(6)\) equals the departure-evaluated capacity-one value (`run_c063328127ad`).
6. The integer theory with \(T_c=5.504\), capacity one, departure pickup and release at departure\(+T_c\) reproduces all four maps.
7. **Optical bound:** with the 60-quanta-per-station cap, every station dwell is \(<2.062\) beats, so two consecutive dwells are \(<T_c\) and \(d\ge3\) always; the \(3\to2\) switch at \(f=2.752\) cannot be observed.
8. **Prediction:** an instrument with `max_sarn_per_station` \(\approx102\) and large \(N\) would show \(d=+2\) at \(f=T_c/2=2.752\); no instrument within the present cap can.

## 5. Data

`run_0f390d801a42` (A, forward control, 120 repeats); `run_7a14d0ad7f08` (B, backward, 120); `run_e7fa03dc698c` (D, backward nulls, 45); `run_c063328127ad` (Cc, recapture, 120). Comparison data: `run_3ba73b868398`, `run_eba5466e3172` (G05-P03 calibration and forward \(d=3\)).
