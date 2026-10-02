# The common-corank problem on the pairs family

Written 7 Sept 2026, follow-up to `16-dual-certificates.md` §(iii). Labels: **Proved** / **Numerical** / **Open**. Scripts: `scripts/check_common_corank_pairs.py` (exhaustive over all symmetric $P$ and all subspaces $A$ for $n\le6$, local search for $n=8,10$, arbitrary and random families at $n\le6$), `scripts/check_pairs_det_identity.py`.

## (i) Setting

Pairs family on $n=2k$ coordinates: $B_S=\bigoplus_{i\in S}H$, $S\subseteq[k]$, $H=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $s=2^k$. It is a genuine representation of $\delta_0$ (the two-qubit identity $\delta_{00}=\tfrac12\big(1+i^{2x_1+2x_2+2x_1x_2}\big)$, i.e. forms $0$ and $H$, tensored; $16$ such two-term identities exist, `check_common_corank_pairs.py`), so Proposition 2 of note 16 must fail for every subspace $A$ and every symmetric $P$ on $A$. The question is *how* it fails: what the best common corank and the best anti-covering sum are, and whether any twist $P$ helps at all.

## (ii) Results

**Theorem 1 (determinant-sum identity). Proved.** For every symmetric $P$ over $\mathbb F_2$ on $n=2k$ coordinates,
$$\sum_{S\subseteq[k]}\det(P+B_S)=1\quad(\bmod 2).$$
Hence an odd number of the $P+B_S$ are nonsingular; in particular $\min_S\operatorname{corank}(P-B_S)=0$ for **every** $P$: the common corank of the full pairs family is $0$, not merely $\le k$. More generally, for a partial matching of $k$ pairs on $n\ge2k$ coordinates with unmatched set $U$, $\sum_S\det(P+B_S)=\det P[U,U]$.

*Proof.* Let $y\in\mathbb F_2^k$ and $Y=\bigoplus_iy_iH$. For a symmetric matrix $M$ in characteristic $2$, $\det M=\sum_{\sigma=\sigma^{-1}}\prod_jM_{j\sigma(j)}$: the terms of $\sigma$ and $\sigma^{-1}$ coincide by symmetry and cancel in pairs when $\sigma\ne\sigma^{-1}$ (the same expansion as in Theorem A of note 11). Apply this to $M=P+Y$. A fixed point $j$ contributes $P_{jj}$ ($Y$ has zero diagonal). A $2$-cycle $(j,j')$ contributes $M_{jj'}^2=M_{jj'}$ as a function of $y\in\{0,1\}^k$, which equals $P_{jj'}+y_i$ if $\{j,j'\}=\{2i-1,2i\}$ and $P_{jj'}$ otherwise. So $\det(P+Y)$ is, as a function on $\{0,1\}^k$, the multilinear polynomial $\sum_\sigma\prod_{\text{fixed}}P_{jj}\prod_{2\text{-cycles}}(P_{jj'}+[\,\{j,j'\}\text{ matched}\,]\,y_{i})$, and $\sum_{y}\det(P+Y)$ is its coefficient of $y_1\cdots y_k$ (Möbius inversion over $\mathbb F_2$). That coefficient receives a contribution only from involutions containing all $k$ matched $2$-cycles; for a perfect matching this is $\sigma=\pi$ alone, contributing $1$. For a partial matching the remaining freedom is an involution on $U$, giving $\det P[U,U]$. $\square$

**Numerical confirmation** (`check_pairs_det_identity.py`): identity holds for all $2^{n(n+1)/2}$ symmetric $P$ at $n=2,4,6$ and for partial matchings $(k,n)=(1,3),(1,4),(2,5),(2,6)$. At $n=6$ the number of nonsingular $P+B_S$ per $P$ takes the values $1,3,5,7$.

