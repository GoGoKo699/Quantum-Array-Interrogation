# Thirty milestones

The first 10 steps build the tools for recovering data by matching Fourier phases. The remaining 20 connect them to the result. Each row builds on the indicated earlier steps. The [source bridge](README.md) identifies the background sections and translates their notation.

## Background

| ID | Central question | What to explain and why it matters | Builds on | Route |
|---|---|---|---|---|
| M01 | What constitutes a correct answer? | Recover all entries jointly, so isolated bit accuracies cannot replace the success criterion. | — | [model](../science/model.md) |
| M02 | What does an address control? | Separate row selection, column selection and the XOR target. | M01 | [model](../science/model.md) |
| M03 | Why diagonalize XOR? | The minus response writes a parity sign without retaining the bit. | M02 | [Bridge](README.md) |
| M04 | Does a plus response turn off the device? | Identify the routing phase paid even on dummy visits. | M02, M03 | [model](../science/model.md) |
| M05 | What does a Walsh mask encode? | Relate the selected entries to one character of the data group. | M03 | [Bridge](README.md) |
| M06 | How does the inverse transform identify data? | Connect coherent character phases to constructive interference at x. | M05 | [Bridge](README.md) |
| M07 | Why erase workspace? | Remove path information so the desired masks can interfere. | M04 | [Bridge](README.md) |
| M08 | What persists across calls? | Translate static offsets into two count vectors. | M04, M07 | [model](../science/model.md) |
| M09 | Why average phases? | Orthogonal characters separate histories carrying different counts. | M05, M08 | [counts](../science/counts.md) |
| M10 | What limits whole-array success? | Join visible parity information to the hidden routing signature. | M06, M09 | [model](../science/model.md) |

## Investigation

| ID | Central question | What to explain and why it matters | Builds on | Route |
|---|---|---|---|---|
| M11 | How are adaptive paths handled? | Retain branch records and pad terminal histories to a fixed length. | M10 | [counts](../science/counts.md) |
| M12 | Why are margins inequalities? | A repeated visit or a plus response can contribute no net parity. | M11 | [counts](../science/counts.md) |
| M13 | What normalization survives averaging? | Average also over the data to sum squared coefficient norms. | M09, M12 | [counts](../science/counts.md) |
| M14 | How strong is the measurement bound? | Apply a square root of each guessing effect before Cauchy–Schwarz. | M13 | [counts](../science/counts.md) |
| M15 | Why is a maximum sufficient? | Bound all count sectors with one largest mask family. | M14 | [counts](../science/counts.md) |
| M16 | What stays fixed in a row exchange? | Hold other rows and the two-row column totals fixed. | M12 | [counts](../science/counts.md) |
| M17 | How is the unequal part distributed? | Count orientations in singly occupied columns using a fair binomial. | M16 | [counts](../science/counts.md) |
| M18 | Why does balancing help? | Move the allowed interval toward its center without shrinking it. | M17 | [counts](../science/counts.md) |
| M19 | Can both directions be balanced? | Repeat the exchange after transposing the array. | M18 | [counts](../science/counts.md) |
| M20 | Can every feasible mask be used? | Pair unmatched row and column slots to construct dummy addresses. | M12, M19 | [counts](../science/counts.md) |
| M21 | Where do the nuisance phases go? | Show every padded history carries a common scalar. | M07, M20 | [counts](../science/counts.md) |
| M22 | Why is the converse tight? | Evaluate the Hadamard amplitude using the exact family size. | M06, M21 | [counts](../science/counts.md) |
| M23 | How can small cases expose errors? | Compare path enumeration with feasible subsets and balanced counts. | M19, M22 | [Check](../verification/README.md) |
| M24 | What extra resources are required? | Separate offline rejection and reversible schedules from paid queries. | M22 | [counts](../science/counts.md) |
| M25 | What if phases change on every call? | A full address list replaces marginal counts and limits readable sites. | M09, M22 | [counts](../science/counts.md) |
| M26 | What sets the load threshold? | Convert a balanced margin into a standardized binomial tail. | M19, M22 | [window](../science/window.md) |
| M27 | Why keep the logarithmic correction? | A normal density alone misses the inverse-threshold factor. | M26 | [window](../science/window.md) |
| M28 | Why are crossing lines manageable? | Condition on their intersections before multiplying tail estimates. | M26, M27 | [window](../science/window.md) |
| M29 | How does zero overflow emerge? | Use factorial moments and finite inclusion–exclusion bounds. | M28 | [window](../science/window.md) |
| M30 | Which errors preserve near-halving? | Compare the static window, the clean width and fresh-phase cost. | M24, M25, M29 | [window](../science/window.md) |
