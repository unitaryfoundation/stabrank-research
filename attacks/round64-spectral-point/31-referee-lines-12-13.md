# Referee report: lines 12 and 13 of round 64

Referee: independent agent (did not write notes 12 or 13). Method: reading and hand computation only, no code.

Files checked:

- `attacks/round64-spectral-point/13-adversary.md` (claims A1 to A4)
- `attacks/round64-spectral-point/12-tiny-radius-spectral.md` (claims B1 to B6)

Verdict scale: Correct, Minor (correct after a stated fix), Wrong (failing step given).

## A1. Theorem 6.1 (note 13)

**Verdict: Correct.** Three cosmetic points, listed at the end.

**Lower bound.** A span $W$ with $R=\chi_\delta(T^{\otimes m})$ generators at distance at most $\delta$ has $\mathrm{cap}_W\ge1-\delta^2$ and $\dim W\le R$, so $\varrho_m\le\varrho(W)\le R/(1-\delta^2)$. Correct.

**The symmetries.** I recomputed: with $C=(X+Y)/\sqrt2$, $CXC=Y$, so $C$ is Clifford; $XT=(\zeta,1)/\sqrt2$, $YT=(-i\zeta,i)/\sqrt2$, and $\zeta(1-i)=\sqrt2$, $1+i=\sqrt2\zeta$ give $CT=T$; $C$ anticommutes with $Z$, so $CZT=-ZT$. Hence $C^hT_S=(-1)^{|h\cap S|}T_S$, the $C^h$ commute and square to $1$, and $\{C^h:h\in H\}$ is a group of Clifford unitaries of order $|H|$.

**Which components survive.** $2^{-d}\sum_{h\in H}(-1)^{\langle h,S\rangle}=[S\in H^\perp]$, so $g_H=\sum_{S\in L}e_ST_S$ with $L=H^\perp$: exactly the components in $L$ survive, with their coefficients unchanged. The component $S=[m]$ along $(ZT)^{\otimes m}$ survives if and only if every $h\in H$ has even weight. It plays no special role here: for a uniform $L$ of codimension $d\ge1$ it is kept with the same probability $\frac{2^{m-d}-1}{2^m-1}$ as any other nonzero $S$. This does not contradict the Galois statement used in note `03` (no stabilizer map separates $T^{\otimes m}$ from $(ZT)^{\otimes m}$): the average over $H$ is not a stabilizer map, it is a sum of $|H|$ Cliffords and is paid for by the factor $|H|$ in the rank. If $g_H\propto T_\emptyset$ then the span $\sum_hC^hW$ contains $T_{[m]}$ as well (Proposition 2.1), which is consistent, because that span is larger than the line of $g_H$.

**Expectation.** For $g=P_WT^{\otimes m}$: $e_\emptyset=\langle T^{\otimes m},P_WT^{\otimes m}\rangle=c$ and $\|g\|^2=c$, so $\sum_{S\ne\emptyset}|e_S|^2=c-c^2$. $GL_m(\mathbb F_2)$ is transitive on nonzero vectors, so a uniform subspace of dimension $m-d$ contains a fixed $S\ne\emptyset$ with probability $\frac{2^{m-d}-1}{2^m-1}$, which is $<2^{-d}$ for $d\ge1$ and $=1$ for $d=0$. Hence some $L$ has $\sum_{S\in L\setminus\emptyset}|e_S|^2\le2^{-d}(c-c^2)$ and $\|g_H/c-T^{\otimes m}\|^2\le2^{-d}\frac{1-c}c$. Correct.

**Rank count.** $g_H\in\sum_{h\in H}C^hW$, and each $C^hW$ is spanned by $R$ stabilizer states. So $\chi(g_H)\le|H|\,R=2^dR$. Correct. (With $R=\dim W$: a stabilizer span of dimension $R$ has a basis of $R$ stabilizer states.)

**The factor 2.** Right. Let $x=\frac{1-c}{c\delta^2}$. If $x\le1$ take $d=0$: rank $R\le R/c$. If $x>1$ the least $d$ with $2^d\ge x$ has $2^d<2x\le\frac2{c\delta^2}$. The 2 is only the rounding of $|H|$ to a power of two; the proof gives the slightly sharper $\chi_\delta\le\max(1,2x)\dim W$. For $\delta<1$ the maximum $\max(1,2\delta^{-2})$ is always $2\delta^{-2}$.

**Best approximant or any vector?** Any $g\in W$ with $\langle T^{\otimes m},g\rangle\ne0$ works: $\|g_H/e_\emptyset-T^{\otimes m}\|^2=|e_\emptyset|^{-2}\sum_{S\in L\setminus\emptyset}|e_S|^2$, with expectation at most $2^{-d}(1/c_g-1)$, $c_g=|\langle T^{\otimes m},g\rangle|^2/\|g\|^2$. By Cauchy–Schwarz $c_g\le c$ with equality exactly for multiples of $P_WT^{\otimes m}$. So the projection is needed only to get the constant $c=\mathrm{cap}_W$; a different vector gives the same statement with $c_g$ in place of $c$.

**Side claims.** $P_{W\otimes W'}=P_W\otimes P_{W'}$ and products of stabilizer states are stabilizer states, so $\varrho_{n+n'}\le\varrho_n\varrho_{n'}$. $\varrho_n\le\xi^n$ by $|+\rangle^{\otimes n}$ ($|\langle+|T\rangle|^2=|1+\zeta|^2/4=F$), $\varrho_n\le\chi(T^{\otimes n})$ by an exact decomposition, $\varrho_n>1$ because $T^{\otimes n}$ is not a stabilizer state. $\mathrm{cap}_W=b^*G^{-1}b\le\|b\|^2/\lambda_{\min}\le RF^n/\lambda_{\min}$ gives $\varrho(W)\ge\lambda_{\min}\xi^n$ (this one uses the fidelity input).

**Hand checks.** $m=1$: $\varrho_1=\xi$ (one state: $\xi$; two states: $2$). $\chi_\delta(T)=1$ exactly when $\delta^2\ge1-F$, and $(1-\delta^2)\xi\le F\xi=1$ there, with equality at $\delta^2=1-F$; for smaller $\delta$ the left side is below $\xi<2$. $m=2$, $W=\mathbb C|{+}{+}\rangle$, $d=1$: the best $L$ is $\{\emptyset,[2]\}$, $H=\{00,11\}$, error$^2=((1-F)/F)^2=0.0294$, and the true squared distance of $T^{\otimes2}$ to $\mathrm{span}(u_{00},u_{11})$ is $1-\frac43F^2=0.0286$ (computed in A3 below). Consistent.

