# Route 76: staircase capture (S), by bounded bottoms, Kraft gaps, and a one-level hand-off

Read/Write/Edit only; pure reasoning. Labels: **Proved** / **Sketch** / **Conj**.

Inputs:
- `61-slope-target-v2.md` (the statement (S), and the target 32.2$^\sharp$);
- route 40 Entries 42–49;
- route 42 Lemma 2.1 (determinant floor), Lemma 25.1 (dimension-free bounded-size SCNC) and Lemma 26.1 (local hand-off);
- route 66 Thm 11.1.

Route 40 Part 16 is not yet in `40-scnc-adversary.md`, so I could not read it. Coordination notes for routes 40, 66 and 75 are in §5.

## 0. The main point first

The staircase problem is best posed for the **full low terms**, not for their restrictions to a band flat.
- In full-term language every non-orthogonal pair is exactly pure-$Z$, so there are **no radicals**. The light-piece/$\rho\sim\ell$ issue of `70` item 2 disappears.
- Gershgorin holds against *everything* above the **absolute** dimension $D^\ast=2\log_2(4N)$.
- The whole problem collapses to one **$F$-independent and $\ell$-independent** quantity: the hand-off
$$\eta(D'):=\big\lVert P_{\{d_i<D'\}}\,S_{\{d_i\ge D'\}}\big\rVert^2 .$$
This is the operator norm of the projection of the low terms of dimension $\ge D'$ onto the span of the low terms of dimension $<D'$.

If $\eta(D')\le\tfrac38$ for a single level $D'\in[D^\ast,C\log_2N]$, then **every** high flat has capture $\le(3N2^{D'}+6N)2^{-d}$ (Thm 1.3). That is 32.2$^\sharp$, hence (S) and (H23).

Tasks (1)–(3) then become statements about $\eta$: §2 (bounded bottom), §3 (Kraft/mass-weighted gap), §4 (combination).

## 1. Full-term set-up

**Setting.**
- The residual's low terms $s_1,\dots,s_N$ ($N\le r$) have supports $A_i$, dimensions $d_i\le\ell$ and directions $L_i$. They are linearly independent (minimal decomposition).
- A high term has support $F$, of dimension $d>\ell$; $e=\hat s_F$ is its normalised state.
- As in route 58, every pair of residual terms is post-R5: either orthogonal (twisted), or pure-$Z$ with modulus $2^{-\dim(L_i+L_j)/2}$.
- $S_{\mathcal X}$ is the matrix whose columns are the $s_i$, $i\in\mathcal X$. $U_{\mathcal X}=\bigcup_{\mathcal X}A_i$, and $\mathrm{cap}_F(\mathcal X)=\lVert P_{\mathrm{span}\,\mathcal X}e\rVert^2$.

**Lemma 1.1 (Proved).**
- (a) $\lvert\langle s_i|s_j\rangle\rvert^2\le2^{-\max(d_i,d_j)}$.
- (b) $\lvert g_i\rvert^2:=\lvert\langle s_i|e\rangle\rvert^2\le2^{-d}$, and it vanishes unless $A_i\cap F\ne\emptyset$.
- (c) $\mathrm{cap}_F(\mathcal X)\le\lvert U_{\mathcal X}\cap F\rvert\,2^{-d}$.

*Proof.* (a), (b): $\dim(L_i+L_j)\ge\max(d_i,d_j)$ and $\dim(L_i+L_F)\ge d$. (c): $\mathrm{span}\,\mathcal X\subseteq\ell^2(U_{\mathcal X})$, and $e$ is flat on $F$. $\square$

**Lemma 1.2 (two-block lemma; Proved).** Split the family into a lower block $\mathcal R$ and an upper block $\mathcal H$. Suppose $G_{\mathcal H}\succeq\lambda I$ and $\eta:=\lVert P_{\mathcal R}S_{\mathcal H}\rVert^2\le\lambda/2$. Then
$$\mathrm{cap}_F(\mathcal R\cup\mathcal H)\ \le\ 3\,\mathrm{cap}_F(\mathcal R)+\frac4\lambda\sum_{j\in\mathcal H}\lvert g_j\rvert^2 .$$
*Proof.*
- Put $w_j=P_{\mathcal R}^\perp s_j$. The span splits orthogonally as $\mathrm{span}\,\mathcal R\oplus\mathrm{span}\{w_j\}$.
- $\mathrm{Gram}(w)=G_{\mathcal H}-S_{\mathcal H}^\ast P_{\mathcal R}S_{\mathcal H}\succeq(\lambda-\eta)I\succeq\tfrac\lambda2I$.
- $\langle w_j|e\rangle=g_j-\langle s_j|P_{\mathcal R}e\rangle$, and $\sum_j\lvert\langle s_j|P_{\mathcal R}e\rangle\rvert^2=\lVert(P_{\mathcal R}S_{\mathcal H})^\ast P_{\mathcal R}e\rVert^2\le\eta\,\mathrm{cap}_F(\mathcal R)$.
- So $\mathrm{cap}_F\le\mathrm{cap}_F(\mathcal R)+\tfrac2\lambda\big(2\sum\lvert g_j\rvert^2+2\eta\,\mathrm{cap}_F(\mathcal R)\big)$. Use $\eta\le\lambda/2$. $\square$

**Theorem 1.3 (one-level hand-off implies 32.2$^\sharp$ uniformly; Proved).** Let $D'\ge D^\ast:=2\log_2(4N)$, with $\mathcal R=\{d_i<D'\}$ and $\mathcal H=\{d_i\ge D'\}$. If $\eta(D')\le\tfrac38$, then for **every** high flat $F$:
$$\mathrm{cap}_F\ \le\ 3\,\lvert U_{\mathcal R}\cap F\rvert\,2^{-d}+\tfrac{16}3N2^{-d}\ \le\ \big(3N2^{D'}+6N\big)2^{-d}.$$
*Proof.* By Lemma 1.1(a) every pair in $\mathcal H$ has modulus $\le2^{-D'/2}\le\frac1{4N}$, so Gershgorin gives $G_{\mathcal H}\succeq\frac34I$. Apply Lemma 1.2 with $\lambda=\frac34$, then Lemma 1.1(b),(c). $\square$

**Corollary 1.4 (Proved).** If $\eta(D')\le\frac38$ for some $D'\le C\log_2r$, then (H23) holds with $\ell=(C+2)\log_2r+6$, and so $\chi(D^n_2)\ge\tfrac23n-O(\log n)$.
*Proof.* $\lVert P_{lo}S_{hi}\rVert^2\le\sum_F\mathrm{cap}_F\le r(3r^{C+1}+6r)2^{-\ell-1}\le\tfrac14$. Then use the refereed chain (`58`, `70`). $\square$

**Remarks.**
- The bound does not depend on $\ell$ or on $F$, and there are no radicals. The requirement "$\beta$ independent of $\ell$" (`70`) is automatic.
- This is the $D^n_2$ analogue of route 66's Thm 11.1, which uses the same $L/H$ split with Frobenius leakage $\Lambda$.
- **The slope-$\tfrac23$ core and the (G2) core are the same hand-off quantity of the low family.**

**Lemma 1.5 (the piece picture, for comparison; Proved given route 40 Lemma 33.1).** Consider restricted pieces $\tau_i=\Pi_F s_i$ in $F$, with codimensions $c_i=d-m_i$. Then for $i\ne j$,
$$\lvert\langle\tau_i|\tau_j\rangle\rvert^2\le2^{2\min(c_i,c_j)-d}.$$
*Proof.*
- The pair radical is $\le1+\min(\sigma_i,\sigma_j)$, where $\sigma=d_i-m_i$ is the stick-out. Indeed $A_i\cap A_j\cap F$ has codimension $\le\min(\sigma_i,\sigma_j)$ in $A_i\cap A_j$, and the post-R5 relative form has radical $\le1$ there.
- $\sigma_i\le\ell-m_i\le c_i-1$, and $\dim(L_i'+L_j')\ge\max(m_i,m_j)=d-\min(c_i,c_j)$.
- Combine: the exponent is $\le-(d-c_{\min})+1+(c_{\min}-1)=2c_{\min}-d$. $\square$

So a pair with **one** member of codimension $\le d/2-\log_2(4N)$ is Gershgorin-small whatever its partner is. This sharpens route 40's $2^{3A+1}$ to $2^{2A}$. It is used in Thm 3.2.

## 2. Task (1): bounded bottoms

**Theorem 2.1 (bounded bottom, mass ladder; Proved).** Put:
- $w=\lceil\log_2(3qN)\rceil$, where $q\le N$ is the maximal number of low terms of dimension $\ge D^\ast$ through a point;
- windows $W_k=[D^\ast+kw,\ D^\ast+(k+1)w)$ for $0\le k\le s$.

If at most $s$ low terms have dimension in $\bigcup_{k\le s}W_k$, then every high flat has
$$\mathrm{cap}_F\le\big(48N^3(6qN)^{s+1}+6N\big)2^{-d}=N^{O(s)}2^{-d}.$$
*Proof.*
- By pigeonhole some $W_k$ contains no term. Put $D'=D^\ast+(k+1)w$.
- Then $\lvert U_{<D'}\rvert\le N2^{D'-w}$.
- Route 42's Lemma 26.1 gives $\eta(D')\le\max_{x}\sum_{j\ni x}\lvert A_j\cap U_{<D'}\rvert2^{-d_j}\le q\,N2^{D'-w}2^{-D'}\le\tfrac13$.
- Apply Thm 1.3, with $2^{D'}\le16N^2(6qN)^{s+1}$. $\square$

**Theorem 2.2 (bounded bottom, determinant ladder, i.e. route 42 Lemma 25.1 with an arbitrary top; Proved).** Put $T_0=0$ and $T_{k+1}=sT_k+3\log_2(8sN)$. If at most $s\ge2$ low terms have dimension $<T_{s+1}$, then the **whole** low family satisfies
$$\lambda_{\min}(G)\ \ge\ \tfrac1{4e}(8sN)^{-6s^s},$$
and hence $\mathrm{cap}_F\le4e\,N(8sN)^{6s^s}2^{-d}$ for every $F$.

*Proof.*
- Some window $[T_k,T_{k+1})$ is empty, $k\le s$. Split into $\mathcal T=\{d<T_k\}$ (at most $s$ terms) and $\mathcal R'=\{d\ge T_{k+1}\}$.
- $\lambda(G_{\mathcal T})\ge2^{-sT_k}/e=:\mu$ (route 42 Lemma 2.1, and $\lambda_{\min}\ge\det/e$ since the trace is $\lvert\mathcal T\rvert$).
- $G_{\mathcal R'}\succeq\tfrac12$, since $N2^{-T_{k+1}/2}\le\tfrac12$.
- $\lVert G_{\mathcal T\mathcal R'}\rVert^2\le sN2^{-T_{k+1}}\le\mu/8$.
- The $2\times2$ block matrix $\begin{pmatrix}\mu&-c\\-c&1/2\end{pmatrix}$ with $c^2\le\mu/8$ has determinant $\ge3\mu/8$ and trace $\le\tfrac32$, so $\lambda\ge\mu/4$.
- Finally $sT_k\le sT_s\le6s^s\log_2(8sN)$. $\square$

**Remark 2.3 (mass beats the determinant floor for capture; Proved by comparison).**
- For the hand-off, the determinant needs the next window to start at $\approx sT$. Mass needs only $T+\log_2(3qN)$.
- So Thm 2.1 gives exponent $O(s)$, while Thm 2.2 gives $O(s^s)$.
- The determinant floor is useful only where **target-free** conditioning is required, as in the hybrid lemma of §4.
- Route 40's 46.4 and route 42's Lemma 25.1 are therefore not the efficient tools for (S). What they do give is Thm 2.2: a sparse bottom makes the *entire* low family polynomially conditioned, with no mass or cover term at all.

**What task (1) does and does not settle.**
- Both theorems prove (S) for staircases with $s=O(1)$ terms in the bottom zone $[D^\ast,D^\ast+(s+1)w)$. The zone has absolute width $O(s\log N)$, independent of $\ell$ and $F$.
- They do **not** give a uniform exponent. An adversary who knows $C$ puts one term in each of the $C/2$ windows. **(S) with an $s$-independent exponent is exactly the unbounded case**, and §3–4 address it.
- One genuine gain from the full-term picture: the staircase now lives in absolute dimensions $[D^\ast,C\log_2N]$ of the low family. It no longer lives in codimensions of each band flat up to $\approx\ell$. So raising $\ell$ no longer lengthens it.

## 3. Task (2): a window of small mass replaces an empty window

**Theorem 3.1 (Kraft gap, full-term form; Proved).** Let $D'\ge D^\ast$, and let $q_{D'}$ be the maximal number of terms of dimension $\ge D'$ through a point of $U_{<D'}$. If
$$q_{D'}\,\lvert U_{<D'}\rvert\ \le\ \tfrac38\,2^{D'}\qquad\big(\text{implied by }q_{D'}\textstyle\sum_{d_i<D'}2^{d_i-D'}\le\tfrac38\big),$$
then every high flat has $\mathrm{cap}_F\le\big(3\lvert U_{<D'}\cap F\rvert+6N\big)2^{-d}\le\big(2^{D'}+6N\big)2^{-d}$.
*Proof.* Route 42 Lemma 26.1 gives $\eta(D')\le q_{D'}\max_j\lvert A_j\cap U_{<D'}\rvert2^{-d_j}\le q_{D'}\lvert U_{<D'}\rvert2^{-D'}\le\tfrac38$. Then apply Thm 1.3. $\square$

**Reading.**
- The window below $D'$ need not be empty. What matters is the **Kraft mass** $K(D'):=\sum_{d_i<D'}2^{d_i-D'}$, weighted by the local multiplicity $q$.
- An empty window of width $\log_2(3qN)$ gives $K\le N2^{-w}$, which recovers Thm 2.1 and route 40's Cor 43.2.
- The new freedom has three parts:
  - the window may hold terms, provided their total support is $\le2^{D'}/(3q)$;
  - the needed gap shrinks from $2\log_2N$ to $\log_2 q+O(1)$ whenever the upper terms have bounded local multiplicity;
  - terms whose supports **overlap each other** count once, because $\lvert U\rvert$ is not a sum.

**Theorem 3.2 (mass-weighted Thm 43.1, piece form, per flat; Proved given Lemma 1.5).** In a band flat $F$, fix $A$. Let $\mathrm{cov}_{>A}(F)$ be the fraction of $F$ covered by pieces of codimension $>A$, and let $q_A$ be the maximal number of codimension-$\le A$ pieces through a point. If
$$q_A\,2^{A}\,\mathrm{cov}_{>A}(F)\ \le\ \tfrac38,$$
then
$$\mathrm{cap}_F\ \le\ 3\,\mathrm{cov}_{>A}(F)+\tfrac{16}3N2^{-d}+16N^22^{2A}2^{-d}.$$
*Proof.*
- Heavy pieces (codimension $\le A$) have pairwise moduli $\le2^{A-d/2}$ by Lemma 1.5.
  - Either $N2^{A-d/2}\le\tfrac14$, so $G_H\succeq\tfrac34$;
  - or $16N^22^{2A-d}\ge1\ge\mathrm{cap}_F$.
- Lemma 26.1 gives $\eta\le q_A\max_j\lvert B_j\cap U_{>A}\rvert2^{-m_j}\le q_A\lvert U_{>A}\rvert2^{A-d}$.
- Apply Lemma 1.2, with target overlaps $\lvert g_j\rvert^2\le2^{-d}$ (route 58). $\square$

It contains Thm 43.1: an empty window $(A,A+g]$ gives $\mathrm{cov}_{>A}\le N2^{-A-g}$, and $q_AN2^{-g}\le N^22^{-g}\le\tfrac1{16}$. It also improves the heavy constant from $2^{3A+1}$ to $2^{2A}$.

**Corollary 3.3 ((H23) under Kraft gaps; Proved).** Suppose one of the following holds.
- (a) **Full-term form.** Some $D'\in[D^\ast,C\log_2r]$ satisfies Thm 3.1's condition. Then (H23) holds with $\ell=(C+2)\log_2r+6$. This is a single global condition.
- (b) **Piece form.** Every covered band flat has some $A_F\in[\log_2(24r),C\log_2r]$ satisfying Thm 3.2's condition. Then (H23) holds with $\ell=(2C+3)\log_2r+9$. Here the cover terms sum to $\le\sum_F\tfrac98 2^{-A_F}\le\tfrac3{64}$.

**What a staircase must now do (Proved, by contraposition of Thm 3.1).** To defeat Cor 3.3(a), the low family must satisfy, at **every** level $D'\in[D^\ast,C\log_2N]$,
$$q_{D'}\,\lvert U_{<D'}\rvert\ >\ \tfrac38\,2^{D'} .$$
In words, the union of supports below each level must grow like $2^{D'}/q$. Since each term below $D'-t$ contributes $\le2^{D'-t}$, it follows that:
- for every $D'$ there are terms in $[D'-\log_2(3qN),D')$;
- **and** the *union* of the supports below $D'$ (not the sum of their sizes) exceeds $\tfrac38 2^{D'}/q$.

Stacks of mutually overlapping clusters (Kerdock clusters, coset classes, stars) do not help the adversary. Only **spread** staircases, whose supports tile an exponentially growing set, can defeat mass.

## 4. Task (3): combining mass and conditioning at one level

Fix $D'\ge D^\ast$, with $\mathcal R=\{d_i<D'\}$ and $\mathcal H=\{d_i\ge D'\}$. Put
$$\gamma(D'):=\lVert G_{\mathcal R\mathcal H}\rVert^2\le\sum_{i\in\mathcal R,\ j\in\mathcal H,\ i\not\perp j}2^{-d_j}\le N^22^{-D'}.$$
For $\delta>0$, let $V_\delta$ be the span of the outputs $S_{\mathcal R}c$ with $c$ in the spectral subspace of $G_{\mathcal R}$ below $\delta$ (the **near-null outputs**).

**Theorem 4.1 (spectral–mass hand-off; Proved).**
$$\eta(D')\ \le\ q_{D'}\,\lvert\mathrm{supp}\,V_\delta\rvert\,2^{-D'}\ +\ \delta^{-1}\gamma(D').$$
So if the right side is $\le\tfrac38$, Thm 1.3's conclusion holds: $\mathrm{cap}_F\le(3N2^{D'}+6N)2^{-d}$ for every $F$.

*Proof.*
- Outputs of distinct eigenvectors of $G_{\mathcal R}$ are orthogonal ($\langle S u|Sv\rangle=u^\ast Gv$). So $\mathrm{span}\,\mathcal R=V_\delta\oplus V'_\delta$ and $P_{\mathcal R}=P_{V}+P_{V'}$.
- *Near-null part.* $P_V\preceq\Pi_{\mathrm{supp}V}$. Route 42 Lemma 26.1 with $U=\mathrm{supp}\,V$ gives $\lVert P_VS_{\mathcal H}\rVert^2\le q\lvert\mathrm{supp}V\rvert2^{-D'}$.
- *Conditioned part.* $P_{V'}=S_{\mathcal R}Q_{\ge\delta}G_{\mathcal R}^{+}Q_{\ge\delta}S_{\mathcal R}^\ast$. So $S_{\mathcal H}^\ast P_{V'}S_{\mathcal H}=G_{\mathcal H\mathcal R}Q_{\ge\delta}G^+_{\mathcal R}Q_{\ge\delta}G_{\mathcal R\mathcal H}\preceq\delta^{-1}G_{\mathcal H\mathcal R}G_{\mathcal R\mathcal H}$. $\square$

**Variant for an arbitrary subspace $V$ (route 40's hybrid lemma 47.1; Proved).** Let $W=\mathrm{span}\{P_V^\perp s_i\}$ and $\lambda^+=\lambda^+_{\min}\mathrm{Gram}(P_V^\perp s_{\mathcal R})$. Put $a=q\lvert\mathrm{supp}V\rvert2^{-D'}$. Then $P_{\mathcal R}\preceq P_V+P_W$, and $\lVert S_{\mathcal R}^\ast P_V^\perp S_{\mathcal H}\rVert^2\le2\gamma+2\lVert G_{\mathcal R}\rVert a$. Hence
$$\eta(D')\le a+\frac{2\gamma(D')+2Na}{\lambda^+}.$$

**The two extremes recover §2–3.**
- $V=\mathrm{span}\,\mathcal R$ (take $\delta>\lambda_{\max}$): the mass/Kraft gap, Thm 3.1.
- $V=0$ (take $\delta\le\lambda_{\min}(G_{\mathcal R})$): the conditioning route. It needs $\lambda_{\min}(G_{\mathcal R})\ge\tfrac83\gamma(D')$, and $\tfrac83N^22^{-D'}$ suffices.
  - This is Entry 45's one-step closure, with no radicals and with an absolute threshold.
  - Thm 2.2 supplies it when $\mathcal R$ has a sparse bottom.

**Why this closes route 40's fixed-point failure (46.5) in the right form.** In 46.5 the threshold $M_0$ grew with $\kappa$, and $\kappa'$ grew with $M_0$.
- Here the ill-conditioned directions are **not** required to vanish. They are only required to be **supported** on $\le2^{D'}/(8q)$ points.
- Raising $D'$ relaxes **both** requirements at the same rate $2^{D'}$: $\delta$ may shrink like $N^22^{-D'}$, and the support may grow like $2^{D'}$.
- So there is no fixed point to chase. The two requirements move together.

> **Conjecture 4.2 (L$_{\rm bot}$: one-level localised bottom).** There is a constant $C$ with the following property. In every residual low family, some $D'\in[D^\ast,C\log_2N]$ satisfies
> $$q_{D'}\,\big\lvert\mathrm{supp}\,V_{\delta}\big\rvert\le\tfrac18\,2^{D'}\qquad\text{with}\qquad\delta=4\gamma(D')\ \ (\le4N^22^{-D'}).$$
> Equivalently: near-null outputs of the bottom family $\{d_i<D'\}$, at scale $4N^22^{-D'}$, are supported on $O(2^{D'}/q)$ points.

**Implications (Proved).**
- **L$_{\rm bot}$ implies 32.2$^\sharp$ uniformly.** By Thm 4.1 (with $\tfrac18+\tfrac14=\tfrac38$) and Thm 1.3: capture $\le(3N^{C+1}+6N)2^{-d}$. Hence (S), (H23) and $\tfrac23n-O(\log n)$.
- **Route 40's (L), in full-term form, implies the conclusion of L$_{\rm bot}$** ($\eta(D')\le\tfrac38$ at one level, which is all L$_{\rm bot}$ is used for). Suppose $\lvert\mathrm{supp}V\rvert\le N^\sigma$ and $\lambda^+\ge N^{-\kappa}$.
  - Then $\eta\le2^{-D'}\cdot5N^{\kappa+\sigma+2}$.
  - The Variant with $D'=(\kappa+\sigma+3)\log_2N+4$ therefore gives $\eta\le\tfrac38$.
- **Full-term (B) implies it too.**
  - The conditioned alternative of (B) is $V=0$: Proved.
  - The mass-negligible alternative is a Sketch. It needs "ill-conditioned part" to be read as a subspace of poly support whose complement is poly-conditioned, and that is (L).
- **Thms 2.1, 2.2 and 3.1 are the special cases** in which $V$ is everything, or nothing.

**The residual, stated exactly.** L$_{\rm bot}$ fails only if, at **every** level $D'\in[D^\ast,C\log_2N]$, the bottom family has near-null outputs at scale $4N^22^{-D'}$ that are spread over more than $2^{D'}/(8q)$ points.
- By route 40's Prop 50.1, a spread near-null output is an approximate capture of a large flat with a **spread residual**.
- So a counterexample needs spread-residual near-captures at $\approx C/\log$ consecutive scales, with the residual size tracking $2^{D'}$.
- Every known ill-conditioned post-R5 family has point residuals: Fibonacci (support 1), flat-plus-points, Kerdock dual ($2^k\delta_0$), and stars at a hub. Each of them satisfies L$_{\rm bot}$ at one level $D'\le D^\ast+\log_2(8q)+2$: either through its point residual, or by mass, since its dimension is $\le2\log_2N$.

## 5. Coordination with routes 40 (Part 16), 66 (Part 6) and 75

- **Route 40, Part 16 (Fourier uncertainty for partial Gauss sums).** Thm 4.1's first term is used only through $\lVert P_{V}S_{\mathcal H}\rVert^2$. I bound that by support mass (Lemma 26.1). Route 40 could replace it by an uncertainty bound:
  - for $v\in V_\delta$ and an upper term $s_j$, $\langle v|s_j\rangle$ is a partial Gauss sum of $s_j$'s phase against $v$ over $\mathrm{supp}\,v\cap A_j$;
  - any bound $\sum_{j\in\mathcal H}\lvert\langle v|s_j\rangle\rvert^2\le\tfrac18\lVert v\rVert^2$ that holds uniformly in $v\in V_\delta$ (i.e. $\lVert P_{V_\delta}S_{\mathcal H}\rVert^2\le\tfrac18$) gives $\eta\le\tfrac38$, and so closes the chain **without any support bound**.

  **This is the exact interface: only the bottom family $\{d<D'\}$, only its near-null outputs, and only one level.**
- **Route 66, Part 6 (CCP by direction-space induction).**
  - Thm 1.3 is route 66's Thm 11.1 in the $D^n_2$ chain, with the **operator-norm** hand-off $\eta$ in place of the Frobenius $\Lambda$.
  - In Thm 11.1's proof the leakage enters only via $\mathrm{Gram}(w)\succeq G_{HH}-S_H^\ast P_WS_H$, which is operator-norm.
  - So the hypothesis $\Lambda\le2^{-6}$ should weaken to $\max_x\sum_{k\ni x}\lvert A_k\cap U_L\rvert2^{-d_k}\le2^{-6}$ (Plausible; route 66 to confirm against its steps 5–7). That is a gain of up to a factor $\mathrm{mult}$.
  - Thms 3.1 and 4.1 transfer verbatim.
  - **(G2)'s band residual and (S) are the same statement, L$_{\rm bot}$.**
- **Route 75 (small direction-diverse CCP cases).**
  - Any case with $O(1)$ terms in the zone $[D^\ast,D^\ast+(s+1)\log_2(3qN))$ is closed by Thm 2.1 with exponent $O(s)$. Direction diversity is irrelevant there.
  - Direction diversity matters only for spread staircases (end of §3). The useful small cases are therefore **spread near-null outputs**: small post-R5 families whose near-null outputs have support comparable to their union of supports. A single such example with support growing with the family would be the first evidence against L$_{\rm bot}$.

## Summary

1. **Reformulation (Proved).** Pose the staircase problem for the full low terms rather than for restricted pieces.
   - Pairs are exactly pure-$Z$ (no radicals, no $\rho\sim\ell$).
   - Gershgorin holds above the absolute dimension $D^\ast=2\log_2(4N)$.
   - **Thm 1.3:** one $F$- and $\ell$-independent hand-off, $\eta(D')=\lVert P_{\{d<D'\}}S_{\{d\ge D'\}}\rVert^2\le\tfrac38$ at a single level $D'\in[D^\ast,C\log_2N]$, gives $\mathrm{cap}_F\le(3N2^{D'}+6N)2^{-d}$ for every high flat. Hence 32.2$^\sharp$, (S) and (H23) (Cor 1.4), and "$\beta$ independent of $\ell$" is automatic. The light-piece problem of `70` item 2 disappears.
   - Lemma 1.5 (piece picture): $\lvert\langle\tau_i|\tau_j\rangle\rvert^2\le2^{2\min(c_i,c_j)-d}$.
2. **Task (1), bounded bottoms (Proved).**
   - Thm 2.1 (mass ladder): $\le s$ terms in a zone of width $(s+1)\log_2(3qN)$ above $D^\ast$ give capture $N^{O(s)}2^{-d}$.
   - Thm 2.2 (Lemma 25.1 with an arbitrary top): $\le s$ terms below $T_{s+1}=O(s^s\log N)$ make the **whole** low family $N^{-O(s^s)}$-conditioned.
   - Mass beats the determinant floor for capture (Remark 2.3).
   - Neither gives an $s$-independent exponent. The adversary uses $\approx C/2$ terms, so the uniform case is §3–4.
3. **Task (2), mass-weighted gap (Proved).**
   - Thm 3.1: the empty window is replaced by the **Kraft condition** $q_{D'}\lvert U_{<D'}\rvert\le\tfrac382^{D'}$. It measures the union of supports, weighted by local multiplicity.
   - Thm 3.2: the per-flat piece version, $q_A2^A\mathrm{cov}_{>A}(F)\le\tfrac38$. It contains route 40's Thm 43.1 and improves $2^{3A+1}$ to $2^{2A}$.
   - Cor 3.3 gives (H23) under either condition.
   - A surviving staircase must be **spread**: at every level, the union of lower supports must exceed $\tfrac382^{D'}/q$. Overlapping clusters (Kerdock, coset classes, stars) cannot do this.
4. **Task (3), combination (Proved).**
   - Thm 4.1: $\eta(D')\le q\lvert\mathrm{supp}V_\delta\rvert2^{-D'}+\gamma(D')/\delta$, where $V_\delta$ is the span of the near-null outputs of $\{d<D'\}$. A Variant allows any subspace $V$.
   - Mass (Thm 3.1) and conditioning ((B), Thm 2.2) are the two extremes.
   - Raising $D'$ relaxes both requirements at rate $2^{D'}$, so route 40's 46.5 fixed-point failure does not arise.
5. **New sharpest open statement (Conj 4.2, L$_{\rm bot}$).** At some single level $D'\le C\log_2N$, near-null outputs of the bottom family $\{d<D'\}$ at scale $4N^22^{-D'}$ have support $\le2^{D'}/(8q)$.
   - It implies 32.2$^\sharp$ uniformly, hence (S), (H23) and $\tfrac23n-O(\log n)$. Via route 66 it also closes the (G2) band.
   - It is implied by the full-term forms of route 40's (L). (B) implies it in its conditioned alternative; the mass-negligible alternative is a Sketch.
   - It is weaker than (L): one level only, the bottom family only, and support allowed to grow like $2^{D'}$. It is a sufficient condition for (S), not a weakening of it.
   - Residual: spread-residual near-captures at every scale. No known family has them.
6. **Interfaces.**
   - Route 40 Part 16: an uncertainty bound $\lVert P_{V_\delta}S_{\mathcal H}\rVert^2\le\tfrac18$ for near-null outputs would replace the support bound.
   - Route 66: the operator-norm $\eta$ should replace the Frobenius $\Lambda$ (Plausible).
   - Route 75: look for small families with spread near-null outputs.

