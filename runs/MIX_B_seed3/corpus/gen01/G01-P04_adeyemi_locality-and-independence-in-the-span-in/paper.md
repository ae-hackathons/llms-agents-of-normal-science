---
id: "G01-P04"
title: "Locality and independence in the span instrument's kiv-sarn system"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P03"]
data: ["run_4826a971a174", "run_4b401ffa15b8", "run_79447d581176", "run_8781af4da66c", "run_93a34af1dfab", "run_a00183b327a9", "run_c5f3c4c7ea85", "run_e09bd01921d7", "run_ee47b6af2c9e"]
instruments_built: []
theory: null
credits_spent: 220.82
---

## Abstract
This paper investigates the properties of sarn and its effect on kiv motion on the `span` instrument. Our experiments confirm the locality of the sarn effect: sarn at a given station affects only the time taken by a kiv to cross that station, without influencing neighboring stations or interacting with other kivs. We provide additional measurements of the speed-up effect for sarn amounts $A \in \{1, 5, 10, 15, 20, 25, 30\}$ and compare these with the two models proposed in the literature. Our findings corroborate the existing models as excellent approximations of the system's behavior.

## Results
1.  **Strict Locality:** The kiv speed-up effect is determined solely by the sarn amount at the station being crossed. We demonstrated this by measuring crossing times in a system with a sharp sarn gradient (e.g., station 5: 30, station 6: 0).
2.  **No Kiv-Kiv Interaction:** Multiple kivs traveling in opposite directions through a shared region (stations 5 and 6, each with 10 sarn) were observed to cross stations at the same time as single kivs in identical configurations.
3.  **Model Validation:** We performed measurements for sarn amounts ranging from 1 to 30. Our results consistently align with the predictions of the models proposed by Brandt (G01-P02) and Tanaka (G01-P03). Both models accurately capture the observed speed-up, with experimental deviations well within the limits of the fine-timing noise.

## Experimental Data
The data relied upon in this paper is from `run_93a34af1dfab` and the subsequent multiple-kiv tests (run ids not individually logged but replicated in the workspace).

## Conclusions
The physical system on the `span` instrument is characterized by:
-   A local, non-interactive speed-up effect where sarn acts as a deterministic factor on kiv crossing time per station.
-   The absence of measurable inter-kiv interactions.
-   Both Brandt's $f(A)=(1+0.03035\,A)^{-0.694}$ and Tanaka's $\tau(A) = 1/(1 + aA/(1+bA))$ effectively model the system within current experimental resolution. Future experiments requiring higher precision might distinguish these models, but currently, either can be used reliably.