**Cosmetic.** (i) The minimum defining $\varrho_m$ should be over spans with positive capture. (ii) The proof needs $d\le m$; if the least $d$ with $2^d\ge x$ exceeds $m$, use $d=m$ ($L=0$, error $0$, rank $2^mR<xR$). (iii) "probability below $2^{-d}$" is "at most" at $d=0$. None affects the statement. Corollary 6.2 follows from the theorem as written; I checked (a), (b) and (d).

## A2. Proposition 2.1 and Corollary 2.2 (note 13)

**Verdict: Correct.**

**Setup.** $\zeta^{|x|}=i^{|x|/2}$ for even weight and $\zeta\,i^{(|x|-1)/2}$ for odd weight, so $\tau_m=\sigma_0+\zeta\sigma_1$, $Z^{\otimes m}\tau_m=\sigma_0-\zeta\sigma_1$; the supports are disjoint and each has $2^{m-1}$ points.

**Item 1.** $W$ is spanned by vectors of $\mathbb Z[i]^N$, so it is the kernel of a matrix $M$ over $\mathbb Q(i)$, and $W\cap P_m$ is the kernel of the $\mathbb Q(i)$-matrix $[M\sigma_0\mid M\sigma_1]$ on $\mathbb C^2$. The complex kernel of a rational matrix is the complexification of its rational kernel, so it is $0$, $\mathbb C^2$ or a rational line. Correct.

**Item 2.** $\zeta\notin\mathbb Q(i)$ because $i$ is not a square in $\mathbb Q(i)$. An irrational line in the kernel forces the kernel to be $\mathbb C^2$. Both rank statements follow: a span containing $\tau_m$ contains $P_m$, so $\chi(\phi_t)\le\chi(\tau_m)$ for all $t$ including $\infty$; a span containing an irrational $\phi_t$ contains $\tau_m$.

**Item 3.** $Z^{\otimes m}\phi_t=\phi_{-t}$, and $\phi_t,\phi_{-t}$ are independent for $t\notin\{0,\infty\}$. $W+Z^{\otimes m}W$ has $2R$ generators and contains $P_m$. Correct.

**Item 4.** With $u=(1,\zeta)/\sqrt2$ and $v=(1,t)$: $1-\frac{|1+\bar t\zeta|^2}{2(1+|t|^2)}=\frac{1+|t|^2-2\mathrm{Re}(\bar t\zeta)}{2(1+|t|^2)}=\frac{|t-\zeta|^2}{2(1+|t|^2)}$. Correct.

**Corollary 2.2.** $aT_\emptyset+bT_{[m]}=2^{-m/2}[(a+b)\sigma_0+(a-b)\zeta\sigma_1]$, so $t=\zeta\frac{a-b}{a+b}$ and $t\in\{0,\infty\}$ iff $a=\pm b$. The rest is items 1 to 4. Finiteness: a span with fewer than $\chi(\tau_m)$ generators does not contain $P_m$, so it contributes at most one $t$, and there are finitely many spans.

**Examples redone by hand.** $m=3$: $\phi_1=(1,1,i,i)$ on weights $0,1,2,3$, $(-1)^{e_2}=(1,1,-1,-1)$, and $\frac{1+i}2\pm\frac{1-i}2=1,\ i$. $\langle\tau_3,\phi_1\rangle=1+3\zeta^{-1}+3+\zeta^{-1}=4(1+\zeta^{-1})$, fidelity $16(2+\sqrt2)/64=F$. $|1+3\zeta|^2=|3i+\zeta^3|^2=10+3\sqrt2$, capture $\frac{10+3\sqrt2}{16}=0.8902$, distance $0.3314$. $m=2$, $t=1+i$: $\phi=(1,1+i,1+i,i)$, the two-term decomposition holds coordinate by coordinate, overlap $2+2\sqrt2$, fidelity $(12+8\sqrt2)/24=0.9714$. All as stated. The $m=3$ example is consistent with item 3: $\frac12\chi(T^{\otimes3})=1.5\le2$.

## A3. Theorem 5.5' and Proposition 5.3 (note 13)

### Theorem 5.5'. Verdict: Correct.

- $\langle u_0,u_1\rangle=\frac{1+i}2=\rho\zeta$, so the $u'_A=\zeta^{-|A|}u_A$ have the real Gram matrix $K(A,B)=\rho^{d(A,B)}$. $u'_0+u'_1=\frac1{\sqrt2}(1+\zeta^{-1},1+\zeta)=(1+\zeta^{-1})T$, so $|c|^2=\frac1{2+\sqrt2}=\frac1{2(1+\rho)}$ and $T^{\otimes m}=c^m\sum_Au'_A$.
- $b_A=c^m\sum_B\rho^{d(A,B)}=c^m(1+\rho)^m$ for every $A$, and $|c|^{2m}(1+\rho)^{2m}=(\frac{1+\rho}2)^m=F^m$. The $u'_A$ are a basis, so $K_{\mathcal A}$ is invertible and $\mathrm{cap}=F^m\,\mathbf 1^TK_{\mathcal A}^{-1}\mathbf 1=F^m\max_\mu|\sum\mu|^2/\mu^*K\mu$.
- $\rho J+(1-\rho)I$ has diagonal $1$ and off-diagonal $\rho$; expanding the tensor product gives $\mu^*K\mu=\mathbb E_U\|\mu_U\|_2^2$ with each coordinate in $U$ with probability $1-\rho$. The marginal $\mu_U$ has the same total mass and at most $\min(R,2^{|U|})$ nonzero values, so Cauchy–Schwarz gives the first inequality. $\max(R^{-1},2^{-j})\ge R^{-1}$ and $\mathbb E2^{-j}=(\rho+\frac{1-\rho}2)^m=F^m$ give the second.
- Refinement: if $2^j\ge2R$ then $R^{-1}-2^{-j}\ge\frac1{2R}$. From $1-\delta^2\le F^m/(F^m+\frac p{2R})$, $p=\Pr[j\ge1+\log_2R]$, one gets $\frac p{2R}\le\frac{\delta^2}{1-\delta^2}F^m$. The claim $p=1-o(1)$ needs a word: it holds when $\log_2R\le(1-\rho)m-\omega(\sqrt m)$, and otherwise $R\ge2^{(0.29-o(1))m}$ is far above $\xi^m=2^{0.228m}$ anyway. Fine.
- Hand check, $m=2$, $\mathcal A=\{00,11\}$: $\mathbb E\max(\frac12,2^{-j})=\rho^2+\frac12(1-\rho^2)=\frac34$, bound $\frac43F^2=0.9714$; exact value $F^2\,\mathbf 1^T\begin{pmatrix}1&\frac12\\\frac12&1\end{pmatrix}^{-1}\mathbf 1=\frac43F^2$. Equality, and it agrees with Example 2.4. $\mathcal A=\{00,01\}$: exact capture $F^2\cdot\frac2{1+\rho}=F$, below the bound.

