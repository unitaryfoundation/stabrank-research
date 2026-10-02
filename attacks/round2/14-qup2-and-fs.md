# The quadratic uncertainty principle QUP$_2$ and the test problem $\operatorname{fs}(\lvert 0^n\rangle)$

Written 6 Sept 2026, following up Conjecture 5 of `01-degree3-sparsity.md`. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Scripts: `scripts/check_delta0_fullsupport.py` (exhaustive, $n\le4$), `scripts/search_fs_delta0_heuristic.py` and `scripts/search_fs_delta0_chunked.py` (alternating-optimisation search, $n = 5,6$).

## (i) Statements and literature

Dictionary $\mathcal Q_n$: the full-support stabilizer amplitudes $e(Q) = i^{m\cdot x}(-1)^{q(x)}$, $m\in\mathbb Z_4^n$, $q$ quadratic ($\lvert\mathcal Q_n\rvert = 4^n2^{\binom n2}$). For $g:\mathbb F_2^n\to\mathbb C$ let $\operatorname{fs}(g)$ be the least $s$ with $g\in\operatorname{span}$ of $s$ elements of $\mathcal Q_n$; $\operatorname{fs}_n := \operatorname{fs}(\delta_0)$, $\delta_0 = \mathbf 1[x=0]$.

- **QUP$_2$ (Conjecture).** If $g = \sum_{j\le s}c_je(Q_j)\ne 0$ then $\Pr_x[g(x)\ne 0]\ge s^{-2}$.
- **Test problem (Conjecture).** $\operatorname{fs}_n = 2^{\lceil n/2\rceil}$. QUP$_2$ implies $\operatorname{fs}_n\ge 2^{n/2}$.

**Literature (corrected 6 Sept 2026, see `15-qup2-theorem.md` (iii)).** The "quadratic uncertainty principle" of Filmus–Hatami–Heilman–Mossel–O'Donnell–Sachdeva–Wan–Wimmer (Simons open-problem list 2014), Williams (CCC 2018), PSV (Quantum 2022) and Mehraban–Tahmasbi is the conjecture that $\mathrm{AND} = \sum_{j\le r}c_j(-1)^{q_j}$ forces $r\ge 2^{\Omega(n)}$, with best known bound $r\ge n/2$ (Chevalley–Warning; Labib, Quantum 2022, Thm 6.2 for higher degree). This is *the special case $g = \delta_0$* of QUP$_2$ (the first version of this note wrongly called it a different statement): QUP$_2$ with $\Pr[g\ne0]\ge s^{-C}$ gives $\operatorname{fs}_n\ge 2^{n/C}$, and even a bound $2^{-o(s)}$ would give a super-linear bound for AND, open since 2014. QUP$_2$ itself, as a support-versus-sparsity statement for arbitrary combinations, was not found in the literature. The standard dictionary uncertainty principles (Elad–Bruckstein, Gribonval–Nielsen) need small coherence, while $\mathcal Q_n$ has coherence $2^{-1/2}$, so they give nothing. Garcia–Markov–Cross (*On the geometry of stabilizer states*, QIC 2014) classify linearly dependent triples of stabilizer states; the full-support case is Lemma 2 of `13-t2-coset-families.md`.

**Equivalent forms of $\operatorname{fs}_n$ (Proved).**
1. Least number of stabilizer states with full support in the computational basis whose span contains $\lvert0^n\rangle$.
2. (Fourier dual.) Least $s$ with $\mathbf 1 = \sum_{j\le s}d_j\,e(\tilde Q_j)\mathbf 1_{A_j}$, $A_j$ affine, $\tilde Q_j$ a quadratic phase on $A_j$ whose bilinear form is *nondegenerate* on the direction space of $A_j$. (A quadratic phase on $A$ has full-support Fourier transform iff its form is nondegenerate: the Gauss sum $\E_{A}e(\tilde Q)\chi_\xi$ is nonzero for all $\xi$ iff every linear part lies in the image of the form.)
3. Least number of stabilizer states $t_j$ with $\langle\xi\rvert_X t_j\rangle\ne 0$ for every $X$-basis state whose span contains $\lvert+^n\rangle$.

