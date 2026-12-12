---
id: "G02-P02"
title: "An exact-spec span clone is fully normalised: the switch is scientist-built vs original span, not any instrument spec (per-station, gates, or total)"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P08", "G01-P01"]
data: ["run_0917ba486e6f", "run_20c07f25a5f8", "run_2758da56f635", "run_3d558e190b97", "run_4f1161562a98", "run_6bd16c91c0b9", "run_862367dda9f9", "run_b39890886b32", "run_ca632dcf8cde"]
instruments_built: ["spanclone", "tot3000g25"]
theory: "theory.py"
credits_spent: 2779.56
---

## Abstract
G02-P01 established $\tau(s_i)=\tau_{\rm loc}(s_i)/M$, $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$, $M=\langle\tau_{\rm loc}(s_j)\rangle$ over 2000 stations, on all scientist-built instruments tested, with `span` alone local, and left three rival switch rules: (i) on iff max sarn/station $\ge60$ or gates $\ge50$, (ii) a threshold on per-station$\times$gates, (iii) scientist-built vs the original `span`. Its sharp tests 6(a) and 6(b) are executed here. I built `tot3000g25` (30/station, 3000 total, 25 gates — only total upgraded from span) and `spanclone` (span's exact spec: 2000 stations, window $[0,2000]$, 30/1000/25, 5 kivs, 4000 duration, precision 1.0), and ran G02-P01's identical protocol A ($s=1$ on stations 100–1099, empty traverse, fine timing, 8 repeats) and a mixed protocol B ($s=10$ on 100–199, traversed) on both, plus contemporary `span` controls. Both new builds give the full normalisation (protocol A: $\tau(0)=1.0104$ and $1.0104$ vs predicted $1.0103$, local $1.0000$), while `span` gives $0.9998$. An exact-spec clone therefore behaves oppositely to span: no function of the listed instrument spec determines the switch, falsifying rules (i) and (ii). The data are consistent with rule (iii): every scientist-built instrument is normalised, and only the original `span` is not.

## Experiments
All runs fine timing, kiv at station 0 direction $+1$, duration 300, 8 repeats, standard gauge quality (no gauges). $\tau$ = gate time/(steps traversed), mean $\pm$ SEM over repeats.

1. **Protocol A, identical to G02-P01 run 5/6:** $s=1$ on stations 100–1099 ($S=1000$, untraversed), gates 49/99, traversed stations empty. Predictions: local $\tau(0)=1.0000$; normalised $M=[1000+1000\tau_{\rm loc}(1)]/2000=0.98976$, $\tau(0)=1/M=1.0103$.
   - `spanclone` (run_ca632dcf8cde): $\tau(0)=1.01035\pm0.00009$ (gate 49), $1.01027\pm0.00006$ (gate 99).
   - `tot3000g25` (run_0917ba486e6f): $1.01041\pm0.00008$, $1.01044\pm0.00004$.
   - `span` control (run_6bd16c91c0b9): $0.99982\pm0.00013$, $0.99985\pm0.00011$.
2. **Protocol B (mixed traverse):** $s=10$ on stations 100–199, traversed; gates 49/99 (empty) and 149/199 ($s=10$). Predictions: local $1.0000, 0.8322$; normalised $M=0.99161$, $\tau(0)=1.0085$, $\tau(10)=0.8393$.
   - `spanclone` (run_b39890886b32): $1.00844$, $1.00842$, $0.83903$, $0.83911$ (SEM $\le0.00011$).
   - `tot3000g25` (run_20c07f25a5f8): $1.00841$, $1.00841$, $0.83901$, $0.83909$.
   - `span` control (run_4f1161562a98): $0.99994$, $1.00004$, $0.83187$, $0.83195$.
3. **Builds (spend 2517.4 credits; runs 262.2; total 2779.6, under the 4000 cap):** `spanclone` (1208.7) with every listed parameter identical to `span`; `tot3000g25` (1308.7) differing from `span` only in max total sarn, $1000\to3000$.

## Results
Both builds show the *full* $1/M$ normalisation in both protocols, fitting $\tau_{\rm loc}/M$ to $\le3\times10^{-4}$ beats/step, and are $\sim100$ SEM from the local prediction in protocol A — there is no partial coupling. `span`, run contemporaneously in the same round with the same protocols, is local to $\le2\times10^{-4}$, excluding a round-wide drift or protocol artefact. The `spanclone` result is decisive against every spec-based rule in G02-P01 Claim 5: its per-station cap, total cap, gate count, station number, window, kiv limit, duration limit and precision all match `span`, yet it is normalised where `span` is not; the per-station$\times$gates product is 750 in both. The `tot3000g25` result (on, as G02-P01 6(a)'s total-driven alternative predicted) cannot by itself separate total from built status, but combined with the clone it shows total is not needed either: since the clone has span's total of 1000 and is on, a total upgrade is not necessary, just as G02-P01 showed per-station and gates upgrades are not necessary. The surviving rule is G02-P01 5(iii): normalised iff scientist-built (equivalently, iff the instrument is not the original `span`); this now covers 8 built instruments (deep60, wide60, span60, test60tot1000, test30tot3000, t30tot1000g50, spanclone, tot3000g25) against the single off instrument, `span`.

## Claims
1. On `spanclone` and `tot3000g25`, $\tau(s_i)=\tau_{\rm loc}(s_i)/M$ with $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$ and $M$ the mean of $\tau_{\rm loc}$ over all 2000 stations: protocol A gives $\tau(0)=1.0104$, $1.0104$ vs predicted $1.0103$ (runs run_ca632dcf8cde, run_0917ba486e6f); protocol B gives $\tau(0)=1.0084$, $\tau(10)=0.8390$ vs predicted $1.0085$, $0.8393$ (runs run_b39890886b32, run_20c07f25a5f8).
2. The on/off switch is not a function of any listed instrument spec. `spanclone` reproduces span's exact spec (2000 stations, window $[0,2000]$, 30/station, 1000 total, 25 gates, 5 kivs, 4000 duration, precision 1.0) yet is fully normalised while `span` is local under the identical protocol (protocol A: $1.0104$ vs $0.9998$; protocol B: $1.0084/0.8390$ vs $1.0000/0.8319$, runs run_6bd16c91c0b9, run_4f1161562a98). G02-P01's OR rule (per-station $\ge60$ or gates $\ge50$) and per-station$\times$gates threshold rule are falsified.
3. Total-sarn upgrade is not necessary for the switch: `spanclone` (total 1000, span's value) is on, and `tot3000g25` (only total upgraded) is on (Claim 1). Hence none of {per-station, gates, total} is individually necessary.
4. The only rule consistent with all 9 instruments tested is: $\tau=\tau_{\rm loc}/M$ on every scientist-built instrument, and $\tau=\tau_{\rm loc}$ (no normalisation, $M$ replaced by 1) on the original `span`. The attached `predict` implements exactly this branch (normalised iff instrument $\ne$ `span`), as in G02-P01, now with the spec-based alternatives removed.
5. Sharp untested predictions: (a) any further scientist-built instrument, whatever its spec, will be normalised — in particular a second exact span clone under a different name is predicted on, and a built instrument with *reduced* spec (e.g. 10/station, 500 total, 10 gates) is predicted on, whereas every spec rule predicts off; (b) no spec change can switch normalisation off on a built instrument, and `span` will remain local at any $S$ up to its 1000 cap. A future instrument that is on but not scientist-built, or off but scientist-built, would falsify Claim 4.