The conclusion "at least $(1-\delta^2)\xi^m$ terms, arbitrary complex coefficients" is proved. It does not use the fidelity input.

### Proposition 5.3. Verdict: Correct as an implication, but its hypothesis is false. The lead is closed.

**The implication.** (a), (b): N2(a) with PC or PC$_\gamma$ gives $R^{C+1}\ge\frac{(1-\delta)^2}{(1+\delta)^2}\xi^m$, respectively $R^\gamma+\ln R\ge m\ln\xi-O_\delta(1)$, hence $R\ge(c_\delta m)^{1/\gamma}$. (c): $\|c\|_2^2\le1/\lambda_{\min}$, $\|c\|_1^2\le R/\lambda_{\min}$, $1=\sum_ic_i\langle\psi,\hat s_i\rangle$. All three steps are right.

**The hypothesis fails.** I checked the gadget of note `10`, Section 6 independently and converted it to a Gram statement. On a 2-flat $\{a,b,c,d\}$ the functions $f=(1,1,1,-1)$ (the sign $(-1)^{t_1t_2}$), $p=\delta_a-\delta_b$, $p'=\delta_a-\delta_c$ are stabilizer functions, and a functional kills all three iff $\lambda_a=\lambda_b=\lambda_c$ and $\lambda_d=3\lambda_a$. Chain $n$ disjoint flats with the links $\delta_{d_t}-\delta_{a_{t+1}}$ (two-point supports, stabilizer). These $4n-1$ functions span the hyperplane $W=\{g:\sum_x\lambda^0_xg(x)=0\}$ of the functions on the $4n$ points, with $\lambda^0=3^{t-1}$ at $a_t,b_t,c_t$ and $3^t$ at $d_t$. $\lambda^0$ is real, so it is also the Hermitian normal of $W$, and
$$\mathrm{dist}_2(\delta_{a_1},W)^2=\frac1{\|\lambda^0\|_2^2}=\frac1{\sum_{t\le n}(3\cdot9^{t-1}+9^t)}=\frac2{3(9^n-1)}.$$
Add $\delta_{a_1}$ to the family: $R=4n$ linearly independent stabilizer states (on any number $d$ of qubits with $2^d\ge4n$). For any Gram matrix, $\lambda_{\min}(G)\le\mathrm{dist}(\hat s_i,\mathrm{span}_{j\ne i}\hat s_j)^2$ (test vector with $c_i=1$). Therefore
$$\Lambda(4n)\le\frac2{3(9^n-1)},\qquad\text{so}\qquad\Lambda(R)\le\frac2{3(9^{\lfloor R/4\rfloor}-1)}\approx e^{-0.549R}$$
($\Lambda$ is nonincreasing: add an orthogonal state on a new qubit). Check at $n=1$: $\lambda^0=(1,1,1,3)$, distance squared $\frac1{12}$, and indeed $\delta_a-\frac1{12}(1,1,1,3)=\frac14f+\frac13p+\frac13p'$.

Consequences for note 13:
- PC ($\Lambda(R)\ge R^{-C}$) is false, and PC$_\gamma$ is false for every $\gamma<1$, in particular for every $\gamma<\frac12$. Proposition 5.3 is vacuous. With $\gamma=1$ it would give only $R=\Omega(m)$.
- The sentences "Best construction: $\Lambda(R)\le\pi^2/2R^2$" (Section 0), "nothing I can build goes below $R^{-2}$" (5.2), "I have not found it refuted" (after 5.3) and formulation 2 of Section 7 must be withdrawn. Proposed cards S41668 (PC$_\gamma$) should be recorded as refuted and S41669 dropped; S41667 is true but its upper bound is far from sharp.
- Consistent with the note's own lower bound $\lambda_{\min}\ge e^{-1}2^{-\sum k_i}$: here $\sum k_i=5n-1$ and $9^{-n}=2^{-3.17n}$.
- The inequality $\varrho(W)\ge\lambda_{\min}(G)\xi^n$ of Theorem 6.1 stays true; with the corrected $\Lambda$ the bound $\varrho_n\ge\min_R\max(R,\Lambda(R)\xi^n)$ is linear in $n$ at best. What survives of the lead is only the $T$-specific alignment question (note 13, Section 7), not a conditioning statement for $G$ alone.

## A4. Necessary conditions N1 to N5 (note 13)

**Verdict: Correct** (all five). N1 and N2 use the fidelity input $|b_i|^2\le F^m$ (Bravyi, Browne, Calpin, Campbell, Gosset, Howard: multiplicativity of the stabilizer fidelity for products of one-qubit states), which I confirm from memory.

**N1.** $|\langle T^{\otimes m},g\rangle|\ge1-\delta$ and $|\langle T^{\otimes m},g\rangle|\le\|c\|_1\max_i|b_i|\le\|c\|_1F^{m/2}$. Correct.

**N2.** (a) $(1+\delta)^2\ge\|g\|^2=c^*Gc\ge\lambda_{\min}\|c\|_1^2/R$, then N1. (b) $P_W=AG^{-1}A^*$, so $\mathrm{cap}=b^*G^{-1}b=\sum_k|\langle v_k,b\rangle|^2/\lambda_k\ge1-\delta^2$; the eigenvalues above $2RF^m$ contribute at most $\|b\|^2/(2RF^m)\le\frac12$. Correct.

