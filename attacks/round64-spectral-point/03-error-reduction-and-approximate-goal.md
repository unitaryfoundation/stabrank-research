# Superquadratic approximate rank: error reduction by distillation, and what is left

2026-11-26. Continues `02-approximate-rank.md`. Cards S41580–S41585. Pure reasoning, nothing refereed.

## 0. Status

The bound $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ at constant $\delta$ is **not proved**, with or without the Liu–Zhou hypotheses. What is proved here:

- **Error reduction (Theorem 2.2).** $\chi_{\delta'}(T^{\otimes m})\le2\chi_\delta(T^{\otimes15^\ell m})$ with $\delta'=O_\ell(\delta\,n^{-\ell})$. An approximant at constant error on $n$ qubits yields one at error $n^{-C}$ on $n/15^{C+1}$ qubits, with twice the rank. The map is the 15-qubit Reed–Muller distillation code run as an instrument.
- **Consequences (Section 3).** The polynomial exponent of $\chi_\delta(T^{\otimes n})$ is the same for every $\delta\in[n^{-C},\frac14]$. The robust Dicke conjecture [[S0046]] now gives the approximate goal at constant $\delta$, not only the exact one. The approximate goal follows from an exponential bound at exponentially small error ([[S41583]]).
- **Why exact rank does not finish it (Section 4).** Every way I found of turning "close to a span" into "in the span" needs about $R\log R$ bits of precision to certify rank $R$, and error reduction supplies $O(\log n)$ bits per level. The exact exponential bound therefore gives nothing at constant $\delta$ beyond $\log n$.

## 1. The magic basis and the 15-qubit instrument

$T=(|0\rangle+\zeta|1\rangle)/\sqrt2$, $\zeta=e^{i\pi/4}$, $\tau=\overline T=(|0\rangle+\zeta^{-1}|1\rangle)/\sqrt2$. For $S\subseteq[n]$ put $T_S=Z^ST^{\otimes n}$. Since $\langle T|ZT\rangle=0$, $\{T_S\}$ is an orthonormal basis (the *magic basis*). It is the joint eigenbasis of the Clifford involutions $C_j=(X_j+Y_j)/\sqrt2$: $C_jT_S=(-1)^{[j\in S]}T_S$. The *plane* is $P_n=\mathrm{span}(T_\emptyset,T_{[n]})=\mathrm{span}(T^{\otimes n},(ZT)^{\otimes n})$.

**The code.** $G_0\subset\mathbb F_2^{15}$ is the simplex code $[15,4,8]$ (all 15 nonzero words have weight 8), $U=G_0^\perp$ the Hamming code $[15,11,3]$, $\mathbf 1\in U$. The CSS code has $X$-stabilizers $X^h$, $h\in G_0$, and $Z$-stabilizers $Z^g$, $g\in G_1=(G_0+\langle\mathbf 1\rangle)^\perp$ ($\dim G_1=10$); code basis $|\bar0\rangle=\frac14\sum_{h\in G_0}|h\rangle$, $|\bar1\rangle=\frac14\sum_h|h+\mathbf 1\rangle$.

For a coset $c=x_0+G_0+\langle\mathbf 1\rangle$ let $\Pi_Z^{(c)}$ be the projector onto $\mathrm{span}\{|x\rangle:x\in c\}$, $\mathrm{Cl}_c=X^{x_0}(S^\dagger)^{x_0}$, $\Pi_X=\frac1{16}\sum_{h\in G_0}X^h$, $\mathrm{Enc}^\dagger:|\bar b\rangle\mapsto|b\rangle$, and
$$K_c=\mathrm{Enc}^\dagger\,\Pi_X\,\mathrm{Cl}_c^{-1}\,\Pi_Z^{(c)}:(\mathbb C^2)^{\otimes15}\to\mathbb C^2 .$$
Each $K_c$ is a postselected stabilizer map (Pauli projectors, a Clifford, a restriction), so $\chi(K_cv)\le\chi(v)$. There are $2^{10}$ cosets.

**Lemma 1.1.** For every $S\subseteq[15]$ and every coset $c$: $K_cT_S=0$ if $S\notin U$, and $K_cT_S=\pm\zeta^{|x_0|}\,2^{-5}\,Z^{|S|}\tau$ if $S\in U$. Moreover $\sum_cK_c^\dagger K_c=P_U$, the orthogonal projector onto $\mathrm{span}\{T_S:S\in U\}$.

*Proof.* Let $t=\sum_x\zeta^{|x|}|x\rangle$. For $y\in G_0+\langle\mathbf 1\rangle$: $|x_0+y|=|x_0|+|y|-2|x_0\wedge y|$ and $\zeta^{|y|}=\zeta^{-b}$ for $y=h+b\mathbf 1$ (weights $0,8$ and $7,15$). Since $\mathrm{Cl}_c|y\rangle=(-i)^{|x_0\wedge y|}|y+x_0\rangle$, this gives $\Pi_Z^{(c)}t=\zeta^{|x_0|}\mathrm{Cl}_c\cdot4(|\bar0\rangle+\zeta^{-1}|\bar1\rangle)$. $Z^S$ commutes with $\Pi_Z^{(c)}$ and $\mathrm{Cl}_c^{-1}Z^S\mathrm{Cl}_c=(-1)^{\langle S,x_0\rangle}Z^S$. Finally $\Pi_XZ^S|\bar0\rangle=\frac1{16}\sum_h(-1)^{\langle S,h\rangle}|\bar0\rangle=[S\in U]\,|\bar0\rangle$ and $\Pi_XZ^S|\bar1\rangle=(-1)^{|S|}[S\in U]\,|\bar1\rangle$. Normalising ($\|t\|=2^{15/2}$) gives the first claim. For the second: for $S,S'\in U$ of different parity the outputs are orthogonal ($\tau\perp Z\tau$); for the same parity $S+S'\in G_1$, so $x_0\mapsto(-1)^{\langle S+S',x_0\rangle}$ is a character of $\mathbb F_2^{15}/(G_0+\langle\mathbf 1\rangle)$ and sums to $2^{10}[S=S']$. $\square$

So $K_c$ annihilates **exactly** every $Z$-error pattern that the Hamming code detects, and sends $T^{\otimes15}$ to a multiple of $\tau$ whose norm does not depend on $c$.

## 2. Error reduction

For $n=15k$ and a permutation $\pi$ of the qubits, split the permuted qubits into $k$ blocks and put $K_{\vec c}=\bigotimes_bK_{c_b}$. Then $\sum_{\vec c}K_{\vec c}^\dagger K_{\vec c}$ is the projector onto $\mathrm{span}\{T_S:\pi(S)\in U^k\}$.

**Lemma 2.1 (one level; card [[S41580]]).** Let $n=15k$ and $v=\sum_Se_ST_S$ a vector on $n$ qubits, with off-plane norm $\vartheta=(\sum_{S\ne\emptyset,[n]}|e_S|^2)^{1/2}$. Then there are a vector $w$ on $k$ qubits and a sign $\varepsilon$ with $\chi(w)\le\chi(v)$ and
$$w=e_\emptyset\,\tau^{\otimes k}+\varepsilon\,e_{[n]}\,(Z\tau)^{\otimes k}+\rho,\qquad\|\rho\|\le\frac{\sqrt{56}}n\,\vartheta .$$

*Proof.* Write $v=M+\mathrm{Rest}+\mathrm{Det}$ with $M=e_\emptyset T_\emptyset+e_{[n]}T_{[n]}$, $\mathrm{Rest}$ the part on $\{S:\pi(S)\in U^k\}\setminus\{\emptyset,[n]\}$, $\mathrm{Det}$ the rest. By Lemma 1.1, $K_{\vec c}\mathrm{Det}=0$, $K_{\vec c}M=2^{-5k}\cdot\mathrm{phase}\cdot(e_\emptyset\tau^{\otimes k}\pm e_{[n]}(Z\tau)^{\otimes k})$ for each of the $2^{10k}$ branches, and $\sum_{\vec c}\|K_{\vec c}\mathrm{Rest}\|^2=\|\mathrm{Rest}\|^2$. So some branch has $\|K_{\vec c}\mathrm{Rest}\|\le2^{-5k}\|\mathrm{Rest}\|$; rescale it.

It remains to choose $\pi$ with $\|\mathrm{Rest}\|^2\le56\vartheta^2/n^2$. For uniform $\pi$, $\mathbb E\|\mathrm{Rest}\|^2=\sum_{S\ne\emptyset,[n]}|e_S|^2p_{|S|}$, where $p_w$ is the probability that a uniform $w$-subset of $[n]$ lies in $U^k$. Draw the subset as a uniform $(w-2)$-subset followed by a uniform pair from the remaining $n-w+2$ positions. The check columns of $U^k$ are $e_b\otimes h$ with $h$ running over $\mathbb F_2^4\setminus0$, all distinct. Given the syndrome $\sigma$ of the first part, the pair must have column sum $\sigma$: no pair if $\sigma=0$, exactly 7 pairs if $\sigma$ lives on one block, one pair if on two blocks, none otherwise. Hence $p_w\le7/\binom{n-w+2}2<56/n^2$ for $w\le n/2$, and $p_w=p_{n-w}$ because $\mathbf 1\in U^k$. $\square$

The component along $(ZT)^{\otimes n}$ is not reduced, and cannot be: $Z^{\otimes15}$ is a logical operator of every such code, and no stabilizer map separates $T^{\otimes n}$ from its Galois conjugate ([[S3601]]). It is removed at the end at the price of a factor 2.

**Theorem 2.2 (card [[S41581]]).** Let $m,\ell\ge1$, $n=15^\ell m$ and $0<\delta\le\frac14$. Then
$$\chi_{\delta_\ell}(T^{\otimes m})\le2\,\chi_\delta(T^{\otimes n}),\qquad\delta_\ell=7\delta\cdot\frac{56^{\ell/2}\,15^{\ell(\ell-1)/2}}{n^\ell}.$$

*Proof.* Let $v$ have rank $r=\chi_\delta(T^{\otimes n})$ and $\|v-T^{\otimes n}\|\le\delta$, so $|e_\emptyset-1|^2+|e_{[n]}|^2+\vartheta_0^2\le\delta^2$. Apply Lemma 2.1 $\ell$ times (with the complex conjugate maps at even levels, since the output is a $\tau$-power). The off-plane norm after level $i$ is at most $\vartheta_0\prod_{j<i}\sqrt{56}/n_j$, $n_j=n/15^j$, and the in-plane coefficients change by at most $\sum_i\|\rho^{(i)}\|\le15\delta/n$. The output is $w=a\,t_m+b\,Z^{\otimes m}t_m+\rho$ with $t_m\in\{T^{\otimes m},\tau^{\otimes m}\}$, $|a|-|b|\ge1-\sqrt2\delta-30\delta/n\ge\frac17$, and $\|\rho\|\le\delta\prod_{j<\ell}\sqrt{56}/n_j$. With $Q=Z^{\otimes m}$, $(a-bQ)w=(a^2-b^2)t_m+(a-bQ)\rho$, so $u=(a-bQ)w/(a^2-b^2)$ has rank at most $2r$ and $\|u-t_m\|\le\|\rho\|/(|a|-|b|)$. Finally $\chi_\epsilon(\tau^{\otimes m})=\chi_\epsilon(T^{\otimes m})$. $\square$

Remarks.
- The proof works for every $\delta$ with $1-\sqrt2\delta-30\delta/n>0$, with $(1-\sqrt2\delta-30\delta/n)^{-1}$ in place of $7$; so for each fixed $\delta<1/\sqrt2$ once $n$ is large (referee `30`). At $\delta=1/\sqrt2$ the plane fix fails: $\mathrm{cat}_n$, the even part of $T^{\otimes n}$, is at distance $1/\sqrt2$ and has $a=b$. This shows the method stops there, not that the statement does.
- The plane fix uses $\|(a+bQ)^{-1}\|=1/\min|a\pm b|\le1/(|a|-|b|)$, since $Q$ has eigenvalues $\pm1$.
- A code of distance $d$ in place of the Hamming code gives $p_w=O(n^{-(d-1)})$ and a factor $n^{-(d-1)/2}$ per level. I did not need it.
- Novelty unchecked. The mechanism is Bravyi–Kitaev 15-to-1 distillation; the use for approximate rank I have not seen.

## 3. Consequences

**3.1 The exponent does not depend on $\delta$.** For every $C>0$ put $\ell=\lceil C\rceil+1$. For $0<\delta\le\frac14$ and large $n$ divisible by $15^\ell$: $\chi_\delta(T^{\otimes n})\ge\frac12\chi_{n^{-C}}(T^{\otimes n/15^\ell})$. The reverse inequality $\chi_{n^{-C}}\ge\chi_\delta$ is trivial. So for T-powers "constant error" and "inverse polynomial error" are the same problem up to constants. With $\ell=\epsilon\log_{15}n$ levels the error is $n^{-\Theta(\epsilon\log n)}$ at $n^{1-\epsilon}$ qubits.

**3.2 The robust Dicke route now reaches the approximate goal (card [[S41582]]).** [[S4233]] gives $\chi_{\delta'/2}(T^{\otimes m})\ge\chi_{\delta'}(D^n_k)$ for $m=O(kn\log(kn/\delta'))$, at $\delta'=n^{-C}$. Feeding this into 3.1: if $\chi_{n^{-C}}(D^n_k)\ge n^\beta$ at a fixed $k$, then $\chi_\delta(T^{\otimes M})=\Omega((M/\log M)^\beta)$ for every $\delta\le\frac14$. So [[S0046]] implies both forms of [[S0023]]. Before, the tiny $\delta$ of the transfer was lost and only the exact form followed.

**3.3 Equivalent and sufficient targets.**
- (Q) The approximate goal at constant $\delta$ holds if and only if $\chi_{m^{-C}}(T^{\otimes m})\ge m^{2+\epsilon}$ for some fixed $C,\epsilon$ (one direction is 3.1, the other is monotonicity in $\delta$).
- (TE, card [[S41583]]) If $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for some $B,c'>0$ and all $m$, then $\chi_\delta(T^{\otimes n})\ge n^K$ for every $K$ (card [[S41584]]): run $\ell=\lceil BK/c'\rceil+2$ levels from (a multiple of $15^\ell$ below) $n$ qubits, then discard qubits down to $m=\lceil(K\log_2n+1)/c'\rceil$ by monotonicity in the number of qubits (S41577). $B$ may be as large as one likes; only $c'>0$ matters.
- Conversely, if $\chi_\delta(T^{\otimes n})\le n^\beta$ at a constant $\delta$, then with $\ell\approx\sqrt k$ levels: $T^{\otimes k}$ has approximants of rank $2^{O(\beta\sqrt k)}$ at $\ell_2$ error $2^{-1.9k}$, which is pointwise relative error $2^{-1.4k}$ on every amplitude. A polynomial approximate rank would force subexponential-rank approximations of exponential accuracy.

So the approximate goal is now a statement about the regime where the approximant agrees with $\zeta^{|x|}$ to many digits at every point.

## 4. From close to exact: what integrality gives (card [[S41585]])

Work with unnormalised functions on $\mathbb F_2^m$: $\tau_m(x)=\zeta^{|x|}$ and stabilizer functions $s_i$ with values in $\{0,\pm1,\pm i\}$. Let $g=\sum_{i\le R}c_is_i$ and $\epsilon=\|g-\tau_m\|_\infty$.

**Proposition 4.1 (integer dual certificates).** Let $\lambda\in\mathbb Z[i]^{\mathbb F_2^m}$ with $\sum_x\lambda_xs_i(x)=0$ for all $i$ and $\sum_x\lambda_x\tau_m(x)\ne0$. Then $\epsilon\ge\|\lambda\|_1^{-2}$.

*Proof.* $\sum_x\lambda_x\tau_m(x)=p+\zeta q$ with $p,q\in\mathbb Z[i]$ (even and odd weights) and $|p|+|q|\le\|\lambda\|_1$. The norm $(p+\zeta q)(p-\zeta q)=p^2-iq^2$ is a nonzero Gaussian integer because $i$ is not a square in $\mathbb Q(i)$. So $|p+\zeta q|\ge1/\|\lambda\|_1$, and $|p+\zeta q|=|\sum_x\lambda_x(\tau_m-g)(x)|\le\epsilon\|\lambda\|_1$. $\square$

**Proposition 4.2 (Cramer).** If $\tau_m\notin\mathrm{span}(s_1,\dots,s_R)$ there is such a $\lambda$, supported on at most $R+1$ points, with $\|\lambda\|_1\le(R+1)R^{R/2}$. Hence $\epsilon\ge(R+1)^{-2}R^{-R}$, with no dependence on $m$ ($\epsilon$ is the sup norm for unnormalised functions; in $\ell_2$ for unit vectors the bound is $2^{-m/2}(R+1)^{-2}R^{-R}$).

*Proof.* Take an independent subfamily and $R'+1$ points where the matrix $[s_i(x_j)\,|\,\tau_m(x_j)]$ is nonsingular; $\lambda$ is the vector of cofactors of the last column, bounded by Hadamard. $\square$

This improves the Gram form [[S41579]] ($2^{-m(R+1)}$ in $\ell_2$) when $m\gg\log R$.

**Corollary 4.3 (local exactness).** If $\epsilon<2^{-Bm}$ then $\tau_m|_X\in\mathrm{span}\{s_i|_X\}$ exactly for every point set $X$ with $D\log_2D+2\log_2(D+1)<Bm$, $D=\dim\mathrm{span}\{s_i|_X\}$. In particular for every subcube of dimension at most $\log_2(Bm)-\log_2\log_2(Bm)-1$.

**The limit of this route.** Certifying rank $R$ costs about $R\log R$ bits. This is the truth for general $\{0,\pm1,\pm i\}$ matrices (ill-conditioned sign matrices exist); whether stabilizer functions do better is open and is the content of [[S41583]]. Error reduction gives $\ell\log n$ bits after $\ell$ levels. If the exact bound $\chi(T^{\otimes m})\ge2^{c_Tm}$ holds (it is the hypothesis S41570, not a theorem) and is the only input, the result is $\chi_\delta(T^{\otimes n})=\Omega(\log n/\log\log n)$. Even an ideal code reducing the error to $2^{-\Theta(n)}$ in one level would give at most $n/\log n$. The exact exponential bound is the wrong kind of input: it is coefficient-free, and approximate rank is a statement about norms.

A sharper form of 4.1, which may be usable: the map $x\mapsto v_x=(s_i(x))_{i\le R}$ has the property that **every integer relation $\sum_x\lambda_xv_x=0$ with $\|\lambda\|_1<\epsilon^{-1/2}$ is balanced**, meaning $\sum_{|x|\equiv a}\lambda_x=\sum_{|x|\equiv a+4}\lambda_x$ (weights mod 8) for $a=0,1,2,3$. Exactness is the same statement for all $\lambda$. So [[S41583]] asks whether the relation lattice of $R\le2^{c'm}$ stabilizer point-vectors is generated, over $\mathbb Q$, by relations of norm $2^{O(m)}$.

## 5. Other tools tried

- **Entrywise products.** Stabilizer functions are closed under pointwise multiplication, so $\chi(f\circ g)\le\chi(f)\chi(g)$; the Hadamard product in a product basis is a restriction of $\otimes$, so spectral points are submultiplicative under it too. From $g=\tau_m(1+\varepsilon)$ one gets $\tau_m=g\circ(g^{\circ8})^{\circ(-1/8)}$ exactly, and truncating the series gives error $\epsilon^{K+1}$ at rank $R^{O(K)}$. Precision per bit of rank does not improve.
- **Symmetrisation.** A span invariant under all $C_j$, $j\le q$, is a sum of magic-basis lines, so its distance to $T^{\otimes q}$ is $0$ or $1$: no near misses. But making a span invariant costs a factor $2^q$, more than $\chi(T^{\otimes q})$. Partial symmetrisation over a random subgroup of order $2^d$ multiplies the rank by $2^d$ and the off-plane error by $2^{-d/2}$, the sparsification trade-off $\chi_{\epsilon'}\lesssim(\epsilon/\epsilon')^2\chi_\epsilon$. This is an upper bound on how fast approximate rank can grow as the error shrinks, not a lower bound.
- **Killing terms in the instrument** (heuristic count, not carded). $K_cs=0$ for a stabilizer state $s$ only if the stabilizer group of $s$ meets that of the code with the wrong sign. States with support dimension below $2n/3$, or with low-rank quadratic phase, die in most branches. Full-support states of high phase rank survive every branch with exponentially small amplitude, and cannot be dropped because their coefficients are exponentially large. This is the same wall as in the norm-based rounds.
- **Coefficient complexity.** If the coefficients of an approximant lie in $\frac1H\mathbb Z[\zeta]$ and $\|c\|_1H^2\lesssim\epsilon^{-1}$, the approximation is exact (same norm argument, pointwise). Coefficients of best approximants are not controlled.
- **Capture numbers.** $\mathrm{cap}_W((ZT)^{\otimes m})$ is the Galois conjugate of $\mathrm{cap}_W(T^{\otimes m})$ in $\mathbb Q(\sqrt2)$, and $1-\mathrm{cap}_W(T^{\otimes m})\ge D^{-2}$ when nonzero, $D$ the denominator of the capture number. Near misses need large Gram denominators.

## 6. What a proof needs

Either a robust mechanism beyond rank–extent (the norm-based conjectures $\mathrm{EXT}_\gamma$, $\mathrm{FID}_\gamma$, $\mathrm{SRE}_\gamma$ of the ledger, now with the freedom $1-\mathrm{cap}\le n^{-C}$), or [[S41583]], or a robust form of the spectral gap at radius $2^{-BN}$ (the tiny-radius version of [[S41575]], sufficient by 3.3). Wave 2 of this round attacks these; see `00-brief.md`.
