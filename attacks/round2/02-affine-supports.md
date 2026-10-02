# Route 2: affine-subspace supports without the pigeonhole loss

Status of this file: written incrementally (6 Sept 2026). Every claim carries a label **Proved** / **Sketch** / **Conjecture** / **False**.

## (i) Route and target statement

Notation. $P(x) = |x|/8 \bmod 1$ on $\mathbb F_2^n$, $F = e(P)$, $|F|\equiv 1$. A stabilizer decomposition of $|T\rangle^{\otimes n}$ with $r$ terms, after multiplying through by $2^{n/2}$ and absorbing the normalisations $2^{(n-d_j)/2}$ into the coefficients, is an identity of functions on $\mathbb F_2^n$
$$e(P(x)) = \sum_{j=1}^{r} c_j\, e(Q_j(x))\,\mathbf 1_{A_j}(x), \qquad (\ast)$$
with $A_j = a_j + L_j$ affine subspaces, $k_j := \operatorname{codim} A_j = n - d_j$, $Q_j$ a nonclassical quadratic on $A_j$ (values in $\tfrac14\mathbb Z/\mathbb Z$). Terms with $k_j = 0$ are called *full-space terms*. Write $S(x) = \{j : x\in A_j\}$ (signature), $X_S = \{x : S(x) = S\}$, $B_S = \bigcap_{j\in S}A_j$.

