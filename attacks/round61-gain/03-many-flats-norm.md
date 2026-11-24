# Round 61 line 03: norm and uncertainty bounds using all units at once

**Status:** done. **GAIN not proved, $G\to\infty$ not proved.** Outcome is a barrier plus one open door. PROVED, NORM-BASED: every location-free scalar certificate (peak, full-support fidelity, full-support and Clifford extent, Walsh $\ell^1$), alone or through tensor powers, $S_m$-symmetrization, translations or the isolating flats, certifies a gain of at most $2$; every modulus-profile scalar at most $O(\log m)$ (gain $\le1$ for $m$ a power of 2). PROVED: location-sensitive leverage pinned at its maximum is membership, so S39063-type circularity applies to it. OPEN: the unpinned multi-point leverage law SOFT-LEV$_\eta$ (S39984), which implies GAIN$_\eta$ and is open even with no gain. Cards S39980–S39984 in `cards-03/`.

## 0 Inputs read

- `attacks/round61-gain/00-brief.md` (all).
- Ledger cards in full: S2300, S2301, S2302, S2303, S4460, S4483, S4484, S39061, S39063. INDEX rows S4458–S4500 and S38982–S39261.
- `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` (all: Lemmas 1.1–1.3, 2.1, Theorems 2.2, 3.1, 4.1, 5.1, Proposition 5.2, §6, §7).
- `writeup/qup2.tex` (all).
- Round 60: `README.md`, `06-referee-01.md`, `cards-06/S39600-...`, `cards-06/S39601-...`.
- `attacks/round39-fullsupport/README.md`.
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`. No code, no numerics, no 2-adic depth.

**Notation.** $\mathcal P_m$ = the $\mathbb Z_4$-quadratic phases $i^{a(x)}$ on $\mathbb F_2^m$ (all of modulus 1). $\mathrm{fs}(g)$ = least $s$ with $g\in\mathrm{span}$ of $s$ phases. $Q(c)=\mathrm{fs}(\delta_0^{(c)})$, $\delta^{(c)}_0$ the point indicator on $c$ bits; $\delta^{(c)}\otimes\mathbf 1$ is its pullback to $\mathbb F_2^m$ ($c\le m$), and $\mathrm{fs}(\delta^{(c)}\otimes\mathbf 1)=Q(c)$ (restriction one way, ignoring coordinates the other). $\mathbb E$ is the uniform average, $\|g\|_2^2=\mathbb E|g|^2$. Units $e_1,\dots,e_m$; $W=W_m=\sum_i\delta_{e_i}$. Isolating hyperplanes $H_i=\{x:\sum_{j\ne i}x_j=0\}$: $H_i\ni0,e_i$ and $H_i\cap\mathrm{supp}W=\{e_i\}$.

Scalars used (each is defined for every $n$ and every $g\ne0$ on $\mathbb F_2^n$):
- peak $P(g)=\|g\|_\infty^2/\mathbb E|g|^2$ (the constant of S2303(2); $\sup_xK_V(x)$ of S4460);
- full-support fidelity $F_{\rm fs}(g)=\max_{\varphi\in\mathcal P_n}|\mathbb E\bar\varphi g|^2/\mathbb E|g|^2$;
- full-support extent $\Lambda_{\rm fs}(g)=\min\{\sum|c_j|:g=\sum c_j\varphi_j,\ \varphi_j\in\mathcal P_n\}$ and $R_{\rm fs}=\Lambda_{\rm fs}^2/\mathbb E|g|^2$;
- Clifford extent ratio $R_C(g)=\Lambda_C(D_g)^2/\mathbb E|g|^2$, $D_g=\mathrm{diag}(g)$ (the quantity S2302 bounds by $\mathcal B(s)$);
- Walsh ratio $R_{\rm W}(g)=(\sum_z|\hat g(z)|)^2/\mathbb E|g|^2$, $g=\sum_z\hat g(z)(-1)^{z\cdot x}$.

A **scalar certificate** is a pair $(R,\beta)$ with $R(g)\le\beta(\mathrm{fs}(g))$ for all $g$ in some class containing $W_m$; it certifies $\mathrm{fs}(W_m)\ge\min\{s:\beta(s)\ge R(W_m)\}$. Its best version uses the true envelope $\beta^*_R(s)=\sup\{R(h):\mathrm{fs}(h)\le s\}$, sup over the class. S2303 is $(P,\mathcal B)$ and $(R_C,\mathcal B)$ over all functions.

<!-- END-0 -->

## 1 Claims

### 1.1 The norm profile of $W_m$ against points (PROVED, NORM-BASED; card S39980)

**Claim 1.** For $m\ge1$ and $1\le c\le m$:
- (a) $P(W_m)=2^m/m$ and $P(\delta^{(c)}\otimes\mathbf 1)=2^c$.
- (b) $F_{\rm fs}(W_m)=m2^{-m}$ and $F_{\rm fs}(\delta^{(c)}\otimes\mathbf 1)=2^{-c}$.
- (c) $\Lambda_{\rm fs}(W_m)\le\sum_z|\hat W(z)|=\mathbb E|S_m|\le\sqrt m$, where $S_m$ is a sum of $m$ independent uniform signs. Hence $R_{\rm W}(W_m)\le2^m$ and $R_C(W_m)\le R_{\rm fs}(W_m)\le2^m$.
- (d) $\Lambda_C(D_{\delta^{(m)}})=\Lambda_{\rm fs}(\delta^{(m)})=1$, so $R_C(\delta^{(m)})=R_{\rm fs}(\delta^{(m)})=R_{\rm W}(\delta^{(m)})=2^m$.

So in every scalar of the list, $W_m$ is no larger than a point: on $\lceil m-\log_2m\rceil$ bits for $P$ and $1/F_{\rm fs}$, on $m$ bits for $R_{\rm fs},R_C,R_{\rm W}$.

*Proof.* (a) $\|W\|_\infty=1$, $\mathbb E|W|^2=m2^{-m}$; $\|\delta^{(c)}\otimes\mathbf 1\|_\infty=1$, mean square $2^{-c}$.
(b) $|\mathbb E\bar\varphi W|=2^{-m}|\sum_i\bar\varphi(e_i)|\le m2^{-m}$ with equality at $\varphi=1$; divide $m^24^{-m}$ by $m2^{-m}$. For the point, $|\mathbb E\bar\varphi\,(\delta^{(c)}\otimes\mathbf1)|\le2^{-c}$, equality at $\varphi=1$; divide $4^{-c}$ by $2^{-c}$.
(c) $\hat W(z)=\mathbb E_xW(x)(-1)^{z\cdot x}=2^{-m}\sum_i(-1)^{z_i}=2^{-m}(m-2|z|)$. Characters are phases, so $\Lambda_{\rm fs}(W)\le\sum_z|\hat W(z)|=\mathbb E_z|m-2|z||=\mathbb E|S_m|\le(\mathbb ES_m^2)^{1/2}=\sqrt m$. Then $R_{\rm W}(W),R_{\rm fs}(W)\le m/(m2^{-m})=2^m$. Every $\varphi\in\mathcal P_m$ gives a diagonal Clifford $D_\varphi$ (S2303 Description), so a phase decomposition of $W$ is a Clifford decomposition of $D_W$ with the same coefficients: $\Lambda_C(D_W)\le\Lambda_{\rm fs}(W)$.
(d) $\delta^{(m)}=2^{-m}\sum_z(-1)^{z\cdot x}$ gives $\Lambda_{\rm fs},\sum|\hat\delta|\le1$; and $\Lambda_C(D_\delta)\ge\|D_\delta\|_{\rm op}=1$ (triangle inequality, $\|C\|_{\rm op}=1$), while $\Lambda_C\le\Lambda_{\rm fs}$ and $\Lambda_{\rm fs}(g)\ge\|g\|_\infty$ by the triangle inequality. Mean square $2^{-m}$. $\square$

Remark. (c) is the precise sense of "the ball is weaker than a point" for Sinha–Lovitz. Their proof bounds $R_C$; the peak $P$ is the shadow they read off ($\|g\|_\infty\le\Lambda_C$). On $W_m$ the shadow is $\log_2m$ bits below a point on $m$ bits, and $R_C$ itself is at most the value of a point on $m$ bits. Neither exceeds a point.

### 1.2 Scalar-certificate barrier (PROVED, NORM-BASED; card S39981)

**Lemma 2 (domination).** Let $(R,\beta)$ be a scalar certificate valid on a class $\mathcal C$ (so $R(h)\le\beta(\mathrm{fs}(h))$ for $h\in\mathcal C$). If some $h\in\mathcal C$ has $R(h)\ge R(W_m)$, then the certified bound $\min\{s:\beta(s)\ge R(W_m)\}$ is at most $\mathrm{fs}(h)$. In particular every scalar certificate certifies at most $\min\{\mathrm{fs}(h):h\in\mathcal C,\ R(h)\ge R(W_m)\}\le\mathrm{fs}(W_m)$, whatever $\beta$ is (Sinha–Lovitz's $\mathcal B$, any improvement of it, or the true envelope).

*Proof.* $\beta(\mathrm{fs}(h))\ge R(h)\ge R(W_m)$, so $s=\mathrm{fs}(h)$ is admissible in the minimum. $\square$

**Theorem 3 (cap).** For the class of all functions (any $n$, or only $n=m$), the best certificate of each scalar of Claim 1 certifies at most:
- $P$ and $1/F_{\rm fs}$: $Q(\lceil m-\log_2m\rceil)\le Q(m-1)$ for $m\ge2$. Certified gain $\le1$.
- $R_{\rm fs}$, $R_C$, $R_{\rm W}$: $Q(m)\le2Q(m-1)$. Certified gain $\le2$.

For the class of $S_m$-symmetric functions and for the class of functions supported on the odd coset $O$ (witnesses $\delta^{(m)}_0$, resp. its translate $\delta_{e_1}$), every one of the five scalars is capped at $Q(m)$, gain $\le2$. Gain $\le2$ (cap $Q(m)$) also holds for every certificate built from these scalars by:
- (i) **tensor powers**: from $\mathrm{fs}(W^{\otimes k})\ge s_k$ and $\mathrm{fs}(W^{\otimes k})\le\mathrm{fs}(W)^k$ one certifies $\mathrm{fs}(W)\ge s_k^{1/k}$, and $s_k^{1/k}\le Q(mk)^{1/k}\le Q(m)$;
- (ii) **isolating flats, location-free**: any function $\Psi$ of the vector $(R(g|_{H_i}))_{i\le m}$ for the fixed hyperplanes $H_i$ of §0 (or for families chosen freely by the certificate), with $R$ translation invariant;
- (iii) translations $g\mapsto g(\cdot+p)$ and multiplication by phases.

*Proof.* By Lemma 2 it suffices to exhibit $h$ in the class with $R(h)\ge R(\cdot)$ of the certified object.
- $P$, $1/F_{\rm fs}$: $h=\delta^{(c)}\otimes\mathbf 1$ with $c=\lceil m-\log_2m\rceil$ has $2^c\ge2^m/m$ by Claim 1(a),(b), and $\mathrm{fs}(h)=Q(c)$. For $m\ge2$, $c\le m-1$; $Q$ is nondecreasing (S4483).
- $R_{\rm fs},R_C,R_{\rm W}$: $h=\delta^{(m)}$, Claim 1(c),(d). $Q(m)\le Q(1)Q(m-1)=2Q(m-1)$ (product of the two decompositions; a product of phases is a phase).
- Symmetric and odd-coset classes: $\delta^{(m)}_0$ is symmetric, $\delta_{e_1}$ is supported on $O$; both cost $Q(m)$ and have $P=2^m$, $1/F_{\rm fs}=2^m$ and, by translation invariance, the extent values of Claim 1(d).
- Translation invariance: $\varphi(x+p)=\varphi(p)\varphi(x)(-1)^{B_\varphi(p,x)}$ is again a phase, so $\mathrm{fs},\Lambda_{\rm fs},P,F_{\rm fs},\sum|\hat g|$ are translation invariant; $D_{g(\cdot+p)}=X^pD_gX^p$, so $\Lambda_C$ is too. Multiplication by a phase $\psi$ maps $\mathcal P_n$ onto itself (up to constants), and $D_{\psi g}=D_\psi D_g$ with $D_\psi$ Clifford, so $\mathrm{fs}$, $\Lambda_{\rm fs}$, $\Lambda_C$, $P$, $F_{\rm fs}$ are invariant ($R_{\rm W}$ is not needed here).
- (i): $P,F_{\rm fs},\mathbb E|\cdot|^2$ are multiplicative and $\Lambda_{\rm fs},\Lambda_C,\sum|\hat\cdot|$ submultiplicative under $\otimes$ (tensor products of phases are phases, of Cliffords Cliffords, of characters characters). So $R(W^{\otimes k})\le R(W)^k\le2^{mk}\le R(\delta^{(mk)})$ for the three extent ratios, and $P(W^{\otimes k})=(2^m/m)^k\le2^{mk}$; Lemma 2 gives $s_k\le Q(mk)$, and $Q(mk)\le Q(m)^k$ by products.
- (ii): $W|_{H_i}=\delta_{e_i}$ on $H_i\cong\mathbb F_2^{m-1}$, a translate of $\delta_0$ on $H_i$. Take $h=\delta^{(m)}_0$: every $H_i$ contains $0$, so $h|_{H_i}=\delta_0$ on $H_i$, and by translation invariance the vectors $(R(W|_{H_i}))_i$ and $(R(h|_{H_i}))_i$ coincide. Cost $Q(m)$. $\square$

**Theorem 3$'$ (every modulus-profile scalar; PROVED, NORM-BASED).** Let $R(g)$ depend only on the multiset $\{|g(x)|\}_{x}$ (with $n$ fixed $=m$), e.g. $P$, $\ell^p/\ell^q$ ratios, inverse participation $(\mathbb E|g|^2)^2/\mathbb E|g|^4$, support size, top-$k$ mass. Then the best $R$-certificate (any envelope) certifies $\mathrm{fs}(W_m)\ge s$ with $s\le\sum_j Q(m-k_j)$, where $m=\sum_j2^{k_j}$ is the binary expansion. Hence $s\le Q(m-\log_2m)\le Q(m-1)$ if $m$ is a power of $2$ (gain $\le1$), and $s\le\lceil\log_2(m+1)\rceil\,Q(m)\le2\lceil\log_2(m+1)\rceil\,Q(m-1)$ always (gain $O(\log m)$).

*Proof.* Choose pairwise disjoint affine flats $A_j\subseteq\mathbb F_2^m$ of dimension $k_j$ (read $x$ as an integer in $[0,2^m)$, most significant bit first; with $k_1>k_2>\cdots$, the consecutive intervals of lengths $2^{k_1},2^{k_2},\dots$ starting at $0$ are dyadic-aligned, hence subcubes, and $\sum_j2^{k_j}=m\le2^m$). Then $h=\mathbf 1_{\cup A_j}$ has the same modulus multiset as $W_m$ ($m$ ones, zeros elsewhere), so $R(h)=R(W_m)$, and $\mathrm{fs}(h)\le\sum_jQ(m-k_j)$ by S4483. Apply Lemma 2. The number of binary digits is $\le\lceil\log_2(m+1)\rceil$ and $Q(m-k_j)\le Q(m)\le2Q(m-1)$. $\square$

This is the norm version of S39401 (support size is the AND case): **no functional of the modulus profile can see more of $W_m$ than of a union of $O(\log m)$ flats.** To escape, a scalar must use phase information (as $F_{\rm fs}$, $\Lambda_{\rm fs}$, $\Lambda_C$, $R_{\rm W}$ do), and then Theorem 3 caps those at gain $2$.

### 1.3 Location-sensitive certificates are pinned (PROVED; card S39982)

A certificate that uses **which** points carry the mass (here the units, one per isolating flat) is the "all units at once" form the brief asks for. Its norm input is pinned at the extremal value, so it is a restatement of a count, the pattern of S39063.

**Proposition 4.** Let $V$ be the span of a list of phases on $\mathbb F_2^m$, and $K_U(x)=\max_{0\ne g\in U}|g(x)|^2/\|g\|_2^2$ (S4460).
- (a) For a flat $H\ni p$, $K_{V|_H}(p)\le2^{\dim H}$, with equality iff $\delta_p\in V|_H$ (S4460(e) on $H$). If $W_m\in V$, then $K_{V|_{H_i}}(e_i)=2^{m-1}$ for every $i$. So every certificate of the form $\Psi\big((K_{V|_{H_i}}(e_i))_i\big)\le\beta(s)$, $\Psi$ nondecreasing in each entry, takes on spans containing $W_m$ exactly its value on the class $\mathcal U_m=\{V:\delta_{e_i}\in V|_{H_i}\ \forall i\}$, and certifies at most $u(m):=\min\{s:\text{some }s\text{-phase span lies in }\mathcal U_m\}\le\mathrm{fs}(W_m)$.
- (b) If $g\ne0$ on $\mathbb F_2^m$ satisfies $|g(e_i)|^2\ge\frac{2^m}m\mathbb E|g|^2$ for all $i$ (as $W_m$ does, with equality), then $\mathrm{supp}\,g\subseteq\{e_1,\dots,e_m\}$ and $|g(e_1)|=\dots=|g(e_m)|$. So a single-function per-unit peak certificate certifies at most $\mathrm{fs}_{\rm uni}(m):=\min\{\mathrm{fs}(\sum_ic_i\delta_{e_i}):|c_i|=1\}\le\mathrm{fs}(W_m)$.

*Proof.* (a) Restriction of a phase to a flat is a phase (S39401), so $V|_H$ is a phase span on $H\cong\mathbb F_2^{\dim H}$; S4460(e). For $W\in V$: $W|_{H_i}=\delta_{e_i}$. Monotone $\Psi$ is maximal at the all-$2^{m-1}$ vector, which is attained exactly on $\mathcal U_m$.
(b) Summing over $i$: $\sum_i|g(e_i)|^2\ge2^m\mathbb E|g|^2=\sum_x|g(x)|^2$, so $g=0$ off the units and every inequality is an equality: $|g(e_i)|^2=\frac1m\sum_j|g(e_j)|^2$ for all $i$. $\square$

Reading. In (a) and (b) the scalar carries no information beyond membership: it is at its maximum on the defining class, so the certificate is the count $u(m)$ or $\mathrm{fs}_{\rm uni}(m)$, both $\le\mathrm{fs}(W_m)$. **S39063-type circularity therefore does apply** to every location-sensitive leverage certificate: proving GAIN this way is proving $u(m)\ge m^\eta Q(m-1)$ (S39983) or $\mathrm{fs}_{\rm uni}(m)\ge m^\eta Q(m-1)$, each a statement at least as strong as GAIN$_\eta$. Upper bounds: $u(m)\le\lceil m/2\rceil Q(m-1)$ (the lines $\{e_{2k-1},e_{2k}\}$, and $\{e_m,e_m+e_1\}$ if $m$ is odd; a line $\{e_i,y\}$ with $y\notin H_i$ restricts to $\delta_{e_i}$ on $H_i$; $Q(m-1)$ each by S4483). $\mathrm{fs}_{\rm uni}(m)\le\mathrm{fs}(W_m)$, and multiplying by a phase with $a(e_i)=k_i$ shows $\mathrm{fs}(\sum_ii^{k_i}\delta_{e_i})=\mathrm{fs}(W_m)$ for all $k\in\mathbb Z_4^m$.

### 1.4 Why norms cannot add over units (PROVED remark, NORM-BASED)

The five scalars are **intensive** under the direct sums that assemble $W_m$ from its unit problems and **extensive** only under tensor products, while $\mathrm{fs}$ is subadditive under the first and submultiplicative under the second. Precisely, for $g,h$ on $\mathbb F_2^n$ let $g\oplus h$ on $\mathbb F_2^{n+1}$ be $g$ on $\{x_0=0\}$ and $h$ on $\{x_0=1\}$. Then
- $P(g\oplus h)\le2\max(P(g),P(h))$ and $R_{\rm fs}(g\oplus h)\le4\max(R_{\rm fs}(g),R_{\rm fs}(h))$, the same for $R_C$; while $\mathrm{fs}(g\oplus h)\le2(\mathrm{fs}(g)+\mathrm{fs}(h))$.
- $\log R(g^{\otimes k})\le k\log R(g)$ and $\mathrm{fs}(g^{\otimes k})\le\mathrm{fs}(g)^k$.

*Proof.* $\mathbb E|g\oplus h|^2=\frac12(\mathbb E|g|^2+\mathbb E|h|^2)$ and $\|g\oplus h\|_\infty=\max$. For the extents write $g\oplus h=g(x')\frac{1+(-1)^{x_0}}2+h(x')\frac{1-(-1)^{x_0}}2$: each phase of $g$ or $h$ becomes two phases with coefficients halved, so $\Lambda(g\oplus h)\le\Lambda(g)+\Lambda(h)$ and $\mathrm{fs}(g\oplus h)\le2\,\mathrm{fs}(g)+2\,\mathrm{fs}(h)$ (the same identity with diagonal Cliffords $\frac{I\pm Z_0}2\otimes D$ for $\Lambda_C$: $Z_0\otimes D$ and $I\otimes D$ are Cliffords). Then $(\Lambda_g+\Lambda_h)^2\le2(\Lambda_g^2+\Lambda_h^2)\le2\max R\cdot(\mathbb E|g|^2+\mathbb E|h|^2)$. Tensor products: see the proof of Theorem 3(i). $\square$

So gluing $m$ unit problems by direct sums can move $\log_2R$ by at most $\log_2m+O(1)$ bits of point dimension, and for $W_m$ the exact values of Claim 1 show the move is at most $+1$ bit for the extents and $-\log_2m$ bits for the profile scalars, against a point on $m-1$ bits. Tensor powers raise $\log R$ linearly but the count geometrically. Neither mechanism is additive in the sense the brief asks. Through the Sinha–Lovitz envelope $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$, or any envelope $2^{s^a}$, a shift of $O(\log m)$ bits changes the certified count by a factor $1+O(\log m/m)$.

### 1.5 Scope, and what S4484 blocks here

- Theorems 3, 3$'$ and Proposition 4 are **method barriers**: they bound what an argument can certify, not $\mathrm{fs}(W_m)$. They allow every $G(m)\in[1,\lfloor m/2\rfloor+2]$.
- [[S4484]] at $k=1$ is a **consistency** barrier: a gain $g$ over $Q(m)$ forces $\chi(W_m)=\lceil m/2\rceil\ge g$. It blocks nothing below $m/2$ and says nothing about methods. The caps here are far below it (gain $\le2$), so S4484 is not what stops norm arguments.
- Not covered (open doors, all SKETCH):
  - scalars of a span rather than of a function, such as $\lambda_{\min}$ of a Gram matrix; round 39 (S4461) shows these are the wrong quantity, and S39063 shows they are pinned on the W tower;
  - envelopes over a class $\mathcal C$ that contains $W_m$ but no function $h$ with $R(h)\ge R(W_m)$ and $\mathrm{fs}(h)<m^\eta Q(m-1)$. By Lemma 2 the best such certificate certifies $\min\{\mathrm{fs}(h):h\in\mathcal C,R(h)\ge R(W_m)\}$, so choosing $(R,\mathcal C)$ is choosing a class on which the count is already large: the norm only organizes a count;
  - location-sensitive spans with peaks not pinned at the maximum, e.g. $K_V(e_i)\ge2^m/m$ for all $i$ with **different** functions per unit. Here (b) of Proposition 4 does not apply, and I could neither cap nor bound it.

<!-- END-1 -->

## 2 Obstruction

**No norm statement weaker than GAIN$_\eta$ was found, and §1 shows why.** Every norm certificate of the kinds the brief lists is either capped or a restatement:
- location-free scalars of the function (peak, fidelity, full-support and Clifford extent, Walsh $\ell^1$, every modulus-profile functional), alone, through tensor powers, $S_m$-symmetrization, translations, or as vectors over the isolating flats: certified gain $\le2$, resp. $O(\log m)$ (Theorems 3, 3$'$);
- location-sensitive leverage pinned at its maximum: a count, $u(m)$ or $\mathrm{fs}_{\rm uni}(m)$, each $\le\mathrm{fs}(W_m)$ (Proposition 4; S39063 pattern).

The one door left inside the norm language is location-sensitive leverage that is **not** pinned: each unit needs high leverage in the span, but different functions may serve different units.

**Definition.** $v(m)=\min\{s:\ \text{some span }V\text{ of }s\text{ phases on }\mathbb F_2^m\text{ has }K_V(e_i)\ge2^m/m\text{ for every }i\}$.

**SOFT-LEV$_\eta$ (OPEN, NORM-BASED; card S39984).** There are $\eta>0$ and $m_0$ with $v(m)\ge m^\eta Q(m-1)$ for all $m\ge m_0$. Lossy form: $v(m)\ge m^\eta Q(m-d(m))$ with $d(m)\le(1-c)m$.

Restatement check (each item PROVED unless marked):
- **Implies GAIN$_\eta$.** $W_m\in V$ gives $K_V(e_i)\ge|W(e_i)|^2/\mathbb E|W|^2=2^m/m$, so $v(m)\le\mathrm{fs}(W_m)$. The lossy form implies FSW exactly as in the brief §1.
- **Not a restatement of GAIN.** It is a statement about spans and allows a different function per unit. By Proposition 4(b) one function serving every unit is forced to be $\sum_ic_i\delta_{e_i}$ with $|c_i|$ constant, so the freedom is real; whether $v(m)$ is much smaller than $\mathrm{fs}(W_m)$ is unknown.
- **Not pinned.** The threshold $2^m/m$ is below the maximum $2^m$ of $K_V$ (S4460(e)), so Proposition 4 does not turn it into membership.
- **Not capped by Theorem 3.** The input is a span with $m$ fixed locations, not a scalar of one function; Lemma 2 does not apply.
- **Not refuted, upper bounds.** $v(m)\le\mathrm{fs}(W_m)\le(\lfloor m/2\rfloor+2)Q(m-1)$. Also, with $b=\lfloor\log_2m\rfloor$ and the coordinates cut into $\lceil m/b\rceil$ blocks $B_k$ of size $\le b$, the functions $\delta^{([m]\setminus B_k)}_0\otimes\mathbf 1_{B_k}$ have $|g(e_i)|^2/\mathbb E|g|^2=2^{m-|B_k|}\ge2^m/m$ for $i\in B_k$, so $v(m)\le\lceil m/b\rceil\,Q(m)\le2\lceil m/\lfloor\log_2m\rfloor\rceil\,Q(m-1)$. Since $2\lceil m/\lfloor\log_2m\rfloor\rceil=o(m)$, SOFT-LEV$_\eta$ is false for $\eta\ge1$; the live range is $0<\eta<1$.
- **Known lower bound.** Only the per-unit Sinha–Lovitz bound $\mathcal B(v(m))\ge2^m/m$, i.e. the point bound on $m-\log_2m$ bits. Nothing known gives $v(m)\ge Q(m-1)$; so even SOFT-LEV at $\eta=0$ (with constant 1) is OPEN, unlike GAIN at $\eta=0$ (S39601(a)).
- **QUP does not imply it** in the form above. QUP bounds the count of a point, and $v$ has no point inside (SKETCH: no restriction argument I know turns a $V$ with $K_V(e_i)\ge2^m/m$ into a span containing a point on $m-O(\log m)$ bits).
- **S4484** does not apply: there is no single target whose $\chi$ is forced.
- **S39063-type circularity does not apply** to SOFT-LEV (not pinned), and does apply to its pinned cousins $u(m)$ (S39983) and $\mathrm{fs}_{\rm uni}(m)$.

Reading. A norm proof of GAIN must be a proof of SOFT-LEV$_\eta$ (or of a statement between it and GAIN): **one span cannot carry near-maximal leverage at $m$ affinely independent points with only $m^{o(1)}$ times the cost of one point on $m-1$ bits.** It is a multi-point leverage law, i.e. a span-level direct-sum statement in Sinha–Lovitz's own language, and it is open even with no gain.

<!-- END-2 -->

## Hand-back

Line 03 of round 61 (norm and uncertainty bounds using all units at once). Report: `attacks/round61-gain/03-many-flats-norm.md`. Cards in `attacks/round61-gain/cards-03/`, ids S39980–S39984 (S39985–S40019 unused). GAIN$_\eta$ and $G\to\infty$ not proved.

PROVED (NORM-BASED):
- `S39980-norm-profile-of-W-m-against-points.md`: $P(W_m)=2^m/m$, $F_{\rm fs}(W_m)=m2^{-m}$, $\Lambda_C(D_W)\le\Lambda_{\rm fs}(W_m)\le\mathbb E|S_m|\le\sqrt m$. In every scalar $W_m$ is no larger than a point on $m$ bits; in peak and fidelity, no larger than a point on $\lceil m-\log_2m\rceil$ bits.
- `S39981-scalar-certificate-barrier-norm-certificates-certify-gain-at-most-2.md`: **barrier.** With any envelope, even the true one:
  - peak and fidelity certify gain $\le1$;
  - full-support extent, Clifford extent (Sinha–Lovitz's own quantity) and Walsh $\ell^1$ certify gain $\le2$;
  - every modulus-profile scalar certifies gain $O(\log m)$;
  - the same holds through tensor powers, $S_m$-symmetrization, translations, and vectors over the isolating flats.
  - Mechanism: the scalars are intensive under direct sums and extensive only under $\otimes$, where fs is submultiplicative.
- `S39982-location-sensitive-leverage-is-pinned-restatement-of-counts.md`: full leverage at $e_i$ on $H_i$ is membership. One function with leverage $2^m/m$ at every unit is a unimodular ball function. So S39063-type circularity **does** apply to pinned leverage.

OPEN (restatement-checked):
- `S39984-Conj-SOFT-LEV-multi-point-leverage-law-for-phase-spans.md` (obstruction, NORM-BASED): $v(m)\ge m^\eta Q(m-1)$, where $v(m)$ is the least size of a phase span with $K_V(e_i)\ge2^m/m$ at every unit.
  - It implies GAIN$_\eta$ and FSW. It is not pinned and not capped.
  - $v(m)\le2\lceil m/\lfloor\log_2m\rfloor\rceil Q(m-1)$, so it is false for $\eta\ge1$.
  - Even $v(m)\ge Q(m-1)$ is open.
- `S39983-Conj-UNIT-SEP-separated-unit-membership-costs-a-polynomial-gain.md`: the pinned form, $u(m)\ge m^\eta Q(m-1)$ with $Q(m-1)\le u(m)\le\lceil m/2\rceil Q(m-1)$. It implies GAIN$_\eta$ and is a count statement.

S4484 blocks nothing here: it is a consistency barrier ($G\le\chi(W_m)$), and the method caps above sit far below it. Not covered: Gram-type span scalars (S4461) and class-restricted envelopes. For the latter the class carries the whole content (Lemma 2).
