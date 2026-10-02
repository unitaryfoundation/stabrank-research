# Agent 18: the layer-weighted $\mu$ route: fattening, towers, lower bounds

**Status:** DONE (2026-09-27). Main findings:
- Fattening does not transfer hardness to $\mu$ (Proved).
- **Target-relativity buys nothing against towers** (Proved). The $(0,3,3)$ tower embeds in $n$ qubits with every basis state but one meeting $\Lambda_k$. So the target-relative $\mu^+_{\inf}(r)\le(1+o(1))r^{-0.4679}$ is a genuine obstruction, not only one for the proxy $\mu_k$.
- Every rigid 3-dimensional $V$ has $\lambda_{\min}(M_V)\ge0.586$ (Proved), so its $\mu$-tower exponent is at most $0.487<1/2$. Among one-point presentations the minimum is exactly $0.598107$ (Proved).
- Three rigidity lemmas: overlap $\ge1/2$ implies non-rigid; at most one point state; a point is only in states of dimension $\ge3$ (all Proved).
- In dimension 4 there is an explicit candidate $V_4=\mathrm{span}(\delta_0,\ket{+++},i^{\lvert x\rvert},i^{\varphi})$ with $\lambda_{\min}(M)\le0.3845$ (Proved). If $V_4$ is rigid (unchecked: one computation), its tower gives $\beta_\mu\ge0.690>1/2$ and **kills the universal $\mu$ route at $k=3$**; $k=5$ survives ($n^{2.96}$). Also Proved: the fully aligned pattern (all three Gauss sums of real part $-2$) is impossible.
- No universal lower bound $\mu^+\ge r^{-\beta}$ with $\beta<1/2$. Instead I give a capture-direction refinement $Q$ with a spectral split (Theorem 4.1, Proved). Towers on few qubits cannot defeat it. It motivates Conjecture 4.2, which is strictly weaker than the $\mu$ route and still gives $N^{1/(1+\beta)}$.

