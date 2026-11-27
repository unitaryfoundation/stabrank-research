# Line 12: robust gap at exponentially small radius from the spectral axioms

2026-11-26. Round 64, wave 2, line 12. Pure reasoning, nothing refereed. Card ids S41640 to S41658 are proposed in the hand-back and not added to the ledger.

## 0. Summary

The tiny-radius robust gap is **not proved and not refuted**. Neither (i) nor a countermodel (ii) at every exponential radius came out. What is proved:

- **Reformulation (Section 2).** For a spectral point $\phi$ define $\phi^\flat(\Psi)$ as the supremum of the levels $b$ such that $\phi>b^N$ on a ball of radius $2^{-BN}$ around $\hat\Psi^{\otimes N}$ for some $B$. Then $1\le\phi^\flat\le\phi$, and $\phi^\flat$ is monotone under arbitrary local maps, subadditive, submultiplicative and power-multiplicative (Proposition 2.6). These properties are all that the Liu–Zhou rank bound uses (Lemma 2.7). The tiny-radius gap in its $\phi$-form holds at $\Psi\in V_j$ if and only if $\phi^\flat(\Psi)>2^j$ (Theorem 2.8): it is the strict-gap hypothesis for $\phi^\flat$. It depends only on the orbit of $\Psi$, so the choice of representative (locally maximally mixed, phase state) changes $B$ only. The same construction for stabilizer rank gives $\tilde\chi^\flat$ with $2^{-j}\phi^\flat\le\tilde\chi^\flat\le\tilde\chi$; TE is $\tilde\chi^\flat(T)>1$, and postselection amplitudes are free at this radius (Proposition 2.10).
- **Two-party model (Section 3.1).** The distance from $\psi_\lambda^{\otimes N}$ to rank at most $\sum_{k\le K}\binom Nk$ is exactly $\Pr[\mathrm{Bin}(N,\lambda)>K]^{1/2}$. With cap $c^n$ the model is a countermodel at radius $2^{-BN}$ exactly for $B<B^*=\frac12D(\kappa_c\|\lambda)$, $h(\kappa_c)=\log_2c$, and robust for larger $B$. A large $B$ restores robustness; $B$ cannot be uniform in the witness ($B^*\to\infty$ as $\lambda\to0$). The stabilizer analogue is Proposition 3.8.
- **Explicit radii (Sections 3.2 to 3.4).** Gauge points: radius $\sigma_{\min}^N$. Quantum functionals: every $U$ within $\tau(\|g\Psi\|/\|g\|)^N$ of $\Psi^{\otimes N}$ has $\log_2F^\theta(U)\ge N(E^\theta(\widehat{g\Psi})-2\tau\log_2d)-1$, for any local map $g$ (Theorem 3.4). Support-determined functionals: radius $\mu^N$. So every explicitly known spectral point has $\phi^\flat=\phi$, and none of them has a gap (S41578).
- **Degree (Section 4).** The axioms give equations of degree about $e(D/\gamma)^N$ separating $\Psi^{\otimes N}$ from the sublevel set at level $b^N$, $\gamma=\phi(\Psi)/b$ (Corollary 4.2), but no normalisation. In the determinantal model the equations of minimal degree $n$ certify a radius of at most $1/(n\sqrt{n!})$, doubly exponential, where the truth is exponential (Proposition 4.4). A degree bound is not the right kind of information.
- **Zariski dichotomy (Section 2.8).** $\phi^\flat$ and $\tilde\chi^\flat$ have Zariski closed sublevel sets (Theorem 2.11). So the tiny-radius gap holds at a generic tensor of $V_j$ or at no tensor of $V_j$, and $\mathrm{TR}_\chi(\Psi)$ for one state $\Psi$ of any kind is equivalent to TE (S41583). The choice of witness offered by the brief changes $B$ and the rate, never the existence.
- **A barrier for uniform arguments (Section 3.6).** Exponential lower semicontinuity at the unit tensor, uniform over spectral points, would give asymptotic subrank $n^{1-\eta}$ on an open set of tensors. A proof must use low stabilizer rank or the particular $\phi$.

Main obstruction: scale invariance. Every exact statement about $\phi$ is blind to the size of coefficients, and in every known case the exponential radius comes from a unitarily invariant multiplicative quantity (singular values, marginal spectra) that the axioms do not provide and that, for marginals, cannot see the gap.

## 1. Setting and the target

**Notation.** $\phi$ is a spectral point on $S\supseteq\{A,B,C\}$ (definitions as in `01`, Section 1). A *format* is $V=V_A\otimes V_B\otimes V_C$ (one-dimensional at the other parties) with its Hilbert norm; $V^{\otimes N}$ is regrouped party by party. A *local map* is $L=L_A\otimes L_B\otimes L_C$ with arbitrary linear $L_X:V_X\to V'_X$; $\|L\|=\prod_X\|L_X\|_{\rm op}$ is its operator norm. For $b\ge0$,
$$X_b(V)=\{U\in V:\phi(U)\le b\}\qquad(\phi(0)=0).$$
$X_b(V)$ is a cone, it is mapped into $X_b(V')$ by every local map $V\to V'$, and it is closed (Proposition 4.1 derives this from the axioms). $\hat\Psi=\Psi/\|\Psi\|$. $h$ is the binary entropy, $D(\kappa\|\lambda)=\kappa\log_2\frac\kappa\lambda+(1-\kappa)\log_2\frac{1-\kappa}{1-\lambda}$.

**Two forms of the target**, for a unit vector $\Psi\in V_j$:

- $\mathrm{TR}_\chi(\Psi)$: there are $B$ and $\rho>1$ such that for all $N$, every $U\in V_{jN}$ with $\chi(U)<\rho^N$ has $\|U-\Psi^{\otimes N}\|>2^{-BN}$. This is the target of the brief.
- $\mathrm{TR}_\phi(\Psi)$: there are $B$ and $b>2^j$ such that for all $N$, every $U\in V_{jN}$ with $\|U-\Psi^{\otimes N}\|\le2^{-BN}$ has $\phi(U)>b^N$.

**Lemma 1.1 (PROVED).** If $\phi$ has EPR values at most $2^{2/3}$, then $\mathrm{TR}_\phi(\Psi)$ implies $\mathrm{TR}_\chi(\Psi)$ with the same $B$ and $\rho=b\,2^{-j}$.

*Proof.* By the rank bound S41568, $\chi(U)\ge2^{-jN}\phi(U)>\rho^N$ for every $U$ in the ball. $\square$

**Lemma 1.2 (PROVED from S41577, S41581 and one literature input).** If $\mathrm{TR}_\chi(\Psi)$ holds for some unit $\Psi\in V_j$, then for every $K$ and every $0<\delta\le\frac14$: $\chi_\delta(T^{\otimes n})\ge n^K$ for all large $n$. The witness need not be a Clifford+$T$ state.

*Proof.* Literature input (Ross–Selinger synthesis, as used in `02`, Section 1): $\tau_\epsilon(\Psi)\le C_j\log_2(1/\epsilon)$, hence $\tau_\epsilon(\Psi^{\otimes N})\le N\tau_{\epsilon/N}(\Psi)\le C_jN(\log_2N+\log_2(1/\epsilon))$. Fix $K$, let $N=\lceil(K\log_2n+1)/\log_2\rho\rceil$, $\epsilon=\delta_1=2^{-BN-1}$ and $m=\max(2^{10},\tau_\epsilon(\Psi^{\otimes N}))=O(\log^2n)$. $\mathrm{TR}_\chi$ says $\chi_{2^{-BN}}(\Psi^{\otimes N})\ge\rho^N\ge2n^K$, and S41577 gives $\chi_{\delta_1}(T^{\otimes m})\ge\chi_{\delta_1+\epsilon}(\Psi^{\otimes N})\ge2n^K$. In S41581, $\delta_\ell=7\delta\,56^{\ell/2}15^{-\ell(\ell+1)/2}m^{-\ell}\le2m^{-\ell/2}$ for $m\ge2^{10}$, so $\ell=\lceil2(BN+2)/\log_2m\rceil=O(\log n/\log\log n)$ levels give $\delta_\ell\le\delta_1$, and $15^\ell m=n^{o(1)}\le n$ for large $n$. Then $\chi_\delta(T^{\otimes n})\ge\chi_\delta(T^{\otimes15^\ell m})\ge\frac12\chi_{\delta_\ell}(T^{\otimes m})\ge\frac12\chi_{\delta_1}(T^{\otimes m})\ge n^K$, where the first step is monotonicity in the number of $T$ states (last line of the proof of Lemma 1.1 in `02`). $\square$

So the synthesis overhead $m=O(N^2)$ for a general witness costs nothing at the scale of the goal. Everything below concerns $\mathrm{TR}_\phi$, except Section 3.5. I found no way to use the low stabilizer rank of $U$ beyond Lemma 1.1 (Section 2.6).

## 2. Route (i): what the axioms give

Result of this section: no proof of $\mathrm{TR}_\phi$, but an exact reformulation. At exponentially small radius, robustness is a property of the orbit and not of the point (contrast `02`, Section 3.2), and the largest robust level is itself a functional $\phi^\flat\le\phi$ that satisfies every axiom used in the Liu–Zhou rank bound. $\mathrm{TR}_\phi$ is the strict gap for $\phi^\flat$.

### 2.1 Distances and rates

**Definition 2.0.** For a unit vector $\Psi\in V$, $b\ge0$ and $N\ge1$:
$$d_N(\Psi,b)=\min\{\|U-\Psi^{\otimes N}\|:U\in X_{b^N}(V^{\otimes N})\}\in[0,1],\qquad\beta_N(\Psi,b)=-\tfrac1N\log_2d_N(\Psi,b)\in[0,\infty].$$
The minimum exists because $X_{b^N}$ is closed and contains $0$. $\Psi$ is *exponentially robust at level $b$* if $\sup_N\beta_N(\Psi,b)<\infty$, that is, if there is $B$ with $d_N(\Psi,b)>2^{-BN}$ for all $N$.

Immediate facts (PROVED):
- (F1) $d_N$ is nonincreasing in $b$, so $\beta_N$ is nondecreasing in $b$.
- (F2) $d_N(\Psi,b)=1$ for $b<1$: a nonzero tensor restricts to a product vector, so $\phi\ge1$ on nonzero tensors and $X_{b^N}=\{0\}$.
- (F3) $d_N(\Psi,b)=0$ if and only if $\phi(\Psi)\le b$ (closedness and $\phi(\Psi^{\otimes N})=\phi(\Psi)^N$).
- (F4) $\mathrm{TR}_\phi(\Psi)$ holds if and only if $\Psi$ is exponentially robust at some level $b>2^j$.
- (F5) If $\sup_N\beta_N(\Psi,b)=\infty$ and $\phi(\Psi)>b$, then $\beta_N(\Psi,b)\to\infty$ along a sequence $N\to\infty$ (each single $\beta_N$ is finite by (F3)).

### 2.2 Robustness is monotone under restriction and invariant on orbits

**Lemma 2.1 (PROVED).** Let $\Psi\in V$ be a unit vector, $L:V\to V'$ a local map with $L\Psi\ne0$, $\Theta=L\Psi/\|L\Psi\|$ and $\kappa=\kappa(L,\Psi)=\|L\|/\|L\Psi\|\ge1$. Then for all $b$ and $N$:
$$d_N(\Theta,b)\le\kappa^N\,d_N(\Psi,b),\qquad\beta_N(\Theta,b)\ge\beta_N(\Psi,b)-\log_2\kappa.$$

*Proof.* Let $U\in X_{b^N}(V^{\otimes N})$ attain $d_N(\Psi,b)$ and put $U'=\|L\Psi\|^{-N}L^{\otimes N}U$. $L^{\otimes N}$ is a local map on the regrouped parties with operator norm $\|L\|^N$, so $\phi(U')\le\phi(U)\le b^N$ by monotonicity and scale invariance, and
$\|U'-\Theta^{\otimes N}\|=\|L\Psi\|^{-N}\|L^{\otimes N}(U-\Psi^{\otimes N})\|\le\kappa^N\|U-\Psi^{\otimes N}\|$. $\square$

