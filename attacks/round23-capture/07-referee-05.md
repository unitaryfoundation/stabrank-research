# Agent 07: referee report on `05-junk-k5.md`

**Status:** DONE (2026-09-27). One statement is wrong as written: Theorem 3.3 is false for non-optimal approximants. Explicit counterexample: $W_n$ in the point basis. The fix is easy, and every downstream use survives it. Everything else is Correct, or Correct after small quantitative fixes. There is no gap that affects an exponent.

Scope: Lemma 1.1 and Theorem 1.2 / Corollary 1.3 are taken as verified by the coordinator. Sources checked: the paper, `writeup/dicke/main.tex` lines 947–1068 (`def:lambdaplus`, `thm:straighten`, `prop:lambdaplus`, `rem:xiroute`, `prop:layerexclusion`), and `attacks/round21-D2/47-referee-chain.md` §1 and §4.4 (plane-chain setup and the leakage adversary).

---

## 1. Theorem 2.1 (amplitude-priced coverage) and the gap corollary: **Correct**

**Theorem 2.1.** The proof has three steps.
- Off $\Omega=U_L\cup\Lambda_k$ both $\psi$ and $\phi_L$ vanish.
- On $\Omega$, $\psi-\phi_L=(\psi-\phi)+\phi_H$, so $\lVert\psi-\phi_L\rVert\le\lVert\mathbf 1_\Omega(\psi-\phi)\rVert+\lVert\mathbf 1_\Omega\phi_H\rVert\le\delta+\alpha_H\sqrt{\lvert\Omega\rvert}$. Here $\lvert\phi_H(x)\rvert\le\sum_H\lvert c_l\rvert2^{-d_l/2}=\alpha_H$ pointwise.
- Coverage then applies to $\phi_L$. $\lVert\psi-\phi_L\rVert\le\delta'$ forces $\lvert\Lambda_k\setminus U_L\rvert/N\le\delta'^2$, so $\sum_{l\in L}\pi_k(d_l)\ge\mathrm{Cov}_L\ge(1-\delta'^2)N$.

No hidden assumption.

**Gap corollary.** All high terms have $d_l>b$, so $\alpha_H\le K_12^{-b/2}$. The condition $K_12^{-b/2}\sqrt{N+M2^T}\le\eta$ is exactly $b\ge\log_2(N+M2^T)+2\log_2(K_1/\eta)$. The gap width above $T$ is then $\log_2(N2^{-T}+M)+2\log_2(K_1/\eta)=O(\log n)$ when $M$ and $K_1$ are polynomial. Correct.

Caveat on interpretation, not on the math: polynomial $K_1=\lVert c_H\rVert_1$ is a strong hypothesis. Prop 2.3(B) shows it fails in the dangerous regime. So the gap corollary only disposes of adversaries with tame coefficients, as the file itself indicates.

## 2. Proposition 2.3 (junk dichotomy): **Correct**

- (F1): $\mathrm{Re}\langle\psi,\phi\rangle=1-\mathrm{Re}\langle\psi,\psi-\phi\rangle\ge1-\delta$.
- (F2): $x$ is supported in $U_L$, so $\lvert\langle\psi,x\rangle\rvert=N^{-1/2}\lvert\sum_{\Lambda_k\cap U_L}x\rvert\le N^{-1/2}\sqrt{\mathrm{Cov}_L}\lVert x\rVert$.
- $\lvert\langle\psi,s_l\rangle\rvert\le N^{-1/2}a_l2^{-d_l/2}$. One of the two halves is $\ge(1-\delta)/2$.
- $\mathrm{Cov}_L\le\lvert L\rvert\pi_k(T)$ uses that $\pi_k$ is non-decreasing. It is: each of $\sqrt{\rho_k}2^{d/2}$, $B_k(d)$ and $N$ is non-decreasing.

The $k=5$ readings are also right:
- (A) gives $\lVert\phi_L\rVert\ge c\sqrt{n^5/(n^{2+\epsilon}n^{5s})}=c\,n^{(3-\epsilon-5s)/2}$.
- (B) gives $\ell_1$ mass $\ge2^{T/2}/\mathrm{poly}$, for $T$ past the rigidity/information-set crossing.

One wording point. In (B), "exponentially ill-conditioned" follows only when $\lVert\phi_H\rVert$ is polynomially bounded: $\lVert c_H\rVert_2\ge\lVert c_H\rVert_1/\sqrt{\lvert H\rvert}$, so $\lambda_{\min}(G_H)\le\lVert\phi_H\rVert^2\lvert H\rvert/\lVert c_H\rVert_1^2$. If $\lVert\phi_H\rVert$ is itself exponentially large, it must be cancelled by an exponentially large $\phi_L$. That is again the leakage mode. So the summary "exponentially large coefficients or polynomially large low/high cancellation" is exhaustive. The label is fine.

## 3. Theorem 2.2, Proposition 2.5, Corollary 2.4

### 3a. Theorem 2.2 (angle-priced coverage): **Correct**

- $\lVert x+y\rVert^2\ge\lVert x\rVert^2+\lVert y\rVert^2-2\cos\theta\lVert x\rVert\lVert y\rVert\ge(1-\cos\theta)(\lVert x\rVert^2+\lVert y\rVert^2)$, using $2\lVert x\rVert\lVert y\rVert\le\lVert x\rVert^2+\lVert y\rVert^2$. The complex case is fine, since $\lvert\mathrm{Re}\langle x,y\rangle\rvert\le\lvert\langle x,y\rangle\rvert$.
- $\lvert\langle\psi,y\rangle\rvert\le\lVert y\rVert\lVert P_{V_H}\psi\rVert=\lVert y\rVert\sqrt{\mathrm{cap}(V_H)}$. $\lvert\langle\psi,x\rangle\rvert$ is bounded by (F2), which applies because every $x\in V_L$ is supported in $U_L$.
- Combining: $(1-\delta)^2\le(\mathrm{Cov}_L/N+\mathrm{cap}(V_H))(1+\delta)^2/(1-\cos\theta)$. Finally $\mathrm{Cov}_L\le\lvert L\rvert\pi_k(T)\le M\pi_k(T)$.
- $V_L\cap V_H=0$ in finite dimension gives $\cos\theta<1$ automatically.

One remark the file makes only implicitly (in 2.6) and should state in the theorem: **$V_L$ need not come from the presented terms.** Any family of $\le M$ stabilizer states of dimension $\le T$ may serve as $V_L$, provided $\phi\in V_L\oplus V_H$. In particular any stabilizer basis of the span $V$ of an approximant, split by dimension, is admissible, with $\lvert L\rvert\le\dim V\le M$. This is what makes the nested-chain re-basing in 2.6 legitimate.

### 3b. Proposition 2.5(i) (fattenings): **Correct**; **the use in Cor 2.4 needs a quantitative hypothesis on $D$**

- $\langle\psi,v\otimes\sigma\rangle=N^{-1/2}\sum_yv(y)\sum_{\lvert z\rvert=k-\lvert y\rvert}\sigma(z)$ ($\psi$ is real). The inner sum has modulus $\le\binom D{k-\lvert y\rvert}2^{-D/2}$.
- Cauchy–Schwarz and $\sum_y\binom D{k-\lvert y\rvert}=\sum_j\binom{n-D}j\binom D{k-j}=\binom nk$ give $\mathrm{cap}\le2^{-D}\max_{0\le j\le k}\binom D{k-j}=\binom Dk2^{-D}$ for $D\ge2k$.
- *Tightness check.* At $n=D$ and $\sigma=\ket+^{\otimes n}$, the true capture is $\lvert\langle D^n_k,+^n\rangle\rvert^2=\binom nk2^{-n}$. So the bound is exact there.

**Fix for "Corollary 2.4's capture hypothesis holds [for fattenings] (any conditioning)."** The hypothesis is $\mathrm{cap}(V_H)\le\frac12((1-\delta)/(1+\delta))^2(1-\cos\theta)$. For a fattening this holds only if
$$D\ \ge\ \log_2\frac1{1-\cos\theta}+k\log_2D+2\log_2\frac{1+\delta}{1-\delta}+O(1).$$
In Corollary 2.4's regime, $1-\cos\theta\ge n^{5s-3+2\epsilon}$, so this means $D\gtrsim(3-5s)\log_2n+5\log_2\log n$.

This is not automatic. A span of states of dimension $>T=n^s$ can be a fattening with a small tensor factor $D$. The factor $D$ is a separate parameter from the term dimension. With the displayed condition added, the statement is correct.

### 3c. Proposition 2.5(ii) (weighted conditioning): **Correct**

- $\lvert\langle\psi,\sum c_hs_h\rangle\rvert\le N^{-1/2}\sum\lvert c_h\rvert a_h2^{-d_h/2}\le N^{-1/2}\lVert c\rVert\sqrt{\lvert H'\rvert\max a_h^22^{-d_h}}$.
- $\lVert y\rVert^2=c^\ast G_{H'}c\ge\lambda_{\min}\lVert c\rVert^2$. Hence $\mathrm{cap}(V_H)\le\lvert H'\rvert\max_ha_h^22^{-d_h}/(N\lambda_{\min})$.

Two small points.
- *Where $\omega_k$ is attained.* $\omega_k(T)=\max_{d>T}\pi_k(d)^22^{-d}$ is attained at $d=T+1$ only once $B_k(d)^22^{-d}$ is decreasing. That needs $B_k(d+1)/B_k(d)<\sqrt2$, roughly $d\ge3.4k$ ($d\gtrsim17$ at $k=5$). So "for $T\ge T_0(k)$" is needed, and it is stated. The asymptotic is $\omega_k(T)\approx T^{2k}2^{-T}/(2(k!)^2)$; the file's version, without the factor $1/2$, is still a valid upper bound.
- *Required conditioning.* The required $\lambda_{\min}\ge2\lvert H'\rvert\omega_5(T)/(N(1-\cos\theta)(\cdot)^2)$ is indeed $2^{-n^s(1-o(1))}\mathrm{poly}(n)/(1-\cos\theta)$. Correct.

Also note that the basis $(s_h)$ of $V_H$ must consist of states of dimension $>T$ for $\omega_k(T)$ to apply. Straightening inside $V_H$ can produce low-dimensional states: in the nested chain, the orthogonal basis contains $\hat s_1$ of dimension $1$. Then those states belong in $V_L$ instead. The statement handles this correctly with "If every $d_h>T$".

### 3d. Corollary 2.4 ($k=5$ reduction): **Correct after two cosmetic fixes**

- From Theorem 2.2: $M\pi_5(T)\ge N\cdot\frac12(\cdot)^2(1-\cos\theta)$. With $\pi_5(T)\le2T^5/120$ and $N\ge n^5/(2\cdot120)$ this gives $M\ge c\,n^{5}n^{5s-3+2\epsilon}n^{-5s}=c\,n^{2+2\epsilon}$. Correct.
- Fix 1. $B_5(T)\le2T^5/120$ fails for small $T$ (e.g. $T=1$: $B_5(1)=2>2/120$). It holds for $T\ge T_0$, with $T_0$ about $10$. Irrelevant at $T=n^s$ or $C\log n$.
- Fix 2. For $s=o(1)$, e.g. $T=C\log n$, the conclusion carries a polylog loss: $M\ge n^{2+2\epsilon}/\mathrm{polylog}$ when $1-\cos\theta\ge n^{-3+2\epsilon}$. The file writes $n^{5s-3+2\epsilon}$ with $s=o(1)$ and silently absorbs $T^5$. State it as $1-\cos\theta\ge n^{-3+2\epsilon}(\log n)^5$ for the clean $n^{2+2\epsilon}$.

It is an honest implication. Both hypotheses are open in general; see the band discussion in 2.7, which I did not referee in detail.

## 4. Nested chain and plane chain (orthogonal stabilizer bases of the span)

### 4a. Nested chain (§2.6): **Correct**

Take $A_j=\mathrm{span}(e_1,\dots,e_j)$ and $\hat s_j=(-1)^{x_j}\mathbf 1_{A_j}$.
- *Pairwise orthogonality.* For $i<j$, $x_j\equiv0$ on $A_i$, so $\langle\hat s_i,\hat s_j\rangle=\sum_{A_i}(-1)^{x_i}=0$. Likewise $\langle\hat s_j,\mathbf 1_{A_t}\rangle=\sum_{A_j}(-1)^{x_j}=0$.
- *Identity.* $\delta_0=2^{-t}\mathbf 1_{A_t}+\sum_{j\le t}2^{-j}\hat s_j$. Hand-checked at $t=1$, where it is $\delta_0=\frac12(\delta_0+\delta_{e_1})+\frac12(\delta_0-\delta_{e_1})$. At $t=2$, the value at $0$ is $\frac14+\frac12+\frac14=1$, and the values at $e_1$, $e_2$, $e_1+e_2$ are $\frac14-\frac12+\frac14$, $\frac14-\frac14$, $\frac14-\frac14$, all $0$. In general it is the Haar-type telescoping on the chain.
- So $\{\mathbf 1_{A_t},\hat s_1,\dots,\hat s_t\}$ consists of $t+1$ nonzero pairwise-orthogonal stabilizer states spanning $V=\mathrm{span}\{\delta_0,\hat s_1,\dots,\hat s_t\}$, which has dimension $t+1$. Normalised, it is an orthonormal stabilizer basis, and any dimension split of it has $\theta=\pi/2$.
- The presented-basis claim is also right. $x=\delta_0-\sum_{j\le T}2^{-j}\hat s_j=2^{-t}\mathbf 1_{A_t}+\sum_{T<j\le t}2^{-j}\hat s_j$ has $\lVert x\rVert^2=2^{-t}+\sum_{T<j\le t}2^{-j}\approx2^{-T}$ and distance $\lVert2^{-t}\mathbf 1_{A_t}\rVert=2^{-t/2}$ to $V_H=\mathrm{span}\{\hat s_j\}_{j>T}$. So $1-\cos\theta\le\sin^2\theta\le2^{-(t-T)}$.

### 4b. Plane chain, Proposition 3.6: **Correct**

The setup matches route 47 §1 exactly. The planes are $P_k=\{z_k,z_{k+1},z_{k+2},s_k\}$ for $k<N$. The point states are $\delta_{s_k}$, $\delta_{z_N}$ and $\delta_{z_{N+1}}$. So $m=2N+2$.
- Each $\hat P_k$ has flat nonzero modulus $\frac12$ at all four points, in particular at $z_k$.
- Downward induction from $k=N-1$ (support $\{z_{N-1},z_N,z_{N+1},s_{N-1}\}$) gives $\delta_{z_k}\in V$ for every $k$.
- The $2N+2$ points are distinct (route 47 §1, lowest-seed bookkeeping). So $V$ is the coordinate subspace on them, with $\Lambda^+(V)=1$.
- Consistency check: route 47 §2's near-null vector is $v=\frac12\delta_{z_0}$, which is itself a point mass of this basis.

**Scope remark (wording fix).** Two different "fattened plane chains" appear in the file. §3.4 says "(tensor with $\ket+^{\otimes D}$)", and for that one the claim is trivial ($\delta_z\otimes\ket+^{\otimes D}$). §2.6 means route 47 §4.4's leakage adversary: $d$-flats $F_k$ through $z_k,z_{k+1},z_{k+2}$, with point terms on all $2^d-3$ other points.

The Hand-back's "(and their fattenings) straighten" should say which one is meant. In fact the same induction also straightens the §4.4 version. Subtracting the private point components of $F_{N-1}$ leaves a vector on $\{z_{N-1},z_N,z_{N+1}\}$, and so on downward. So that span is again a coordinate subspace, provided every non-chain point of each flat carries a point term, which is how that adversary is built. So the claim extends. It should still be stated.

The consequence is worth recording, and it strengthens 05's own §2.6 conclusion. **In the flat-fattened chain the "small angle" disappears after re-basing.** Its span has an orthonormal basis of point masses, all of dimension $0$, so $V_H=0$ and the band obstruction is not witnessed by this family. The band problem of 2.7 needs a family that stays ill-conditioned modulo re-basing. None is known.

## 5. Proposition 3.1 (fattening: $\Lambda^+_{\ge D}=\Lambda^+$): **Correct**

- `def:lambdaplus` (main.tex l. 951–955) takes the infimum over $r$-dimensional stabilizer-spanned $V\subseteq\mathbb C^{2^n}$ *for any $n$*. So passing from $n$ to $n+D$ qubits is allowed.
- Every vector of $V'=V\otimes\ket+^{\otimes D}$ is $u\otimes\ket+^{\otimes D}$ with $u\in V$. So the only thing to show is that if $u\otimes\ket+^{\otimes D}$ is a stabilizer state then $u$ is one.
- **FCYBC is not actually needed here, and the file's argument is weaker than the paper's use.** The paper (l. 1040) needs FCYBC for the nontrivial statement that a stabilizer state inside $V_1\otimes V_2$ is a *product*. In Prop 3.1 productness is automatic. What remains is elementary. The support of $w=u\otimes\ket+^{\otimes D}$ is $\mathrm{supp}(u)\times\mathbb F_2^D$, which is affine, so $\mathrm{supp}(u)$ is affine. And $u(x)\propto w(x,0)$ is the restriction of a function $2^{-d/2}i^{\ell}(-1)^q$ to the affine slice $z=0$, which again has that form. (Contraction with $\bra+^{\otimes D}$, as the file says, also works.)
- So stabilizer bases of $V'$ are exactly the $\{s\otimes\ket+^{\otimes D}\}$, with identical Gram matrices, and every basis state has dimension $\ge D$. The paper's monotonicity proof uses the same device with $\ket0$ (l. 1012).

*Side check of the paper's own use (Prop 3.4 inherits it).* The claim that "a tensor power of a rigid $V$ is rigid" is true, and here is a short FCYBC proof. Let $w\in V\otimes W$ be stabilizer. By FCYBC, $\rho_A=\mathrm{tr}_Bw w^\ast$ is $2^{-p}$ times the projector onto a stabilizer code $C$ of dimension $2^p$, and $C\subseteq V$. If $p\ge1$, then $C$ contains more than $2^p$ stabilizer rays, which are therefore linearly dependent. But in a rigid $V$ the stabilizer rays form a basis, so any set of them is independent. Contradiction. So $p=0$, $w=u\otimes v$ with $u,v$ stabilizer, and rigid $\otimes$ rigid is rigid. The paper states the conclusion without this step; it may be worth adding there.

The consequences paragraph is fine. One loose constant: states with $a_l^22^{-d_l}\ge\tau$ satisfy $d_l\le\log_2(1/\tau)+2k\log_2d_l+O(1)$. The file's "$2\log_2(1/\tau)$" is a valid but loose upper bound.

## 6. Proposition 3.2 (stretched-exponential calibration): **Correct**

- `rem:xiroute` (l. 1018): $\Xi(r)\le r/\Lambda^+(r)$, with $\Xi(r)=\sup\{\xi(\eta):\chi(\eta)\le r\}$. The case $\chi(\eta)<r$ uses that $\Lambda^+$ is non-increasing (`prop:lambdaplus`).
- `rem:xivsF`: $\xi(\ket T^{\otimes m})=\sec^{2m}(\pi/8)$, and $\log_2\sec^2(\pi/8)=\log_2(4-2\sqrt2)=0.22845$.
- So with $r=\chi(\ket T^{\otimes m})\to\infty$: $0.22845\,m\ln2=0.15835\,m\le\ln r+r^c$, hence $r\ge(0.1584\,m-O(\log m))^{1/c}=(0.158\,m)^{1/c}(1-o(1))$. Any $c<1/2$ gives exponent $>2$. Correct.

**"Why this matters" paragraph: Correct after qubit bookkeeping.** The file writes "By Prop 3.1 that is $\Lambda^+(r)\ge2^{-r^{s/(2+\epsilon)}}$", but the demand is made on $n$ qubits and the span must fit. Here is the bookkeeping. Take the $T^{\otimes m}$ optimal span: $m$ qubits, dimension $r$. Fatten it by $D=n^s+1$ qubits into $n=\max(2m,\lceil r^{1/(2+\epsilon)}\rceil)$ qubits.
- If $n=2m$, then $r\le(2m)^{2+\epsilon}$. The demand gives $\lambda_{\min}\ge2^{-n^s}/\mathrm{poly}$ on the fattened span, so $0.158m\le\ln r+(2m)^s\ln2+O(\log m)=O(m^s)$. That is impossible for large $m$, since $s<1$.
- So $n=r^{1/(2+\epsilon)}$, and then $r\ge m^{(2+\epsilon)/s}(1-o(1))$.

The conclusion stands: the universal demand already implies $\chi(T^{\otimes m})\ge m^{3.3}$ for $s<3/5$. The poly factors in Prop 2.5(ii) do not affect this.

## 7. Layer-weighted straightening (§3.2–3.4)

### 7a. Theorem 3.3 as stated: **Wrong**. After the fix: **Correct**

**The problem.** The statement reads "for every $\delta$-approximant with span $V$, $\chi_\delta\ge M_+\ge((1-\delta)/(1+\delta))^2\binom nk\mu^+(V)$". The proof only gives $M_+(S')\ge(\cdot)^2N\mu(S')$, where $M_+(S')\le\dim V$ counts the states of the chosen basis $S'$. That bounds the size of *this* approximant, not $\chi_\delta$. The step "$\chi_\delta\ge M_+$" is valid only when the approximant is optimal.

**Counterexample (Refuted, any $k\ge1$).**
- Let $\phi=\psi=D^n_k$, written in the point basis $\{\delta_x\}_{x\in\Lambda_k}$. It is an exact approximant, so a $\delta$-approximant for every $\delta$.
- Its span $V$ is the coordinate subspace on $\Lambda_k$. The point basis has $a_l=1$ and $d_l=0$, so $\mu=\inf_c\lVert c\rVert^2/\lVert c\rVert^2=1$ and $\mu^+(V)\ge1$.
- The theorem as stated would give $\chi_\delta(D^n_k)\ge((1-\delta)/(1+\delta))^2N$.
- But pairing up the points of $\Lambda_k$ into 2-point sets writes $D^n_k$ with $\lceil N/2\rceil$ stabilizer terms, since every 2-point set is an affine line. So $\chi_\delta\le\chi\le\lceil N/2\rceil$.
- This contradicts the statement as soon as $((1-\delta)/(1+\delta))^2>1/2+1/N$, e.g. $\delta=0.1$ and $N\ge7$. At $k=1$ this is $W_n$, where $\chi(W_n)=\lceil n/2\rceil$ exactly (round 3), against the claimed $\ge0.669\,n$.

**Fix.** Two correct forms.
- (a) For every $\delta$-approximant with $M$ terms and span $V$: $M\ge\dim V\ge((1-\delta)/(1+\delta))^2N\mu^+(V)$.
- (b) Applying (a) to an optimal approximant, as the paper does in `thm:straighten`: $\chi_\delta\ge((1-\delta)/(1+\delta))^2N\,\mu^+_{\inf}(\chi_\delta)$. Here $\mu^+_{\inf}(r):=\inf\{\mu^+(V):\dim V=r,\ V\text{ stabilizer-spanned}\}$, and the optimal span has dimension exactly $\chi_\delta$ because minimal decompositions are independent.

All downstream uses in the file, namely "$n^{5/(1+\beta_\mu)}$ if $\mu_5^+(r)\gtrsim r^{-\beta_\mu}$", go through (b) and are unaffected. The proof is otherwise correct. The Cauchy–Schwarz over the $M_+$ states with $a_l>0$ is fine, and states with $a_l=0$ only enlarge $\mu$.

**"Contains `thm:straighten`": Correct, in the right scope.** $\mu(S)\ge\lambda_{\min}(G_S)/\max_la_l^22^{-d_l}\ge\lambda_{\min}(G_S)/\rho(\Lambda_k)$, so $\mu^+(V)\ge\Lambda^+(V)/\rho(\Lambda_k)$. Also $N/\rho=1/F(D^n_k)$ (`lem:flatF`). So (b) contains the robust `thm:straighten` for $D^n_k$, and more generally for any flat target. It does not contain the general-$\psi$ statement, nor the $\delta=0$ $\xi$-version.

**Integral form.** $G=D_SM_SD_S$ with $M_S\in\mathbb Z[i]$ (as in `thm:detbound`). Then $\mu(S)\ge\lambda_{\min}(\Pi^{-1}M_S\Pi^{-1})$. The substitution is $y=\Pi D_Sc$, together with $a_l\le\pi_k(d_l)$. Correct.

### 7b. The Sketch "on bounded dimension, $\mu_k=\lambda_{\min}(G)/\rho_k$ exactly": **Wrong as stated; the intended conclusion holds up to the constant $\rho_k$**

$\pi_k(d)^2=\rho_k2^d$ holds only in the window where the rigidity term is the minimum. At small $d$, $B_k(d)$ is smaller. For example $\pi_k(0)=1$, and at $k=5$, $B_5(d)<\sqrt{\rho_5}2^{d/2}$ for $d\le11$.

Counterexample: the orthonormal point basis has $\mu_k=1$, not $1/\rho_k$.

Correct statement (Proved here). Always $\pi_k(d)^2\le\rho_k2^d$, so $\mu_k\ge\lambda_{\min}(G)/\rho_k$. Whenever all $d_l$ satisfy $\pi_k(d_l)\ge2^{d_l/2}$, which at $k=5$ holds for all $d\le\approx60$, write $\mu_k=\inf_w w^\ast Mw/\lVert\Pi w\rVert^2$. Then $\lVert\Pi w\rVert\ge\lVert D^{-1}w\rVert$ gives $\mu_k\le\inf_ww^\ast Mw/\lVert D^{-1}w\rVert^2=\lambda_{\min}(G)$. So in bounded dimension
$$\lambda_{\min}(G)/\rho_k\ \le\ \mu_k\ \le\ \lambda_{\min}(G),$$
and the inheritance claim ("polynomial $\mu_k^+$ needs polynomial $\Lambda^+$ on such spans") holds.

### 7c. Proposition 3.4 and the $0.2177$ exponent: **Correct (for the target-free proxy $\mu_k$)**

- Rigidity of $V^{\otimes m}$ holds, by the FCYBC argument in §5 above. The product basis has integral Gram $M_V^{\otimes m}$, since $D$ and $G$ both tensorise.
- Upper bound: test $y=\Pi z$ with $z=u^{\otimes m}$. The quotient is $z^\ast M^{\otimes m}z/\lVert\Pi z\rVert^2\le\lambda_{\min}(M_V)^m$, using $\pi_k\ge1$. This is true: $\pi_k(0)=1$ and $\pi_k$ is non-decreasing.
- Lower bound: $\Pi^{-1}M\Pi^{-1}\succeq\lambda_{\min}(M)^m\Pi^{-2}$.
- $\lambda_{\min}(M)\ge\lambda_{\min}(G)$, because $D^{-1}\succeq I$.
- The tower curve extends to all $r$ by the paper's monotonicity device (l. 1012). $V\otimes\ket0$ changes nothing. The added orthogonal-block state $\ket{+^{n+1}}\ket1$ has $\mu_k=2^{n+1}/\pi_k(n+1)^2\gg1$, and since $M$ is block-diagonal, $\mu_k^+(V')=\min(\mu_k^+(V),\cdot)\le\mu_k^+(V)$. So $\mu_k^+$ is non-increasing too. The file does not say this; it should.

**$V_\ast$ numbers.**
- $M=\begin{pmatrix}1&1\\1&8\end{pmatrix}$, since $M_{12}=2^{0}\cdot2^{3/2}\cdot2^{-3/2}=1$.
- $\lambda_{\min}=(9-\sqrt{53})/2=(9-7.28011)/2=0.859945$.
- $\log_2(1/0.859945)=0.15088/0.69315=0.2177$.
- Against $\beta_0=\log_2(1/(1-2^{-3/2}))=0.6293$. **Correct.**

**Scope caveat (should be stated).** Proposition 3.4 bounds $\mu_k$, the worst case over targets, which replaces $a_l$ by $\pi_k(d_l)$. It is *not* an obstruction for the target-relative $\mu$ of Theorem 3.3. Embedded in $n$ qubits, the tower states can have $a_l\ll\pi_k(d_l)$, or even $a_l=0$; for example $\ket{000}^{\otimes m}$ is the point $0\notin\Lambda_k$. So "$\beta_\mu\ge0.2177$" is an obstruction to the *target-free* $\mu_k$ route only. The Hand-back phrase "the known obstruction is only $\beta_\mu\ge0.2177$" should say $\mu_k$.

Also note: if $\lambda_{\min}(M_V)\ge1$, then $\beta_\mu(V)$ as defined is $\le0$, meaning no decay.

**The $1.0458$ tower (conditional): Correct.** With a common dimension $d$, $M=2^dG$ and $\lambda_{\min}(M)=0.31699\cdot2^d\ge1.268$ for $d\ge2$.

Here is a structural hint for the requested computation. $\Lambda^+(3)=0.3169873=(3-\sqrt3)/4=1-2^{-1/2}\cos(\pi/12)$. This is consistent with three pairwise overlaps of modulus exactly $2^{-3/2}$, matching `rem:lambdameasured`. It does not fix the dimensions.
- A common dimension $d=1$ is impossible, since $\lvert M_{ij}\rvert=2^{d-3/2}$ must be the modulus of a nonzero Gaussian integer, hence $\ge1$.
- Mixed profiles such as $(0,3,3)$ are arithmetically possible ($\lvert M_{12}\rvert=1$, $\lvert M_{23}\rvert=2^{3/2}$), and then $\lambda_{\min}(M)<1$ is possible.

So the computation is genuinely needed. I agree with next step 1.

### 7d. Proposition 3.5: **Correct**

- $M_{S\otimes+^D}=2^DM_S$, because all dimensions shift by $D$ and $G$ is unchanged.
- $M_S\succeq\lambda_{\min}(G_S)I$, and $\Pi\preceq B_k(n)I$.

The bound is only informative for $D\gtrsim2k\log_2n+\log_2(1/\lambda_{\min}(G_S))$. That suffices for the stated purpose: fattening cannot manufacture $\mu_k$-hardness.

---

## Hand-back

**Verdicts.**

| item | claim in 05 | verdict |
|---|---|---|
| (1) | Thm 2.1 amplitude-priced coverage; gap corollary | **Correct** (gap corollary is useful only with polynomial $\ell_1$ mass, as the file says) |
| (2) | Prop 2.3 junk dichotomy | **Correct**. "Exponentially ill-conditioned" in (B) presumes polynomially bounded $\lVert\phi_H\rVert$; otherwise it falls into leakage, so the dichotomy is still exhaustive |
| (3) | Thm 2.2 angle-priced coverage | **Correct**. Add to the statement that $V_L$ may be any $\le M$ low stabilizer states (e.g. a re-chosen basis of the span) |
| (3) | Prop 2.5(i) fattenings | **Correct** (bound tight at $n=D$). **Fix:** it meets Cor 2.4's hypothesis only if $D\ge\log_2\frac1{1-\cos\theta}+k\log_2D+O_\delta(1)$, i.e. $D\gtrsim(3-5s)\log_2n$. "Any fattening" is too strong |
| (3) | Prop 2.5(ii) weighted conditioning, $\lambda_{\min}\ge2^{-n^s}\mathrm{poly}/(1-\cos\theta)$ | **Correct** ($T\ge T_0(k)\approx3.4k$; basis states must all have $d>T$) |
| (3) | Cor 2.4 ($k=5$ reduction) | **Correct after cosmetic fixes**: $B_5(T)\le2T^5/120$ needs $T\ge T_0$; the $s=o(1)$ case loses $(\log n)^5$ |
| (4) | Nested chain: $\{\mathbf 1_{A_t},\hat s_1..\hat s_t\}$ orthogonal stabilizer basis; presented-basis angle $\le2^{-(t-T)}$ | **Correct** (identity hand-checked at $t=1,2$) |
| (4) | Prop 3.6 plane chain spans a coordinate subspace | **Correct**. Wording fix: the "fattened" chain in §3.4 is the tensor one. The same induction also straightens route 47 §4.4's flat-fattened leakage chain, so that adversary does not witness the band obstruction modulo re-basing |
| (5) | Prop 3.1 $\Lambda^+_{\ge D}=\Lambda^+$ | **Correct**. FCYBC is not needed: productness is automatic in $V\otimes\ket+^{\otimes D}$, and the rest is elementary. The paper's tensor-rigidity claim (used in 3.4) is also verified here with a short FCYBC + linear-independence argument |
| (6) | Prop 3.2 $\Lambda^+\ge e^{-r^c}\Rightarrow\chi(T^{\otimes m})\ge(0.158m)^{1/c}$ | **Correct**. The "why this matters" reduction is correct after explicit qubit bookkeeping ($n=\max(2m,r^{1/(2+\epsilon)})$) |
| (7) | Thm 3.3 "for every $\delta$-approximant with span $V$, $\chi_\delta\ge(\cdot)^2N\mu^+(V)$" | **Wrong as stated**. Counterexample: $D^n_k$ in its point basis has $\mu^+\ge1$, but $\chi\le\lceil N/2\rceil$ (at $k=1$, $\chi(W_n)=\lceil n/2\rceil$). **Fix:** $M\ge\dim V\ge(\cdot)^2N\mu^+(V)$, hence $\chi_\delta\ge(\cdot)^2N\inf_{\dim V=\chi_\delta}\mu^+(V)$, as in the paper's `thm:straighten` proof. Downstream uses unaffected |
| (7) | "contains `thm:straighten`" | **Correct** for flat targets, robust form: $\mu^+\ge\Lambda^+/\rho$ and $N/\rho=1/F$ |
| (7) | Sketch "$\mu_k=\lambda_{\min}(G)/\rho_k$ exactly in bounded dimension" | **Wrong as stated** (the point basis has $\mu_k=1$). Correct: $\lambda_{\min}(G)/\rho_k\le\mu_k\le\lambda_{\min}(G)$ for $d\lesssim60$ at $k=5$. The inheritance conclusion survives |
| (7) | Prop 3.4 tower exponent $\log_v(1/\lambda_{\min}(M_V))$; $V_\ast$: $0.2177$ | **Correct** for the proxy $\mu_k$. Monotonicity in $r$ transfers (add this). It is **not** an obstruction to the target-relative $\mu$; relabel "$\beta_\mu$" as "$\beta_{\mu_k}$" |
| (7) | $1.0458$ tower gives no $\mu_k$-decay if common dimension $\ge2$ | **Correct (conditional)**. $\Lambda^+(3)=(3-\sqrt3)/4$; common $d=1$ is impossible, mixed $(0,3,3)$ is possible, so the computation is needed |
| (7) | Prop 3.5 | **Correct** |

**Net effect on the program.** No exponent in 05 changes. The unconditional result (Cor 1.3, coordinator-verified) and the conditional reductions stand. The one false statement, Thm 3.3, is a mis-quantification with a one-line fix. The most useful new observation from this referee pass is in §4b. The only known small-angle (band) adversary, route 47's flat-fattened chain, straightens to a coordinate subspace. So the band obstruction of 05 §2.7 currently has *no* witness modulo re-basing. A candidate band adversary must be sought among spans that stay ill-conditioned in every stabilizer basis. Rigid spans are the natural place to look.

**Requests.**
- Coordinator/agent 01: carry out 05's next step 1, the dimensions of the $\Lambda^+(3)$ extremiser and $\lambda_{\min}(M_V)$.
- Agent 05: apply the fixes to Thm 3.3, Prop 2.5(i), the §3.3 Sketch and the $\beta_\mu$ labelling.

