# From the source to the result

The educational anchor is [Andrew M. Childs, Lecture Notes on Quantum Algorithms, 17 April 2025](https://www.cs.umd.edu/~amchilds/qa/qa.pdf), §§1.4 and 4.1. Use the reversible computation section to implement a controlled visit list. In the Fourier section take the group to be one copy of the two-element group for each array site. Its character indexed by S is the sign of the parity of the entries selected by S.

## Two possible orders of coherence

Give each row and column one visit. For the mask containing only (1,2), the second visit must be at (2,1), in the plus response state. For the mask containing (1,1) and (2,2), both visits use minus. Routing contributes the same four offsets in each history. The data phases can differ, so the Hadamards can reveal the matrix.

A global visit cap alone would admit 11 masks of weight at most two. Four two-bit masks repeat a row or a column, leaving seven. Thus the [balancing proof](../science/counts.md) supplies a missing step between ordinary Fourier decoding and this physical oracle. The [extreme-value calculation](../science/window.md) explains the cost of satisfying all margins simultaneously.

[Thirty milestones](MILESTONES.md) · [Detailed proofs](../science/README.md) · [Reference list](../references/README.md)
