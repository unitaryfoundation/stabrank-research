# Dual certificates for full-support sparsity, and the common-corank problem

Written 6 Sept 2026, after `15-qup2-theorem.md`. Labels: **Proved** / **Heuristic** / **Open**.

## (i) Why a new mechanism is needed

Lemma 3 of note 15 (fibres of the relation map have $\ge 2^{n-\ell'-2d}$ points) is attained, so no argument that only uses level sets of the $\mathbb Z_4$-relations can give $\Pr[g\ne0]\ge 2^{-o(s)}$; and $2^{-o(s)}$ already means a super-linear bound for the quadratic sparsity of AND. A proof must use the coefficients (the image of $R$ lies in the zero set of $\Gamma$) or a *dual certificate*: $\delta_0\notin V := \operatorname{span}\{e(Q_j)\}$ iff there is $W\perp V$ with $W(0)\ne0$. This note restricts $W$ to stabilizer states, which makes the criterion coefficient-free.

## (ii) The certificate criterion

Let $e(Q_j) = i^{a_j(x)}$, $j\le s$, with bilinear forms $B_j$ (symmetric $n\times n$ over $\mathbb F_2$, diagonal $m_j\bmod2$).

**Lemma 1 (vanishing of Gauss sums). Proved.** For a $\mathbb Z_4$-quadratic $F = m\cdot x+2q(x)$ with bilinear form $B$, the map $h\mapsto F(h)$ is a homomorphism $\operatorname{rad}B\to\{0,2\}\subset\mathbb Z_4$, and $\mathbb E_x i^{F(x)} = 0$ iff this homomorphism is nonzero. Replacing $m$ by $m+2\lambda$ ($\lambda\in\mathbb F_2^n$) multiplies the homomorphism by $(-1)^{\lambda\cdot h}$; hence, for fixed $q$ and fixed $m\bmod 2$, the set of $\lambda$ with $\mathbb E_xi^{F(x)}\ne0$ is a coset of $(\operatorname{rad}B)^\perp = \operatorname{col}B$, of size $2^{\operatorname{rk}B}$.

*Proof.* $\lvert\mathbb E i^{F}\rvert^2 = \mathbb E_h\mathbb E_x i^{F(x+h)-F(x)}$ and $F(x+h)-F(x) = F(h)+2B(x,h)$; the inner average is $[h\in\operatorname{rad}B]\,i^{F(h)}$, so $\lvert\mathbb E i^F\rvert^2 = 2^{-n}\sum_{h\in\operatorname{rad}B}(-1)^{F(h)/2}$, which is $\lvert\operatorname{rad}B\rvert 2^{-n}$ if the character is trivial and $0$ otherwise. $\square$

**Proposition 2 (dual certificate). Proved.** Let $A\subseteq\mathbb F_2^n$ be a subspace and $P$ a symmetric bilinear form on $A$. If
$$\sum_{j\le s}2^{\operatorname{rk}\big((B_j-P)\rvert_{A\times A}\big)}\ <\ \lvert A\rvert ,$$
then there is a stabilizer state $W = \mathbf 1_A\,i^{b(x)}$ (form $P$ on $A$) with $\langle W,e(Q_j)\rangle = 0$ for all $j$ and $W(0)\ne0$; hence $\delta_0\notin V$, i.e. $\operatorname{fs}(\lvert0^n\rangle)>s$ for this family.

*Proof.* Choose $b$ on $A$ with bilinear form $P$ (any diagonal is realised by the odd part of the linear coefficients). By Lemma 1 applied on $A\cong\mathbb F_2^{\dim A}$ to $F_j = (a_j-b)\rvert_A$, whose form is $(B_j-P)\rvert_A$, the linear parts $\lambda\in A^\ast$ for which $\langle W,e(Q_j)\rangle\ne0$ form a coset of size $2^{\operatorname{rk}((B_j-P)\rvert_A)}$. The union of the $s$ cosets has fewer than $\lvert A\rvert$ elements, so some $\lambda$ lies in none of them. Then $\langle W,g\rangle = 0$ for every $g\in V$, while $\langle W,\delta_0\rangle = 2^{-n}\overline{W(0)}\ne0$. $\square$

**Special cases.** $A = \mathbb F_2^n$, $P = B_1$: the flattening bound $\sum_j2^{\operatorname{rk}(B_j-B_1)}\ge2^n$ of note 14. $A$ a common totally isotropic subspace of the $B_j-B_1$, $P = B_1\rvert_A$: Proposition 3 of note 14 ($s\ge2^{\dim A}$). The new freedom is $P$ (twisting by diagonal Cliffords) together with $A$.

**Reformulation.** A representation of $\delta_0$ by $s$ full-support phases forces the forms $B_1,\dots,B_s$ to be an *anti-covering* in the rank metric: for every symmetric $P$ (on every subspace $A$), $\sum_j2^{\operatorname{rk}(B_j-P)}\ge2^{\dim A}$; in particular some $B_j$ is at rank distance $\ge\dim A-\log_2s$ from $P$. The pairs family ($B_S = \bigoplus_{i\in S}H$, $s = 2^{n/2}$) is an anti-covering: for $P = \bigoplus_{i\le n/2}H$ one gets $\sum_S2^{n-2\lvert S\rvert} = 2^n(5/4)^{n/2}$.

## (iii) The common-corank problem

**Sufficient condition.** Proposition 2 applies as soon as there is a symmetric $P$ with $\operatorname{corank}(P-B_j)\ge t := \lfloor\log_2s\rfloor+1$ for all $j$ (weighted version: $\sum_j2^{-\operatorname{corank}(P-B_j)}<1$).

**Open (common-corank problem).** Given $s$ symmetric $n\times n$ matrices over $\mathbb F_2$, is there a symmetric $P$ with $\operatorname{corank}(P-B_j)\ge t$ for all $j$ whenever $s\le n^2/(Ct^2)$?

**Heuristic.** The locus of symmetric matrices of corank $\ge t$ has codimension $t(t+1)/2$ in the $n(n+1)/2$-dimensional space of symmetric matrices (a fraction $\asymp2^{-t(t+1)/2}$ of all of them). Dimension counting for the intersection of the $s$ translates $B_j+\{\operatorname{corank}\ge t\}$ predicts a common point when $s\,t(t+1)/2<n(n+1)/2$, i.e. $s\ll n^2/\log^2s$. If true, Proposition 2 gives $\operatorname{fs}(\lvert0^n\rangle)\ge\tilde\Omega(n^2)$, a super-linear bound for the quadratic sparsity of AND. The same count for a $k$-dimensional *subspace* family ($s = 2^k$, all $2^k$ members) gives the same threshold, so subspace families are not an obvious obstruction.

**What is provable now, and why it stops at linear.** Prescribing the kernels linearises the problem: $\operatorname{corank}(P-B_j)\ge t$ iff $P\rvert_{U_j} = B_j\rvert_{U_j}$ for some $t$-dimensional $U_j$, which is $tn$ linear conditions on $P$ per $j$. With the $U_j$ in direct sum and pairwise compatible ($(B_j-B_k)(U_j,U_k) = 0$, arranged greedily) this works for $(2s-1)t\le n$, i.e. $s\approx n/(2t)$, and then $\sum_j2^{-t}<1$ gives $\operatorname{fs}_n\gtrsim n/(2\log_2 n)$, the level of Proposition 3. The gap between $tn$ (linear method) and $t(t+1)/2$ (true codimension) is exactly the gap between linear and quadratic bounds; closing it requires a nonlinear existence argument. Obstacles: the family is adversarial, so the probabilistic method over $P$ does not apply; determinantal conditions have degree $n$, so Chevalley–Warning does not apply; $s$ translates of a structured set can have empty intersection for small $s$ (two cosets of a subspace), so the question depends on the fine structure of the corank locus (a union of the subspaces $\{M: MU = 0\}$ over $t$-dimensional $U$). It may also be false for special families, which would cap this route.

## (iv) Verdict

Proposition 2 is a coefficient-free sufficient condition for $\operatorname{fs}>s$ that contains the two previous lower-bound mechanisms and whose heuristic strength is $\tilde\Omega(n^2)$, i.e. super-linear for AND. It turns the exponent question into the common-corank problem for symmetric matrices over $\mathbb F_2$. That problem is open and needs a genuinely nonlinear idea; it is the recommended next target.
