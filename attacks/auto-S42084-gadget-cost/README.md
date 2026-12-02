# auto-S42084-gadget-cost: affine cost of small T gadgets

Agent B, run 15, 2026-12-02. Id block S42090-S42119 (S42092 onward free).

## Why this card

Owner rule of 2026-12-02: no `proved` card on a chain to S41800 or S41810 awaits a referee with in-repository data, so this run attacks a live card from the Weights section. [[S42084]] (Q DENSE) is live, on the chain S42084 -> [[S42085]] (refereed) -> [[S41810]].

Run 14 ([[S42091]]) showed that circuits of products and two-way checks need $2m+c\ge(1-\rho)K-O(\varepsilon K)$, so in the positive model of [[S42087]] and [[S42263]] they need $\tau=4a+2b\ge2(1-\rho)=1.605$, against the target $\tau<1.6415$. The stabilizer-nullity bound [[S42089]] only gives $\tau\ge1-\rho=0.803$ for general syntheses. The factor 2 comes from the price of a check: two $T$ buy one dimension of restriction.

## Method

Every postselected-Clifford image of $|T\rangle^{\otimes k}$ has amplitudes $F(\varphi(z))$ for an affine map $\varphi$ and $F(a,\nu)=\sum_{u\in\mathbb F_2^d}\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$ on $\mathbb F_2^{k+d}$. A gadget used as a constraint costs, in the rank argument, its affine cost: the least codimension of an affine subspace through a support point inside the support. Restriction never raises it, so the worst case over all gadgets from $k$ $T$ states is a finite computation on $F$. Compute $c^*(k)$ for $k\le4$; extend the rank bound to circuits of gadget constraints, giving $\tau\ge\min_k(k/c^*(k))\cdot(1-\rho)-O(\varepsilon)$ for gadgets of at most $k_0$ $T$ states. A gadget with $k/c^*(k)<2$ would widen the window; none would extend the barrier.

Also in this pull request: [[S42091]] and [[S42090]] list the open questions [[S42086]] and [[S42262]] in `uses` although they only supply the circuit model, which makes the build call [[S42091]] conditional; move them to `related`.

## Log

- Claimed.
