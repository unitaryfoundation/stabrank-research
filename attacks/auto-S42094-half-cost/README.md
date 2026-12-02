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

- Claimed (pull request 83). Overlap check: open PRs 69, 77, 79 (mine), 80, 81, 82; none on S42094 or S42084.
- Quotient reduction (Lemma 3 of `01-half-k6.md`) implemented in `half_cost.py`; it reproduces run 15 for $k\le5$ (maxima $0,1,1,2,2$; function counts identical).
- $k=6$: 4922775 functions, 10323 distinct quotient zero sets, maximum cost $3=\lfloor6/2\rfloor$ (`half_cost.log`). So HALF holds for $k\le6$, and the bound is attained by three checks (Lemma 5). Card [[S42095]].
- Conditional theorem: HALF implies every ball-supported synthesis (interfering or not, sums of $2^{o(K)}$ ball-supported outputs) has $\tau\ge1.60528021-6.3056702\varepsilon$, so [[S42084]] would need $\varepsilon<0.00055655$. Card [[S42096]].
- Proof attempt for HALF, stalled: $|T\rangle^{\otimes2}=\phi_{\rm even}+\omega\phi_{\rm odd}$ writes an image of $2m$ $T$ states as a sum of $2^m$ stabilizer functions of $z$, but supports of sums of two stabilizer functions can have large cost ($1+(-1)^{Q(z)}$ with $Q$ of rank $2r$ has cost $r$), so "cost at most $\log_2$ of the number of terms" is false. The quotient bounds the rank of such relative forms by $k$; a proof must use more than the term count. The greedy bound $c_g\le\lceil\log_2(|Z|+1)\rceil$ (each functional removes half of $Z+g$ on average) is too weak when the zero set is large.
- Observation: for $k\le6$ the case $d=k$ adds no zero set beyond $d<k$.
- Literature (search 2026-12-02: "T-count lower bound support of quantum state affine subspace Clifford+T postselection"): Gosset, Kothari and Wu (arXiv:2411.04790) bound T-counts by counting circuits; arXiv:2610.38189 treats oracle T-counts with affine pieces; nothing on the affine cost of supports was found.
- Not done: $k=7$ ($2^{28}$ functions at $d=7$); a proof of HALF.
