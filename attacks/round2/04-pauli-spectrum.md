# Route 4 (round 2): the Pauli spectrum of a low-stabilizer-rank state

Status legend: **Proved** / **Sketch** / **Conjecture** / **False**. All statements are about pure states; $n$ is the number of qubits, $N=2^n$.

## 0. Notation and normalisations (all **Proved**, elementary)

Phase space $V=\mathbb{F}_2^{2n}$, $x=(a,b)$, symplectic form $\omega(x,y)=a\cdot b'+b\cdot a'$. Weyl operators $W_x=i^{a\cdot b}X^aZ^b$ are Hermitian unitaries with $W_xW_y=(-1)^{\omega(x,y)}W_yW_x$ and $W_xW_y=\beta(x,y)W_{x+y}$, $\beta(x,y)\in\{\pm1,\pm i\}$, $\beta(x,y)\overline{\beta(y,x)}=(-1)^{\omega(x,y)}$.

A stabilizer state $s$ has a Lagrangian $L\subset V$ ($\dim L=n$, $\omega\rvert_L=0$) and a sign function $\sigma:L\to\{\pm1\}$ with $W_xs=\sigma(x)s$ ($x\in L$); $\sigma(x)\sigma(y)=\beta(x,y)\sigma(x+y)$, and the $2^n$ sign functions on $L$ are $\{\sigma_0\chi:\chi\in\widehat L\}$. Projector: $\lvert s\rangle\langle s\rvert=2^{-n}\sum_{x\in L}\sigma(x)W_x$. The states $\{s_{L,\sigma}\}_\sigma$ form an orthonormal basis ("the stabilizer basis $L$").

**Pauli spectrum** of a unit vector $\phi$: $\hat\phi(x)=\langle\phi\rvert W_x\lvert\phi\rangle\in\mathbb{R}$ (real because $W_x$ is Hermitian), $\hat\phi(0)=1$, $\sum_x\hat\phi(x)^2=2^n$ (Parseval for $\mathrm{tr}(A^\dagger B)=2^{-n}\sum_x\overline{\hat A(x)}\hat B(x)$ applied to $A=B=\lvert\phi\rangle\langle\phi\rvert$). Characteristic distribution $p_\phi(x)=2^{-n}\hat\phi(x)^2$, a probability distribution on $V$.

**Gowers-3 norm.** With the Arunachalam–Dutt / Mehraban–Tahmasbi convention $\lVert\phi\rVert_{U^3}:=\lVert g\rVert_{U^3}$ for $\phi=N^{-1/2}\sum_xg(x)\lvert x\rangle$, one has
$$\lVert\phi\rVert_{U^3}^8=\mathbb{E}_{x\sim p_\phi}\hat\phi(x)^2=2^{-n}\sum_{x\in V}\hat\phi(x)^4 .$$
Sanity checks: a stabilizer state has $\hat s=\sigma\mathbf 1_L$, so the right side is $2^{-n}\cdot 2^n=1$; for $\lvert T\rangle$: $\hat T(I)=1,\hat T(X)=\hat T(Y)=2^{-1/2},\hat T(Z)=0$, giving $\tfrac12(1+\tfrac14+\tfrac14)=\tfrac34$, matching $\lVert e(\lvert x\rvert/8)\rVert_{U^3}^8=(3/4)^n$ from the brief. (Operator identity behind it: $4^{-n}\sum_xW_x^{\otimes4}$ is the projector onto the common $+1$ eigenspace of $X^{\otimes 4}$ and $Z^{\otimes 4}$ on each qubit, so $\lVert\phi\rVert_{U^3}^8=2^n\lVert\Pi\phi^{\otimes4}\rVert^2$.)

