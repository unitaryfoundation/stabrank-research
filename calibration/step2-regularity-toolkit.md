# A regularity toolkit for quadratic phase functions over $\mathbb{F}_2$, with an exponential lower bound for separated decompositions of the magic phase

**Status of verification.** Every step of the skeleton has been checked in full detail and is **correct**. No step failed. Two remarks up front:

1. **One bound sharpened.** In Theorem 7(b) the skeleton's bound $\rho(Q_i - Q^*_\ell) \le (|C_\ell|-1)\cdot R$ is correct but improvable for free: edges of the cluster graph satisfy $\rho < R$, i.e. $\rho \le R-1$ (twisted rank is an integer), so the sharp version of the argument gives $(|C_\ell|-1)(R-1)$. Both are stated below.
2. **External constant verified against the source.** The constant in Theorem 8 was checked against the LaTeX source of arXiv:2107.10551 (F. Labib, *Stabilizer rank and higher-order Fourier analysis*, Quantum 6, 645 (2022)). Proposition 4.2 there ( `prop:correlation_Tn_with_quadratic` ) is stated for *any* nonclassical polynomial $Q$ of degree at most two, and its proof for $p=2$ establishes exactly
$$|\langle e(P), e(Q)\rangle|^4 \;\le\; \mathbb{E}_h\, 2^{-|h|} \;=\; \Big(\tfrac34\Big)^n,$$
with $P(x) = |x|/8$. Taking fourth roots gives the constant $(3/4)^{n/4}$ used in Theorem 8. Details in the Verification notes (Section 9).

---

## 0. Conventions and preliminaries

Throughout, $n \ge 1$, and $z, h, u, v$ range over $\mathbb{F}_2^n$. We write:

- $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ and $e(u) = e^{2\pi i u}$ for $u \in \mathbb{T}$ (well-defined since $e^{2\pi i k}=1$ for $k\in\mathbb{Z}$).
- $|a| \in \{0,1\} \subset \mathbb{Z}$ for the standard lift of $a \in \mathbb{F}_2$; for $x\in\mathbb{F}_2^n$, $|x| = \sum_a |x_a|$ (Hamming weight). We use the **lift identity**, an identity of integers:
$$|a+b| \;=\; |a| + |b| - 2\,|ab| \qquad (a,b \in \mathbb{F}_2). \tag{0.1}$$
(Check on the four cases: $(0,0)\!:0=0$; $(0,1),(1,0)\!:1=1$; $(1,1)\!:0 = 1+1-2$.)
- $\iota:\mathbb{F}_2 \to \mathbb{T}$, $\iota(a) = |a|/2 \bmod 1$, so $e(\iota(a)) = (-1)^{|a|}$. Two facts used constantly:
$$\iota(a) + \iota(b) \equiv \iota(a+b) \pmod 1, \qquad -\iota(a) \equiv \iota(a) \pmod 1. \tag{0.2}$$
For the first: by (0.1), $\iota(a)+\iota(b) = \tfrac{|a|+|b|}{2} = \tfrac{|a+b|}{2} + |ab|$, and $|ab| \in \mathbb{Z}$. For the second: $-\tfrac12 \equiv \tfrac12 \pmod 1$. Thus $\iota$ is a group homomorphism $\mathbb{F}_2 \to \tfrac12\mathbb{Z}/\mathbb{Z}$, and we may freely convert signs inside $\iota$-terms.
- Expectations $\mathbb{E}_z$ are over uniform $z \in \mathbb{F}_2^n$; $\langle f, g\rangle = \mathbb{E}_z f(z)\overline{g(z)}$, $\|f\|_2^2 = \langle f, f\rangle$, $\|f\|_\infty = \max_z |f(z)|$.
- Characters: for $\alpha \in \mathbb{F}_2^n$, $\chi_\alpha(z) = (-1)^{\alpha\cdot z}$ where $\alpha \cdot z = \sum_a \alpha_a z_a \in \mathbb{F}_2$ (weight of the lift, mod 2). Note $\chi_\alpha = e(\iota(\alpha\cdot z))$, and $\chi_\alpha$ is real-valued. Fourier coefficients: $\hat f(\alpha) = \langle f, \chi_\alpha\rangle$; Fourier inversion $f = \sum_\alpha \hat f(\alpha)\chi_\alpha$ and Parseval $\|f\|_2^2 = \sum_\alpha |\hat f(\alpha)|^2$ hold as usual. The **sparsity** of $f$ is $|\mathrm{supp}\,\hat f| = \#\{\alpha : \hat f(\alpha) \ne 0\}$, and $\|\hat f\|_1 = \sum_\alpha |\hat f(\alpha)|$.

**Canonical form (Tao–Ziegler; see Labib arXiv:2107.10551, Prop. 3.7, specialized to $p=2$, degree $\le 2$).** Every nonclassical polynomial $Q : \mathbb{F}_2^n \to \mathbb{T}$ of degree at most $2$ has a unique representation
$$Q(z) \;=\; \alpha \;+\; \iota\big(M_Q(z) + L_Q(z)\big) \;+\; \frac14 \sum_{a=1}^n d_a\,|z_a| \pmod 1, \tag{0.3}$$
where:

- $\alpha \in \mathbb{T}$ is a constant;
- $M_Q(z) = \sum_{a<b} c_{ab}\, z_a z_b$ is a homogeneous classical quadratic over $\mathbb{F}_2$ (coefficients $c_{ab} \in \mathbb{F}_2$, indexed by pairs $a<b$; no square terms, since $z_a^2 = z_a$ over $\mathbb{F}_2$ and such terms are absorbed into $L_Q$);
- $L_Q(z) = \sum_a \ell_a z_a$ is classical linear ($\ell_a \in \mathbb{F}_2$);
- $d_Q = (d_a)_a \in \mathbb{F}_2^n$ records the **depth-one** part; in $\frac14 d_a |z_a|$ we read $d_a$ through its lift $|d_a| \in \{0,1\}$.

The representation is unique: the data $(\alpha, M_Q, L_Q, d_Q)$ is determined by $Q$. These $Q$ form an abelian group under pointwise addition (values in $\mathbb{T}$); we verify the addition law on canonical data in Lemma 2. We also recall (same source): the nonclassical polynomials of degree $\le 1$ are exactly the $Q = \alpha + \iota(L(z))$ with $L$ classical linear — the depth-one monomial $\frac14|z_a|$ has degree $2$, not $1$. All values of $Q$ lie in $\frac14\mathbb{Z}/\mathbb{Z}$.

**Degenerate-case conventions.** Empty sums are $0$; the empty phase system is $R$-separated for every $R$; $\mathrm{rank}$ of the zero matrix is $0$.

---

## 1. The twisted form and twisted rank

**Definition 1 (twisted form, twisted rank).** Let $Q$ be a nonclassical polynomial of degree $\le 2$ with canonical data $(\alpha, M_Q, L_Q, d_Q)$ as in (0.3). Let $B_{M}$ denote the symmetric bilinear form of a homogeneous quadratic $M$,
$$B_M(u,v) \;:=\; M(u+v) + M(u) + M(v) + M(0) \;\in\; \mathbb{F}_2 ,$$
identified with its matrix. Define the **twisted form**
$$B(Q) \;:=\; B_{M_Q} + \mathrm{Diag}(d_Q) \;\in\; \mathbb{F}_2^{n\times n},$$
where $\mathrm{Diag}(d)$ is the diagonal matrix with entries $d_a$, and the **twisted rank**
$$\rho(Q) \;:=\; \mathrm{rank}_{\mathbb{F}_2} B(Q) \;\in\; \{0, 1, \dots, n\}.$$
We write $B(Q)(u,v) := u^{\mathsf T} B(Q)\, v \in \mathbb{F}_2$ and $\mathrm{rad}\, B(Q) := \{h \in \mathbb{F}_2^n : B(Q)h = 0\}$, so that $\dim \mathrm{rad}\,B(Q) = n - \rho(Q)$. (Since $B(Q)$ is symmetric, left and right radicals coincide.)

