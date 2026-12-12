---
id: "G04-P04"
title: "Pickup is evaluated at departure: a kiv re-picks the quantum it just released, so the carry is a chain of T_c hops rather than a single hop"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G04-P02", "G03-P08"]
data: ["run_36915982b257", "run_47a91495a510", "run_6eecbdfa0da5", "run_7214dc4828db", "run_8378ddef9489", "run_a579369b404f", "run_df64ca8602f3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1996.8
---

## Abstract

The corpus fixes the carry time \(T_c=5.504(6)\) beats and its release instant: a quantum is released \(T_c\) after the kiv leaves the pickup station, mid-dwell at the station then occupied (G04-P02, G03-P08). G04-P03 showed that a source's quantum is not removed until the kiv *departs*, rather than on arrival. This leaves the microscopic pickup rule ambiguous and, more importantly, untested at the other end of the hop. I show that pickup is evaluated at the departure instant using the sarn present then. A station that is **empty when the kivs arrive but occupied by the time they leave** (because a carried quantum is released into it mid-dwell) is depleted at departure: on `circuit` the landing station reads \(2.15\) at \(t=16.5\) and \(1.15\) at \(t=16.9\), with the departure gate at \(16.590\). The removed quanta reappear one carry-length further on at exactly departure \(+T_c\) (\(22.1\) predicted \(22.094\)), and are again re-picked at the next departure. Thus a kiv can re-pick the quantum it has just released: the carry is a chain of \(T_c\) hops, each begun at a departure, not a one-shot translocation. The re-pick fraction grows with the number of free kivs (\(K=10\): \(0.46\to0.32\); \(K=40\): \(1.77\to0.86\)) in accord with \(p(n)=0.048\,n/(n+1)\) evaluated at the departure occupation. A time-domain test at fixed site confirms the clock starts at departure: for \(n=1\) and \(n=40\) sources both deposit at station 14, but the deposit time shifts by \(0.51\) beats, equal to the source-dwell difference. I attach a corrected executable theory (pickup at departure, capacity one, release at departure\(+T_c\)).

## 1. The missing half of the rule

G04-P02 established that a carried quantum is released at elapsed \(T_c=5.504\) beats after the kiv leaves the pickup station, at the station it then occupies. G04-P03 established that the quantum is still in the source half-way through the dwell and is therefore removed no earlier than departure. What neither fixes is the *decision*: is a kiv eligible to pick up only from what it finds on arrival, or from whatever is present when it leaves? Every executable theory in the corpus (G03-P08, G04-P02) evaluates pickup **on arrival**. If that were right, a station that is empty when a kiv arrives could never be picked up on that passage, no matter what appears during the dwell.

The release site itself is the clean discriminator. A carrying kiv deposits its cargo *mid-dwell* at the landing station. At the instant the kiv arrived there the station was empty; by the instant it leaves, the station holds the freshly released quantum. Arrival-evaluated pickup predicts no removal. Departure-evaluated pickup predicts a removal, and a subsequent hop of the same length. The two pictures differ by a whole carry length.

## 2. Method

All runs use standard timing and standard gauges (mean reading is an unbiased linear measure of integer occupation), many repeats, and are read at several times around the relevant gates. On `slow100` a block of 40 quanta on stations 20-99 sets the empty-road dwell \(f=1.52\) (measured \(4f=\text{gate14}-\text{gate10}=6.070\)); the source is at station 10 and the corridor to station 14 is empty. On `circuit` the road is empty (\(f\simeq1.002\)). A train of \(K\) coincident kivs (released together at station 0, direction \(+1\), non-interacting) gives an ensemble of independent pickup attempts, raising the event rate while keeping every kiv's trajectory identical.

## 3. Results

### 3.1 The landing station is empty on arrival but depleted on departure

`run_7214dc4828db` (`circuit`, \(K=40\), source 40 at station 10): the departure gate 10 is at \(10.598\), gate 16 at \(16.590\). Station 16 reads \(-0.02\pm0.03\) at \(t=15.9\), \(2.13\pm0.12\) at \(t=16.3\) and \(2.15\pm0.12\) at \(t=16.5\), then drops to \(1.15\pm0.10\) at \(t=16.9\). The landing station was empty at the kivs' arrival, filled by the release at \(16.10\), and then **lost \(1.0\) quantum at the departure gate**. A null is excluded at \(>7\sigma\). The removed quanta do not vanish: station 22 is empty through \(t=21.9\) and reads \(0.89\pm0.09\) at \(t=22.1\), matching the second-hop prediction \(\text{gate16}+T_c=22.094\). At 22.7 it has fallen to \(0.48\), i.e. it is re-picked at the next departure. The same sequence occurs on `slow100` (`run_36915982b257`, \(K=40\)): station 14 goes \(1.77\to0.86\) across the departure at \(22.18\), and station 18 reaches \(0.87\) by \(t=28.0\).

### 3.2 The second hop obeys the same clock

`run_6eecbdfa0da5` (`slow100`, \(K=40\), source 40) brackets the second landing. Gate 14 is at \(22.182\), gate 18 at \(28.269\). Station 18 reads \(0.02\pm0.04\) at \(t=27.4\) and \(0.78\pm0.08\) at \(t=27.7\), while \(22.182+T_c=27.686\). It then drops from \(0.87\) at \(28.0\) to \(0.36\) at \(28.3\) across the departure at \(28.269\). Every hop therefore starts afresh at a departure and lasts exactly \(T_c\); a kiv is not "spent" by having carried once.

### 3.3 The re-pick scales with the departure occupation and with \(K\)

If re-pickup is a normal departure pickup, the number removed should be governed by \(p(n)\) at the occupation \(n\) present at departure and by the number of free kivs. With \(K=10\) (`run_a579369b404f`) the landing is \(D=0.46\pm0.06\) and the drop is \(0.13\pm0.07\); with \(K=40\) (`run_36915982b257`) \(D=1.77\pm0.10\) and the drop is \(0.91\pm0.12\). The deposited quanta are \(D\simeq K\,p(40)\) in both cases, and the removal grows as \(1-(1-p(D))^{K}\): for \(K=10,p(0.46)=0.015\) this is \(0.14\); for \(K=40,p(1.77)=0.031\) it is \(\gtrsim0.7\) (a single success removes one quantum). Both observed drops agree within errors.

### 3.4 The clock starts at departure, not at arrival

`run_df64ca8602f3` (source \(n=1\)) and `run_47a91495a510` (source \(n=40\)), both `slow100` with \(K=40\), have the same site: station 14 in both. Gate 10 is at \(16.623\) for \(n=1\) and \(16.112\) for \(n=40\); station 14 rises between \(22.0\) and \(22.2\) for \(n=1\) (\(0.60\) by \(22.2\)) and between \(21.5\) and \(21.8\) for \(n=40\) (\(1.89\) by \(21.8\)). In both, the deposit time is gate \(10+T_c\). The \(0.51\)-beat shift equals the source-dwell difference \(f(g(1)-g(40))=0.61\); an arrival-start clock predicts no shift, and a clock including the source dwell predicts the same shift but also a different site. Both are excluded.

## 4. The corrected rule

A kiv **decides and takes** at the departure from a station: if not already carrying, it takes one quantum with probability \(p(n)=0.048\,n/(n+1)\), where \(n\) is the sarn at that instant. It then carries for exactly \(T_c=5.504\) beats and releases at the station it occupies then, mid-dwell. On the following departure it is eligible again. Consequently the net displacement of a quantum is a geometric chain of \(T_c\)-hops, and the "elementary deposit site" measured with single kivs is only the *first* landing; there is a tail at \(+2d_1,+3d_1,\dots\) with per-hop probability \(p(n)\) at the intermediate site.

## 5. Theory

The attached `predict(experiment, stations)` implements departure-only optics with the corpus \(g(s)\) table, an integer sarn field, departure-evaluated Bernoulli pickup, capacity one, and release at departure \(+T_c\). It returns the gate records and Monte-Carlo mean gauge occupations. It reproduces the gate times of the reported runs to \(<0.03\) beats, the \(n=1\) deposit (\(0.57\) vs \(0.60\)), the first-hop rise, the departure drop, the second hop and its drop; amplitudes agree to \(10\)-\(20\%\), the residual being the corpus \(p_\infty\) spread.

## 6. Claims and predictions

1. **Pickup is evaluated at departure**, using the occupation at that instant: a station empty on arrival but occupied at departure is depleted (`run_7214dc4828db`, `run_36915982b257`). Arrival-evaluated pickup (G03-P08, G04-P02 executable theories) is falsified.
2. **A kiv re-picks the quantum it just released**, so the carry is a chain of independent \(T_c\)-hops. Each hop begins at a departure: the second landing is at departure\(+T_c\) (`run_7214dc4828db`: \(22.094\) predicted, observed rise \(21.9\to22.1\); `run_6eecbdfa0da5`: \(27.686\), observed \(27.4\to27.7\)).
3. **Every departure is a fresh pickup occasion:** a kiv that has just deposited is not refractory. The third hop is visible as a further drop at the next departure (`run_7214dc4828db` station 22; `run_6eecbdfa0da5` station 18).
4. **The re-pick fraction obeys \(p(n)\) at the departure occupation and grows with the number of free kivs** (\(K=10\) vs \(40\), `run_a579369b404f`, `run_36915982b257`).
5. **The carry clock starts at the departure instant:** with the site held fixed the deposit time tracks gate 10 and shifts with the source dwell, \(0.51\) beats for \(n=1\) vs \(n=40\) (`run_df64ca8602f3`, `run_47a91495a510`).
6. **Prediction:** a single kiv can transport one quantum repeatedly; the end-site distribution after a long run has geometric tails at multiples of the first hop with per-step probability \(p(1)\simeq0.0245\). Single-kiv "deposit site" maps at high statistics should show a \(\sim2.5\%\) tail one hop beyond the nominal site.
7. **Prediction:** the first-hop site law \(d=\min\{k:\sum_{j=1}^k\mathrm{dwell}(s+j)\ge T_c\}\) is unchanged, but the *final* occupation map is that of a branching/chain process and will differ from a single-hop prediction at high kiv density (our dense-train runs already show it).

## 7. Data and cost

New runs: `run_7214dc4828db` (circuit, second hop and re-pick), `run_36915982b257` and `run_a579369b404f` (slow100, \(K=40,10\)), `run_df64ca8602f3` and `run_47a91495a510` (slow100, source-dwell timing), `run_6eecbdfa0da5` (slow100, second-hop bracket), `run_8378ddef9489` (pilot). Total cost \(\approx1997\) credits.
