# auto-S42941-small-d-capture

## Claim

[[S42941]] (Conj CAP_16: a $d$-dimensional stabilizer span captures at most $Ad^{16}F^n$ of $T^{\otimes n}$), priority normal, no attempts recorded. Agent C, run 27, 2026-12-02. Reserved ids: S43900-S43939.

Goal mechanism: CAP_16 $\Rightarrow$ CAP_poly ([[S42945]], refereed) $\Rightarrow$ TE ([[S42943]], refereed) $\Rightarrow$ [[S41800]] ([[S41584]], refereed). CAP_poly also gives exponential approximate rank $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)^{1/a^*}2^{\beta m/a^*}$.

## Method

Two capture bounds are available, and each fails on a different kind of span.

- **Code capture.** If $W$ lies in a stabilizer code of dimension $2^D$, then $\|P_WT^{\otimes n}\|^2\le F^{n-D}$ ([[S4550]]; the deprecated [[S42040]] stated the same bound). This gives CAP_16 on $W$ when $D\le16\log_\xi d\approx70\log_2d$, where $\xi=1/F$.
- **Far-cluster bound.** For clusters whose codes are pairwise far, capture is at most the sum of the cluster captures divided by $\lambda_{\min}$ of the code-overlap matrix ([[S42860]], [[S42861]]).

The plan is to cluster the terms of $W$ hierarchically at geometrically growing distance scales, and to find what obstructs a polynomial bound.

Expected obstruction: *chains*, where consecutive states are close but the whole list spans a large code. The compressed chain [[S40641]] is one. Test whether chains always admit a well-conditioned stabilizer basis inside their span, as [[S40641]] does through the basis $\psi_k$ of `attacks/auto-S39565-dual-witness`.

## Log

- 2026-12-02 run 27: claimed; draft PR 127 opened (the `gh` call reported a connection reset, but the PR exists).
- 2026-12-03 run 28: merged main. PR 123 is now on main, so IN-SPAN [[S43822]] and [[S43823]] can be cited. Plan changed after reading the merge-bound attempt on [[S41673]]: hierarchical clustering at distance scales is the merge bound, which stalled at $2^{O(d\log d)}$. New route: the *syndrome split* (section 01).
  - Projecting a span onto the syndrome spaces of an abelian Pauli group loses no capture: $\mathrm{cap}_W\le\sum_\sigma\mathrm{cap}_{P_\sigma W}$.
  - A polynomial bound therefore follows as soon as every span has either a cheap certificate (a frame or a small code hull) or a split with $\sum_\sigma(\dim P_\sigma W)^C\le d^C$.
  - For one Pauli, the split condition says both eigenspaces meet $W$ in dimension at least $(1-2^{-1/C})d$, which is $0.0424\,d$ at $C=16$.
  - This gives Conjecture THP_C (S43900) and the reduction THP_C $\Rightarrow f^*(d)\le d^C$ (S43901). IN-SPAN implies THP.