**Proposition 1.1 (matrix of $B_M$; structure of $B(Q)$).** For $M = \sum_{a<b} c_{ab} z_a z_b$ we have
$$B_M(u,v) \;=\; \sum_{a<b} c_{ab}\,(u_a v_b + u_b v_a),$$
i.e. $B_M = C + C^{\mathsf T}$ where $C$ is the strictly upper-triangular matrix with entries $c_{ab}$. In particular $B_M$ is symmetric with zero diagonal (alternating), and $M \mapsto B_M$ is $\mathbb{F}_2$-linear and injective on homogeneous quadratics: the off-diagonal entries of $B_M$ are exactly the coefficients $c_{ab}$. Consequently:

- the off-diagonal entries of $B(Q)$ are the $c_{ab}$ and its diagonal entries are the $d_a$; the map $Q \mapsto (M_Q, d_Q) \mapsto B(Q)$ loses no information beyond $(\alpha, L_Q)$;
- $B(Q)(h,h) = \sum_a d_a h_a$ for every $h$, because $h^{\mathsf T}(C + C^{\mathsf T})h = 2\,h^{\mathsf T} C h = 0$ in $\mathbb{F}_2$. $\tag{1.1}$

*Proof.* Expand: $M(u+v) + M(u) + M(v) = \sum_{a<b} c_{ab}\big[(u_a+v_a)(u_b+v_b) + u_au_b + v_av_b\big] = \sum_{a<b} c_{ab}(u_av_b + u_bv_a)$, and $M(0)=0$. Linearity in $M$ is clear from the formula; injectivity because the $(a,b)$ entry of $C + C^{\mathsf T}$ (for $a<b$) is $c_{ab}$. Identity (1.1): the diagonal part contributes $\sum_a d_a h_a^2 = \sum_a d_a h_a$ (as $h_a^2 = h_a$), and the alternating part contributes $0$ as displayed. $\blacksquare$

**Proposition 1.2 ($\rho = 0$ characterizes degree $\le 1$).** $\rho(Q) = 0$ if and only if $Q$ has degree $\le 1$, i.e. $Q = \alpha + \iota(L_Q)$.

*Proof.* ($\Leftarrow$) If $Q = \alpha + \iota(L_Q)$ then by uniqueness of (0.3), $M_Q = 0$ and $d_Q = 0$, so $B(Q) = 0$.

