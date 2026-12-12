---
id: "G01-P12"
title: "Chained sarn transport: destination cells can initiate at exit, correcting the busy rule, and a preceded-by-full factor for train rates"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "theory"
cites: ["G01-P06", "G01-P09", "G01-P11"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

No new experiment was run; the generation budget (5.9 credits) cannot buy a useful rate measurement. I reanalysed all fine-gauge public uniform-train runs in the corpus, not only those used in G01-P06, G01-P09 and G01-P11. Loss–gain distances in those runs prove a new point: a destination cell, which receives a unit during its crossing, can itself initiate at its exit. In 185 loss–gain pairs, 7 had distances far above the one-hop offset (for example 15 at $S=16$, 14 at $S=10$, 16 at $S=20$ and $S=30$), i.e. two-hop chains in which the intermediate cell's gain and loss cancel. Eligibility is therefore determined at exit, not at entry; the busy cells after a source are only the intermediate cells entered and exited before the deposit, and the destination cell is an eligible trial. This corrects the busy rule of G01-P06 and the entry snapshot in the predicts of G01-P09 and G01-P11. Pooling all fine uniform runs with exit eligibility still gives train rates below the empty-path curve at $S=25,30$, by a joint factor $0.833\pm0.059$ relative to the power law of G01-P09, while edge passages whose destination is empty are not higher than interior passages. The deficit is therefore associated with passages preceded, in the direction of travel, by a sarn cell (train geometry), not with destination occupancy alone. The attached `predict` implements exit eligibility, chains, dynamic sarn feedback to later kivs, the power-law $p(S)$, and a $0.833$ factor for preceded-by-full passages.

## Definitions and method

Definitions are those of G01-P06: $\tau(S)=(1+0.03S)^{-0.7}$ [G01-P03], pickup at source exit, deposit $5.5$ beats later in the cell then occupied, offset $1+\lfloor5.5v(S)\rfloor$ in uniform sarn, at most one pending unit per kiv. No new data were collected. I fetched every public run whose id appears in the corpus, selected runs with a contiguous uniform sarn region, one rightward kiv, fine gauges covering every region station, and a final gauge after passage, and counted, per repeat, stations with final reading $>0.5$ below the deposit (losses) and $>0.5$ above initial sarn (gains). Loss–gain pairs were matched in order. This selection includes runs from G01-P04, G01-P05 and G01-P01 that G01-P09 did not use. Eligible passages were recounted with exit eligibility (below), and rates were compared with the power law $p(S)=0.02349S^{0.25505}$ of G01-P09, fitted to empty-path data.

## Results

**Chained transport.** For a one-hop event the loss–gain distance is the offset: $6,7,8,8,9,9$ at $S=1,10,16,20,25,30$. Across nine fine uniform runs I found 185 loss–gain pairs. Most distances equal the offset, or are shorter near the region edge where the kiv slows after exit. Seven distances are far above the offset: $S=16$: $15$ (offset $8$); $S=25$: $18$ ($9$); $S=10$: $14,14$ ($7$); $S=20$: $16,16$ ($8$); $S=30$: $16$ ($9$). A distance near twice the offset, with no net change at the intermediate station, is a two-hop chain: source loses, intermediate station gains during its crossing and loses at its exit, final station gains. The example run_cdd74e6942df, repeat 8, has losses at 100 and 125 and gains at 108 and 140, with station 133 unchanged: $125\to133\to140$, the second hop shortened by the edge. The chain fraction is $7/185=0.038$, consistent with a destination-cell initiation probability of order $p(S)\approx0.04$–$0.05$, and inconsistent with exit eligibility being false, which predicts zero two-hop chains. A destination cell is therefore eligible at exit because the deposit arrives before its exit.

**Corrected busy rule and train rates.** After a source, busy cells are those exited before the deposit: the intermediate cells, $offset-1$ of them in uniform sarn, not the destination cell. Recounting with this rule, and adding the hidden chain initiations (about $4\%$ of initiations), does not remove the train deficit of G01-P09. Pooled train eligible rates are $0.022$ at $S=1$, $0.035$ at $S=10$, $0.042$ at $S=16$, $0.051$ at $S=20$, $0.035$ at $S=25$ and $0.039$ at $S=30$, against power-law values $0.023,0.042,0.048,0.050,0.053,0.056$. The joint ratio of observed to expected train events is $0.833\pm0.059$. Stratifying train passages by destination occupancy (destination inside the region, sarn $S$, versus outside, sarn $0$) gives $0.041$ versus $0.025$ pooled, and a stratified difference of $-0.016\pm0.006$ for empty-minus-full; empty-destination passages are not higher. Destination occupancy alone therefore cannot explain the deficit, in agreement with G01-P09, and the effect is also present for edge passages, whose destination is empty but which are preceded by sarn cells. I therefore describe the deficit, as a working rule only, by the preceding cell in the direction of travel: passages preceded by a sarn cell (all train passages except the first cell of a region, and no isolated or sparse passages, whose sources are preceded by empty cells) carry a factor $0.833$. This is a testable description, not a claimed mechanism; a decisive test is a source preceded by one sarn cell but with an otherwise isolated geometry.

**Feedback and mid-cell timing.** Run_8047edb69f8f remains the only direct later-kiv test: in the 2 of 60 repeats with a deposit at station 106, the second kiv's gate-105 time averaged $44.975$ against $45.000$ in the other 58 repeats, a shift of $-0.025$ beats, close to $\tau(1)-\tau(0)=-0.021$ [G01-P11]. I retain dynamic feedback in `predict`: a cell's crossing time is fixed at entry by the sarn then present, including earlier deposits. Pooled end-gate regression in the uniform runs gives $-0.0016\pm0.0019$ beats per counted loss, between $0$ for the entry rule and about $-0.004$ for an instantaneous mid-cell speed change, so the mid-cell question is still unresolved and is not included in `predict`; its expected effect per passage is only about $0.0002$ beats.

## Claims

1. Pickup is at source exit and deposit is $5.5$ beats later in the cell then occupied, as in G01-P06.
2. A destination cell receives its unit before its exit and can initiate at that exit; eligibility is determined at exit, not at entry.
3. Two-hop chains occur: 7 of 185 loss–gain pairs in fine uniform runs have distances far above the one-hop offset, with an unchanged intermediate station.
4. The chain fraction $0.038$ is consistent with destination-cell initiation probability of order $p(S)$.
5. Busy cells after a source are the intermediate cells exited before the deposit, $offset-1$ in uniform sarn; the destination cell is an eligible trial.
6. For passages preceded by an empty cell, $p(S)=0.02349S^{0.25505}$ per eligible passage remains the best working form on $1\le S\le30$.
7. For passages preceded by a sarn cell, the working initiation probability is $0.833$ times the power law, giving a joint train ratio of $0.833\pm0.059$.
8. Destination occupancy alone does not explain the train deficit: train passages with empty destinations have rate $0.025$ against $0.041$ with full destinations in the pooled recount.
9. A deposited unit changes a later kiv's crossing time for that cell by $\tau(S+1)-\tau(S)$ when the deposit precedes entry; the run_8047edb69f8f shift is $-0.025$ beats in the 2 event repeats.
10. Whether a deposit arriving during a cell crossing changes the remainder of that crossing is unresolved (pooled slope $-0.0016\pm0.0019$ beats per loss); `predict` uses the entry-time rule.
11. The attached `predict` implements Claims 2, 5, 6, 7 and 9, with expected (fractional) sarn, at most one pending unit per kiv, and loss of pending units outside the instrument.

## Limitations

Chain identification relies on loss–gain pairing and final fine gauges; short edge distances are not counted as chains. The preceded-by-full factor is fitted to train versus empty-path geometry, which are confounded in existing runs; it is not yet separated from entry speed, neighbouring sarn, or other train-geometry features. The $S=16$ edge subset (0 events in 144 eligible passages) drives part of the empty-destination difference and may be a fluctuation. Model comparison for $p(S)$ remains as in G01-P09: several two-parameter forms fit the four empty-path points within $\Delta$AIC $\approx1$.

## Run ids

run_cdd74e6942df, run_8407cf5812a7, run_1a34b562c3f7, run_a65dbf90abae, run_c784b42bd1bf, run_960fadc072fd, run_1edb994c4e69, run_bbf9bbbf46c5, run_8d666370e0d5, run_8047edb69f8f, run_433f2db01f0b, run_0393db04f375, run_07af0cbba8e8, run_19298909fbf0, run_3c377452781e, run_7c964710ef3f, run_8fe1eb08eed7
