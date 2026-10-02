# Route 19: the degree / 2-adic method on supports

Agent log, 2026-09-26. Pure reasoning, no computation. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

## Plan
1. One filtration that merges "codimension of the support" and "$\pi$-adic denominator of the coefficient" ($\pi=1+i$): the $\pi$-adic degree $\deg_\pi$. Stabilizer terms, their symbols (Plücker form of the support times the principal-minor polynomial of route 10), and a weight lemma that holds *with* denominators.
2. The test-functional form: the odd-flat lemma and the pointwise parity lemma, which contain Lemma 19.1 of `12`, Prop 3.1 of `06` and the parity theorems of `12` as special cases.
3. The target: $\deg_\pi$ and symbols of $\mathbf 1_{\Lambda_2}$ (with a correction to the brief).
4. Denominator layers: how the $\tfrac12$-layer (sieve) interacts with the integral layer.
5. A counting theorem (odd cosets), tests on $K_5$, $K_6$, the $16/3$ tile and the efficiency-6 tile.
6. Barrier: why every version of the method is linear, and the Bell-pairing adversary.

Conventions: a term is $c_l s_l$, $s_l=i^{q_l}\mathbf 1_{A_l}$ with $A_l$ an affine flat of dimension $a_l$, $q_l$ a stabilizer phase; coefficients in $\mathbb Q(i)$ (route 6 Prop 1.1). Put $\kappa_l:=-v_\pi(c_l)$ (the denominator depth; $\kappa_l<0$ allowed). The sieve has $\kappa=2$.

## 1. The $\pi$-adic degree

Every $g:\mathbb F_2^n\to\mathbb Q_2(i)$ has a unique multilinear expansion $g=\sum_Sa_Sx^S$ with $a_S=\sum_{T\subseteq S}(-1)^{\lvert S\rvert-\lvert T\rvert}g(1_T)$ (integer Möbius inversion). Define
$$\deg_\pi g=\max_{a_S\ne0}\big(\lvert S\rvert-v_\pi(a_S)\big).$$
Note $v_\pi(2)=2$, so an integer coefficient $a_S$ has weight $\lvert S\rvert-2v_2(a_S)$.

**Lemma 1.1 (Proved).**
- (a) $\deg_\pi(f+g)\le\max(\deg_\pi f,\deg_\pi g)$ and $\deg_\pi(cg)=\deg_\pi g-v_\pi(c)$.
- (b) $\deg_\pi(fg)\le\deg_\pi f+\deg_\pi g$.
- (c) If $g$ is $\pi$-integral then all $a_S$ are integral and the $\mathbb F_2$-ANF of $g\bmod\pi$ is $\sum_S(a_S\bmod\pi)X^S$; hence $\deg_{\mathbb F_2}(g\bmod\pi)\le\deg_\pi g$.
- (d) For $h\ne0$, $\deg_\pi(\Delta_hg)\le\deg_\pi g-1$, where $\Delta_hg=g(\cdot+h)-g$.

*Proof.* (a) ultrametric. (b) $x^Sx^T=x^{S\cup T}$ and $\lvert S\cup T\rvert\le\lvert S\rvert+\lvert T\rvert$. (c) Möbius inversion has integer coefficients. (d) $\Delta_{e_i}x^S=x^{S\setminus i}-2x^S$ for $i\in S$ (weights drop by 1 and by 2), and $T_h-1=\sum_{\emptyset\ne J\subseteq h}\prod_{i\in J}\Delta_{e_i}$. $\square$

**Lemma 1.2 (stabilizer terms; Proved).** If $s=i^q\mathbf 1_A$ with $\operatorname{codim}A=c$, then $\deg_\pi s=c$. Hence $\deg_\pi(c_ls_l)=\operatorname{codim}A_l+\kappa_l=:w_l$, the **weight** of the term.

*Proof.* Extend $q$ to a stabilizer phase $\tilde q$ on $\mathbb F_2^n$ (complete an affine parametrisation of $A$ to coordinates). Write $\tilde q=\sum_ja_jx_j+2\sum_{j<k}b_{jk}x_jx_k$ (mod 4, constant dropped).
- $i^{x_j}=1+(i-1)x_j$ and $i^{3x_j}=1-(1+i)x_j$ have $v_\pi(i-1)=v_\pi(1+i)=1$: weight 0.
- $(-1)^{x_j}=1-2x_j$: weight $-1$.
- $(-1)^{x_jx_k}=1-2x_jx_k$: weight 0.

