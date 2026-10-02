# Route 2 follow-up: Open Lemma T after Corollary D

Written 6 Sept 2026, continuing `02-affine-supports.md` §4–5 and `11-conjecture-B-resolved.md`. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

Notation as in route 2: $(\ast)$ is $e(P) = \sum_{j\le r}c_j\,e(Q_j)\mathbf 1_{A_j}$ on $\mathbb F_2^n$, $A_j = a_j+L_j$, $k_j = \operatorname{codim}A_j$, $Q_j$ a nonclassical quadratic (stabilizer phase $i^{\ell_j(x)}(-1)^{q_j(x)}$, so $Q_j = \tfrac14\ell_j+\tfrac12 q_j$ with $\ell_j$ evaluated in $\mathbb Z$). $\operatorname{fr}(U)$ = least number of full-space quadratic phases on $U$ whose span contains $e(P\rvert_U)$; $B(m) := \operatorname{fr}(\mathbb F_2^m)$; $S(x) = \{j: x\in A_j\}$, $X_S = \{x: S(x) = S\}$, $\mu(x) = \lvert S(x)\rvert$.

## (i) What Lemma T now says

**Lemma T (Open).** There are $\epsilon, C>0$ such that every decomposition $(\ast)$ admits an affine $U$ with $\dim U\ge(\tfrac12+\epsilon)n$ and $\operatorname{fr}(U)\le C\,r^{1+o(1)}$.

By Corollary D of `11-conjecture-B-resolved.md`, $\rho(U)\ge 0.83\,(\dim U - n/2)\ge 0.83\,\epsilon n$ for every such $U$, so the analytic hypothesis of the original Lemma T is automatic; only the dimension and the sparsity remain.

**Proposition 1 (what Lemma T can and cannot deliver). Proved.**
1. *Ceiling.* Let $U_m$ be the pairing-extension subspace (pairing on $n-m$ coordinates, free on $m$, $m$ even), $\dim U_m = \tfrac n2+\tfrac m2$. Then $e(P\rvert_{U_m}) = e(\lvert y\rvert/4)\,e(P_m(z))$ and $\operatorname{fr}(U_m) = B(m)$ (product with a quadratic phase does not change $\operatorname{fr}$; the lower bound by restricting to $y = 0$). Hence $B^{\ast}(n) := \min\{\operatorname{fr}(U): \dim U\ge(\tfrac12+\epsilon)n\}\le B(2\epsilon n)$, and the best conclusion Lemma T can ever give is
$$\chi(\lvert T\rangle^{\otimes n})\ \ge\ B^{\ast}(n)^{1-o(1)},\qquad B^{\ast}(n)\le B(2\epsilon n).$$
2. *Sufficient condition.* Lemma T holds as soon as $B(2\epsilon n)\le\chi(\lvert T\rangle^{\otimes n})^{1+o(1)}$ (take $U = U_{2\epsilon n}$).
3. *Status of the target.* $B(m)\ge\chi(\lvert T\rangle^{\otimes m})$ trivially (a full-space decomposition is a stabilizer decomposition), and nothing better than the Mehraban–Tahmasbi $\tilde\Omega(m^2)$ is known for $B(m)$, which is Labib's $\operatorname{frank}_3(e(P))$ and the object of Problem 6.1. Conversely $B(m)\le 3^{m/2}$.

So Lemma T is a *transfer between two open problems*: it would make "$\chi(\lvert T\rangle^{\otimes n})$ super-quadratic" equivalent, up to $n^{o(1)}$ and a linear change of $n$, to "the full-space quadratic-phase sparsity of $e(\lvert x\rvert/8)$ is super-quadratic". It cannot produce a lower bound by itself. Everything below is about whether the transfer is plausible and what the identity $(\ast)$ actually forces.

## (ii) Correction to route 2: general position is not excluded

**Lemma 4.5(4) of `02-affine-supports.md` is False as stated**, and with it the claim (§4.4 and verdict item 3) that "generic configurations are impossible; the enemy is a highly structured overlapping family". The error: $\eta_j$ is the fraction of $A_j$ *not* covered by other supports. In general position with average multiplicity $\lambda = \sum_i 2^{-k_i}$, a point of $A_j$ escapes the other supports with probability $\approx e^{-\lambda}\le e^{-1} = 0.37$, so $\eta_j\approx e^{-\lambda}$, *not* $1-e^{-\lambda}$; this is below the threshold $\eta_j>1/2$ of part (2), which therefore says nothing. Parts (1)–(3) of Lemma 4.5 are correct. Consequently:

- The "bottleneck regime" of §4.4 (poly$(n)$ supports of codimension $\Theta(\log n)$ with exact cancellation on multiply covered points) is real, but the assertion that it must be *structured* (non-generic overlaps) has no proof. No argument in the folder excludes a family of supports in general position with multiplicity $\lambda\ge 2$.
- The heuristic of §4.4 that black-box transfer cannot beat $\sqrt B$ in general position therefore applies to a configuration that is not known to be impossible.

What single coverage *does* force, sharpened with Corollary D:

**Lemma 2 (single coverage, sharp form). Proved.** Let $A_j = a_j+L_j$ with $k_j = \operatorname{codim}A_j$, and $\eta_j = \lvert X_j\rvert/\lvert A_j\rvert$ the singly covered fraction. Then
$$\eta_j\ \le\ \frac18\Big(1+[\mathbf 1\in L_j^{\perp}]\Big)\ +\ \frac14\,2^{-(n-2k_j)/2}\ +\ \frac34\Big(\frac34\Big)^{(n-2k_j)/8}.$$
So for $k_j\le n/2-\omega(1)$: every support is covered by the others on at least $\tfrac34-o(1)$ of its points, and on at least $\tfrac78-o(1)$ unless $A_j$ lies in a fixed-parity coset $\{\lvert x\rvert\equiv b\bmod 2\}$.

*Proof.* On $X_j$, $e(P-Q_j)\equiv c_j$ (Lemma 4.5(1)), so $c_j = e(\gamma_j)$ with $\gamma_j\in\tfrac18\mathbb Z$, and $X_j\subseteq Z(F_j)$ for the nonclassical cubic $F_j := P-Q_j-\gamma_j$ on $A_j$, with values in $\tfrac18\mathbb Z/\mathbb Z$. By orthogonality, $\Pr_{A_j}[F_j = 0] = \tfrac18\sum_{t=0}^{7}\mathbb E_{A_j}e(tF_j)$.
- $t$ odd: $\partial_h\partial_k\partial_l(tF_j) = \tfrac t2\langle h*k,l\rangle = \tfrac12\langle h*k,l\rangle$, so $\lVert e(tF_j)\rVert_{U^3(A_j)}^8 = \beta(L_j)\le(3/4)^{n-2k_j}$ (Corollary D) and $\lvert\mathbb E e(tF_j)\rvert\le\beta(L_j)^{1/8}$.
- $t = 4$: $4Q_j\equiv 0$ (values of $Q_j$ lie in $\tfrac14\mathbb Z/\mathbb Z$), so $e(4F_j) = \pm(-1)^{\lvert x\rvert}$ and $\lvert\mathbb E_{A_j}e(4F_j)\rvert = [\mathbf 1\in L_j^\perp]$.
- $t = 2,6$: $2Q_j = \tfrac12\ell_j$ is a *linear* phase, so $2F_j = \lvert x\rvert/4 - \tfrac12\ell_j(x)+\text{const}$ is a nonclassical quadratic whose bilinear form is $\partial_h\partial_k(\lvert x\rvert/4) = \tfrac12\langle h,k\rangle$; hence $\lvert\mathbb E_{A_j}e(\pm 2F_j)\rvert\le 2^{-\operatorname{rk}(\langle\cdot,\cdot\rangle\rvert_{L_j})/2}\le 2^{-(n-2k_j)/2}$.
Summing gives the bound. $\square$

**Lemma 3 (multiply covered points: the $4^{\lvert S\rvert-1}$ pieces). Proved.** On $X_S$ one has $e(P-Q_{j_0}) = \sum_{j\in S}c_j\,e(Q_j-Q_{j_0})$ for any $j_0\in S$. The right side is a function of the $(\lvert S\rvert-1)$-tuple $(Q_j-Q_{j_0})_{j\ne j_0}\in(\tfrac14\mathbb Z/\mathbb Z)^{\lvert S\rvert-1}$. Hence $X_S$ is partitioned into at most $4^{\lvert S\rvert-1}$ pieces, each a level set of the nonclassical quadratic map $x\mapsto(Q_j-Q_{j_0})_{j}$ intersected with $X_S$, on each of which the cubic $P-Q_{j_0}$ is constant. For $\lvert S\rvert = 2$ and $\lvert c_1\rvert = \lvert c_2\rvert = 2^{-1/2}$ the two admissible values force $2(Q_1-Q_2) = \tfrac12(\ell_1-\ell_2)$ to be constant on $X_{12}$, i.e. $X_{12}$ lies in an affine hyperplane unless $\ell_1 = \ell_2$.

**Lemma 4 (cube constraint). Proved.** If $x, x+h, x+k, x+l, \dots, x+h+k+l$ all lie in a single piece of Lemma 3 (in particular in $X_j$), then $\langle h*k,l\rangle = 0$: the alternating sum of the constant function $P-Q_{j_0}$ over the cube equals $\partial_h\partial_k\partial_lP = \tfrac12\langle h*k,l\rangle$.

These are the constraints the identity puts on singly and doubly covered points. None of them contradicts a general-position family with multiplicity $\lambda\ge\ln 8\approx 2.08$ (Lemma 2 needs $e^{-\lambda}\le 1/8$), and Lemma 3 is compatible with Bravyi–Gosset-type cancellations. **I could not find a rigorous obstruction to general position.**

## (iii) Why expansion-based proofs of Lemma T need "dual concentration"