**Inverse theorem (MT arXiv:2410.24202, Thm 1.1 + Remark 3.1).** If $\lVert\phi\rVert_{U^3}^8\ge\gamma$ then some stabilizer state has $\lvert\langle s\rvert\phi\rangle\rvert\ge\gamma^{C_2}/C_1$, i.e.
$$F(\phi)\ \ge\ C_1^{-2}\,\gamma^{2C_2},\qquad C_2=4K_2+6\approx 298,\ C_1\approx 6.85\times10^{1087}.$$
So the exponent is polynomial (about $600$) but astronomically bad constants. MT Thm 1.3 ($\chi(\phi)\le k\Rightarrow F(\phi)\ge\delta_k>0$) is proved by compactness and gives **no explicit** $\delta_k$; the text conjectures $\delta_k\ge 2^{-k}/C$. (The brief's "MT Prop A.3: rank $r\Rightarrow F\ge4^{-r}$" is, in the source arXiv:2305.10277, a statement for *full-support* states with a factor $(\alpha^2/\beta)^2$, not a coefficient-free bound.)

**Notation for the rest.** $\delta_k:=\inf\{F(\phi):\chi(\phi)\le k,\ \text{any }n\}$ (so $\delta_1=1$, $\delta_k$ nonincreasing); $\Lambda(k)$ the minimal $\lambda_{\min}$ of a Gram matrix of $k$ linearly independent stabilizer states. $\phi=\sum_{j=1}^kc_js_j$ unit, $s_j$ with $(L_j,\sigma_j)$, $M_{ij}=L_i\cap L_j$, $m_{ij}=\dim M_{ij}$, $G_{ij}=\langle s_i\rvert s_j\rangle$.

## 1. Main results (summary)

| # | Statement | Status |
|---|---|---|
| A | Exact form of $\hat s_{ij}(x)=\langle s_i\rvert W_x\lvert s_j\rangle$: support is the coset $z_{ij}+(L_i+L_j)$ (size $2^{2n-m_{ij}}$), constant modulus $2^{-(n-m_{ij})/2}$, quadratic-phase values; $\hat\phi=\sum_{ij}\bar c_ic_j\hat s_{ij}$ | Proved |
| B | For every Lagrangian $L$: $Q(L):=2^{-n}\sum_{x\in L}\hat\phi(x)^2=\sum_\sigma\lvert\langle s_{L,\sigma}\rvert\phi\rangle\rvert^4$ and $\max_LQ(L)\le F(\phi)\le\max_LQ(L)^{1/2}$; also $\lVert\phi\rVert_{U^3}^8\ge\max_LQ(L)^2\ge F^4$. Hence the "$U^3$ relaxation" of the fidelity–rank conjecture is polynomially equivalent to it in both directions (one direction via MT Thm 1.1) | Proved |
| C | $F(\psi)\ge2/(2^n+1)$ for every $n$-qubit state; $\delta_k\le O(\log^2k/k)$; reduction to $\bigcap_jL_j=0$ | Proved |
| D | **Explicit fidelity–rank bound:** $\delta_k\ge\dfrac{\delta_{k-1}}{2(1+\delta_{k-1})}$, hence $\delta_k\ge\dfrac{1}{3\cdot2^{k-1}-2}$. Every state of stabilizer rank $\le k$ has fidelity $>2^{1-k}/3$ with some stabilizer state. This makes MT Thm 1.3 effective and matches the $2^{-k}$ form of their conjecture up to the constant | Proved |
| E | **Dichotomy recursion.** With $\Theta_i:=\sum_j2^{m_{ij}-n}\theta_{ij}$ ($\theta_{ij}=1$ if $\sigma_i=\sigma_j$ on $M_{ij}$, else $\tfrac12$): if $\Theta_i-1\le 1/(4(k-1))$ for all $i$ then $F\ge1/(2k)$; if some $\Theta_i\ge2\kappa$ (and $2^n\ge2k$) then $F\ge\min\big(\tfrac14\delta_{k-\kappa},\tfrac{\kappa}{8k}\big)$. In particular the path family and all "dense-intersection" configurations obey a polynomial recursion; the only obstruction to $\delta_k\ge k^{-O(1)}$ is the *gap regime* $1/(4k)<\max_i(\Theta_i-1)<o(k)$ | Proved |
| F | Path family: $\lambda_{\min}(G)=1-\cos\frac{\pi}{k+1}\sim\pi^2/(2k^2)$ but $F=\Theta(1/k)$ and $\lVert\phi\rVert_{U^3}^8=\Theta(k^{-2})$; it is *not* a $k^{-2}$-fidelity example | Proved |
| G | Correction to R4-A: the two displayed inequalities are the same inequality $\delta_k\ge\Lambda(k)/k$; the converse ($\Lambda(k)\ge\mathrm{poly}(\delta_k)$) is not established. For $\chi(\lvert T\rangle^{\otimes n})$ the fidelity route needs $\delta_k\ge\exp(-k^{1/2-\varepsilon})$ and the coefficient route needs $\Lambda(k)\ge\exp(-k^{1/2-\varepsilon})$ — the *same* threshold; $\exp(-k^{1-2\varepsilon})$ for either gives only $n^{1+\varepsilon'}$ | Proved |
| H | Every known family has $\delta_k\ge\Omega(1/k)$; conjecturally $\delta_k=\tilde\Theta(1/k)$, which would give $\chi(\lvert T\rangle^{\otimes n})\ge\Omega(\cos^{-2n}(\pi/8))=\Omega(2^{0.228n})$. Test case: $F(W_n)=9/(4n)$, so $\chi(W_n)\ge\Omega(n)$ is a necessary consequence | Conjecture |

(Proofs and details follow; file is updated incrementally.)

## 2. Structure of the Pauli spectrum of a rank-$k$ state

### Lemma A (cross-spectra of stabilizer states). **Proved.**

Let $s_i,s_j$ have data $(L_i,\sigma_i),(L_j,\sigma_j)$, $M=M_{ij}=L_i\cap L_j$, $m=\dim M$. Define $\hat s_{ij}(x):=\langle s_i\rvert W_x\lvert s_j\rangle=\mathrm{tr}(W_x\lvert s_j\rangle\langle s_i\rvert)$.

1. $\sigma_i\sigma_j\rvert_M$ is a character of $M$, hence equals $(-1)^{\omega(z_{ij},\cdot)}\rvert_M$ for some $z_{ij}\in V$, unique modulo $M^{\perp_\omega}=L_i+L_j$ (because $L^{\perp_\omega}=L$ for Lagrangians and $(A\cap B)^\perp=A^\perp+B^\perp$; $\dim(L_i+L_j)=2n-m$).
2. $\mathrm{supp}\,\hat s_{ij}=z_{ij}+(L_i+L_j)$, a coset of size $2^{2n-m}$, and $\lvert\hat s_{ij}(x)\rvert=2^{-(n-m)/2}$ on it. In particular $G_{ij}=\hat s_{ij}(0)\neq0$ iff $z_{ij}\in L_i+L_j$ iff $\mathrm{supp}\,\hat s_{ij}=L_i+L_j$.
3. For $x=z_{ij}+a+b$ with $a\in L_i,b\in L_j$:
$$\hat s_{ij}(x)=\hat s_{ij}(z_{ij})\;\overline{\beta(a,z_{ij})\,\beta(a+z_{ij},b)}\;\sigma_i(a)\,\sigma_j(b),$$
so $\hat s_{ij}$ is $\hat s_{ij}(z_{ij})$ times a nonclassical quadratic phase ($\pm1,\pm i$ valued) on the affine subspace $z_{ij}+L_i+L_j$. For $i=j$: $\hat s_{jj}=\sigma_j\mathbf 1_{L_j}$.
4. $\ell_2$ mass: $\sum_x\lvert\hat s_{ij}(x)\rvert^2=2^n$ for every pair; more generally $2^{-n}\sum_x\overline{\hat s_{ij}(x)}\,\hat s_{i'j'}(x)=G_{jj'}\,\overline{G_{ii'}}$.
5. Consequently, for $\phi=\sum_jc_js_j$: $\hat\phi=\sum_{i,j}\bar c_ic_j\hat s_{ij}$, a sum of at most $k^2$ flat quadratic-phase functions on affine subspaces of codimensions $m_{ij}\le n$, whose individual $\ell_2$ masses $2^n\lvert c_ic_j\rvert^2$ may vastly exceed the total mass $2^n$.

*Proof.* (1) Both $\sigma_i,\sigma_j$ satisfy $\sigma(x)\sigma(y)=\beta(x,y)\sigma(x+y)$, so their ratio is multiplicative on $M$; characters of $M$ are restrictions of characters $(-1)^{\omega(z,\cdot)}$ of $V$ since $\omega$ is nondegenerate.
(2) $W_xs_j$ is the stabilizer state with Lagrangian $L_j$ and signs $\sigma_j(y)(-1)^{\omega(x,y)}$, since $W_yW_xs_j=(-1)^{\omega(x,y)}W_xW_ys_j$. For two stabilizer states $(L,\sigma),(L',\sigma')$: $\lvert\langle s\rvert s'\rangle\rvert^2=\mathrm{tr}(PP')=2^{-2n}\sum_{x\in L,y\in L'}\sigma(x)\sigma'(y)\mathrm{tr}(W_xW_y)=2^{-n}\sum_{x\in L\cap L'}\sigma(x)\sigma'(x)$, which is $2^{\dim(L\cap L')-n}$ if $\sigma=\sigma'$ on $L\cap L'$ and $0$ otherwise (a nontrivial character sums to zero). Applying this to $s_i$ and $W_xs_j$: $\lvert\hat s_{ij}(x)\rvert^2=2^{m-n}\,[\,\omega(x+z_{ij},y)=0\ \forall y\in M\,]=2^{m-n}\mathbf 1[x\in z_{ij}+M^\perp]$.
(3) $W_aW_{z}W_b=\beta(a,z)\beta(a+z,b)W_{a+z+b}$, and $\langle s_i\rvert W_a=\sigma_i(a)\langle s_i\rvert$, $W_b\lvert s_j\rangle=\sigma_j(b)\lvert s_j\rangle$.
(4) Parseval $\mathrm{tr}(A^\dagger B)=2^{-n}\sum_x\overline{\mathrm{tr}(W_xA)}\,\mathrm{tr}(W_xB)$ with $A=\lvert s_j\rangle\langle s_i\rvert$, $B=\lvert s_{j'}\rangle\langle s_{i'}\rvert$. (5) is linearity. $\square$

### Lemma B (Lagrangian mass controls fidelity: the uncertainty principle of this route). **Proved.**

For a Lagrangian $L$ put $Q_\phi(L):=2^{-n}\sum_{x\in L}\hat\phi(x)^2=p_\phi(L)$ (the characteristic-distribution mass of $L$). Then
$$Q_\phi(L)=\sum_{\sigma}\lvert\langle s_{L,\sigma}\rvert\phi\rangle\rvert^4,\qquad \max_LQ_\phi(L)\ \le\ F(\phi)\ \le\ \max_LQ_\phi(L)^{1/2},\qquad \lVert\phi\rVert_{U^3}^8\ \ge\ \max_LQ_\phi(L)^2\ \ge\ F(\phi)^4 .$$

*Proof.* $p_\sigma:=\lvert\langle s_{L,\sigma}\rvert\phi\rangle\rvert^2=\langle\phi\rvert P_{L,\sigma}\lvert\phi\rangle=2^{-n}\sum_{x\in L}\sigma(x)\hat\phi(x)$. Writing $\sigma=\sigma_0\chi$ and using $\sum_\chi\chi(x)\chi(y)=2^n\mathbf 1[x=y]$: $\sum_\sigma p_\sigma^2=2^{-2n}\sum_{x,y\in L}\hat\phi(x)\hat\phi(y)\sum_\sigma\sigma(x)\sigma(y)=2^{-n}\sum_{x\in L}\hat\phi(x)^2$. Since $(p_\sigma)$ is a probability vector, $\sum p_\sigma^2\le\max p_\sigma\le(\sum p_\sigma^2)^{1/2}$; take the max over $L$ (every stabilizer state is some $s_{L,\sigma}$). Finally $2^{-n}\sum_{x\in V}\hat\phi^4\ge2^{-n}\sum_{x\in L}\hat\phi^4\ge2^{-n}\big(\sum_{x\in L}\hat\phi^2\big)^2/2^n=Q(L)^2$ by Cauchy–Schwarz. $\square$

**Consequence (the $U^3$ "relaxation" is not a relaxation).** By Lemma B and MT Thm 1.1,
$$F^4\le\lVert\phi\rVert_{U^3}^8\le\big(C_1^2F\big)^{1/(2C_2)}\cdot\text{(trivially }\le1),\qquad\text{i.e.}\qquad C_1^{-2}\lVert\phi\rVert_{U^3}^{16C_2}\le F\le\lVert\phi\rVert_{U^3}^{2}.$$
So "$\chi\le k\Rightarrow\lVert\phi\rVert_{U^3}^8\ge k^{-O(1)}$" and "$\chi\le k\Rightarrow F\ge k^{-O(1)}$" are the same statement, and likewise for $\exp(-k^{\alpha})$ (exponents change by absolute constants). Proving the Gowers version is exactly as hard as the fidelity version; the only thing gained is a *polynomial* (degree-8, multilinear) quantity to work with.

**Remark (Donoho–Stark).** For complementary Lagrangians $L,L'$ the change of basis $\{s_{L,\sigma}\}\to\{s_{L',\sigma'}\}$ is a flat unitary (all entries of modulus $2^{-n/2}$), so $\lvert\mathrm{supp}_L\phi\rvert\cdot\lvert\mathrm{supp}_{L'}\phi\rvert\ge2^n$ and $\max(Q(L),Q(L'))\ge2^{-n/2}$. This is the only "uncertainty principle" that is coefficient-free, and it is exponentially weak; the useful statement is Lemma B itself.

### Lemma C (three elementary facts). **Proved.**

(C1) *Every $n$-qubit state has $F\ge2/(2^n+1)$.* For $L$ uniformly random among Lagrangians, $\Pr[x\in L]=(2^n-1)/(4^n-1)$ for $x\neq0$ (transitivity of $\mathrm{Sp}(2n,2)$), so $\mathbb{E}_LQ(L)=2^{-n}\big(1+\tfrac{2^n-1}{2^n+1}\big)=\tfrac{2}{2^n+1}$ and Lemma B gives the claim. Consequently any example with $F\le k^{-1-\varepsilon}$ and rank $k$ must live on $n\ge(1+\varepsilon)\log_2k$ qubits.

(C2) *$\delta_k\le6\log_2^2(k)/k$ for $k\ge2^5$.* Let $\phi=2^{-n/2}\sum_x\epsilon_x\lvert x\rangle$ with i.i.d. signs; $\chi(\phi)\le2^n$. For a fixed stabilizer state $s$, real and imaginary parts of $\langle s\rvert\phi\rangle=2^{-n/2}\sum_x\epsilon_x\overline{s(x)}$ are Rademacher sums with variance proxy $\le2^{-n}$, so $\Pr[\lvert\langle s\rvert\phi\rangle\rvert^2\ge2t^2]\le4e^{-2^nt^2/2}$. There are at most $2^n\prod_{i\le n}(2^i+1)\le2^{n^2}$ stabilizer states ($n\ge5$); with $2^nt^2/2=n^2\ln2+\ln8$ the union bound is $<1$, so some sign pattern has $F(\phi)\le4(n^2\ln2+\ln 8)2^{-n}\le3n^22^{-n}$. Monotonicity in $k$ gives the stated bound. (Random states are the *only* mechanism I know for $F\ll1/k$-type behaviour, and they give exactly $\tilde\Theta(1/k)$.)

(C3) *Reduction to $\bigcap_jL_j=0$.* Let $M=\bigcap_jL_j$, $m=\dim M$. The sign patterns $\tau=\sigma_j\rvert_M$ partition $[k]$ into classes of sizes $k_\tau$; $\phi=\sum_\tau\phi_\tau$ with $\phi_\tau=\Pi_M^\tau\phi=\sum_{j\in\tau}c_js_j$ pairwise orthogonal, and $F(\phi)\ge\max_\tau\lVert\phi_\tau\rVert^2F(\phi_\tau/\lVert\phi_\tau\rVert)$ (for $s$ in the $\tau$-eigenspace $\langle s\rvert\phi\rangle=\langle s\rvert\phi_\tau\rangle$, and the maximiser for $\phi_\tau$ may be taken in that eigenspace since $\Pi^\tau_Ms$ is $0$ or $2^{-r/2}$ times a stabilizer state of the eigenspace). If there are $\ge2$ classes this gives $\delta_k^{-1}\le\sum_\tau\delta_{k_\tau}^{-1}$ with all $k_\tau<k$ (subadditivity of $1/\delta$; consistent with both polynomial and exponential $\delta$). If there is one class, a Clifford maps the common eigenspace to $\mathcal H_{n-m}\otimes\lvert0^m\rangle$, $\phi=\phi'\otimes\lvert0^m\rangle$, $F(\phi)=F(\phi')$, $\chi(\phi')\le k$, and the new Lagrangians have trivial common intersection. So in lower-bounding $\delta_k$ one may assume $\bigcap_jL_j=0$; in particular $n\le\dim(\sum_j L_j)$ and every nonzero Pauli fails to lie in at least one $L_j$.

## 3. An explicit fidelity–rank bound: $\delta_k>2^{1-k}/3$

### Theorem D. **Proved.** For $k\ge2$, $\displaystyle\delta_k\ \ge\ \min\Big(\frac1k,\ \frac{\delta_{k-1}}{2(1+\delta_{k-1})}\Big)$, hence $\displaystyle\delta_k\ \ge\ \frac{1}{3\cdot2^{k-1}-2}$ for all $k\ge1$.

In words: *every state that is a linear combination of $k$ stabilizer states has fidelity $>2^{1-k}/3$ with some stabilizer state, whatever the coefficients.* This makes MT Thm 1.3 effective; MT conjecture $\delta_k\ge2^{-k}/C$, so this is that conjecture with $C=3/2$ (I do not claim it is sharp; see §5).

*Proof.* Let $\phi=\sum_{j\le k}c_js_j$ be a unit vector, $s_j$ distinct. If all $L_j$ coincide, the $s_j$ are orthonormal and $F(\phi)\ge\max_j\lvert c_j\rvert^2\ge1/k$. Otherwise relabel so that $L_2\neq L_1$, and fix any $x\in L_2\setminus L_1$; put $\epsilon=\sigma_2(x)$, $P=\tfrac12(1-\epsilon W_x)$.

*The state $P\phi$ has rank $\le k-1$.* $Ps_2=0$. For $j\neq2$: if $x\in L_j$ then $Ps_j\in\{0,s_j\}$; if $x\notin L_j$ then $W_x$ anticommutes with some element of the stabilizer group of $s_j$, so $\sqrt2\,Ps_j$ is a (unit) stabilizer state. Hence $P\phi$ is a combination of at most $k-1$ stabilizer states, with $\lVert P\phi\rVert^2=\langle\phi\rvert P\lvert\phi\rangle=\tfrac12(1-\epsilon\hat\phi(x))=:\eta_x$.

*Branch 1.* If $\eta_x>0$, $\psi=P\phi/\sqrt{\eta_x}$ has $\chi(\psi)\le k-1$, so $F(\psi)\ge\delta_{k-1}$. The maximiser $s$ of $\lvert\langle s\rvert\psi\rangle\rvert$ can be taken in $\mathrm{range}(P)$: for any stabilizer $s$, $\langle s\rvert\psi\rangle=\langle Ps\rvert\psi\rangle$ and $Ps\in\{0,\,s,\,2^{-1/2}s'\}$ with $s'$ a stabilizer state in $\mathrm{range}(P)$, so $s'$ does at least as well. For such $s$: $\langle s\rvert\phi\rangle=\langle s\rvert P\phi\rangle=\sqrt{\eta_x}\langle s\rvert\psi\rangle$, hence
$$F(\phi)\ \ge\ \eta_x\,\delta_{k-1}.$$

*Branch 2.* Fix $\eta\in(0,\tfrac12)$. If no $x\in L_2\setminus L_1$ has $\eta_x\ge\eta$, then $\sigma_2(x)\hat\phi(x)>1-2\eta$ for all $x\in L_2\setminus L_1$. Now
$$\lvert\langle s_2\rvert\phi\rangle\rvert^2=2^{-n}\sum_{x\in L_2}\sigma_2(x)\hat\phi(x)=2^{-n}\Big[\sum_{x\in M}\sigma_2(x)\hat\phi(x)+\sum_{x\in L_2\setminus M}\sigma_2(x)\hat\phi(x)\Big],\qquad M=L_1\cap L_2 .$$
The first sum equals $2^{m}\langle\phi\rvert\Pi\lvert\phi\rangle\ge0$, where $\Pi=2^{-m}\sum_{x\in M}\sigma_2(x)W_x$ is the orthogonal projector onto the joint eigenspace of the group $\{\sigma_2(x)W_x\}_{x\in M}$. The second sum exceeds $(2^n-2^m)(1-2\eta)\ge2^{n-1}(1-2\eta)$ because $m\le n-1$. Hence $F(\phi)\ge\tfrac12(1-2\eta)$.

Combining: $F(\phi)\ge\min\big(\eta\,\delta_{k-1},\tfrac12-\eta\big)$ for every $\eta\in(0,\tfrac12)$; the choice $\eta=\frac{1}{2(1+\delta_{k-1})}\in[\tfrac14,\tfrac12)$ equalises the two and gives the recursion. With $a_k:=1/\delta_k$, $a_1=1$: $a_k\le\max(k,\,2a_{k-1}+2)$; the sequence $b_k=3\cdot2^{k-1}-2$ satisfies $b_1=1$, $b_k=2b_{k-1}+2\ge k$, so $a_k\le b_k$. $\square$

*Sanity.* $\delta_2\ge1/4$ (true value $\le1/2+o(1)$ by $(\lvert0^n\rangle-\lvert+^n\rangle)/\sqrt{2-2^{1-n/2}}$, whose fidelity is $\le\frac{(1+2^{-n/2})^2}{2(1-2^{-n/2})}$ since $\lvert\langle s\rvert0^n\rangle\rvert+\lvert\langle s\rvert{+}^n\rangle\rvert\le1+2^{-n/2}$ for every stabilizer $s$ by the intersection-dimension count $a+b\ge n$).

*Where the factor $2$ per step comes from.* Branch 1 discards everything except one rank drop; the worst case $\eta_x\approx\tfrac12$ ($\hat\phi(x)\approx0$ on all of $L_2\setminus L_1$) is exactly the situation where $\phi$ is "unbiased" against $L_2$. Nothing in the argument uses the Pauli spectrum beyond the identity $\lvert\langle s_2\rvert\phi\rangle\rvert^2=2^{-n}\sum_{L_2}\sigma_2\hat\phi$. Hidden-cap check against the brief's list: the argument uses linearity of the decomposition (not an arbitrary function of the $s_j$), no $T$-count, no $\det G$, no $\otimes$-additive monotone; its cap is exponential because it kills one term per constant-factor loss.

## 4. Killing many terms at once: the dichotomy recursion

The natural improvement is to project with a Pauli lying in *many* $L_j$ with the *same* sign, so that one constant-factor loss kills many terms. Lemma B supplies the fallback (mass on a Lagrangian) without needing a subspace complement.

### Proposition E. **Proved.**

Fix any Lagrangian $L$ (e.g. one of the $L_i$). For $x\in L\setminus\{0\}$ let $\kappa_L(x):=\max_{\pm}\lvert\{j:x\in L_j,\ \sigma_j(x)=\pm1\}\rvert$ (the larger sign class among the $s_j$ stabilised by $\pm W_x$), and $\Theta(L):=2^{-n}\sum_{x\in L}\kappa_L(x)$. Then for every $\kappa\ge1$ and $\eta\in(0,\frac12)$, with $X_\kappa=\{x\in L\setminus0:\kappa_L(x)\ge\kappa\}$,
$$F(\phi)\ \ge\ \min\Big(\eta\,\delta_{k-\kappa},\ \ (1-2\eta)^2\,\frac{\lvert X_\kappa\rvert}{2^n}\Big),\qquad\text{and}\qquad \frac{\lvert X_\kappa\rvert}{2^n}\ \ge\ \frac{\Theta(L)-\kappa-k2^{-n}}{k}.$$
In particular (taking $\eta=\tfrac14$): if $\Theta(L)\ge2\kappa$ and $2^n\ge2k/\kappa$ then $F(\phi)\ge\min\big(\tfrac14\delta_{k-\kappa},\ \tfrac{\kappa}{8k}\big)$.

For $L=L_i$ one has $\Theta(L_i)=\Theta_i:=\sum_j2^{m_{ij}-n}\theta_{ij}$ with $\theta_{ij}=1$ if $\sigma_i=\sigma_j$ on $M_{ij}$ (equivalently $G_{ij}\neq0$) and $\theta_{ij}=\tfrac12$ otherwise; for general $L$, $\Theta(L)\ge\tfrac12\sum_j2^{\dim(L\cap L_j)-n}$.

**Complementary regime (Gershgorin).** If $\Theta_i-1\le\frac{1}{4(k-1)}$ for every $i$, then $\lambda_{\min}(G)\ge\tfrac12$ and $F(\phi)\ge\frac{1}{2k}$.

*Proof.* For $x\in X_\kappa$ let $\pm$ be the majority sign and $P=\tfrac12(1\mp W_x)$; $P$ annihilates all $\kappa_L(x)$ states in the majority class and maps the others to $0$, themselves, or $2^{-1/2}\times$ a stabilizer state, so $\chi(P\phi)\le k-\kappa_L(x)\le k-\kappa$ and $\lVert P\phi\rVert^2=\eta_x=\tfrac12(1\mp\hat\phi(x))$. Exactly as in Theorem D, $\eta_x\ge\eta$ implies $F(\phi)\ge\eta\,\delta_{k-\kappa_L(x)}\ge\eta\,\delta_{k-\kappa}$ (monotonicity of $\delta$). If this fails for every $x\in X_\kappa$, then $\hat\phi(x)^2>(1-2\eta)^2$ on $X_\kappa$ and Lemma B gives $F\ge Q(L)\ge2^{-n}\lvert X_\kappa\rvert(1-2\eta)^2$. For the counting bound: $\sum_{x\in L}\kappa_L(x)=2^n\Theta(L)$, $\kappa_L(0)=k$, $\kappa_L\le k$ on $X_\kappa$ and $<\kappa$ off it, so $2^n\Theta(L)\le k+k\lvert X_\kappa\rvert+\kappa2^n$. For $L=L_i$: $\kappa_{L_i}(x)\ge\lvert\{j:x\in M_{ij},\sigma_j(x)=\sigma_i(x)\}\rvert$ and $\sum_{x\in L_i}$ of the latter is $\sum_j2^{m_{ij}}\theta_{ij}$ (a nontrivial character of $M_{ij}$ is $+1$ on exactly half of it). For general $L$, $\kappa_L(x)\ge\frac12\lvert\{j:x\in L_j\}\rvert$. Gershgorin: $\lvert G_{ij}\rvert^2=2^{m_{ij}-n}\mathbf 1[\theta_{ij}=1]\le2^{m_{ij}-n}\theta_{ij}$, so $\sum_{j\ne i}\lvert G_{ij}\rvert\le\sqrt{(k-1)(\Theta_i-1)}\le\tfrac12$, whence $\lambda_{\min}(G)\ge\tfrac12$ and $F\ge\max_j\lvert(Gc)_j\rvert^2\ge c^*G^2c/k\ge\lambda_{\min}(G)\,c^*Gc/k=\lambda_{\min}/k$. $\square$

**What Proposition E buys.**
- *Dense-intersection configurations are polynomial.* If for every rank-$k$ configuration (after the reduction C3) some Lagrangian has $\Theta(L)\ge\alpha k$, then $a_k=1/\delta_k\le\max(4a_{(1-\alpha/2)k},\,16/\alpha)$, so $\delta_k\ge k^{-O(\log(1/\alpha))}$ — polynomial, hence (via §6) $\chi(\lvert T\rangle^{\otimes n})\ge2^{\Omega(n)}$.
- *Example.* Path family (§5): $\Theta_2\approx1+\tfrac14+\tfrac18(k-3)\approx k/8$, so the recursion is polynomial there, even though its Gram matrix has $\lambda_{\min}\approx\pi^2/(2k^2)$ and $\sum_{j}\lvert G_{2j}\rvert^2=1.5$. Note that the relevant statistic is $\Theta_i$ (which counts *orthogonal* pairs with large intersection at weight $\tfrac12$), not $(G^2)_{ii}$; small $\lambda_{\min}$ only forces $\mathrm{tr}\,G^2\ge k+1$, i.e. $\max_i(G^2)_{ii}\ge1+1/k$, which is useless.
- *Sub-exponential threshold.* $\Theta(L)\ge2k^{\beta}$ for some $L$ at every stage gives $a_k\le4a_{k-k^\beta}$, i.e. $\delta_k\ge\exp(-O(k^{1-\beta}\log k))$. For the application to $\lvert T\rangle^{\otimes n}$ one needs $1-\beta<\tfrac12$ (see §6), i.e. **typical rank drops of order $k^{1/2+\varepsilon}$** per constant-factor loss.

**The gap regime (where the route is stuck).** Configurations with $\max_i(\Theta_i-1)$ between $\approx1/k$ (Gershgorin fails) and $o(k^{1/2})$ (rank drops too small), and with tiny $\lambda_{\min}(G)$. Concretely: $k$ stabilizer states whose Lagrangians pairwise intersect in dimension $\lesssim n-\tfrac12\log_2k$ (so $\lvert G_{ij}\rvert\lesssim k^{-1/4}$ and $\Theta_i=O(k^{1/2})$) but whose Gram matrix has $\lambda_{\min}\le\exp(-k^{1/2+\varepsilon})$. I know no such configuration, and no argument excluding it. For the MUB-type configuration (pairwise complementary Lagrangians, $\lvert G_{ij}\rvert=2^{-n/2}$ exactly, $k\le2^n+1$) one has $\lambda_{\min}(G)=1+2^{-n/2}\lambda_{\min}(\Omega)\ge1-\sqrt{(k-1)2^{-n}}$ with $\Omega$ unimodular off-diagonal and $\mathrm{tr}\,\Omega^2=k(k-1)$; so for $k=2^n$ this is $\ge1-\sqrt{1-2^{-n}}\approx\frac{1}{2k}$, polynomial. Small pairwise overlaps do *not* in general force a well-conditioned Gram matrix (for arbitrary Hermitian $E$ with $\lvert E_{ij}\rvert\le k^{-1/2}$ one can have $\lambda_{\min}(I+E)=0$), so the question is genuinely about the arithmetic of stabilizer overlaps.

## 5. Examples: what $\hat\phi$ looks like when there is cancellation

### The path family. **Proved.**
$s_l=(\lvert x_l\rangle+\lvert x_{l+1}\rangle)/\sqrt2$, $l=1,\dots,k$, with $x_1,\dots,x_{k+1}$ affinely independent (e.g. $x_l=e_l$, $n=k+1$). $G$ is tridiagonal Toeplitz with off-diagonal $\tfrac12$: eigenvalues $1+\cos\frac{\pi l}{k+1}$, $\lambda_{\min}=1-\cos\frac{\pi}{k+1}\sim\frac{\pi^2}{2(k+1)^2}$, bottom eigenvector $c_l\propto(-1)^{l+1}\sin\frac{\pi l}{k+1}$. The normalised bottom state is
$$\phi=\sum_{l=1}^{k+1}a_l\lvert x_l\rangle,\qquad a_l=(-1)^{l+1}\sqrt{\tfrac{2}{k+1}}\cos\theta_l,\quad\theta_l=\frac{\pi(2l-1)}{2(k+1)},$$
(using $\sum_l\cos^2\theta_l=\frac{k+1}2$). Its overlaps with the $s_l$ are $\lambda_{\min}c_l$, of squared modulus $\le\lambda_{\min}\approx\pi^2/(2k^2)$ — this is the "$F\approx k^{-2}$" of the brief, but it is **not** the stabilizer fidelity:
$$\frac{2}{k+1}\cos^2\!\frac{\pi}{2(k+1)}\ \le\ F(\phi)\ \le\ \frac{9}{2(k+1)} .$$
Lower bound: the computational basis state $\lvert x_1\rangle$. Upper bound: a $d$-dimensional affine subspace contains at most $d+1$ affinely independent points, so $\lvert\langle s\rvert\phi\rangle\rvert\le2^{-d/2}(d+1)\max_l\lvert a_l\rvert$ and $\max_d(d+1)^22^{-d}=9/4$ (at $d=2$). So $F=\Theta(1/k)$; the path family is a $k^{-2}$ example for $\Lambda$ but only a $k^{-1}$ example for $\delta$. (Non-generic choices of the $x_l$ can only increase $F$, since $F\ge\max_la_l^2$ regardless.)

Its Pauli spectrum (for $x_l=e_l$; $W_{(a,b)}=i^{a\cdot b}X^aZ^b$): $\hat\phi(0,b)=\sum_la_l^2(-1)^{b_l}$; $\hat\phi(e_l+e_{l'},b)=\pm2a_la_{l'}\mathbf 1[b_l=b_{l'}]$; all other $\hat\phi(a,b)=0$. The $Z$-Lagrangian carries $Q(L_Z)=\sum_la_l^4=\frac{3}{2(k+1)}$ (exactly, from $\sum_l\cos^4\theta_l=\frac{3(k+1)}{8}$), consistent with $Q\le F\le\sqrt Q$. The Gowers norm is
$$\lVert\phi\rVert_{U^3}^8=\mathbb{E}_b\Big(\sum_la_l^2(-1)^{b_l}\Big)^4+8\sum_{l<l'}a_l^4a_{l'}^4=7\Big(\sum_la_l^4\Big)^2-6\sum_la_l^8=\frac{63}{4(k+1)^2}-\frac{105}{4(k+1)^3},$$
so $\lVert\phi\rVert_{U^3}^8=\Theta(k^{-2})\approx F^2$: here the easy inequality $\lVert\cdot\rVert^8_{U^3}\ge F^4$ is loose and the inverse theorem direction is what is tight (up to the square). Cancellation mechanism, visibly: the $k^2$ cross-spectra $\hat s_{ll'}$ have codimension-$2$ supports ($m_{ll'}=n-2$ for all $l\neq l'$: $L_l=\{(a,b):a\in\{0,x_l+x_{l+1}\},\ b\perp x_l+x_{l+1}\}$), signs agree on $M_{l,l+1}$ and disagree (nontrivial character) on $M_{ll'}$ for $\lvert l-l'\rvert\ge2$; the huge coefficients $\bar c_lc_{l'}$ (of size $\sim k$) cancel on all of $V$ except the $X$-weight-$\le2$ shell described above.

### Why "signed unions of subspaces" do not beat $1/k$. **Proved (for the natural constructions), Sketch (in general).**
Take $\phi\propto\sum_j\epsilon_j2^{-d/2}\mathbf 1_{A_j}$ with $A_j$ affine $d$-subspaces and consecutive $A_j$ sharing a hyperplane $D_j=A_j\cap A_{j+1}$, $A_j=D_{j-1}\sqcup D_j$, so that $\phi=\sum_l(c_l+c_{l+1})2^{-d/2}\mathbf 1_{D_l}$: this is the path family with the points $\lvert x_l\rangle$ replaced by the orthonormal stabilizer states $u_{D_l}$, and $F\ge\max_l\lvert c_l+c_{l+1}\rvert^2 2^{-1}\cdot$(norm) $=\Theta(1/k)$ again. More generally, whenever $\phi$ can be rewritten as a combination of $k'$ *orthonormal* stabilizer states, $F\ge1/k'$. Beating $1/k$ requires the intersection pattern of the supports to be such that no rewriting into $O(k)$ orthogonal stabilizer pieces exists — the pieces $A_i\cap A_j$ are always affine subspaces, so for unions of subspaces with only pairwise overlaps this never happens; one needs many-fold overlaps with quadratic phases, and I could not make such a design have $F\ll1/k$ (every attempt reduced to a random-like state on $\approx\log k$ qubits, i.e. to C2). I record this as: **no construction with $\delta_k\le k^{-1-\varepsilon}$ is known to me.**

### Test case: the $W$ state.
$F(W_n)=\frac{9}{4n}$ exactly ($n\ge3$; same affine-independence count as above, maximiser $u_{\{e_1,e_2,e_3,e_1+e_2+e_3\}}$), $\chi(W_n)\le\lceil n/2\rceil$, and $\lVert W_n\rVert_{U^3}^8=\mathbb{E}_b(1-2\lvert b\rvert/n)^4+\binom n2\frac{8}{n^4}\approx\frac{7}{n^2}$. If $\chi(W_n)=o(n)$ then $\delta_k=o(1/k)$; if $\delta_k=\Omega(1/k)$ then $\chi(W_n)=\Omega(n)$. I do not know $\chi(W_n)$; the PSV/MT restriction-to-a-subspace argument gives nothing for it (the restriction of $W_n$ to a large affine subspace can be identically zero). Determining $\chi(W_n)$ up to constants is a clean, self-contained problem that directly tests Conjecture H.

## 6. What the thresholds actually are (correction to R4-A)

Both displayed inequalities in R4-A ("$\Lambda(k)/k\le\delta_k$ and $\Lambda(k)\le k\delta_k$") are the same inequality, namely $\delta_k\ge\Lambda(k)/k$ (proof: $F\ge c^*G^2c/k\ge\lambda_{\min}(G)/k$). The converse, $\Lambda(k)\ge\mathrm{poly}(\delta_k)$, is **not** established: the bottom eigenvector of a badly conditioned Gram matrix has small overlap with *its own* $s_j$ but may have large overlap with other stabilizer states (path family: $\lambda_{\min}\approx k^{-2}$, $F\approx k^{-1}$). So the fidelity route and the coefficient route are related only by $\delta_k\ge\Lambda(k)/k$: **a lower bound on $\Lambda$ gives one on $\delta$, not conversely.**

The thresholds for $\lvert T\rangle^{\otimes n}$, with $F(\lvert T\rangle^{\otimes n})=\cos^{2n}(\pi/8)=e^{-0.158n}$:
- Fidelity route: $\delta_k\le F(\lvert T\rangle^{\otimes n})$ for $k=\chi(\lvert T\rangle^{\otimes n})$. If $\delta_k\ge\exp(-k^{\alpha})$ then $k\ge(0.158n)^{1/\alpha}$: **super-quadratic iff $\alpha<\tfrac12$**; polynomial $\delta_k$ gives $2^{\Omega(n)}$.
- Coefficient route: $\lVert c\rVert_1\le\sqrt{k/\Lambda(k)}$ and $\lVert c\rVert_1\ge e^{0.079n}$, so $\Lambda(k)\ge\exp(-k^{\beta})$ gives $k\ge(0.158n)^{1/\beta}$: again **super-quadratic iff $\beta<\tfrac12$**.
- Hence "$\exp(-k^{1-2\varepsilon})$" (for either $\delta$ or $\Lambda$) gives only $\chi\ge n^{1+\varepsilon'}$, not super-quadratic; the brief's threshold is off by a square. The honest target of this route is
$$\delta_k\ \ge\ \exp\!\big(-k^{1/2-\varepsilon}\big),$$
against the current $\delta_k\ge2^{1-k}/3$ (Theorem D) and the ceiling $\delta_k\le6\log_2^2k/k$ (C2).

## 7. Where it breaks, and precise open lemmas

**Why averaging over Lagrangians fails.** $\mathbb{E}_LQ(L)$ over the uniform (or any $\mathrm{Sp}$-invariant) distribution is $2/(2^n+1)$ regardless of $\phi$ (C1). Weighted averages $\mathbb{E}_LQ(L)=\sum_xp_\phi(x)\Pr[x\in L]$ need $\Pr[x\in L]\ge k^{-O(1)}$ on a set carrying $k^{-O(1)}$ of the mass $p_\phi$, i.e. a family of Lagrangians of size $k^{O(1)}$ covering most of $\mathrm{supp}\,p_\phi$ — but $\mathrm{supp}\,\hat\phi\subseteq\bigcup_{ij}(z_{ij}+L_i+L_j)$ has size up to $k^24^n$ and the mass distribution inside it is controlled only through cancellation of the $\bar c_ic_j\hat s_{ij}$, which is exactly what we cannot control coefficient-free. The $\ell_4$/support bound $\lVert\hat\phi\rVert_4^4\ge\lVert\hat\phi\rVert_2^4/\lvert\mathrm{supp}\rvert$ fails for the same reason.

**Why the recursion is stuck at exponential.** Theorem D loses a factor $\approx2$ per unit rank drop; Proposition E converts *density of large agreeing intersections* into large rank drops, and Gershgorin handles *very sparse* intersections. The gap regime (§4) is not covered, and it is where a hypothetical $\exp(-k^{1/2+\varepsilon})$-conditioned configuration would have to live.

**Open Lemma 1 (gap regime).** There are $C,\alpha>0$ such that: if $k$ stabilizer states with $\bigcap_jL_j=0$ satisfy $\Theta(L)\le k^{1/2}$ for every Lagrangian $L$, then $\lambda_{\min}(G)\ge k^{-C}$ (or merely: every unit vector in their span has $F\ge k^{-C}$). *Consequence:* with Proposition E ($\kappa=\tfrac12k^{1/2}$), $\delta_k\ge\exp(-O(k^{1/2}\log k))$, giving $\chi(\lvert T\rangle^{\otimes n})\ge\tilde\Omega(n^2)$ by a coefficient-free argument. The same statement with hypothesis $\Theta(L)\le k^{\beta}$ for some $\beta>\tfrac12$ gives $\delta_k\ge\exp(-O(k^{1-\beta}\log k))$ and hence the super-quadratic bound $\chi(\lvert T\rangle^{\otimes n})\ge n^{1/(1-\beta)-o(1)}$. The version "$\Theta(L)\le\epsilon k$ for all $L$ implies $F\ge k^{-C}$" would give **polynomial** $\delta_k$ and hence $\chi(\lvert T\rangle^{\otimes n})\ge2^{\Omega(n)}$.

**Open Lemma 2 (small overlaps $\Rightarrow$ well conditioned?).** If all pairwise overlaps satisfy $\lvert G_{ij}\rvert\le k^{-1/2}$ (pairwise intersections of dimension $\le n-\log_2k$), is $\lambda_{\min}(G)\ge k^{-O(1)}$? True for the MUB configuration ($\ge\frac1{2k}$) and false for general Hermitian matrices with such entries; the stabilizer structure (entries in $\{0\}\cup2^{-m/2}\{\pm1,\pm i\}$, $\lvert G_{13}\rvert\ge\lvert G_{12}G_{23}\rvert$ along nonzero chains, three states with pairwise $2^{-1/2}$ dependent) must be used. A positive answer removes the lower end of the gap regime.

**Open Lemma 3 (sharp conjecture, test case).** $\delta_k\ge c/k$ for an absolute $c>0$ (Conjecture H). Equivalent reformulation via Lemma B: every $k$-term combination of stabilizer states puts mass $\ge c/k$ of its characteristic distribution on some Lagrangian. Necessary consequence to test first: $\chi(W_n)\ge\Omega(n)$; also $\chi(D^w_n)\ge\Omega\big(1/F(D^w_n)\big)$ for Dicke states.

## 8. Verdict

**Unclear, leaning blocked as a route to super-quadratic bounds; but it delivers a concrete new theorem and the right target.**

- Delivered (all Proved): the exact structure of $\hat\phi$ for rank-$k$ states (Lemma A); the identity $\max_LQ(L)\le F\le\max_LQ(L)^{1/2}$ showing the Gowers relaxation is *not* a relaxation (Lemma B); the effective bound $\delta_k\ge1/(3\cdot2^{k-1}-2)$ replacing MT's ineffective $\delta_k>0$ and matching the form of their conjecture (Theorem D); the dichotomy recursion isolating exactly which configurations obstruct a polynomial bound (Proposition E); the correct thresholds ($\alpha<\tfrac12$ for both routes; R4-A's equivalence is one-directional) (§6); $\delta_k\le6\log_2^2k/k$ and $F=\Theta(1/k)$ for the path family (§5).
- Not delivered: anything below $2^{-k}$. The Pauli-spectrum framework by itself has no mechanism for the gap regime, and coefficient-free arguments of the projection/recursion type appear to cap at exponential unless Open Lemma 1 or 2 is proved — both are statements about the arithmetic of stabilizer overlaps that the spectrum does not see.
- Strategic note: the route's honest target $\delta_k\ge\exp(-k^{1/2-\varepsilon})$ is *stronger* than what is needed for super-quadratic bounds by other means, and only marginally weaker than MT's polynomial conjecture, which would give exponential bounds. Since every known example has $\delta_k=\tilde\Theta(1/k)$, I believe the correct statement is $\delta_k=\tilde\Theta(1/k)$ (Conjecture H). The cheapest way to falsify or support it is to determine $\chi(W_n)$: a decomposition of $W_n$ into $o(n)$ stabilizer states would give $\delta_k=o(1/k)$; a proof of $\chi(W_n)=\Omega(n)$ would be a new non-trivial instance of the conjecture (the PSV/MT restriction argument does not apply to $W_n$).