So $\deg_\pi i^{\tilde q}\le0$ by (b), and the constant term is 1, so $=0$.
A hyperplane indicator $[\ell(x)=\epsilon]$, $\ell=\sum_{j\in J}x_j$, equals $\tfrac12\big(1+(-1)^\epsilon\prod_{j\in J}(1-2x_j)\big)$. Its $x_j$ coefficients are $\mp1$ (weight 1), its $x^T$ coefficients for $\lvert T\rvert=t\ge2$ are $\pm2^{t-1}$ (weight $2-t\le0$). So its degree is 1, and $\mathbf 1_A$ (a product of $c$ of them) has degree $\le c$. Equality: see the symbol in Prop 1.3. $\square$

So $\deg_\pi$ is the common currency: **one unit of codimension = one factor of $\pi$ in the denominator.** The sieve $\tfrac12(1-(-1)^Q)\mathbf 1_A$ on a hyperplane has weight $1+2=3$, the same as a codimension-3 flat with integral coefficient.

### 1.1 Symbols

Let $\mathcal P_{\le m}=\{g:\deg_\pi g\le m\}$, a $\mathbb Z_{(\pi)}$-module with basis $\pi^{\lvert S\rvert-m}x^S$. The graded piece $\mathcal P_{\le m}/\mathcal P_{\le m-1}$ is an $\mathbb F_2$-space with basis the $X^S$. Identify it with the square-zero algebra
$$\Lambda=\mathbb F_2[X_1,\dots,X_n]/(X_1^2,\dots,X_n^2)$$
(in characteristic 2 this is the exterior algebra on $\mathbb F_2^n$). The **symbol** $\sigma_m(g)=\sum_S\overline{a_S\pi^{m-\lvert S\rvert}}X^S$ is additive and has kernel $\mathcal P_{\le m-1}$. Moreover $\sigma_{m-1}(\pi g)=\sigma_m(g)$. **There are no carries**: this is the point of grading by $\deg_\pi$ rather than by the valuation of values. By the proof of 1.1(b), $\sigma_{m+m'}(fg)=\sigma_m(f)\sigma_{m'}(g)$ in $\Lambda$ (overlapping monomials drop weight).

**Prop 1.3 (symbol of a stabilizer state; Proved).** With $\tilde q$ as above, let $M$ be the symmetric $\mathbb F_2$-matrix with $M_{jj}=a_j\bmod2$ and $M_{jk}=b_{jk}$. Write $A=\{\ell_1=\epsilon_1,\dots,\ell_c=\epsilon_c\}$ with linear parts $L_1,\dots,L_c\in\Lambda_1$. Then
$$\sigma_c(i^q\mathbf 1_A)=\omega_A\,P_M,\qquad\omega_A=L_1L_2\cdots L_c,\qquad P_M=\sum_S\det(M_S)\,X^S.$$
- $\omega_A\ne0$: it is the Plücker vector of the annihilator of $\mathrm{dir}A$. It does not depend on the constants $\epsilon_j$.
- $P_M$ has constant term 1, so it is a unit of $\Lambda$ and the product is nonzero. This gives $\deg_\pi=c$ exactly.

*Proof.* The symbols of the factors are $1+X_j$ (odd $a_j$), $1$ (even $a_j$), $1+X_jX_k$ ($b_{jk}=1$) and $L_j$ (hyperplanes), by the computations in 1.2. Their product in $\Lambda$ is $\omega_A\cdot\prod(1+X_j)\prod(1+X_jX_k)$. The coefficient of $X^S$ in the last product counts monomer–dimer covers of $S$ in the graph of $M$. Mod 2 this is $\det M_S$: permutations with a cycle of length $\ge3$ cancel against their inverses, and involutions remain. $\square$

This is route 10's "principal-minor symbol", now for terms on flats and with coefficients of any valuation. A decomposition $f=\sum c_ls_l$ gives:

**Theorem 1.4 (weight lemma; Proved).** $\deg_\pi f\le W:=\max_lw_l$. Let $u_l=\overline{c_l\pi^{\kappa_l}}=1$ be the residues. Then
$$\sum_{l:w_l=W}\omega_{A_l}P_{M_l}=\begin{cases}\sigma_W(f)&\text{if }\deg_\pi f=W,\\0&\text{if }\deg_\pi f<W.\end{cases}$$
*Proof.* Additivity of $\sigma_W$ on $\mathcal P_{\le W}$. $\square$

So a rank-$r$ decomposition gives, at its top weight, an **$\mathbb F_2$-linear identity in $\Lambda$ among at most $r$ "decomposable $\times$ principal-minor" elements**, whatever the denominators. The denominators only shift weights. This is the requested "$\mathbb F_2$-combination of a bounded number of pieces". Its weakness (§3, §6) is that one layer carries little information.

