# The readout window

## Transition law

Use natural logarithms. For L growing, define

> `u(L) = √(2 log L) − (log log L + log(4π)) / (2√(2 log L)).`

Take m to infinity and round the following T to a nearest integer, with c fixed.

> `T = m²/2 + (m^(3/2)/2) (u(2m) + c/u(2m)).`

Then the optimal worst-case success tends to exp(−exp(−c)). In particular the fixed-success quantile at probability p in (0,1) has this expression for T with c = −log(−log p) + o(1), by monotonicity and continuity of the limit. The leading surcharge is m^(3/2) √(log m / 2). One source of the surcharge is that the uniform mask must satisfy every row budget at once. The columns change the centering inside the window.

## One line

In a random fair matrix, an individual load is Binomial(m,1/2). Its standardized threshold is z = u(2m) + c/u(2m) + O(1/√m), allowing strict exceedance, rounding and balanced capacities. For any fixed changes to the trial count and threshold the exceedance probability is

> `(1 + o(1)) exp(−z²/2) / (z √(2π)) = (1 + o(1)) exp(−c)/(2m).`

For detail, apply Stirling's formula to the binomial masses on the standardized lattice from z up to 3√(log m). The spacing is 2/√m and each mass is the spacing times the normal density with relative error O((1 + log² m)/m), by expanding the two logarithms around half. The omitted upper tail is at most exp(−9 log(m)/2) by the fair-coin Chernoff bound. Monotonicity bounds the integral error by one lattice step times the density at the lower end, negligible relative to the tail since z/√m vanishes. Integration by parts gives the displayed normal tail. With finitely many trials removed use their actual mean and variance, changing z by O(1/√m). All estimates are uniform over those bounded changes.

## Crossings

Choose any fixed number h of distinct lines, some rows and some columns. Condition on their at most h² crossing bits. The remaining bits of the lines are disjoint, so their exceedances are conditionally independent. Each conditional tail has the same asymptotics just derived. The h-th falling factorial moment of the number of exceedances therefore tends to exp(−hc) after summing over ordered distinct lines. For the probability of zero exceedances, truncate inclusion–exclusion at even and odd orders, take the limit for each fixed order, then let the order grow. The bounds meet at exp(−exp(−c)).

The calculation does not multiply independent row and column probabilities at finite m. For m = 2 and balanced capacity one, that shortcut predicts (9/16)². The exact joint probability is 7/16.

[Exact counting argument](counts.md)

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
