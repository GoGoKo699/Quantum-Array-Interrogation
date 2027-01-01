# One array, two routing registers

## Interface

Write N = m² and let x be an arbitrary binary matrix. Each ordinary forward query maps an address and response as follows, with i,j from 1 to m.

> \|i,j,b⟩  ↦  exp(i (αᵢ + βⱼ)) \|i,j,b XOR xᵢⱼ⟩

Here the i in the exponent multiplying the parentheses is the imaginary unit. All offsets are arbitrary real numbers modulo 2π and remain fixed across calls. A visit in the plus response eigenstate incurs the phase too. The output is the complete classical array, scored by exact equality. Optimize worst-case success over x and the offsets under at most T queries. No inverse, fractional call, external phase calibration, free controlled access or phase standard for the routing device is provided. Known gates, ancillas, adaptive measurements and classical control are allowed.

The row and column model represents separate commuting addressing errors. It is a test of coherent access, with no assumption that a particular physical memory has exactly this error law. Locations are all available. A missing-site mask could obstruct the padding below.

## Result

A balanced length-m capacity vector of total T consists of floor(T/m) or ceil(T/m) in each entry. Fix any two such vectors r and c. Let F(r,c) contain the binary matrices S whose row sums do not exceed r and whose column sums do not exceed c. Then

> optimal minimum success = \|F(r,c)\| / 2ᴺ.

For T ≥ N success is one. There is no promise on array sparsity. For example, when m = 2 and T = 2, two calls on the diagonal and two calls on the opposite diagonal, considered as alternative histories, incur the same net phase. The reader can keep both alternatives coherent. The phase of a history depends on row and column counts, even when the response sees no data.

[Proof and construction](counts.md) · [Transition width](window.md)

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