**Proposition 2 (anti-covering sum, $A=\mathbb F_2^n$). Numerical, $n\le6$ exhaustive.** $\min_P\sum_S2^{-\operatorname{corank}(P-B_S)}$ is attained at $P=0$ (and its $2^k$ translates $B_{S_0}$) and equals $(5/4)^k$:

| $n$ | $\#P$ | $\max_P\min_S\operatorname{corank}$ | $\min_P\sum_S2^{-\operatorname{corank}}$ |
|---|---|---|---|
| 2 | 8 | 0 | 1.25 |
| 4 | 1024 | 0 | 1.5625 |
| 6 | 2097152 | 0 | 1.953125 |

Local search at $n=8,10$ found nothing below $(5/4)^k$ either. So twisting by a diagonal Clifford never improves the flattening bound on the pairs family.

**Proposition 3 (all subspaces $A$). Numerical, $n\le6$ exhaustive over all $A$ and all $P$ on $A$.** $\min_{A,P}\sum_S2^{\operatorname{rk}((B_S-P)|_A)}/|A|=1$ exactly, attained at $\dim A=k$ (e.g. $A$ spanned by one coordinate from each pair: all restrictions vanish, $P=0$, and the $2^k$ cosets are all of $A^\ast$, a perfect tiling). For $\dim A\ne k$ the ratio is $>1$: at $n=6$ the minima are $4,2,1,1.25,1.5625,1.953$ for $\dim A=1,\dots,6$. Proposition 2 of note 16 is tight on this family but never satisfied, as it must be.

## (iii) What this says about the common-corank problem

1. **Not a counterexample.** The problem in note 16 concerns $s\ll n^2/\log^2n$; the full pairs family has $s=2^{n/2}$, far outside that range, and its subfamilies on $2k\le n$ coordinates are trivial instances ($P=0$ already gives corank $n-2k\ge k+1$ once $n\ge3k+1$; exhaustively $\max_P\min_S\operatorname{corank}=n-2k$ for $k=2,n=6$, i.e. $P=0$ is optimal there too). Hard instances need high-rank, pairwise far forms.
2. **Subspace families can be rigid.** Note 16 remarked that dimension counting does not single out subspace families as an obstruction. Theorem 1 shows a $k$-dimensional subspace family of rank-$\le2k$ forms on $2k$ coordinates for which *no* $P$ achieves common corank $\ge1$, although for a random $P$ each $P+B_S$ is singular with probability $\approx0.58$ ($\Pr[\text{symmetric }2k\times2k\text{ nonsingular over }\mathbb F_2]\to\prod_{j\ge1}(1-2^{1-2j})\approx0.42$). The parity constraint is a genuine algebraic obstruction of exactly the kind the note warned about ("translates of a structured set can have empty intersection"), and it is invisible to dimension counting. Any proof of the common-corank problem must be able to lose this parity, i.e. it must use $s\ll n^2$ in a way that the pairs family violates.
3. **Small arbitrary families are consistent with the heuristic.** At $n=4$, the worst case over *all* pairs and *all* triples of symmetric matrices has common corank $2=t$; random full-rank families at $n=5,6$ reach $t$ whenever the dimension count predicts it ($s\le3$). This is too small to probe the $n^2/\log^2n$ regime; the first non-trivial test is $n\approx16$, $s\approx8$, $t=4$, where exhaustive search over $P$ ($2^{136}$) is impossible and an SAT/ILP or algebraic formulation would be needed.

## (iv) Verdict

The pairs family behaves as it must (Proposition 2 of note 16 fails for every $(A,P)$, tightly at $\dim A=n/2$), and it does so through a clean parity identity, Theorem 1, which makes every $P$ fail at corank $1$ already. The identity is a new structural fact about symmetric matrices over $\mathbb F_2$ and a warning: the common-corank problem is false for structured families of size $2^{n/2}$ in the strongest possible way, so any positive solution for $s\ll n^2/\log^2n$ must exploit the small size of the family non-generically. **Open:** the common-corank problem in its stated range remains open; the recommended next step is a formulation that can be tested at $n\approx16$.