## 2. Test-functional form: odd flats and pointwise parity

Restrict to a flat $F$ of dimension $d$ and use any affine coordinates on $F$. The top Möbius coefficient of $g\vert_F$ is $\pm\sum_{x\in F}\chi(x)g(x)$, where $\chi$ is a $\pm1$ character of $F$. So "degree" statements are 2-adic statements about flat–Walsh sums. It is cleaner to prove them directly.

**Gauss fact (Proved; also route 6 Prop 6.1).** If $\phi=i^{p}$ is a stabilizer phase on an $a$-flat $G$, then $\Gamma=\sum_{x\in G}\phi(x)$ is $0$ or $\text{unit}\cdot\pi^{a+\rho}$ with $0\le\rho\le a$. In particular $v_\pi(\Gamma)\ge a$.
*Proof.* By the shift formula $p(z+h)-p(z)=\kappa_h+2\langle Mh,z\rangle$, so $\lvert\Gamma\rvert^2=2^a\sum_{h\in\ker M}i^{\kappa_h}$. On $\ker M$, $h\mapsto i^{\kappa_h}$ is a character, so $\lvert\Gamma\rvert^2\in\{0,2^{a+\dim\ker M}\}$. Since $\Gamma\in\mathbb Z[i]$ and $\pi$ is the only prime over 2, $\Gamma=\text{unit}\cdot\pi^{a+\rho}$. $\square$

**Lemma 2.1 (odd-flat lemma; Proved).** Let $\mathbf 1_E=\sum_lc_ls_l$, let $F$ be a flat, and let $\tau$ be a stabilizer phase on $F$ with $\nu:=v_\pi\big(\sum_{x\in E\cap F}\overline{\tau(x)}\big)<\infty$. Then some term has
$$A_l\cap F\ne\emptyset,\qquad\dim(A_l\cap F)\ \le\ \kappa_l+\nu.$$
In particular:
- (i) If $\lvert E\cap F\rvert$ is odd (take $\tau=1$ or any $\pm1$ character), some term meets $F$ in a nonempty flat of dimension $\le\kappa_l$.
- (ii) If $\lvert E\cap F\rvert\equiv2\pmod4$, some term meets $F$ in dimension $\le\kappa_l+2$.

*Proof.* $\langle\tau,\mathbf 1_E\rangle=\sum_lc_l\langle\tau,s_l\vert_F\rangle$. Each summand is $c_l$ times a Gauss sum over $A_l\cap F$, so its valuation is $\ge\dim(A_l\cap F)-\kappa_l$. Ultrametric inequality. $\square$

**Lemma 2.2 (pointwise parity; Proved).** For a point $p$ let $k(p)=\max\{\kappa_l:p\in A_l\}$ and $N(p)=\#\{l:p\in A_l,\ \kappa_l=k(p)\}$.
- If $k(p)>0$ then $N(p)$ is even.
- If $k(p)=0$ then $N(p)\equiv\mathbf 1_E(p)\pmod2$.
- If $k(p)<0$ then $p\notin E$.

*Proof.* The leading contributions $\pi^{k}c_ls_l(p)$ are units, each $\equiv1\bmod\pi$. Their sum must be $\equiv\pi^{k}\mathbf 1_E(p)\bmod\pi$. $\square$