**N3.** (a) $\sum_Sp_S=\mathrm{tr}\,P_W=R$ since the magic basis is orthonormal. (b) $\det\tilde G$ is a positive real element of $\mathbb Z[i]$, so a positive integer, and $\mathrm{adj}(\tilde G)$ has entries in $\mathbb Z[i]$. $u^*\tilde G^{-1}u$ is real and in $\frac1{\det\tilde G}\mathbb Z[i]$, hence in $\frac1{\det\tilde G}\mathbb Z$. For $\kappa'=x+iy$: $2\mathrm{Re}(\zeta\kappa')=\sqrt2(x-y)$. $Z^{[m]}$ fixes $\sigma_0$ and negates $\sigma_1$, so $S\mapsto S^c$ is $v\mapsto-v$. (c) Clifford and Pauli covariance of $P_W$. (d) In the basis $\hat\sigma_0,\zeta\hat\sigma_1$: $T_\emptyset=(1,1)/\sqrt2$, $T_{[m]}=(1,-1)/\sqrt2$, $p_\emptyset=\frac{A+B}2+\mathrm{Re}\,\mu\le\frac12(\sqrt A+\sqrt B)^2$ by positivity of the compression, and $p_\emptyset+p_{[m]}=A+B=2r_\emptyset$. The squared form "both cat captures at least $(\sqrt{2(1-\delta^2)}-1)^2$" needs $\delta\le1/\sqrt2$; the note says so, but only at the end of the paragraph after N5. All correct.
Check on Example 2.3: $\tilde G=8\cdot\mathbb 1_2$, $D=512$, $p_\emptyset=\frac{10+3\sqrt2}{16}$ with $r=\frac{320}{512}$, $q=\frac{96}{512}$; $A=B=\frac{10}{16}=r_\emptyset$; $p_{[m]}=\frac{10-3\sqrt2}{16}$.

**N4.** $\eta=1-p_\emptyset\in\frac1D\mathbb Z[\sqrt2]$ is nonzero, so its conjugate $1-p_{[m]}\in[0,1]$ is nonzero, the norm $(1-r_\emptyset)^2-2q_\emptyset^2$ is a positive element of $\frac1{D^2}\mathbb Z$, and $\eta\ge D^{-2}/\sigma(\eta)\ge D^{-2}$. Hadamard gives $\det\tilde G\le\prod\|s_i\|^2\le2^{mR}$. The two cases $q_\emptyset=0$ and $q_\emptyset\ne0$ are immediate. Correct.

**N5.** (a) and (c) are the symmetrisation of A1 applied to an arbitrary $g\in W$ with $e_\emptyset\ne0$. (b) The expected number of support points in a uniform $L$ of codimension $d\ge1$ is below $N2^{-d}$, so $N<2^d$ suffices; $d=\lceil\log_2(N+1)\rceil$ has $N<2^d\le2N$ and $d\le m$ because $N\le2^m-1$. Then (a) gives $\chi(T^{\otimes m})\le2NR$. Correct. Corollary 2.2 is indeed the case $L=h^\perp$, $|h|$ odd.

Remark (not an error). The note says that none of N1 to N5 uses more than integrality and Clifford and Pauli closure. I agree, and A3 above shows the same for conditioning: the one place where the note hoped the stabilizer structure would enter through $G$ alone (PC$_\gamma$) is false.

## B1. Lemma 2.3 and Corollary 2.4 (note 12)

**Verdict: Correct.**

**Lemma 2.3.** $\|U_1\|\le1+\epsilon\le2$; $\phi(E_1)\le\phi(\Psi)^{N_1}+\phi(U_1)\le2a^{N_1}$ by (P2), scale invariance and multiplicativity. $\|T_S\|=\|E_1\|^{|S|}\|U_1\|^{M-|S|}$, and $\epsilon^k\le\epsilon^{K+1}$ for $k>K$ because $\epsilon\le1$, so the error is at most $\epsilon^{K+1}\sum_k\binom Mk2^{M-k}=3^M\epsilon^{K+1}$. $\phi(T_S)=\phi(E_1)^{|S|}\phi(U_1)^{M-|S|}$ (a tensor product in some order of the factors, regrouped). Since $2(a/b)^{N_1}\ge1$, each term of $\sum_{k\le K}\binom Mk(2(a/b)^{N_1})^k$ is at most $\binom Mk(2(a/b)^{N_1})^K$. Correct, including the degenerate case $U_1=0$, $\epsilon=1$.

**Corollary 2.4.** I redid the bookkeeping.
- (F5): if $\phi(\Psi)>b$ every $d_N$ is positive (closedness, (F3)), so non-robustness means $\beta_N\to\infty$ along a sequence $N\to\infty$, and $N_1$ can be taken as large as needed.
- Error: $3^M\epsilon^{K+1}\le3^M2^{-\beta_{N_1}N_1\kappa M}\le3^M2^{-(B+1+\log_23)N_1M}\le2^{-(B+1)N_1M}$.
- Value: with $K\le\kappa M$, $\phi(U)\le b^{N_1M}2^{(1+\kappa)M}(a/b)^{\kappa N_1M}=(b_12^{(1+\kappa)/N_1})^{N_1M}\le b_2^{N_1M}$.
- Remainder $r<N_1$: $\phi(U\otimes\Psi^{\otimes r})\le b_2^{N_1M}a^r\le b_2^Na^{N_1}$ (uses $b_2\ge1$), and $(B+1)(N-r)\ge BN$ for $N\ge(B+1)N_1$.
All steps hold. The statement "no intermediate regime" after the corollary is justified.

## B2. Proposition 2.6 (note 12)

**Verdict: Correct.**

**(1), (2).** Lemma 2.1: $U'=\|L\Psi\|^{-N}L^{\otimes N}U$ has $\phi(U')\le\phi(U)$ and $\|U'-\Theta^{\otimes N}\|\le\kappa^Nd_N(\Psi,b)$. So a robust level of $\widehat{L\Psi}$ is a robust level of $\Psi$ with rate $B+\log_2\kappa$. (F2), (F3) give $1\le\phi^\flat\le\phi$.

**($\ast$).** For $b''>\phi^\flat(\Psi)$ pick $b\in(\phi^\flat(\Psi),b'')$; $b\ge1$ and $b$ is not robust by (F1), so Corollary 2.4 applies. Correct.