**Corollary 2.2 (PROVED).** (1) If a restriction $\Theta$ of $\Psi$ is exponentially robust at level $b$, so is $\Psi$. (2) For an invertible local map $g$, $\Psi$ is exponentially robust at level $b$ if and only if $\widehat{g\Psi}$ is, and the rates differ by at most $\max(\log_2\kappa(g,\Psi),\log_2\kappa(g^{-1},\widehat{g\Psi}))$. (3) $\mathrm{TR}_\phi(\Psi)$ depends only on the orbit of $\Psi$ under invertible local maps.

So for $\mathrm{TR}_\phi$ the choice of representative inside one orbit (its locally maximally mixed point, or a phase-state point if it has one) changes $B$ and nothing else. Different orbits of the open set $\{\phi>2^j\}$ may still behave differently, but only on a proper Zariski closed set (Theorem 2.11). At constant radius this is false: in the two-party model the maximally entangled point is robust and the skew points of the same orbit are not (Section 3.1). For $\mathrm{TR}_\chi$ the argument does not apply, because $(g^{-1})^{\otimes N}$ does not preserve stabilizer rank.

### 2.3 Binomial transfer: one good approximant gives good approximants at every large $N$

**Lemma 2.3 (PROVED).** Let $\Psi\in V$ be a unit vector, $b\ge1$, $a\ge\max(\phi(\Psi),b)$, and $U_1\in V^{\otimes N_1}$ with $\phi(U_1)\le b^{N_1}$ and $\|U_1-\Psi^{\otimes N_1}\|\le\epsilon\le1$. Then for all $M\ge1$ and $0\le K\le M$ there is $U\in V^{\otimes N_1M}$ with
$$\|U-\Psi^{\otimes N_1M}\|\le3^M\epsilon^{K+1},\qquad\phi(U)\le b^{N_1M}\,2^M\big(2(a/b)^{N_1}\big)^K.$$

*Proof.* Put $E_1=\Psi^{\otimes N_1}-U_1$. Then $\|E_1\|\le\epsilon$, $\|U_1\|\le2$, and $\phi(E_1)\le\phi(\Psi)^{N_1}+\phi(U_1)\le2a^{N_1}$ by subadditivity (P2) and scale invariance. Expand $\Psi^{\otimes N_1M}=(U_1+E_1)^{\otimes M}=\sum_{S\subseteq[M]}T_S$, where $T_S$ has $E_1$ in the positions of $S$ and $U_1$ elsewhere, and let $U=\sum_{|S|\le K}T_S$. Since $\|T_S\|\le\epsilon^{|S|}2^{M-|S|}$,
$\|\Psi^{\otimes N_1M}-U\|\le\sum_{k>K}\binom Mk\epsilon^k2^{M-k}\le\epsilon^{K+1}\sum_k\binom Mk2^{M-k}=3^M\epsilon^{K+1}$.
By multiplicativity $\phi(T_S)\le(2a^{N_1})^{|S|}b^{N_1(M-|S|)}$, and by subadditivity
$\phi(U)\le b^{N_1M}\sum_{k\le K}\binom Mk\big(2(a/b)^{N_1}\big)^k\le b^{N_1M}2^M\big(2(a/b)^{N_1}\big)^K$. $\square$

The proof uses only subadditivity, submultiplicativity and scale invariance of $\phi$.

**Corollary 2.4 (PROVED).** Let $\Psi$ be a unit vector and $1\le b<b''$. If $\Psi$ is not exponentially robust at level $b$, then for every $B$ there is $N_0$ with $d_N(\Psi,b'')\le2^{-BN}$ for all $N\ge N_0$.

*Proof.* If $\phi(\Psi)\le b$ then $d_N(\Psi,b'')=0$. Otherwise let $a=\max(\phi(\Psi),b'')$, choose $\kappa\in(0,1]$ with $b_1:=b(a/b)^\kappa<b''$, and $b_2\in(b_1,b'')$. By (F5) there is $N_1$ with $2^{2/N_1}b_1\le b_2$ and $\kappa\,\beta_{N_1}(\Psi,b)\ge B+1+\log_23$. Apply Lemma 2.3 to a minimiser $U_1$ at $N_1$ (so $\epsilon=2^{-\beta_{N_1}N_1}$) with $K=\lfloor\kappa M\rfloor$, so that $K+1\ge\kappa M\ge K$:
$$\|U-\Psi^{\otimes N_1M}\|\le3^M\epsilon^{\kappa M}\le2^{-(B+1)N_1M},\qquad\phi(U)\le\big(b_1\,2^{(1+\kappa)/N_1}\big)^{N_1M}\le b_2^{N_1M}.$$
For $N=N_1M+r$ with $0\le r<N_1$ take $U\otimes\Psi^{\otimes r}$: the error is unchanged, and $\phi\le b_2^{N_1M}a^r\le b_2^Na^{N_1}$. For $N\ge(B+1)N_1$ the error is at most $2^{-(B+1)(N-r)}\le2^{-BN}$, and for $N\ge N_1\log a/\log(b''/b_2)$ the value is at most $b''^N$. $\square$

So failure of robustness along some sequence of $N$ at level $b$ becomes failure at every exponential radius, for all large $N$, at every higher level. There is no intermediate regime in which the answer depends on the subsequence.

### 2.4 The robust regularisation $\phi^\flat$

**Definition 2.5.** For a nonzero tensor $\Psi$: $\phi^\flat(\Psi)=\sup\{b\ge0:\hat\Psi\text{ is exponentially robust at level }b\}$.

By (F1) the set of robust levels is an interval starting at $0$; by (F2) and (F3), $1\le\phi^\flat(\Psi)\le\phi(\Psi)$. By Corollary 2.4:

- ($\ast$) for every $b''>\phi^\flat(\Psi)$ and every $B$: $d_N(\hat\Psi,b'')\le2^{-BN}$ for all large $N$;
- for every $b<\phi^\flat(\Psi)$ there is $B$ with $d_N(\hat\Psi,b)>2^{-BN}$ for all $N$.

$\phi^\flat=\phi$ on a tensor means that $\phi$ is *exponentially lower semicontinuous* there: for every $\eta>0$ there is $B$ such that $\phi\ge(\phi(\Psi)-\eta)^N$ on the ball of radius $2^{-BN}$ around $\hat\Psi^{\otimes N}$.

**Proposition 2.6 (PROVED).** For every spectral point $\phi$, the function $\phi^\flat$ satisfies:

1. (monotone) $\phi^\flat(L\Psi)\le\phi^\flat(\Psi)$ for every local map $L$ with $L\Psi\ne0$; in particular $\phi^\flat$ is invariant under invertible local maps and nonzero scalars;
2. (normalised) $\phi^\flat=1$ on nonzero product vectors, and $1\le\phi^\flat\le\phi$;
3. (submultiplicative) $\phi^\flat(\Psi\otimes\Psi')\le\phi^\flat(\Psi)\,\phi^\flat(\Psi')$;
4. (power-multiplicative) $\phi^\flat(\Psi^{\otimes m})=\phi^\flat(\Psi)^m$;
5. (subadditive) $\phi^\flat(\Psi\oplus\Psi')\le\phi^\flat(\Psi)+\phi^\flat(\Psi')$, hence $\phi^\flat(\Psi+\Psi')\le\phi^\flat(\Psi)+\phi^\flat(\Psi')$ in a common space.

*Proof.* (1) is Lemma 2.1 and Corollary 2.2(1). (2): $1\le\phi^\flat\le\phi$ was noted above and $\phi=1$ on product vectors.

