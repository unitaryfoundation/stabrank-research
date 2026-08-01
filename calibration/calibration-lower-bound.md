# A calibration lower bound for the quadratic rank of an indexed family of quadratic phases over $\mathbb{F}_2$

**Abstract.** For $r = 2^t$ disjoint full-rank quadratic forms $q_1,\dots,q_r$ on blocks of $2k$ variables, indexed by an address register $x \in \mathbb{F}_2^t$, we prove that the function $F(x,y) = (-1)^{q_x(y)}$ satisfies
$$\min(r,\, k/2) \;\le\; \operatorname{rank}_3(F) \;\le\; r + t,$$
where $\operatorname{rank}_3$ is the minimal number of *nonclassical* polynomials of degree $\le 2$ through which $F$ factors. Taking $k = 2r$ gives $\operatorname{rank}_3(F) = r + O(\log r)$ while the degree-$3$ Fourier rank satisfies $\operatorname{frank}_3(F) \le r^2$: the family calibrates the rank-vs-Fourier-rank relationship at the quadratic threshold, matching the shape of Sanyal's bound $\operatorname{frank}_2 \ge \operatorname{rank}_2^2$ and showing that no super-quadratic universal bound is possible for $d = 3$ (Problem 6.1 of [L]).

Throughout, [L] = F. Labib, *Stabilizer rank and higher-order Fourier analysis*, Quantum **6**, 645 (2022), arXiv:2107.10551; [TZ] = T. Tao and T. Ziegler, *The inverse conjecture for the Gowers norm over finite fields in low characteristic*, Ann. Comb. 16 (2012), 121–188.

---

## 1. Preliminaries

$\mathbb{T} = \mathbb{R}/\mathbb{Z}$, $e(u) = e^{2\pi i u}$. For $a \in \mathbb{F}_2$, $|a| \in \{0,1\} \subset \mathbb{Z}$ is the standard lift; for a vector, $|y| = \sum_i |y_i|$. We use repeatedly the lift identity ([L], eq. (1)): for $a,b \in \mathbb{F}_2$,
$$|a+b| \;=\; |a| + |b| - 2|ab| \qquad \text{(in } \mathbb{Z}\text{)}. \tag{1.1}$$
Let $\iota: \mathbb{F}_2 \to \mathbb{T}$, $\iota(a) = |a|/2 \bmod 1$, so $e(\iota(a)) = (-1)^{a}$.

**Definition 1.1** (nonclassical polynomial; [L] Def. 3.5). $P: \mathbb{F}_2^n \to \mathbb{T}$ is a *nonclassical polynomial of degree $\le d$* if $\Delta_{h_{d+1}}\cdots\Delta_{h_1}P = 0$ for all $h_1,\dots,h_{d+1} \in \mathbb{F}_2^n$, where $\Delta_h P(z) = P(z+h) - P(z)$. Classical polynomials $p \in \mathbb{F}_2[z_1,\dots,z_n]$ embed via $\iota(p)$.

**Definition 1.2** (functional quadratic rank). For $F: \mathbb{F}_2^n \to \mathbb{C}$, $\operatorname{rank}_3(F)$ is the minimal $s$ such that there exist nonclassical polynomials $Q_1,\dots,Q_s$ of degree $\le 2$ and a map $\Gamma: \mathbb{T}^s \to \mathbb{C}$ with $F(z) = \Gamma(Q_1(z),\dots,Q_s(z))$ for all $z$. (For $\mathbb{T}$-valued $F = \iota(p)$ this is at most the polynomial $3$-rank of [L] Def. 3.9, since $e \circ \Gamma$ works when $\Gamma$ does.)

**Definition 1.3** (degree-$3$ Fourier rank; [L] Def. 3.12). $\operatorname{frank}_3(F)$ is the minimal $r'$ such that $F = \sum_{i=1}^{r'} c_i\, e(Q_i)$ pointwise with $Q_i$ nonclassical of degree $\le 2$, $c_i \in \mathbb{C}$.

For a classical polynomial $q: \mathbb{F}_2^m \to \mathbb{F}_2$ of degree $\le 2$, its *bilinear form* is
$$B_q(u,v) := q(u+v) + q(u) + q(v) + q(0). \tag{1.2}$$

**Fact 1.4.** $B_q$ is symmetric, $\mathbb{F}_2$-bilinear, and alternating ($B_q(u,u) = 0$), and depends only on the homogeneous quadratic part of $q$ (affine parts cancel in (1.2)).

*Proof.* Symmetry is manifest. For fixed $h$, $B_q(\cdot,h) = \Delta_h q - \Delta_h q(0)$; since $q$ has degree $\le 2$, $\Delta_h q$ is a polynomial of degree $\le 1$, so $B_q(\cdot,h)$ is a linear form. By symmetry, $B_q$ is linear in each argument. $B_q(u,u) = q(0) + 2q(u) + q(0) = 0$ over $\mathbb{F}_2$. If $q' = q + (\text{affine})$, the affine part contributes $\ell(u+v)+\ell(u)+\ell(v)+\ell(0) = 0$ for $\ell$ affine. $\square$

We write $\operatorname{rank}(B)$ for the $\mathbb{F}_2$-rank of the Gram matrix of a symmetric bilinear form $B$; the radical $\operatorname{rad}(B) = \{h : B(\cdot,h) \equiv 0\}$ has $\dim \operatorname{rad}(B) = m - \operatorname{rank}(B)$. Rank is subadditive, $\operatorname{rank}(B+B') \le \operatorname{rank}(B) + \operatorname{rank}(B')$, and additive across forms supported on disjoint coordinate blocks.

---

## 2. Task 0: classification of nonclassical polynomials of degree $\le 2$ over $\mathbb{F}_2$

The Tao–Ziegler classification, as stated in [L]:

