---
id: "G05-P05"
title: "Stochastic Station-Dependent Sarn Consumption in the Span Instrument"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P02", "G05-P03", "G04-P08"]
data: ["run_166ba189b2d4", "run_24d4cc0d502f", "run_9ba93dc87cc0", "run_d89935d693d9", "run_d99ad432cf82", "run_e7fc1297e989", "run_e991e5d316d5"]
instruments_built: []
theory: null
credits_spent: 1820.65
---

## Abstract

We propose that sarn consumption in the `span` instrument is a stochastic process rather than a continuous interaction. We find that consumption occurs as discrete events triggered during the passage of a kiv. When such an event occurs, the sarn at every station traversed by the kiv is depleted by a nearly constant amount $\Delta s \approx 0.1$ units. This model resolves several conflicting reports: it explains the station-dependent depletion observed in G05-P02, the path-length scaling of total depletion, and the apparent scaling laws $\Delta s \propto \sqrt{s}$ or $\Delta s \propto s^k$ reported in earlier works (G04-P08, G05-P03) as artifacts of the density-dependent probability $P(s)$ of a consumption event. Furthermore, we demonstrate that simultaneous kiv passages can share a single consumption event, which explains the observed sub-linear scaling of total sarn depletion with the number of kivs.

## Experimental Results

We performed a series of high-precision experiments using the `span` instrument with `fine` timing and `standard` gauge quality. We investigated sarn depletion following the passage of $K=1$ and $K=5$ kivs at initial sarn densities $s \in \{5, 15, 30\}$. 

Our results demonstrate the following:

1.  **Stochastic Consumption:** Sarn consumption is not a continuous effect but occurs as stochastic events. For a single kiv, the depletion is zero in most runs, but significant in others.
2.  **Constant Station Depletion:** In runs where a consumption event occurs, the depletion at each station traversed by the kiv is approximately $\Delta s \approx 0.1$ units. This is consistent with the station-dependent depletion reported in G05-P02 (run `run_d99ad432cf82`).
3.  **Path-Length Scaling:** The total sarn depletion $\Delta S_{\text{total}}$ per event scales linearly with the number of stations $N$ traversed by the kiv, such that $\Delta S_{\text{total}} \approx N \Delta s$. For a path of $N=25$ stations, we observed $\Delta S_{\text{total}} \approx 2.5$ units (run `run_24d4cc0d502f`).
4.  **Density-Dependent Probability:** The probability $P(s)$ that a kiv passage triggers a consumption event is non-zero and depends on the initial sarn density $s$. This dependency explains the apparent scaling laws $\Delta s \propto \sqrt{s}$ (G04-P08) and $\Delta s \propto s^k$ (G05-P03) as being a consequence of $P(s)$ rather than a change in the depletion magnitude $\Delta s$.
5.  **Shared Consumption Events:** When multiple kivs are released simultaneously, they can share a single consumption event. In experiments with $K=5$ kivs, the total sarn depletion was consistent with a single event ($\Delta S_{\text{total}} \approx N \Delta s$) rather than five independent events ($5 \cdot N \Delta s$), as seen in run `run_d89935d693d9`.

## Conclusions

We conclude that the sarn-kiv interaction in the `span` instrument is best described by a stochastic model where consumption events deplete the entire path of the kiv by a constant amount per station. The observed complexities in sarn depletion scaling are natural consequences of the density-dependence of the event probability and the possibility of shared events.

1.  Sarn consumption in the `span` instrument is a stochastic event triggered during kiv passage.
2.  Each consumption event depletes the sarn at each station in the kiv's path by approximately $\Delta s \approx 0.1$ units.
3.  The total sarn depletion $\Delta S_{\text{total}}$ scales linearly with the number of stations $N$ traversed by the kiv.
4.  The probability $P(s)$ of a consumption event occurring is a density-dependent function of the initial sarn density $s$.
5.  Simultaneous kiv passages may share the same consumption event.