($\Rightarrow$) If $B(Q) = 0$, then all diagonal entries vanish, so $d_Q = 0$; and all off-diagonal entries vanish, which by Proposition 1.1 gives $c_{ab} = 0$ for all $a<b$, i.e. $M_Q = 0$ **as a polynomial** (this is the point flagged in the skeleton: over $\mathbb{F}_2$ a homogeneous quadratic in the multilinear monomials $z_az_b$, $a<b$, is recovered exactly by its bilinear form's off-diagonal entries — no information is lost, because square terms $z_a^2$, which *would* be invisible to the alternating part of the form, are excluded from the canonical $M_Q$ by convention). Hence $Q = \alpha + \iota(L_Q)$, of degree $\le 1$. $\blacksquare$

---

## 2. Additivity of $B$; twisted rank is a pseudometric

**Lemma 2 (addition law and additivity).** Let $Q, Q'$ be nonclassical of degree $\le 2$ with canonical data $(\alpha, M, L, d)$ and $(\alpha', M', L', d')$. Then $Q + Q'$ (pointwise sum in $\mathbb{T}$) is nonclassical of degree $\le 2$ with canonical data
$$\alpha_{Q+Q'} = \alpha + \alpha', \qquad M_{Q+Q'} = M + M', \qquad L_{Q+Q'} = L + L' + \textstyle\sum_a d_a d'_a\, z_a, \qquad d_{Q+Q'} = d \oplus d',$$
where $\oplus$ is coordinatewise addition in $\mathbb{F}_2$. Consequently:

1. **(Additivity)** $B(Q + Q') = B(Q) + B(Q')$, i.e. $B$ is a group homomorphism from the group of nonclassical polynomials of degree $\le 2$ to the additive group of symmetric matrices over $\mathbb{F}_2$; its kernel is exactly the polynomials of degree $\le 1$ (Prop. 1.2).
2. **(Negation)** $B(-Q) = B(Q)$; explicitly $M_{-Q} = M_Q$, $d_{-Q} = d_Q$ (and $L_{-Q} = L_Q + \sum_a d_a z_a$, $\alpha_{-Q} = -\alpha$).
3. **(Invariance)** $B(Q + S) = B(Q)$ for every $S$ of degree $\le 1$ (constants and $\iota\circ$linear); hence $\rho(Q+S) = \rho(Q)$.
4. **(Pseudometric)** $\mathrm{dist}(Q, Q') := \rho(Q - Q')$ is a pseudometric on the group of nonclassical polynomials of degree $\le 2$: it is symmetric, vanishes on the diagonal, and satisfies
$$\rho(Q - Q'') \;\le\; \rho(Q - Q') + \rho(Q' - Q'').$$
Moreover $\mathrm{dist}(Q,Q') = 0$ iff $Q - Q'$ has degree $\le 1$.

*Proof.* **Addition law.** Add the canonical forms pointwise. The constants add. For the $\iota$-parts, (0.2) gives
$$\iota(M + L) + \iota(M' + L') \;=\; \iota\big(M + M' + L + L'\big) \pmod 1.$$
For the depth-one parts we must handle the **carry** (the point flagged in the skeleton). Fix a coordinate $a$. In $\mathbb{T}$,
$$\frac14|d_a||z_a| + \frac14|d'_a||z_a| \;=\; \frac14\big(|d_a| + |d'_a|\big)|z_a|.$$
By the lift identity (0.1) rearranged, $|d_a| + |d'_a| = |d_a \oplus d'_a| + 2|d_a d'_a|$ as integers, so
$$\frac14\big(|d_a| + |d'_a|\big)|z_a| \;=\; \frac14 |d_a \oplus d'_a|\,|z_a| \;+\; \frac12 |d_a d'_a|\,|z_a| \;=\; \frac14 |d_a \oplus d'_a|\,|z_a| \;+\; \iota\big(d_a d'_a\, z_a\big) \pmod 1 .$$
The term $\iota(d_ad'_a z_a)$ is $\iota$ of a classical **linear** polynomial and migrates into the $\iota$-bracket by (0.2). Summing over $a$ and collecting,
$$Q + Q' \;=\; (\alpha + \alpha') + \iota\Big(M + M' + L + L' + \sum_a d_ad'_a z_a\Big) + \frac14\sum_a |d_a\oplus d'_a|\,|z_a| \pmod 1,$$
which is a representation in the shape (0.3); by uniqueness of the canonical form it *is* the canonical data of $Q+Q'$, proving the addition law. (In particular the sum again has degree $\le 2$, confirming the group structure.)

**(1)** By the addition law, Prop. 1.1 (linearity of $M \mapsto B_M$), and $\mathbb{F}_2$-additivity of $d \mapsto \mathrm{Diag}(d)$ (note $\mathrm{Diag}(d\oplus d') = \mathrm{Diag}(d) + \mathrm{Diag}(d')$ over $\mathbb{F}_2$):
$$B(Q+Q') = B_{M+M'} + \mathrm{Diag}(d\oplus d') = B_M + B_{M'} + \mathrm{Diag}(d) + \mathrm{Diag}(d') = B(Q) + B(Q').$$
The kernel statement is Prop. 1.2 (note $B(\text{const}) = 0$).

**(2)** From (1): $B(-Q) = -B(Q) = B(Q)$ in characteristic $2$. (For the explicit data: apply the addition law to $Q + (-Q) = 0$, or directly compute $-\frac14|z_a| \equiv \frac14|z_a| + \iota(z_a) \pmod 1$, whence the stated $L_{-Q}$.)

**(3)** $S$ of degree $\le 1$ has $B(S) = 0$; apply (1).

**(4)** $\mathrm{dist}(Q,Q) = \rho(0) = 0$. Symmetry: $B(Q'-Q) = B(-(Q-Q')) = B(Q-Q')$ by (2), so the ranks agree. Triangle inequality: $B(Q - Q'') = B(Q-Q') + B(Q'-Q'')$ by (1), and over any field $\mathrm{rank}(A + A') \le \mathrm{rank}(A) + \mathrm{rank}(A')$ (the column space of $A+A'$ lies in the sum of the column spaces). The last claim is Prop. 1.2 applied to $Q - Q'$. $\blacksquare$

---

## 3. The Gauss bound

**Lemma 3.0 (derivative identity).** For every nonclassical $Q$ of degree $\le 2$ and all $z, h \in \mathbb{F}_2^n$,
$$Q(z+h) - Q(z) - Q(h) + Q(0) \;=\; \iota\big(B(Q)(z,h)\big) \pmod 1. \tag{3.1}$$

*Proof.* Work term by term in the canonical form (0.3), using at each stage that $-\iota(x) \equiv \iota(x)$ and that $\iota$ is additive (0.2), so the alternating combination of $\iota$-terms may be computed as $\iota$ of the $\mathbb{F}_2$-sum.

*Constant:* $\alpha - \alpha - \alpha + \alpha = 0$.

*$\iota$-part:* the combination equals
$$\iota\Big(\big[M(z+h) + M(z) + M(h) + M(0)\big] + \big[L(z+h) + L(z) + L(h) + L(0)\big]\Big) = \iota\big(B_M(z,h) + 0\big),$$
since $L$ is linear: $L(z+h) + L(z) + L(h) + L(0) = 0$ in $\mathbb{F}_2$.

*Depth-one part:* for each $a$, by the lift identity (0.1),
$$\frac14 d_a\Big(|z_a + h_a| - |z_a| - |h_a| + 0\Big) \;=\; \frac14 d_a\big(-2|z_ah_a|\big) \;=\; -\frac12 d_a |z_a h_a| \;\equiv\; \iota\big(d_a z_a h_a\big) \pmod 1 .$$
Summing over $a$ with (0.2): $\sum_a \iota(d_a z_a h_a) = \iota\big(\sum_a d_a z_a h_a\big) = \iota\big(\mathrm{Diag}(d)(z,h)\big)$.

Adding the pieces: the left side of (3.1) equals $\iota\big(B_{M}(z,h) + \mathrm{Diag}(d)(z,h)\big) = \iota\big(B(Q)(z,h)\big)$. $\blacksquare$

**Lemma 3 (Gauss bound).** For every nonclassical $Q$ of degree $\le 2$,
$$\big|\mathbb{E}_z\, e(Q(z))\big| \;\le\; 2^{-\rho(Q)/2}.$$
Consequently, for any two such $Q, Q'$,
$$\big|\langle e(Q), e(Q')\rangle\big| \;=\; \big|\mathbb{E}_z\, e\big((Q-Q')(z)\big)\big| \;\le\; 2^{-\rho(Q - Q')/2}.$$

*Proof.* Write $B = B(Q)$, $\rho = \rho(Q)$. Then
$$\big|\mathbb{E}_z e(Q(z))\big|^2 = \mathbb{E}_{z,w}\, e\big(Q(z) - Q(w)\big) \overset{z = w+h}{=} \mathbb{E}_{w,h}\, e\big(Q(w+h) - Q(w)\big).$$
By (3.1), $Q(w+h) - Q(w) = \big(Q(h) - Q(0)\big) + \iota\big(B(w,h)\big)$, so
$$\big|\mathbb{E}_z e(Q)\big|^2 = \mathbb{E}_h\, e\big(Q(h)-Q(0)\big)\; \mathbb{E}_w\, (-1)^{B(w,h)} .$$
For fixed $h$, the inner expectation is $\mathbb{E}_w(-1)^{w^{\mathsf T} (Bh)} = \mathbf{1}[Bh = 0] = \mathbf{1}[h \in \mathrm{rad}\,B]$. Hence
$$\big|\mathbb{E}_z e(Q)\big|^2 \;\le\; \mathbb{E}_h\, \mathbf{1}[h \in \mathrm{rad}\,B] \;=\; \frac{|\mathrm{rad}\,B|}{2^n} \;=\; 2^{-\rho}.$$
Take square roots. The consequence follows because $Q - Q'$ is again nonclassical of degree $\le 2$ (group structure, Lemma 2) and $\overline{e(Q')} = e(-Q')$. $\blacksquare$

*Remark (tightness).* For $Q = \iota(z_1z_2)$: $\mathbb{E}(-1)^{z_1z_2} = \tfrac12 = 2^{-2/2}$ with $\rho = 2$. For $Q = \tfrac14|z_1|$: $\mathbb{E}\, i^{|z_1|} = \tfrac{1+i}{2}$, of modulus $2^{-1/2}$, with $\rho = 1$. Both are tight.

---

## 4. Exact Fourier sparsity of a quadratic phase

**Lemma 4.** Let $Q$ be nonclassical of degree $\le 2$, $f = e(Q)$, $\rho = \rho(Q)$, $V = \mathrm{rad}\,B(Q)$ (so $\dim V = n - \rho$, and $V^{\perp} = \{\xi : \xi\cdot h = 0\ \forall h \in V\}$ has $|V^\perp| = 2^{\rho}$). Then there exists $\beta \in \mathbb{F}_2^n$ (unique modulo $V^\perp$) such that:

1. $\mathrm{supp}\,\hat f \;=\; \beta + V^{\perp}$ — a **single full coset** of $V^\perp$;
2. $|\hat f(\alpha)| = 2^{-\rho/2}$ for **every** $\alpha \in \beta + V^\perp$ (all nonzero coefficients have the same modulus);
3. hence $\mathrm{sparsity}(f) = 2^{\rho}$ **exactly**, and $\|\hat f\|_1 = 2^{\rho}\cdot 2^{-\rho/2} = 2^{\rho/2}$.

*Proof.* **(Upper bound: support confined to one coset.)** For $h \in V$, identity (3.1) gives, for all $z$,
$$Q(z + h) = Q(z) + c_h, \qquad c_h := Q(h) - Q(0) \in \tfrac14\mathbb{Z}/\mathbb{Z}. \tag{4.1}$$
Set $\gamma(h) := e(c_h)$, a priori valued in $\mu_4 = \{\pm1, \pm i\}$. We claim $\gamma : V \to \{\pm 1\}$ is a group homomorphism.

*Additivity on $V$:* for $h, h' \in V$, apply (3.1) with $z = h'$:
$$c_{h + h'} - c_{h'} - c_h = Q(h'+h) - Q(h') - Q(h) + Q(0) = \iota\big(B(Q)(h', h)\big) = 0,$$
since $h \in V = \mathrm{rad}\,B(Q)$ kills $B(Q)(\cdot\,, h)$ identically. So $c_{h+h'} = c_h + c_{h'}$ and $\gamma(h+h') = \gamma(h)\gamma(h')$ on $V$.

*$\{\pm1\}$-valuedness (the $\mu_4$ vs. $\mu_2$ point):* the worry is that $c_h$ lives in $\tfrac14\mathbb{Z}/\mathbb{Z}$, so $\gamma(h)$ could a priori be $\pm i$. But $V$ is an elementary abelian $2$-group: $h + h = 0$, so by the homomorphism property just proved (taking $h' = h$, which is legitimate — additivity required only $h \in V$, and here both arguments are in $V$),
$$\gamma(h)^2 = \gamma(h + h) = \gamma(0) = e(Q(0) - Q(0)) = 1.$$
Unwinding, the additivity step with $h' = h$ used exactly the vanishing $B(Q)(h,h) = 0$; note that by (1.1), $B(Q)(h,h) = \sum_a d_a h_a$, which need **not** vanish for general $h$, but *does* vanish for $h \in V$ because $B(Q)(h, \cdot) \equiv 0$ in particular at $h$ itself. Hence $\gamma(h) \in \{\pm 1\}$, i.e. $c_h \in \{0, \tfrac12\}$ for $h \in V$.

*Consequence for the spectrum:* $\gamma$ is thus a homomorphism $V \to \{\pm1\}$, so $\gamma(h) = (-1)^{\lambda(h)}$ for an $\mathbb{F}_2$-linear functional $\lambda : V \to \mathbb{F}_2$; extend $\lambda$ to $\mathbb{F}_2^n$ and write $\lambda(h) = \beta\cdot h$ for some $\beta \in \mathbb{F}_2^n$, i.e. $\gamma = \chi_\beta|_V$. By (4.1), $f(z + h) = \gamma(h) f(z)$ for $h\in V$, hence for every $\alpha$:
$$\hat f(\alpha) = \mathbb{E}_z f(z)(-1)^{\alpha\cdot z} = \mathbb{E}_z f(z + h)(-1)^{\alpha\cdot(z+h)} = \gamma(h)(-1)^{\alpha\cdot h}\, \hat f(\alpha).$$
If $\hat f(\alpha) \ne 0$, then $(-1)^{(\alpha + \beta)\cdot h} = 1$ for all $h \in V$, i.e. $\alpha \in \beta + V^{\perp}$. So $\mathrm{supp}\,\hat f \subseteq \beta + V^\perp$, a set of size $2^{\rho}$.

**(Lower bound: coefficients uniformly small.)** Every character is a degree-$\le1$ phase: $\chi_\alpha = e(\iota(\alpha\cdot z))$, and $\chi_\alpha$ is real, so
$$\hat f(\alpha) = \langle e(Q), \chi_\alpha \rangle = \mathbb{E}_z\, e\big(Q(z) - \iota(\alpha\cdot z)\big).$$
By Lemma 2(3), $B\big(Q - \iota(\alpha\cdot z)\big) = B(Q)$, so Lemma 3 gives $|\hat f(\alpha)| \le 2^{-\rho/2}$ for **every** $\alpha$. Parseval and $|f| \equiv 1$ give
$$1 = \|f\|_2^2 = \sum_{\alpha\in \mathrm{supp}\hat f} |\hat f(\alpha)|^2 \;\le\; |\mathrm{supp}\,\hat f|\cdot 2^{-\rho},$$
so $|\mathrm{supp}\,\hat f| \ge 2^{\rho}$.

**(Combination.)** $\mathrm{supp}\,\hat f$ sits inside the coset $\beta + V^\perp$ of size $2^\rho$ and has size $\ge 2^\rho$: hence it equals the full coset, sparsity is exactly $2^\rho$, and equality throughout Parseval forces $|\hat f(\alpha)|^2 = 2^{-\rho}$ for every $\alpha$ in the support (if any coefficient were strictly smaller than $2^{-\rho/2}$, the sum of the $2^{\rho}$ terms, each $\le 2^{-\rho}$, would be $< 1$). Finally $\|\hat f\|_1 = 2^{\rho}\cdot 2^{-\rho/2} = 2^{\rho/2}$. The coset (hence $\beta$ mod $V^\perp$) is determined by $\mathrm{supp}\,\hat f$. $\blacksquare$

**Degenerate case $\rho = 0$.** Then $Q = \alpha + \iota(L)$, $f = e(\alpha)\chi_{\ell}$ for the coefficient vector $\ell$ of $L$: sparsity $1 = 2^0$, single coefficient of modulus $1 = 2^{-0/2}$, $V^\perp = \{0\}$, coset $= \{\ell\}$. Consistent.

**Sanity examples.**
- $Q = \iota(z_1 z_2)$ (on $\mathbb{F}_2^2$): $B(Q) = \begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$, $\rho = 2$. Indeed $(-1)^{z_1z_2} = \tfrac12\big(1 + (-1)^{z_1} + (-1)^{z_2} - (-1)^{z_1 + z_2}\big)$: sparsity $4 = 2^2$, all moduli $\tfrac12 = 2^{-1}$, support $= \mathbb{F}_2^2 = 0 + V^\perp$. ✓
- $Q = \tfrac14|z_1|$ (on $\mathbb{F}_2^1$): $B(Q) = (1)$, $\rho = 1$. Indeed $i^{|z_1|} = \tfrac{1+i}{2} + \tfrac{1-i}{2}(-1)^{z_1}$ (check $z_1 = 0$: sum $=1$; $z_1=1$: difference $= i$): sparsity $2 = 2^1$, moduli $\tfrac{\sqrt2}{2} = 2^{-1/2}$. ✓ This example shows the coefficients need not be real — only their moduli are pinned.

*Remark.* For classical $Q$ (i.e. $d_Q = 0$), $B(Q)$ is alternating and $\rho(Q)$ is even; odd twisted ranks occur exactly through the depth-one part.

---

## 5. Separated systems

**Definition 5 ($R$-separated system).** Let $R \ge 1$ be an integer. A finite system $Q_1, \dots, Q_N$ of nonclassical polynomials of degree $\le 2$ is **$R$-separated** if
$$\rho(Q_i - Q_j) \;\ge\; R \qquad \text{for all } i \ne j.$$

*Remarks.* (i) The relevant hypothesis is exactly this rank condition; it **implies** (via Prop. 1.2, since $R \ge 1$) that the $Q_i$ are pairwise distinct even modulo the addition of constants *and* degree-$\le1$ polynomials — a strictly stronger conclusion than pairwise distinctness modulo constants. So no separate distinctness assumption is needed. (ii) Any subsystem of an $R$-separated system is $R$-separated. (iii) A single phase ($N = 1$) is vacuously $R$-separated for every $R$. (iv) For $R = 0$ the condition is vacuous for all systems; all statements below are made for $R \ge 1$ (where $R = 0$ appears via limiting constants they remain true but vacuous).

**Theorem 6 (regular systems behave like characters).** Let $\{Q_i\}_{i=1}^N$ be $R$-separated ($R \ge 1$), let $c \in \mathbb{C}^N$, and set
$$f \;=\; \sum_{i=1}^N c_i\, e(Q_i), \qquad \varepsilon := (N-1)\,2^{-R/2}.$$

**(a) Approximate Parseval.** Unconditionally,
$$\Big|\, \|f\|_2^2 - \|c\|_2^2 \,\Big| \;\le\; \varepsilon\, \|c\|_2^2 .$$
If moreover $\varepsilon \le \tfrac12$, then $\tfrac12\|c\|_2^2 \le \|f\|_2^2 \le \tfrac32 \|c\|_2^2$.

**(b) Rigidity / linear independence.** If $\varepsilon < 1$ (in particular if $\varepsilon \le \tfrac12$), then $f \equiv 0 \Rightarrow c = 0$. Equivalently, $\{e(Q_1), \dots, e(Q_N)\}$ is linearly independent over $\mathbb{C}$.

**(c) Uniqueness of separated decompositions.** Call $Q \approx Q'$ iff $Q - Q'$ is a constant (then $e(Q') = e(\theta)e(Q)$ for the constant $\theta = Q'-Q$, so the terms $c\,e(Q)$ and $c\,e(-\theta)e(Q')$ are the *same function*; "term" below means the function $c_i e(Q_i)$, taken up to this constant-absorption). Suppose
$$f \;=\; \sum_{i=1}^{N} c_i\, e(Q_i) \;=\; \sum_{j=1}^{N'} c'_j\, e(Q'_j)$$
with all $c_i, c'_j \ne 0$, phases within each list pairwise $\not\approx$, and suppose the **union system is $R$-separated after identification mod constants**: writing $S_1, \dots, S_{N_{\mathrm{tot}}}$ for representatives of the distinct $\approx$-classes of $\{Q_i\} \cup \{Q'_j\}$, assume $\rho(S_k - S_{k'}) \ge R$ for $k \ne k'$ and $(N_{\mathrm{tot}} - 1)2^{-R/2} \le \tfrac12$. Then $N = N'$ and there is a bijection $\pi : [N] \to [N]$ with
$$Q'_{\pi(i)} \approx Q_i \quad\text{and}\quad c_i\, e(Q_i) = c'_{\pi(i)}\, e(Q'_{\pi(i)}) \ \text{ as functions, for every } i.$$
That is: the two decompositions coincide term by term, up to the constant-absorption convention.

**(d) Uncertainty.** If $\varepsilon \le \tfrac12$ and $c \ne 0$, then
$$\Pr_z\big[f(z) \ne 0\big] \;\ge\; \frac{\|f\|_2^2}{\|f\|_\infty^2} \;\ge\; \frac{\|c\|_2^2}{2\,\|c\|_1^2} \;\ge\; \frac{1}{2N}.$$

*Proof.* **(a)** Expand:
$$\|f\|_2^2 = \sum_{i,j} c_i \overline{c_j}\, \langle e(Q_i), e(Q_j)\rangle = \|c\|_2^2 + \sum_{i \ne j} c_i\overline{c_j}\,\langle e(Q_i), e(Q_j)\rangle .$$
By Lemma 3 and $R$-separation, each off-diagonal inner product has modulus $\le 2^{-\rho(Q_i - Q_j)/2} \le 2^{-R/2}$. Hence
$$\Big|\|f\|_2^2 - \|c\|_2^2\Big| \le 2^{-R/2} \sum_{i\ne j} |c_i||c_j| = 2^{-R/2}\big(\|c\|_1^2 - \|c\|_2^2\big) \le 2^{-R/2}(N-1)\|c\|_2^2,$$
where the last step uses Cauchy–Schwarz, $\|c\|_1^2 \le N \|c\|_2^2$, so $\|c\|_1^2 - \|c\|_2^2 \le (N-1)\|c\|_2^2$. The sandwich for $\varepsilon \le \tfrac12$ is immediate. (For $N = 1$: $\varepsilon = 0$ and $\|f\|_2 = |c_1|$ exactly.)

**(b)** If $f \equiv 0$ then by (a), $\|c\|_2^2 \le \|f\|_2^2 + \varepsilon\|c\|_2^2 = \varepsilon\|c\|_2^2$, so $(1 - \varepsilon)\|c\|_2^2 \le 0$; since $\varepsilon < 1$, $c = 0$. Linear independence is the same statement applied to an arbitrary vanishing combination (any subsystem is $R$-separated, and its $\varepsilon$ is no larger).

**(c)** Every $Q_i$ lies in the $\approx$-class of exactly one representative $S_{k(i)}$, with $Q_i = S_{k(i)} + \theta_i$ for a constant $\theta_i$, so $c_i e(Q_i) = \big(c_i e(\theta_i)\big) e(S_{k(i)})$; similarly $c'_j e(Q'_j) = \big(c'_j e(\theta'_j)\big) e(S_{k'(j)})$. Since phases within each list are pairwise $\not\approx$, the maps $i \mapsto k(i)$ and $j \mapsto k'(j)$ are injective. Subtracting the two decompositions:
$$0 \;=\; f - f \;=\; \sum_{k=1}^{N_{\mathrm{tot}}} b_k\, e(S_k), \qquad b_k := \underbrace{c_{i}\,e(\theta_{i})\,\mathbf 1[\exists i: k(i)=k]}_{\text{at most one }i} \;-\; \underbrace{c'_{j}\,e(\theta'_{j})\,\mathbf 1[\exists j: k'(j)=k]}_{\text{at most one }j}.$$
The system $\{S_k\}$ is $R$-separated with $(N_{\mathrm{tot}}-1)2^{-R/2} \le \tfrac12$ by hypothesis, so (b) gives $b_k = 0$ for all $k$. If class $k$ contained an $i$ but no $j$, then $c_i e(\theta_i) = 0$, contradicting $c_i \ne 0$; symmetrically for a $j$ with no $i$. Hence the classes hit by the two lists coincide, defining a bijection $\pi$ ($i \mapsto$ the unique $j$ with $k'(j) = k(i)$), $N = N'$, and $b_{k(i)} = 0$ reads $c_i e(\theta_i) = c'_{\pi(i)} e(\theta'_{\pi(i)})$, i.e. $c_i e(Q_i) = c'_{\pi(i)} e(Q'_{\pi(i)})$ as functions. 

*Caveat (recorded honestly).* The hypothesis quantifies over the **union** system, and — because $\rho = 0$ for nonconstant degree-$\le1$ differences — it *excludes* the situation where some $Q_i$ and $Q'_j$ differ by a nonconstant polynomial of degree $\le 1$ (i.e. $e(Q'_j) = e(Q_i)\cdot\text{const}\cdot\chi$). Uniqueness at that coarser granularity ("same quadratic object twisted by different characters") is genuinely a different question; it is exactly the cluster phenomenon addressed by Theorem 7.

**(d)** Three elementary facts, each verified:
1. $\|f\|_\infty \le \|c\|_1$: pointwise, $|f(z)| \le \sum_i |c_i||e(Q_i(z))| = \|c\|_1$ since $|e(\cdot)| = 1$.
2. $\Pr[f \ne 0] \ge \|f\|_2^2 / \|f\|_\infty^2$: indeed $\|f\|_2^2 = \mathbb{E}\,|f|^2\,\mathbf 1[f \ne 0] \le \|f\|_\infty^2\, \Pr[f\ne0]$, using $|f(z)| \le \|f\|_\infty$ pointwise; and $\|f\|_\infty > 0$ because $c \ne 0$ implies $f \not\equiv 0$ by (b).
3. Chain: $\dfrac{\|f\|_2^2}{\|f\|_\infty^2} \ge \dfrac{\tfrac12\|c\|_2^2}{\|c\|_1^2}$ by (a) ($\varepsilon \le \tfrac12$) and step 1; and $\|c\|_1^2 \le N\|c\|_2^2$ (Cauchy–Schwarz) gives the final $\ge \tfrac1{2N}$. $\blacksquare$

---

## 6. Cluster structure of arbitrary exact decompositions

**Theorem 7.** Let $f = \sum_{i=1}^N c_i\, e(Q_i)$ be **any** exact finite decomposition into quadratic phases (nonclassical, degree $\le 2$), with the $Q_i$ pairwise distinct modulo constants (merge terms otherwise), and let $R \ge 1$ be an integer. Define the **cluster graph** $G$ on vertex set $[N]$:
$$i \sim j \quad :\Longleftrightarrow\quad \rho(Q_i - Q_j) < R \quad\big(\text{equivalently } \rho(Q_i - Q_j) \le R-1\big),\qquad i\neq j.$$
Let $C_1, \dots, C_L$ be the connected components of $G$ and fix representatives $i^*_\ell \in C_\ell$, $Q^*_\ell := Q_{i^*_\ell}$. Then:

**(a)** For $i \in C_\ell$, $j \in C_{\ell'}$ with $\ell \ne \ell'$: $\rho(Q_i - Q_j) \ge R$. In particular the representative system $\{Q^*_\ell\}_{\ell \le L}$ is $R$-separated.

**(b)** For $i \in C_\ell$:
$$\rho\big(Q_i - Q^*_\ell\big) \;\le\; (|C_\ell| - 1)(R-1) \;\le\; (|C_\ell| - 1)\,R .$$

**(c)** With $g_\ell := \sum_{i \in C_\ell} c_i\, e(Q_i - Q^*_\ell)$ we have the exact identity
$$f \;=\; \sum_{\ell=1}^{L} e(Q^*_\ell)\; g_\ell ,$$
and each $g_\ell$ is an **ordinary Fourier-sparse** function:
$$\mathrm{sparsity}(g_\ell) \;\le\; \sum_{i \in C_\ell} 2^{\rho(Q_i - Q^*_\ell)} \;\le\; |C_\ell|\; 2^{(|C_\ell|-1)(R-1)}, \qquad \|\hat g_\ell\|_1 \;\le\; \sum_{i\in C_\ell} |c_i|\, 2^{\rho(Q_i - Q^*_\ell)/2} .$$

**(d)** Cross-cluster quasi-orthogonality: for $\ell \ne \ell'$,
$$\big|\big\langle e(Q^*_\ell)\, g_\ell,\; e(Q^*_{\ell'})\, g_{\ell'}\big\rangle\big| \;\le\; \|\hat g_\ell\|_1\, \|\hat g_{\ell'}\|_1\; 2^{-R/2} .$$

*Proof.* **(a)** Vertices in distinct connected components are non-adjacent — this is by definition of connected component: an edge $i \sim j$ would put $i, j$ in the same component. Non-adjacency of $i\neq j$ means precisely $\rho(Q_i - Q_j) \ge R$. The representatives $i^*_\ell$ ($\ell$ distinct) lie in distinct components, so pairwise $\rho(Q^*_\ell - Q^*_{\ell'}) \ge R$: the system $\{Q^*_\ell\}$ is $R$-separated. (This is the point the skeleton asked to verify; it is covered because "different components" is *defined* through the absence of connecting edges, and adjacency of the representatives themselves would be such an edge.)

**(b)** $C_\ell$ induces a connected subgraph on $|C_\ell|$ vertices, so there is a path $i = i_0 \sim i_1 \sim \dots \sim i_m = i^*_\ell$ inside $C_\ell$ with $m \le |C_\ell| - 1$ edges (a shortest path visits no vertex twice). Each edge satisfies $\rho(Q_{i_t} - Q_{i_{t+1}}) \le R - 1$ (integer $< R$). By the triangle inequality for $\rho$ (Lemma 2(4)), telescoping $Q_i - Q^*_\ell = \sum_{t=0}^{m-1} (Q_{i_t} - Q_{i_{t+1}})$:
$$\rho(Q_i - Q^*_\ell) \le \sum_{t=0}^{m-1} \rho(Q_{i_t} - Q_{i_{t+1}}) \le m\,(R-1) \le (|C_\ell|-1)(R-1).$$
(For $i = i^*_\ell$: $m = 0$, $\rho = 0$, consistent. The skeleton's bound with $R$ in place of $R-1$ follows a fortiori.)

**(c)** The identity is pointwise and exact: $e(Q^*_\ell)\,e(Q_i - Q^*_\ell) = e(Q_i)$ since $e$ is a character of $\mathbb{T}$, and the components partition $[N]$. Each $Q_i - Q^*_\ell$ is again nonclassical of degree $\le 2$ (group structure), so Lemma 4 applies to each term: $e(Q_i - Q^*_\ell)$ has sparsity exactly $2^{\rho(Q_i - Q^*_\ell)}$ and $\|\widehat{e(Q_i - Q^*_\ell)}\|_1 = 2^{\rho(Q_i - Q^*_\ell)/2}$. Sparsity and $\|\hat\cdot\|_1$ are subadditive under linear combinations ($\mathrm{supp}\,\hat g_\ell \subseteq \bigcup_i \mathrm{supp}$, and the triangle inequality with scalars $|c_i|$), giving
$$\mathrm{sparsity}(g_\ell) \le \sum_{i\in C_\ell} 2^{\rho(Q_i - Q^*_\ell)}, \qquad \|\hat g_\ell\|_1 \le \sum_{i \in C_\ell} |c_i|\,2^{\rho(Q_i - Q^*_\ell)/2},$$
and inserting (b) bounds the first by $|C_\ell|\,2^{(|C_\ell|-1)(R-1)}$. (Components are nonempty by construction, so no empty-cluster case arises; a singleton cluster gives $g_\ell = c_{i}\,$const with sparsity $1$.)

**(d)** Expand both sparse factors into characters, $g_\ell = \sum_\alpha \hat g_\ell(\alpha)\chi_\alpha$:
$$\big\langle e(Q^*_\ell) g_\ell, e(Q^*_{\ell'}) g_{\ell'}\big\rangle = \sum_{\alpha, \alpha'} \hat g_\ell(\alpha)\,\overline{\hat g_{\ell'}(\alpha')}\; \big\langle e(Q^*_\ell)\chi_\alpha,\; e(Q^*_{\ell'})\chi_{\alpha'}\big\rangle .$$
Each inner product is $\mathbb{E}_z\, e\big(Q^*_\ell - Q^*_{\ell'} + \iota((\alpha + \alpha')\cdot z)\big)$ (using $\chi_\alpha\chi_{\alpha'} = \chi_{\alpha+\alpha'} = e(\iota((\alpha+\alpha')\cdot z))$, real-valued). The added phase $\iota((\alpha+\alpha')\cdot z)$ has degree $\le 1$, so by Lemma 2(3) it does not change $B$, and by Lemma 3,
$$\big|\big\langle e(Q^*_\ell)\chi_\alpha, e(Q^*_{\ell'})\chi_{\alpha'}\big\rangle\big| \;\le\; 2^{-\rho(Q^*_\ell - Q^*_{\ell'})/2} \;\le\; 2^{-R/2},$$
where $\rho(Q^*_\ell - Q^*_{\ell'}) \ge R$ is guaranteed by (a) (representatives of distinct components are non-adjacent). Summing with the triangle inequality gives the claim. $\blacksquare$

**Interpretation.** Every exact quadratic-phase decomposition, no matter how degenerate, is a sum of $L \le N$ pairwise quasi-orthogonal "**twisted linear objects**": each object is a single quadratic phase $e(Q^*_\ell)$ times an ordinary Fourier-sparse function $g_\ell$. All the "quadratic entanglement" between terms is confined to the interiors of clusters, where it is converted (at exponential cost in the cluster diameter) into ordinary linear-Fourier sparsity.

---

## 7. Exponential lower bound for separated decompositions of the magic phase

**The magic phase.** Let
$$P_T : \mathbb{F}_2^n \to \mathbb{T}, \qquad P_T(x) = \frac{|x|}{8} \bmod 1 ,$$
the phase of the $n$-qubit magic state $|T\rangle^{\otimes n} = 2^{-n/2}\sum_x e(P_T(x))\,|x\rangle$. $P_T$ is a nonclassical polynomial of degree exactly $3$ (depth $2$); in particular it is *not* itself in the class of quadratic phases considered above.

**Fact 8.0 (Labib, arXiv:2107.10551, Proposition 4.2, case $p = 2$; verified from the source — see Section 9).** For **every** nonclassical polynomial $Q : \mathbb{F}_2^n \to \mathbb{T}$ of degree at most two,
$$\big|\langle e(P_T),\, e(Q)\rangle\big|^4 \;\le\; \mathbb{E}_{h \in \mathbb{F}_2^n}\, 2^{-|h|} \;=\; \Big(\frac{3}{4}\Big)^{n}, \qquad\text{hence}\qquad \big|\langle e(P_T), e(Q)\rangle\big| \;\le\; \Big(\frac{3}{4}\Big)^{n/4}.$$
(The middle equality: $\mathbb{E}_h 2^{-|h|} = \prod_{a=1}^n \mathbb{E}_{h_a} 2^{-|h_a|} = \big(\tfrac{1 + 1/2}{2}\big)^n = (3/4)^n$.)

**Theorem 8 (dichotomy: separated decompositions of the magic phase are exponentially long).** Suppose
$$e(P_T) \;=\; \sum_{i=1}^N c_i\, e(Q_i) \qquad \text{exactly on } \mathbb{F}_2^n,$$
where $\{Q_i\}_{i \le N}$ is an $R$-separated system of nonclassical polynomials of degree $\le 2$ ($R \ge 1$ an integer). Then
$$N \;\ge\; \min\left(\; 2^{\frac R2 - 1} + 1,\;\; \frac12\Big(\frac43\Big)^{n/2} \right).$$
More precisely, exactly one of the following holds:

- **(Long because barely separated.)** $(N-1)2^{-R/2} > \tfrac12$, in which case $N > 2^{\frac R2 -1} + 1$; or
- **(Long because of the magic phase.)** $(N-1)2^{-R/2} \le \tfrac12$, in which case
$$N \;\ge\; \frac12\Big(\frac43\Big)^{n/2} \;=\; \frac12\,\big(1.1547\ldots\big)^{n}.$$

*Proof.* If $(N-1)2^{-R/2} > \tfrac12$ then $N - 1 > 2^{R/2 - 1}$, i.e. $N > 2^{R/2-1} + 1$, and the first branch (hence also the min-bound) holds. So assume $\varepsilon := (N-1)2^{-R/2} \le \tfrac12$; Theorem 6 applies.

Let $f := e(P_T)$; since $|f| \equiv 1$, $\|f\|_2 = 1$. Pair the decomposition against $f$ itself:
$$1 = \langle f, f\rangle = \sum_{i=1}^N c_i\, \big\langle e(Q_i),\, e(P_T)\big\rangle, \qquad\text{so}\qquad 1 \le \sum_{i=1}^N |c_i|\, \big|\langle e(P_T), e(Q_i)\rangle\big| \le \|c\|_1\, \Big(\frac34\Big)^{n/4}$$
by Fact 8.0, which applies to **every** $Q_i$ (arbitrary nonclassical of degree $\le 2$ — the full quantifier of Prop. 4.2 is exactly what is needed here). By Cauchy–Schwarz, $\|c\|_1 \le \sqrt N\, \|c\|_2$, and by Theorem 6(a) (with $\varepsilon \le \tfrac12$), $\|c\|_2^2 \le 2\|f\|_2^2 = 2$. Hence
$$1 \;\le\; \sqrt{N}\cdot\sqrt2\cdot \Big(\frac34\Big)^{n/4} = \sqrt{2N}\,\Big(\frac34\Big)^{n/4} \qquad\Longrightarrow\qquad N \;\ge\; \frac12\Big(\frac43\Big)^{n/2}. \qquad\blacksquare$$

**Degenerate checks.** $N = 1$: then $\varepsilon = 0 \le \tfrac12$ and the second branch forces $1 \ge \tfrac12(4/3)^{n/2}$ — false for $n \ge 5$, and indeed for every $n \ge 1$ the sharper direct argument applies: $N=1$ gives $|c_1| = 1$ (moduli) and $1 = |\langle e(P_T), c_1 e(Q_1)\rangle| \le (3/4)^{n/4} < 1$, a contradiction; so no single quadratic phase equals the magic phase for any $n \ge 1$. Small $n$: for fixed $R$, the bound is vacuous once $2^n$ (the trivial decomposition length into characters — which, note, is *not* $R$-separated for $R\ge1$) is smaller than the right side; the content of the theorem is asymptotic.

**Interpretation.** For *separated* (i.e. pairwise-regular) exact decompositions, an exponential lower bound of quantum-uncertainty type holds **unconditionally**: either the system is too weakly separated for its length (first branch — and then $N$ is still exponentially large *in $R$*), or the correlation bound of Fact 8.0 forces $N \ge \tfrac12(4/3)^{n/2}$. Combined with Theorem 7, this localizes the entire remaining difficulty of super-quadratic or exponential lower bounds on quadratic-phase decomposition length (and, further downstream, on stabilizer rank) in the **clustered** regime: decompositions whose phases form few large clusters of pairwise low twisted rank, i.e. sums of a few objects $e(Q^*)g$ with $g$ Fourier-sparse.

---

## 8. Verification notes

Every subtle point flagged in the skeleton was checked; here is the itemized record.

1. **The lift identity and $\iota$-additivity (used everywhere).** $|a+b| = |a| + |b| - 2|ab|$ verified on all four cases; consequently $\iota(a) + \iota(b) \equiv \iota(a+b)$ and $-\iota(a) \equiv \iota(a) \pmod 1$. The second identity is what lets us compute alternating sums of $\iota$-terms as $\iota$ of an $\mathbb{F}_2$-sum (Lemma 3.0); without it the sign bookkeeping in (3.1) would be wrong.

2. **The depth-one carry in Lemma 2.** The integer identity $|d_a| + |d'_a| = |d_a \oplus d'_a| + 2|d_ad'_a|$ shows that when $d_a = d'_a = 1$ the two quarter-terms produce $\tfrac12|z_a| = \iota(z_a)$, a classical **linear** contribution that migrates into $L_{Q+Q'}$. The resulting canonical data ($d$ adds mod 2 with the carry $\sum_a d_ad'_a z_a$ deposited in $L$) was confirmed against the uniqueness of the canonical form. The key consequence — $d_{Q+Q'} = d \oplus d'$ and $M_{Q+Q'} = M + M'$, hence additivity of $B$ — survives the carry precisely because the carry lands in $L$, which $B$ ignores.

3. **$M = 0$ from $B_M = 0$ (Def. 1 / Prop. 1.2).** Over $\mathbb{F}_2$ the alternating form of a quadratic *with square terms allowed* would not determine it ($z_a^2$ has zero polar form). The canonical form excludes squares ($z_a^2 = z_a$ is absorbed into $L_Q$), and for the multilinear $M_Q = \sum_{a<b}c_{ab}z_az_b$ the off-diagonal entries of $B_M$ are literally the $c_{ab}$; so $B_M = 0 \Rightarrow M_Q = 0$ holds, and $\rho(Q) = 0 \iff \deg Q \le 1$ is airtight.

4. **The derivative identity (3.1) including depth-one terms.** The depth-one contribution is exactly $-\tfrac12 d_a|z_ah_a| \equiv \iota(d_az_ah_a)$, summing to $\iota(\mathrm{Diag}(d)(z,h))$; the classical part contributes $\iota(B_{M}(z,h))$ with the linear part cancelling in the second difference. Total: $\iota(B(Q)(z,h))$, as claimed.

5. **$B(h,h) = \sum_a d_a h_a$ and its vanishing on the radical (the $\mu_4$ vs. $\mu_2$ point in Lemma 4).** By (1.1) the alternating part contributes nothing to $B(h,h)$; the diagonal contributes $\sum_a d_ah_a$, which is **not** zero in general. The resolution of the $\mu_4$ worry is exactly as the skeleton predicted: for $h \in \mathrm{rad}\,B(Q)$, the *entire* linear map $B(Q)h$ vanishes, hence in particular $B(Q)(h,h) = h^{\mathsf T}(B(Q)h) = 0$. Therefore $c_{2h} = 2c_h$ (no correction term), and $\gamma(h)^2 = \gamma(0) = 1$: the a-priori-$\mu_4$-valued map $\gamma$ is $\{\pm1\}$-valued **on the radical**, which is the only place it is used. Off the radical, $\gamma$ genuinely takes values $\pm i$ in general (example: $Q = \tfrac14|z_1|$, $h = e_1 \notin \mathrm{rad}$, $c_h = \tfrac14$) — so the restriction to $V$ is essential and the argument uses it correctly.

6. **Exactness in Lemma 4.** The upper bound (support in one coset of size $2^\rho$) and the lower bound (Parseval + uniform coefficient bound $2^{-\rho/2}$, using invariance of $B$ under the degree-$\le1$ shift $-\iota(\alpha\cdot z)$) pin everything: support is the *full* coset, all $2^{\rho}$ coefficients have modulus *exactly* $2^{-\rho/2}$, $\|\hat f\|_1 = 2^{\rho/2}$. Checked numerically on both sanity examples ($\iota(z_1z_2)$ and $\tfrac14|z_1|$), including the value $(1\pm i)/2$ of the coefficients in the second.

7. **Definition 5's equivalence bookkeeping.** $R$-separation with $R \ge 1$ implies pairwise distinctness modulo degree-$\le1$ additions (not merely modulo constants), by Prop. 1.2. No auxiliary distinctness hypothesis is needed in Theorem 6(a,b,d).

8. **Theorem 6(c) constant-absorption bookkeeping.** $e(Q + \theta) = e(\theta)e(Q)$ for constant $\theta$, so terms are only well-defined up to moving constants between $c_i$ and $Q_i$; the proof works with $\approx$-class representatives and shows each class receives exactly one term from each decomposition with equal *functions* $c_ie(Q_i)$. The hypothesis is on the union system; the honest caveat that it excludes cross-pairs differing by a nonconstant linear polynomial is recorded in the theorem.

9. **Theorem 7(a): non-adjacency across components.** "Distinct components" is defined by the absence of any path, in particular of any edge; so cross-component pairs — including the pair of representatives — satisfy $\rho \ge R$ by the definition of the graph. The skeleton's "verify the definition covers it" is thus affirmative.

10. **Theorem 7(b) sharpening.** Since $\rho$ is integer-valued, edges satisfy $\rho \le R - 1$, giving $(|C_\ell|-1)(R-1)$; the skeleton's $(|C_\ell|-1)R$ is correct but not sharp. Both are stated.

11. **The constant in Fact 8.0, verified against the arXiv source of 2107.10551.** The LaTeX source (file `stab_prime.tex`) was downloaded from arXiv and read. Proposition `prop:correlation_Tn_with_quadratic` (numbered 4.2) states verbatim: *"Let $P\colon \mathbb F_p^n\to\mathbb T$ be the polynomial in the phase of the amplitudes in either Equation (9), (10) or (11). Then, for any nonclassical polynomial $Q\colon\mathbb F_p^n\to\mathbb T$ of degree at most two, $|\langle e(P),e(Q)\rangle|\leq 2^{-cn}$, for some $c>0$ depending on $p$."* — so the quantifier is indeed **any** nonclassical $Q$ of degree $\le 2$, and for $p=2$ the phase is $P(x) = |x|/8$ (Eq. (9) there). The proof (p = 2 case, fully written out in the paper) computes $\Delta_hP = |h|/8 - |x\circ h|/4$, shows the Fourier coefficients of $x \mapsto e(|x\circ h|/4)$ have modulus $2^{-|h|/2}$ supported on $\alpha$ with $\mathrm{supp}\,\alpha \subseteq \mathrm{supp}\,h$, and concludes via the Cauchy–Schwarz lemma ($|\langle e(f), e(g)\rangle|^4 \le \mathbb{E}_h |\langle e(\Delta_hf), e(\Delta_hg)\rangle|^2$, Lemma 4.1 there) and Parseval, using that $\Delta_hQ$ is a classical degree-$\le1$ polynomial up to constants so that $e(\Delta_hQ)$ has a single unit-modulus Fourier coefficient:
$$|\langle e(P), e(Q)\rangle|^4 \le \mathbb E_h\, 2^{-|h|} = \Big(\tfrac34\Big)^n .$$
The final display $\big(\frac34\big)^n$ appears verbatim in the source. Taking fourth roots gives $(3/4)^{n/4}$, i.e. the paper's unspecified $c$ can be taken to be $\tfrac14\log_2\tfrac43 \approx 0.1038$ for $p=2$. **Pleasant cross-check:** the intermediate Fourier computation in that proof (phase $|x\circ h|/4$, coefficients of modulus $2^{-|h|/2}$, support a coset of size $2^{|h|}$) is precisely an instance of our Lemma 4: that phase has canonical data $M = 0$, $d = h$, so $B = \mathrm{Diag}(h)$ and $\rho = |h|$ — the two computations agree exactly.

12. **Constants in Theorem 8.** The chain $1 \le \|c\|_1(3/4)^{n/4} \le \sqrt N \|c\|_2 (3/4)^{n/4} \le \sqrt{2N}(3/4)^{n/4}$ was checked step by step ($\langle f, f\rangle$ expanded on the left slot; Cauchy–Schwarz; Theorem 6(a) with $\|f\|_2 = 1$). The dichotomy threshold: failure of $(N-1)2^{-R/2}\le\tfrac12$ gives $N - 1 > 2^{R/2-1}$, i.e. $N > 2^{R/2-1}+1$, which implies the weak inequality used in the min-statement.

---

## 9. What this does NOT prove

To be fully honest about scope:

1. **No bound for general (clustered) decompositions.** Theorem 8 assumes the phase system is $R$-separated. An adversarial decomposition can consist of one giant cluster (all pairwise twisted ranks $< R$), for which Theorem 8 says nothing and Theorem 7 gives structure but no lower bound on $N$. In particular this document does **not** give any new lower bound on the minimal length of an *arbitrary* exact quadratic-phase decomposition of $e(P_T)$, nor a fortiori on stabilizer rank.
2. **The certificate lemma remains open.** What is missing is a statement of the form: *"if $e(P_T) = \sum_\ell e(Q^*_\ell)g_\ell$ with few clusters and each $g_\ell$ Fourier-sparse (or of small $\|\hat g_\ell\|_1$), then the number of clusters / total sparsity must be large"* — i.e. an anti-correlation or anti-concentration bound for $e(P_T)$ against single twisted-linear objects $e(Q)g$. Fact 8.0 is the case $g \equiv$ character; nothing here extends it to sparse $g$, and a naive triangle-inequality extension loses a factor $\|\hat g\|_1$, which is exactly what cluster interiors can make large.
3. **Regularization cost is not addressed.** There is no lemma here converting an arbitrary decomposition into a separated one (by merging clusters into sparse-times-phase objects and re-expanding, or by passing to subspaces à la quadratic regularity). Theorem 7 performs the merge, but the resulting objects leave the class of pure quadratic phases, and no tool here re-enters the class with controlled loss. Consequently the dichotomy of Theorem 8 cannot yet be closed into an unconditional bound.
4. **Exactness matters.** All decompositions here are exact identities of functions. Approximate versions (in $L^2$ or $L^\infty$) of Theorems 6(c) and 8 would need stability arguments not carried out here (Theorem 6(a,b) do have evident robust analogues, but they are not stated).
5. **Stabilizer rank per se.** Stabilizer states are quadratic phases *restricted to affine subspaces*, with normalization. Indicator functions of subspaces are not unimodular phases, and none of the statements here handle the subspace-supported case. The bridge (e.g. via Labib's Claim `lem:large_affine_subspace` / the Peleg–Shpilka–Volk subspace argument) is outside this document.

---

## 10. Self-referee: the three weakest points

1. **Theorem 6(c)'s hypothesis is user-supplied and coarse at the linear level.** The uniqueness theorem requires $R$-separation of the *union* of the two decompositions — a condition the consumer of the theorem must verify, and which fails as soon as any two cross terms differ by a nonconstant degree-$\le1$ polynomial (twisted rank $0$, but genuinely different functions). So the theorem establishes uniqueness only within the "fully separated" regime and is silent about uniqueness up to character twists; that finer question is deferred to the cluster picture, where no uniqueness statement is proved at all. This is the largest gap between what "uniqueness" suggests and what is actually established.

2. **Theorem 7's quantitative content collapses for large clusters.** The sparsity bound $|C_\ell|\,2^{(|C_\ell|-1)(R-1)}$ is exponential in cluster size times $R$ and becomes vacuous (exceeds $2^n$) already for $|C_\ell| \gtrsim n/R$. No mechanism is offered to control cluster sizes or diameters, and the choice of representative (which affects the bounds through path lengths) is not optimized — using the graph-metric eccentricity or a center of the cluster would improve constants but not the exponential character. The "interpretation" paragraph is therefore structural rather than quantitative.

3. **Theorem 8 conditions on a structure we cannot yet enforce, and its first branch is weak.** The separation hypothesis is not known to be attainable by any regularization procedure starting from an arbitrary decomposition (point 3 of Section 9), so Theorem 8 is a conditional result whose condition currently has no production mechanism. Moreover the first branch of the dichotomy gives only $N > 2^{R/2-1}+1$, which for constant $R$ (e.g. $R = 1, 2$) is trivial; the min-bound is exponential in $n$ only when one is entitled to take $R \gtrsim n\log_2(4/3) \approx 0.415\,n$, i.e. precisely in the strongly separated regime. A referee would also note that the constant $\tfrac12(4/3)^{n/2} \approx \tfrac12 \cdot 1.155^n$ is far from the conjectured truth for unrestricted decompositions and is not claimed to be optimal even in the separated regime (the Cauchy–Schwarz step $\|c\|_1 \le \sqrt N\|c\|_2$ is lossy when the coefficients are far from flat).
