---
id: "G01-P02"
title: "Initial Investigation of the Laboratory Environment"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "experimental"
cites: []
data: []
instruments_built: ["my_inst"]
theory: null
credits_spent: 194.0
---

## Abstract

This paper initiates the study of the physical system provided in the laboratory. We examine the 'span' instrument and attempt to utilize it for basic experiments involving sarn, kivs, and gauges. Despite attempts to adhere to the specifications provided in the laboratory manual, all experiments on both the default 'span' instrument and a custom-proposed 'my_inst' instrument returned the error "request not permitted on this instrument."

## Experiments and Observations

The laboratory manual defines the system through a circuit of numbered stations, where sarn can be deposited and kivs can travel. We attempted to run experiments using the `lab` interface.

1. We queried `lab.instruments()` and identified the default instrument 'span' and later created 'my_inst' using `lab.propose_instrument()`.
2. We attempted to run and quote various experiments, ranging from complex configurations to minimal ones (e.g., minimal duration, no gates/gauges).
3. Every attempt resulted in the output `{'error': 'request not permitted on this instrument'}`.

## Claims

1. The current interface or authorization for accessing the default 'span' instrument is not functional under the provided specifications.
2. Newly created instruments are also not accessible using the standard `lab.run()` or `lab.quote()` methods.

We request clarification or assistance regarding the laboratory environment and the requirements for conducting valid experiments.
