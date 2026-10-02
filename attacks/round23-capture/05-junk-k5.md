# Agent 05: junk-priced coverage and layer-relative straightening at $k=5$

**Status:** DONE (2026-09-27). Proved: information-set coverage (dimension $\le n^{3/5-\epsilon}$ gives $\Omega(n^{2+5\epsilon})$ at $k=5$), amplitude- and angle-priced coverage, fattening/stretched-exponential calibration of $\Lambda^+$, layer-weighted straightening $\mu$ (tower exponent $0.2177$ for $V_\ast$), and plane-chain straightening. No unconditional superquadratic bound. The open core is target-relative high-dimensional capture plus the low/high angle (band).

Notation as in `00-brief.md`. $N=\binom nk$, $\psi=D^n_k=N^{-1/2}\mathbf 1_{\Lambda_k}$. An approximant is $\phi=\sum_{l\le M}c_ls_l$ with $\lVert\psi-\phi\rVert\le\delta$, $s_l$ unit stabilizer states, $A_l=\mathrm{supp}\,s_l$, $d_l=\dim A_l$, $a_l=\lvert A_l\cap\Lambda_k\rvert$. Throughout, $\lvert s_l(x)\rvert=2^{-d_l/2}$ on $A_l$.

**One-paragraph summary.**
1. (Proved) An information-set bound $a_l\le B_k(d_l):=\sum_{j\le k}\binom{d_l}j$ upgrades dimension-coverage from "terms of dimension $O(1)$" to "terms of dimension $\le n^{1-2/k-\epsilon}$". At $k=5$, every $\delta$-approximant whose terms all have dimension $\le n^{3/5-\epsilon}$ has $M=\Omega(n^{2+5\epsilon})$, at constant $\delta$. At $k=3$ the threshold is $n^{1/3-\epsilon}$. This kills every tensor-tower and every $O(\log n)$-dimensional adversary outright.
2. (Proved) Two junk-pricing theorems. (a) Amplitude form: high terms whose summed pointwise amplitude is $<\eta/\sqrt{N+\lvert U_L\rvert}$ can be deleted. (b) Angle form: for any split of the span into a low part $V_L$ (states of dimension $\le T$) and a high part $V_H$,
$$\frac{M\,\pi_k(T)}N+\mathrm{cap}(V_H)\ \ge\ \Big(\frac{1-\delta}{1+\delta}\Big)^2\,(1-\cos\theta(V_L,V_H)).$$
So the whole $k=5$ problem reduces to two things. One is the capture of the layer by *high-dimensional* spans. The other is the angle between the low and high spans, which is exactly the junk-cancellation price (route 47's (W$_6$) / band problem, rederived).
3. (Proved) On the straightening side:
   - $\Lambda^+$ restricted to high-dimensional spans equals $\Lambda^+$ (fattening by $\ket{+}^{\otimes D}$), so it is BG-hard.
   - $\Lambda^+$ restricted to low-dimensional spans is unnecessary (item 1).
   - A layer-weighted conditioning $\mu$ strictly improves the paper's Theorem straighten. For $\mu$, the $V_\ast$ tower exponent drops from $0.629$ to $0.2177$. Fattening does not transfer hardness to $\mu$. The plane chain's span is a coordinate subspace.
   - A stretched-exponential bound $\Lambda^+(r)\ge e^{-r^c}$ with $c<1/2$ already beats the record directly, through the extent.
4. No unconditional superquadratic bound for a class containing high-dimensional terms with exponentially large coefficients. The open core is (i) **CCP on the layer for high-dimensional spans** and (ii) **the low/high angle in the dimension band**. It is the same wall as round 21 routes 42/47.

---

## Part 1. Information-set rigidity and coverage up to dimension $n^{1-2/k}$

**Lemma 1.1 (information-set bound; Proved).** For every affine $A\subseteq\mathbb F_2^n$ of dimension $d$ and every $k$,
$$\lvert A\cap\Lambda_k\rvert\ \le\ B_k(d):=\sum_{j=0}^{k}\binom dj .$$
Together with (eq:rigid) of the paper, $\lvert A\cap\Lambda_k\rvert\le\pi_k(d):=\min\{\sqrt{\rho_k}\,2^{d/2},\ B_k(d),\ N\}$.

*Proof.* Write $A=a+V$ with $\dim V=d$. Row-reducing a basis of $V$ gives a set $I$ of $d$ coordinates such that the projection $x\mapsto x|_I$ is a bijection $V\to\mathbb F_2^I$, hence also a bijection $A\to\mathbb F_2^I$ (a translate of a bijection). For $x\in A\cap\Lambda_k$ we have $\lvert x|_I\rvert\le\lvert x\rvert=k$. So $x\mapsto x|_I$ injects $A\cap\Lambda_k$ into the Hamming ball of radius $k$ in $\mathbb F_2^I$, which has $B_k(d)$ points. $\square$

The bound is tight up to the lower-order terms: the coordinate subcube $\mathbb F_2^I\times\{0\}$ meets $\Lambda_k$ in $\binom dk$ points. At $k=1$ it is the familiar "a $d$-flat contains at most $d+1$ unit vectors". Its content is that the rigidity bound $\sqrt{\rho_k}2^{d/2}$ is *exponentially* lossy once $d\gtrsim2k\log_2d$. At $k=5$ the two bounds cross near $d\approx18$ (taking $\rho_5\approx584$, the parity-subcube value of agent 02's §0; $B_5(18)=12616$ against $24.2\cdot2^9\approx12390$).

*Relation to agent 02.* `02-zoo.md` Lemma 2.1 (thin flats) proves the weaker $\lvert A\cap\Lambda_k\rvert\le\binom{k(d+1)}k$ by a support-union argument, and its Lemma 2.4 (junk dump) is the pointwise form of my Theorem 2.1. Lemma 1.1 here is sharper by a factor of about $k^k$, and it is tight to leading order. The consequences are the same.

**Theorem 1.2 (dimension-coverage, polynomial form; Proved).** For every $\delta$-approximant of $D^n_k$,
$$\sum_{l\le M}\pi_k(d_l)\ \ge\ (1-\delta^2)\binom nk ,\qquad\text{so}\qquad M\ \ge\ \frac{(1-\delta^2)\binom nk}{B_k(\bar d)},\quad\bar d=\max_ld_l .$$

*Proof.* Lemma coverage of the paper (`lem:coverage`) with $\lvert A_l\cap\Lambda_k\rvert\le\pi_k(d_l)$ from Lemma 1.1. $\square$

**Corollary 1.3 (Proved).** Fix $k\ge3$ and $\epsilon>0$. Every $\delta$-approximant of $D^n_k$ all of whose terms have affine dimension $\le n^{1-2/k-\epsilon}$ has
$$M\ \ge\ c_k(1-\delta^2)\,n^{2+k\epsilon}.$$
- At $k=5$ the threshold is $n^{3/5-\epsilon}$, giving $\Omega(n^{2+5\epsilon})$.
- At $k=3$ it is $n^{1/3-\epsilon}$, giving $\Omega(n^{2+3\epsilon})$.
- More generally, dimension $\le D$ gives $M\ge(1-\delta^2)\binom nk/B_k(D)\approx(1-\delta^2)k!\,(n/D)^k/(1+o(1))$.

*Proof.* $B_k(D)\le(1+O(k^2/D))\binom Dk\le D^k/k!\cdot(1+o(1))$ for $D\to\infty$, then Theorem 1.2. $\square$

**Remarks.**
- Corollary 1.3 is at *constant* $\delta$, and its class is far larger than `cor:boundeddim` ($O(1)$) and than what `thm:dimcoverage` gives ($\le(2k-4-\epsilon)\log_2n$ for superquadratic). It asks nothing about overlaps, conditioning or cancellation.
- **Adversary check.** Every adversary in the round-21 zoo, and every tensor tower, has all its terms of dimension $O(\log r)=O(\log n)$:
  - path basis: $\le1$;
  - plane chain: $\le2$;
  - rigid towers $V^{\otimes m}$: $\le m\cdot\max\dim=O(\log r)$;
  - Kerdock-dual clusters on a $d$-flat with $d=O(\log n)$ and poly-many pieces;
  - nested chains of length $O(\log n)$.

  An approximant built only from such pieces has $M\ge n^5/\mathrm{polylog}(n)$ at $k=5$. In particular **the straightening obstruction $\beta^\ast\ge1.0458$ (tensor towers) caps the $\Lambda^+$ *method* but is not a candidate counterexample to the Dicke bound at any $k\ge3$**: towers of size $r\le n^{k}$ live in dimension $O(\log n)\ll n^{1-2/k}$, where coverage alone wins. A proof that combines coverage (low part) with conditioning (high part) therefore never meets the tower; see Part 2.
- **What survives.** The paper's `cor:subquadratic` now sharpens to the following. A $\delta$-approximant of $D^n_5$ of rank $\le n^{2+\epsilon}$ must contain terms of affine dimension $\ge c\,n^{(3-\epsilon)/5}$. Each such term puts a fraction $\le B_5(d)2^{-d}=2^{-\Omega(n^{0.6-\epsilon})}$ of its mass on the layer. So it is pure junk to within a stretched-exponentially small error. It can matter in only two ways (Prop 2.3):
- directly, with a coefficient of size $2^{\Omega(n^{0.6-\epsilon})}$ whose junk is cancelled;
- indirectly, by cancelling the junk of a low-dimensional part of large norm.

---

## Part 2. Pricing the junk of high-dimensional terms

Fix a threshold $T$ and split the terms into $L=\{l:d_l\le T\}$ and $H=\{l:d_l>T\}$. Write $\phi=\phi_L+\phi_H$, $U_L=\bigcup_{l\in L}A_l$ and $\mathrm{Cov}_L=\lvert\Lambda_k\cap U_L\rvert\le\sum_{l\in L}\pi_k(d_l)\le\lvert L\rvert\,\pi_k(T)$. Two elementary facts are used repeatedly.

- (F1) $\mathrm{Re}\langle\psi,\phi\rangle\ge1-\delta$, since $\lvert\langle\psi,\psi-\phi\rangle\rvert\le\delta$. Also $\lVert\phi\rVert\le1+\delta$.
- (F2) For any $x$ supported in $U_L$: $\lvert\langle\psi,x\rangle\rvert\le\lVert x\rVert\sqrt{\mathrm{Cov}_L/N}$ (Cauchy–Schwarz on $\Lambda_k\cap U_L$). So $\mathrm{cap}(\mathrm{span}\{s_l\}_{l\in L})\le\mathrm{Cov}_L/N$. This is the coverage lemma in capture form, and it needs no conditioning.

**Theorem 2.1 (amplitude-priced coverage; Proved).** Let $\alpha_H=\sum_{l\in H}\lvert c_l\rvert2^{-d_l/2}$, which bounds the pointwise modulus of $\phi_H$. Put $\delta'=\delta+\alpha_H\sqrt{N+\lvert U_L\rvert}$. If $\delta'<1$, then $\phi_L$ alone is a $\delta'$-approximant, and
$$\sum_{l\in L}\pi_k(d_l)\ \ge\ (1-\delta'^2)N .$$

*Proof.* Let $\Omega=U_L\cup\Lambda_k$. The vector $\psi-\phi_L$ vanishes off $\Omega$, and on $\Omega$ it equals $(\psi-\phi)+\phi_H$. So
$$\lVert\psi-\phi_L\rVert\le\lVert\psi-\phi\rVert+\lVert\mathbf 1_\Omega\phi_H\rVert\le\delta+\alpha_H\sqrt{\lvert\Omega\rvert}.$$
Then apply Theorem 1.2 to $\phi_L$. $\square$

*Gap corollary (Proved).* Suppose there is a dimension gap: no term has dimension in $(T,b]$, and $K_1:=\sum_{l\in H}\lvert c_l\rvert$. Then $\alpha_H\le K_1 2^{-b/2}$, and $\lvert U_L\rvert\le M2^T$. So high terms are harmless once
$$b\ \ge\ \log_2(N+M2^T)+2\log_2(K_1/\eta).$$
With polynomial $K_1$, a gap of width $O(\log n)$ above $T$ suffices.

**Proposition 2.3 (junk dichotomy; Proved).** For every $T$, at least one of the following holds:
- (A) $\lVert\phi_L\rVert\ \ge\ \tfrac{1-\delta}2\sqrt{N/\mathrm{Cov}_L}\ \ge\ \tfrac{1-\delta}2\sqrt{N/(M\pi_k(T))}$;
- (B) $\sum_{l\in H}\lvert c_l\rvert\,a_l2^{-d_l/2}\ \ge\ \tfrac{1-\delta}2\sqrt N$, hence $\sum_{l\in H}\lvert c_l\rvert\ \ge\ \frac{(1-\delta)\sqrt N}{2\max_{d>T}\pi_k(d)2^{-d/2}}$.

*Proof.* By (F1), $1-\delta\le\lvert\langle\psi,\phi_L\rangle\rvert+\lvert\langle\psi,\phi_H\rangle\rvert$. By (F2), the first term is $\le\lVert\phi_L\rVert\sqrt{\mathrm{Cov}_L/N}$. The second is $\le N^{-1/2}\sum_{l\in H}\lvert c_l\rvert a_l2^{-d_l/2}$, since $\lvert\langle\psi,s_l\rangle\rvert\le N^{-1/2}a_l2^{-d_l/2}$. One of the two is $\ge(1-\delta)/2$. $\square$

*Reading at $k=5$, $M\le n^{2+\epsilon}$, $T=n^s$ ($s<3/5$).*
- In case (B), the high part has $\ell_1$ coefficient mass $\ge2^{n^s/2}n^{-O(1)}$. These are exponentially large coefficients, necessarily with exponentially large cancelling junk: $\lVert\phi_H\rVert$ may be small, but then $G_H$ is exponentially ill-conditioned *in this basis*.
- In case (A), $\lVert\phi_L\rVert\ge c\,n^{(3-\epsilon-5s)/2}$. Since $\lVert\phi\rVert\le1+\delta$, also $\lVert\phi_H\rVert\ge\lVert\phi_L\rVert-1-\delta$. So the high part cancels the junk of a low part whose norm is polynomially large. This is the "leakage" mode of route 47 §4.4.

So an adversary must use exponentially large coefficients or polynomially large low/high cancellation. Nothing else is left.

**Theorem 2.2 (angle-priced coverage; Proved).** Let $V_L=\mathrm{span}\{s_l\}_{l\in L}$, and let $V_H$ be any subspace with $V_L\cap V_H=0$ and $\phi\in V_L\oplus V_H$ (e.g. $V_H=\mathrm{span}\{s_l\}_{l\in H}$ for a linearly independent decomposition). Let $\cos\theta=\sup\{\lvert\langle x,y\rangle\rvert:x\in V_L,y\in V_H\ \text{unit}\}<1$. Then
$$\frac{\mathrm{Cov}_L}N+\mathrm{cap}(V_H)\ \ge\ \Big(\frac{1-\delta}{1+\delta}\Big)^2(1-\cos\theta),\qquad\text{so}\qquad M\,\pi_k(T)\ \ge\ N\Big[\Big(\frac{1-\delta}{1+\delta}\Big)^2(1-\cos\theta)-\mathrm{cap}(V_H)\Big].$$

*Proof.* Write $\phi=x+y$ with $x\in V_L$ and $y\in V_H$.
- $\lVert x+y\rVert^2\ge\lVert x\rVert^2+\lVert y\rVert^2-2\cos\theta\lVert x\rVert\lVert y\rVert\ge(1-\cos\theta)(\lVert x\rVert^2+\lVert y\rVert^2)$.
- By (F1), (F2) and Cauchy–Schwarz in $\mathbb R^2$:
$$1-\delta\le\lVert x\rVert\sqrt{\mathrm{Cov}_L/N}+\lVert y\rVert\sqrt{\mathrm{cap}(V_H)}\le\sqrt{\mathrm{Cov}_L/N+\mathrm{cap}(V_H)}\,\sqrt{\lVert x\rVert^2+\lVert y\rVert^2}.$$
- Also $\lVert x\rVert^2+\lVert y\rVert^2\le(1+\delta)^2/(1-\cos\theta)$.

Combine the three. $\square$

**Comment.** The orthogonal version, $\mathrm{cap}(V)=\lVert P_{V_L}\psi\rVert^2+\lVert P_{V\ominus V_L}\psi\rVert^2$, is an identity and therefore tautological: $V\ominus V_L$ is not stabilizer-spanned, so nothing bounds its capture. Theorem 2.2 is the non-tautological form. It pays the angle and keeps $V_H$ stabilizer-spanned by high-dimensional states, where the per-state layer fidelity is $\le\pi_k(d)^22^{-d}/N$, which is tiny.

**Corollary 2.4 ($k=5$ reduction; Proved as an implication).** Suppose a $\delta$-approximant of $D^n_5$ admits a split at $T=n^s$, $s<3/5$, with
$$1-\cos\theta\ \ge\ n^{5s-3+2\epsilon}\qquad\text{and}\qquad\mathrm{cap}(V_H)\le\tfrac12\Big(\frac{1-\delta}{1+\delta}\Big)^2(1-\cos\theta).$$
Then $M\ge c\,((1-\delta)/(1+\delta))^2\,n^{2+2\epsilon}$. With $s=o(1)$ (e.g. $T=C\log n$), the angle may be as small as $n^{-3+2\epsilon}$. With $1-\cos\theta=\Omega(1)$, the conclusion is $M\ge n^5/\mathrm{polylog}$ at $T=C\log n$.

*Proof.* Theorem 2.2 with $\pi_5(T)\le B_5(T)\le2T^5/120$. $\square$

### 2.5 When is $\mathrm{cap}(V_H)$ provably small?

**Proposition 2.5 (Proved).**
- (i) *Fattened families.* Suppose that, after permuting qubits, $V_H\subseteq\mathbb C^{2^{n-D}}\otimes\ket\sigma$ with $\sigma$ any state on $D\ge2k$ qubits of flat modulus $2^{-D/2}$ on all of $\mathbb F_2^D$ (e.g. $\ket+^{\otimes D}$ with any phases). Then $\mathrm{cap}(V_H)\le\binom Dk2^{-D}$, whatever $V_H$ is otherwise, and in particular however ill-conditioned it is.
- (ii) *Weighted conditioning.* For any stabilizer basis $(s_h)_{h\in H'}$ of $V_H$ (any dimensions; straightening inside $V_H$ is allowed),
$$\mathrm{cap}(V_H)\ \le\ \frac{\lvert H'\rvert\,\max_{h}a_h^22^{-d_h}}{N\,\lambda_{\min}(G_{H'})}.$$
If every $d_h>T$, then $\max_ha_h^22^{-d_h}\le\omega_k(T):=\max_{d>T}\pi_k(d)^22^{-d}$, which is $T^{2k}2^{-T}/(k!)^2\cdot(1+o(1))$ for $T\ge T_0(k)$.

*Proof.*
- (i) Write $w=v\otimes\sigma$ with $v$ a unit vector. Then $\langle\psi,w\rangle=N^{-1/2}\sum_yv(y)\sum_{z:\lvert z\rvert=k-\lvert y\rvert}\sigma(z)$, and the inner sum has modulus $\le b(y):=\binom D{k-\lvert y\rvert}2^{-D/2}$. By Cauchy–Schwarz, $\lvert\langle\psi,w\rangle\rvert^2\le N^{-1}\sum_yb(y)^2\le N^{-1}\max_yb(y)\cdot\sum_yb(y)$. Here $\sum_y\binom D{k-\lvert y\rvert}=N$ (Vandermonde), so $\sum_yb(y)=N2^{-D/2}$. Hence $\lvert\langle\psi,w\rangle\rvert^2\le2^{-D}\max_j\binom D{k-j}=\binom Dk2^{-D}$ for $D\ge2k$.
- (ii) $\lvert\langle\psi,\sum c_hs_h\rangle\rvert\le N^{-1/2}\sum\lvert c_h\rvert a_h2^{-d_h/2}\le N^{-1/2}\sqrt{\lvert H'\rvert\max a_h^22^{-d_h}}\,\lVert c\rVert$, and $\lVert c\rVert^2\le\lVert y\rVert^2/\lambda_{\min}$. $\square$

So Corollary 2.4's capture hypothesis holds in both of these cases:
- the high part is a fattening (any conditioning);
- the high part has, in *some* stabilizer basis of dimension $>T=n^s$, the conditioning
$$\lambda_{\min}(G_{H'})\ \ge\ 2^{-n^s(1-o(1))}\cdot\mathrm{poly}(n)/(1-\cos\theta).$$

That is, **exponentially bad conditioning of the high part is allowed**, down to $2^{-n^{s}}$. This is the quantitative answer to "what must high-dimensional terms do": in every admissible split, either the high span is ill-conditioned beyond $2^{-n^s}$ in every stabilizer basis of it and is not a fattening, or the low/high angle is below $n^{5s-3+2\epsilon}$.

### 2.6 Adversary checks for the angle hypothesis

- **Nested chain** (round 21 route 23: $\delta_0,\hat s_j=(-1)^{x_j}\mathbf 1_{A_j}$, $A_1\subset\dots\subset A_t$). *In the presented basis* the split at $T<t$ has $1-\cos\theta\le2^{-(t-T)}$. The reason is that $x=\delta_0-\sum_{j\le T}2^{-j}\hat s_j\in V_L$ has norm $\approx2^{-T/2}$ and lies within $2^{-t/2}$ of $V_H$. **But** the span contains $\mathbf 1_{A_t}=2^t(\delta_0-\sum_j2^{-j}\hat s_j)$. The $\hat s_j$ are pairwise orthogonal ($\sum_{A_i}(-1)^{x_i}=0$ for $i<j$) and orthogonal to $\mathbf 1_{A_t}$, so $\{\mathbf 1_{A_t},\hat s_1,\dots,\hat s_t\}$ is an orthogonal stabilizer basis of $V$. Splitting it gives $\theta=\pi/2$ (Proved). *The angle must be taken after choosing the split basis, just as $\Lambda^+$ is.*
- **Plane chain** (route 40): all dimensions $\le2$, so it lies in $V_L$ entirely and is irrelevant. It is also straightenable; see Prop 3.6.
- **Path basis:** dimensions $\le1$, irrelevant.
- **Tensor towers:** $V_L$ for $T\ge C\log n$. Irrelevant.
- **Kerdock-dual clusters on a common $d$-flat, $d>T$:** $G\approx I$ (pairwise overlaps $\le2^{-d/2}$-scale Gauss sums), so the conditioning of Prop 2.5(ii) holds. $\mathrm{cap}(V_H)\le\lvert H\rvert\omega_k(T)/(N/2)$ is negligible. The angle with an unrelated low part is generic.
- **Fattened plane chain** (route 47 §4.4, the leakage adversary): planes replaced by $d$-flats through three chain points, with the private points cancelled by low point terms. *This is exactly the small-angle mode.* It costs $\ge N(2^d-3)$ point terms, so it is harmless at $d\ge\log_2M+O(1)$, but it is not excluded in the band.

### 2.7 The band obstruction (why Part 2 does not close unconditionally)

Everything reduces to the angle between $\mathrm{span}\{d\le T\}$ and $\mathrm{span}\{d>T\}$, for the best choice of stabilizer basis and threshold. A leaking high state $s_h$ can have at most the fraction $\lvert U_L\cap A_h\rvert2^{-d_h}\le\sum_{l\in L}2^{d_l-d_h}$ of its mass on the low supports. So leakage is impossible across a dimension gap of width $\log_2M+O(\log n)$ (Theorem 2.1, gap corollary). But:
- a $\delta$-approximant of rank $M\approx n^{2+\epsilon}$ has far more terms than there are $O(\log n)$-windows below $n^{3/5}$, so no pigeonhole gap need exist;
- the bilinear leakage sum $\sum_{d_l\le T<d_h}m_{d_l}m_{d_h}2^{d_l-d_h}$ is $\Theta(M^2/n^{0.6})$ for an evenly spread dimension profile.

This is route 47's open band $d\in(h,h+\log_2m]$, rederived at $k=5$ with polynomial rather than logarithmic scales. **I could not close it.** It is a *concentration* statement: a span of $\le M$ states of dimension $>T$ must not contain a vector with a $(1-o(1))$ fraction of its mass on a union of $\le M$ flats of dimension $\le T$. That is the CCP of round 21 (capture of a small set by high-dimensional pieces), applied to *all* sets rather than to the layer. It must be read modulo re-choosing the stabilizer basis of $V$ (the nested chain of 2.6 violates it in its presented basis, but not after straightening).

---

## Part 3. Layer-relative straightening

### 3.1 Which restrictions of $\Lambda^+$ are meaningful

**Proposition 3.1 (fattening; Proved, using FCYBC as the paper does).** For every $D$, let $\Lambda^+_{\ge D}(r)$ be the infimum in `def:lambdaplus` restricted to subspaces spanned by stabilizer states of support dimension $\ge D$. Then $\Lambda^+_{\ge D}(r)=\Lambda^+(r)$.

*Proof.* $\ge$ is trivial. For $\le$, take any $V$ and put $V'=V\otimes\ket+^{\otimes D}$. It is spanned by the states $s\otimes\ket+^{\otimes D}$, of dimension $\ge D$. A stabilizer state lying in $V'$ is a product $u\otimes\ket+^{\otimes D}$ with $u\in V$, and $u$ is itself a stabilizer state (contract with $\bra+^{\otimes D}$; FCYBC, as in the proof of `prop:layerexclusion`). So the stabilizer bases of $V'$ are exactly $\{s\otimes\ket+^{\otimes D}\}$ for stabilizer bases $\{s\}$ of $V$, with the same Gram matrices. $\square$

**Consequences.**
- *High-dimensional restriction.* A polynomial bound on $\Lambda^+$ restricted to high-dimensional spans is as BG-hard as the unrestricted one (paper, end of `sec:straighten`).
- *Low-dimensional or high-overlap restriction.* $\Lambda^+$ restricted to spans of states with substantial layer overlap, $a_l^22^{-d_l}\ge\tau$, is *unnecessary*. Such states have $\pi_k(d_l)^22^{-d_l}\ge\tau$, hence $d_l\le2\log_2(1/\tau)+O(k\log\log(1/\tau))$. Corollary 1.3 then covers them with no conditioning at all.
- So the brief's suggested restrictions ("spans of states with substantial layer overlap") are moot. **The only spans where a straightening statement is needed are the junk spans, and there the restriction buys nothing** unless it is target-relative in a way that fattening cannot fool. Prop 2.5(i) shows capture is such a quantity, and conditioning is not.

**Proposition 3.2 (stretched-exponential calibration; Proved).** If $\Lambda^+(r)\ge\exp(-r^c)$ for all large $r$, then $\chi(\ket T^{\otimes m})\ge(0.158\,m)^{1/c}(1-o(1))$. So any $c<1/2$ beats the $\tilde\Omega(m^2)$ record **directly**, with no Dicke state.

*Proof.* `rem:xiroute` gives $\Xi(r)\le r/\Lambda^+(r)\le re^{r^c}$. Also $\xi(\ket T^{\otimes m})=2^{0.2285m}$, so $r=\chi$ satisfies $0.2285m\ln2\le\ln r+r^c$, i.e. $r^c\ge0.1584m-O(\log m)$. $\square$

*Why this matters for Part 2.* Suppose the conditioning half of Corollary 2.4, via Prop 2.5(ii), is demanded for *all* high spans of size $r\le n^{2+\epsilon}$ at threshold $2^{-n^s}$, $s<3/5$. By Prop 3.1 that is $\Lambda^+(r)\ge2^{-r^{s/(2+\epsilon)}}$, with $c<0.3$, and Prop 3.2 then gives $\chi(T^{\otimes m})\ge m^{3.3}$ on its own. **So conditioning on the high part is, universally, no easier than the goal.** The Dicke-specific leverage is exactly:
- coverage on the low part (Proved);
- target-relative capture on the high part (open; Prop 2.5(i) proves it for fattenings, which are precisely the families that make conditioning hopeless);
- the angle (open).

It is also a new reading of the $\Lambda^+$ scale, and worth recording. The paper places polynomial $\Lambda^+$ at "BG-hard". The whole range $\exp(-r^{c})$, $0<c<1/2$, lies strictly between the known obstruction ($r^{-1.0458}$) and anything needed. Every point of that range already beats the record. Even $\Lambda^+(r)\ge\exp(-r^{1/2-\epsilon})$ would do.

### 3.2 A layer-weighted straightened master inequality

For a linearly independent family $S=(s_l)$ define
$$\mu(S)\ :=\ \inf_{c\ne0}\ \frac{\lVert\sum_lc_ls_l\rVert^2}{\sum_la_l^22^{-d_l}\lvert c_l\rvert^2}\qquad(a_l=\lvert A_l\cap\Lambda_k\rvert),$$
and let $\mu^+(V)=\max_S\mu(S)$ over stabilizer bases of $V$.

**Theorem 3.3 (Proved).** For every $\delta$-approximant with span $V$,
$$\chi_\delta(D^n_k)\ \ge\ M_+\ \ge\ \Big(\frac{1-\delta}{1+\delta}\Big)^2\binom nk\,\mu^+(V),$$
where $M_+$ is the number of basis states meeting $\Lambda_k$. Moreover $\mu(S)\ge\lambda_{\min}(G_S)/\max_la_l^22^{-d_l}\ge\lambda_{\min}(G_S)/\rho(\Lambda_k)$. So this is never worse than `thm:straighten`, which is the case $\mu\to\lambda_{\min}/\rho$, since $1/F=N/\rho(\Lambda_k)$.

*Proof.* Take a stabilizer basis $S'$ of $V$ and write $\phi=\sum c_ls'_l$. By (F1),
$$1-\delta\le N^{-1/2}\sum_l\lvert c_l\rvert a_l2^{-d_l/2}\le N^{-1/2}\sqrt{M_+}\Big(\sum_la_l^22^{-d_l}\lvert c_l\rvert^2\Big)^{1/2}\le N^{-1/2}\sqrt{M_+}\,\frac{1+\delta}{\sqrt{\mu(S')}} .$$
Maximise over $S'$. $\square$

*Universal (target-free) form.* Let $G_S=D_SM_SD_S$ with $D_S=\mathrm{diag}(2^{-d_l/2})$. Here $M_S$ is the integral Gram matrix of `thm:detbound`: Hermitian positive definite over $\mathbb Z[i]$, with diagonal $2^{d_l}$. Since $a_l\le\pi_k(d_l)$,
$$\mu(S)\ \ge\ \mu_k(S):=\lambda_{\min}\big(\Pi^{-1}M_S\Pi^{-1}\big),\qquad\Pi=\mathrm{diag}(\pi_k(d_l)).$$
For low dimensions ($\pi_k(d)^2=\rho_k2^d$) this is $\lambda_{\min}(G)/\rho_k$. For high dimensions the weight is only $\mathrm{poly}(d)$, so high-dimensional basis vectors count at "integral" scale $2^{d}$ rather than at scale $1$.

### 3.3 The tower obstruction for $\mu$

**Proposition 3.4 (Proved).** Let $V$ be rigid of dimension $v$, with unique stabilizer basis $S$ and integral Gram matrix $M_V$. Then $V^{\otimes m}$ is rigid (FCYBC, as in `prop:layerexclusion`) and
$$\frac{\lambda_{\min}(M_V)^m}{\max_{S^{\otimes m}}\pi_k(d)^2}\ \le\ \mu_k^+(V^{\otimes m})\ \le\ \lambda_{\min}(M_V)^m .$$
So the tower exponent for $\mu_k$ is $\beta_\mu(V)=\log_v(1/\lambda_{\min}(M_V))$. It replaces the paper's $\log_v(1/\lambda_{\min}(G_V))$, and $\lambda_{\min}(M_V)\ge\lambda_{\min}(G_V)$ always.

*Proof.*
- The integral Gram of the product basis is $M_V^{\otimes m}$, since $D$ and $G$ tensorise.
- Upper bound: test $y=\Pi z$ with $z=u^{\otimes m}$, $u$ a bottom eigenvector of $M_V$. The Rayleigh quotient is $z^\ast M_V^{\otimes m}z/\lVert\Pi z\rVert^2\le\lambda_{\min}(M_V)^m$, because $\pi_k\ge1$.
- Lower bound: $\Pi^{-1}M\Pi^{-1}\succeq\lambda_{\min}(M)\Pi^{-2}$.
- $\lambda_{\min}(M)\ge\lambda_{\min}(G)$: $x^\ast Mx=(D^{-1}x)^\ast G(D^{-1}x)\ge\lambda_{\min}(G)\lVert D^{-1}x\rVert^2$ and $D^{-1}\succeq I$. $\square$

The polynomial loss $\max\pi_k^2\le B_k(m\max d)^2=\mathrm{poly}(\log r)$ does not affect the exponent.

**Example ($V_\ast=\mathrm{span}(\ket{000},\ket{{+}{+}{+}})$; Proved).** The dimensions are $0$ and $3$, and $G=\begin{pmatrix}1&2^{-3/2}\\2^{-3/2}&1\end{pmatrix}$, so
$$M_{V_\ast}=\begin{pmatrix}1&1\\1&8\end{pmatrix},\qquad\lambda_{\min}=\tfrac{9-\sqrt{53}}2=0.85995,\qquad\beta_\mu(V_\ast)=\log_2\tfrac1{0.85995}=0.2177,$$
against $\beta_0=0.6293$ for $\Lambda^+$. The high-dimensional factor $\ket{{+}{+}{+}}$ is up-weighted by $8$ and no longer drives the decay.

**The 1.0458 tower.** The paper's rigid 3-dimensional subspace with $\lambda_{\min}(G)=0.31699$ gives $\beta_\mu=\log_3(1/\lambda_{\min}(M))\le1.0458$. The exact value depends on the dimensions of its three states, which the paper does not list. Remark `rem:lambdameasured` says the small-$r$ extremisers have constant overlap scale $2^{-3/2}$.
- *If* the three states have a common dimension $d\ge2$, then $M=2^dG$, $\lambda_{\min}(M)=0.317\cdot2^d\ge1.27>1$, and **the tower produces no decay at all for $\mu$**.
- **This needs checking by computation** (request below).

### 3.4 Fattening does not make $\mu$ hard; the plane chain straightens

**Proposition 3.5 (Proved).** For any linearly independent $S$ and any $D$, $\mu_k(S\otimes\ket+^{\otimes D})\ge2^D\lambda_{\min}(G_S)/B_k(n)^2$.

*Proof.* $M_{S\otimes+^D}=2^DM_S\succeq2^D\lambda_{\min}(G_S)I$, and $\pi_k\le B_k(n)$. $\square$

So the Prop 3.1 reduction, which makes high-dimensional $\Lambda^+$ BG-hard, gives nothing against $\mu_k$. I do not know a hardness reduction for "$\mu_k^+(r)\ge r^{-\beta}$ at fixed $k$". The paper's reduction goes through the target-free $\Xi$ and does not apply.

What $\mu_k$ still inherits (Sketch): on bases whose states all have dimension $\le d_0(k)$ (where $\pi_k^2=\rho_k2^d$; $d_0(5)\approx18$), $\mu_k=\lambda_{\min}(G)/\rho_k$ exactly. So a polynomial bound on $\mu_k^+$ requires polynomial $\Lambda^+$ on spans admitting only such bases. Towers leave bounded dimension, so they are not obstructions there. **No obstruction with $\beta\ge3/2$ is known in bounded dimension.** Two of the natural candidates straighten.

**Proposition 3.6 (the plane chain spans a coordinate subspace; Proved).** In route 40's plane chain (setup as in `47-referee-chain.md`: planes $\hat P_k$ on $\{z_k,z_{k+1},z_{k+2},s_k\}$ for $k<N$, plus point states $\delta_{s_k},\delta_{z_N},\delta_{z_{N+1}}$), the span $V$ equals $\mathrm{span}\{\delta_{z_0},\dots,\delta_{z_{N+1}},\delta_{s_0},\dots,\delta_{s_{N-1}}\}$. So $V$ has an orthonormal stabilizer basis and $\Lambda^+(V)=1$, despite $\lambda_{\min}=O(2^{-0.528m})$ in the presented basis.

*Proof.*
- $V$ contains $\delta_{s_k},\delta_{z_N},\delta_{z_{N+1}}$.
- $\hat P_{N-1}$ is supported on $\{z_{N-1},z_N,z_{N+1},s_{N-1}\}$, so subtracting its three point components leaves a nonzero multiple of $\delta_{z_{N-1}}\in V$.
- Downward induction on $k$: $\hat P_k$ is supported on $z_k$ and on points already shown to lie in $V$, so $\delta_{z_k}\in V$.
- The $2N+2$ points are distinct (route 47 §1), so these point masses are $2N+2$ orthonormal vectors in $V$, which has dimension $m=2N+2$. $\square$

The same holds for the fattened plane chain (tensor with $\ket+^{\otimes D}$), and for the nested chain of §2.6. Together with the path basis (`cor:straightpath`), **all three ill-conditioned families checked (path basis, nested chain, plane chain, and their fattenings) straighten to orthonormal bases.** The only proved obstructions to polynomial $\Lambda^+$ remain the rigid towers.

---

## Hand-back

**Main results.**

| # | statement | label |
|---|---|---|
| 1.1 | $\lvert A\cap\Lambda_k\rvert\le B_k(\dim A)=\sum_{j\le k}\binom{\dim A}j$ (information set). This is sharper by about $k^k$ than agent 02's thin-flat lemma | Proved |
| 1.2–1.3 | $\sum_l\pi_k(d_l)\ge(1-\delta^2)\binom nk$. So every $\delta$-approximant of $D^n_5$ with all dimensions $\le n^{3/5-\epsilon}$ has $M=\Omega(n^{2+5\epsilon})$ at constant $\delta$ ($k=3$: dimensions $\le n^{1/3-\epsilon}$ give $\Omega(n^{2+3\epsilon})$). Terms of dimension $O(\log n)$, including all tensor towers, give $n^{k}/\mathrm{polylog}$ | Proved |
| 2.1 | Amplitude-priced coverage: high terms with $\alpha_H\sqrt{N+\lvert U_L\rvert}\le\eta$ can be deleted at cost $\delta\to\delta+\eta$. There is also a gap corollary | Proved |
| 2.2 | Angle-priced coverage: $M\pi_k(T)\ge N[((1-\delta)/(1+\delta))^2(1-\cos\theta)-\mathrm{cap}(V_H)]$ | Proved |
| 2.3 | Junk dichotomy: an adversary needs either an exponentially large high-part $\ell_1$ mass or a polynomially large low part cancelled by the high part | Proved |
| 2.4 | $k=5$ reduction: angle $\ge n^{5s-3+2\epsilon}$ and $\mathrm{cap}(V_H)\le\frac12(\cdot)(1-\cos\theta)$ at $T=n^s$ give $M=\Omega(n^{2+2\epsilon})$ | Proved (implication) |
| 2.5 | $\mathrm{cap}(V_H)$ is small for fattenings (any conditioning), and for high parts with $\lambda_{\min}\ge2^{-n^s}\mathrm{poly}$ in some basis | Proved |
| 3.1 | $\Lambda^+$ restricted to high-dimensional spans equals $\Lambda^+$ (fattening), so it is BG-hard; the low/high-overlap restriction is moot by 1.3 | Proved |
| 3.2 | $\Lambda^+(r)\ge e^{-r^c}$ with $c<1/2$ already gives $\chi(T^{\otimes m})\ge m^{1/c}$ directly. So the conditioning half of 2.4, demanded universally, is no easier than the goal | Proved |
| 3.3 | Layer-weighted master inequality $\chi_\delta\ge((1-\delta)/(1+\delta))^2\binom nk\,\mu^+$, which contains `thm:straighten` | Proved |
| 3.4 | Tower exponent for $\mu$ is $\log_v(1/\lambda_{\min}(M_V))$ (integral Gram); $V_\ast$: $0.2177$ (vs $0.6293$) | Proved |
| 3.5 | Fattening cannot make $\mu_k$ hard | Proved |
| 3.6 | The plane-chain span is a coordinate subspace, so $\Lambda^+=1$ there | Proved |
| — | Unconditional superquadratic bound for all approximants | **not obtained** |

**Best exponent.** Unconditionally, $\Omega(n^{2+5\epsilon})$ at $k=5$ on the class "all terms of dimension $\le n^{3/5-\epsilon}$", at constant $\delta$. This rises to $n^5/\mathrm{polylog}$ for dimensions $\le\mathrm{polylog}(n)$. Conditionally (Cor 2.4), $n^{2+2\epsilon}$ up to $n^5/\mathrm{polylog}$ for any approximant with a good low/high angle and a non-capturing high part. For the pure $\mu$ route, $n^{5/(1+\beta_\mu)}$ if $\mu_5^+(r)\gtrsim r^{-\beta_\mu}$; the known obstruction is only $\beta_\mu\ge0.2177$, plus whatever the 3-dimensional rigid subspace gives (open, $\le1.0458$).

**Where the problem now sits (at $k=5$).** An approximant of rank $\le n^{2+\epsilon}$ must contain terms of dimension $\ge c\,n^{0.6-\epsilon/5}$, and must do one of two things:
- (E1) cancel the junk of a polynomially large low part through high terms of *nearby* dimension (the band; route 47 §4.4, rederived with polynomial scales);
- (E2) capture the layer with a high-dimensional span that is not a fattening and is ill-conditioned beyond $2^{-n^{s}}$ in every stabilizer basis. By Prop 3.2 such spans would need $\Lambda^+$ to decay stretched-exponentially, far below every known obstruction.

**Next steps.**
1. *(Computation; agent 01 or coordinator.)* List the three states of the rigid 3-dimensional subspace with $\lambda_{\min}(G)=0.31699$ and compute $\lambda_{\min}(M_V)$. If $\ge1$, the $\mu$ route has no known obstruction at any $k\ge3$. It would then even be open at $k=3,4$, where one needs $\beta_\mu<1/2$, resp. $<1$. More generally, anneal $\mu_5^+(r)$, or $\min\lambda_{\min}(M_V)^{1/\log v}$ over small rigid $V$.
2. *(Theory; the real core.)* A **target-relative CCP for high-dimensional spans**: for $\le n^3$ stabilizer states of dimension $>T$, $\mathrm{cap}_\Lambda(\mathrm{span})\le\mathrm{poly}(M)\,\omega_5(T)$. It is proved here for fattenings (Prop 2.5(i)), and in 02 §5 for single clusters and Kerdock families. It must avoid conditioning (Prop 3.2).
3. *(Theory.)* The angle/band: a span of $\le M$ states of dimension in $(T,T+O(\log M)]$ cannot $(1-o(1))$-concentrate on a union of $\le M$ flats of dimension $\le T$, modulo re-choosing the stabilizer basis. This is a set-capture (uncertainty) statement, and belongs to agent 04's global-uncertainty route.

**What I need from other routes.**
- From 03: single- and multi-cluster capture bounds stated for *arbitrary* small target sets $U$ (not just $\Lambda_k$), for use in 3 above.
- From 04: any Gauss-sum uncertainty bound of the form "a span of $M$ quadratic phases on flats of dimension $\ge d$ puts at most $\mathrm{poly}(M)\lvert U\rvert2^{-d}$ of its mass on $U$".
- From 01: item 1 above, and whether any found capture-optimal families at $k=5$ use terms of dimension $>18$ at all (Cor 1.3 predicts they need not).


