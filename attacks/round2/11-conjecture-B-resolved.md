# Route 2 follow-up: Conjecture B$''$ and Conjecture B are true, with the sharp constant

Written 6 Sept 2026. Follow-up to `02-affine-supports.md` §5. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Numerical checks in `scripts/check_conjecture_Bpp.py`, `scripts/check_theoremA.py` and the other `scripts/check_Bpp_*.py` files (run with `uv run --with numpy python scripts/<file>`).

## (i) Target statements (from `02-affine-supports.md` §5)

Notation. $P(x) = \lvert x\rvert/8 \bmod 1$ on $\mathbb F_2^n$. For a linear subspace $V \le \mathbb F_2^n$,
$$\beta(V) = \Pr_{h,k\in V}\big[h*k \in V^{\perp}\big] = \lVert e(P\rvert_{a+V})\rVert_{U^3(a+V)}^{8},\qquad \rho(V) = \log_2\frac{1}{\beta(V)},$$
where $*$ is the coordinatewise product. For a symmetric trilinear form $T$ on $\mathbb F_2^d$,
$$\operatorname{bias}(T) = \mathbb E_{h,k,l}(-1)^{T(h,k,l)},\qquad \operatorname{AR}(T) = -\log_2\operatorname{bias}(T),\qquad D_T(h,k) := T(h,h,k).$$
$D_T$ is bilinear over $\mathbb F_2$ (the cross term $2T(h,h',k)$ vanishes). Route 2 reduced its structural conjecture to:

- **Conjecture B$''$.** $\operatorname{AR}(T) \ge c\cdot\operatorname{rk}(D_T)$ for an absolute $c>0$ and every symmetric trilinear $T$ over $\mathbb F_2$.
- **Conjecture B.** $\dim V \le \tfrac n2 + C\rho(V)$ for an absolute $C$ and every $V\le\mathbb F_2^n$.

The link: with $M$ an $n\times d$ generator matrix of $V$ (rows $\lambda_1,\dots,\lambda_n\in(\mathbb F_2^d)^*$), $\rho(V) = \operatorname{AR}(T_S)$ for $T_S = \sum_i\lambda_i^{\otimes 3}$, and $D_{T_S} = M^{\mathsf T}M$, of rank $\dim V - \dim(V\cap V^\perp) \ge 2\dim V - n$.

## (ii) Main results

**Theorem A (level sets of a symmetric family with prescribed diagonal). Proved.** Let $R\ge 1$ and let $\xi\mapsto B_\xi$ be an *affine* map from $\mathbb F_2^R$ to symmetric $R\times R$ matrices over $\mathbb F_2$ such that $\operatorname{diag}(B_\xi) = \xi$ for every $\xi$. Then for every $r\ge 0$
$$\#\{\xi\in\mathbb F_2^R : \operatorname{rk}B_\xi \le r\}\ \le\ \sum_{k=0}^{r}\binom Rk .$$
Equality for all $r$ when $B_\xi = \operatorname{diag}(\xi)$.

**Corollary B (bias). Proved.** Let $T \in E^*\otimes\operatorname{Sym}^2(F^*)$ be a trilinear form over $\mathbb F_2$ that is symmetric in its last two slots, $d = \dim E$, $T_h := T(h,\cdot,\cdot)$, and let $R$ be the rank of the linear map $h\mapsto\operatorname{diag}(T_h)\in F^*$. Then
$$\#\{h\in E: \operatorname{rk}T_h\le r\}\ \le\ 2^{d-R}\sum_{k\le r}\binom Rk\quad\text{for all } r,\qquad\text{and}\qquad \mathbb E_{h\in E}\,2^{-\operatorname{rk}T_h}\ \le\ \Big(\frac34\Big)^{R}.$$

**Corollary C (Conjecture B$''$, sharp form). Proved.** For every symmetric trilinear form $T$ over $\mathbb F_2$,
$$\operatorname{bias}(T)\ \le\ \Big(\frac34\Big)^{\operatorname{rk}D_T},\qquad\text{i.e.}\qquad \operatorname{AR}(T)\ \ge\ \log_2\tfrac43\cdot\operatorname{rk}(D_T) = 0.415\,\operatorname{rk}(D_T).$$
The constant $\log_2\frac43$ is optimal: $T = \sum_{i\le R}e_i^{\otimes 3}$ has $\operatorname{rk}D_T = R$ and $\operatorname{bias} = (3/4)^R$.

**Corollary D (Conjecture B, sharp form). Proved.** For every linear $V\le\mathbb F_2^n$,
$$\beta(V)\ \le\ \Big(\frac34\Big)^{\dim V-\dim(V\cap V^\perp)}\ \le\ \Big(\frac34\Big)^{2\dim V-n},\qquad\text{hence}\qquad \dim V\ \le\ \frac n2 + \frac{\rho(V)}{2\log_2(4/3)} = \frac n2 + 1.205\,\rho(V).$$
Both inequalities are tight for $V = \{(y,y)\}\oplus\mathbb F_2^m$ (pairing on $n-m$ coordinates, free on $m$): $\dim V = n/2+m/2$, $V\cap V^\perp$ = the pairing part, $\beta(V) = (3/4)^m$.

**Proposition E (independent, weaker proof of B$''$). Proved.** $\operatorname{rk}(D_T)\le\operatorname{PR}(T)$ (partition rank) for every symmetric trilinear $T$. With Moshkovitz–Zhu arXiv:2603.11038 Cor. 1.5 ($\operatorname{SR}(T)\le(3+\tfrac{2}{q-1})\operatorname{AR}(T)$ for 3-tensors over $\mathbb F_q$, so $\operatorname{PR}\le 5\operatorname{AR}$ over $\mathbb F_2$) this gives $\operatorname{AR}(T)\ge\tfrac15\operatorname{rk}D_T$, i.e. Conjecture B with $C = 5/2$. Superseded by Corollary C, kept because it is the "analytic rank versus partition rank" route the folder was created to explore.

**Remark (what it is not).** These are analytic-rank statements: invariant under replacing the linear combination by an arbitrary function of the quadratics. By the PSV barrier they cannot by themselves give anything super-linear in $n$ for $\chi(\lvert T\rangle^{\otimes n})$; see (iv) for exactly what they improve in Route 2.

## (iii) Proofs

Throughout, functions $\mathbb F_2^R\to\mathbb F_2$ are identified with multilinear polynomials in $\xi_1,\dots,\xi_R$ (reduce by $\xi_i^2 = \xi_i$); $\xi^J := \prod_{j\in J}\xi_j$; $\mathcal P_{\le r}$ = polynomials of degree $\le r$, $\dim\mathcal P_{\le r} = \sum_{k\le r}\binom Rk$.

**Lemma 1 (principal minors are unitriangular).** In the setting of Theorem A, for $I\subseteq[R]$ let $P_I(\xi) := \det\big(B_\xi[I,I]\big)\in\mathbb F_2$. Then, as a multilinear polynomial,
$$P_I(\xi) = \xi^{I} + q_I(\xi),\qquad \deg q_I\le\lvert I\rvert-1 .$$

*Proof.* In characteristic $2$, $\det M = \sum_{\sigma\in\operatorname{Sym}(I)}\prod_{i\in I}M_{i\sigma(i)}$. For symmetric $M$ the summands of $\sigma$ and $\sigma^{-1}$ coincide ($\prod_i M_{i\sigma^{-1}(i)} = \prod_j M_{\sigma(j)j} = \prod_j M_{j\sigma(j)}$), so all non-involutions cancel in pairs and
$$\det M = \sum_{\sigma = \sigma^{-1}}\ \prod_{i\in\operatorname{Fix}\sigma}M_{ii}\prod_{\{i,j\}\text{ a 2-cycle of }\sigma}M_{ij}^{2}.$$
For $M = B_\xi$: $M_{ii} = \xi_i$, and $M_{ij} = a_{ij}(\xi)$ is an affine function of $\xi$ with values in $\mathbb F_2$, so $a_{ij}(\xi)^2 = a_{ij}(\xi)$. An involution with $c$ two-cycles therefore contributes a product of $\lvert I\rvert - 2c$ coordinates and $c$ affine functions, a polynomial of degree $\le\lvert I\rvert - c$. The identity ($c = 0$) contributes $\xi^I$; every other involution has $c\ge 1$. $\square$

**Lemma 2.** If $\operatorname{rk}B_\xi\le r$ and $\lvert I\rvert = r+1$ then $P_I(\xi) = 0$ (a minor of size exceeding the rank). $\square$

**Lemma 3 (Reed–Muller duality).** With $\langle u,v\rangle := \sum_{\xi}u(\xi)v(\xi)\in\mathbb F_2$, the orthogonal complement of $\mathcal P_{\le r}$ is $\mathcal P_{\le R-r-1}$.
*Proof.* $\langle\xi^J,\xi^K\rangle = \#\{\xi:\xi^{J\cup K} = 1\} = 2^{R-\lvert J\cup K\rvert}\equiv[J\cup K = [R]]$. If $\lvert J\rvert\le r$ and $\lvert K\rvert\le R-r-1$ then $J\cup K\ne[R]$, so $\mathcal P_{\le R-r-1}\subseteq\mathcal P_{\le r}^{\perp}$; the dimensions agree ($\sum_{k\ge r+1}\binom Rk = \sum_{k\le R-r-1}\binom Rk$). $\square$

*Proof of Theorem A.* Fix $r\le R-1$ (for $r\ge R$ there is nothing to prove) and put $\mathcal H_r = \{\xi:\operatorname{rk}B_\xi\le r\}$.

Step 1: *no nonzero polynomial of degree $\le R-r-1$ is supported in $\mathcal H_r$.* Suppose $f\ne 0$, $\deg f\le R-r-1$, $f = 0$ outside $\mathcal H_r$. Let $\xi^J$ be a monomial of $f$ of maximal degree $m = \deg f$, and choose $I\subseteq[R]\setminus J$ with $\lvert I\rvert = r+1$ (possible since $m+r+1\le R$). The function $g := f\cdot P_I$ is identically zero: on $\mathcal H_r$ because $P_I = 0$ there (Lemma 2), off $\mathcal H_r$ because $f = 0$ there. On the other hand, compute the coefficient of $\xi^{J\cup I}$ in the multilinear reduction of $f\cdot P_I$. It is $\sum f_{J'}(P_I)_{I'}$ over pairs of monomials with $J'\cup I' = J\cup I$. Since $\lvert J'\rvert\le m$, $\lvert I'\rvert\le r+1$ and $\lvert J\cup I\rvert = m+r+1$, such a pair must have $\lvert J'\rvert = m$, $\lvert I'\rvert = r+1$, $J'\cap I' = \emptyset$. By Lemma 1 the only monomial of $P_I$ of degree $r+1$ is $\xi^I$, so $I' = I$ and then $J' = J$. The coefficient is $f_J\cdot 1 = 1\ne 0$, so $g\ne 0$: contradiction.

Step 2: *the evaluation map $\operatorname{ev}:\mathcal P_{\le r}\to\mathbb F_2^{\mathcal H_r}$ is surjective.* If not, some nonzero $f:\mathcal H_r\to\mathbb F_2$ satisfies $\sum_{\xi\in\mathcal H_r}f(\xi)p(\xi) = 0$ for all $p\in\mathcal P_{\le r}$; extending $f$ by zero, $f\in\mathcal P_{\le r}^{\perp} = \mathcal P_{\le R-r-1}$ (Lemma 3), contradicting Step 1.

Hence $\lvert\mathcal H_r\rvert\le\dim\mathcal P_{\le r} = \sum_{k\le r}\binom Rk$. For $B_\xi = \operatorname{diag}(\xi)$, $\operatorname{rk}B_\xi = \lvert\xi\rvert$ and equality holds. $\square$

*Proof of Corollary B.* Let $\delta: E\to F^*$, $h\mapsto\operatorname{diag}(T_h)$, with image $Q$ of dimension $R$ and kernel $K$ of dimension $d-R$. Choose a complement $C$ of $Q$ in $F^*$ and put $F_1 := C^{\perp}\le F$, so $\dim F_1 = R$ and $Q\cap F_1^{\perp} = Q\cap C = 0$; then the restriction map $Q\to F_1^*$ is a bijection. Put $T'_h := T_h\rvert_{F_1\times F_1}$; its diagonal is $\delta(h)\rvert_{F_1}$, so $h\mapsto\operatorname{diag}(T'_h)$ is a surjection $E\to F_1^*$ with kernel exactly $K$. Fix a complement $E_1$ of $K$ and coordinates on $E_1\cong\mathbb F_2^R$ in which $\operatorname{diag}(T'_{h_1})= h_1$. For each fixed $h_0\in K$, the family $h_1\mapsto T'_{h_1+h_0} = T'_{h_1}+T'_{h_0}$ ($h_1\in E_1$) is *affine* in $h_1$, symmetric, with diagonal $h_1$ (the forms $T'_{h_0}$, $h_0\in K$, are alternating). Theorem A applies to each of the $2^{d-R}$ translates, and $\operatorname{rk}T_h\ge\operatorname{rk}T'_h$, giving the level-set bound. For the bias, put $N(r) := \#\{h:\operatorname{rk}T_h\le r\}$ and $N^{\circ}(r) := 2^{d-R}\sum_{k\le r}\binom Rk$ (the value for $T^\circ := $ the diagonal tensor on $R$ coordinates tensored with $2^{d-R}$ zero directions). Abel summation gives
$$\sum_h 2^{-\operatorname{rk}T_h} = \sum_{r=0}^{d-1}2^{-r-1}N(r) + 2^{-d}N(d),$$
with positive weights and $N(d) = 2^d = N^\circ(d)$; since $N(r)\le N^\circ(r)$ for all $r$, the sum is at most the same expression for $T^\circ$, namely $2^{d-R}\sum_{\xi\in\mathbb F_2^R}2^{-\lvert\xi\rvert} = 2^{d-R}(3/2)^R$. Divide by $2^d$. $\square$

*Proof of Corollary C.* For fully symmetric $T$, $\operatorname{diag}(T_h)(k) = T(h,k,k) = D_T(k,h)$, so $R = \operatorname{rk}D_T$, and $\mathbb E_{k,l}(-1)^{T_h(k,l)} = \Pr_k[T_h(k,\cdot) = 0] = 2^{-\operatorname{rk}T_h}$, so $\operatorname{bias}(T) = \mathbb E_h 2^{-\operatorname{rk}T_h}\le(3/4)^{\operatorname{rk}D_T}$. Sharpness: for $T = \sum_{i\le R}e_i^{\otimes 3}$, $T_h = \operatorname{diag}(h)$. $\square$

*Proof of Corollary D.* $\rho(V) = \operatorname{AR}(T_S)$ with $D_{T_S} = M^{\mathsf T}M$ (`02-affine-supports.md` §5), whose rank is $\dim V-\dim(V\cap V^\perp)$; and $\dim(V\cap V^\perp)\le\dim V^\perp = n-\dim V$. Apply Corollary C. Tightness: for $V = \{(y,y)\}\oplus\mathbb F_2^m$ one has $V^\perp = \{(y,y)\}\oplus 0$, so $h*k\in V^\perp$ iff the free parts satisfy $x*x' = 0$, probability $(3/4)^m$, while $\dim V - \dim(V\cap V^\perp) = 2\dim V-n = m$. $\square$

*Proof of Proposition E.* Write $T = \sum_{i\le r_1}\alpha_i(h)\beta_i(k,l)+\sum_{i\le r_2}\gamma_i(k)\delta_i(h,l)+\sum_{i\le r_3}\epsilon_i(l)\zeta_i(h,k)$ with $r_1+r_2+r_3 = \operatorname{PR}(T)$ ($\alpha,\gamma,\epsilon$ linear; $\beta,\delta,\zeta$ bilinear). Then $D_T(h,k) = \sum_i\alpha_i(h)\beta_i(h,k)+\sum_i\gamma_i(h)\delta_i(h,k)+\sum_i\epsilon_i(k)\zeta_i(h,h)$. On the subspace $A := \bigcap_i\ker\alpha_i\cap\bigcap_i\ker\gamma_i$ (codimension $\le r_1+r_2$) the first two sums vanish, so $D_T(h,\cdot)\in\operatorname{span}\{\epsilon_i\}$ for $h\in A$. Since $h\mapsto D_T(h,\cdot)$ is linear, $\operatorname{rk}D_T\le\dim\{D_T(h,\cdot):h\in A\}+\operatorname{codim}A\le r_3+r_1+r_2$. $\square$

## (iv) Consequences inside Route 2 (all Proved, by substitution)

1. **Lemma 1.3 of `02-affine-supports.md` is replaced by the sharp bound.** For $\operatorname{codim}V = k$: $\rho(V)\ge 2\log_2\tfrac43\,(\tfrac n2 - k) = 0.415\,(n-2k)$, versus the old $0.415\,n - 3k$. The threshold "$\rho(V)\ge cn$ for $\operatorname{codim}V<0.138\,n$" becomes "for $\operatorname{codim}V<n/2$", the correct one (Theorem 2.1 shows nothing survives at $\dim V\le n/2$).
2. **Proposition 3.2 (coset families).** $\operatorname{codim}M\ge\tfrac n2 - \tfrac{24\,t}{2\log_2(4/3)} = \tfrac n2 - 28.9\,t$, so $t$ coset families need $\ge t\,2^{(n/2-28.9\,t)/t}$ terms. For $t = 1$ this is $2^{n/2-29}$, off from the exact $2^{n/2}$ of Proposition 3.1 only by the constant in Labib's Prop. 3.10.
3. **QPG magic-code states.** $\chi(\lvert\hat L\rangle)\ge\operatorname{fr}(L^\perp)\ge\rho(L^\perp)/24\ge\tfrac{0.83}{24}\,(\dim L^\perp - m/2)$: linear in the excess dimension, as predicted in `02-affine-supports.md`; and $\lvert\hat L\rangle$ has $\beta = 1$ only if $\dim L^\perp\le m/2$.
4. **Lemma 4.5(2) (single coverage).** $\eta_j>1/2$ now forces $\operatorname{codim}A_j\ge\tfrac n2 - \tfrac{8}{2\log_2(4/3)}\log_2\tfrac{1}{2\eta_j-1} = \tfrac n2 - 9.6\log_2\tfrac1{2\eta_j-1}$; in particular $\eta_j\ge 3/4$ gives $\operatorname{codim}A_j\ge n/2-9.6$, so a support that is mostly singly covered is within $O(1)$ of a pairing subspace in codimension.
5. **Approximate structure theorem, exact form.** Every affine support $a+V$ on which $e(P)$ has degree-3 Fourier rank $\le s$ satisfies $\dim V\le n/2 + 28.9\,s$ (via $\rho\le 24 s$); in the level-set form of Corollary B one also controls *how many* directions $h\in V$ have $\operatorname{rk}(b_h\rvert_V)\le r$: at most $2^{\dim(V\cap V^\perp)}\sum_{k\le r}\binom{R}{k}$, $R = \dim V-\dim(V\cap V^\perp)$.

What remains untouched: Open Lemma T (lossless transfer) and the $t=2$ coset-family question of §3; Corollary D does not bear on the square lost in Theorem 4.3.

## (v) Reformulations found on the way (Proved unless marked)

- **Monotonicity.** $\operatorname{bias}(T)\le\operatorname{bias}(T\rvert_{U\times U'\times U''})$ for all subspaces $U,U',U''$ (for each fixed value of the other variables, a subspace meets a coset of a subspace in at most its fair share). Used for the reduction in Corollary B and consistent with all data (the ratio $\operatorname{bias}(T)/\operatorname{bias}(T\rvert_{\text{hyperplane}})$ never exceeded $1$).
- **Idempotent algebras.** After reduction ($R = d$, diagonal map bijective), $x\cdot y := T(\cdot,x,y)$ is a commutative bilinear product on $\mathbb F_2^R$ with $x\cdot x = x$ for all $x$, and $\operatorname{bias}(T) = \Pr_{x,y}[x\cdot y = 0]$. Corollary B says: *in every commutative algebra over $\mathbb F_2$ in which every element is idempotent, two random elements multiply to zero with probability at most $(3/4)^{\dim}$*, with equality for the Boolean algebra $\mathbb F_2^R$ under $*$ (the only associative example). Every such algebra is $x\cdot y = \sum_{i=1}^{m}\lambda_i(x)\lambda_i(y)w_i$ with $\sum_i w_i\lambda_i = \operatorname{Id}$; the case needed for Conjecture B is $V\le\mathbb F_2^n$ nondegenerate with $v\cdot v' = \pi_V(v*v')$, $w_i = \pi_V(e_i)$.
- **Quotient identity.** For $w\ne 0$, $\Pr[x\cdot y\in\{0,w\}]$ is the bias of the quotient algebra $E/\langle w\rangle$ (again idempotent, reduced). Hence Corollary B also follows by induction from the "key lemma" $\max_{w\ne0}\Pr[x\cdot y = w]\ge\tfrac13\Pr[x\cdot y = 0]$, which is **numerically true in all reduced cases tested (tight for Boolean algebras) but not proved**; Theorem A bypasses it. Averaged versions of the key lemma (over a canonical frame, or over all $w$ with weights $2^{-\operatorname{rk}}$) are **False**; the good $w$ must be chosen, and "$w$ maximizing $\#\{x: w\in x\cdot E\}$" never failed numerically.
- **Rank-one slices.** The elements $h$ with $\operatorname{rk}T_h = 1$ have linearly independent diagonals (a minimal dependency $\sum_{i\in I}\delta_i = 0$ would force $\sum_{i\ne j\in I}\delta_i\otimes\delta_j = 0$ with the $\delta_i$ independent). This is the $r = 1$ case of Theorem A; the $r = R-1$ case is "$\det B_\xi$ has top coefficient $1$"; Theorem A interpolates.
- **No large flats of low rank.** Theorem A implies that no affine subspace of $\xi$-space of dimension $r+1$ lies in $\{\operatorname{rk}B_\xi\le r\}$ (its indicator would be a polynomial of degree $R-r-1$ supported there). Equivalently: *an affine family of symmetric matrices over $\mathbb F_2$ of dimension $m$ whose diagonals are affinely independent contains a matrix of rank $\ge m$*, the matrix analogue of "a $m$-dimensional flat in $\mathbb F_2^R$ contains a vector of weight $\ge m$".
- **Hyperplane induction does not work naively (False as a strategy).** Even for the extremal diagonal tensor, restricting to the hyperplane $\{\xi: \sum_i\xi_i = 0\}$ produces a family (the three nonzero functionals on $\mathbb F_2^2$, bias $7/16$) for which $\operatorname{bias}(T)/\operatorname{bias}(T\rvert_{H}) = 0.96 > 3/4$; the induction step holds when some slice has rank one (take $H = \operatorname{Ann}(w)$) and fails for the natural "minimal rank" and "canonical hyperplane" choices otherwise.

## (vi) Numerical verification (all consistent with the theorems)

- Sharp bias bound $\operatorname{bias}(T)\le(3/4)^{\operatorname{rk}D_T}$: every symmetric trilinear form on $\mathbb F_2^d$, $d\le 4$ (all $2^{20}$ for $d=4$), random samples for $d = 5,6,7$; maximum ratio exactly $1$, minimum of $\operatorname{AR}/\operatorname{rk}D_T$ exactly $\log_2(4/3)$ (`check_conjecture_Bpp.py`).
- Subspace form $\beta(V)\le(3/4)^{\dim V-\dim(V\cap V^\perp)}$: every subspace of $\mathbb F_2^n$, $n\le 7$; random subspaces for $n\le 12$ (same script).
- Level-set bound of Corollary B for all $r$: exhaustive $d\le 4$, random $d = 5,6$; max ratio exactly $1$ (`check_Bpp_diagnostics.py` item (A)).
- Theorem A with affine alternating part, and Lemma 1 via Möbius inversion of the truth table of $P_I$: random families $R\le 7$, no failures (`check_theoremA.py`).
- Surjectivity of $\mathcal P_{\le r}\to\mathbb F_2^{\mathcal H_r}$ in the reduced case: no failures in $\approx 3700$ (tensor, $r$) pairs (`check_Bpp_polymethod.py`).

## (vii) Verdict

**Conjecture B$''$ and Conjecture B are theorems, with the optimal constants** $\operatorname{AR}(T)\ge\log_2\tfrac43\,\operatorname{rk}D_T$ and $\dim V\le\tfrac n2+\rho(V)/(2\log_2\tfrac43)$. The proof is a polynomial-method argument on principal minors of symmetric matrices in characteristic $2$, self-contained, and gives the stronger level-set statement (Theorem A), which is possibly of independent interest in the theory of spaces of symmetric matrices over $\mathbb F_2$. Strategically this closes item (a) of the follow-ups in `02-affine-supports.md` §7 and sharpens every $\rho$-dependent constant in that route, but by the PSV barrier it cannot yield super-linear bounds on $\chi(\lvert T\rangle^{\otimes n})$ on its own; the live items remain Open Lemma T and the $t = 2$ coset-family question.