More generally, for every test $\tau$ the terms attaining the minimal valuation of $c_l\langle\tau,s_l\rangle$ come in an even number unless that minimum equals $\nu$ (route 6's dichotomy, test by test).

**Corollary 2.3 (local $\pi$-adic shadow; Proved).** Let $\Omega_+=\bigcup_{\kappa_l>0}A_l$. Then
$$\mathbf 1_E\equiv\sum_{\kappa_l=0}\mathbf 1_{A_l}\pmod2\quad\text{on }\mathbb F_2^n\setminus\Omega_+.$$
This is route 6 Prop 3.1 made local: the denominator terms spoil the shadow only on their own supports, not globally. `12` Lemma 19.1 is the case $\Omega_+=\emptyset$. In the free types, $c_l\omega_l\equiv1$ on the free region $R_l$ forces $c_l\in\{\pm1,\pm i\}$, so all $\kappa_l=0$ and the congruence holds globally.

**Corollary 2.4 (parity theorems; Proved from 2.1).** Suppose every term meets a flat $F$ in dimension $>\kappa_l$ (or misses it). Then $\lvert E\cap F\rvert$ is even. In particular, if all terms have the common support $A=\mathrm{aff}(E)$ and $\kappa_l\le K$, then $\lvert E\cap F\rvert$ is even for **every** subflat $F\subseteq A$ with $\dim F>K$.

How this sits next to `12`:
- Thm 4.3 and Thm 6.1 (common support at rank 4, $\lvert E\rvert$ even) are equivalent, via 2.4, to the statement that those decompositions have $\kappa_l<\dim A$. The structural proofs in `12` implicitly bound the denominators.
- Lemma 8.1 (each piece of dimension $\ge3$ in a 3-term common-support region carries an even number of edges) is 2.4 with $K=2$, *provided* the three-term groups have $\kappa\le2$. That is Conjecture D below at $t=3$, **but see Example 4.2**: independent triples can have $\kappa=3$, so 2.4 alone does not reprove Lemma 8.1. The structure used there is genuinely needed.

## 3. The target $\mathbf 1_{\Lambda_2}$

**Correction to the brief (Proved).** On the even-weight subspace $V$, $e_2(x)\bmod2=\binom{\lvert x\rvert}2\bmod2=[\lvert x\rvert\equiv2\bmod4]$. This equals $\mathbf 1_{\Lambda_2}$ only for $n\le5$; for $n\ge6$ it also contains the weights $6,10,\dots$. In fact
$$\mathbf 1_{\Lambda_2}\bmod2=\sum_{\lvert S\rvert\equiv2,3\ (4)}X^S\qquad(\text{ANF coefficient }\binom{\lvert S\rvert}2\bmod2),$$
so $\deg_{\mathbb F_2}\mathbf 1_{\Lambda_2}\ge n-2$ on $\mathbb F_2^n$, and likewise on $V$. The junk points of the sieve (the $1_S$ of `04`) are exactly this discrepancy.

**$\pi$-adic profile (Proved).** The Möbius coefficients are $a_S=(-1)^{\lvert S\rvert}\binom{\lvert S\rvert}2$, so the weight of $\lvert S\rvert=s$ is $\beta(s)=s-2v_2\binom s2$:

| $s$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\beta(s)$ | 2 | 3 | 2 | 3 | 6 | 7 | 4 | 5 | 10 | 11 | 10 | 10 |

Hence $\deg_\pi\mathbf 1_{\Lambda_2}=\max_{s\le n}\beta(s)=n-O(1)$ ($=n$ for $n\equiv2,3\bmod4$). The symbol in weight $m$ is $\sum_{\beta(s)=m}e_s(X)$, where $e_s$ is the elementary symmetric element of $\Lambda$. The top symbol for $n\equiv2,3\pmod4$ is the single monomial $X^{[n]}$, and a single point term $\delta_p$ ($\omega=X^{[n]}$, weight $n$) produces it. **The degree is always "paid" by one high-codimension junk term**, which is why the brief says degree alone is useless. The content must be in counting (§5).

## 4. Denominator layers

Split the terms into layers $\mathcal L_k=\{l:\kappa_l=k\}$. The layers interact in two ways, both proved above.
- **Pointwise (2.2):** at every point the deepest layer present occurs an even number of times, unless it is layer 0. The sieve is the prototype: layer 2, two terms, the same support.
- **Weight (1.4, 2.1):** a layer-$k$ term on a flat of codimension $c$ competes with layer-0 terms of codimension $c+k$. Denominators buy "virtual codimension" without shrinking the support. This is exactly how the sieve (weight 3 on a hyperplane of $V$) and the junk point (weight $n$) share the work.

The counting in §5 needs to control $\kappa_l$, so the question is how deep the layers can be.

**Prop 4.1 (Proved).**
- (a) In a minimal decomposition, $\kappa_l\le v_\pi(\Delta)\le r\log_2r$, where $\Delta$ is a nonzero $r\times r$ minor (Cramer as in route 6 Prop 1.1, and $N(\Delta)\le r^r$).
- (b) Let $t$ full-support phases on a flat, pairwise non-proportional, be combined with coefficients of minimal valuation $-\kappa$ into a $\pi$-integral function. Then the number of coefficients of valuation exactly $-\kappa$ is even (pointwise parity).
- (c) For $t=2$, $\kappa\le2$.

*Proof of (c).* We need $u_1\phi_1+u_2\phi_2\equiv0\bmod\pi^3$ with unit $u_1,u_2$. Dividing by $u_1\phi_1$ gives $1+u\psi(x)\equiv0\bmod\pi^3$ for all $x$, with $\psi$ unit-valued in $\{\pm1,\pm i\}$. So $\psi(x)\equiv-u^{-1}\bmod\pi^3$. Distinct elements of $\{\pm1,\pm i\}$ differ by elements of valuation $1$ or $2$, so $\psi$ is constant, i.e. $\phi_2\propto\phi_1$. $\square$

**Example 4.2 ($\kappa=3$ with three independent terms; hand check).** On $\mathbb F_2^2$ take $\phi_1=1$, $\phi_2=(-1)^{x_1}$, $\phi_3=i^{x_1}(-1)^{x_1x_2}$, with coefficients $1,\ i,\ -\pi$:
- at $x_1=0$: $1+i-\pi=0$;
- at $(1,0)$: $1-i-\pi i=2-2i$, of valuation 3;
- at $(1,1)$: $1-i+\pi i=0$.

The three vectors are linearly independent (coordinates $00,10,11$ force the coefficients to vanish). So $\pi^{-3}(\phi_1+i\phi_2-\pi\phi_3)$ is a unit multiple of $\delta_{(1,0)}$ with $\kappa=3$, $t=3$. The target has rank 1, so this is not minimal. Still, **independence alone does not keep three-term groups at $\kappa\le2$.**

**Conjecture D (denominator bound).** In a *minimal* decomposition of a $\{0,1\}$-vector, $\kappa_l\le2\log_2r+O(1)$. The shape $2\log_2r$ comes from the (non-minimal) Fourier identity $\delta_0=2^{-m}\sum_u(-1)^{u\cdot x}$, where $r=2^m$ and $\kappa=2m$. I know of no minimal decomposition of any $\mathbf 1_E$ with $\kappa>2$; all constructions in phase 1 have $\kappa\in\{0,2\}$. Even the weaker "$\kappa_l\le K$ for optimal decompositions of $D^n_2$, $K$ absolute" is open. It is the hypothesis under which §5 bites hardest.

## 5. A counting theorem: odd cosets

Lemma 2.1 is a "some term" statement. To count, apply it to all cosets of one subspace $U$, chosen so that each term can "resolve" (in the sense of 2.1(i)) at most one coset, or none.

**Theorem 5.1 (odd-coset theorem; Proved).** Let $\mathbf 1_E=\sum_{l\le r}c_ls_l$ with $a_l=\dim A_l$ and $\kappa_l=-v_\pi(c_l)$. Put
$$H=\{l:a_l\le\kappa_l\}\quad(\text{"junk-like" terms}),\qquad\mu_l=\begin{cases}a_l&l\in H,\\\max(\kappa_l+1,0)&l\notin H,\end{cases}\qquad\mu=\sum_l\mu_l.$$
Then there is a subspace $U$ with $\dim U\le\mu$ such that every coset $F$ of $U$ with $\lvert E\cap F\rvert$ odd contains the whole support $A_l$ of some $l\in H$. Consequently
$$\lvert H\rvert\ \ge\ \#\{\text{cosets }F\text{ of }U:\lvert E\cap F\rvert\text{ odd}\}.$$

*Proof.*
- For $l\notin H$ choose $W_l\subseteq\mathrm{dir}A_l$ of dimension $\mu_l\le a_l$. For $l\in H$ put $W_l=\mathrm{dir}A_l$. Let $U=\sum_lW_l$.
- Let $F$ be an odd coset. By 2.1(i) some $l$ has $\emptyset\ne A_l\cap F$ and $\dim(A_l\cap F)\le\kappa_l$.
- If $z\in A_l\cap F$ then $z+W_l\subseteq A_l\cap F$, because $W_l\subseteq\mathrm{dir}A_l\cap U$. So $\dim(A_l\cap F)\ge\mu_l$, which excludes $l\notin H$ (there $\mu_l=\kappa_l+1$, or $\kappa_l<0$).
- So $l\in H$, and then $A_l$ lies in a single coset of $U$, which is $F$. Distinct odd cosets need distinct such $l$. $\square$

**Lemma 5.2 (odd cosets of $\Lambda_2$; Proved).** For every subspace $U\le\mathbb F_2^n$ of dimension $u$, the number of cosets of $U$ containing an odd number of weight-2 points is at least $\binom{n-u}2-u(n-1)$.

*Proof.* In $Q=\mathbb F_2^n/U$ the images $\bar e_i$ span $Q$, which has dimension $n-u$. Choose $I\subseteq[n]$, $\lvert I\rvert=n-u$, with $\{\bar e_i\}_{i\in I}$ a basis, and let $O=[n]\setminus I$.
- The $\binom{n-u}2$ sums $\bar e_i+\bar e_j$ with $i,j\in I$ are pairwise distinct and nonzero.
- Edges touching $O$ number at most $u(n-1)$, and each lies in one coset.
- So at least $\binom{n-u}2-u(n-1)$ cosets contain exactly one edge. $\square$

**Corollary 5.3 (Proved).** Every decomposition of $D^n_2$ satisfies
$$\lvert H\rvert\ \ge\ \binom{n-\mu}2-\mu(n-1).$$
In particular, if $\lvert H\rvert=o(n^2)$ then $\mu\ge(2-\sqrt3)n-o(n)\approx0.268\,n$. Here $(1-t)^2/2\le t$ gives $t\ge2-\sqrt3$. Two readings:
- Under Conjecture D, or any bound $\kappa_l\le K$, $\mu\le(K+1)r$. So either $r\ge(2-\sqrt3)n/(K+1)-o(n)$, or there are $\Omega(n^2)$ junk-like terms (supports of dimension $\le K$).
- Unconditionally: a decomposition with $o(n^2)$ junk-like terms has total "denominator-plus-one" mass $\sum_{l\notin H}(\kappa_l+1)\ge0.268n-\sum_{l\in H}a_l$. Big supports are useless unless they carry denominators, or unless there are linearly many of them.

This is new relative to covering (route 6 Prop 4.1). Covering cannot stop a few huge supports from covering every edge; Theorem 5.1 can, because a huge support with $\kappa=0$ never meets an odd coset in a point.

### 5.1 Tests on the known decompositions (all hand checks)

**$K_5$ sieve (weight lemma, symbol level).** Use coordinates $y\in\mathbb F_2^4$ on $V_5$, $x=\sum y_i(e_i+e_5)$, so $\lvert x\rvert=\lvert y\rvert+(\lvert y\rvert\bmod2)$ and $E=\{\lvert y\rvert\in\{1,2\}\}$.
- Möbius coefficients: $a_s=(-1)^s\big(\binom s2-s\big)=1,-1,0,2$ for $s=1..4$. Weights: $1,2,-\infty,2$. So $\deg_\pi\mathbf 1_{K_5}=2$ and $\sigma_2=e_2+e_4$.
- Sieve $\tfrac12\mathbf 1-\tfrac12(-1)^Q$: both terms have weight $0+2=2$. In $y$-coordinates $Q=\mathbf 1_E\bmod2=e_1+e_2$ (ANF $1,1,0,0$), so $M=J-I$ on 4 points. $\det(J-I)_S$ counts perfect matchings of $K_s$ mod 2, which is 1 exactly for even $s$, so $P_M=1+e_2+e_4$.
- Theorem 1.4: $1+(1+e_2+e_4)=e_2+e_4=\sigma_2$. **Matches.**

**$K_6$ sieve plus junk point.** The hull is $V_6$ ($d=5$) and $\lvert E\rvert=15$ is odd, so 2.1(i) with $F=V_6$ requires a term with $\dim(A_l\cap F)\le\kappa_l$. The sieve terms have $5>2$, so a junk-like term is needed. The point $\delta_{1_S}$ ($a=0$, $\kappa=0$) is it. Top weights: sieve 2, point 5, $\deg_\pi=5$. Consistent.

**$16/3$ tile** ($K_6(S)$ plus the pendant edge $67$ in $\mathbb F_2^7$, terms: sieve pair on $V_6$ with $\kappa=2$, and the line $\{1_S,e_6+e_7\}$ with $\kappa=0$). $H=\emptyset$, so Theorem 5.1 predicts **no odd cosets** for its $U$.
- Take the same $W=\langle e_1+e_2,e_3+e_4,e_5+e_6\rangle$ for both sieve terms, and $\langle1_S+e_6+e_7\rangle$ for the line. Since $1_S\in W$, $U=\langle e_1+e_2,e_3+e_4,e_5+e_6,e_6+e_7\rangle$.
- The classes mod $U$ are $\{1,2\},\{3,4\},\{5,6,7\}$.
- Edge counts per coset: $U$ itself holds $12,34,56,67$ (4); the $a$–$b$, $a$–$c$ and $b$–$c$ cosets hold $4,4,4$ ($7$ is adjacent only to $6$). All even. **Consistent.**
- Also $F=V_6$ (15 edges, odd) is resolved by the line, which meets $V_6$ in the point $1_S$.

**Efficiency-6 tile and the $S(2,6,n)$ design construction.**
- For a single tile $H=\emptyset$ and $\lvert E\rvert=30$ is even: consistent.
- For the global decomposition of $D^n_2$, apply 2.1(i) to $F=V$ (even weights), which is odd iff $\binom n2$ is odd. Sieve supports meet $V$ in dimension $5>2$, and junk lines $\{1_{S_1},1_{S_2}\}\subseteq V$ in dimension $1>0$. So an odd $\binom n2$ forces a junk-like term (a point).
- With $b=n(n-1)/30$ blocks, $\binom n2=15b$ is odd iff $b$ is odd. That is exactly when one block is left unpaired and must use the $K_6$ sieve plus a **junk point**.
- So the lemma *predicts* the leftover point term of the design construction. **Consistent**, and a nontrivial check of the parity mechanism.
- For Theorem 5.1 itself, all $W_l$ can be chosen inside $V$ (every direction used is even), so $U\le V$. The theorem then asserts that every odd coset of $U$ inside $V$ contains the leftover point. This is consistent, but I did not enumerate the cosets for a concrete design.

**Pointwise parity (2.2) on the efficiency-6 tile.** At $0$ both sieve pairs are present (depth 2, four terms, even). At a junk point $1_{S_1}$: one sieve pair (depth 2, even), plus the line (depth 0, ignored because $k(p)=2$). Consistent.

## 6. Barriers: the method is linear

**6.1 One layer is one term (Proved, §3).** For $n\equiv2,3\pmod4$ the top symbol of $\mathbf 1_{\Lambda_2}$ is $X^{[n]}$, which one point term produces. Lower layers are not usable on their own: a term of weight $w$ contributes to every weight $\le w$ with an uncontrolled tail, so layer-by-layer symbol ranks do not add.

**6.2 Without a denominator bound, the incidence content of §2 is empty (Proved).** Consider the fake configuration: two terms, both with support $\mathbb F_2^n$ and $\kappa=n$.
- 2.2 holds at every point: depth $n$, two terms, even.
- 2.1(i) holds for every $F$: $\dim(A\cap F)=\dim F\le n=\kappa$.

So any argument using only the data $(A_l,\kappa_l)$ through 2.1–2.2 needs an a priori bound on $\kappa_l$. Cramer gives only $\kappa_l\le r\log_2r$ (Prop 4.1a). Then $\mu\le r(r\log_2r+1)$, and Cor 5.3 yields only $r\ge\min\big(c\,n^2,\ \sqrt{n/\log n}\,\big)$ for minimal decompositions. This is unconditional but far below $\lceil(n-1)/2\rceil$.

**6.3 The odd-coset method stops at slope $\le1/2$, and the adversary is the Bell pairing (Proved).** Let $U_{\rm pair}=\langle e_1+e_2,e_3+e_4,\dots\rangle$ ($\dim n/2$). Its cosets hold these edges:
- $U_{\rm pair}$ itself: the $n/2$ pair edges;
- $e_i+e_j+U_{\rm pair}$, with $i,j$ in different pairs: exactly the 4 edges between those two pairs;
- all other cosets: no edges.

A coset of any $U\supseteq U_{\rm pair}$ is a union of these, so it is odd only if it contains $U_{\rm pair}$ (and $n/2$ is odd). **At most one odd coset.**
- $n/2$ terms with $\kappa=0$, each having $e_{2k-1}+e_{2k}$ in its direction (a matched/Bell-type family), produce such a $U$ with $\mu=n/2$.
- So Theorem 5.1 can never force more than $\mu\ge n/2+O(1)$, hence at most $r\ge n/(2(K+1))+O(1)$ under $\kappa\le K$.
- This is the same adversary as the one-term-per-step cap in the brief and route 2's matched terms, now appearing as a linear-algebra fact: **pairing collapses the odd cosets.**

**6.4 All flats instead of one coset family (Sketch).** The general adversary strategy for 2.1(i) is:
1. choose $D<(2-\sqrt3)n$;
2. put into $U$ ($\dim U\le D$) a $(\kappa_l+1)$-subspace of every term with $a_l\le n-D+K$ (only those can meet a $D$-flat in dimension $\le K$);
3. pick an odd coset (Lemma 5.2).

It succeeds iff $\#\{l:a_l\le n-D+K\}\le D/(K+1)$. The terms that defeat it can be the same for every $D$, so the resulting bound is again linear: $\#\{l:a_l\le0.74n+K\}\ge0.26n/(K+1)$. A super-linear bound from odd flats would need, for different $D$, **disjoint** sets of dangerous terms. I see no mechanism forcing that, and small supports are dangerous for every $D$ simultaneously.

**Reading.** The degree method, made denominator-proof by the $\deg_\pi$ grading, is a family of *ultrametric* ("some term is 2-adically as large as the target") constraints, one per test flat. Such constraints give hitting-set bounds. The hitting sets are linear because a single subspace of dimension $\Theta(n)$ built from the terms' directions (Bell pairing) kills all the parity. Counting beyond linear would need an **archimedean** input, i.e. the sizes of the coefficients, not only their 2-adic valuations. That is amplitude accounting again (route 6 Cap 6.3).

## Summary

**Right invariant: the $\pi$-adic degree** $\deg_\pi g=\max_S(\lvert S\rvert-v_\pi(a_S))$ over the integer-Möbius expansion ($\pi=1+i$). It merges codimension and denominators: the term $c\,i^q\mathbf 1_A$ has weight $\operatorname{codim}A-v_\pi(c)$. The graded pieces form the square-zero (exterior) algebra $\Lambda$ over $\mathbb F_2$ with no carries, so **denominators are handled exactly**.

**Proved.**
- 1.2–1.3: a stabilizer term has symbol $\omega_A\cdot P_M$ (Plücker vector of the support times the principal-minor polynomial; this includes route 10's symbol).
- 1.4, weight lemma: $\deg_\pi f\le\max_l(\operatorname{codim}A_l+\kappa_l)$. At top weight, the $\le r$ top symbols sum in $\Lambda$ to the target's symbol, or to 0. This is the requested "$\mathbb F_2$-combination of $\le r$ low-complexity pieces", valid with denominators.
- 2.1, odd-flat lemma: if $\lvert E\cap F\rvert$ is odd (resp. $\equiv2\bmod4$), some term meets $F$ in a nonempty flat of dimension $\le\kappa_l$ (resp. $\le\kappa_l+2$). General stabilizer tests are allowed.
- 2.2–2.3, pointwise parity and local shadow: $\mathbf 1_E\equiv\sum_{\kappa_l=0}\mathbf 1_{A_l}\pmod2$ off the denominator supports. This contains `12` Lemma 19.1 and route 6 Prop 3.1. Cor 2.4 gives the parity theorems of `12` modulo denominator bounds.
- §3, correction: $\mathbf 1_{\Lambda_2}$ is **not** $e_2\bmod2$ on $V$ for $n\ge6$; $\deg_{\mathbb F_2}\ge n-2$ and $\deg_\pi=n-O(1)$, with a profile table. The top symbol is paid by one junk point.
- 4.1: parity of the leading layer; $\kappa\le2$ for two-term groups; Cramer $\kappa\le r\log_2r$. **Example 4.2:** three independent phases with $\kappa=3$.
- **Thm 5.1 + Lemma 5.2 (odd-coset theorem):** every decomposition of $D^n_2$ has $\#\{l:\dim A_l\le\kappa_l\}\ge\binom{n-\mu}2-\mu(n-1)$, with $\mu=\sum_l\min(\kappa_l+1,\dim A_l)$. So either $\Omega(n^2)$ junk-like terms, or $\mu\ge(2-\sqrt3)n-o(n)$: big integral supports are useless unless linearly many.
- §5.1 tests: $K_5$ symbol identity matches exactly ($e_2+e_4$). The $K_6$ junk point, the $16/3$ tile (no odd cosets) and the efficiency-6 tile are all allowed. The lemma *predicts* the extra junk point of the design construction exactly when $\binom n2$ is odd.

**Barriers (Proved).**
- 6.1: one layer equals one term.
- 6.2: without a denominator bound the incidence content is empty (a two-term fake).
- 6.3: the odd-coset method is capped at $\mu\ge n/2+O(1)$, i.e. slope $\le1/(2(K+1))$. The adversary is the Bell pairing subspace, which leaves at most one odd coset.
- 6.4 (Sketch): odd flats in general give only linear bounds, since small supports are dangerous for all dimensions at once.

**Conjecture D:** minimal decompositions of $\{0,1\}$-vectors have $\kappa_l\le2\log_2r+O(1)$; all known ones have $\kappa\le2$.

**Verdict:** the degree/2-adic method is a clean, denominator-proof bookkeeping device. It unifies the phase-1 parity facts and is good for small-case exclusions (via Cor 2.4 and Thm 5.1). As a lower-bound method for $\chi(D^n_2)$ it is ultrametric, hence a hitting-set bound, hence linear. Beating $n/2$ needs archimedean (coefficient-size) information.

**Next step:** use Cor 2.4 and Thm 5.1 as fast filters in the remaining $n=7$ sub-case (four flats of dimension 3–5, $\kappa\in\{0,2\}$ by Conj D at $t\le4$). Separately, prove Conj D for $t\le4$ minimal groups, which would reprove `12` Thm 4.3/6.1 in one line.