Notation as in `05-junk-k5.md` §3.2 and `07-referee-05.md` §7a:
- $S=(s_l)$ is a stabilizer basis of $V$, $\dim V=r$, with Gram matrix $G$.
- $w_l:=a_l^22^{-d_l}$ with $a_l=\lvert A_l\cap\Lambda_k\rvert$, and $W=\mathrm{diag}(w_l)$.
- $\hat s_l=2^{d_l/2}s_l$ is the unnormalised phase indicator, and $M=(\langle\hat s_l,\hat s_{l'}\rangle)$ is the integral Gram. So $G=DMD$ with $D=\mathrm{diag}(2^{-d_l/2})$.
- $\mu(S)=\inf_c c^\ast Gc/c^\ast Wc$ and $\mu^+(V)=\max_S\mu(S)$.
- The corrected theorem (07 §7a(b)) is $\chi_\delta\ge((1-\delta)/(1+\delta))^2N\,\mu^+_{\inf}(\chi_\delta)$ with $\mu^+_{\inf}(r)=\inf_{\dim V=r}\mu^+(V)$.

---

## 1. Two reformulations of $\mu$

**Lemma 1.1 (duality formula; Proved).**
$$\mu(S)^{-1}=\lambda_{\max}\big(W^{1/2}G^{-1}W^{1/2}\big)=\sup_{\phi\in V,\ \lVert\phi\rVert=1}\ \sum_lw_l\lvert c_l(\phi)\rvert^2 ,$$
where $c_l(\phi)=\langle\tilde s_l,\phi\rangle$ are the coordinates of $\phi$ in $S$ (with $\tilde s$ the dual basis). In the coordinates $y=Dc$, i.e. $y_l=2^{-d_l/2}c_l$, one has
$$\mu(S)=\inf_y\frac{y^\ast My}{\sum_la_l^2\lvert y_l\rvert^2}.$$
Coordinates with $a_l=0$ enter only through a Schur complement. Explicitly, $\mu(S)=1/\lambda_{\max}(A(M^{-1})_{LL}A)$, where $L=\{l:a_l>0\}$ and $A=\mathrm{diag}(a_l)_{l\in L}$.

*Proof.* $\sup_cc^\ast Wc/c^\ast Gc=\sup_u u^\ast G^{-1/2}WG^{-1/2}u/\lVert u\rVert^2=\lambda_{\max}(G^{-1/2}WG^{-1/2})$, and this equals $\lambda_{\max}(W^{1/2}G^{-1}W^{1/2})$. The $y$ form follows from $c^\ast Gc=y^\ast My$ and $c^\ast Wc=\sum a_l^2\lvert y_l\rvert^2$. For the Schur form, run the same computation with $G\to M$ and $W\to\mathrm{diag}(a_l^2)$, which is supported on $L$: $\lambda_{\max}(\mathrm{diag}(a^2)^{1/2}M^{-1}\mathrm{diag}(a^2)^{1/2})=\lambda_{\max}(A(M^{-1})_{LL}A)$. $\square$

**Lemma 1.2 ($\mu$ is a capture bound; Proved).** For every stabilizer basis $S$ of $V$,
$$\mathrm{cap}(V)=\lVert P_V\psi\rVert^2\ \le\ \frac{M_+(S)}{N\,\mu(S)},\qquad M_+(S)=\#\{l:a_l>0\}\le r.$$

*Proof.* Let $\phi=P_V\psi/\lVert P_V\psi\rVert$ and write $\phi=\sum c_ls_l$. Then
$$\lVert P_V\psi\rVert=\langle\psi,\phi\rangle\le N^{-1/2}\sum_l\lvert c_l\rvert a_l2^{-d_l/2}\le N^{-1/2}\sqrt{M_+}\sqrt{c^\ast Wc}\le N^{-1/2}\sqrt{M_+/\mu(S)}.\ \square$$

**Consequence.** A bound $\mu^+_{\inf}(r)\ge c\,r^{-\beta}$ implies $\mathrm{cap}_r\le r^{1+\beta}/(cN)=r^{1+\beta}F/(c\rho_k)$. That is the brief's capture program with amplification exponent $a=1+\beta$ (brief: $a<3/2$ at $k=3$, $a<5/2$ at $k=5$). **So the $\mu$ route is a sufficient condition for the capture program, and strictly stronger than it.** It demands the bound for *every* unit vector of $V$ against the diagonal weights $W$, not only for the $\psi$ direction. Every obstruction to the capture program obstructs $\mu$, but not conversely. §3 shows that the converse gap is real: towers obstruct $\mu$ while capturing almost nothing.

---

## 2. Task 1: fattening does not transfer to $\mu$

**Proposition 2.1 (Proved).** Let $S$ be a basis of stabilizer states on $n-D$ qubits, and let $S'=S\otimes\ket+^{\otimes D}$ on $n$ qubits, with target $D^n_k$. Then
$$\mu(S')\ \ge\ \frac{\lambda_{\min}(G_S)\,2^{D+d_{\min}}}{B_k(d_{\max}+D)^2},\qquad B_k(d)=\sum_{j\le k}\binom dj .$$

*Proof.*
- $G_{S'}=G_S$.
- The support of $s_l\otimes\ket+^{\otimes D}$ is the $(d_l+D)$-flat $A_l\times\mathbb F_2^D$. So $a'_l\le B_k(d_l+D)$ by 05 Lemma 1.1, and $w'_l\le B_k(d_l+D)^22^{-d_l-D}$.
- Therefore $\mu(S')\ge\lambda_{\min}(G_S)/\max_lw'_l$. $\square$

So fattening *raises* $\mu$ by $2^D/\mathrm{poly}(D)$. It keeps $\mu$ small only if $D\le\log_2(1/\lambda_{\min}(G_S))+2k\log_2(d_{\max}+D)+O(1)$. For a $\Lambda^+$-hard family ($\lambda\approx r^{-\beta}$) that means $D=O(\log r)$, and then the fattened states are not "high-dimensional" in the sense of 05 Prop 3.1. **The BG-hardness argument of 05 Prop 3.1 does not transfer (Refuted as a transfer).** This agrees with 05 Prop 3.5, which was proved for $\mu_k$; the target-relative version is the same computation.

**Why no other embedding transfers generic $\Lambda^+$-hardness either (Proved, elementary).**
- $\mu(S)\le\lambda_{\min}(G_S)/\min_lw_l$, by testing the bottom eigenvector of $G$. A reduction "bound on $\mu^+$ $\Rightarrow$ bound on $\Lambda^+(V_0)$" would therefore need an embedding of $V_0$ in which *every* stabilizer state of the span has $w\ge w_0\ge1/\mathrm{poly}$.
- But $w\le B_k(d)^22^{-d}$, so all those states must have $d\le2k\log_2d+\log_2(1/w_0)=O(\log n)$.
- The cleanest way to make every $w_l$ large is to put the affine hull of all supports inside $\Lambda_k$. A flat contained in $\Lambda_k$ has $2^d=\lvert A\cap\Lambda_k\rvert\le B_k(d)$, hence $d\le k$. So such hulls have dimension $\le k$, and the embedded $V_0$ has dimension $\le2^k$: bounded.
- So a generic reduction to $\Lambda^+$ is only available through towers. Those are treated next, and they *do* transfer, partially.

---

## 3. Task 2: towers are genuine obstructions to the target-relative $\mu$

### 3.1 The $(0,3,3)$ tower in the layer

Take 01's presentation of the rigid 3-dimensional $V_0$: $s_1=\delta_p$, and $s_2,s_3$ full-support phases on $\mathbb F_2^3$. Apply the Clifford $X$-shift that sends $p$ to $000$. This does not change $G$, $M$ or the dimensions. The integral Gram is
$$M_0=\begin{pmatrix}1&\alpha&\beta\\\bar\alpha&8&\gamma\\\bar\beta&\bar\gamma&8\end{pmatrix},\quad\lvert\alpha\rvert=\lvert\beta\rvert=1,\ \lvert\gamma\rvert=2^{3/2},\ \mathrm{Re}(\alpha\gamma\bar\beta)=-2 .$$
Here $\alpha\gamma\bar\beta=M_{12}M_{23}M_{31}$ is the only phase invariant of the triple.
In 01's phases $\alpha=i$, $\beta=-i$, $\gamma=2+2i$. I checked $\det(M_0-\lambda)=(1-\lambda)(8-\lambda)^2+2\mathrm{Re}(\alpha\gamma\bar\beta)-(8-\lambda)(\lvert\alpha\rvert^2+\lvert\beta\rvert^2)-8(1-\lambda)$, and it vanishes at $\lambda=0.598107$ (to 4 digits). Also $\det M_0=36$.

**Bottom eigenvector (computed by hand).** $u=(1,u_2,u_3)/\lVert\cdot\rVert$ with $u_2=-0.04275+0.20095i$ and $u_3=u_2-0.40189i$, so $\lvert u_2\rvert^2=\lvert u_3\rvert^2=0.04221$. The point carries the fraction $\lvert u_1\rvert^2=0.92216$.

**Theorem 3.1 (target-relative tower; Proved, given rigidity of $V_0^{\otimes m}$, i.e. FCYBC as in 07 §5).** Let $k\le3$ and $n\ge3m$. Let $V=V_0^{\otimes m}\otimes\ket{0}^{\otimes(n-3m)}$, of dimension $r=3^m$. Then
$$\mu^+(V)=\mu(S^{\otimes m})\ \le\ \frac{0.598107^m}{1-0.92216^m}=(1+o(1))\,r^{-0.46786}.$$
For $k=5$ the same holds with denominator $1-0.92216^m-m\,0.92216^{m-1}0.07784$. For general fixed $k$ the loss is $1-O(m^{k}0.922^m)$.

*Proof.*
- $V$ is rigid, so $\mu^+(V)=\mu(S^{\otimes m})$.
- Index product states by $J\subseteq[m]$, the blocks carrying the point factor, together with a choice of $s_2/s_3$ on each other block. The support of such a state is the coordinate subspace $\{x:x_{\mathrm{block}\,t}=0\ \forall t\in J\}$, of dimension $3(m-\lvert J\rvert)$. It meets $\Lambda_k$ in $\binom{3(m-\lvert J\rvert)}k\ge1$ points whenever $3(m-\lvert J\rvert)\ge k$.
- Test $y=u^{\otimes m}$ in Lemma 1.1: $y^\ast M_0^{\otimes m}y=0.598107^m$.
- $\sum_la_l^2\lvert y_l\rvert^2\ge\sum_{J:3(m-\lvert J\rvert)\ge k}\lvert u_1\rvert^{2\lvert J\rvert}(1-\lvert u_1\rvert^2)^{m-\lvert J\rvert}$, which equals $1-\Pr[\mathrm{Bin}(m,0.922)>m-k/3]$. $\square$

Using $a_l=\binom{3(m-\lvert J\rvert)}k$ instead of $a_l\ge1$ gains a further factor of about $\mathbb E\binom{3X}{k}^2$ with $X\sim\mathrm{Bin}(m,0.078)$, i.e. $\Theta(m^{2k})=\mathrm{polylog}(r)$. That changes no exponent.

**Consequences.**
- **(Refuted: the premise that target-relativity escapes towers.)** Terms with $a_l=0$ are free, but the adversary can arrange $a_l\ge1$ for all but one basis state. So the target-relative $\mu^+_{\inf}(r)\le r^{-0.4679+o(1)}$ at every $k\ge1$. This is exactly the target-free value of 05 Prop 3.4 / 01 §3. **In general (Proved by the same argument):** for any rigid $V_0$ whose basis supports all contain a common point, and whose shifted product supports meet $\Lambda_k$ whenever their dimension is $\ge k$, the target-relative tower exponent equals the target-free $\log_v(1/\lambda_{\min}(M_{V_0}))$ up to polylog factors.
- The best the $\mu$ route can then give at $k=3$ is $\beta\ge0.4679$, i.e. $\chi_\delta(D^n_3)=\Omega(n^{3/1.4679})=\Omega(n^{2.044})$. That is still superquadratic, so $k=3$ is not excluded by this tower; the margin is $0.032$ in $\beta$. At $k=4$ it gives $n^{2.725}$, and at $k=5$, $n^{3.406}$.
- **This tower does not obstruct the capture program.** Its span lives on $3m=O(\log r)$ qubits, so $\mathrm{cap}(V)\le\binom{3m}k/N$ by coverage (05 F2). The gap between Lemma 1.2's two sides is exactly this.

### 3.2 Rigidity lemmas

**Lemma 3.2 (overlap $\ge1/2$ forces non-rigidity; Proved).** If $s,t$ are stabilizer states with $\lvert\langle s,t\rangle\rvert\in\{2^{-1/2},2^{-1}\}$, then $\mathrm{span}(s,t)$ contains a third stabilizer ray.

*Proof.*
- Choose a Clifford $C$ with $Cs=\ket{0^n}=\delta_0$.
- Then $t':=Ct$ has $\lvert t'(0)\rvert=2^{-j/2}$ with $j\in\{1,2\}$. So $0\in A=\mathrm{supp}\,t'$, and $\dim A=j$.
- On the $j$-dimensional linear space $A$, the indicator $[x=0]$ is a polynomial of degree $j\le2$ in coordinates of $A$. So $(-1)^{[x=0]}$ is a quadratic phase on $A$. Any quadratic form on $A$ extends to $\mathbb F_2^n$ (01 §1), so $t'':=t'(-1)^{[x=0]}=t'-2t'(0)\delta_0$ is a stabilizer state.
- $t''$ lies in $\mathrm{span}(\delta_0,t')$ and is proportional to neither, since $\lvert A\rvert\ge2$. Pull back by $C^{-1}$. $\square$

(At $j=3$ the indicator is cubic, and indeed $V_\ast$ is rigid. So $2^{-3/2}$ is exactly the largest overlap allowed in a rigid span, as `rem:lambdameasured` observed empirically.)

**Lemma 3.3 (Proved).** A rigid $V$ contains at most one point state. If $\delta_p\in V$ is its point state, then every other basis state whose support contains $p$ has dimension $\ge3$.

*Proof.* If $\delta_p,\delta_q\in V$, then $(\delta_p+\delta_q)/\sqrt2$ is a stabilizer state in $V$. If $p\in\mathrm{supp}\,s$ and $d_s\in\{1,2\}$, then $\lvert\langle\delta_p,s\rangle\rvert=2^{-d_s/2}\ge1/2$, and Lemma 3.2 applies. $\square$

So in a rigid $V$: $\lvert G_{ll'}\rvert\in\{0\}\cup\{2^{-j/2}:j\ge3\}$, hence $\lvert M_{ll'}\rvert\le2^{(d_l+d_{l'}-3)/2}$, and at most one diagonal entry of $M$ equals $1$.

**Lemma 3.4 (arrow bound; Proved).** Let $M=\begin{pmatrix}a&b\\b^\ast&N\end{pmatrix}$ be Hermitian with $a$ a scalar. Then $\lambda_{\min}(M)$ is at least the smaller root of $(a-\lambda)(\lambda_{\min}(N)-\lambda)=\lVert b\rVert^2$.

*Proof.* An eigenvalue $\lambda<\min(a,\lambda_{\min}(N))$ satisfies $a-\lambda=b(N-\lambda)^{-1}b^\ast\le\lVert b\rVert^2/(\lambda_{\min}(N)-\lambda)$. $\square$

### 3.3 All rigid 3-dimensional spans

**Theorem 3.5 (Proved).** Every rigid 3-dimensional stabilizer-spanned $V$, in any number of qubits and any presentation, has
$$\lambda_{\min}(M_V)\ \ge\ 2-\sqrt2=0.5858 .$$
If $V$ contains a point state, then $\lambda_{\min}(M_V)\ge0.598107$, with equality exactly for pattern $(0,3,3)$ with the point in both supports, $\lvert\gamma\rvert=2^{3/2}$ and $\mathrm{Re}(\alpha\gamma\bar\beta)=-2$. Hence every rigid 3-dimensional tower has $\mu$-exponent $\le\log_3(1/0.5858)=0.4868<1/2$.

*Proof.*
- **(a) No point state.** Then all $d_l\ge1$. Gershgorin with overlaps $\le2^{-3/2}$ gives $\lambda_{\min}(G)\ge1-2^{-1/2}$. Then $y^\ast My=c^\ast Gc\ge\lambda_{\min}(G)\sum_l2^{d_l}\lvert y_l\rvert^2\ge2(1-2^{-1/2})\lVert y\rVert^2$.
- **(b) One point $\delta_p$, contained in both other supports.** By Lemma 3.3, $d_2,d_3\ge3$. Here $\lVert b\rVert^2=2$, and $N=\begin{pmatrix}2^{d_2}&\gamma\\\bar\gamma&2^{d_3}\end{pmatrix}$ with $\lvert\gamma\rvert^2\le2^{d_2+d_3-3}$.
  - With $x=2^{d_2}$ and $y=2^{d_3}$, we get $\lambda_{\min}(N)\ge\tfrac12\big(x+y-\sqrt{x^2+y^2-\tfrac32xy}\big)$, which is increasing in $x$ and in $y$. [The derivative in $y$ is positive iff $(2y-\tfrac32x)^2<4(x^2+y^2-\tfrac32xy)$, iff $\tfrac94x^2<4x^2$.]
  - If $(d_2,d_3)\ne(3,3)$: $\lambda_{\min}(N)\ge6.343$, its value at $(3,4)$. Lemma 3.4 gives $\lambda\ge\tfrac12(7.343-\sqrt{5.343^2+8})=0.649$.
  - If $(3,3)$ and $\lvert\gamma\rvert\le2$ (overlap $\le2^{-2}$): $\lambda_{\min}(N)\ge6$, so $\lambda\ge\tfrac12(7-\sqrt{33})=0.628$.
  - If $(3,3)$ and $\lvert\gamma\rvert=2^{3/2}$: $\gamma\in\mathbb Z[i]$ has norm $8$, so $\gamma\in\{\pm2\pm2i\}$. $\alpha=\hat s_2(p)$ and $\beta=\hat s_3(p)$ are powers of $i$. So $\alpha\gamma\bar\beta\in\{\pm2\pm2i\}$, and $\mathrm{Re}=\pm2$. The characteristic polynomial is $(1-\lambda)(8-\lambda)^2\pm4-2(8-\lambda)-8(1-\lambda)$. Its smallest root is $0.598107$ for $-$ and $0.764$ for $+$.
- **(c) One point $\delta_p$, contained only in $\mathrm{supp}\,s_2$** ($d_2\ge3$, $d_3\ge1$). Here $\lambda_{\min}(N)\ge2(1-2^{-3/2})>0.6$. An eigenvalue $\lambda\le0.6$ would satisfy
$$1-\lambda=\Big(2^{d_2}-\lambda-\frac{\lvert\gamma\rvert^2}{2^{d_3}-\lambda}\Big)^{-1}.$$
  But $\lvert\gamma\rvert^2/(2^{d_3}-\lambda)\le2^{d_2-3}\cdot2/(2-0.6)$. So the right side is $\le1/(8\cdot0.821-0.6)<0.17<0.4\le1-\lambda$. Contradiction.
- **(d) Point in no other support.** $M$ is block-diagonal, and $\lambda_{\min}\ge\min(1,2(1-2^{-3/2}))=1$. $\square$

This settles 01's Conjecture at $v=3$ up to case (a). The minimum over *all* rigid triples lies in $[0.5858,0.598107]$. **Conjecture 3.6:** it equals $0.598107$, so case (a) never goes below it; 01's table gives $\ge0.914$ for the no-point patterns of the $\Lambda^+(3)$ Gram.

### 3.4 Mixed towers cannot beat the best factor

**Proposition 3.7 (Proved).** For rigid $V_1,V_2$ of dimensions $v_1,v_2$, the product $V_1\otimes V_2$ is rigid (07 §5), with $M=M_1\otimes M_2$ and $\lambda_{\min}(M)=\lambda_{\min}(M_1)\lambda_{\min}(M_2)$. Its tower exponent is
$$\frac{\log(1/\lambda_1)+\log(1/\lambda_2)}{\log v_1+\log v_2}\ \le\ \max_i\log_{v_i}(1/\lambda_i).$$
So tensor towers of mixed rigid factors (the $(0,3,3)$ space, $V_\ast$, anything else) never exceed the best single factor. In particular, towers built from rigid spaces of dimension $\le3$ have $\mu$-exponent $\le0.4868$ (Theorem 3.5), and $\le0.4679$ if Conjecture 3.6 holds. $\square$

**Relation to $\Lambda^+$ (Proved).** $\lambda_{\min}(M_V)\ge\lambda_{\min}(G_V)$ (05 Prop 3.4). So for every rigid $V$ the $\mu$-tower exponent is at most the $\Lambda^+$-tower exponent. The only proved $\Lambda^+$-tower exponent is $1.0458$, and the measured small-$r$ values of $\log_r(1/\Lambda^+(r))$ are $\le1.26$ (`rem:lambdameasured`). **Hence no known tower obstructs the $\mu$ route at $k=5$ (threshold $3/2$), even in the worst presentation.** Even $\beta=1.26$ would give $n^{5/2.26}=n^{2.21}$.

### 3.5 Dimension 4: an explicit criterion that would close $k=3$

At $v=4$ a tower beats $1/2$ iff $\lambda_{\min}(M_V)<1/2$. Rigid spans have at most one point state (Lemma 3.3). The natural candidate is $V=\mathrm{span}(\delta_0,s_2,s_3,s_4)$ with $s_j$ full-support phases on $\mathbb F_2^3$ (so $\hat s_j(0)=1$ after a global phase) and pairwise $\lvert M_{jl}\rvert=2^{3/2}$.

**Proposition 3.8 (Proved).** In this configuration, if $\mathrm{Re}\,M_{jl}=-2$ for all three pairs $j<l$ in $\{2,3,4\}$, then $\lambda_{\min}(M_V)\le1/4$.

*Proof.* Test $y=(-3,1,1,1)$. Then $y^\ast My=9-2\cdot3\cdot3+\mathbf 1^\ast N\mathbf 1=9-18+(24-12)=3$, and $\lVert y\rVert^2=12$. $\square$

On three qubits $\lvert M_{jl}\rvert\in\{0,2^{3/2},4,4\sqrt2,8\}$ (Gauss sums of $\mathbb Z_4$-quadratics in 3 variables), and rigidity excludes $\ge4$ by Lemma 3.2.

**Setup for the hand classification.** Write $\hat s_j=i^{\varphi_j}$ with $\varphi(x)=\sum_ja_jx_j+2\sum_{j<l}q_{jl}x_jx_l\in\mathbb Z_4$ and $\varphi(0)=0$.
- The map $\varphi\mapsto B(\varphi)$, the symmetric $\mathbb F_2$-matrix with diagonal $a\bmod2$ and off-diagonal $q$, is additive.
- $\lvert S(\varphi)\rvert=2^{3/2}$ iff $B(\varphi)$ is nonsingular. Then $S(\varphi)=2^{3/2}e^{i\pi b(\varphi)/4}$ with $b$ odd (the Brown invariant). $\mathrm{Re}\,S=-2$ iff $b\in\{3,5\}$.
- Since $M_{jl}=S(\varphi_l-\varphi_j)$, one may take $\varphi_2=0$ (subtract it from all three).

**Lemma 3.9 (Proved by exhaustive hand case analysis; a machine check is advised).** There are no $\varphi_3,\varphi_4$ with $b(\varphi_3),b(\varphi_4),b(\varphi_4-\varphi_3)$ all in $\{3,5\}$. So the hypothesis of Prop 3.8 is never met.

*Proof.*
- Non-alternating nondegenerate symmetric forms over $\mathbb F_2$ are congruent to $I$. So by $GL_3(\mathbb F_2)$ we may take $B(\varphi_3)=I$. Then $\varphi_3=\sum a_jx_j$ with all $a_j$ odd, and $b=\sum_j(\pm1)$. So $b\in\{3,5\}$ forces $\varphi_3=\lvert x\rvert$ or $3\lvert x\rvert$. By $\varphi\to-\varphi$, take $\varphi_3=\lvert x\rvert$.
- Then both $B(\varphi_4)$ and $B(\varphi_4)+I$ must be nonsingular, i.e. the characteristic polynomial of $B(\varphi_4)$ is irreducible. With $\det B=d_1d_2d_3+d_1r+d_2q+d_3p$ (where $p,q,r=q_{12},q_{13},q_{23}$), the solutions up to the $S_3$ symmetry of $\lvert x\rvert$ are:
  - $d=(0,0,1)$ with $(p,q,r)\in\{(1,1,0),(1,0,1)\}$;
  - $d=(1,1,0)$, $(1,1,0)$;
  - $d=(1,0,0)$, $(1,0,1)$.
- In each class, summing over the variable shared by both quadratic monomials gives $S(\varphi_4)$ in closed form. The lifts $a_j\in\{d_j,d_j+2\}$ with $b\in\{3,5\}$ are:
  - $(2,2,1)$ and $(2,2,3)$ in the first two classes;
  - $(3,1,2)$ and $(1,3,2)$ in the third;
  - $(1,2,2)$ and $(3,2,2)$ in the fourth.
- In all eight cases, $S(\varphi_4-\lvert x\rvert)\in\{2+2i,2-2i\}$, i.e. $b=\pm1$. $\square$

So the best real-part pattern is $(-2,-2,+2)$. **But that pattern is already enough.**

**Proposition 3.10 (Proved: arithmetic in the file).** Let
- $\hat s_2=\mathbf 1$;
- $\hat s_3=i^{\lvert x\rvert}$;
- $\hat s_4=i^{\,2x_1+2x_2+x_3+2x_1x_2+2x_1x_3}$, which in the order $000,001,\dots,111$ is $(1,i,-1,-i,-1,i,-1,i)$.

Then $M_{23}=M_{24}=-2+2i$ and $M_{34}=2+2i$ (checked entrywise), with $M_{1j}=1$. For $V_4=\mathrm{span}(\delta_0,\hat s_2,\hat s_3,\hat s_4)$ in this basis,
$$\lambda_{\min}(M)\ \le\ 0.3845 .$$

*Proof.*
- Solve $Nz=\mathbf 1$ for the $3\times3$ cube block. Eliminating $z_1$ gives $7z_2+(1+2i)z_3=7z_3+(1-2i)z_2=\tfrac54+\tfrac i4=:\varrho$, so $z_2=\varrho(6-2i)/44$ and $z_3=\varrho(6+2i)/44$. Then $z_1=(20-6i)/88$. So $\sum z=50/88$ and $\lVert z\rVert^2=0.1235$.
- Test $y=(1,-z)$: $y^\ast My=1-\sum z=0.4318$ and $\lVert y\rVert^2=1.1235$. $\square$

The other admissible pattern ($\hat s_4=i^{3x_1+x_2+2x_3+2x_1x_2+2x_1x_3}$, $M_{24}=-2-2i$, $M_{34}=2+2i$) gives $\sum z=21/44$ and $\lambda_{\min}\le0.484$.

**Consequence (Conjecture: needs one rigidity check).** If $V_4$ is rigid, then Theorem 3.1 applies verbatim: the point is at $0$, the cube supports are coordinate, and the bottom vector puts about $0.89$ of its mass on the point. That gives
$$\mu^+_{\inf}(r)\ \le\ r^{-\log_4(1/0.3845)+o(1)}=r^{-0.690+o(1)} .$$
- That **kills the $\mu$ route at $k=3$** (needs $\beta<1/2$), just as $\beta^\ast\ge1.0458$ killed $\Lambda^+$.
- At $k=4$ it leaves $n^{4/1.69}=n^{2.37}$, and at $k=5$, $n^{2.96}$.
- Partial rigidity checks, done by hand:
  - $\hat s_j\pm2\delta_0$ and $\hat s_j+(i-1)\delta_0$ are not stabilizer ($[x=0]$ is cubic).
  - All twelve combinations $\hat s_j+\omega\hat s_l$ with $\omega\in\{\pm1,\pm i\}$ have 5- or 7-point supports, or non-flat moduli.
  - There is no point $\delta_{111}$ in $V_4$.
- A full check against the 1080 three-qubit states is a one-line computation. **Request to agent 01 / coordinator.** If $V_4$ is not rigid, the next step is $\mu^+(V_4)$ over its stabilizer bases, and the same search over the $\binom{512}3$ triples.

Heuristic support: the ratio $\lambda_{\min}(M)/\lambda_{\min}(G)$ is $1.89$ at $v=3$. Applied to the annealed $\Lambda^+(4..6)=0.175,0.134,0.109$, it predicts $\beta_\mu\approx0.80,0.85,0.88$. I expect the universal $\inf_V$ form of the $\mu$ route to fail at $k=3$ (Conjecture), and to survive at $k=5$ with $\beta_\mu\le\beta_{\Lambda^+}$.

---

## 4. Task 3: lower bounds

### 4.1 What a universal proof would have to beat

A proof of $\mu^+(V)\ge c\,r^{-\beta}$ for *all* stabilizer-spanned $V$ at $k=3$ with $\beta<1/2$ must:
- handle every rigid 3-dimensional $V$ at the level $\lambda_{\min}(M)\ge0.586$ (Theorem 3.5; no margin to spare, since the $(0,3,3)$ tower sits at $0.468$);
- refute the rigidity of $V_4$ (Prop 3.10);
- control rigid spans of every dimension through their integral Gram $M$, which is as fine a question as $\Lambda^+$ itself.

The tools in hand do not reach this:
- The determinant bound gives only $\lambda_{\min}(M)\ge\det M/(\mathrm{tr}M/(v-1))^{v-1}$, which is exponentially small in $v$.
- Route 11 Lemma 1.4 (bounded-size SCNC) gives $\lambda_{\min}(G)\ge2^{-s^{O(s)}}$ only for $s$-element clusters.
- The weights $w_l\le B_k(d)^22^{-d}$ help only for high-dimensional states. The towers live in dimension $O(\log r)$, where the weights are not small.

**I did not obtain a universal lower bound.** Given Prop 3.10, I believe none exists with $\beta<1/2$ (Conjecture). The obstruction then sits in the $\inf_V$ quantifier, not in the Dicke problem. Every tower lives on $O(\log r)$ qubits and captures $\le\binom{O(\log r)}k/N$ of the layer.

### 4.2 The capture-direction refinement (tower-proof)

The proof of Theorem 3.3 only uses the coordinates of *one* vector, $P_V\psi$. Keep that.

**Theorem 4.1 (Proved).** Let $V$ be the span of a $\delta$-approximant of $D^n_k$, and let $S$ be any stabilizer basis of $V$. Let $c=G^{-1}b$ with $b_l=\langle s_l,\psi\rangle$ be the coordinates of $P_V\psi$, and put $Q_S:=c^\ast Wc=\sum_lw_l\lvert c_l\rvert^2$. Then
$$(1-\delta^2)^2\,N\ \le\ M_+(S)\,Q_S\ \le\ \dim V\cdot Q_S,\qquad Q_S\le\frac1{\mu(S)} .$$
Moreover, for every $\tau>0$,
$$Q_S\ \le\ \frac{2\max_lw_l}{\tau}\ +\ \frac{2\,\mathrm{cap}\big(V^S_{<\tau}\big)}{\mu(S)},\qquad V^S_{<\tau}:=\mathrm{span}\Big\{\textstyle\sum_le_i(l)s_l:\ Ge_i=\lambda_ie_i,\ \lambda_i<\tau\Big\}.$$

*Proof.*
- $\lVert P_V\psi\rVert^2\ge1-\delta^2$, and $\lVert P_V\psi\rVert^2=\langle\psi,P_V\psi\rangle\le N^{-1/2}\sum_l\lvert c_l\rvert a_l2^{-d_l/2}\le N^{-1/2}\sqrt{M_+Q_S}$ by Cauchy–Schwarz.
- $Q_S\le\mu(S)^{-1}c^\ast Gc=\mu(S)^{-1}\lVert P_V\psi\rVert^2$.
- For the split, let $P_\ge,P_<$ be the spectral projections of $G$ at $\tau$, and $c_\gtrless=P_\gtrless c$. Then $Q_S\le2c_\ge^\ast Wc_\ge+2c_<^\ast Wc_<$.
  - $c_\ge^\ast Wc_\ge\le\max w\cdot\lVert c_\ge\rVert^2\le(\max w/\tau)\,b^\ast P_\ge G^{-1}b\le\max w/\tau$.
  - $c_<^\ast Wc_<\le\mu(S)^{-1}c_<^\ast Gc_<=\mu(S)^{-1}b^\ast P_<G^{-1}b$.
- The vectors $f_i=\sum_le_i(l)s_l$ satisfy $\langle f_i,f_j\rangle=\lambda_i\delta_{ij}$ and $\langle e_i,b\rangle=\langle f_i,\psi\rangle$. So $b^\ast P_<G^{-1}b=\sum_{\lambda_i<\tau}\lvert\langle f_i/\sqrt{\lambda_i},\psi\rangle\rvert^2=\mathrm{cap}(V^S_{<\tau})$. $\square$

**Reading.** The first term is the $\Lambda^+$-type price, with $\max w\le\rho_k$ and $\tau$ a *chosen* conditioning threshold. The second charges the ill-conditioned directions only through their capture of $\psi$.
- A tower (or any rigid gadget) placed on $q=O(\log r)$ qubits has $V^S_{<\tau}$ inside its own span, so $\mathrm{cap}(V^S_{<\tau})\le B_k(q)/N$ (05 F2).
- Through Theorem 4.1, towers cost nothing: every obstruction in §3 disappears.
- Taking $\tau=\rho_kr^{-\beta}$ gives
$$(1-\delta^2)^2N\ \le\ 2r\Big(r^{\beta}+\frac{\mathrm{cap}(V^S_{<\tau})}{\mu(S)}\Big).$$
  So $\chi_\delta\gtrsim N^{1/(1+\beta)}$ as soon as some stabilizer basis of the optimal span has $\mathrm{cap}(V^S_{<\rho r^{-\beta}})\le r^{\beta}\mu(S)$.

**Conjecture 4.2 (the right replacement for "$\mu^+\ge r^{-\beta}$").** For every stabilizer-spanned $V\subseteq\mathbb C^{2^n}$ of dimension $r\le n^{3}$, some stabilizer basis $S$ of $V$ satisfies $\mathrm{cap}_{\Lambda_k}(V^S_{<\rho_kr^{-\beta}})\le r^\beta\mu(S)$, with $\beta<k/2-1$.
- It is **implied by** a universal bound $\mu^+\ge r^{-\beta}$: then $\mathrm{cap}\le1\le r^\beta\mu$.
- It is **not refuted** by any tower, since those capture $\mathrm{polylog}/N$.
- It **implies** $\chi_\delta\gtrsim N^{1/(1+\beta)}$ by Theorem 4.1, just as the capture program with $a=1+\beta$ does.

So it is strictly weaker than the $\mu$ route: the towers of §3 separate them. The remaining enemy is a span whose ill-conditioned directions are *spread over the whole layer*, i.e. not supported on few qubits. That is exactly the residual of routes 03/10/11 (high-dimensional, phase-agreeing near-duplicate webs), now seen from the conditioning side.

### 4.3 Implied exponents

| hypothesis | $k=3$ | $k=4$ | $k=5$ | transfer $\chi(T^{\otimes m})$ |
|---|---|---|---|---|
| universal $\mu^+\ge r^{-0.468}$ (best allowed by the $(0,3,3)$ tower) | $n^{2.044}$ | $n^{2.725}$ | $n^{3.406}$ | $\tilde\Omega(m^{2.04})$ via $k=3$; $\tilde\Omega(m^{3.41})$ via $k=5$ |
| universal $\mu^+\ge r^{-0.690}$ (best allowed if $V_4$ is rigid) | $n^{1.78}$ (useless) | $n^{2.37}$ | $n^{2.96}$ | $\tilde\Omega(m^{2.96})$ via $k=5$ |
| Conjecture 4.2 with $\beta$ | $n^{3/(1+\beta)}$ | | $n^{5/(1+\beta)}$ | superquadratic iff $\beta<k/2-1$ |

The transfer is as in `cor:lambdatable` (`cor:beta2`): $\chi(T^{\otimes m})=\tilde\Omega((m/k)^{k/(1+\beta)})$.

---

## Hand-back

**Main results.**

| # | statement | label |
|---|---|---|
| 1.1 | $\mu(S)^{-1}=\lambda_{\max}(W^{1/2}G^{-1}W^{1/2})$; in integral form $\mu=1/\lambda_{\max}(A(M^{-1})_{LL}A)$, so $a_l=0$ terms enter by Schur complement | Proved |
| 1.2 | $\mathrm{cap}(V)\le M_+/(N\mu(S))$. So the $\mu$ route is the capture program ($a=1+\beta$) strengthened to all vectors of $V$ | Proved |
| 2.1 | Fattening raises $\mu$ by $2^D/\mathrm{poly}$. The BG-hardness transfer of 05 Prop 3.1 fails for $\mu$. Embedding a span entirely into the layer is possible only for hull dimension $\le k$ | Proved (transfer Refuted) |
| 3.1 | The $(0,3,3)$ tower embeds with $a_l\ge1$ for all but one basis state, so the *target-relative* $\mu^+_{\inf}(r)\le(1+o(1))r^{-0.4679}$. Target-relativity does not escape towers | Proved (the premise "free $a_l=0$ terms help" is Refuted) |
| 3.2–3.4 | Overlap $\ge1/2$ implies non-rigid; a rigid span has at most one point state, contained only in states of dimension $\ge3$; arrow eigenvalue bound | Proved |
| 3.5 | Every rigid 3-dimensional $V$ has $\lambda_{\min}(M)\ge2-\sqrt2$ (tower exponent $\le0.487$). With a point state the minimum is exactly $0.598107$ | Proved |
| 3.6 | The minimum over all rigid triples is $0.598107$ (01's conjecture; the remaining case is no point, some line) | Conjecture |
| 3.7 | Mixed tensor towers never beat the best factor; $\mu$-tower exponent $\le$ $\Lambda^+$-tower exponent. So no known tower obstructs $\mu$ at $k=5$ | Proved |
| 3.8–3.9 | Aligned 4-dimensional pattern would give $\lambda\le1/4$, but it is arithmetically impossible (Brown-invariant case analysis) | Proved (hand case analysis) |
| 3.10 | $V_4=\mathrm{span}(\delta_0,\mathbf 1,i^{\lvert x\rvert},i^{2x_1+2x_2+x_3+2x_1x_2+2x_1x_3})$ on 3 qubits has $\lambda_{\min}(M)\le0.3845$ | Proved |
| 3.10' | $V_4$ is rigid, hence $\beta_\mu\ge0.690$ and the universal $\mu$ route fails at $k=3$ | Conjecture (partial hand checks passed; one computation) |
| 4.1 | $(1-\delta^2)^2N\le M_+Q_S$, and $Q_S\le2\rho_k/\tau+2\,\mathrm{cap}(V^S_{<\tau})/\mu(S)$: only the $\psi$-capture of ill-conditioned directions is charged | Proved |
| 4.2 | Some basis has $\mathrm{cap}(V^S_{<\rho r^{-\beta}})\le r^\beta\mu(S)$ with $\beta<k/2-1$ (tower-proof replacement) | Conjecture |
| — | Universal $\mu^+\ge c\,r^{-\beta}$ with $\beta<1/2$ | not obtained; probably false (3.10') |

**Answers to the three tasks.**
1. Fattening does not transfer (Proved). But no transfer is needed for towers: they obstruct the target-relative $\mu$ exactly as much as the proxy $\mu_k$ (Theorem 3.1).
2. The rigid 3-dimensional towers are capped at $0.487$, and exactly $0.468$ with a point (Proved). 01's conjecture holds at $v=3$ up to one case. Mixed towers cannot exceed the best factor. **At $v=4$ the explicit $V_4$ reaches $\lambda_{\min}(M)\le0.3845$**, so exponent $0.69$ if it is rigid. So towers on more qubits very probably *do* push $\beta_\mu$ above $1/2$.
3. No universal proof. The universal statement is likely false at $k=3$. At $k=5$ it is open with no known obstruction above $0.69$ (or $1.26$ from the annealed $\Lambda^+$ data): threshold $3/2$, giving $n^{2.96}$ to $n^{3.41}$ if the obstruction is sharp. Theorem 4.1 gives the tower-proof version.

**Best exponent.**
- Unconditional: nothing new.
- Conditional:
  - $k=5$ via universal $\mu$ with $\beta=0.69$: $n^{2.96}$, i.e. $\chi(T^{\otimes m})=\tilde\Omega(m^{2.96})$;
  - $k=3$ via Conjecture 4.2: $n^{3/(1+\beta)}$.

**Next steps.**
1. **(Computation, cheap; agent 01 or coordinator.)**
   - Check the rigidity of $V_4$ against the 1080 three-qubit stabilizer states.
   - If $V_4$ is not rigid, compute $\mu^+(V_4)$ over its stabilizer bases.
   - Compute $\min\lambda_{\min}(M_V)$ over rigid $V$ with $\dim V=4,5,6$ on $3$–$4$ qubits (start with $\delta_0$ plus $\binom{512}{3}$ cube triples).
   - Machine-check Lemma 3.9 (at most two of the three pairwise Brown invariants in $\{3,5\}$).
2. **(Theory.)** At $k=5$, attack $\mu^+\ge r^{-\beta}$ with $\beta<3/2$ directly. $\mu\ge\lambda_{\min}(M)/\max a^2$ reduces it to a $\Lambda^+$-type problem for the integral Gram $M$, which is strictly easier than $\Lambda^+$ (factor $2^{d}$ on each state). At $k=3$, switch to Conjecture 4.2: show that ill-conditioned directions of a straightened basis are localised, with capture $\mathrm{polylog}/N$, unless the span contains high-dimensional near-duplicate webs. Those webs are the route 10/11 residual.

**What I need from other routes.**
- From 01: item 1.
- From 10/11: whether their web residual can be phrased as "an ill-conditioned eigen-direction with capture $\gg r^\beta\mu$". That would make Conjecture 4.2 the common target of the conditioning and capture lines.