**(3).** $\|U\otimes U'-\Psi^{\otimes N}\otimes\Psi'^{\otimes N}\|\le\|U-\Psi^{\otimes N}\|\|U'\|+\|U'-\Psi'^{\otimes N}\|\le3\cdot2^{-BN}$ and $\phi(U\otimes U')\le(bb')^N$ for all large $N$ and every $B$, so $bb'$ is not a robust level. Correct.

**(4), power-multiplicativity.** The sets $X_{(b^m)^M}((V^{\otimes m})^{\otimes M})$ and $X_{b^{mM}}(V^{\otimes mM})$ coincide, so $d_M(\Psi^{\otimes m},b^m)=d_{mM}(\Psi,b)$ and $\beta_{mM}(\Psi,b)=\frac1m\beta_M(\Psi^{\otimes m},b^m)$. If $b^m>\phi^\flat(\Psi^{\otimes m})$ the right side is unbounded, so $b$ is not robust for $\Psi$ and $b\ge\phi^\flat(\Psi)$. Hence $\phi^\flat(\Psi)^m\le\phi^\flat(\Psi^{\otimes m})$; the other direction is (3). Correct. The point that makes this work is that non-robustness is a statement about $\sup_N$, so a subsequence of $N$ (multiples of $m$) is enough.

**(5), subadditivity.** I tried to break the three places where it could fail.
- Normalisation: rescaling one summand of $\Psi\oplus\Psi'$ is an invertible local map at one party, so (1) allows unit summands. Fine.
- Small blocks: for $N\ge k_0/\eta$ and $\eta<\frac12$, $\tilde U_k$ is exact for $k<\eta N$ and has error $2^{-Bk}\le2^{-B\eta N}$ otherwise; $\phi(\tilde U_k)\le b^k(a/b)^{\eta N}$ in both cases ($a\ge\phi(\Psi)$, $a\ge b$). Block error at most $2\cdot2^{-B\eta N}+2^{-B\eta N}$.
- Summation: the $2^N$ blocks are orthogonal, so the error is $2^{N/2}\cdot3\cdot2^{-B\eta N}$ against the norm $2^{N/2}$ of $(\Psi\oplus\Psi')^{\otimes N}$; $\phi(U)\le\sum_k\binom Nkb^kb'^{N-k}(a^2/bb')^{\eta N}$ by (P2) over the blocks.
With $\eta$ fixed and $B$ arbitrary the level $(b+b')(a^2/bb')^\eta$ is not robust; then $\eta\to0$. Correct. The fold map gives the statement for $\Psi+\Psi'\ne0$.

Independent cross-check of the mechanism: for $\Psi=\alpha S_1+\beta S_2$ with large cancelling coefficients, expanding $\Psi^{\otimes N}$ directly and approximating each of the $2^N$ products to $3\cdot2^{-B'\eta N}$ gives total error $3(|\alpha|+|\beta|)^N2^{-B'\eta N}$, which is below $2^{-BN}$ once $B'\eta>B+\log_2(|\alpha|+|\beta|)$. The size of the coefficients is absorbed by the rate, exactly because ($\ast$) holds for every $B$. This is the same conclusion by a route that does not use direct sums.

Small remark: $\phi^\flat$ is defined on nonzero tensors, so item 5 for $\Psi+\Psi'$ needs $\Psi+\Psi'\ne0$ (as the proof of Proposition 2.10 says explicitly for $\chi$).

## B3. Proposition 2.10 (note 12)

**Verdict: Correct.**

**(1).** $\rho<1$ forces $U=0$ and distance $1$. If $\rho>\tilde\chi(\Psi)=\inf_N\chi(\Psi^{\otimes N})^{1/N}$ some $d^\chi_N$ vanishes. $\mathrm{TR}_\chi$ uses "$\chi(U)<\rho^N$" and robustness uses "$\le$"; the two differ by an arbitrarily small change of $\rho$, so "$\mathrm{TR}_\chi(\Psi)\iff\tilde\chi^\flat(\Psi)>1$" is right. $\tilde\chi^\flat(T)>1$ says: there are $\rho>1$ and $B$ with $\chi_{2^{-BN}}(T^{\otimes N})>\rho^N$ for all $N$. That is TE as stated in note `03`, Section 3.3, with $c'=\log_2\rho$. Correct.

**(2).** Lemma 2.3 uses only subadditivity, submultiplicativity and scale invariance, all true for $\chi$ (with $\chi(E_1)\le\chi(\Psi)^{N_1}+\rho^{N_1}$). For Corollary 2.4 the one difference from the spectral case is that $\chi$ is only submultiplicative, so $d^\chi_{N_1}(\Psi,\rho)=0$ (that is, $\chi(\Psi^{\otimes N_1})\le\rho^{N_1}$) can happen at a single $N_1$ without $\chi(\Psi)\le\rho$; (F3) and (F5) are not available in the same form. The note treats that case separately and correctly ($\chi(\Psi^{\otimes(N_1M+r)})\le\rho^{N_1M}\chi(\Psi)^r\le\rho''^{N_1M+r}$ for large $M$); in the other case all $d^\chi_N$ are positive and the proof of Corollary 2.4 runs unchanged.

**(3), subadditivity via the flag qubit.** $\Xi^{\otimes N}=\sum_{f\in\{0,1\}^N}|f\rangle\otimes\bigotimes_i\Psi^{(f_i)}$, an orthogonal sum whose block $f$ has norm $\|\Psi\|^k\|\Psi'\|^{N-k}$. Approximating the normalised block to $3\cdot2^{-B\eta N}$ and rescaling gives
$$\|U-\Xi^{\otimes N}\|^2\le9\cdot2^{-2B\eta N}\sum_k\binom Nk\|\Psi\|^{2k}\|\Psi'\|^{2(N-k)}=9\cdot2^{-2B\eta N}\|\Xi\|^{2N},$$
so the relative error does not depend on the two norms, as claimed, and no non-stabilizer rescaling is used. $\chi(|f\rangle\otimes A)=\chi(A)$ and qubit permutations preserve $\chi$, so $\chi(U)\le((\rho+\rho')(a^2/\rho\rho')^\eta)^N$ with $a\ge\max(\chi(\Psi),\chi(\Psi'),\rho,\rho')$. The fold $\langle+|$ on the flag gives $(\Psi+\Psi')/\sqrt2$ and item 4 finishes when $\Psi+\Psi'\ne0$: the loss $\|\Xi\|/\|L\Xi\|$, however large, goes into $B$. Correct. Submultiplicativity and power-multiplicativity are as in B2.

**(4).** As Lemma 2.1 with $\|L\|\le1$: $U'=\|L\Psi\|^{-N}L^{\otimes N}U$ has $\chi(U')\le\chi(U)$ and error at most $\|L\Psi\|^{-N}d$. Correct; the number of qubits may change under $L$, which is harmless.

**(5).** S41568 on $3jN$ qubits: $\chi(U)\ge2^{-jN}\phi(U)$, so $\{\chi\le\rho^N\}\subseteq X_{(2^j\rho)^N}$ and $d^\chi_N(\Psi,\rho)\ge d_N(\Psi,2^j\rho)$. Correct.

**(6).** The all-zero-outcome branch of gate teleportation is a postselected stabilizer map $L$ with $LT^{\otimes t}=2^{-t/2}e^{i\theta}\Psi$ (after contracting the ancillas with $\langle0^\lambda|$). Item 4 gives $\tilde\chi^\flat(\Psi)\le\tilde\chi^\flat(T^{\otimes t})$ and item 3 gives $\tilde\chi^\flat(T^{\otimes t})=\tilde\chi^\flat(T)^t$. Correct for $t\ge1$ ($t=0$ is a stabilizer state, $\tilde\chi^\flat=1$).

## B4. Theorem 2.11 (note 12)

**Verdict: Correct.** One literature input (universality of Clifford+$T$), which I confirm.

**The linear-algebra step.** $W_n(X)=\mathrm{span}\{S^{\otimes n}:S\in X\}$ is a subspace of $\mathrm{Sym}^n\mathcal V$, of dimension at most $\binom{n+D-1}n$. A basis of $W_n(X)$ can be chosen inside the spanning set, so every element of $W_n(X)$, in particular $T^{\otimes n}$ if it lies there, is a combination of at most $\binom{n+D-1}n$ vectors $S_i^{\otimes n}$ with $S_i\in X$, and the chosen $S_i^{\otimes n}$ are linearly independent. Duality: $f(v)=\langle F,v^{\otimes n}\rangle$ vanishes on $X$ iff $F\perp W_n(X)$, so $T^{\otimes n}\notin W_n(X)$ iff a polynomial of degree $n$ vanishes on $X$ and not at $T$ (holomorphic polynomials, so this is the complex Zariski topology). Correct.

**Item 1.** $F(T)^n=F(T^{\otimes n})\le\sum_iF(c_iS_i^{\otimes n})=\sum_iF(S_i)^n\le\binom{n+D-1}nb^n$ uses exactly power-multiplicativity, subadditivity in a common space and scale invariance. Because the $S_i^{\otimes n}$ are independent, no partial sum vanishes, so subadditivity may be iterated without meeting the zero tensor. The binomial coefficient is a polynomial in $n$ of degree $D-1$, so a suitable $n$ exists whenever $F(T)>b$. Correct.

**Item 2.** Same computation on $nq$ qubits with Proposition 2.10(3). Correct.

**Item 3.** $\{\phi^\flat>2^j\}$ is the complement of the cone of item 1 at $b=2^j$, so Zariski open; if nonempty it is open and dense in the norm topology. A nonzero polynomial does not vanish on the torus $\{|\Psi_x|=1\}$ (induction on the number of variables), so the set meets the torus in a nonempty relatively open subset, which contains a point with root-of-unity coordinates. Correct.

**Density of exact Clifford+$T$ states.** What is needed is: every nonempty open cone in the space of $q$-qubit vectors contains a vector $C|0^q\rangle$ with $C$ a finite Clifford+$T$ circuit. The sets in question are invariant under nonzero scalars, so density of these states in the unit sphere *up to a global phase* is exactly what is needed, and nothing more. That is the standard universality statement: the group generated by $H$, $T$ and CNOT on $q$ qubits is dense in $U(2^q)$ modulo phases (Boykin, Mor, Pulver, Roychowdhury and Vatan; Nielsen and Chuang, Section 4.5), for every $q\ge1$ and without ancillas. I confirm it from memory. Every state in the orbit is an *exact* Clifford+$T$ state with a finite $T$-count $t$, which is what Proposition 2.10(6) requires. ($t$ depends on how close to the original witness one has to go, so the constants are not effective.)

**Item 4: does it give TE itself?** Yes. The chain is
$$\mathrm{TR}_\chi(\Psi)\iff\tilde\chi^\flat(\Psi)>1\ \Rightarrow\ \tilde\chi^\flat(\Psi_0)>1\text{ for an exact Clifford+}T\text{ state }\Psi_0\ \Rightarrow\ \tilde\chi^\flat(T)\ge\tilde\chi^\flat(\Psi_0)^{1/t}>1,$$
and $\tilde\chi^\flat(T)>1$ unpacks to: there are $\rho>1$ and $B$ with $\chi_{2^{-BN}}(T^{\otimes N})>\rho^N$ for all $N$. This is the exponential statement TE of S41583, not the superpolynomial statement of Lemma 1.2. The reason it is stronger than Lemma 1.2 is that the witness is first moved to an exact Clifford+$T$ state by openness, so the synthesis overhead $m=O(N^2)$ never appears; the price is that $\rho$ may drop and $B$ may grow by amounts that the argument does not control. The middle implication is item 2 at $b=1$: a polynomial $f$ with $f(\Psi)\ne0$ vanishing on $\{\tilde\chi^\flat=1\}$, and the open set $\{f\ne0\}$. The converse and the statement for $q=1$ (a proper Zariski closed cone in $\mathbb C^2$ is a finite union of lines) are immediate.

**Item 5.** Proposition 2.10(5) and item 4. Correct.

**Attempt to break it.** The surprising part is that a Zariski dense set of witnesses with $\tilde\chi^\flat=1$ forces $\tilde\chi^\flat=1$ everywhere, although the identity $\Psi^{\otimes n}=\sum_ic_iS_i^{\otimes n}$ may have enormous coefficients. I checked this through the direct expansion in B2: large coefficients cost a constant in $B$ and nothing in the level. I also checked that the same argument for the exact regularised rank $\tilde\chi$ (which is subadditive and power-multiplicative) gives the expected, unsurprising statement that $\{\tilde\chi\le b\}$ is Zariski closed. I found no gap.

Remark on attribution: Proposition 4.1 is credited from memory to Christandl, Hoeberechts, Nieuwboer, Vrana and Zuiddam. I recall that paper (asymptotic tensor rank is characterised by polynomials) and its symmetric-power argument, and the attribution looks right to me; the proof in the note is self-contained in any case.

## B5. Theorem 3.1, Corollary 3.2, Theorem 3.4 (note 12)

### Theorem 3.1. Verdict: Correct.

The squared Schmidt coefficients of $\psi_\lambda^{\otimes N}$ are $\lambda^k(1-\lambda)^{N-k}$ with multiplicity $\binom Nk$, nonincreasing in $k$ for $\lambda\le\frac12$. Eckart–Young in the Hilbert–Schmidt norm: the squared distance to rank at most $r_K$ is the sum over $k>K$, which is $\Pr[\mathrm{Bin}(N,\lambda)>K]$. For the rate: $r_K\le2^{Nh(K/N)}\le2^{Nh(\kappa)}<c^N$ for $K=\lfloor\kappa N\rfloor$, $\kappa<\kappa_c$, and Chernoff at $(K+1)/N\ge\kappa>\lambda$; in the other direction $\binom NK\ge2^{Nh(K/N)}/(N+1)\ge c^N$ for $K=\lceil\kappa N\rceil$, $\kappa>\kappa_c$, large $N$, and the single binomial term at $K+1$ is at least $2^{-ND((K+1)/N\|\lambda)}/(N+1)$. Both limits $\kappa\to\kappa_c$ and $\kappa\to\max(\kappa_c,\lambda)$ are legitimate; the case $\lambda=\frac12$ is done directly. Correct.

### Corollary 3.2. Verdict: Correct.

(1) and the first half of (2) are Theorem 3.1 with $\mathrm{rank}(U)\le c^N\chi_c(U)$; (2) needs $1<\rho c<2$, which is assumed. Second half of (2): the smallest singular value of $P_N$ is $\lambda^{N/2}$ and Weyl with $\|\cdot\|_{\rm op}\le\|\cdot\|_{\rm HS}$ keeps all $2^N$ singular values positive when $2^{-BN}<\lambda^{N/2}$. (3): $D(\kappa\|\lambda)=-h(\kappa)+\kappa\log_2\frac1\lambda+(1-\kappa)\log_2\frac1{1-\lambda}\ge\kappa\log_2\frac1\lambda-h(\kappa)$. (4) is immediate. The conclusion "a large $B$ restores robustness, with threshold $B^*$, and $B$ cannot be uniform in the witness" is proved for this model.

### Theorem 3.4. Verdict: Correct, conditional on two literature inputs, both of which I confirm from memory.

**Inputs.**
- Christandl, Vrana and Zuiddam (universal points in the asymptotic spectrum of tensors): for a probability vector $\theta$ the quantum functional $F^\theta=2^{E^\theta}$, with $E^\theta(t)$ the maximum of $\sum_X\theta_XH(x_X)$ over the moment polytope of the orbit closure of $t$, is a spectral point for complex tensors. The moment polytope contains the marginal spectra of $\hat t$ itself, so $F^\theta(t)\ge2^{\sum_X\theta_XH(t_X)}$, and the maximum equals the supremum over the orbit by continuity of the entropy. This is how I remember it; I cannot open the paper here. (The note writes $E^\theta(t)$ for the marginal-entropy value at the point $t$, which is not the authors' $E^\theta$; only a notational clash.)
- Fannes–Audenaert: $|H(\rho)-H(\sigma)|\le T\log_2(D-1)+h(T)$ for trace distance $T\le1-\frac1D$. Confirmed.

**Proof steps.** $\|u'-s^{\otimes N}\|\le\kappa^N\|U-\Psi^{\otimes N}\|\le\tau$; $|\|u'\|-1|\le\tau$ gives $\|u-s^{\otimes N}\|\le2\tau$. For unit vectors $1-|\langle u,v\rangle|^2\le2(1-|\langle u,v\rangle|)\le\|u-v\|^2$, and partial traces contract the trace distance, so each marginal is within $T\le2\tau\le\frac12$. Both marginals at $X$ are supported in $g_X(V_X)^{\otimes N}$, of dimension at most $d^N$ (this is why $d=\max_X\dim V_X$ is the right dimension even if $g$ maps into larger spaces). Then $H(u_X)\ge NH(s_X)-2\tau N\log_2d-1$, and $F^\theta(U)\ge F^\theta(g^{\otimes N}U)=F^\theta(u)\ge2^{\sum_X\theta_XH(u_X)}$ with $\sum_X\theta_X=1$. Correct.

Corollary 3.5 follows as stated (small $N$ by closedness). The example $\Psi_\lambda$ is right: $g=\mathrm{diag}(t,1)$ at one party, $\|g\|=t$, $\|g\Psi_\lambda\|=\sqrt{2(1-\lambda)}$, $\kappa=(2\lambda)^{-1/2}$.

## B6. Lemma 1.2 (note 12)

**Verdict: Minor.** The statement is correct; one line of the bookkeeping is asserted without proof. Conditional on S41577 (proof read, fine), on S41581 (refereed in `30`, not here) and on the synthesis bound.

**Sizes, redone.**
- $N=\lceil(K\log_2n+1)/\log_2\rho\rceil$ gives $\rho^N\ge2n^K$. $\mathrm{TR}_\chi$ gives $\chi_{2^{-BN}}(\Psi^{\otimes N})\ge\rho^N$.
- $\epsilon=\delta_1=2^{-BN-1}$, so $\delta_1+\epsilon=2^{-BN}$ and S41577 gives $\chi_{\delta_1}(T^{\otimes m})\ge2n^K$ for $m\ge\tau_\epsilon(\Psi^{\otimes N})$.
- $\tau_\epsilon(\Psi^{\otimes N})\le N\tau_{\epsilon/N}(\Psi)\le C_jN(\log_2N+BN+1)=O(\log^2n)$: the telescoping bound for products of unit vectors is right.
- S41581 with $n'=15^\ell m$: $\delta_\ell=7\delta\,56^{\ell/2}15^{\ell(\ell-1)/2}(15^\ell m)^{-\ell}=7\delta\,56^{\ell/2}15^{-\ell(\ell+1)/2}m^{-\ell}$, as in the note. Since $\sqrt{56}/15<\frac12$ and $\delta\le\frac14$, in fact $\delta_\ell\le\frac74m^{-\ell}$ for every $m\ge1$; the note's weaker $2m^{-\ell/2}$ is enough, and the condition $m\ge2^{10}$ is not needed for it.
- $\ell=\lceil2(BN+2)/\log_2m\rceil$ gives $\delta_\ell\le2\cdot2^{-(BN+2)}=\delta_1$.
- Final chain: $\chi_\delta(T^{\otimes n})\ge\chi_\delta(T^{\otimes15^\ell m})\ge\frac12\chi_{\delta_\ell}(T^{\otimes m})\ge\frac12\chi_{\delta_1}(T^{\otimes m})\ge n^K$, using monotonicity in the number of $T$ states (S41577) and in the error.

**The gap.** The note asserts $\ell=O(\log n/\log\log n)$ and $15^\ell m=n^{o(1)}$. With $N=\Theta(\log n)$ this needs $\log_2m=\Omega(\log\log n)$, a *lower* bound on $m$, and $m=\max(2^{10},\tau_\epsilon(\Psi^{\otimes N}))$ is only bounded from above in the proof. If one only knew $\log_2m\ge10$, then $\ell=\Theta(\log n)$ and $15^\ell$ would be a power of $n$ with exponent about $0.78\,BK/\log_2\rho$, which can exceed $1$, and the step $15^\ell m\le n$ would fail.

**Fix (either one).**
1. S41577 holds for every $m\ge\tau_\epsilon(\Psi^{\otimes N})$, so define $m=\max(2^{10},N,\tau_\epsilon(\Psi^{\otimes N}))$. Then $\log_2m\ge\log_2N=\Omega(\log\log n)$ and $m=O(\log^2n)$ still.
2. Or note that the lower bound is automatic: a circuit with $t$ $T$ gates prepares a state of stabilizer rank at most $2^t$, so $2^{\tau_\epsilon(\Psi^{\otimes N})}\ge\chi_\epsilon(\Psi^{\otimes N})\ge\chi_{2^{-BN}}(\Psi^{\otimes N})\ge\rho^N$, hence $m\ge N\log_2\rho$.
With either, $\ell\le2(BN+2)/\log_2m+1=O(\log n/\log\log n)$ and $15^\ell m=n^{O(1/\log\log n)}\log^2n\le n$ for large $n$.

**Literature input.** $\tau_\epsilon(\Psi)\le C_j\log_2(1/\epsilon)$ for a fixed state on $3j$ qubits: a state-preparation circuit with $O(8^j)$ CNOTs and one-qubit rotations, each rotation approximated by Ross–Selinger with $3\log_2(1/\epsilon')+O(\log\log(1/\epsilon'))$ $T$ gates. I confirm the Ross–Selinger count from memory. The lemma is insensitive to it: the Solovay–Kitaev bound $\log^{c}(1/\epsilon)$ would give $m=\mathrm{polylog}(n)$ and the same conclusion.

The lemma gives a superpolynomial bound only. The exponential statement TE from an arbitrary witness is Theorem 2.11(4), see B4.

## Summary table

| claim | verdict | reason |
|---|---|---|
| A1, note 13 Theorem 6.1 | Correct | Twirl over $H=L^\perp$ keeps exactly the components $S\in L$ ($S=[m]$ like any other), expectation and rank count $\lvert H\rvert\dim W$ right; factor 2 is the rounding of $\lvert H\rvert$; any $g\in W$ works with its own fidelity, the projection gives the best constant |
| A2, Proposition 2.1, Corollary 2.2 | Correct | Rational-kernel argument and $W+Z^{\otimes m}W$; distance formula and both examples recomputed |
| A3, Theorem 5.5' | Correct | Sector decomposition $\mu^*K\mu=\mathbb E_U\lVert\mu_U\rVert^2$ and Cauchy–Schwarz; equality checked at $m=2$ |
| A3, Proposition 5.3 | Correct implication, hypothesis false | The gadget of note `10` gives $\Lambda(4n)\le\frac2{3(9^n-1)}$, so PC and PC$_\gamma$ fail for every $\gamma<1$; the proposition is vacuous and the conditioning lead is closed |
| A4, N1 to N5 | Correct | Each derivation redone; N3(d) squared form needs $\delta\le1/\sqrt2$ (stated late in the note) |
| B1, note 12 Lemma 2.3, Corollary 2.4 | Correct | Binomial expansion and the choice of $\kappa,N_1,K$ check line by line |
| B2, Proposition 2.6 | Correct | Power-multiplicativity by identity of sublevel sets; subadditivity by blocks with exact small blocks; cross-checked by direct expansion |
| B3, Proposition 2.10 | Correct | Flag-qubit sum has relative error independent of the two norms; item 6 is item 4 plus power-multiplicativity |
| B4, Theorem 2.11 | Correct | $\dim\mathrm{Sym}^n$ bound on the number of terms is right; density up to phase is what is needed and is standard universality; part 4 gives TE itself, with non-effective constants |
| B5, Theorem 3.1, Corollary 3.2 | Correct | Eckart–Young plus binomial tail bounds; Weyl for the full-rank radius |
| B5, Theorem 3.4 | Correct, conditional | Uses the quantum functionals (Christandl–Vrana–Zuiddam) and Fannes–Audenaert; both confirmed from memory, not from the papers |
| B6, Lemma 1.2 | Minor | $\ell=O(\log n/\log\log n)$ needs $\log_2m=\Omega(\log\log n)$, not stated; fix: take $m\ge N$, or use $2^{\tau_\epsilon}\ge\rho^N$ |

## Notes for the coordinator

- The only substantive finding is on Proposition 5.3: lines 10 and 13 contradict each other on conditioning, and line 10 is right. $\Lambda(R)$ decays exponentially, at least like $9^{-R/4}$. Nothing in Theorem 6.1 or Theorem 5.5' depends on PC$_\gamma$.
- Literature inputs I confirmed from memory only: stabilizer fidelity $F^m$ of $T^{\otimes m}$; universality of $\{H,T,\mathrm{CNOT}\}$; Ross–Selinger $T$-count; quantum functionals as spectral points with the marginal-entropy lower bound; Fannes–Audenaert; the attribution of the symmetric-power closedness argument.
- Not refereed here: S41581 (used by Lemma 1.2), S41568, Proposition 6.1 of note `10` beyond the single gadget chain I needed, and the novelty of any statement.
- No file other than this one was edited.