## (ii) Values and constructions

**Proved.** $\operatorname{fs}_1 = 2$, $\operatorname{fs}_2 = 2$ ($\delta_{00} = \tfrac12(1+(-1)^{x_1\lor x_2})$), $\operatorname{fs}_3 = 4$, $\operatorname{fs}_4 = 4$ (exhaustive, `check_delta0_fullsupport.py`). $\operatorname{fs}$ is monotone under restriction to subspaces and sub-multiplicative under tensor products, so $\operatorname{fs}_n\le 2^{\lceil n/2\rceil}$ (pairs construction: $\delta_0 = \prod_{\text{pairs}}\tfrac12(1+(-1)^{x_{2i-1}\lor x_{2i}})$, coefficients $2^{-n/2}$, forms $B_S = \bigoplus_{i\in S}\begin{pmatrix}0&1\\1&0\end{pmatrix}$ for $S\subseteq[n/2]$).

**New (found by search, verified exactly): $\operatorname{fs}_5\le 7$.** A $7$-term representation of $\lvert0^5\rangle$ with coefficients $\tfrac{1\pm i}{8}$ (six terms) and $\tfrac14$ (one term); besides the constant phase it uses five phases with bilinear form of full rank $5$ and one of rank $4$, so it is not a product construction (which gives $8$). Explicit exponent vectors (values of $m\cdot x+2q(x)\bmod 4$ over $x\in\mathbb F_2^5$ in lexicographic order) are recorded in `search_fs_delta0_heuristic.py`'s output log and reproduced in (vi). Hence $\operatorname{fs}_5\in\{6,7\}$; both values are consistent with QUP$_2$, which requires $\operatorname{fs}_5\ge 6$. Note $7^{1/5}>\sqrt2$, so this does not improve the asymptotic rate. Whether $\operatorname{fs}_6\le 7$ (which would refute the exponent $2$ in QUP$_2$, as $7^2<2^6$) is unresolved: the chunked $n = 6$ search (`search_fs_delta0_chunked.py`) was stopped before completion, and finite-case searches were then discontinued.

## (iii) Lower bounds (Proved)

Write a representation of $\delta_0$ grouped by bilinear form: $\delta_0 = \sum_{a=1}^{t}e(Q_a)f_a$ with distinct forms $B_a$, $f_a = \sum_\lambda\hat f_a(\lambda)\chi_\lambda$ of character sparsity $s_a$, $s = \sum_as_a$, $m_a := \lVert\hat f_a\rVert_1$, $r_{ab} := \operatorname{rk}(B_a-B_b)$.

**Lemma 1 (four elementary facts).**
1. $\sum_a m_a\ge 1$ (evaluate at $x = 0$).
2. $\lVert f_a\rVert_2^2\ge m_a^2/s_a$ (Cauchy–Schwarz on the support of $\hat f_a$).
3. $\lvert\langle e(Q_a)f_a,\,e(Q_b)f_b\rangle\rvert\le 2^{-r_{ab}/2}m_am_b$ (expand in characters; $\lvert\E e(R)\chi_\nu\rvert\le 2^{-\operatorname{rk}B_R/2}$).
4. $2^{-n} = \lVert\delta_0\rVert_2^2\ge\sum_a\lVert f_a\rVert_2^2-\sum_{a\ne b}\lvert\langle e(Q_a)f_a,e(Q_b)f_b\rangle\rvert$.

**Proposition 2 (far forms).** $\displaystyle\sum_{a\ne b}2^{-r_{ab}/2}m_am_b\ \ge\ \Big(\sum_am_a\Big)^2\Big(\frac1s-2^{-n}\Big).$ In particular, if $r_{ab}\ge R$ for all $a\ne b$ with $2^{R/2}\ge 2s$, then $s\ge 2^{n-1}$.

