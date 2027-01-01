# Reading a quantum array through unknown routing phases

**How many queries recover every bit when separate row and column addressing imprint unknown phases?**

A row phase and a column phase can corrupt every address superposition, yet a quantum reader still needs only about half as many calls as a classical reader to recover an arbitrary Boolean array. The price of the phases appears in the next term.

For a square of side m and a hard cap T, the **exact worst-case success** is the probability that a fair binary matrix fits prescribed row and column sums as upper bounds. Distribute T as evenly as possible among the rows and do the same independently for the columns. For m = 2 and T = 2, the answer is 7/16.

| Phase model for the XOR call | Queries for fixed success strictly between zero and one |
|---|---|
| Calibrated | m²/2 + O(m) |
| Unknown static row and column offsets | m²/2 + (1 + o(1)) m^(3/2) √(log m / 2) |
| Arbitrary fresh row and column offsets | m² − O(1) |

A [Gumbel law](science/window.md) locates the full transition for static offsets. The construction counts forward queries and uses workspace proportional to the output size up to logarithmic factors. It assumes a supplied oracle and gives no hardware speedup estimate.

## Follow the argument

1. [One array, two routing registers](science/model.md) — Set the success criterion and see why counting addresses separately overcharges the phases.

2. [Optimal readout by balancing visits](science/counts.md) — Derive the exact formula, construct the query and compare static with changing phases.

3. [The readout window](science/window.md) — Resolve the joint extreme of row and column loads, including their dependence.

[Scientific guide](science/README.md) · [Prior work and bibliography](references/README.md) · [Educational bridge](learning/README.md) · [30 milestones](learning/MILESTONES.md) · [Reader guide](llms.txt)

## Reproduce the examples

Run `python3 verification/check.py` from the repository root. The [verification guide](verification/README.md) explains the finite checks and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