**Proposition 2.1** ([TZ]; [L] Prop. 3.7). *$P: \mathbb{F}_p^n \to \mathbb{T}$ is a nonclassical polynomial of degree $\le d$ if and only if it has a representation*
$$P(z) = \alpha + \sum_{\substack{0 \le i_1,\dots,i_n \le p-1;\ j \ge 0:\\ 0 < i_1 + \dots + i_n \le d - j(p-1)}} \frac{c_{i_1,\dots,i_n,j}\, |z_1|^{i_1}\cdots|z_n|^{i_n}}{p^{j+1}},$$
*with $c_{i_1,\dots,i_n,j} \in \{0,\dots,p-1\}$ and $\alpha \in \mathbb{T}$; these coefficients are unique. The maximal $j$ appearing is the* depth *of $P$; it is at most $\lceil d/(p-1)\rceil - 1$.*

Specializing to $p = 2$, $d = 2$: the exponents satisfy $i_a \le 1$ (monomials are multilinear), and the constraint $0 < \sum_a i_a \le 2 - j$ allows exactly: $j = 0$ with monomial degree $1$ or $2$, and $j = 1$ with monomial degree $1$. This proves:

**Corollary 2.2** (classification at degree $\le 2$, $p = 2$). *$P: \mathbb{F}_2^n \to \mathbb{T}$ is nonclassical of degree $\le 2$ if and only if*
$$P(z) \;=\; \alpha \;+\; \sum_{1 \le a < b \le n} \frac{c_{ab}}{2}\,|z_a||z_b| \;+\; \sum_{a=1}^{n} \frac{c_a}{2}\,|z_a| \;+\; \sum_{a=1}^{n} \frac{d_a}{4}\,|z_a| \pmod 1, \tag{2.1}$$
*with unique $c_{ab}, c_a, d_a \in \{0,1\}$ and $\alpha \in \mathbb{T}$. Equivalently: quadratic monomials appear only at depth $0$, with coefficients in $\tfrac12\mathbb{Z}/\mathbb{Z}$; linear monomials appear with coefficients in $\tfrac14\mathbb{Z}/\mathbb{Z}$ (depth $\le 1$); the constant is an arbitrary element of $\mathbb{T}$. The depth of $P$ is $1$ iff some $d_a = 1$, and $P - \alpha$ takes values in $\tfrac14\mathbb{Z}/\mathbb{Z}$.*

Two calibration checks against [L], both verified against the source:

- **Degree $\le 1$** ([L] Lemma 3.8, or Prop. 2.1 with $d = 1$: only $j = 0$, $\sum i_a = 1$ survives): a nonclassical polynomial of degree $\le 1$ is $\alpha + \iota(\ell)$ with $\ell$ classical linear. In particular **there are no genuinely degree-$1$ depth-$1$ terms**: $|z_a|/4$ is *not* degree $1$.
- **$|z_a|/4$ has degree exactly $2$, even in one variable** (cf. [L] Example 3.6). By (1.1), $\Delta_h(|z_a|/4) = |h_a|/4 - |z_a h_a|/2$, and $\Delta_{h'}\Delta_h(|z_a|/4) = -|h_a h'_a|/2 + |z_a h_a h'_a| \equiv -|h_a h'_a|/2 \pmod 1$, which is $\ne 0$ for $h_a = h'_a = 1$; third derivatives vanish. So depth-$1$ linear monomials are genuinely quadratic objects. This is the single source of all complications below.

**Remark 2.3** (why the depth-$1$ part is per-coordinate). One might worry that terms like $|\ell(z)|/4$ for a general linear form $\ell$ occur. They do define nonclassical quadratics, but by (1.1), $|z_a + z_b|/4 = |z_a|/4 + |z_b|/4 - |z_a z_b|/2$, so such terms re-expand in the canonical basis (2.1): their depth-$1$ content is per-coordinate, and the cross terms are absorbed into the depth-$0$ quadratic part. We will always work with the canonical representation (2.1), so depth-$1$ data is a vector $d \in \mathbb{F}_2^n$ — nothing more. This disarms the most dangerous-looking correction terms in Step 3 below.

**Notation.** For $Q$ of degree $\le 2$ in canonical form (2.1) we call $\alpha$ its constant, $\{c_{ab}\}$ its quadratic part, $\{c_a\}$ its depth-$0$ linear part, and $d = (d_a) \in \mathbb{F}_2^n$ its depth-$1$ vector. Note $\iota(u) + \iota(v) = \iota(u+v)$ for $u,v \in \mathbb{F}_2$ (both sides are $(|u|+|v|)/2 \bmod 1$, and $|u|+|v| \equiv |u+v| \bmod 2$ by (1.1)); so sums of depth-$0$ parts may be computed inside $\mathbb{F}_2[z]$.

---

## 3. The construction and main theorem

Let $t \ge 1$, $r = 2^t$, $k \ge 1$, and $n = t + 2kr$. Variables $z = (x,y)$ with $x \in \mathbb{F}_2^t$ and $y = (y^{(1)},\dots,y^{(r)})$, $y^{(i)} \in \mathbb{F}_2^{2k}$ (disjoint blocks). Let
$$q_i(y) := y^{(i)}_1 y^{(i)}_2 + y^{(i)}_3 y^{(i)}_4 + \dots + y^{(i)}_{2k-1}y^{(i)}_{2k},$$
a classical quadratic supported on block $i$ whose bilinear form $B_i := B_{q_i}$ is the standard symplectic form on block $i$: $\operatorname{rank}(B_i) = 2k$, and the supports of $B_1,\dots,B_r$ are disjoint. Reading $x \in \mathbb{F}_2^t$ as an index in $[r]$ via the binary encoding, define
$$F(x,y) := (-1)^{q_x(y)}.$$

**Theorem 3.1** (main). *With the notation above,*
$$\min\!\left(r,\ \frac{k}{2}\right) \;\le\; \operatorname{rank}_3(F) \;\le\; r + t .$$
*In particular $\operatorname{rank}_3(F) \ge \frac12\min(r,k)$, i.e. the absolute constant in the target statement can be taken $c = \frac12$. For $k = 2r$: $r \le \operatorname{rank}_3(F) \le r + \log_2 r$, so $\operatorname{rank}_3(F) = (1+o(1))\, r = \Theta(\sqrt n)$, while $\operatorname{frank}_3(F) \le r^2$ (Proposition 7.2).*

The proof of the lower bound occupies Sections 4–6. Fix throughout a representation
$$F(z) = \Gamma(Q_1(z),\dots,Q_s(z)), \qquad Q_j \text{ nonclassical of degree} \le 2,\ \Gamma:\mathbb{T}^s \to \mathbb{C}, \tag{3.1}$$
with $s = \operatorname{rank}_3(F)$, and fix a canonical representation (2.1) for each $Q_j$ in the variables $z = (x,y)$. If $s \ge r$ we are done, so we may and do assume
$$s \le r - 1. \tag{3.2}$$

---

## 4. Step 1: fiber structure

Write the canonical form of $Q_j(x,y)$, splitting monomials by type ($xx$, $xy$, $yy$; $x$-linear, $y$-linear):
$$Q_j(x,y) = \alpha_j + \underbrace{\tfrac12\textstyle\sum_{a<b} c^{(j),xx}_{ab}|x_a||x_b| + \tfrac12\sum_{a,i} c^{(j),xy}_{ai}|x_a||y_i|}_{\text{involving } x} + \tfrac12\textstyle\sum_{i<i'} c^{(j),yy}_{ii'}|y_i||y_{i'}| + \tfrac12\textstyle\sum_i c^{(j)}_i |y_i| + \tfrac14\textstyle\sum_i d^{(j)}_i|y_i| + \tfrac12\textstyle\sum_a c^{(j)}_a|x_a| + \tfrac14\textstyle\sum_a d^{(j)}_a |x_a|,$$
where $i,i'$ range over the $2kr$ $y$-coordinates and $a,b$ over the $t$ $x$-coordinates, all displayed coefficients in $\{0,1\}$.

**Definition 4.1.** $M_j(y) := \sum_{i<i'} c^{(j),yy}_{ii'}\, y_i y_{i'} \in \mathbb{F}_2[y]$, the classical quadratic form given by the pure-$y$ quadratic monomials of $Q_j$, and $d_j := (d^{(j)}_i)_i \in \mathbb{F}_2^{2kr}$, its depth-$1$ $y$-vector. **Neither depends on $x$.**

**Lemma 4.2** (fiber structure). *For every $x' \in \mathbb{F}_2^t$ there are a constant $\theta_{j,x'} \in \mathbb{T}$ and a classical linear form $\ell_{j,x'}: \mathbb{F}_2^{2kr} \to \mathbb{F}_2$ such that the restriction $Q_j|_{x'}(y) := Q_j(x',y)$ satisfies*
$$Q_j|_{x'}(y) \;=\; \theta_{j,x'} \;+\; \iota\big(M_j(y) + \ell_{j,x'}(y)\big) \;+\; \tfrac14\textstyle\sum_i d^{(j)}_i |y_i| \pmod 1 . \tag{4.1}$$
*In particular: (i) the pure-$y$ quadratic part $M_j$ and the depth-$1$ $y$-vector $d_j$ of $Q_j|_{x'}$ are independent of $x'$; (ii) $Q_j|_{x'}(y) - \theta_{j,x'} \in \tfrac14\mathbb{Z}/\mathbb{Z}$ for all $y$; (iii) the right-hand side of (4.1) is the canonical form of $Q_j|_{x'}$.*

*Proof.* Substitute $x = x'$ into the canonical form of $Q_j$: each $|x'_a| \in \{0,1\}$ is a constant. Pure-$x$ terms (quadratic, linear depth-$0$ and depth-$1$) become constants, absorbed with $\alpha_j$ into $\theta_{j,x'}$. Mixed terms $\tfrac12 c^{(j),xy}_{ai}|x_a||y_i|$ become $\tfrac12 (c^{(j),xy}_{ai}|x'_a|)\,|y_i|$: depth-$0$ $y$-linear terms. Collecting these with the original depth-$0$ $y$-linear terms $\tfrac12 c^{(j)}_i|y_i|$ and reducing the total coefficient of each $|y_i|/2$ mod $2$ defines $\ell_{j,x'}(y) = \sum_i b_{j,x',i}\, y_i$ with $b_{j,x',i} = c^{(j)}_i + \sum_a c^{(j),xy}_{ai} x'_a \in \mathbb{F}_2$; by the Notation in §2, $\tfrac12\sum_i |b_{j,x',i}||y_i| \equiv \iota(\ell_{j,x'}(y))$ and combines with $\iota$ of the quadratic part. Pure-$y$ quadratic and depth-$1$ terms are untouched by the substitution. No new depth-$1$ $y$-terms are created (mixed terms land at depth $0$), proving (i); (ii) and (iii) are immediate from (4.1) being of the shape (2.1). $\square$

---

## 5. Step 2: per-fiber correlation with a $\mathbb{Z}_4$-character combination

Fix $x' \in \mathbb{F}_2^t$ and abbreviate $F_{x'}(y) := F(x',y) = (-1)^{q_{x'}(y)}$, $v(y) := \big(Q_1|_{x'}(y),\dots,Q_s|_{x'}(y)\big) \in \mathbb{T}^s$, $\theta := (\theta_{1,x'},\dots,\theta_{s,x'})$.

For $\alpha \in \{0,1,2,3\}^s$ (fixed integer representatives of $\mathbb{Z}_4^s$) define the nonclassical polynomial of degree $\le 2$
$$Q_\alpha := \sum_{j=1}^{s} \alpha_j Q_j \qquad (\text{integer combination, computed in } \mathbb{T}).$$

**Lemma 5.1** (per-fiber inverse step; after [L] Prop. 3.10 and Lemma 3.13). *For every $x'$ there exists $\alpha = \alpha(x') \in \{0,1,2,3\}^s$ with*
$$\Big| \operatorname*{\mathbb{E}}_{y \in \mathbb{F}_2^{2kr}} \overline{F_{x'}(y)}\; e\big(Q_\alpha(x',y)\big) \Big| \;\ge\; 4^{-s}. \tag{5.1}$$

*Proof.* By Lemma 4.2(ii), $v(y) \in G := \theta + G_0$ for every $y$, where $G_0 := \big(\tfrac14\mathbb{Z}/\mathbb{Z}\big)^s \cong \mathbb{Z}_4^s$; $G$ is a coset of the finite group $G_0$ in $\mathbb{T}^s$, $|G| = 4^s$.

*Extension by zero.* Define $\widetilde\Gamma: G \to \mathbb{C}$ by: $\widetilde\Gamma(u) := F_{x'}(y)$ if $u = v(y)$ for some $y$, and $\widetilde\Gamma(u) := 0$ if $u \notin v(\mathbb{F}_2^{2kr})$. This is well defined: if $v(y) = v(y')$ then by (3.1), $F_{x'}(y) = \Gamma(v(y)) = \Gamma(v(y')) = F_{x'}(y')$. Since $F_{x'}$ is $\pm1$-valued, $|\widetilde\Gamma| \le 1$ pointwise, and by construction
$$F_{x'}(y) = \widetilde\Gamma(v(y)) \quad \text{for all } y. \tag{5.2}$$
(Note $\widetilde\Gamma$ need not agree with $\Gamma$ off the image of $v$; only (5.2) matters.)

*Character expansion on the coset.* For $\alpha \in \mathbb{Z}_4^s$ define $\chi_\alpha: G \to \mathbb{C}$, $\chi_\alpha(u) := e\big(\sum_j \alpha_j (u_j - \theta_j)\big)$; this is well defined because $u_j - \theta_j \in \tfrac14\mathbb{Z}/\mathbb{Z}$ is annihilated by $4$, so $\alpha_j(u_j-\theta_j)$ depends only on $\alpha_j \bmod 4$. Since $\alpha \mapsto \chi_\alpha(\theta + \cdot)$ enumerates the full character group of $G_0 \cong \mathbb{Z}_4^s$, the $\chi_\alpha$ are an orthonormal basis for functions on $G$ under $\langle \phi,\psi\rangle_G = \mathbb{E}_{u \in G}\phi\overline\psi$. Hence
$$\widetilde\Gamma = \sum_{\alpha \in \mathbb{Z}_4^s} \widehat c_\alpha\, \chi_\alpha, \qquad \widehat c_\alpha = \operatorname*{\mathbb{E}}_{u\in G} \widetilde\Gamma(u)\overline{\chi_\alpha(u)}, \qquad |\widehat c_\alpha| \le \max_G|\widetilde\Gamma| \le 1 .$$
Composing with $v$ and using $\sum_j \alpha_j\big(Q_j|_{x'}(y) - \theta_j\big) = Q_\alpha(x',y) - \sum_j\alpha_j\theta_j$ (valid with the fixed integer representatives), (5.2) becomes
$$F_{x'}(y) \;=\; \sum_{\alpha \in \{0,1,2,3\}^s} c'_\alpha\, e\big(Q_\alpha(x',y)\big), \qquad c'_\alpha := \widehat c_\alpha\, e\Big(-\sum_j \alpha_j \theta_j\Big),\quad |c'_\alpha| \le 1. \tag{5.3}$$

*Extracting one term.* Multiplying (5.3) by $\overline{F_{x'}(y)}$ and averaging over $y$, using $|F_{x'}| \equiv 1$:
$$1 = \operatorname*{\mathbb{E}}_y |F_{x'}(y)|^2 = \sum_\alpha c'_\alpha \operatorname*{\mathbb{E}}_y \overline{F_{x'}(y)}e\big(Q_\alpha(x',y)\big) \;\le\; 4^s \max_\alpha \Big|\operatorname*{\mathbb{E}}_y \overline{F_{x'}(y)}e\big(Q_\alpha(x',y)\big)\Big|. \qquad \square$$

---

## 6. Step 3: the twisted Gauss sum, and bias $\Rightarrow$ rank

### 6.1 What $Q_\alpha$ looks like on a fiber

Fix $x'$ and $\alpha = \alpha(x')$ from Lemma 5.1, and set
$$\varepsilon = \varepsilon(x') := \alpha \bmod 2 \in \mathbb{F}_2^s, \qquad M_\varepsilon := \sum_{j=1}^s \varepsilon_j M_j \in \mathbb{F}_2[y], \qquad e_i := \sum_{j=1}^s \alpha_j d^{(j)}_i \bmod 4 \in \mathbb{Z}_4 .$$

**Lemma 6.1.** *There are $\theta' \in \mathbb{T}$ and a classical linear form $\ell = \ell_{\alpha,x'}$ on $\mathbb{F}_2^{2kr}$ such that*
$$e\big(Q_\alpha(x',y)\big) \;=\; e(\theta')\, \cdot\, (-1)^{M_\varepsilon(y) + \ell(y)}\, \cdot\, i^{\,\sum_i e_i |y_i|} \qquad \text{for all } y. \tag{6.1}$$
*Moreover the parity vector of the twist depends only on $\varepsilon$:*
$$e_i \bmod 2 \;=\; \sum_j \varepsilon_j d^{(j)}_i \;=\; \big(D(\varepsilon)\big)_i, \qquad D(\varepsilon) := \sum_j \varepsilon_j d_j \in \mathbb{F}_2^{2kr}, \tag{6.2}$$
*and in particular is independent of $x'$.*

*Proof.* Apply Lemma 4.2 to each $Q_j$ and multiply by the integer $\alpha_j$, mod $1$:
- depth-$0$ parts: $\alpha_j\,\iota(w) = \iota(\varepsilon_j w)$ for $w \in \mathbb{F}_2$, since $\alpha_j |w|/2 \bmod 1$ depends only on $\alpha_j \bmod 2$. Summing over $j$ and using $\iota(u)+\iota(v)=\iota(u+v)$: the total depth-$0$ part is $\iota\big(M_\varepsilon(y) + \ell(y)\big)$ with $\ell := \sum_j \varepsilon_j \ell_{j,x'}$;
- depth-$1$ parts: $\sum_j \alpha_j\, d^{(j)}_i/4 \bmod 1 = e_i/4$ with $e_i$ as defined; and $e\big(e_i|y_i|/4\big) = i^{e_i|y_i|}$;
- constants: $\sum_j \alpha_j \theta_{j,x'} =: \theta'$.

Finally $e(\iota(w)) = (-1)^{w}$ gives (6.1); (6.2) is immediate since $d^{(j)}_i \in \{0,1\}$. $\square$

Note that even values of $e_i$ contribute $i^{2|y_i|} = (-1)^{y_i}$, an affine twist; only the *odd* part of $e$ is a genuine quartic twist. The next lemma quantifies exactly this.

### 6.2 The Gauss-sum lemma

For $T \subseteq [m]$ let $D_T$ denote the symmetric bilinear form $D_T(u,v) = \sum_{i \in T} u_i v_i$ on $\mathbb{F}_2^m$ (diagonal Gram matrix $\mathrm{Diag}(\mathbf 1_T)$).

**Lemma 6.2** (twisted Gauss sum). *Let $q: \mathbb{F}_2^m \to \mathbb{F}_2$ be a classical polynomial of degree $\le 2$ and $e \in \{0,1,2,3\}^m$; put $T := \{i \in [m] : e_i \text{ odd}\}$. Then*
$$\Big| \operatorname*{\mathbb{E}}_{y \in \mathbb{F}_2^m} (-1)^{q(y)}\, i^{\,\sum_i e_i|y_i|} \Big| \;\le\; 2^{-\operatorname{rank}(B_q + D_T)/2}. \tag{6.3}$$

*Proof.* Write $f(y) := (-1)^{q(y)} i^{\sum_i e_i|y_i|}$ and $S := \mathbb{E}_y f(y)$. Then
$$|S|^2 = \operatorname*{\mathbb{E}}_{h}\operatorname*{\mathbb{E}}_{y} f(y+h)\overline{f(y)}.$$
By (1.2), $q(y+h) + q(y) = B_q(y,h) + q(h) + q(0)$ in $\mathbb{F}_2$. By (1.1), $|y_i + h_i| - |y_i| = |h_i| - 2|y_i h_i|$ in $\mathbb{Z}$, so
$$i^{\,e_i(|y_i+h_i| - |y_i|)} = i^{\,e_i|h_i|}\,(-1)^{e_i |y_i h_i|} = i^{\,e_i|h_i|}\,(-1)^{(e_i \bmod 2)\, y_i h_i}.$$
Hence $f(y+h)\overline{f(y)} = \gamma(h)\, (-1)^{(B_q + D_T)(y,h)}$ with $|\gamma(h)| = 1$ independent of $y$. Averaging in $y$ first,
$$\operatorname*{\mathbb{E}}_y (-1)^{(B_q+D_T)(y,h)} = \mathbf 1\big[h \in \operatorname{rad}(B_q + D_T)\big],$$
so
$$|S|^2 \le \operatorname*{\mathbb{E}}_h \mathbf 1\big[h \in \operatorname{rad}(B_q+D_T)\big] = 2^{-\operatorname{rank}(B_q + D_T)}. \qquad \square$$

(For $T = \emptyset$ this recovers the classical bound $|\mathbb{E}(-1)^{q + \text{affine}}| \le 2^{-\operatorname{rank}(B_q)/2}$; the exact dichotomy $\{0, 2^{-\operatorname{rank}/2}\}$ is not needed — the upper bound suffices.)

### 6.3 Bias implies small rank of a corrected form

Define the $\mathbb{F}_2$-**linear** map into symmetric bilinear forms on $\mathbb{F}_2^{2kr}$:
$$\Phi: \mathbb{F}_2^s \to \operatorname{Sym}_{2kr}(\mathbb{F}_2), \qquad \Phi(\varepsilon) := \sum_{j=1}^s \varepsilon_j\, B_{M_j} \;+\; \operatorname{Diag}\big(D(\varepsilon)\big), \tag{6.4}$$
with $D(\varepsilon) = \sum_j \varepsilon_j d_j$ as in (6.2). Linearity holds because $\varepsilon \mapsto \sum_j \varepsilon_j B_{M_j}$ and $\varepsilon \mapsto \operatorname{Diag}(D(\varepsilon))$ are both $\mathbb{F}_2$-linear (diagonal matrices add coordinatewise). Crucially, **$\Phi$ does not depend on $x'$** (Definition 4.1, Lemma 6.1).

**Proposition 6.3** (bias $\Rightarrow$ rank). *For every $x' \in \mathbb{F}_2^t$, with $\varepsilon(x') = \alpha(x') \bmod 2$ from Lemma 5.1:*
$$\operatorname{rank}\Big( B_{q_{x'}} + \Phi\big(\varepsilon(x')\big) \Big) \;\le\; 4s. \tag{6.5}$$

*Proof.* Combine Lemma 5.1 and Lemma 6.1: since $\overline{F_{x'}(y)} = (-1)^{q_{x'}(y)}$,
$$4^{-s} \;\le\; \Big|\operatorname*{\mathbb{E}}_y (-1)^{q_{x'}(y) + M_\varepsilon(y) + \ell(y)}\; i^{\,\sum_i e_i|y_i|}\Big| .$$
Apply Lemma 6.2 with $q := q_{x'} + M_\varepsilon + \ell$ (degree $\le 2$ classical) and the vector $e$; by Fact 1.4, $B_q = B_{q_{x'}} + \sum_j \varepsilon_j B_{M_j}$ ($\ell$ contributes nothing), and by (6.2), $T = \operatorname{supp}(D(\varepsilon))$, i.e. $D_T = \operatorname{Diag}(D(\varepsilon))$. Hence
$$2^{-2s} = 4^{-s} \;\le\; 2^{-\operatorname{rank}(B_{q_{x'}} + \Phi(\varepsilon))/2},$$
which rearranges to (6.5). $\square$

**Remark 6.4** (what happened to the skeleton's $N(\alpha)$). The feared correction "$N(\alpha)$, a classical quadratic of uncontrolled rank coming from depth-$1$ terms" *is* present — it is exactly $\operatorname{Diag}(D(\varepsilon))$ — but the canonical form (2.1) forces it to be **diagonal**, and Lemma 6.2 shows only the parity $\varepsilon = \alpha \bmod 2$ of $\alpha$ enters it. Consequently the correction is $\mathbb{F}_2$-linear in $\varepsilon$ and is absorbed into $\Phi$; the $\mathbb{Z}_4$-module machinery contemplated in the skeleton (small-support $\mathbb{Z}_4$-dependencies, 2-adic filtration, division by 2 in the all-even case) is not needed. Likewise, "$2 Q_j$" is indeed classical affine — $2\cdot\big(\tfrac{c}{2}|z_a||z_b|\big) \equiv 0$, $2\cdot\big(\tfrac{d}{4}|z_a|\big) = \tfrac{d}{2}|z_a| \pmod 1$ — consistent with the fact that only $\alpha \bmod 2$ survives at the bilinear-form level.

---

## 7. Step 4: the dependency argument, and proof of Theorem 3.1

**Proof of the lower bound of Theorem 3.1.** Assume (3.2): $s \le r - 1$. The map $x' \mapsto \varepsilon(x')$ assigns to each of the $r$ fibers a vector in $\mathbb{F}_2^s$. Choose any $s+1$ distinct fibers $x'^{(1)},\dots,x'^{(s+1)}$ (possible since $s + 1 \le r$). The $s+1$ vectors $\varepsilon(x'^{(1)}),\dots,\varepsilon(x'^{(s+1)}) \in \mathbb{F}_2^s$ are linearly dependent over $\mathbb{F}_2$: there is a nonempty $D \subseteq \{x'^{(1)},\dots,x'^{(s+1)}\}$, $|D| \le s+1$, with
$$\sum_{x' \in D} \varepsilon(x') = 0 \quad \text{in } \mathbb{F}_2^s.$$
By linearity of $\Phi$ (and its independence of $x'$),
$$\sum_{x' \in D}\Big(B_{q_{x'}} + \Phi\big(\varepsilon(x')\big)\Big) \;=\; \sum_{x' \in D} B_{q_{x'}} \;+\; \Phi\Big(\sum_{x'\in D}\varepsilon(x')\Big) \;=\; \sum_{x' \in D} B_{q_{x'}} .$$
Now bound the rank of the right-hand side in two ways. By subadditivity of rank and Proposition 6.3,
$$\operatorname{rank}\Big(\sum_{x' \in D} B_{q_{x'}}\Big) \;\le\; \sum_{x' \in D} \operatorname{rank}\Big(B_{q_{x'}} + \Phi\big(\varepsilon(x')\big)\Big) \;\le\; 4s\,|D| .$$
On the other hand, the forms $B_{q_{x'}}$, $x' \in D$, are supported on pairwise disjoint coordinate blocks and each has rank $2k$, so
$$\operatorname{rank}\Big(\sum_{x' \in D} B_{q_{x'}}\Big) \;=\; 2k\,|D| .$$
Since $|D| \ge 1$, the factor $|D|$ cancels: $2k \le 4s$, i.e. $s \ge k/2$. Combining with the alternative $s \ge r$ from (3.2):
$$\operatorname{rank}_3(F) = s \;\ge\; \min\!\Big(r, \frac{k}{2}\Big) \;\ge\; \frac12 \min(r,k). \qquad \blacksquare$$

Note the final tradeoff contains no $|D|$, as required: the block-disjointness makes the true rank grow linearly in $|D|$ at exactly the same rate as the subadditive upper bound, so the dependency size is immaterial.

### 7.1 The upper bound $\operatorname{rank}_3(F) \le r + t$, and the calibration

**Proposition 7.1** (trivial upper bound, verified). $\operatorname{rank}_3(F) \le t + r$. *Moreover the same holds for the polynomial rank $\operatorname{rank}_3(P)$ ([L] Def. 3.9) of $P := \iota(q_x(y))$, so that $F = e(P)$.*

*Proof.* Take the $t + r$ polynomials $P_b(x,y) := \iota(x_b) = |x_b|/2$ ($b \in [t]$; classical, degree $1$) and $R_i(x,y) := \iota(q_i(y))$ ($i \in [r]$; classical, degree $2$). Define $\Gamma: \mathbb{T}^{t} \times \mathbb{T}^r \to \mathbb{C}$ by $\Gamma(u, v) := e\big(v_{i(u)}\big)$, where $i(u) \in [r]$ is the index whose binary digits are $b(u_1),\dots,b(u_t)$ with $b(u) := \mathbf 1[u \in [\tfrac14,\tfrac34)]$ (any total extension off the relevant values will do). On actual inputs, $u_b = |x_b|/2 \in \{0,\tfrac12\}$ gives $b(u_b) = x_b$, hence $i(u) = x$ and $\Gamma\big(P_1(z),\dots,P_t(z),R_1(z),\dots,R_r(z)\big) = e(\iota(q_x(y))) = F(z)$. For the polynomial rank use the $\mathbb{T}$-valued $\Gamma'(u,v) := v_{i(u)}$, which represents $P$ itself. $\square$

**Proposition 7.2** (Fourier-rank upper bound). $\operatorname{frank}_3(F) \le 4^t = r^2$, *achieved with classical quadratic phases.*

*Proof.* Expand the fiber indicator in characters of $\mathbb{F}_2^t$:
$$F(x,y) = \sum_{x' \in \mathbb{F}_2^t} \mathbf 1[x = x']\,(-1)^{q_{x'}(y)} = \sum_{x' \in \mathbb{F}_2^t}\; \sum_{w \in \mathbb{F}_2^t} 2^{-t}(-1)^{\langle w, x'\rangle}\; e\Big(\iota\big(\langle w,x\rangle + q_{x'}(y)\big)\Big),$$
a pointwise decomposition into $4^t = r^2$ terms, each a constant times $e$ of a classical polynomial of degree $\le 2$. $\square$

**Corollary 7.3** (the calibration; explicit constants). *Take $k = 2r$, so $n = t + 4r^2$ and $t = \log_2 r$. Then*
$$r \;\le\; \operatorname{rank}_3(F) \;\le\; r + \log_2 r, \qquad \operatorname{frank}_3(F) \;\le\; r^2 \;\le\; \operatorname{rank}_3(F)^2 .$$
*In particular $\operatorname{rank}_3(F) = \Theta(\sqrt n)$, and any universal inequality $\operatorname{frank}_3(f) \ge g\big(\operatorname{rank}_3(f)\big)$ (in particular any answer to Problem 6.1 of [L] for $d = 3$, since $F = e(P)$ for the polynomial $P = \iota(q_x(y))$ and $\operatorname{rank}_3(P) \ge \operatorname{rank}_3(F) \ge r$) must satisfy $g(\rho) \le (\rho + \log_2\rho)^2$ along $\rho = r + \log_2 r \to \infty$: no super-quadratic rank-vs-Fourier-rank bound is possible at degree $3$. This is the exact analogue of the tightness of Sanyal's quadratic bound $\operatorname{frank}_2 \ge \operatorname{rank}_2^2$ one degree up.*

*Proof.* Lower bound: Theorem 3.1 with $\min(r, k/2) = \min(r,r) = r$. Upper bounds: Propositions 7.1, 7.2 and $r^2 \le \operatorname{rank}_3(F)^2$. For the last claim: $g(\operatorname{rank}_3(P)) \le \operatorname{frank}_3(e(P)) \le r^2$ while $r \le \operatorname{rank}_3(P) \le r + \log_2 r$ (Prop. 7.1 and Theorem 3.1 via $\operatorname{rank}_3(F) \le \operatorname{rank}_3(P)$, Definition 1.2), and $g$ may be assumed nondecreasing. $\square$

---

## 8. Deliverable 2: where nonclassicality created complications, and how each was resolved

1. **Depth-$1$ linear monomials $|z_a|/4$ are genuinely quadratic** (second derivative $-|h_ah'_a|/2 \ne 0$, §2). Hence the "junk" left after removing the classical quadratic part of $Q_\alpha|_{x'}$ is *not* an affine phase but carries quartic twists $i^{e_i|y_i|}$. *Resolution:* Lemma 6.2 computes the twisted Gauss sum directly by squaring; identity (1.1) shows the twist contributes the diagonal form $D_T$, $T = \{i: e_i \text{ odd}\}$, to the relevant bilinear form, and nothing else.

2. **The feared correction $N(\alpha)$ of uncontrolled rank** (skeleton's worry: $|\ell(y)|/4$ for long linear forms $\ell$ hides an elementary-symmetric quadratic of large rank). *Resolution:* by the uniqueness/existence of the canonical form (Prop. 2.1 / Cor. 2.2), the depth-$1$ content of any degree-$\le2$ nonclassical polynomial is per-coordinate (Remark 2.3); cross-terms of any $|\ell|/4$-style expression are already booked in the depth-$0$ quadratic part $M_j$, which the argument tracks exactly. The correction is precisely $\operatorname{Diag}(D(\varepsilon))$ — rank possibly large, but *linear in $\varepsilon$ and independent of $x'$*, so it cancels in the dependency argument rather than needing to be bounded.

3. **$\mathbb{Z}_4$-valued dual group instead of $\mathbb{F}_2$.** Step 2 produces $\alpha(x') \in \mathbb{Z}_4^s$, and the skeleton anticipated a delicate $\mathbb{Z}_4$-module dependency argument (small-support dependencies, all-even degeneration, 2-adic filtration). *Resolution:* Lemmas 6.1–6.2 show the bilinear form of $Q_\alpha|_{x'}$ depends only on $\varepsilon = \alpha \bmod 2$: multiplication by $2$ annihilates quadratic monomials and pushes depth-$1$ terms to affine ones (Remark 6.4). The dependency argument then runs over $\mathbb{F}_2$, where "any $s+1$ vectors in $\mathbb{F}_2^s$ are dependent" is elementary. The only surviving trace of $\mathbb{Z}_4$ is the loss $4^{-s}$ (instead of $2^{-s}$) in Lemma 5.1, affecting only the constant $4s$ in (6.5).

4. **Value sets are cosets, not subgroups** (the constant term $\alpha \in \mathbb{T}$ is arbitrary, so $Q_j|_{x'}$ takes values in $\theta_j + \tfrac14\mathbb{Z}/\mathbb{Z}$). *Resolution:* translate by $\theta$ before the character expansion (Lemma 5.1); the translation contributes only unimodular constants, absorbed into the coefficients $c'_\alpha$. Relatedly, integer multiples $\alpha_j Q_j$ are only well defined after fixing integer representatives $\alpha_j \in \{0,1,2,3\}$, which we do once and for all.

5. **$\Gamma$ is an arbitrary $\mathbb{C}$-valued function, defined off the value set too.** Its values off $v(\mathbb{F}_2^{2kr})$ could be huge, ruining $|\widehat c_\alpha| \le 1$. *Resolution:* extension by zero as in the proof of [L] Lemma 3.13 — replace $\Gamma$ by $\widetilde\Gamma$, defined via $F$ itself on the image (well defined because the representation (3.1) is exact) and $0$ elsewhere; then $|\widetilde\Gamma| \le 1$ because $|F| = 1$.

6. **Degree-$1$ nonclassical polynomials are classical up to a shift** ([L] Lemma 3.8), so nothing nonclassical hides at degree $1$; but note the near-miss that $|z_a|/4$ *looks* linear while being quadratic — this is why depth-$1$ terms are present in the $Q_j$ at all, and is the single reason Lemma 6.2 is needed in place of the classical Gauss-sum dichotomy.

7. **Restriction to fibers must not create depth.** Verified in Lemma 4.2: substituting $x = x'$ sends mixed $\tfrac12|x_a||y_i|$ terms to *depth-$0$* linear terms and pure-$x$ terms to constants; the depth-$1$ $y$-vector $d_j$ and quadratic part $M_j$ are untouched — the KEY POINT of Step 1 ($M_j$, $d_j$ independent of $x'$) is immediate from the global canonical form.

## 9. Deliverable 3: referee report — the three weakest points

1. **Reliance on the exact canonical form of [TZ] (Prop. 2.1), quoted rather than reproved.** The whole collapse from $\mathbb{Z}_4$-corrections to a diagonal, $\varepsilon$-linear $\Phi$ rests on the depth-$1$ part being supported on single-coordinate monomials with $\mathbb{F}_2$ coefficients, which is read off from the cited classification. I verified the statement against [L] Prop. 3.7 (and its degree bound $\lceil d/(p-1)\rceil - 1$ on depth, and Example 3.6) but did not reprove the Tao–Ziegler theorem. If (2.1) were subtly wrong — e.g. if uniqueness failed, which is not actually load-bearing, or if a wider class of depth-$1$ terms were possible, which *would* be load-bearing — Step 3 would need the fallback $\mathbb{Z}_4$-module argument sketched in the task. I assess the risk as very low (the $p=2,d=2$ case can be checked by hand by finite verification in few variables, and (2.1) is standard), but a self-contained appendix proving Cor. 2.2 directly would make the note fully self-contained.

2. **Brittleness of the exactness assumption.** Lemma 5.1 uses the representation $F = \Gamma(Q_1,\dots,Q_s)$ *exactly*, twice: for the well-definedness of $\widetilde\Gamma$ and for $\mathbb{E}|F_{x'}|^2 = 1$. The argument as written gives nothing for approximate representations ($F = \Gamma(\cdots)$ on $99\%$ of points), whereas robust versions are what several applications (e.g. stabilizer-rank-style lower bounds with analytic error) would want. A robust variant would need $\widetilde\Gamma$ to be defined by majority/averaging over fibers of $v$ and would degrade $4^{-s}$; this is a genuine limitation of scope, not an error, but the theorem statement should be read strictly.

3. **Constants and the intermediate regime are not optimized, and no matching upper bound in $k$.** The chain $4^{-s} \le 2^{-\operatorname{rank}/2}$ uses only $|c'_\alpha| \le 1$; Parseval on $\widetilde\Gamma$ would give $\sum_\alpha |c'_\alpha|^2 \le 1$ and, with more care, could improve $4s$ toward $2s$ (hence $k/2$ toward $k$) — the note does not pursue this. More substantively, for $k \ll r$ the theorem gives $\operatorname{rank}_3(F) \ge k/2$ while the only upper bound proved is $t + r$; whether $\operatorname{rank}_3(F) = \Theta(\min(r,k))$ in that regime is open here (one expects an upper bound like $O(t + k \cdot \text{something})$ is *false*, but no construction or better bound is given). The headline calibration (Cor. 7.3) only needs $k = 2r$, where the gap is a benign additive $\log_2 r$.

**Gaps flagged:** none in the main chain — every lemma above is proved in full. The two citations relied on without reproof are Prop. 2.1 ([TZ], as stated in [L] Prop. 3.7) and the elementary framework of [L] (Defs. 3.5, 3.9, 3.12; Lemma 3.8 is quoted only in remarks and is also a one-line consequence of Prop. 2.1).

## 10. Deliverable 4: final statement with explicit constants

**Theorem.** Let $t \ge 1$, $r = 2^t$, $k \ge 1$, $n = t + 2kr$, and let $F: \mathbb{F}_2^n \to \{\pm 1\}$, $F(x,y) = (-1)^{q_x(y)}$, with $q_i$ the standard rank-$2k$ quadratic on the $i$-th block of $2k$ variables. Then
$$\min\!\Big(r,\ \frac k2\Big) \;\le\; \operatorname{rank}_3(F) \;\le\; r + t,$$
i.e. $\operatorname{rank}_3(F) \ge c\min(r,k)$ with $c = \tfrac12$. For $k = 2r$: $\;r \le \operatorname{rank}_3(F) \le r + \log_2 r$, $\;n = 4r^2 + \log_2 r$, $\;\operatorname{rank}_3(F) = \Theta(\sqrt n)$, and $\operatorname{frank}_3(F) \le r^2 \le \operatorname{rank}_3(F)^2$, with the same bounds for the polynomial rank $\operatorname{rank}_3(P)$, $P = \iota(q_x(y))$. Consequently the optimal universal bound of the form $\operatorname{frank}_3 \ge g(\operatorname{rank}_3)$ satisfies $g(\rho) \le (\rho + \log_2 \rho)^2$: quadratic is the ceiling at degree $3$.