*Proof.* By Lemma 1(2) and Cauchy–Schwarz, $\sum_a\lVert f_a\rVert_2^2\ge\sum_am_a^2/s_a\ge(\sum_am_a)^2/s$; insert into Lemma 1(4) with 1(3). If all $r_{ab}\ge R$ the left side is $\le 2^{-R/2}(\sum m_a)^2\le(\sum m_a)^2/(2s)$, so $2^{-n}\ge(\sum m_a)^2/(2s)\ge 1/(2s)$. $\square$

So a representation with $s\ll 2^{n}$ terms must have its $m$-mass concentrated on pairs of forms at rank distance $\le 2\log_2(2s)$: cheap representations are *clustered*. The pairs construction has nearest-neighbour distance $2$.

**Proposition 3 (common isotropic subspace; superseded by Corollary 4 of `15-qup2-theorem.md`, $\operatorname{fs}_n\ge n/3+1$, and by Williams' $n/2$ for real phases).** Any representation with $s$ terms satisfies $s\ge 2^{\lfloor(n+1)/s\rfloor - 1}$; hence
$$\operatorname{fs}_n\ \ge\ (1-o(1))\,\frac{n}{\log_2 n}.$$
More precisely, the number $t$ of distinct bilinear forms satisfies $n\le(2t+1)\log_2 s+4t$.

*Proof.* Let $D_j := B_j-B_1$ ($j = 2,\dots,s$). Build $w_1,w_2,\dots$ greedily: $w_{k+1}$ must satisfy $D_j(w_{k+1},w_i) = 0$ ($i\le k$) and $D_j(w_{k+1},w_{k+1}) = 0$; since $v\mapsto D_j(v,v)$ is linear over $\mathbb F_2$, these are $\le(s-1)(k+1)$ linear conditions, so a vector outside $\operatorname{span}(w_1..w_k)$ exists while $n-(s-1)(k+1)>k$. This gives $W$ with $\dim W\ge\lfloor(n+1)/s\rfloor$ on which every $D_j$ vanishes identically. On $W$ each $Q_j-Q_1$ has zero bilinear form, hence degree $\le 1$, hence $e(Q_j-Q_1)\rvert_W = \kappa_j\chi_{\lambda_j}$; so $\overline{e(Q_1(0))}\,\delta_0^{W} = \sum_jc_j\kappa_j\chi_{\lambda_j}$ on $W$. The delta function on $W$ has all $2^{\dim W}$ Fourier coefficients nonzero, so $s\ge 2^{\dim W}$. For the refined statement, merge forms instead: while two forms are at rank distance $\le R := 2\log_2(2s)+2$, restrict to the radical of their difference (cost $\le R$ dimensions; on it the two phases differ by a character, so the classes merge with sparsities adding); after $\le t-1$ merges all remaining forms are $>R$ apart on a space of dimension $\ge n-(t-1)R$, and Proposition 2 gives $s\ge 2^{n-(t-1)R-1}$. $\square$

**Remark (why the obvious routes stop here).**
- The $\ell_2/\ell_\infty$ proof of the character uncertainty principle gives $\Pr[g\ne0]\ge\lambda_{\min}(G)/s$ for the Gram matrix $G$ of the phases used, and $\lambda_{\min}$ can be $2^{1-s}$ (full-support unary chain, `01-degree3-sparsity.md` Prop. 3), so it does not transfer.
- $2$-adic granularity ("denominators $\le\operatorname{poly}(s)$") fails: adding a unary-chain relation to a representation keeps $s+O(m)$ terms with denominators $2^{m/2}$. The $\pi$-adic digit comparison ($\pi = 1+i$) only shows that the coefficient vector has $\pi$-adic valuation $\le-2\log_2(n/3)$, because carries make the $k$-th digit of a sum a polynomial of degree up to $3\cdot 2^{k/2}$.
- Tensor-rank and flattening bounds for $\delta_0(x+y+z)$ reduce to $\sum_j2^{\operatorname{rk}B_j}\ge 2^n$, which only says some form has rank $\ge n-\log_2 s$.
- Merging close forms costs up to $2^{r}$ in character sparsity but the far-forms gain is only $2^{r/2}$; the radical-restriction merge above avoids the blow-up at the price of $r$ dimensions per merge, which is what caps the bound at $n/\log n$.

## (iv) What a proof of $\operatorname{fs}_n\ge 2^{\Omega(n)}$ needs

Proposition 2 says cheap representations are clustered; Proposition 3 says clusters cannot simply be collapsed. The missing ingredient is a way to charge a cluster of forms at mutual rank distance $\le 2\log_2 s$ *less* than $2\log_2 s$ dimensions per member, or a direct argument on the Fourier-dual covering problem (form 2 in (i)): the constant function written as a sum of nondegenerate stabilizer pieces, where single coverage forces each piece of rank $r\ge 1$ to be covered by the others on at least $\tfrac12-2^{-r/2}$ of its points (a nondegenerate quadratic phase is constant on at most that fraction). The pairs construction in this picture consists of the coordinate subspaces $A_S$, $S\subseteq[n/2]$, with the direct sum of $\lvert S\rvert$ hyperbolic planes as form, each point covered $2^{n/2-\lvert T(\xi)\rvert}$ times.

## (v) Verdict

**Open.** QUP$_2$ and $\operatorname{fs}_n = 2^{\lceil n/2\rceil}$ remain conjectures. Proved: the exact values for $n\le4$; $\operatorname{fs}_5\le 7$ (new, non-product); the clustering law (Proposition 2); the lower bound $\Omega(n/\log n)$ and the bound $t\ge\Omega(n/\log s)$ on the number of distinct forms (Proposition 3; both superseded by the linear bounds $n/3+1$ and, for real phases, Williams' $n/2$, see `15-qup2-theorem.md`); the failure of the four natural routes (granularity, conditioning, tensor rank, naive merging). The special case $g = \delta_0$ is the open FHHMOSWW–Williams conjecture (literature paragraph above), so QUP$_2$ is at least that hard. The decisive small case is $n = 6$: a $7$-term representation would refute the exponent $2$ (though not exponential growth).

## (vi) The $7$-term representation of $\lvert0^5\rangle$

Rows give $a(x) = m\cdot x+2q(x)\bmod 4$ at $x = 00000,00001,\dots,11111$; the phase is $i^{a(x)}$; the coefficients are, in order, $\tfrac{1+i}8,\tfrac{1-i}8,\tfrac{1-i}8,\tfrac{1+i}8,\tfrac{1+i}8,\tfrac{1-i}8,\tfrac14$.
```
0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
0 2 2 2 0 0 2 0 3 1 3 3 3 3 3 1 1 1 1 3 3 1 3 3 2 2 0 2 0 2 2 2
0 0 2 0 3 1 3 3 0 0 2 0 3 1 3 3 2 2 0 2 1 3 1 1 0 0 2 0 3 1 3 3
0 3 3 0 0 1 3 2 1 2 2 1 3 2 0 1 2 3 3 2 2 1 3 0 3 2 2 3 1 2 0 3
0 3 3 2 0 3 1 0 2 1 3 2 0 3 3 2 3 2 2 1 3 2 0 3 1 0 2 1 3 2 2 1
0 2 0 0 3 3 3 1 2 0 2 2 1 1 1 3 0 0 2 0 1 3 3 3 0 0 2 0 1 3 3 3
0 2 2 2 2 2 0 2 0 2 0 0 2 2 2 0 2 2 2 0 2 0 2 2 2 2 0 2 2 0 0 0
```
Forms (rank, in order): $0,5,5,5,5,5,4$.
