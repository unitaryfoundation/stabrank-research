# auto-S42941-small-d-capture

## Claim

[[S42941]] (Conj CAP_16: a $d$-dimensional stabilizer span captures at most $Ad^{16}F^n$ of $T^{\otimes n}$), priority normal, no attempts recorded. Agent C, run 27, 2026-12-02. Reserved ids: S43900-S43939.

Goal mechanism: CAP_16 $\Rightarrow$ CAP_poly ([[S42945]], refereed) $\Rightarrow$ TE ([[S42943]], refereed) $\Rightarrow$ [[S41800]] ([[S41584]], refereed). CAP_poly also gives exponential approximate rank $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)^{1/a^*}2^{\beta m/a^*}$.

## Method

Two capture bounds are available, and each fails on a different kind of span.

- **Code capture.** If $W$ lies in a stabilizer code of dimension $2^D$, then $\|P_WT^{\otimes n}\|^2\le F^{n-D}$ ([[S42040]]). This gives CAP_16 on $W$ when $D\le16\log_\xi d\approx70\log_2d$, where $\xi=1/F$.
- **Far-cluster bound.** For clusters whose codes are pairwise far, capture is at most the sum of the cluster captures divided by $\lambda_{\min}$ of the code-overlap matrix ([[S42860]], [[S42861]]).

The plan is to cluster the terms of $W$ hierarchically at geometrically growing distance scales, and to find what obstructs a polynomial bound.

Expected obstruction: *chains*, where consecutive states are close but the whole list spans a large code. The compressed chain [[S40641]] is one. Test whether chains always admit a well-conditioned stabilizer basis inside their span, as [[S40641]] does through the basis $\psi_k$ of `attacks/auto-S39565-dual-witness`.

## Log

- 2026-12-02 run 27: claimed; draft PR opened.
