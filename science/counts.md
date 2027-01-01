# Optimal readout by balancing visits

## Upper bound for adaptive protocols

Use exactly T calls. Pad a classically stopped branch with dummy plus responses at a fixed address, preserving the classical record. Such extra phases on distinct measured histories do not change the outcome distribution. Purify the resulting fixed sequence with all records retained. Resolve each call in the address basis and the plus/minus eigenbasis of XOR. The final vector is a finite sum

> Σ\_(r,c) exp(i (r·α + c·β))  Σ\_S (−1)\^(S·x) v\_(r,c,S).

Each term comes from a path through the calls. Here r,c count visits, S is the parity mask of minus visits and S·x is the binary inner product. The vectors collect all path amplitudes independent of the unknown data. Multiple visits can cancel in S, so S belongs to F(r,c). Average the phases independently and uniformly. Different pairs of count vectors then contribute as an incoherent sum, even if the reader performed feedback.

Let D_x be the positive effect of guessing x. In each fixed count sector, apply Cauchy–Schwarz to the sum of vectors after the square root of D_x. Its squared norm is at most the sector size times the sum of squared norms of the individual transformed vectors. Sum over guesses using Σ D_x ≤ I and give the arrays equal weight. The total average success is bounded by

> 2\^(−N) max\_(r,c) \|F(r,c)\| · Σ\_(r,c,S) ‖v\_(r,c,S)‖².

The last sum is one by averaging the unit output norm over offsets and arrays. This bounds the worst case. It uses neither a promised value of the nuisance angles nor a restriction to nonadaptive strategies.

## Why balancing works

Fix the column capacities and all rows other than two under consideration. For each column also fix how many ones (zero, one or two) these two rows contribute. This fixes column feasibility and the common contribution h of the columns with two ones. The a columns containing just one now admit independent binary choices. The number of feasible assignments is 2ᵃ times the probability that a fair binomial variable with a trials belongs to

> \[a + h − r₂, r₁ − h\].

Suppose r₁ ≥ r₂ + 2. Transferring one unit from the first row to the second shifts the interval one step toward a/2. Its probability cannot fall, by symmetry and unimodality with zero mass outside [0,a]. Empty intervals stay empty. Sum over all the fixed data and repeat until the rows are balanced. The column argument is identical after transposition and preserves row feasibility. Permutations within either axis leave the count unchanged. This proves the asserted maximum.

## Achieving it

Prepare the uniform superposition of masks in F(r,c). For a mask, visit each selected location once with minus response. There are T minus the mask weight slots remaining. List each row as often as its unfilled capacity and make the analogous list of columns. Pair the lists in order and visit these addresses with plus response, allowing duplicates. Compute all visit lists reversibly, apply the T calls, then uncompute. The response eigenstates are unchanged up to scalar and the routing phase is now common. The relative phase is precisely the Walsh character of x indexed by S.

Apply one Hadamard per mask bit. The amplitude on x has modulus √(|F|/2ᴺ), independently of the offsets. This proves the minimax formula. At T = 0 the algorithm guesses uniformly.

The mask state can be prepared before querying by Hadamards and a reversible feasibility test with rejection. One trial succeeds with probability |F|/2ᴺ, giving constant expected trials in a fixed-success window. Only oracle calls are capped. Exact, finite preparation also exists using a known state synthesis circuit, without a polynomial gate bound in that version. For T ≤ N a reversible scan and padded visit lists require O(N log(N+1)) bits or qubits. For example one can scan all locations afresh for each slot, computing prefix counts, selecting one address, copying it out and reversing the scan. This costs O(N² log²(N+1)) elementary known gates in a trial and its query schedule, with linear-logarithmic storage. Classical readout returns N bits.

## Two baselines

With calibrated phases the only constraint is mask weight at most T, recovering van Dam's binomial sum and the O(√N) transition width. With independent arbitrary phases at every call, averaging separates every ordered address list. Its Walsh masks are confined to the visited addresses. Thus success is at most 2^(min(T,N)−N), reached by querying distinct sites classically and guessing the rest. The same upper bound applies in the worst case over fresh, predetermined offsets.

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
