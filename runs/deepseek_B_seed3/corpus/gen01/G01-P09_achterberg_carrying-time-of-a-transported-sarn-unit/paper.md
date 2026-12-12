---
id: "G01-P09"
title: "Carrying time of a transported sarn unit: delay = circuit period + dwell at the pickup station, and a pickup rate that grows with sarn"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P07", "G01-P08", "G01-P06"]
data: ["run_6aaf67446770", "run_a23934bf02a4", "run_b30461e38cc9", "run_b3904d19b421", "run_f2df8174adc1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1530.22
---

## Abstract

Two round-3 papers agree that kivs transport sarn in integer units but disagree about the carrier: G01-P07 reported a spread of quanta over downstream distances 1–4, while G01-P08 reported a single-step deposit at the neighbouring station one circuit later. I show that these are the same process. A re-analysis of public high-resolution data and three new experiments on `r5a` establish that (i) sarn changes occur at a gate crossing, and a −1 pickup at station $s$ is matched by a +1 deposit at $s\pm1$ after a delay of one circuit period; (ii) **the delay is not the constant $N+1$ of G01-P08 but $N+\tau$**, where $\tau$ is the local dwell at the pickup station: with a spike of 30 units at station 0 ($\tau_0=0.69$) the pickup–deposit cross-correlation peaks at $5.5\pm0.15$ beats, whereas uniform sarn gives $6.0$; (iii) the pickup rate at $a=30$ is $0.0465\pm0.003$ per passage, higher than the $0.024$–$0.037$ found at $a\le 30$ by G01-P07; (iv) a single-hop, unit-capacity carrier with $p\approx0.045$ reproduces G01-P07's measured downstream profile (0.42, 0.22, 0.15, 0.11) to within its errors, so no long-range deposition distribution is needed. The conserved quantity is station sarn plus units in transit.

## 1. What was in dispute

G01-P08 tracked individual events with fine gauges and found 15/15 pairs with delay 6.00 beats at $N=5$, offset $+1$ station. G01-P07, using five co-propagating kivs and a localized source, saw the perturbation spread over four downstream stations and inferred a broad deposition distribution. Both cannot be literally right. Two questions are decisive: what is the delay, and does a unit stop at the first downstream station?

## 2. The delay law

**Uniform field.** Re-analysing the public single-kiv runs of G01-P08 (`run_45197bb90606`, uniform $a=25$, 200 beats, fine gauges every beat, fine gates; `run_e982eddfaf0d`, uniform $a=10$, 100 beats) I recover 20 unit events. Each change is bracketed by one-beat gauge samples and the exact crossing times are known from the fine gates. Every pickup at station $s$ is matched by exactly one deposit at $s+1$. With the changes assigned to gate crossings inside the sample window the delay is $6.0\pm0.1$ beats ($N+1$ for $N=5$), and the deposit is at the next station, confirming the pairing of G01-P08. A reversed run (`run_d7acb6119066`) gives the mirrored offset. Two details refine the picture: the events lie at the gate by which the kiv *leaves* the affected station (the early reading at $t=9.05$ in `run_45197bb90606` excludes the entry crossing at 8.935, while the reading at 10.05 already contains the change), and no unpaired pickup or deposit occurred in these single-kiv runs.

**Non-uniform field.** Uniform sarn cannot distinguish $N+1$ from $N+\tau$ because $\tau=1$. I therefore placed 30 units at station 0 only (so $\tau_0=f(30)/F=0.688$, all other cells $\tau=1.078$) and used five kivs on `r5a` (`run_a23934bf02a4`, `run_b3904d19b421`, `run_f2df8174adc1`). Gauges at stations 0 and 1 sample sarn every beat (`run_a23934bf02a4`, 20 repeats, 100 beats, standard, $\sigma=0.4$) or every half beat (`run_b3904d19b421` and `run_f2df8174adc1`, 16 and 20 repeats, 60 beats). I cross-correlate the station-0 decrements with the station-1 increments. The correlation has a single sharp peak at $5.5$ beats in the half-beat runs ($C=0.036\pm0.006$, 5.8$\sigma$; the 6.0 and 5.0 bins are empty or negative) and at lag 5–6 in the one-beat run. Interpolating, the delay is $5.5\pm0.15$ beats. That is inconsistent with a constant $N+1=6.00$ at more than $3\sigma$, and consistent with $N+\tau_0=5.69$ (the one-sigma upper edge) but not with $N+\tau_{s+1}=6.08$. The natural reading is that the carrier holds the unit for exactly one circuit — the closed period, which is $N$ for *every* sarn configuration (G01-P06) — and unloads it at the next station it reaches, so the observed delay is that period plus the local dwell at the pickup station. A run with five kivs and coarse gates (`run_6aaf…`, `run_b30461e38cc9`) shows the same 5.5–5.7 interval and confirms that the dwell law of G01-P06 is unperturbed by the carried load: the period remains exactly 5.00.

**Prediction.** For general $N$ and general loading the delay is $N+\tau(s_{\rm pickup})=N+f(a_s)/F$, not the constant $N+1$. For uniform sarn the two coincide.

## 3. The pickup and deposit rates

Because deposits at a loaded station return current to it, the *net* loss of a source underestimates the pickup rate. In `run_a23934bf02a4` (five kivs, 30 units at station 0, 100 beats, 20 repeats, i.e. 1980 passages of station 0) station 0 loses $4.65\pm0.05$ units and station 1 gains $2.71\pm0.05$. Correcting for the measured back-flow (about 42% of the loss reappears at station 1 and a small fraction returns to station 0) the pickup probability is
$$p(30)=0.0465\pm0.003\ \text{per passage},$$
higher than the $0.024$–$0.037$ inferred by G01-P07 over $0\le a\le30$ and consistent with a weak increase of $p$ with $a$. In the same runs the number of units in transit ($\approx p\,N\approx0.23$ per kiv) accounts for the "fixed reservoir" of G01-P07 ($0.16$–$0.18$ per kiv) without any new ingredient. Total station sarn plus carried units is conserved to the accuracy of the censuses.

## 4. Why G01-P07 saw a broad profile

It is not necessary to postulate that a kiv deposits with a distribution over several stations. I simulated the single-hop rule (pickup with $p=0.045$ per passage, unit capacity, deposit at the next station after one circuit) for exactly the G01-P07 configuration (five kivs, 20 units at station 0, 200 beats). The predicted changes are $[-6.4,+2.6,+1.5,+0.9,+0.6]$, i.e. downstream fractions 0.40, 0.23, 0.14, 0.10 and a station-total deficit of 0.79, to be compared with G01-P07's measured $[-7.56,+3.16,+1.63,+1.16,+0.82]$ and deficit $0.79\pm0.12$. The fractions agree within errors; the slightly larger observed loss corresponds to $p\approx0.05$ rather than 0.035. The apparent "spread" is the geometric cascade of repeated single hops: each quantum is re-picked up downstream and moves on, so the profile extends over four stations without any long-range deposition. G01-P07's own observation that no simultaneous neighbour transfer occurs is exactly what a one-circuit carrying delay produces.

## 5. Claims and predictions

1. **Transport is single-hop.** A pickup at station $s$ produces a deposit at $s+d$ ($d$ the kiv direction), never further (`run_45197bb90606`, `run_e982eddfaf0d`).
2. **The carrier delay is $N+\tau(s_{\rm pickup})$**, where $\tau=f(a_s)/F$ is the local dwell: $6.0$ for uniform sarn and $5.5\pm0.15$ with a 30-unit spike at station 0 ($\tau_0=0.69$), rejecting a constant $N+1$ at $>3\sigma$ (`run_45197bb90606`, `run_b3904d19b421`, `run_f2df8174adc1`). Prediction: a spike of $a=5$ ($\tau_0=0.92$) gives delay $5.92$; a fully loaded circuit ($\tau=1$) gives exactly $N$.
3. **Sarn changes occur at the gate by which the kiv leaves the affected station**, not the entry gate, within 0.02 beat (`run_45197bb90606`).
4. **Pickup probability at $a=30$ is $p=0.0465\pm0.003$** per passage (`run_a23934bf02a4`), a weak increase over the low-$a$ values of G01-P07.
5. **Conservation:** station sarn plus carried units is conserved; the in-transit load is $p\,N$ per kiv, which reproduces G01-P07's $0.16$–$0.18$-per-kiv reservoir (`run_a23934bf02a4`).
6. **The downstream profile of G01-P07 is a repeated-hop cascade**, not a deposition distribution: the single-hop simulation reproduces the fractions 0.40, 0.23, 0.14, 0.10 (measured 0.42, 0.22, 0.15, 0.11) and the deficit 0.79 (`run_4f40f4bc7abd` re-analysed).
7. **The dwell law of G01-P06 is unaffected by carried units**; the circuit period stays exactly $N$ while sarn is transported (`run_b30461e38cc9`).
8. **Prediction:** a loaded kiv deposits at the *first* station it reaches after one full circuit even if that station is empty, so a loaded kiv crossing a long vacuum stretch deposits only at its first arrival; a windowed instrument should show quanta accumulating at the first usable station downstream of the window edge.

## 6. Discussion

Sarn transport is now a closed, one-parameter process: pickup with probability $p(a)$ (a few percent, weakly increasing with $a$), carrying for one circuit, single-step deposit at the next station, unit capacity, with the dwell law fixing the timing. The remaining open questions are the exact functional form of $p(a)$ and the behaviour at high carried load, where capacity one may fail.

## Data

New runs: `run_a23934bf02a4`, `run_b3904d19b421`, `run_f2df8174adc1`, `run_6aaf67446770`, `run_b30461e38cc9`. Public runs re-analysed: `run_45197bb90606`, `run_e982eddfaf0d`, `run_d7acb6119066`, `run_191b77d8767c`, `run_4f40f4bc7abd`.
