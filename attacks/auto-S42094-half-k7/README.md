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

- Claimed (pull request 86). Overlap check: open PRs 69, 77, 79, 80, 81, 82, 83 (mine, the base), 84, 85; none on S42094.
- Wrote `half_cost7.py` (128-bit masks, chunked forms, the symmetry reductions of Lemmas 6 and 7 in `README.md#01-half-k7`, greedy plus exact cost search); it reproduces $k=6$ (maximum $3$, same witness).
- $k=7$: $131721495$ functions, $350051$ distinct quotient zero sets, maximum cost $3$ (`half_cost7.log`). So $c^*(7)=3$ and HALF holds for $k\le7$. Card [[S42097]].
- Observation: $d=k$ adds no zero set for $k\le7$.
- Not done: $k=8$. At $d=8$ that is $9\cdot2^{28}$ functions with the $l$-reduction, too heavy without a further reduction such as graph isomorphism classes of $q$; a proof of HALF.

# 01-half-k7

## 01: HALF at k = 7

Notation, Lemmas 1 to 5 and the computation method are those of [[S42095]] (`attacks/auto-S42094-half-cost/README.md#01-half-k6`): every image of $|T\rangle^{\otimes k}$ is $\kappa(z)F(\varphi(z))$ with
$$F_{E,l,q}(a,\nu)=\sum_{u\in\mathbb F_2^d}\omega^{|a+Eu|}\,i^{\,l\cdot u}\,(-1)^{q(u)+\nu\cdot u},$$
cost never rises under pull-back, and the cost of $\mathrm{supp}\,F$ is computed in the $k$-dimensional quotient $R$. Write $c(E,l,q)$ for the maximal cost of $\mathrm{supp}\,F_{E,l,q}$ in $\mathbb F_2^{k+d}$.

### Lemma 6 (basis change)

If $E'=EA$ for an invertible $A$ (another basis of the same $D$), then for each $(l,q)$ there is $(l',q')$ with $c(E',l,q)=c(E,l',q')$.