(3) Let $\Psi,\Psi'$ be unit, $b>\phi^\flat(\Psi)$, $b'>\phi^\flat(\Psi')$ and $B$ arbitrary. By ($\ast$), for large $N$ there are $U,U'$ with $\phi(U)\le b^N$, $\phi(U')\le b'^N$ and errors at most $2^{-BN}$. Then $\phi(U\otimes U')\le(bb')^N$ and $\|U\otimes U'-\Psi^{\otimes N}\otimes\Psi'^{\otimes N}\|\le2^{-BN}\|U'\|+2^{-BN}\le3\cdot2^{-BN}$. So $\sup_N\beta_N(\Psi\otimes\Psi',bb')=\infty$ and $\phi^\flat(\Psi\otimes\Psi')\le bb'$.

(4) "$\le$" is (3). For "$\ge$": $X_{(b^m)^M}((V^{\otimes m})^{\otimes M})$ and $X_{b^{mM}}(V^{\otimes mM})$ are the same set, so $\beta_{mM}(\Psi,b)=\frac1m\beta_M(\Psi^{\otimes m},b^m)$. If $b^m>\phi^\flat(\Psi^{\otimes m})$, the right side is unbounded in $M$, so $\Psi$ is not exponentially robust at level $b$ and $b\ge\phi^\flat(\Psi)$.

(5) By (1) we may take $\Psi,\Psi'$ unit (rescaling one summand is an invertible local map). Let $b>\phi^\flat(\Psi)$, $b'>\phi^\flat(\Psi')$, $a\ge\max(\phi(\Psi),\phi(\Psi'),b,b')$, $\eta\in(0,\frac12)$ and $B$ arbitrary. By ($\ast$) there is $k_0$ such that for every $k\ge k_0$ there are $U_k,U'_k$ with $\phi(U_k)\le b^k$, $\phi(U'_k)\le b'^k$ and errors at most $2^{-Bk}$. For $N\ge k_0/\eta$ define $\tilde U_k=U_k$ if $k\ge\eta N$ and $\tilde U_k=\Psi^{\otimes k}$ if $k<\eta N$, and $\tilde U'_k$ likewise. Then for all $0\le k\le N$:
$$\phi(\tilde U_k)\le b^k(a/b)^{\eta N},\qquad\|\tilde U_k-\Psi^{\otimes k}\|\le2^{-B\eta N},\qquad\|\tilde U_k\|\le2 .$$
The tensor $(\Psi\oplus\Psi')^{\otimes N}$ is the orthogonal sum over $S\subseteq[N]$ of the blocks $\Psi^{\otimes S}\otimes\Psi'^{\otimes S^c}$. Let $U$ have block $\tilde U_{|S|}\otimes\tilde U'_{N-|S|}$ at $S$ (each block is embedded by a local map). Each block error is at most $3\cdot2^{-B\eta N}$, so $\|U-(\Psi\oplus\Psi')^{\otimes N}\|\le2^{N/2}\cdot3\cdot2^{-B\eta N}$, which is $3\cdot2^{-B\eta N}$ after normalising $\Psi\oplus\Psi'$ to a unit vector. By subadditivity and multiplicativity,
$$\phi(U)\le(a^2/bb')^{\eta N}\sum_k\binom Nkb^kb'^{N-k}=\big((b+b')(a^2/bb')^{\eta}\big)^N .$$
As $B$ is arbitrary, $\phi^\flat(\Psi\oplus\Psi')\le(b+b')(a^2/bb')^\eta$; let $\eta\to0$. The statement for $\Psi+\Psi'$ follows from (1) with the fold map $x\oplus y\mapsto x+y$ at every party. $\square$

Remarks.
- The small blocks ($|S|<\eta N$ or $>(1-\eta)N$) must be kept exact: an approximant of $\Psi^{\otimes k}$ has error $2^{-Bk}$, which is not small in $N$ for bounded $k$. This is the same effect that limits partial truncation in Section 3.1.
- $\phi^\flat$ is lower semicontinuous and its sublevel sets are Zariski closed (Theorem 2.11 below).
- OPEN: whether $\phi^\flat$ is supermultiplicative or superadditive (so, a spectral point), and whether $(\phi^\flat)^\flat=\phi^\flat$. OPEN even for $\Psi=E_{AB}$ and $\Psi=G$: whether $\phi^\flat(E_{AB})=\phi(E_{AB})$ and $\phi^\flat(G)=2$ for an abstract $\phi$.

### 2.5 The target is the strict gap for $\phi^\flat$

Call a function $F$ on tensors a *sub-spectral functional* if it has properties 1 to 5 of Proposition 2.6 (monotone, normalised, submultiplicative, power-multiplicative, subadditive). Spectral points, maxima of spectral points (asymptotic rank) and every $\phi^\flat$ are examples.

**Lemma 2.7 (PROVED).** The Liu–Zhou rank bound S41568 holds for sub-spectral functionals: if $F(E_{AB}),F(E_{BC}),F(E_{CA})\le2^{2/3}$, then $F(s)\le2^{n/3}$ for every $n$-qubit stabilizer state, $\chi(\psi)\ge2^{-n/3}F(\psi)$, and $\chi(\psi^{\otimes N})\ge(2^{-n/3}F(\psi))^N$.

*Proof.* The proof of Lemma 2.1 in `01` uses: invariance under invertible local maps and $F=1$ on product vectors (from 1, 2); $F(G)\le2$ and $F(\sum_ic_is_i)\le\sum_iF(s_i)$ (from 5 and scale invariance); $F(s)\le F(E)^eF(G)^g$ for the normal form (from 3, only the upper bound is needed); and $F(\psi^{\otimes N})=F(\psi)^N$ (from 4). Additivity and multiplicativity in full are never used. $\square$

**Theorem 2.8 (PROVED).** Let $\phi$ be a spectral point with EPR values at most $2^{2/3}$ and $\Psi\in V_j$ a unit vector. Then:

1. $\mathrm{TR}_\phi(\Psi)$ holds if and only if $\phi^\flat(\Psi)>2^j$.
2. $\phi^\flat$ is a sub-spectral functional with EPR values at most $2^{2/3}$. So $\mathrm{TR}_\phi$ for some witness is exactly the strict-gap hypothesis S41565 with $\phi^\flat$ in place of $\phi$.
3. If $\phi^\flat(\Psi)>2^j$, then for every $1<\rho<2^{-j}\phi^\flat(\Psi)$ there is $B$ with $\chi_{2^{-BN}}(\Psi^{\otimes N})\ge\rho^N$ for all $N$, and $\chi_\delta(T^{\otimes n})$ is superpolynomial in $n$ for every $\delta\le\frac14$.
4. The set $\{\Psi\in V_j:\phi^\flat(\Psi)>2^j\}$ is a union of orbits of invertible local maps, and it contains every tensor of $V_j$ that restricts to one of its elements.

*Proof.* (1) is (F4) and Definition 2.5: if $\phi^\flat(\Psi)>2^j$ pick $b\in(2^j,\phi^\flat(\Psi))$; conversely robustness at $b>2^j$ gives $\phi^\flat\ge b$. (2) is Proposition 2.6 with $\phi^\flat(E)\le\phi(E)$. (3) is Lemmas 1.1 and 1.2. (4) is Proposition 2.6(1). $\square$

What this buys. The question "does the gap survive at radius $2^{-BN}$" is now a question about one functional with the same formal properties as $\phi$, and it does not depend on the representative. What it does not buy: the axioms give $\phi^\flat\le\phi$ and nothing in the other direction. A proof of $\mathrm{TR}_\phi$ is a proof that $\phi$ is exponentially lower semicontinuous at one tensor above the cap.

### 2.6 The tools of the brief, one by one

- **(b) Subadditivity and scale invariance.** $\phi(\Psi^{\otimes N})\le\phi(U)+\phi(E)$ for $E=\Psi^{\otimes N}-U$. If $\phi(U)\le b^N$ then $\phi(E)\ge\phi(\Psi)^N-b^N$: the error term carries almost the whole value however small its norm. This is forced, not a defect of the argument: it is how Lemma 2.3 works. (**stalled**)
- **(c) Arbitrary local maps, one copy.** If $\Psi^{\otimes N}=\sum_{i\le M}L_iU$ with local maps $L_i$, then $\phi(U)\ge\phi(\Psi)^N/M$. Such a representation always exists (the local maps span $\mathrm{End}(V^{\otimes N})$). $M=1$ means $U$ restricts to $\Psi^{\otimes N}$, which for concise $\Psi$ holds only on the orbit. HEURISTIC parameter count: $M$ local maps have $3Md^2$ parameters against $d^3$ for the target ($d=2^{jN}$), so a generic $U$ in the ball needs $M\gtrsim d/3$, far above the available gain $(\phi(\Psi)2^{-j})^N\le2^{0.6jN}$. Low-rank $U$ are not generic, and I found no way to use that. (**stalled**)
- **(c) Local maps, splitting off copies.** If $U$ restricts to a product $U_1\otimes\dots\otimes U_{N'}$ with every $U_i$ in a fixed neighbourhood of $\Psi$ where $\phi>b$, then $\phi(U)>b^{N'}$; only constant accuracy per factor is needed. HEURISTIC count: killing the cross terms exactly costs a square root of the local dimension per split ($N'\le N/2$ for a generic neighbour), the same loss as in `02`, Section 3.3. Exponential closeness can be traded for copies (contract $N-N'$ copies with a product functional: relative error grows by $\mu^{-(N-N')}$, $\mu$ the product-state overlap of $\Psi$), but that only renames $N$. (**stalled**)
- **(a) Hadamard products.** For a phase state, $\Psi^{\otimes N}=U\circ(1+\varepsilon)^{\circ(-1)}$ gives $\phi(\Psi)^N\le\phi(U)\,\phi((1+\varepsilon)^{\circ(-1)})$. The second factor is $\phi$ of a tensor entrywise close to the all-ones product tensor, and closeness to a product gives no upper bound (generic neighbours of a product have maximal $\phi$). Writing it as $\Psi^{\otimes N}\circ U^{\circ(-1)}$ is circular, and the truncated series is the dead end recorded in `03`, Section 5. In the other direction, $\phi(U)\ge\phi(\overline\Psi^{\otimes N}\circ U)/\phi(\overline\Psi)^N$ moves the ball to the all-ones tensor but asks for a value above the maximum of the format. (**stalled**)
- **(d) Known values.** Unchanged from `02`, Sections 3.3 and 4. Theorem 3.4 below shows that the entropy mechanism does give exponential lower semicontinuity with an explicit radius, at every tensor, for the functionals where it applies; by S41578 those functionals have no gap.

### 2.7 The same regularisation for stabilizer rank

The construction of 2.1 to 2.4 uses only subadditivity, submultiplicativity and monotonicity, so it applies to $\chi$ with stabilizer maps in place of local maps.

**Definition 2.9.** For a unit vector $\Psi$ and $\rho\ge0$: $d^\chi_N(\Psi,\rho)=\min\{\|U-\Psi^{\otimes N}\|:\chi(U)\le\rho^N\}$ (a finite union of subspaces, so closed), and $\tilde\chi^\flat(\Psi)$ is the supremum of the $\rho$ for which there is $B$ with $d^\chi_N(\Psi,\rho)>2^{-BN}$ for all $N$.

**Proposition 2.10 (PROVED).**
1. $1\le\tilde\chi^\flat(\Psi)\le\tilde\chi(\Psi)=\lim_N\chi(\Psi^{\otimes N})^{1/N}$, and $\mathrm{TR}_\chi(\Psi)$ holds if and only if $\tilde\chi^\flat(\Psi)>1$. The target TE (S41583) is $\tilde\chi^\flat(T)>1$.
2. Lemma 2.3 and Corollary 2.4 hold for $\chi$: if $\rho''>\tilde\chi^\flat(\Psi)$ then for every $B$, $\chi_{2^{-BN}}(\Psi^{\otimes N})\le\rho''^N$ for all large $N$.
3. $\tilde\chi^\flat$ is scale invariant, submultiplicative, power-multiplicative, and subadditive: $\tilde\chi^\flat(\Psi+\Psi')\le\tilde\chi^\flat(\Psi)+\tilde\chi^\flat(\Psi')$ for vectors on the same qubits.
4. (postselection is free) If $L$ is a postselected stabilizer map ($\|L\|\le1$, $\chi(Lv)\le\chi(v)$) with $L\Psi\ne0$, then $\tilde\chi^\flat(\widehat{L\Psi})\le\tilde\chi^\flat(\Psi)$, whatever the success amplitude $\|L\Psi\|$.
5. If $\phi$ is a spectral point with EPR values at most $2^{2/3}$ and $\Psi\in V_j$: $2^{-j}\phi^\flat(\Psi)\le\tilde\chi^\flat(\Psi)$.
6. If $\Psi$ is prepared exactly by a Clifford circuit with $t$ $T$ gates, then $\tilde\chi^\flat(T)\ge\tilde\chi^\flat(\Psi)^{1/t}$. So $\mathrm{TR}_\chi$ at one exact Clifford+$T$ state is TE.

*Proof.* (1) For $\rho<1$ the set is $\{0\}$; and $d^\chi_N(\Psi,\rho)=0$ as soon as $\chi(\Psi^{\otimes N})\le\rho^N$, which happens for some $N$ when $\rho>\tilde\chi(\Psi)$. The two equivalences are the definitions (a level $\rho$ is robust with rate $B$ exactly when $\chi_{2^{-BN}}(\Psi^{\otimes N})>\rho^N$ for all $N$). (2) In Lemma 2.3 replace $\phi$ by $\chi$ and take $a\ge\max(\chi(\Psi),\rho)$, using $\chi(\Psi^{\otimes N_1})\le\chi(\Psi)^{N_1}$; the proof of Corollary 2.4 is unchanged when $\beta^\chi_N\to\infty$ along a sequence $N\to\infty$, and the remaining case $d^\chi_{N_1}(\Psi,\rho)=0$ for one $N_1$ is direct: $\chi(\Psi^{\otimes(N_1M+r)})\le\rho^{N_1M}\chi(\Psi)^r\le\rho''^{N_1M+r}$ for large $M$. (3) Submultiplicativity and power-multiplicativity are as in Proposition 2.6(3),(4). For subadditivity realise the direct sum with a flag qubit, $\Xi=|0\rangle\Psi+|1\rangle\Psi'$, and repeat the proof of Proposition 2.6(5): $\Xi^{\otimes N}$ is an orthogonal sum of $2^N$ blocks of norms $\|\Psi\|^k\|\Psi'\|^{N-k}$, each block is approximated to relative error $3\cdot2^{-B\eta N}$, so the total relative error is $3\cdot2^{-B\eta N}$ whatever the two norms are (no rescaling of a summand is needed, which would not be a stabilizer map), and $\chi$ of the sum of blocks is at most the sum over blocks of the products. This gives $\tilde\chi^\flat(\Xi)\le\tilde\chi^\flat(\Psi)+\tilde\chi^\flat(\Psi')$. The fold map is the projection of the flag qubit on $\langle+|$, a postselected stabilizer map with $L\Xi=(\Psi+\Psi')/\sqrt2$, so (4) gives the claim when $\Psi+\Psi'\ne0$. (4) As Lemma 2.1 with $\kappa=1/\|L\Psi\|$: the factor $\kappa^N$ changes the rate $B$ by $\log_2\kappa$ and not the level. (5) By S41568, $\chi(U)\le\rho^N$ implies $\phi(U)\le(2^j\rho)^N$, so $d^\chi_N(\Psi,\rho)\ge d_N(\Psi,2^j\rho)$. (6) Gate teleportation (`02`, proof of Lemma 1.1) gives a postselected stabilizer map $L$ with $LT^{\otimes t}=2^{-t/2}e^{i\theta}\Psi$; apply (4) and (3). $\square$

So at exponentially small radius the three losses that matter at constant radius (postselection amplitude, the representative in the orbit, and the subsequence of $N$) all disappear into $B$. The chain is
$$2^{-j}\phi^\flat(\Psi)\ \le\ \tilde\chi^\flat(\Psi)\ \le\ \tilde\chi(\Psi),\qquad2^{-j}\phi^\flat(\Psi)\ \le\ 2^{-j}\phi(\Psi)\ \le\ \tilde\chi(\Psi),$$
the exact Liu–Zhou theorem is the second line, and the approximate goal follows from $\tilde\chi^\flat(\Psi)>1$ for any single $\Psi$ (Lemma 1.2). Nothing here decides whether $\tilde\chi^\flat(\Psi)>1$.

### 2.8 Zariski dichotomy: the witness does not matter at all

The closedness argument for spectral points (Proposition 4.1) uses only power-multiplicativity, subadditivity and scale invariance. So it applies to the regularised functionals.

**Theorem 2.11 (PROVED).**

1. For every sub-spectral functional $F$, every format $V$ of dimension $D$ and every $b\ge1$, the cone $\{0\}\cup\{\Psi\in V:F(\Psi)\le b\}$ is Zariski closed: if $F(T)>b$ and $(F(T)/b)^n>\binom{n+D-1}n$, a homogeneous polynomial of degree $n$ vanishes on the cone and not at $T$. In particular $\phi^\flat$ is lower semicontinuous.
2. The same holds for $\tilde\chi^\flat$ on the space of $q$-qubit vectors ($D=2^q$).
3. For a spectral point $\phi$ with EPR values at most $2^{2/3}$ and each $j$: the set $\{\Psi\in V_j:\mathrm{TR}_\phi(\Psi)\}=\{\phi^\flat>2^j\}$ is Zariski open. It is empty, or it is dense and contains an exact Clifford+$T$ state and a phase state all of whose amplitudes are roots of unity.
4. TE (S41583) holds if and only if $\mathrm{TR}_\chi(\Psi)$ holds for at least one nonzero vector $\Psi$ on some number of qubits. If it holds, then for every $q\ge1$ the set of $q$-qubit vectors with $\tilde\chi^\flat>1$ is Zariski open and dense; for $q=1$ it is the complement of finitely many lines.
5. In particular $\mathrm{TR}_\phi(\Psi)$ at one tensor $\Psi\in V_j$, of any kind, implies TE.

*Proof.* (1) is the proof of Proposition 4.1 word for word: if $T^{\otimes n}=\sum_{i\le m}c_iS_i^{\otimes n}$ with $F(S_i)\le b$ and $m\le\binom{n+D-1}n$, then $F(T)^n=F(T^{\otimes n})\le\sum_iF(S_i)^n\le mb^n$. For $F=\phi^\flat$ the properties are Proposition 2.6. (2) The same computation with Proposition 2.10(3), where $T^{\otimes n}$ and the $S_i^{\otimes n}$ are vectors on $nq$ qubits.

(3) Zariski openness is (1) and Theorem 2.8(1). A nonempty Zariski open set is open and dense in the norm topology. Exact Clifford+$T$ states are dense in the unit sphere (universality; literature), so one of them lies in the set. The phase states form the real torus $\mathbb T=\{|\Psi_x|=1\ \forall x\}$, on which no nonzero polynomial vanishes identically, so the set meets $\mathbb T$ in a nonempty relatively open subset, and the points with root-of-unity coordinates are dense in $\mathbb T$.

(4) If $\tilde\chi^\flat(\Psi)>1$ for a $q$-qubit $\Psi$, then by (2) the set $\{\tilde\chi^\flat>1\}$ is a nonempty open set of $q$-qubit vectors, so it contains an exact Clifford+$T$ state $\Psi_0$, and Proposition 2.10(6) gives $\tilde\chi^\flat(T)\ge\tilde\chi^\flat(\Psi_0)^{1/t}>1$, which is TE by Proposition 2.10(1). Conversely, if $\tilde\chi^\flat(T)>1$ then $\tilde\chi^\flat(T^{\otimes q})=\tilde\chi^\flat(T)^q>1$, so the Zariski open set of (2) is nonempty for every $q$. A proper Zariski closed cone in $\mathbb C^2$ is a finite union of lines. (5) is Proposition 2.10(5) and (4). $\square$

Consequences.
- The freedom of the brief ("you may choose the witness") is empty in both forms: $\mathrm{TR}_\phi$ holds at a generic tensor of $V_j$ or nowhere in $V_j$, and $\mathrm{TR}_\chi$ holds at a generic $q$-qubit state for every $q$ or at no state at all. No special witness (generic, locally maximally mixed, phase state, Clifford+$T$) is easier than any other for the existence of $B$; they differ only in the value of $B$ and of the rate.
- TE is equivalent to: the set of single-qubit states with $\tilde\chi^\flat=1$ is finite up to scalars. By Proposition 3.8 the rate $\tilde\chi^\flat$ is not bounded away from $1$ near stabilizer states at any fixed $B$, but that is a statement about $B$, not about $\tilde\chi^\flat$.
- What remains for a proof is: the low stabilizer rank of $U$, or a property of the particular $\phi$ (Section 3.6).
- The mechanism behind (4), spelled out: if $\Psi$ is in the Zariski closure of a set $\mathcal D$ of states, then $\Psi^{\otimes n}=\sum_{i\le m}c_iS_i^{\otimes n}$ exactly, with $S_i\in\mathcal D$ and only $m\le\binom{n+D-1}n$ terms. Taking the $M$-th tensor power gives $m^M$ products of the $S_i^{\otimes n}$; the coefficients grow like $C_n^M$, which costs a constant in $B$, and $m^{1/n}\to1$. So the robust rate of $\Psi$ is at most the supremum of the robust rates on $\mathcal D$, for every Zariski dense $\mathcal D$ (exact Clifford+$T$ states, a small ball, the real points). At constant radius this fails, because the coefficients $c_i$ cannot be absorbed.

## 3. Route (ii): countermodels

Result of this section: no countermodel at every exponential radius. By Theorem 2.8 a countermodel with arbitrary local maps (tool (c)) needs a sub-spectral functional $F$ with $F^\flat<F$ across the cap. Every functional I can compute has $F^\flat=F$, with an explicit radius. What does exist: for each fixed $B$ a model and a witness that fail at radius $2^{-BN}$, so $B$ cannot be uniform in the witness.

### 3.1 The two-party model at exponentially small radius

Model $\mathsf M_2(c)$, $1<c<2$: elements are bipartite vectors, $\phi$ is the Schmidt rank (the only spectral point of two-party tensors), the free elements on $n+n$ qubits are the vectors of rank at most $c^n$ (closed under tensor products and local maps, capped by $\phi$; not closed under entrywise products, which the conclusion below does not need), and $\chi_c(U)$ is the least number of free elements with sum $U$. Then $\mathrm{rank}(U)\le c^n\chi_c(U)$. Witness: $\psi_\lambda=\sqrt\lambda|00\rangle+\sqrt{1-\lambda}|11\rangle$, $0<\lambda\le\frac12$, with $\phi(\psi_\lambda)=2>c$, so $\chi_c(\psi_\lambda^{\otimes N})\ge(2/c)^N$ exactly as in Liu–Zhou.

**Theorem 3.1 (PROVED; Eckart–Young and Chernoff).** Let $P_N=\psi_\lambda^{\otimes N}$ and $r_K=\sum_{k\le K}\binom Nk$ for $0\le K\le N$. Then
$$\min\{\|U-P_N\|:\mathrm{rank}(U)\le r_K\}=\Pr[\mathrm{Bin}(N,\lambda)>K]^{1/2}.$$
For $1<c<2$ let $\kappa_c\in(0,\frac12)$ be defined by $h(\kappa_c)=\log_2c$. Then
$$\lim_{N\to\infty}-\tfrac1N\log_2\min\{\|U-P_N\|:\mathrm{rank}(U)\le c^N\}=B^*(\lambda,c):=\begin{cases}\tfrac12D(\kappa_c\|\lambda)&\kappa_c>\lambda\\0&\kappa_c\le\lambda.\end{cases}$$

*Proof.* The squared Schmidt coefficients of $P_N$ are $\lambda^k(1-\lambda)^{N-k}$ with multiplicity $\binom Nk$, nonincreasing in $k$ because $\lambda\le\frac12$. By Eckart–Young the squared distance to rank at most $r$ is the sum of all but the $r$ largest; for $r=r_K$ these are the terms with $k>K$.

Upper bound on the limit of $\frac1N\log_2$ of the distance, for $\kappa_c>\lambda$: take $\kappa\in(\lambda,\kappa_c)$ and $K=\lfloor\kappa N\rfloor$. Then $r_K\le2^{Nh(\kappa)}<c^N$ and $\Pr[\mathrm{Bin}>K]\le2^{-ND((K+1)/N\|\lambda)}\le2^{-ND(\kappa\|\lambda)}$ (Chernoff, since $(K+1)/N\ge\kappa>\lambda$). Let $\kappa\to\kappa_c$.

Lower bound: take $\kappa\in(\max(\kappa_c,\lambda),\frac12)$ and $K=\lceil\kappa N\rceil$. For large $N$, $r_K\ge\binom NK\ge2^{Nh(\kappa)}/(N+1)\ge c^N$, so the squared distance is at least $\Pr[\mathrm{Bin}>K]\ge\binom N{K+1}\lambda^{K+1}(1-\lambda)^{N-K-1}\ge2^{-ND((K+1)/N\|\lambda)}/(N+1)$, and $(K+1)/N\to\kappa$. Let $\kappa\to\max(\kappa_c,\lambda)$, where $D(\lambda\|\lambda)=0$. For $\lambda=\frac12$ there is no such $\kappa$, and the squared distance is $1-\lfloor c^N\rfloor2^{-N}\to1$ directly. $\square$

**Corollary 3.2 (PROVED).** In $\mathsf M_2(c)$ with witness $\psi_\lambda$:

1. (failure below the threshold) If $B<B^*(\lambda,c)$, then for all large $N$ a single free element lies within $2^{-BN}$ of $P_N$. The exact free rank is at least $(2/c)^N$ and the approximate free rank at radius $2^{-BN}$ is $1$.
2. (robustness above it) If $\rho c<2$ and $B>B^*(\lambda,\rho c)$, then for all large $N$ every $U$ with $\chi_c(U)<\rho^N$ has $\|U-P_N\|>2^{-BN}$. For $B>\frac12\log_2(1/\lambda)$ every $U$ within $2^{-BN}$ has full rank $2^N$, so the exact rate $(2/c)^N$ survives.
3. (no uniform $B$) $B^*(\lambda,c)\ge\frac12\kappa_c\log_2(1/\lambda)-\frac12\to\infty$ as $\lambda\to0$. For every fixed $B$ there is a witness above the cap that is not robust at radius $2^{-BN}$.
4. (choice of witness) At $\lambda=\frac12$ the distance to rank at most $r$ is $(1-r2^{-N})^{1/2}$: robust at constant radius.

*Proof.* (1) and the first half of (2) are Theorem 3.1 with $\mathrm{rank}(U)\le c^N\chi_c(U)<(\rho c)^N$. Second half of (2): the smallest Schmidt coefficient of $P_N$ is $\lambda^{N/2}$ and Weyl's inequality keeps all $2^N$ singular values of $U$ positive. (3): $D(\kappa\|\lambda)\ge\kappa\log_2(1/\lambda)-h(\kappa)$. (4): all squared coefficients equal $2^{-N}$. $\square$

So the answer to the question in the brief is: **in the two-party model a large $B$ restores robustness, with the sharp threshold $B^*$**. The typical-subspace truncation is not the only approximant, but the optimal ones are all truncations to $k\le\kappa N$, and their error has the fixed exponential rate $\frac12D(\kappa\|\lambda)$. The model is a countermodel at constant radius (`02`, Section 3.2) and at radius $2^{-BN}$ for $B<B^*$, and it is not one for $B>B^*$.

### 3.2 Gauge points (flattening ranks)

**Proposition 3.3 (PROVED; Weyl).** Let $\Psi\in V$ be a unit vector, $X\in\{A,B,C\}$, and let the flattening $\Psi_X:V_X^*\to\bigotimes_{Y\ne X}V_Y$ have rank $r$ and smallest nonzero singular value $\sigma$. Every $U\in V^{\otimes N}$ with $\|U-\Psi^{\otimes N}\|<\sigma^N$ has flattening rank at least $r^N$. So the gauge point $R_X$ satisfies $R_X^\flat=R_X$, with rate $B=\log_2(1/\sigma)$ at every level.

*Proof.* The flattening of $\Psi^{\otimes N}$ is $\Psi_X^{\otimes N}$, with $r^N$ nonzero singular values, all at least $\sigma^N$. Singular values move by at most the operator norm of the perturbation, which is at most its Hilbert–Schmidt norm $\|U-\Psi^{\otimes N}\|$. $\square$

The same holds for any functional that dominates a flattening rank, at levels below that rank. In particular asymptotic rank is exponentially robust at every level $b<\max_XR_X(\Psi)$. Above the flattening ranks, which is exactly where the hypothetical gap lives ($\tilde R(\Psi)>2^j$, `01`, Section 5), I know of no robust lower bound for asymptotic rank at any radius.

### 3.3 The quantum functionals: an explicit radius at every tensor

Literature input (Christandl, Vrana and Zuiddam; quoted from memory, as in `01`, Section 4): for a probability vector $\theta$ on $\{A,B,C\}$ the quantum functional $F^\theta$ is a spectral point, and $F^\theta(t)\ge2^{E^\theta(t)}$ for every unit $t$, where $E^\theta(t)=\sum_X\theta_XH(t_X)$ and $t_X$ is the marginal of $|t\rangle\langle t|$ at $X$; moreover $\log_2F^\theta(t)=\sup_gE^\theta(\widehat{gt})$ over invertible local $g$. Fannes–Audenaert: $|H(\rho)-H(\sigma)|\le T\log_2(D-1)+h(T)$ for states on $\mathbb C^D$ at trace distance $T\le1-\frac1D$.

**Theorem 3.4 (PROVED from these inputs).** Let $\Psi\in V$ be a unit vector, $d=\max_X\dim V_X$, $g$ a local map with $g\Psi\ne0$, $s=g\Psi/\|g\Psi\|$, $\kappa=\|g\|/\|g\Psi\|$, and $0<\tau\le\frac14$. Then for every $N$ and every $U\in V^{\otimes N}$:
$$\|U-\Psi^{\otimes N}\|\le\tau\,\kappa^{-N}\ \Longrightarrow\ \log_2F^\theta(U)\ge N\big(E^\theta(s)-2\tau\log_2d\big)-1 .$$

*Proof.* Put $u'=\|g\Psi\|^{-N}g^{\otimes N}U$. Then $\|u'-s^{\otimes N}\|\le\kappa^N\|U-\Psi^{\otimes N}\|\le\tau$, so $u'\ne0$ and $u=u'/\|u'\|$ satisfies $\|u-s^{\otimes N}\|\le|1-\|u'\||+\|u'-s^{\otimes N}\|\le2\tau$. For unit vectors the trace distance of the projectors is $\sqrt{1-|\langle u,v\rangle|^2}\le\|u-v\|$, and partial traces do not increase it, so each marginal of $u$ is within $T\le2\tau\le\frac12$ of $(s^{\otimes N})_X=s_X^{\otimes N}$. Fannes–Audenaert on dimension at most $d^N$ gives $H(u_X)\ge NH(s_X)-2\tau N\log_2d-1$. Finally $F^\theta(U)\ge F^\theta(g^{\otimes N}U)=F^\theta(u)\ge2^{E^\theta(u)}$ by monotonicity and scale invariance, and $\sum_X\theta_X=1$. $\square$

**Corollary 3.5 (PROVED).** $(F^\theta)^\flat=F^\theta$. For a unit $\Psi$ and $b<F^\theta(\Psi)$, $\Psi$ is exponentially robust at level $b$ with every rate
$$B>B_\theta(\Psi,b):=\inf\{\log_2\kappa(g,\Psi):\ E^\theta(\widehat{g\Psi})>\log_2b\}.$$
If $E^\theta(\Psi)>\log_2b$ already (for instance at a locally maximally mixed point), then $g=1$, $\kappa=1$, and the radius is a constant: this is the Fannes mechanism of `02`, Section 4.

*Proof.* Choose $g$ with $E^\theta(s)>\log_2b$ and $\tau$ with $E^\theta(s)-2\tau\log_2d>\log_2b$; Theorem 3.4 gives $F^\theta(U)>b^N$ on the ball of radius $\tau\kappa^{-N}$ for large $N$, and small $N$ are covered by closedness. $\square$

Example. $\Psi_\lambda=\sqrt\lambda|000\rangle+\sqrt{1-\lambda}|111\rangle$, $\lambda\le\frac12$. With $g=\mathrm{diag}(t,1)$ at one party, $t=\sqrt{(1-\lambda)/\lambda}$: $g\Psi_\lambda=\sqrt{1-\lambda}(|000\rangle+|111\rangle)$, $E^\theta(s)=1$, $\kappa=t/\sqrt{2(1-\lambda)}=(2\lambda)^{-1/2}$. So every $U$ within $\tau(2\lambda)^{N/2}$ of $\Psi_\lambda^{\otimes N}$ has $F^\theta(U)\ge2^{(1-2\tau)N-1}$, for every $\theta$. The rate $\frac12\log_2\frac1{2\lambda}$ is of the right order: the sharp two-party threshold at level $c\to2$ is $\frac12D(\frac12\|\lambda)=\frac12\log_2\frac1{2\sqrt{\lambda(1-\lambda)}}$.

So the answer to "what radius does one get where everything is explicit" is: $2^{-BN}$ with $B=\log_2(\|g\|/\|g\Psi\|)$ for a local map $g$ that moves $\Psi$ to a point whose own marginal entropies certify the level. The mechanism is: Lemma 2.1 (move along the orbit at an exponential cost in radius) followed by a constant-radius continuous minorant at the good point.

**Proposition 3.6 (PROVED; the general form).** Let $\phi$ be a spectral point, $f$ a function on unit vectors with $\log_2\phi\ge f$, and suppose $f(u)\ge Nf_0-\epsilon(\tau)N-K$ whenever $\|u-s^{\otimes N}\|\le\tau$ for a unit vector $s=\widehat{g\Psi}$, with $\epsilon(\tau)\to0$. Then $\phi^\flat(\Psi)\ge2^{f_0}$, with rate $\log_2\kappa(g,\Psi)$. The proof is that of Theorem 3.4. Compared with `02`, Section 4: the minorant is needed at one point of the orbit, not at $\Psi$, and by S41578 it cannot be a function of the marginal spectra.

### 3.4 Models with fewer local maps

If tool (c) is dropped, there are more monotone functionals. The smallest class of local maps that still gives scale invariance, subadditivity (fold maps) and the Hadamard restriction is the class of *column-monomial* maps (each basis vector goes to a multiple of a basis vector, or to $0$). For that preorder the fixed-basis support functionals of Strassen, the support size, and the number of projectively distinct nonzero rows of a flattening are monotone and multiplicative (HEURISTIC: I checked monotonicity and multiplicativity for the row count and the support size, and rely on Strassen's theory for the support functionals). All of them are robust:

**Proposition 3.7 (PROVED).** Let $F$ be a function of the support of a tensor in a fixed product basis that is nondecreasing under enlarging the support, and $\mu=\min\{|\Psi_x|:\Psi_x\ne0\}$ for a unit vector $\Psi$. Every $U$ with $\|U-\Psi^{\otimes N}\|<\mu^N$ has $F(U)\ge F(\Psi^{\otimes N})$.

*Proof.* Every nonzero entry of $\Psi^{\otimes N}$ has modulus at least $\mu^N$, so $\mathrm{supp}(U)\supseteq\mathrm{supp}(\Psi^{\otimes N})$. $\square$

For the row count: two non-proportional rows of $\Psi^{\otimes N}$ are products of rows of $\Psi$ that are non-proportional in at least one factor, so the cosine of their angle is at most $\cos\alpha$, with $\alpha$ the smallest angle between non-proportional rows of $\Psi$, and their norms are at least $\nu^N$ ($\nu$ the smallest nonzero row norm). Making two of them proportional, or one of them zero, costs at least $\nu^N\sin(\alpha/2)$ (PROVED: if both rows move by less than $\delta$ and become proportional, then $\alpha\le2\arcsin(\delta/\nu^N)$). Again a fixed exponential rate.

In all these models the picture is the same: $\phi$ counts features of the tensor (singular values, support points, rows, a type class of the marginal spectrum), the features of $\Psi^{\otimes N}$ are products of features of $\Psi$, so they have size at least $c^N$, and lowering the count means destroying features. A functional that fails exponential lower semicontinuity has to be sensitive to structure of $\Psi^{\otimes N}$ below every exponential scale. I could not construct one, with or without tool (c).

### 3.5 What fails at fixed $B$ in the stabilizer setting

The skew-spectrum effect of Section 3.1 has an exact analogue for stabilizer rank, which bounds the pair $(B,\rho)$ of $\mathrm{TR}_\chi$ from above for every witness.

**Proposition 3.8 (PROVED).** Let $\Psi$ be a unit vector on $q$ qubits, $s$ a stabilizer state with $F=|\langle s,\Psi\rangle|^2\in(0,1)$, and $r_1=\chi(\Psi-\langle s,\Psi\rangle s)\le2^q$. For $0\le K\le N$:
$$\chi_{\epsilon_K}(\Psi^{\otimes N})\le\sum_{k\le K}\binom Nkr_1^k,\qquad\epsilon_K^2=\Pr[\mathrm{Bin}(N,1-F)>K].$$
Consequently, if $\mathrm{TR}_\chi(\Psi)$ holds with $(B,\rho)$, then $\log_2\rho\le h(\kappa)+\kappa\log_2r_1$ for every $\kappa\in(1-F,\frac12]$ with $D(\kappa\|1-F)>2B$.

*Proof.* Write $\Psi=\alpha s+\Psi_1$ with $\Psi_1\perp s$, $|\alpha|^2=F$, $\|\Psi_1\|^2=1-F$. Then $\Psi^{\otimes N}=\sum_{S\subseteq[N]}\alpha^{N-|S|}\Psi_1^{\otimes S}\otimes s^{\otimes S^c}$, the terms are pairwise orthogonal (two different $S$ differ at a position where one has $s$ and the other $\Psi_1$), the term $S$ has squared norm $F^{N-|S|}(1-F)^{|S|}$ and stabilizer rank at most $r_1^{|S|}$. Keep the terms with $|S|\le K$. For the consequence take $K=\lfloor\kappa N\rfloor$: the error is at most $2^{-ND(\kappa\|1-F)/2}\le2^{-BN}$ and the rank at most $2^{Nh(\kappa)}r_1^{\kappa N}$, which must be at least $\rho^N$. $\square$

So for fixed $B$ and witnesses approaching a stabilizer state ($F\to1$) the admissible $\rho$ tends to $1$: $D(\kappa\|1-F)>2B$ holds for $\kappa\approx2B/\log_2\frac1{1-F}\to0$. As in the two-party model, $B$ must grow with the witness, at least like $\frac12\kappa\log_2\frac1{1-F}$ for the $\kappa$ that the wanted rate $\rho$ requires. For $B\ge\frac12\log_2\frac1{1-F}$ the proposition says nothing. The same truncation with $\phi$ in place of $\chi$ and a decomposition $\Psi=\Psi_0+\Psi_1$, $\phi(\Psi_0)<b$, bounds $\beta_N(\Psi,b)$ from below for every spectral point; it is Lemma 2.3 with $N_1=1$.

### 3.6 A uniform proof from the axioms would settle an open problem on asymptotic subrank

A derivation of exponential lower semicontinuity from the axioms alone, not using the stabilizer rank of $U$ or a special witness, would give a rate $B$ that depends on the tensor and the loss $\eta$ but not on the spectral point. That uniform statement is strong.

**Proposition 3.9 (PROVED implication; Strassen duality as literature input).** Suppose that for every $\eta>0$ there is $B$ such that for every spectral point $\phi$ on $\{A,B,C\}$ and every $N$, every $U$ within $2^{-BN}$ of the unit vector $\hat G^{\otimes N}$, $G=|000\rangle+|111\rangle$, has $\phi(U)\ge2^{(1-\eta)N}$. Then for every $\eta>0$ and every $n=2^N$ there is a nonempty open set of tensors in $(\mathbb C^n)^{\otimes3}$ with asymptotic subrank at least $n^{1-\eta}$.

*Proof.* $G^{\otimes N}$ is the unit tensor of size $n$, and the asymptotic subrank is the minimum of $\phi$ over all spectral points (Strassen). The open ball is the set. $\square$

To my knowledge (from memory, not checked against the literature here) the best lower bound known for the asymptotic subrank on an open set of $n\times n\times n$ tensors is Strassen's $n^{2/3}$ for generic tensors, and whether it is $n^{1-o(1)}$ is open. The subrank itself is $\Theta(\sqrt n)$ on a dense open set (Derksen, Makam and Zuiddam, as quoted in `02`), so near the unit tensor the unit tensor itself cannot be recovered by restriction and any proof must be asymptotic.

This is a barrier only for uniform arguments. A special witness is not a way out (Theorem 2.11: the property holds generically or nowhere). It leaves two, and a proof of $\mathrm{TR}$ must take one: use that $U$ has low stabilizer rank, or use a property of the particular $\phi$ beyond the axioms (Proposition 3.6).

### 3.7 Conclusion of the section

- A countermodel at constant radius exists (`02`). A countermodel at radius $2^{-BN}$ exists for each fixed $B$ (Corollary 3.2(1), Proposition 3.8), with the witness depending on $B$.
- A countermodel at every exponential radius for one witness is equivalent to a sub-spectral functional $F$ and a tensor with $F^\flat<F$ (Theorem 2.8). It does not exist in the two-party model (Theorem 3.1), for gauge points (Proposition 3.3), for quantum functionals (Corollary 3.5), or for support-determined functionals (Proposition 3.7). These are all the spectral points of complex three-party tensors that I know explicitly.
- OPEN: is every spectral point exponentially lower semicontinuous ($\phi^\flat=\phi$)? Is asymptotic rank? A negative answer needs a new kind of functional; a positive answer for the point of S41565 is $\mathrm{TR}_\phi$ and gives the approximate goal.

## 4. Route (iii): quantitative lower semicontinuity

Result of this section: the axioms do give a structural bound on the degree of the equations of a sublevel set, exponential in $N$ at a tensor power. A degree bound cannot give a radius better than doubly exponential, even in the model where everything is known. The exponential radii of Section 3 come from unitarily invariant spectral data, not from a covariant.

### 4.1 The degree bound

For a subset $X$ of a Hilbert space $\mathcal V$ and $n\ge1$ let $W_n(X)=\mathrm{span}\{S^{\otimes n}:S\in X\}\subseteq\mathrm{Sym}^n\mathcal V$. A homogeneous polynomial of degree $n$ is $f(v)=\langle F,v^{\otimes n}\rangle$ with $F\in\mathrm{Sym}^n\mathcal V$, and $f$ vanishes on $X$ if and only if $F\perp W_n(X)$. So $T^{\otimes n}\notin W_n(X)$ if and only if some polynomial of degree $n$ vanishes on $X$ and not at $T$.

**Proposition 4.1 (PROVED; this is, as far as I remember, the argument of Christandl, Hoeberechts, Nieuwboer, Vrana and Zuiddam for the closedness of sublevel sets, with the degree made explicit).** Let $\phi$ be a spectral point (or any sub-spectral functional), $\mathcal V$ a format of dimension $D$, $b\ge1$ and $T\in\mathcal V$ with $\phi(T)>b$. If $(\phi(T)/b)^n>\binom{n+D-1}n$, there is a homogeneous polynomial of degree $n$ that vanishes on $X_b(\mathcal V)$ and not at $T$. Such $n$ exists, so $X_b(\mathcal V)$ is Zariski closed, hence closed.

*Proof.* Otherwise $T^{\otimes n}\in W_n(X_b)$, so $T^{\otimes n}=\sum_{i\le m}c_iS_i^{\otimes n}$ with $S_i\in X_b$ and $m\le\dim\mathrm{Sym}^n\mathcal V=\binom{n+D-1}n$. Regrouped party by party this is an identity between tensors, so $\phi(T)^n=\phi(T^{\otimes n})\le\sum_i\phi(S_i)^n\le\binom{n+D-1}nb^n$. The binomial coefficient is a polynomial in $n$, so the hypothesis holds for large $n$. $\square$

**Corollary 4.2 (PROVED).** Let $\Psi\in V$, $D=\dim V$, $b<\phi(\Psi)$, $\gamma=\phi(\Psi)/b$ and $\gamma^N>e$. Then $\Psi^{\otimes N}$ is separated from $X_{b^N}(V^{\otimes N})$ by a homogeneous polynomial of degree
$$n=\Big\lceil\frac{e\,D^N}{\gamma^N-e}\Big\rceil\approx e\,(D/\gamma)^N .$$

*Proof.* With $m=D^N$: $\binom{n+m-1}n\le(e(n+m-1)/n)^n$, and $e(n+m-1)/n<\gamma^N$ as soon as $n>e(m-1)/(\gamma^N-e)$. $\square$

For the matrix rank on $d\times d$ matrices this gives degree about $(d^2b/r)^N$ where the truth is $b^N+1$ (minors). The exponential growth in $N$ is necessary there.

### 4.2 From a polynomial to a distance, and what is missing

**Lemma 4.3 (PROVED).** Let $X\subseteq\mathcal V$ be a closed cone and $P$ a unit vector. For every $n$:
$$\mathrm{dist}(P,X)\ \ge\ \frac1n\,\mathrm{dist}\big(P^{\otimes n},W_n(X)\big)\ =\ \frac1n\max\{|f(P)|:f\text{ of degree }n,\ f|_X=0,\ \|F\|=1\}.$$

*Proof.* The nearest point $U\in X$ has $\|U\|\le1$ (on the ray through $U$ the nearest point is the orthogonal projection of $P$). Then $U^{\otimes n}\in W_n(X)$ and $\|P^{\otimes n}-U^{\otimes n}\|\le n\|P-U\|$ by telescoping. The equality is duality in $\mathrm{Sym}^n\mathcal V$. $\square$

The axioms control $n$ (Corollary 4.2) and say nothing about $\mathrm{dist}(P^{\otimes n},W_n)$. Reason: $W_n(X_b)$ is a submodule of $\mathrm{Sym}^n(V_A\otimes V_B\otimes V_C)$ under the local general linear groups. For two parties the decomposition is multiplicity-free, so a submodule is a sum of isotypic components and the distance is a norm of isotypic components of $P^{\otimes n}$, which is spectral data. For three parties the multiplicities are Kronecker coefficients, a submodule is a choice of subspaces of the multiplicity spaces, and the distance depends on the angle between that subspace and the component of $P^{\otimes n}$. Scale invariance of $\phi$ removes every handle on this angle: the proof of Proposition 4.1 shows $P^{\otimes n}\notin W_n$ by evaluating $\phi$ on a hypothetical decomposition, and $\phi$ does not see the size of its coefficients.

### 4.3 The determinantal model: a degree bound gives a doubly exponential radius

Take matrices, $X_r=\{\mathrm{rank}\le r\}$, and a unit vector $P$ with squared singular values $p_1\ge p_2\ge\dots$, $\sum_ip_i=1$. The true distance is $(\sum_{i>r}p_i)^{1/2}$.

**Proposition 4.4 (PROVED; uses the classical fact that the polynomials of degree $r+1$ vanishing on $X_r$ are the span of the $(r+1)$-minors).** With $n=r+1$:
$$\mathrm{dist}\big(P^{\otimes n},W_n(X_r)\big)^2=e_n(p_1,p_2,\dots)\le\frac1{n!},$$
where $e_n$ is the elementary symmetric polynomial. So the bound of Lemma 4.3 at the minimal degree is $\frac1n\sqrt{e_n(p)}\le\frac1{n\sqrt{n!}}$, for every $P$.

*Proof.* The minors $\det_{IJ}$ ($|I|=|J|=n$) correspond to $F_{IJ}\in\mathrm{Sym}^n$ of norm $1$ (the $n!$ monomials of a determinant are distinct and each symmetrised monomial of $n$ distinct variables has squared norm $1/n!$), pairwise orthogonal for different $(I,J)$. By the classical fact they form an orthonormal basis of $W_n(X_r)^\perp$, so the squared distance is $\sum_{I,J}|\det P_{IJ}|^2=\mathrm{tr}\,\Lambda^n(P^*P)=e_n(p)$ (Cauchy–Binet). Maclaurin's inequality gives $e_n(p)\le\binom mn m^{-n}\le1/n!$ for $m$ nonzero $p_i$. $\square$

At a tensor power, $r=\lfloor b^N\rfloor$ and $n\ge b^N$, so the certified radius is at most $2^{-\frac12n\log_2(n/e)}$, doubly exponential in $N$. This happens even at the maximally entangled witness, where the true distance is close to $1$: a polynomial of degree $n$ sees $n$ copies, and the antisymmetric component of $n$ copies of a state of rank $2^N$ has weight at most $1/n!$. The true exponential radius is recovered from polynomials only at much larger degree, $n\approx1/p_{r+1}$, by summing over all isotypic components with more than $r$ rows (HEURISTIC, from the concentration of the Schur–Weyl distribution of $\rho^{\otimes n}$ around the spectrum; not needed, since singular values give it directly).

### 4.4 Consequences for the general spectral point

- In the determinantal model the radius certified by the equations of minimal degree $n$ is at most $1/(n\sqrt{n!})$, with $n>b^N$ forced (no polynomial of degree at most $r$ vanishes on $X_r$). This is the scale of the Liouville bounds S41579 and S41585 ($R^{-R}$ for rank $R=\rho^N$). So a bound on the degree, which is what the axioms give (Corollary 4.2), is not the kind of information that yields $\mathrm{TR}$: in the one model where the equations are known, it yields a doubly exponential radius where the truth is exponential.
- For an abstract $\phi$ even a doubly exponential radius is not available, because the normalisation is missing (Section 4.2). HEURISTIC remark: for asymptotic rank the sublevel sets are invariant under field automorphisms of $\mathbb C$, so their ideals are defined over $\mathbb Q$, and a Liouville argument at a witness with entries in $\mathbb Z[\zeta]$ would apply; it needs a bound on the heights of the equations, and Proposition 4.1 gives none. (**stalled**)
- What gives the exponential radius in every known case is a unitarily invariant, multiplicative quantity attached to the functional: singular values for gauge points (Proposition 3.3), marginal spectra after moving along the orbit for quantum functionals (Theorem 3.4), entries for support functionals (Proposition 3.7). By S41578 marginal spectra cannot see a value above $2^{n/3}$. A proof of $\mathrm{TR}_\phi$ for the point of S41565 needs a new quantity of this kind, tripartite and continuous, in the sense of Proposition 3.6. Whether the construction behind S41562 to S41564 provides one can only be read off that construction.

## Hand-back

Checked against: `00` to `03` of this round only. The cards S41561 to S41585 have no dossiers yet, and I did not search `ledger/INDEX.md`. Literature inputs are quoted from memory and marked where used (Eckart–Young, Weyl, Chernoff, Fannes–Audenaert, quantum functionals, Strassen duality for subrank, determinantal ideals, Ross–Selinger). Nothing is refereed. Novelty unchecked: Proposition 4.1 is the known closedness argument, Theorem 3.1 is standard large deviations; I have not seen $\phi^\flat$, $\tilde\chi^\flat$ or Theorems 2.8, 2.11 and 3.4 stated; Theorem 2.11 is the closedness argument applied to the regularised functionals, and should be refereed first (it rests on Proposition 2.6(4),(5) and Proposition 2.10(3)).

### PROVED

- Lemma 1.2: $\mathrm{TR}_\chi(\Psi)$ for one unit $\Psi$ (any state, not only Clifford+$T$) gives $\chi_\delta(T^{\otimes n})\ge n^K$ for every $K$.
- Lemma 2.1, Corollary 2.2: at radius $2^{-BN}$, $\phi$-robustness is monotone under restriction and invariant on orbits of invertible local maps, at a cost $\log_2(\|L\|/\|L\Psi\|)$ in $B$.
- Lemma 2.3, Corollary 2.4: binomial transfer; failure along a subsequence at level $b$ is failure for all large $N$ at every level above $b$.
- Proposition 2.6, Lemma 2.7, Theorem 2.8: $\phi^\flat$ is monotone, normalised, submultiplicative, power-multiplicative and subadditive; the Liu–Zhou bound needs only these properties; $\mathrm{TR}_\phi(\Psi)$ if and only if $\phi^\flat(\Psi)>2^j$.
- Proposition 2.10: the same for stabilizer rank; TE is $\tilde\chi^\flat(T)>1$; postselection amplitude is free; $2^{-j}\phi^\flat\le\tilde\chi^\flat\le\tilde\chi$.
- Theorem 2.11 (strongest statement of the file): the sublevel sets of $\phi^\flat$ and of $\tilde\chi^\flat$ are Zariski closed. Hence $\mathrm{TR}_\phi$ holds at a generic tensor of $V_j$ or at none; $\mathrm{TR}_\chi(\Psi)$ for one state $\Psi$ of any kind is equivalent to TE; and $\mathrm{TR}_\phi$ at one tensor implies TE.
- Theorem 3.1, Corollary 3.2: two-party model, exact distance formula and sharp threshold $B^*(\lambda,c)=\frac12D(\kappa_c\|\lambda)$; large $B$ restores robustness; no $B$ uniform in the witness.
- Proposition 3.3, Theorem 3.4, Corollary 3.5, Proposition 3.6, Proposition 3.7: gauge points, quantum functionals and support-determined functionals are exponentially lower semicontinuous, with explicit rates $\log_2(1/\sigma)$, $\log_2(\|g\|/\|g\Psi\|)$, $\log_2(1/\mu)$.
- Proposition 3.8: binomial truncation around the nearest stabilizer state bounds the admissible $(B,\rho)$ of $\mathrm{TR}_\chi$.
- Proposition 3.9: a uniform form of exponential lower semicontinuity at the unit tensor gives an open set of tensors with asymptotic subrank $n^{1-\eta}$.
- Proposition 4.1, Corollary 4.2, Lemma 4.3, Proposition 4.4: degree bound $\approx e(D/\gamma)^N$ for the equations separating $\Psi^{\otimes N}$ from the sublevel set; in the determinantal model the minimal-degree equations certify a radius of at most $1/(n\sqrt{n!})$.

### OPEN

- $\mathrm{TR}_\phi$ for the point of S41565, that is $\phi^\flat(\Psi)>2^j$ for some $\Psi\in V_j$. Not proved, not refuted.
- Whether every spectral point (or asymptotic rank) has $\phi^\flat=\phi$. Whether $\phi^\flat$ is a spectral point, whether $(\phi^\flat)^\flat=\phi^\flat$, and whether $\phi^\flat=\phi$ at $E_{AB}$ and $G$.
- $\mathrm{TR}_\chi$ without $\mathrm{TR}_\phi$: no use of low stabilizer rank found.
- A model without robustness at every exponential radius: none found; none exists among the functionals listed above.

### Proposed cards (not added; one claim each)

| id | kind | claim | uses |
|---|---|---|---|
| S41640 | definition | $d_N$, exponential robustness, $\phi^\flat$, $\tilde\chi^\flat$, $\mathrm{TR}_\phi$, $\mathrm{TR}_\chi$, sub-spectral functional | S41561 |
| S41641 | lemma | Lemma 2.1 with Corollary 2.2 (restriction and orbit invariance) | S41640 |
| S41642 | lemma | Lemma 2.3 with Corollary 2.4 (binomial transfer) | S41640 |
| S41643 | proposition | Proposition 2.6 ($\phi^\flat$ is sub-spectral) | S41641, S41642 |
| S41644 | lemma | Lemma 2.7 (rank bound for sub-spectral functionals) | S41567, S41568 |
| S41645 | theorem | Theorem 2.8(1),(4): $\mathrm{TR}_\phi(\Psi)$ iff $\phi^\flat(\Psi)>2^j$, an orbit property | S41643 |
| S41646 | reduction | assumes $\mathrm{TR}_\chi(\Psi)$ for one $\Psi$; concludes $\chi_\delta(T^{\otimes n})\ge n^K$ for all $K$ (Lemmas 1.1, 1.2) | S41568, S41577, S41581 |
| S41647 | proposition | Proposition 2.10 ($\tilde\chi^\flat$; TE is $\tilde\chi^\flat(T)>1$) | S41640, S41642, S41583 |
| S41648 | theorem | Theorem 3.1 with Corollary 3.2 (two-party threshold $B^*$) | S41640 |
| S41649 | proposition | Proposition 3.3 (gauge points) | S41640 |
| S41650 | theorem | Theorem 3.4 with Corollary 3.5 (quantum functionals, explicit radius) | S41641 |
| S41651 | proposition | Proposition 3.8 (binomial truncation bound on $(B,\rho)$) | S41640 |
| S41652 | proposition | Proposition 3.9 (uniform version implies asymptotic subrank $n^{1-\eta}$ on an open set) | S41640 |
| S41653 | proposition | Proposition 4.1 with Corollary 4.2 (degree bound) | S41561 |
| S41654 | proposition | Lemma 4.3 with Proposition 4.4 (degree certificates give a doubly exponential radius in the determinantal model) | S41653 |
| S41655 | conjecture | $\phi^\flat(\Psi)>2^j$ for some $\Psi\in V_j$, for a point as in S41565 | S41565, S41640 |
| S41656 | conjecture | every spectral point of complex tensors is exponentially lower semicontinuous | S41640 |
| S41657 | theorem | Theorem 2.11(1),(2),(3): sublevel sets of $\phi^\flat$ and $\tilde\chi^\flat$ are Zariski closed; $\mathrm{TR}_\phi$ is generic or empty in $V_j$ | S41643, S41647, S41653 |
| S41658 | theorem | Theorem 2.11(4),(5): TE (S41583) holds iff $\mathrm{TR}_\chi(\Psi)$ for one nonzero $\Psi$; $\mathrm{TR}_\phi$ at one tensor implies TE | S41657, S41647, S41583 |

A reduction card "S41655 implies the approximate goal" is S41645 with S41646.

### Attempts

- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **reduced**: tiny-radius robust gap in $\phi$-form is the strict gap for the robust regularisation $\phi^\flat\le\phi$, a monotone, subadditive, submultiplicative, power-multiplicative functional; orbit-invariant; the axioms give no lower bound on $\phi^\flat$.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **reduced**: the same regularisation for stabilizer rank; TE is $\tilde\chi^\flat(T)>1$, postselection amplitude and choice of subsequence cost only $B$; any single state with $\tilde\chi^\flat>1$ gives the approximate goal.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **reduced**: special witnesses; $\phi^\flat$ and $\tilde\chi^\flat$ have Zariski closed sublevel sets, so the tiny-radius gap is generic or empty and $\mathrm{TR}_\chi$ at any one state is equivalent to TE; no witness is easier than another for the existence of $B$.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **partial**: two-party model with rank and a skew spectrum; exact distance $\Pr[\mathrm{Bin}(N,\lambda)>K]^{1/2}$, countermodel only for $B<\frac12D(\kappa_c\|\lambda)$, robust above; no $B$ uniform in the witness.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **partial**: explicit radius $\tau(\|g\Psi\|/\|g\|)^N$ for the quantum functionals (orbit move plus Fannes), $\sigma_{\min}^N$ for gauge points, $\mu^N$ for support functionals; all known spectral points are exponentially lower semicontinuous, none has a gap.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **barrier**: a proof from the axioms that is uniform in the spectral point would give asymptotic subrank $n^{1-\eta}$ on an open set of tensors (best known to me: $n^{2/3}$); a proof must use low stabilizer rank or the particular $\phi$ (a special witness does not help, Theorem 2.11).
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **barrier**: covariants and degree; the axioms bound the degree of separating equations by $e(D/\gamma)^N$ but not their normalisation, and in the determinantal model minimal-degree equations certify only a doubly exponential radius, the Liouville scale of S41579.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **stalled**: Hadamard products at a phase-state witness; the inverse factor $(1+\varepsilon)^{\circ(-1)}$ is near a product tensor, where $\phi$ has no upper bound; conjugating by $\overline\Psi^{\otimes N}$ costs $\phi(\overline\Psi)^N$.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **stalled**: exact recovery of $\Psi^{\otimes N}$ from a neighbour by sums of local maps, or splitting a neighbour into a product of near-copies; parameter counts give a square-root loss for generic neighbours and I found no use of low stabilizer rank.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **stalled**: countermodel at every exponential radius; needs a sub-spectral functional with $F^\flat<F$; none among rank, gauge points, quantum functionals, support functionals, row counts, with or without arbitrary local maps.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **stalled**: Liouville bound for sublevel sets of asymptotic rank (defined over $\mathbb Q$); needs heights of the equations, which the degree bound does not give.

### What I would try next

1. Read the construction behind S41562 to S41564 for a continuous tripartite minorant in the sense of Proposition 3.6 (needed at one point of the orbit only).
2. Decide $\phi^\flat(G)=2$ and $\phi^\flat(E_{AB})=\phi(E_{AB})$ for an abstract $\phi$: the smallest instance of the open question, and by Proposition 3.9 already tied to asymptotic subrank near the unit tensor.
3. Work with $\tilde\chi^\flat$ directly (lines 10 and 13): it has the binomial-transfer and postselection properties, and unlike $\phi^\flat$ it sees that $U$ has low stabilizer rank.
4. Use Theorem 2.11(4) in both directions. To prove TE it is enough to prove $\tilde\chi^\flat(\Psi)>1$ at one state of one's choice, on any number of qubits: pick the state where the integrality argument of S41585 is strongest, or a state with generic amplitudes where no integer relation is short. To refute TE one must approximate $\Psi^{\otimes N}$ with $2^{o(N)}$ stabilizer states to error $2^{-BN}$ for every $\Psi$ and every $B$, in particular every single-qubit state, hence (interpolating $N+1$ of them) every vector of the symmetric subspace: line 13 can test its constructions against that.