For an affine subspace $U = a + V$ let
- $\operatorname{fr}(U) := \operatorname{frank}_3(e(P|_U))$ = least number of nonclassical quadratic phases *on all of $U$* whose span contains $e(P|_U)$ (Labib's degree-3 Fourier rank of the restriction);
- $\beta(V) := \|e(P|_{U})\|_{U^3(U)}^8$ (this depends only on the direction space $V$, Lemma 1.1), $\rho(V) := \log_2(1/\beta(V))$ ("analytic cubic rank" of $P|_U$).

Known full-space input (Labib): $\operatorname{fr}(U) \ge \operatorname{rank}_3(P|_U) \ge \rho(V)/24$ (Lemma 1.2 below), and $\rho(\mathbb F_2^n) = n\log_2(4/3) \approx 0.415\,n$.

**Target of the route.** A *transfer theorem*: from a hypothetical full-space lower bound $B$ ("$\operatorname{fr}(U) \ge B(\cdot)$ for suitable $U$") deduce a lower bound on the affine-support rank $r$ in $(\ast)$ that does not pass through the pigeonhole Claim 5.1 of PSV/Labib (which needs $r \le n/2$ to say anything and therefore caps every bound at $O(n)$).

**Summary of what is established below.**
1. An exact structure theorem for the subspaces on which the cubic $P$ degenerates (Theorem 2.1): $P|_{a+V}$ has degree $\le 2$ iff $V * V \subseteq V^{\perp}$ (coordinatewise product); such $V$ are self-orthogonal, hence $\dim V\le n/2$, with equality iff $V$ is a *pairing subspace* $\{x : x_i = x_{\pi(i)}\ \forall i\}$ for a perfect matching $\pi$. There are also *projective* degenerate subspaces (Reed–Muller) of dimension $n^{0.918}$, so "repeated coordinates" is not the only degeneracy mechanism. A quantitative form: $\rho(V) \ge 0.415\,n - 3\operatorname{codim}V$.
2. Consequences for restricted decomposition models (all **Proved**): partition decompositions need $\ge 2^{n/2}$ terms (Bravyi–Gosset is exactly a partition decomposition and is optimal in that class); a decomposition that is a sum of $t$ "coset-wise stabilizer" functions has $\ge t\,2^{(0.138\,n - 8t)/t}$ terms.
3. Two transfer theorems replacing the pigeonhole: *expansion* (a codim-$k$ support costs $2^k$ full-space terms) and *kill-by-one-hyperplane* (a high-codimension support costs one dimension, not two), and their combination. The clean black-box statement is $\chi(|T\rangle^{\otimes n}) \ge \tfrac12\sqrt{B_{1/2}(n)}$ where $B_{1/2}$ is the *robust* full-space rank (agreement with $e(P)$ on half the points). The loss is quadratic in $r$, and I show why it is inherent to any black-box transfer (Section 4.4).
4. Identification of the true bottleneck: supports of codimension $\Theta(\log r)$ with every point covered many times. The single-coverage lemma (Lemma 4.5) shows general-position configurations force near-degenerate supports, hence exponential $r$; so the enemy is highly structured overlapping.
5. A precise open lemma (Conjecture B, an "approximate structure theorem": $\operatorname{rank}_3(P|_V) \le \rho \Rightarrow \dim V \le n/2 + O(\rho)$), reduced to a statement about symmetric trilinear forms over $\mathbb F_2$; and the honest verdict that Route 2 *by itself* cannot produce super-linear bounds (it is a transfer route) and that the transfer available today loses a square.

---

## 1. Calculus of $P = |x|/8$ on affine subspaces (all Proved)

Write $\iota : \mathbb F_2 \to \{0,1\}\subset\mathbb Z$ for the standard lift and $h * k$ for the coordinatewise product in $\mathbb F_2^n$, $\langle h,k\rangle = \sum_i h_ik_i \bmod 2$.

**Lemma 1.0 (derivatives).** For $h,k,l,x\in\mathbb F_2^n$:
$$\partial_hP(x) = \tfrac{|h|}{8} - \tfrac14\sum_{i\in h} x_i,\qquad \partial_k\partial_hP(x) = -\tfrac14|h*k| + \tfrac12\sum_{i\in h*k}x_i,\qquad \partial_l\partial_k\partial_hP(x) = \tfrac12\,|h*k*l| = \tfrac12\langle h*k,l\rangle .$$
*Proof.* $|x+h| - |x| = \sum_{i\in h}(1-2x_i)$; iterate. $\square$

**Lemma 1.1 (restriction formula).** Let $A = a + V$, $V = \operatorname{im}(M)$ for an injective linear $M:\mathbb F_2^d\to\mathbb F_2^n$ with rows $\lambda_1,\dots,\lambda_n \in (\mathbb F_2^d)^*$. Then for $y\in\mathbb F_2^d$
$$P(a + My) = \frac{|a|}{8} + \frac18\sum_{i=1}^n \epsilon_i\,\iota(\lambda_i(y)),\qquad \epsilon_i = (-1)^{a_i}\in\{\pm1\}.$$
Grouping equal rows, with $\nu_\lambda := \sum_{i:\lambda_i=\lambda}\epsilon_i\in\mathbb Z$,
$$P|_A(y) = \mathrm{const} + \frac18\sum_{\lambda\in\Lambda_{\mathrm{odd}}}\iota(\lambda(y)) + (\text{a nonclassical polynomial of degree}\le 2),$$
where $\Lambda_{\mathrm{odd}} = \{\lambda \ne 0 : \nu_\lambda \text{ odd}\} = \{\lambda\neq 0: \text{$\lambda$ occurs an odd number of times among the rows}\}$. In particular the degree-3 part of $P|_A$ is independent of the translate $a$ and of the even-multiplicity rows, and
$$\partial_{h_1}\partial_{h_2}\partial_{h_3}(P|_A) = \tfrac12 \sum_{\lambda\in\Lambda_{\mathrm{odd}}}\lambda(h_1)\lambda(h_2)\lambda(h_3) = \tfrac12\langle Mh_1 * Mh_2, Mh_3\rangle .$$
*Proof.* $\iota(u\oplus a_i) = \iota(u) + a_i - 2a_i\iota(u) = a_i + \epsilon_i\iota(u)$. For the grouping: $\frac{\nu}{8}\iota(\lambda) = \frac{\iota(\lambda)}{8}\cdot(\nu \bmod 8)$ and $\frac{m}{8}\iota(\lambda)$ for even $m$ is $\frac{1}{4}\cdot\frac{m}{2}\iota(\lambda)$, which has degree $\le 2$ ($\frac14\iota(\lambda)$ has degree 2, $\frac12\lambda$ degree 1); for odd $\nu$, $\frac{\nu}{8}\iota(\lambda) - \frac18\iota(\lambda) = \frac{\nu-1}{8}\iota(\lambda)$ has degree $\le 2$. The derivative formula is Lemma 1.0 pulled back. $\square$

So $P|_A$ equals, up to a nonclassical quadratic, the *pullback of $|\cdot|/8$ on $\mathbb F_2^{N}$*, $N = |\Lambda_{\mathrm{odd}}|$, along the linear map $y\mapsto(\lambda(y))_{\lambda\in\Lambda_{\mathrm{odd}}}$, whose image is a subspace $W\le\mathbb F_2^N$ on which all coordinate functionals are *distinct and nonzero* (a *projective* subspace, i.e. $W^\perp$ has minimum distance $\ge 3$).

**Lemma 1.2 (bias, and the inverse-theorem link).** For $U = a+V$,
$$\beta(V) := \|e(P|_U)\|_{U^3(U)}^8 = \mathbb E_{h,k,l\in V}(-1)^{\langle h*k,l\rangle} = \Pr_{h,k\in V}\big[h*k\in V^\perp\big] = \mathbb E_{h\in V}\,2^{-\operatorname{rk}(b_h|_V)},$$
where $b_h(k,l) = \langle h*k,l\rangle$. Moreover for every nonclassical quadratic $Q$ on $U$, $|\langle e(P|_U), e(Q)\rangle| \le \beta(V)^{1/8}$, and hence (Labib Prop. 3.10 with $p=2$, $d=3$: $\operatorname{rank}_3 = s\Rightarrow$ correlation $\ge 2^{-3s}$ with some quadratic)
$$\operatorname{fr}(U)\ \ge\ \operatorname{rank}_3(P|_U)\ \ge\ \tfrac1{24}\rho(V).$$
*Proof.* $\|e(P|_U)\|_{U^3}^8 = \mathbb E_{y,h,k,l}e(\partial_h\partial_k\partial_l P|_U(y))$ and the third derivative is the constant $\frac12\langle h*k,l\rangle$ (Lemma 1.1), giving the first two equalities; the third is $\mathbb E_l(-1)^{\langle h*k,l\rangle} = \mathbf 1[h*k\in V^\perp]$; the fourth is $\Pr_k[k\in\operatorname{rad} b_h]$. For the correlation: $|\mathbb E f| \le\|f\|_{U^3}$ and $\|e(P|_U - Q)\|_{U^3} = \|e(P|_U)\|_{U^3}$ because $\partial^3 Q = 0$. Then combine with Lemma 3.13 and Prop. 3.10 of Labib. $\square$

**Lemma 1.3 (codimension loss for $\rho$).** If $\operatorname{codim} V = k$ then $\beta(V)\le 2^{3k}(3/4)^n$, i.e. $\rho(V)\ge n\log_2\tfrac43 - 3k$. (This is a bias-level version of Labib Lemma 3.11.)
*Proof.* $\beta(V)\le\sum_{w\in V^\perp}\Pr_{h,k\in V}[h*k = w]$, $|V^\perp| = 2^k$, and $\Pr_{h,k\in V}[h*k=w]\le 2^{2k}\Pr_{h,k\in\mathbb F_2^n}[h*k=w] = 2^{2k}4^{-|w|}(3/4)^{n-|w|}\le 2^{2k}(3/4)^n$. $\square$

Answer to the brief's question "is the bias $\le(3/4)^{\Omega(d)}$ for every $d$-dimensional $V$?": **No** (Theorem 2.1 gives $\beta = 1$ for $d = n/2$), but **yes with $d$ replaced by $n - 2.4\,k$** by Lemma 1.3, i.e. for all $V$ of codimension $k < 0.138\,n$.

---

## 2. Exact structure theorem for degenerate subspaces

**Theorem 2.1 (Proved).** Let $A = a + V\subseteq\mathbb F_2^n$ be an affine subspace, $\dim V = d$. The following are equivalent:
1. $P|_A$ is a nonclassical polynomial of degree $\le 2$ (equivalently $e(P|_A)$ is a constant times a stabilizer-state amplitude on $A$; equivalently $\operatorname{rank}_3(P|_A) = 0$; equivalently $\beta(V) = 1$);
2. $V * V\subseteq V^{\perp}$, i.e. $\langle u*v, w\rangle = 0$ for all $u,v,w\in V$;
3. with $\Lambda_{\mathrm{odd}}\subseteq(\mathbb F_2^d)^*\setminus\{0\}$ the odd-multiplicity rows of a generator matrix of $V$: $\mathbf 1_{\Lambda_{\mathrm{odd}}}\in RM(d-4,d)+\langle\delta_0\rangle$, i.e. the indicator of $\Lambda_{\mathrm{odd}}$ or of $\Lambda_{\mathrm{odd}}\cup\{0\}$, as a function on $(\mathbb F_2^{d})^*\cong\mathbb F_2^d$, is a polynomial of degree $\le d-4$ (the zero functional contributes nothing to the trilinear form, which is why it may be added freely).

Any such $V$ is self-orthogonal ($V\subseteq V^\perp$), so $d\le n/2$. If $d = n/2$ then, up to a permutation of coordinates, $V = \{(y,y): y\in\mathbb F_2^{n/2}\}$: a pairing subspace.

*Proof.* (1)$\Leftrightarrow$(2): $P|_A$ has degree $\le 2$ iff all third derivatives vanish, and by Lemma 1.1 these are $\frac12\langle u*v,w\rangle$, $u,v,w\in V$. (1)$\Leftrightarrow$(3): the trilinear form $\sum_{\lambda\in\Lambda_{\mathrm{odd}}}\lambda(h)\lambda(k)\lambda(l) = \langle\mathbf 1_{\Lambda_{\mathrm{odd}}},\chi_h\chi_k\chi_l\rangle$ where $\chi_h(\lambda) = \lambda(h)$ is a linear function of $\lambda$; the products $\chi_h\chi_k\chi_l$ ($h,k,l$ arbitrary, repetitions allowed) span the subspace $\{p\in RM(3,d): p(0) = 0\} = RM(3,d)\cap\delta_0^\perp$, so the form vanishes iff $\mathbf 1_{\Lambda_{\mathrm{odd}}}\in(RM(3,d)\cap\delta_0^\perp)^\perp = RM(d-4,d)+\langle\delta_0\rangle$.

Self-orthogonality: put $u = w = v_1$, $v = v_2$ in (2): $\langle v_1*v_2, v_1\rangle = \sum_i v_{1i}v_{2i} = \langle v_1,v_2\rangle = 0$. Hence $d\le n/2$.

Equality case: $d = n/2$ and $V\subseteq V^\perp$ force $V = V^\perp$; then (2) reads $V*V\subseteq V$, so $V$ is a subalgebra of the Boolean ring $(\mathbb F_2^n, +, *)$. Also $\mathbf 1\in V$: for $v\in V$, $\langle\mathbf 1,v\rangle = |v| \bmod 2 = \langle v,v\rangle = 0$, so $\mathbf 1\in V^\perp = V$. A unital subalgebra of $\mathbb F_2^n$ is spanned by the indicators of the blocks of a partition $\pi$ of $[n]$ (its minimal idempotents), so $\dim V = |\pi| = n/2$; self-orthogonality gives $\langle\mathbf 1_b,\mathbf 1_b\rangle = |b| \equiv 0$ for each block, and $n/2$ blocks of even size summing to $n$ all have size $2$. $\square$

**Remarks and examples (Proved).**
- (a) *Pairing subspaces.* $V = \{(y,y)\}$: rows $y_1,\dots,y_{n/2}$ each twice, $\Lambda_{\mathrm{odd}}=\emptyset$; indeed $P(y,y) = 2|y|/8 = |y|/4$, a nonclassical quadratic.
- (b) *Small odd sets.* $\Lambda_{\mathrm{odd}} = $ any affine 4-flat in $(\mathbb F_2^d)^*$ not through $0$ (16 functionals spanning a 5-dimensional space), or any 4-dimensional linear subspace minus $0$ (15 functionals spanning 4 dimensions), is degenerate; no nonempty $\Lambda_{\mathrm{odd}}$ of size $\le 14$ is (the minimum weight of $RM(d-4,d)$ is $16$, and adding $\delta_0$ changes the weight by one). In particular $\Lambda_{\mathrm{odd}}$ of size $1,2,3$ is never degenerate. E.g. $\Lambda_{\mathrm{odd}} = \{\lambda_1,\lambda_2,\lambda_1+\lambda_2\}$ gives $P|_A = \frac14(\iota\lambda_1+\iota\lambda_2 - \iota\lambda_1\iota\lambda_2)+\dots$, and $\frac14\iota\lambda_1\iota\lambda_2$ has degree $3$.
- (c) *Projective degenerate subspaces (no repeated coordinates).* Let $n = 2^m$, identify coordinates with points of $\mathbb F_2^m$, and let $V = RM(s,m)$ (evaluations of polynomials of degree $\le s$). Then $V*V\subseteq RM(2s,m)$ and $V^\perp = RM(m-s-1,m)$, so $V$ is degenerate whenever $2s\le m-s-1$, i.e. $s\le (m-1)/3$. For $s\ge 1$ the dual has minimum distance $2^{s+1}\ge 4$, so $V$ is projective: all $n$ coordinate functionals on $V$ are distinct and nonzero. With $s = (m-1)/3$: $\dim V = \sum_{i\le s}\binom mi = n^{H(1/3)+o(1)} = n^{0.918+o(1)}$. For $s = 1$, $m\ge 4$: all weights in $RM(1,m)$ are $0, 2^{m-1}, 2^m\equiv 0\pmod 8$, so $P|_V\equiv 0$ *identically*.
So the brief's guess "degenerate $=$ pairing subspace up to perturbation" is **False** as stated for dimensions below $n/2$ (Reed–Muller subspaces are degenerate, projective, and far from any pairing subspace), and **Proved** at dimension exactly $n/2$.
- (d) *A partition-type consequence.* For $a+V$ degenerate, $e(P|_{a+V}) = c\,e(Q)$ with $Q$ quadratic, so $|\langle s|T^{\otimes n}\rangle| = 2^{-(n-d)/2}$ for the corresponding stabilizer state $s$ — the largest possible overlap for a stabilizer state of support dimension $d$.

**Proposition 2.2 (odd-set inequality, Proved).** If $S\subseteq\mathbb F_2^d\setminus\{0\}$ spans $\mathbb F_2^d$ and $\sum_{\lambda\in S}\lambda\otimes\lambda = 0$ (in particular if $\sum_{\lambda\in S}\lambda^{\otimes 3} = 0$), then $|S|\ge 2d$.
*Proof.* Let $M$ be the $|S|\times d$ matrix with rows $S$; $\sum_\lambda\lambda\otimes\lambda = M^{\mathsf T}M = 0$ says the column space of $M$ (dimension $d$, since $S$ spans) is a self-orthogonal subspace of $\mathbb F_2^{|S|}$. For the "in particular": set two arguments equal, $\lambda(h)\lambda(h)\lambda(k) = \lambda(h)\lambda(k)$. $\square$

This re-proves $\dim V\le n/2$ for degenerate $V$ via Lemma 1.1: $n\ge|\Lambda_{\mathrm{odd}}| + 2\,(d - \dim\langle\Lambda_{\mathrm{odd}}\rangle)\ge 2d$.

**Connection to QPG's magic code states (Proved).** Qassim–Pashayan–Gosset define for a linear code $L\le\mathbb F_2^m$ the state $|\hat L\rangle\propto\sum_{x\in L^\perp}e^{i\pi|x|/4}|x\rangle$; in the present notation $|\hat L\rangle$ is the state with amplitude function $e(P)\mathbf 1_{L^\perp}$, so $\chi(\hat L)$ is exactly the *affine-support* stabilizer rank of $e(P|_{L^\perp})$. Their Theorem 4 says: if $\chi(T^{\otimes n}) = 2^{\gamma n\pm O(\log n)}$ then $\gamma\le\log_2\chi(\hat L)/(m - 2k)$ for every $L$ of dimension $k<m/2$, and they observe via McEliece's divisibility theorem that $|\hat L\rangle$ is a stabilizer state for Reed–Muller codes of high degree. Theorem 2.1 gives the exact criterion: **$|\hat L\rangle$ is a stabilizer state iff $L^\perp * L^\perp\subseteq L$**, and this forces $\dim L^\perp\le m/2$, so in the regime $k<m/2$ of their Theorem 4 one always has $\chi(\hat L)\ge 2$; more quantitatively $\chi(\hat L)\ge\operatorname{fr}(L^\perp)\ge\rho(L^\perp)/24\ge(0.415\,m - 3k)/24$ by Lemmas 1.2–1.3. (Their Reed–Muller example $R_{1,3}$, $m=8$, $k=4$, is the boundary case $\dim L^\perp = m/2$ with $L^\perp = R_{1,3}$ not a pairing subspace, hence not a stabilizer state, matching Theorem 2.1.)

---

## 3. Consequences for restricted decomposition models

**Proposition 3.1 (partition decompositions; Proved).** Suppose the supports $A_1,\dots,A_r$ in $(\ast)$ are pairwise disjoint. Then every $A_j$ is degenerate (Theorem 2.1), $|c_j| = 1$, $d_j\le n/2$, and $r\ge 2^{n/2}$, with equality iff every $A_j$ is a coset of a pairing subspace.

*Proof.* Since $e(P)$ vanishes nowhere, $\bigcup A_j = \mathbb F_2^n$. On $A_j$ the identity reads $e(P) = c_je(Q_j)$, so $|c_j| = 1$ and $P|_{A_j} - Q_j$ is constant, hence $P|_{A_j}$ has degree $\le 2$ and $d_j\le n/2$ by Theorem 2.1. Then $2^n = \sum_j 2^{d_j}\le r2^{n/2}$. $\square$

**Bravyi–Gosset is a partition decomposition.** On $\mathbb F_2^2$, $e(P) = (1,\omega,\omega,i)$ at $(00,01,10,11)$, $\omega = e^{i\pi/4}$. On the pairing subspace $\{00,11\}$ it is $i^{|y|}$ (a stabilizer amplitude), on the coset $\{01,10\}$ it is the constant $\omega$. So $|T\rangle^{\otimes 2} = \tfrac{1}{\sqrt2}\big[\tfrac{|00\rangle + i|11\rangle}{\sqrt2} + \omega\tfrac{|01\rangle+|10\rangle}{\sqrt2}\big]$, and $|T\rangle^{\otimes n}$ is a sum of $2^{n/2}$ stabilizer states supported on the $2^{n/2}$ cosets of the pairing subspace $\{x : x_{2i-1} = x_{2i}\}$. By Proposition 3.1 this is optimal among *all* partition decompositions, not just tensor-power ones. Both of the two supports are proper (codimension $1$ on two qubits, codimension $n/2$ on $n$ qubits): **the best known exact constructions use supports of codimension $\Theta(n)$**, exactly the regime where the pigeonhole is useless.

**Definition.** $G:\mathbb F_2^n\to\mathbb C$ is *$L$-cosetwise stabilizer* ($L\le\mathbb F_2^n$ linear) if on each coset $a+L$, $G = c_a\,e(Q_a)$ with $Q_a$ a nonclassical quadratic on $a+L$ ($c_a = 0$ allowed). Such a $G$ is a sum of $\le 2^{\operatorname{codim}L}$ stabilizer terms, and conversely every decomposition $(\ast)$ in which the supports are cosets of $t$ linear subspaces $L_1,\dots,L_t$ (all cosets of each) is a sum $e(P) = \sum_{i\le t}G_i$ of $L_i$-cosetwise stabilizer functions.

**Proposition 3.2 ($t$ coset families; Proved).** Suppose $e(P) = \sum_{i=1}^tG_i$ with $G_i$ $L_i$-cosetwise stabilizer, $K_i = \operatorname{codim}L_i$, and let $M = \bigcap_iL_i$. Then
1. $\operatorname{fr}(x+M)\le t$ for every $x\in\mathbb F_2^n$;
2. $\rho(M)\le 24\,t$, hence $\operatorname{codim}M\ge\tfrac13(n\log_2\tfrac43 - 24t)\ge 0.138\,n - 8t$;
3. the number of stabilizer terms is $\sum_i2^{K_i}\ge t\cdot 2^{(0.138\,n - 8t)/t}$.
For $t=1$ the exact Theorem 2.1 gives $2^{n/2}$ (Proposition 3.1). Under Conjecture B of Section 5 the bound in (3) improves to $t\cdot2^{(n/2 - Ct)/t}$.

*Proof.* (1) $x+M$ lies in a single coset of each $L_i$, on which $G_i$ is a constant times a quadratic phase; restricting to $x+M$ keeps it a quadratic phase. (2) Lemma 1.2: $\rho(M)\le 24\operatorname{rank}_3(P|_{x+M})\le 24\operatorname{fr}(x+M)\le 24t$; then Lemma 1.3. (3) $\sum_iK_i\ge\operatorname{codim}M$ and $\sum_i2^{K_i}\ge t\,2^{\frac1t\sum_iK_i}$ (AM–GM). $\square$

**Remark (a question raised by 3.2, not answered here).** Nothing proved here excludes $t=2$ with $K_1 = K_2\approx n/4$ and $M$ a pairing subspace, which would give $\chi(|T\rangle^{\otimes n})\le 2^{n/4+1}$, far below QPG's $2^{0.3963n}$. Such a decomposition requires the $2^{n/2}$ stabilizer pieces of Bravyi–Gosset, $\phi_w := e(P)|_{w\text{-th coset}}$, to be organised as $\phi_w = \Psi^1_{w_1}|_{\cdot} + \Psi^2_{w_2}|_{\cdot}$ with $w = w_1+w_2\in W_1\oplus W_2 = \mathbb F_2^{n/2}$ and $\Psi^i_{w_i}$ a single stabilizer amplitude on a coset of $L_i$ (dimension $3n/4$). In coordinates $x = (u, u+w)$ one has the exact formula $e(P(u,u+w)) = e(|w|/8)\,i^{\lvert u * \bar w\rvert}$ ($\bar w$ the complement), which is the structure to be matched. I could neither construct nor rule this out; it is a concrete upper-bound question worth a separate look, and (by Theorem 4 of QPG) also a lower-bound question about $\chi(\hat L)$ for codes with $\dim L^\perp = 3n/4$.

---

## 4. Transfer theorems without the pigeonhole

### 4.1 Expansion of indicators

**Theorem 4.1 (Proved).** Let $A = a+L$ have codimension $k$ and let $Q$ be a nonclassical quadratic on $A$. Then
$$e(Q)\mathbf 1_A = 2^{-k}\sum_{\xi\in L^\perp}(-1)^{\langle\xi,a\rangle}\,e(\tilde Q(x))(-1)^{\langle\xi,x\rangle},$$
where $\tilde Q$ is any nonclassical quadratic on $\mathbb F_2^n$ extending $Q$ (extend $Q$ by $0$ along a linear complement of $L$, after translating $a$ to $0$). Each summand is a full-space nonclassical quadratic phase. Consequently every decomposition $(\ast)$ yields $\operatorname{frank}_3(e(P))\le\sum_{j=1}^r2^{k_j}$; in particular if $B(n) := \operatorname{frank}_3(e(P))$ (the true full-space rank) then
$$\sum_{j=1}^r2^{k_j}\ \ge\ B(n).$$
So supports of codimension $\le K$ are handled with loss $2^K$: a decomposition all of whose supports have codimension $\le K$ has $r\ge B(n)2^{-K}$. Supports of codimension $O(\log n)$ therefore cost only a polynomial factor relative to the full-space problem.

### 4.2 Killing high-codimension supports one hyperplane at a time

**Theorem 4.2 (Proved).** Let $K\ge0$ and write $r_{\le K} = |\{j:k_j\le K\}|$, $r_{>K} = r - r_{\le K}$. Assume $\sum_{j:k_j>K}2^{-k_j}<1$ (automatic if $2^K\ge r$). Then there is an affine subspace $U$ with $\operatorname{codim}U\le r_{>K}$ such that $A_j\cap U=\emptyset$ for all $j$ with $k_j>K$, and hence on $U$
$$e(P|_U) = \sum_{j:k_j\le K}c_j\,e(Q_j)\mathbf 1_{A_j\cap U},\qquad \operatorname{codim}_U(A_j\cap U)\le k_j,$$
so $\operatorname{fr}(U)\le\sum_{j:k_j\le K}2^{k_j}\le r_{\le K}2^K$ and $\rho(U)\ge 0.415\,n - 3r_{>K}$.

*Proof.* The union of the supports with $k_j>K$ has density $\le\sum_{k_j>K}2^{-k_j}<1$; pick $x_0$ outside it. For each such $j$ there is an affine functional $h_j$ with $h_j|_{A_j}\equiv0$ and $h_j(x_0) = 1$ (any affine equation of $A_j$ violated by $x_0$). Put $U = \{x: h_j(x) = 1\ \forall j \text{ with } k_j>K\}\ni x_0$. Then $A_j\cap U=\emptyset$ for these $j$, $\operatorname{codim}U\le r_{>K}$, and the remaining terms restrict to $U$ with codimension $\le k_j$ (an affine subspace of codimension $k$ meets $U$ in a subspace of codimension $\le k$ in $U$, or in $\emptyset$, in which case the term drops). Finally apply Theorem 4.1 inside $U$ and Lemma 1.3. $\square$

Comparison with Claim 5.1: PSV/Labib pay $\le r$ dimensions to *intersect* (via pigeonhole) and $\le r$ to *avoid*; Theorem 4.2 pays $2^{k_j}$ *terms* per low-codimension support and $1$ *dimension* per high-codimension support, and needs no pigeonhole. Taking $K = 0$ when all proper supports are sparse ($\sum_{k_j\ge1}2^{-k_j}<1$) gives a common-signature subspace of codimension $\le r$ instead of $2r$; this halves PSV's loss but is still linear, and the hypothesis can fail (two complementary hyperplanes cover everything).

### 4.3 The combined black-box transfer

**Definition.** For $\delta\in(0,1]$, let $B_\delta(n)$ be the least $s$ such that some $G = \sum_{i\le s}c_ie(Q_i)$ ($Q_i$ full-space nonclassical quadratics on $\mathbb F_2^n$) agrees with $e(P)$ on a set of density $\ge\delta$. So $B_1(n) = B(n)$, $B_\delta$ is nondecreasing in $\delta$, and $B_{1/2}(n)\le B(n-1)$ (agree on a hyperplane).

**Theorem 4.3 (Proved).** For every decomposition $(\ast)$ and every $K$ with $r2^{-K}\le 1-\delta$:
- (a) [no dimension loss] $e(P)$ agrees with a full-space combination of at most $r_{\le K}2^K$ quadratic phases on a set of density $\ge\delta$, namely on the complement of $\bigcup_{k_j>K}A_j$. Hence $r_{\le K}2^K\ge B_\delta(n)$.
- (b) [dimension loss $r_{>K}$] there is $U$ of codimension $\le r_{>K}$ with $\operatorname{fr}(U)\le r_{\le K}2^K$.
In particular, with $K = \lceil\log_2(2r)\rceil$ in (a): $4r^2\ge B_{1/2}(n)$, i.e.
$$\chi(|T\rangle^{\otimes n})\ \ge\ \tfrac12\sqrt{B_{1/2}(n)}.$$
More generally, if $r\le n^{C}$ then with $K = \lceil (C+1)\log_2 n\rceil$ the exceptional set has density $\le 1/n$ and $r\,n^{C+1}\cdot 2\ge B_{1-1/n}(n)$.

*Proof.* (a) Outside $\bigcup_{k_j>K}A_j$ (density $\le r2^{-K}\le 1-\delta$) only the terms with $k_j\le K$ contribute; expand them by Theorem 4.1. (b) is Theorem 4.2. $\square$

**Corollary 4.4 (what a full-space bound would buy through this route; Proved given the hypothesis).** If $B_{1-1/n}(n)\ge n^{5+\epsilon}$ then $\chi(|T\rangle^{\otimes n})\ge n^{2+\epsilon/4}$ for large $n$ (apply Theorem 4.3 with $C = 2+\epsilon/4$: a decomposition with $r\le n^{C}$ would give $B_{1-1/n}(n)\le 2r\,n^{C+1}\le 2n^{5+\epsilon/2}$, contradiction). Likewise $B_{1/2}(n)\ge n^{4+\epsilon}$ gives $\chi\ge\tfrac12 n^{2+\epsilon/2}$. **The transfer loses a square.**

### 4.4 Why the square is inherent to black-box transfer, and what is not black-box

A *black-box* transfer uses only (i) the algebraic identity $(\ast)$ and (ii) a lower bound on the full-space rank of functions that agree with $e(P)$ on large sets/subspaces. Consider $r$ supports of codimension exactly $K = \log_2 r$ in "general position" (generic cosets of generic subspaces), with generic quadratics and coefficients. Then each point is covered by $\approx\mathrm{Poisson}(1)$ supports, no subspace of dimension $\gg\log r$ has constant signature (a signature class $X_S$ is $B_S$ minus $\approx r$ subspaces meeting $B_S$ in codimension $\approx\log r$), and the expanded full-space combination has $r\cdot 2^K = r^2$ terms with, generically, no cancellation among the $r^2$ characters $(-1)^{\langle\xi,x\rangle}e(\tilde Q_j)$. So (i)+(ii) alone cannot certify anything better than $r\gtrsim\sqrt{B}$ in this configuration: the identity $(\ast)$ with such supports is "as hard as" a full-space identity with $r^2$ terms. (**Sketch**: the claim "no cancellation" is a genericity heuristic; proving a lower bound on the full-space rank of such a $G$ is itself an instance of the full-space problem.)

What breaks the black-box barrier is that *the identity $(\ast)$ cannot hold with supports in general position*: general position produces points covered exactly once, and single coverage forces degeneracy.

**Lemma 4.5 (single coverage; Proved).** Let $X_j := A_j\setminus\bigcup_{i\ne j}A_i$ and $\eta_j := |X_j|/|A_j|$.
1. If $X_j\ne\emptyset$ then $|c_j| = 1$ and $e(P-Q_j)\equiv c_j$ on $X_j$.
2. If $\eta_j>1/2$ then $|\langle e(P|_{A_j}),e(Q_j)\rangle|\ge 2\eta_j-1$, hence $\beta(L_j)\ge(2\eta_j-1)^8$ and, by Lemma 1.3, $k_j\ge\tfrac13\big(0.415\,n - 8\log_2\tfrac1{2\eta_j-1}\big)$. In particular $\eta_j\ge 3/4\Rightarrow k_j\ge 0.138\,n - 2.7$.
3. Every point is covered ($e(P)\ne0$), so $\sum_j2^{-k_j}\ge1$ and $\min_jk_j\le\log_2r$.
4. Consequently, in any decomposition with $r\le 2^{0.138n-3}$, every support of codimension $\le\log_2 r$ (there is at least one) is covered by the *other* supports on at least a quarter of its points; if the supports of codimension $\le\log_2 r$ were in general position, some point would be covered exactly once with $\eta_j\approx 1-1/e>3/4$ and (2) would give $r\ge 2^{0.138n-3}$.

*Proof.* (1) is $(\ast)$ at a point of $X_j$. (2): $\mathbb E_{x\in A_j}e(P(x))\overline{e(Q_j(x))} = \eta_jc_j + \mathbb E[\mathbf 1_{A_j\setminus X_j}e(P-Q_j)]$, the second term having modulus $\le1-\eta_j$; then Lemma 1.2. (3), (4) are immediate. $\square$

**The bottleneck regime (Proved characterisation).** Combining 4.1–4.5: a hypothetical decomposition with $n\ll r\le n^{O(1)}$ must have (i) at least one support of codimension $\le\log_2 r = O(\log n)$, (ii) supports of codimension $O(\log n)$ carrying almost all the mass in the sense of Theorem 4.3(a), and (iii) every low-codimension support covered on $\ge 1/4$ of its points by the others — i.e. a highly *structured overlapping family* of $\mathrm{poly}(n)$ subspaces of codimension $\Theta(\log n)$ on which the quadratic phases cancel exactly. Neither the pigeonhole (needs $r\le n/2$) nor expansion (costs $2^{K} = \mathrm{poly}(n)$ per term, hence a square overall) is efficient here. Any improvement of the transfer must exploit the cancellation structure in (iii), which is a *linear* (not "arbitrary function") feature of $(\ast)$ — so, unlike PSV/Labib, an argument here is not automatically capped at $n$ by the "arbitrary function of $r$ stabilizer functions" barrier. This is where the route stops today.

---

## 5. The approximate structure theorem: a precise open lemma

Theorem 2.1 is the exact ($\rho = 0$) case of the statement the brief asked for. The natural quantitative version is:

**Conjecture B (approximate structure theorem).** There is an absolute constant $C$ such that for every linear subspace $V\le\mathbb F_2^n$
$$\dim V\ \le\ \frac n2 + C\,\rho(V),\qquad \rho(V) = \log_2\frac{1}{\Pr_{h,k\in V}[h*k\in V^\perp]}.$$
Equivalently (by Lemma 1.2), $\operatorname{rank}_3(P|_{a+V})\le s\Rightarrow\dim V\le n/2 + 24Cs$; and $\operatorname{fr}(a+V)\le s\Rightarrow\dim V\le n/2+24Cs$.

**Status: Conjecture.** Checks: (i) true with $\rho = 0$ (Theorem 2.1); (ii) sharp up to the constant: $V = \{(y,y)\}\oplus E$ with $\dim E = s$ has $\dim V = n/2+s$ and $\beta(V)\ge 2^{-3s}$ (for $h$ in the pairing part, $b_h$ vanishes on the pairing part, so $\operatorname{rk}b_h\le 2s$), i.e. $\rho(V)\le 3s$; (iii) $V = \{(y,y)\}\oplus\mathbb F_2^m$ (pairing on $n-m$ coordinates, free on $m$) has $\dim V = n/2+m/2$ and $\rho(V) = 0.415\,m$; (iv) the trivial bound $\beta(V)\le\Pr_{h,k\in V}[\langle h,k\rangle = 0] = \tfrac12(1+2^{\dim(V\cap V^\perp)-\dim V})$ only gives $\rho(V)\ge 1 - o(1)$ when $\dim V>n/2$, so a real argument is needed.

**Reduction to tensors (Proved).** By Lemma 1.1 and the multiset argument after Proposition 2.2, Conjecture B is equivalent to: for every set $S\subseteq\mathbb F_2^d\setminus\{0\}$ spanning $\mathbb F_2^d$,
$$\operatorname{AR}\Big(\sum_{\lambda\in S}\lambda^{\otimes 3}\Big)\ \ge\ c\,\Big(d - \frac{|S|}{2}\Big),\qquad \operatorname{AR}(T) := -\log_2\mathbb E_{h,k,l}(-1)^{T(h,k,l)} .$$
(Given $V$ with odd-row set $S$, $n\ge|S|+2(\dim V - \dim\langle S\rangle)$ and $\rho(V) = \operatorname{AR}(T_S)$; conversely a spanning $S$ is the row set of a generator matrix of a $d$-dimensional $V\le\mathbb F_2^{|S|}$.) Moreover, writing $D_T(h,k) := T(h,h,k)$ for the *diagonal bilinear form* of a symmetric trilinear $T$ (bilinear in char 2), one has for $T = T_S$: $D_{T_S} = \sum_{\lambda\in S}\lambda\otimes\lambda = M^{\mathsf T}M$ and $\operatorname{rk}D_{T_S} = d - \dim(V\cap V^\perp)\ge 2d - |S|$. Hence Conjecture B follows from

**Conjecture B'' (diagonal controls analytic rank).** For every symmetric trilinear form $T$ over $\mathbb F_2$: $\operatorname{AR}(T)\ge c\cdot\operatorname{rk}(D_T)$.

Checks on B'': $T = \lambda^{\otimes3}$: $\operatorname{AR} = 0.415$, $\operatorname{rk}D_T = 1$. $T = \operatorname{Sym}_{(2,1)}(\lambda^2\mu)$ (i.e. $\lambda(h)\lambda(k)\mu(l)+\lambda(h)\mu(k)\lambda(l)+\mu(h)\lambda(k)\lambda(l)$, $\lambda\ne\mu$): $D_T = \lambda\otimes\mu$, $\operatorname{rk} = 1$, $\operatorname{AR} = 1$ (direct count). Fully symmetrised products $\operatorname{Sym}(\mu\nu\xi)$ of three distinct functionals have $D_T = 0$; sums of them (e.g. $T_S$ for $S$ a 3-flat, which equals the pulled-back $3\times3$ determinant, $\operatorname{AR} = 1.54$) show the inequality cannot be reversed. A structural fact supporting B'': for each $h$, the functional $D_T(h,\cdot)$ is the diagonal of the symmetric bilinear form $T(h,\cdot,\cdot)$ and therefore lies in its row space (if $T(h,k,\cdot) = 0$ then $D_T(h,k) = T(h,k,k) = 0$); so $\operatorname{rk}T(h,\cdot,\cdot)\ge 1$ whenever $D_T(h,\cdot)\ne0$, and a short argument shows $\operatorname{rk}T(h,\cdot,\cdot)\le1$ for all $h$ forces $\operatorname{rk}D_T\le 1$. I could not push this to $\operatorname{AR}(T)\gtrsim\operatorname{rk}D_T$; the difficulty is that low analytic rank only controls $T(h,\cdot,\cdot)$ for *most* $h$, and $D_T(h,\cdot)$ ranges over a small-rank subspace for each $h$ without an a priori common subspace.

**What Conjecture B would and would not buy.** It replaces the threshold $0.138\,n$ (Lemma 1.3) by the sharp $n/2$ in every statement above: Proposition 3.2 becomes $\sum_i2^{K_i}\ge t2^{(n/2-O(t))/t}$; Lemma 4.5(2) becomes "$\eta_j>1/2$ (with $2\eta_j-1\ge 2^{-O(1)}$) forces $d_j\le n/2+O(1)$"; QPG's Theorem 4 combined with it gives $\chi(\hat L)\ge 2^{\Omega(\dim L^\perp - m/2)}$... no: only $\chi(\hat L)\ge\operatorname{fr}(L^\perp)\ge\Omega(\dim L^\perp - m/2)$, a *linear* bound. Conjecture B is an "analytic rank" statement, i.e. it is invariant under replacing the linear combination by an arbitrary function of the quadratics; by the PSV barrier it can never by itself yield anything super-linear in $n$ for $\chi$. Its role is structural: it is the precise sense in which "every support carrying a low-complexity restriction of $e(P)$ is a perturbed self-orthogonal subspace".

**The transfer lemma that would actually finish Route 2.**

**Open Lemma T (efficient transfer).** There are constants $c,C$ such that for every decomposition $(\ast)$ with $r$ terms there is an affine subspace $U\subseteq\mathbb F_2^n$ with $\rho(U)\ge c\,n$ and $\operatorname{fr}(U)\le r^{1+o(1)}$ (or even $\le C\,r\log^Cr$).

If Lemma T holds then $\chi(|T\rangle^{\otimes n})\ge B^{\ast}(n)^{1-o(1)}$ where $B^\ast(n) := \min\{\operatorname{fr}(U): \rho(U)\ge cn\}$ is the full-space rank of *nondegenerate restrictions*; a super-quadratic $B^\ast$ would then transfer losslessly. What is proved here is Lemma T with $r^{1+o(1)}$ replaced by $4r^2$ and "$\rho(U)\ge cn$" replaced by "agreement on half of $\mathbb F_2^n$" (Theorem 4.3(a)), or by $\operatorname{codim}U\le r_{>K}$ (Theorem 4.3(b)). Lemma T is *consistent* with Bravyi–Gosset ($r = 2^{n/2}$; take $U$ any $n/2$-dimensional subspace with $\rho(U)\ge cn$, then $\operatorname{fr}(U)\le|U| = 2^{n/2}$) and with all hyperplane-supported families (expansion costs a factor $2$). It is unclear even heuristically in the bottleneck regime of Section 4.4 (structured overlapping supports of codimension $\Theta(\log r)$); Lemma 4.5 is the only handle found on that regime. Any proof of Lemma T must use the linear structure of $(\ast)$ (the *cancellation* on multiply covered points), because the pigeonhole/"arbitrary function" versions cap at $r\le n/2$.

---

## 6. Supports in the known upper-bound constructions (item (c))

- **Bravyi–Gosset $2^{n/2}$**: a partition of $\mathbb F_2^n$ into the $2^{n/2}$ cosets of a pairing subspace, each term a degenerate support with $|c_j| = 1$ (Section 3). By Proposition 3.1 this is optimal among partition decompositions, so beating $2^{n/2}$ *requires overlapping supports*, i.e. cancellation.
- **QPG $2^{0.3963n}$**: the seed is $|\hat L\rangle$ for the 6-bit repetition code, i.e. $e(P)$ restricted to the even-weight code $E_6\le\mathbb F_2^6$ ($\dim 5 > 6/2$, so not a stabilizer state by Theorem 2.1), with $\chi(\hat L)\le 3$; contraction with $\langle T|^{\otimes k}$ converts $|\hat L\rangle^{\otimes\ell}$ into $|T\rangle^{\otimes 4\ell}$, giving $3^{n/4}$. So the good decompositions are built from *proper supports of dimension above $n/2$* (relative to the code length) on which $e(P)$ has small but nonzero stabilizer complexity, overlapping inside the code. Their open question (find $L$ with $\log_2\chi(\hat L)/(m-2k)<\log_23/4$) is precisely a question about $\operatorname{fr}^{\mathrm{aff}}$ of restrictions of $e(P)$ to subspaces of dimension $>m/2$, which Theorem 2.1 and Lemma 1.2 bound from below by $2$ and by $(0.415\,m-3k)/24$ respectively; Conjecture B would give $\Omega(m-2k)$.
- **Full-space rank is much larger than $\chi$ (Proved upper bound).** On two qubits $(1,\omega,\omega,i) = \tfrac\omega2(1,1,1,1) + \tfrac{1-i}2(1,i,i,-1) + \big(\tfrac{1+i}2-\tfrac\omega2\big)(1,-1,-1,1)$, three full-space quadratic phases, so $\operatorname{fr}(\mathbb F_2^n)\le 3^{n/2} = 2^{0.79n}$, while $\chi\le 2^{0.396n}$. Whether $\operatorname{fr}(\mathbb F_2^n)$ is exponentially larger than $\chi$ is open, but nothing forbids it; this is why a transfer theorem must be stated for restrictions $\operatorname{fr}(U)$ over a *class* of $U$ (as in Lemma T), not for $\operatorname{fr}(\mathbb F_2^n)$ alone.

---

## 7. Where it breaks, and verdict

**Where the route breaks.**
1. Route 2 is a *transfer* route: it can only convert a full-space bound $B$ into a bound on $\chi$. No super-linear full-space bound is known (Labib's Problem 6.1), so nothing here yields an unconditional super-linear $\chi$ bound. Everything unconditional proved here is either exact-structural (Theorem 2.1, Proposition 2.2), or exponential in *restricted models* (Propositions 3.1, 3.2), or a quantitative reformulation of what a transfer must do (Theorems 4.1–4.3, Lemma 4.5).
2. The pigeonhole loss ($2r$ dimensions) has been replaced, but by a *rank* loss: a support of codimension $k$ costs $2^k$ full-space terms, and the worst case ($r$ supports of codimension $\log_2r$) costs $r^2$. Theorem 4.3 is therefore a genuine improvement over Claim 5.1 only in the sense that it says something for $r\gg n$, at the price of a square. Corollary 4.4: a full-space (robust) bound of order $n^{4+\epsilon}$ is needed for a super-quadratic $\chi$ bound via this transfer.
3. The regime that defeats both pigeonhole and expansion is precisely characterised (Section 4.4): $\mathrm{poly}(n)$ supports of codimension $\Theta(\log n)$, every low-codimension support covered on $\ge1/4$ of its points by the others, exact cancellation on multiply covered points. Lemma 4.5 shows generic configurations are impossible; handling structured ones is Open Lemma T.
4. The "structure theorem" sub-direction (b) is resolved exactly (Theorem 2.1: degenerate $\Leftrightarrow V*V\subseteq V^\perp$; pairing subspaces are the unique extremal case; Reed–Muller subspaces are projective degenerate examples, so "perturbed pairing" is the wrong picture below dimension $n/2$) and reduced, in its approximate form, to a clean tensor statement (Conjecture B''), which I could not prove.

**Verdict: blocked as a stand-alone route; useful as infrastructure.**
- Unconditionally, Route 2 gives no super-linear bound and cannot (it needs a full-space input).
- Conditionally, the transfer available today is $\chi\ge\tfrac12\sqrt{B_{1/2}(n)}$ (Theorem 4.3); the lossless version is Open Lemma T.
- The genuinely new mathematics is Theorem 2.1 (with the QPG connection: $|\hat L\rangle$ is a stabilizer state iff $L^\perp*L^\perp\subseteq L$), Proposition 3.1 (Bravyi–Gosset is optimal among partition decompositions: $2^{n/2}$), Proposition 3.2 ($t$ coset families need $t\,2^{(0.138n-8t)/t}$ terms), and the identification of the bottleneck regime with Lemma 4.5.
- Most promising follow-ups: (a) prove Conjecture B'' (a self-contained question about symmetric trilinear forms over $\mathbb F_2$, plausibly approachable with the analytic-rank toolkit); (b) settle the $t = 2$ coset-family question of the remark after Proposition 3.2, which is simultaneously a potential upper bound ($2^{n/4}$) and a test case for Lemma T; (c) attack Lemma T in the structured-overlap regime using the cancellation identity on multiply covered points, which is the one place in this route where linearity of $(\ast)$ is essential and the PSV barrier does not apply.
