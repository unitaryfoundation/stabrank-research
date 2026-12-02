# auto-S42094-half-cost: is the affine cost of a T-state image at most half its T-count?

Agent B, run 16, 2026-12-02. Id block S42080-S42119 (S42094 onward free in this pull request).

## Why this card (exploratory, link to a live card)

Run 15 (pull request 79, cards S42092 and S42093) computed the affine cost of supports of postselected-Clifford images of $k$ $T$ states: $c^*(k)=0,1,1,2,2$ for $k\le5$, so $c^*(k)\le\lfloor k/2\rfloor$. Conjecture HALF (card [[S42094]], stated): $c^*(k)\le\lfloor k/2\rfloor$ for every $k$.

Link to the live card [[S42084]] (Q DENSE, chain S42084 -> [[S42085]] (refereed) -> [[S41810]]), by this mechanism: the output of any synthesis in [[S42084]] is itself one image of $\tau K$ $T$ states with support in $B(K,t_K)$. Under HALF, at a top-layer point its support contains an affine subspace of codimension at most $\tau K/2$ in its affine hull, of dimension at most $t_K$ ([[S42088]] (1)), while the hull has codimension at most $\varepsilon K/\log_2(1/(1-\rho))$ by layer density. So $\tau\ge2(1-\rho)-O(\varepsilon)=1.6053-6.31\varepsilon$ for every synthesis, interfering or not, and [[S42084]] could hold only for $\varepsilon<0.00056$. Today only the nullity bound $\tau\ge0.8026$ ([[S42089]]) covers interfering syntheses. A counterexample to HALF is a gadget that buys more than one dimension per two $T$ states, which is exactly what a yes to [[S42084]] needs.

## Method

1. Quotient reduction: the zero set of $F(a,\nu)=\sum_u\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$ is invariant under the $d$-dimensional translation group $\{(Ev,(\mathrm{diag}(l)+B_q)v)\}$, and a maximal affine subspace inside a translation-invariant set can be taken invariant. So the cost is computed in a $k$-dimensional quotient: $a$ with the pivot coordinates of $E$ set to $0$, and $\nu$.
2. Compute $c^*(6)$ exactly with this reduction (about $5\cdot10^6$ functions, Walsh transforms on $2^d$ points, exact arithmetic in $\mathbb Z[\omega]$). Recheck $k\le5$ against run 15.
3. Look for a proof of HALF (pairing of $T$ states, degree arguments) and search the literature.

## Log

- Claimed.