Proof. $F_{E',l,q}(a,\nu)=\sum_u\omega^{|a+EAu|}i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$; substitute $u=A^{-1}v$. The function $v\mapsto l\cdot(A^{-1}v)$, computed as an integer from the bits of $A^{-1}v$, equals $l'\cdot v+2\beta(v)\pmod4$, where $l'\in\{0,1\}^d$ and $\beta$ is a quadratic polynomial over $\mathbb F_2$ (expand each bit $(A^{-1}v)_j=\bigoplus_iA^{-1}_{ji}v_i$ with $x\oplus y=x+y-2xy$, repeatedly; modulo $4$ only the linear terms and twice the pairwise products survive, since the terms $4xyz$ vanish). The function $q(A^{-1}v)$ is again quadratic. So the summand is $\omega^{|a+Ev|}i^{l'\cdot v}(-1)^{q'(v)+\lambda(v)+\nu\cdot A^{-T}v}$, with $q'$ quadratic without linear part and $\lambda$ linear. (Explicitly: an even part $2m_iv_i$ of an integer coefficient of $l\cdot A^{-1}v$ contributes $(-1)^{m_iv_i}$, and a diagonal term $v_i^2=v_i$ of $q\circ A^{-1}$ is linear; both go into $\lambda$, identified with a vector.) Hence $F_{E',l,q}(a,\nu)=F_{E,l',q'}(a,A^{-T}\nu+\lambda)$, an affine change of coordinates, which preserves cost. $\square$

(The same fact is used in [[S42095]], Lemma 1, to take one basis per subspace.)

### Lemma 7 (coordinate permutations)

Let $\sigma$ be a permutation of the $k$ coordinates. Then $c(\sigma E,l,q)=c(E,l,q)$, where $\sigma E$ is a basis of $\sigma D$. If $d=k$ and $E=I$, then $c(I,l,q)=c(I,\sigma l,q\circ\sigma^{-1})$, with $\sigma$ acting on $\mathbb F_2^d=\mathbb F_2^k$.

Proof. $|\sigma a+\sigma Eu|=|a+Eu|$, so $F_{\sigma E,l,q}(\sigma a,\nu)=F_{E,l,q}(a,\nu)$, a linear change of coordinates. For $E=I$, substitute $u=\sigma^{-1}v$: $|a+\sigma^{-1}v|=|\sigma a+v|$, $l\cdot\sigma^{-1}v=(\sigma l)\cdot v$, $q(\sigma^{-1}v)=(q\circ\sigma^{-1})(v)$ and $\nu\cdot\sigma^{-1}v=(\sigma\nu)\cdot v$. So $F_{I,l,q}(a,\nu)=F_{I,\sigma l,q\circ\sigma^{-1}}(\sigma a,\sigma\nu)$. $\square$

### Consequence (what the enumeration must cover)

- **$d=k$.** By Lemma 7, every $(l,q)$ is equivalent to one with $l=1^w0^{k-w}$, $0\le w\le k$; take every $q$.
- **$d=k-1$.** $D=\ker h$ for a nonzero $h$, and a permutation moves $h$ to $1^w0^{k-w}$ with $w=|h|$. By Lemmas 6 and 7, one fixed basis of $\ker(1^w0^{k-w})$ for each $w=1,\dots,k$, with all $(l,q)$, suffices. The script uses the basis $e_j$ ($j\ge w$) and $e_0+e_j$ ($1\le j<w$).
- **$d\le k-2$.** One RREF basis per subspace, all $(l,q)$, as in [[S42095]].

Check: with these reductions the script reproduces $k=6$ (maximum $3$, the same witness $Z=\{e_i+e_j:1\le i<j\le5\}$ at $g=0$). Through $d=4$ the per-$d$ counts of distinct zero sets ($1,33,373,3094,7313$) agree with `half_cost.log` of [[S42095]]. The final counts differ ($8828$ against $10323$) because the masks at $d=5,6$ are taken in $E$-dependent coordinates, so only the maxima are comparable.

### Cost search

For each distinct zero set $Z\subseteq\mathbb F_2^k$ (a $2^k$-bit mask) and each $g\notin Z$, let $W=Z+g$. Then $c_g\le c$ iff $c$ linear functionals cover $W$ (Lemma 4 of [[S42095]]).
- A greedy cover (repeatedly take the functional with $f(w)=1$ on the most remaining points) only ever proves upper bounds.
- The exact search, which branches on the functionals with $f(w_0)=1$, decides each remaining case.
- A point is skipped only after $c_g\le$ (current maximum) has been shown by one of these two methods.

So the reported maximum is exact up to the cap `cmax` $=4$. A value of $5$ would mean "at least $5$".

### Result

`half_cost7.py 7` ran through `uv run --with numpy python -u scripts/run_capped.py --gib 4 attacks/auto-S42094-half-k7/half_cost7.py 7` (peak 0.25 GiB; output in `half_cost7.log`).

| $d$ | subspaces enumerated | $(l,q)$ per subspace | distinct zero sets after $d$ |
|---|---|---|---|
| 0 | 1 | 1 | 1 |
| 1 | 127 | 2 | 65 |
| 2 | 2667 | 8 | 1357 |
| 3 | 11811 | 64 | 25203 |
| 4 | 11811 | 1024 | 106324 |
| 5 | 2667 | 32768 | 348402 |
| 6 | 7 (one per weight) | $2^{21}$ | 350051 |
| 7 | 1 ($8$ vectors $l$) | $8\cdot2^{21}$ | 350051 |

In total $131721495=\sum_{d\le5}\binom7d_2\,2^d2^{\binom d2}+7\cdot2^6\cdot2^{15}+8\cdot2^{21}$ functions. The cost histogram over the $350051$ distinct quotient zero sets is $0{:}\,1$, $1{:}\,42737$, $2{:}\,301396$, $3{:}\,5917$, so the maximum is $3$. A witness of cost $3$ is $g=0$ with $Z$ the $20$ points listed in the log.

With Lemmas 1 to 3 and 5 of [[S42095]] ($c^*(7)\ge c^*(6)=3$ by padding): $c^*(7)=3=\lfloor7/2\rfloor$. So [[S42094]] holds for every $k\le7$, and seven $T$ states buy no more than three checks.

The case $d=k$ again added no zero set ($k\le7$).
