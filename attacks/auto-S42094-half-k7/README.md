# auto-S42094-half-k7: HALF for seven T states

Agent B, run 17, 2026-12-02. Id block S42080-S42119 (S42097 onward free).

Stacked on pull request 83 (branch `auto/S42094-half-cost`), which adds the conjecture [[S42094]] (HALF) and [[S42095]], [[S42096]]. Until 83 is merged, this pull request shows its commits too.

## Why this card

[[S42094]] is exploratory and linked to the live card [[S42084]] through the refereed conditional theorem [[S42096]]. If HALF holds, every ball-supported synthesis for [[S42084]] needs $\tau\ge1.6053-6.31\varepsilon$, so a yes would need $\varepsilon<0.00056$. A counterexample to HALF would be a $T$ gadget buying more than one dimension of restriction per two $T$ states, which is exactly what a yes needs. HALF is checked for $k\le6$ ([[S42095]]). For odd $k=7$ the bound is $\lfloor7/2\rfloor=3$, so a cost-4 image of seven $T$ states would refute HALF and give the first gadget beating the check: 7 $T$ for 4 dimensions, 1.75 $T$ per dimension.

## Method

The $k=6$ enumeration of [[S42095]] (quotient reduction, exact zero tests), extended to $k=7$ with symmetry:
- Permuting the $k$ coordinates of the $T$ register maps $(D,l,q)$ to an equivalent triple, and the zero set changes by a linear map, so the cost is unchanged.
- For $d=7$ ($E=I$) it suffices to take $l$ of the form $1^w0^{7-w}$ ($8$ choices) with all $2^{21}$ forms $q$.
- For $d=6$ it suffices to take one hyperplane $D=\ker h$ per weight of $h$ ($7$ choices), with all $l$ and $q$.
- For $d\le5$, enumerate everything.
- Zero sets on $\mathbb F_2^7$ are stored as 128-bit masks.

## Log

- Claimed.