For $U = u+W$, term $j$ restricts to a support of codimension $\operatorname{codim}_U(A_j\cap U) = \dim W-\dim(W\cap L_j) = \dim\pi(L_j^\perp)$, where $\pi$ is the restriction of functionals to $W$; expansion (Theorem 4.1) costs $2^{\dim\pi(L_j^\perp)}$, and $A_j\cap U = \emptyset$ iff $a_j - u\notin W+L_j$. Hence the term-by-term bound is
$$\operatorname{fr}(U)\ \le\ \sum_{j:\ A_j\cap U\ne\emptyset}2^{\,k_j-\dim(L_j^\perp\cap W^\perp)} .$$
To have this $\le r^{1+o(1)}$ with $\dim W\ge(\tfrac12+\epsilon)n$ one needs, for all but an $r^{-1}$-weighted fraction of the terms, $\dim(L_j^\perp\cap W^\perp)\ge k_j-o(\log r)$: **the dual spaces $L_j^\perp$ (dimension $\approx\log r$) must almost all lie in one common subspace $W^\perp$ of codimension $\ge(\tfrac12+\epsilon)n$**, or the terms must be killed by translation, which requires $W+L_j\ne\mathbb F_2^n$, the same condition.

- **Bravyi–Gosset** satisfies this in the strongest form: all $L_j = L$ (pairing), and for $U = U_m$ only $2^{m/2}$ of the $2^{n/2}$ cosets meet $U$, each costing $2^{m/2}$: $\operatorname{fr}(U_m)\le 2^{m}$, consistent with $\operatorname{fr}(U_m) = B(m)\le 3^{m/2}$. **Proved.**
- **QPG**: supports are products of the 6-bit seed's supports, again a common structure. **Sketch** (not computed explicitly).
- **General position** (each $L_j^\perp$ a generic $\log r$-dimensional space): $\dim(L_j^\perp\cap W^\perp) = 0$ for every $W$ of dimension $>n/2$, no term is killed, and the term-by-term bound is $r\cdot 2^{\log r} = r^2$, the square of §4.4. In this regime Lemma T is true iff genuine cancellation makes $\operatorname{fr}(U)$ much smaller than the expansion count.

**Proposition 5 (dichotomy). Proved.** Either (a) there is $W$ with $\dim W\ge(\tfrac12+\epsilon)n$ such that $\sum_{j: A_j\cap(u+W)\ne\emptyset}2^{k_j-\dim(L_j^\perp\cap W^\perp)}\le r^{1+o(1)}$ for some $u$, and then Lemma T holds for this decomposition by Theorem 4.1 alone; or (b) every large $U$ has expansion count $\ge r^{1+\delta}$ and any proof of Lemma T must exhibit cancellation among the expanded full-space phases $e(\tilde Q_j)(-1)^{\langle\xi,x\rangle}$, $\xi\in\pi(L_j^\perp)$. Since the cancellation is a statement about the specific function $e(P\rvert_U)$, case (b) is equivalent to an upper bound on $\operatorname{fr}(U)$, i.e. to $B^{\ast}(n)\le r^{1+o(1)}$ directly.

## (iv) Verdict

- **Lemma T is not a lower-bound tool.** Even if proved it yields only $\chi(\lvert T\rangle^{\otimes n})\ge B^{\ast}(n)^{1-o(1)}$ with $B^{\ast}(n)\le B(2\epsilon n)$, and the full-space sparsity $B(m)$ is exactly as open as $\chi$ itself (best bound $\tilde\Omega(m^2)$, through $\chi$). Its value would be an *equivalence* between stabilizer rank and the full-space quadratic-phase sparsity of $e(\lvert x\rvert/8)$, which is the cleaner higher-order-Fourier question (Labib Problem 6.1 territory).
- **The structured-overlap premise was an error** (Lemma 4.5(4)); the correct consequence of single coverage is a *multiplicity* statement (Lemma 2: every low-codimension support is at least $3/4$, generically $7/8$, covered by the others), not a structural one. General-position families with average multiplicity $\ge 2.08$ are not excluded by anything in the folder.
- **In general position Lemma T is equivalent to the full-space upper bound it is supposed to transfer** (Proposition 5(b)); in the structured case it follows from expansion (5(a)). There is no intermediate regime where a new idea is visible.
- **Recommendation.** Stop working on the transfer and attack the full-space problem directly: prove $B(m) = \operatorname{frank}_3(e(\lvert x\rvert/8))\ge m^{2+\epsilon}$ by a method that is not a stabilizer-rank bound in disguise. That is the round-2 route 1 assignment (Sanyal-type sparsity versus rank for degree-3 phases), which never produced a report. If $B(m)$ turns out to be provably super-quadratic, Lemma T becomes worth revisiting; if $B(m)$ is provably close to $\chi(\lvert T\rangle^{\otimes m})$, Lemma T is automatically true and useless.

## (v) Corrections to propagate

- `02-affine-supports.md`: Lemma 4.5(4) second sentence and §4.4 last paragraph ("the identity cannot hold with supports in general position") and verdict item 3 ("Lemma 4.5 shows generic configurations are impossible") should be marked **False**. Lemma 4.5(2) remains valid but is superseded by Lemma 2 above.
- `REPORT.md` (round 2): the "Lemma 4.5, Verified" line should be amended; see the entry added there.
