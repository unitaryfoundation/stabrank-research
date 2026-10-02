# Route 26: ill-conditioned eigen-directions and route 23's Conjecture 2.3

**Status (2026-09-27): DONE; see Hand-back.** Conj 2.3 is neither proved nor refuted. What this file settles:
- The spectral split is **Markov's inequality** for a capture-weighted spectral measure (Identity 1.2, Proved). It extends from bases to arbitrary stabilizer frames of $V$ (Thm 1.3, Proved).
- **Conj 2.3 is not a weaker target.** On approximant spans it is equivalent to the lower bound itself. Its uniform non-vacuous form is equivalent to the capture program $\mathrm{cap}_r\le Cr^{1+\beta}F$. Its basis-free universal form is Bravyi–Gosset-hard (Prop 2.1, Proved).
- **Key question answered: yes (Proved).** An ill-conditioned eigen-direction can capture far more than $\mathrm{polylog}/N$, up to $cN^{-1/2}$ for one direction and $1-o(1)$ for $V_{<\tau}$. It happens already for a 1-dimensional web of line states (Example 3.1). Re-basing removes it. So any per-direction form of "ill-conditioned directions capture little" is false, and the correct form is the amortised capture program.
- Structural facts about hidden directions (Props 4.1–4.3, Proved). No new class theorem with an exponent gain.

Labels: **Proved** (full proof here), **Sketch**, **Conjecture**, **Refuted**. Notation as in `23-mu-k5.md`: $\psi=D^n_k$, $N=\binom nk$, $F=\rho_k/N$, $a_l=\lvert A_l\cap\Lambda_k\rvert$, $w_l=a_l^22^{-d_l}\le\rho_k$.

## 1. The spectral split is Markov's inequality

**Setting.** Let $V$ be stabilizer-spanned with $\dim V=r$. A **frame** of $V$ is a finite family $\mathcal F=(t_1,\dots,t_m)$ of vectors of $V$ spanning $V$. It is a *stabilizer frame* if every $t_j$ is a stabilizer state, and a basis if $m=r$.
- Synthesis map: $\Sigma:\mathbb C^m\to V$, $c\mapsto\sum_jc_jt_j$.
- Frame operator: $T_{\mathcal F}=\Sigma\Sigma^\ast=\sum_j\lvert t_j\rangle\langle t_j\rvert$, acting on $V$.
- Gram matrix: $G=\Sigma^\ast\Sigma$.
- Target data: $b_j=\langle t_j,\psi\rangle$, $E_{\mathcal F}=\sum_j\lvert b_j\rvert^2$, $\varphi=P_V\psi$, $\mathrm{cap}(V)=\lVert\varphi\rVert^2$.
- For a stabilizer state, $\lvert b_j\rvert\le a_j2^{-d_j/2}N^{-1/2}$. So $E_{\mathcal F}\le\sum_{j:a_j>0}w_j/N\le m_+\rho_k/N$, where $m_+=\#\{j:a_j>0\}$.

**Lemma 1.1 (route 23's $V^S_{<\tau}$ is a spectral subspace of the frame operator). Proved.** For a basis $S$, the vectors $f_i=\sum_le_i(l)s_l$ (with $Ge_i=\lambda_ie_i$) are eigenvectors of $T_S$ with eigenvalues $\lambda_i$. So $V^S_{<\tau}=\mathbf 1_{[0,\tau)}(T_S)V$.

For a unit $x\in V$, the quadratic form is the **frame energy** $\langle x,T_Sx\rangle=\sum_l\lvert\langle s_l,x\rangle\rvert^2$. Ill-conditioned directions are exactly the directions of $V$ that are nearly orthogonal to every basis state, in the $\ell^2$ sum: they are *hidden* from the family that spans them.

*Proof.* $T_Sf_i=\Sigma\Sigma^\ast\Sigma e_i=\Sigma Ge_i=\lambda_if_i$, and the $f_i$ are a basis of $V$. $\square$

For a general frame put $V^{\mathcal F}_{<\tau}=\mathbf 1_{[0,\tau)}(T_{\mathcal F})V$ and $V^{\mathcal F}_{\ge\tau}=V\ominus V^{\mathcal F}_{<\tau}$.

**Identity 1.2 (energy identity and capture-weighted spectral measure). Proved.** Let $T_{\mathcal F}=\sum_\lambda\lambda\Pi_\lambda$ be the spectral decomposition on $V$, and put $\mathrm{cap}_\lambda=\lVert\Pi_\lambda\varphi\rVert^2$. Then
$$\sum_\lambda\mathrm{cap}_\lambda=\mathrm{cap}(V),\qquad \sum_\lambda\lambda\,\mathrm{cap}_\lambda=\langle\varphi,T_{\mathcal F}\varphi\rangle=E_{\mathcal F}=\sum_j\lvert\langle t_j,\psi\rangle\rvert^2 .$$
*Proof.* The first identity holds because the $\Pi_\lambda$ resolve the identity of $V$. For the second, $t_j\in V$ gives $\langle t_j,\varphi\rangle=\langle t_j,P_V\psi\rangle=\langle t_j,\psi\rangle$. $\square$

So the capture of $V$ is spread over the frame spectrum by a measure $\mu^{\mathcal F}_\psi$ of total mass $\mathrm{cap}(V)$, and its **mean eigenvalue is $E_{\mathcal F}/\mathrm{cap}(V)$**. The numerator is computed from the individual overlaps $\langle t_j,\psi\rangle$ alone.

**Theorem 1.3 (frame dichotomy). Proved.** For every frame $\mathcal F$ of $V$ and every $\tau>0$,
$$\mathrm{cap}(V)=\mathrm{cap}(V^{\mathcal F}_{\ge\tau})+\mathrm{cap}(V^{\mathcal F}_{<\tau}),\qquad \mathrm{cap}(V^{\mathcal F}_{\ge\tau})\le\frac{E_{\mathcal F}}\tau\le\frac{m_+\rho_k}{N\tau}.$$
*Proof.* The two subspaces are orthogonal and together they span $V$. Next, $P_{V_{\ge}}\psi=P_{V_\ge}\varphi$, so $\mathrm{cap}(V_\ge)=\sum_{\lambda\ge\tau}\mathrm{cap}_\lambda\le\tau^{-1}\sum_\lambda\lambda\,\mathrm{cap}_\lambda=E_{\mathcal F}/\tau$ by Identity 1.2. $\square$

For a basis, this is route 23's Theorem 2.1, with the slightly sharper numerator $E_S=\sum_l\lvert b_l\rvert^2$. The new points:
- **Frames are allowed.** The span may be enlarged by any stabilizer states of $V$.
- **States orthogonal to $\psi$ are free.** Off-layer states, and states whose phase sums over $A_j\cap\Lambda_k$ vanish ("balanced" states), contribute $0$ to $E_{\mathcal F}$. They may be added to the frame with any multiplicity or weight. Adding them raises $T_{\mathcal F}$ and lowers $\langle\varphi,T^{-1}\varphi\rangle$ (operator monotonicity of the inverse), at no cost.

**Lemma 1.4 (coefficient form). Proved.** For every representation $x=\sum_jc_jt_j$ (any frame, any $c$),
$$\lVert P_{V^{\mathcal F}_{<\tau}}x\rVert^2\le\tau\lVert c\rVert^2 .$$
The minimum of $\lVert c\rVert^2$ over representations of $x$ is $\langle x,T_{\mathcal F}^{-1}x\rangle$.
*Proof.* $\lVert P_<x\rVert=\sup_{y\in V_<,\lVert y\rVert=1}\lvert\langle y,x\rangle\rvert$. For such $y$, $\lvert\langle y,x\rangle\rvert=\lvert\sum_jc_j\langle y,t_j\rangle\rvert\le\lVert c\rVert\langle y,Ty\rangle^{1/2}\le\lVert c\rVert\sqrt\tau$. The minimal-norm representation is $c=\Sigma^\ast T^{-1}x$, with $\lVert c\rVert^2=\langle x,T^{-1}x\rangle$. $\square$

**Corollary 1.5 (Conj 2.3 in a frame $\iff$ an $\ell^2$-cheap approximant). Proved.** Let $x=\sum_jc_jt_j$ with $\lVert\psi-x\rVert\le\varepsilon$.
- (a) $\mathrm{cap}(V^{\mathcal F}_{<\tau})^{1/2}\le\sqrt\tau\,\lVert c\rVert+\varepsilon$.
- (b) Conversely, if $\mathrm{cap}(V^{\mathcal F}_{<\tau})\ge\kappa$, then every such representation has $\lVert c\rVert^2\ge(\sqrt\kappa-\varepsilon)_+^2/\tau$.
- (c) The **$\ell^2$ rank bound.** Every $m$-term decomposition $x=\sum_jc_jt_j$ into stabilizer states with $\lVert\psi-x\rVert\le\delta\le1$ satisfies
$$m_+\,\lVert c\rVert_2^2\ \ge\ (1-\delta)^2\,N/\rho_k .$$

*Proof.*
- (a) $\lVert P_<\psi\rVert\le\lVert P_<(\psi-x)\rVert+\lVert P_<x\rVert$. Apply Lemma 1.4.
- (b) is the contrapositive of (a).
- (c) $\mathrm{Re}\langle\psi,x\rangle=\tfrac12(1+\lVert x\rVert^2-\lVert\psi-x\rVert^2)\ge\tfrac12(1+(1-\delta)^2-\delta^2)=1-\delta$. Also $\lvert\langle\psi,x\rangle\rvert\le\sum_j\lvert c_j\rvert\lvert b_j\rvert\le\lVert c\rVert(m_+\rho_k/N)^{1/2}$. $\square$

**Reading.** (c) is the whole mechanism of the spectral route in one line. It is the Cauchy–Schwarz shadow of the extent bound $\lVert c\rVert_1^2\ge(1-\delta)^2N/\rho_k$.
- A decomposition with $\lVert c\rVert_2^2\le r^\beta$ forces $r^{1+\beta}\ge(1-\delta)^2N/\rho_k$.
- Conj 2.3 in a basis $S$ says, up to constants, that $\psi$ has such an $\ell^2$-cheap near-decomposition in $S$ (Cor 1.5(a),(b)).
- Every $m$-term approximant with $m\ll N$ must therefore have **large $\ell^2$ coefficient mass**: $\lVert c\rVert_2^2\ge(1-\delta)^2N/(m\rho_k)$. That is, it must carry $\ell^2$-coherent cancellation. This is the precise content of "the junk cancels".

## 2. What Conjecture 2.3 is, logically

**Proposition 2.1 (logical status of Conj 2.3). Proved.** Fix $k$, $\delta$ and $\beta$ with $k/(1+\beta)>2+\epsilon$.
1. **On approximant spans it is equivalent to the goal.**
   - Let (C) be Conj 2.3 restricted to spans $V$ of $\delta$-approximants with $\dim V=r\le n^{2+\epsilon}$. Let (L) be the statement $\chi_\delta(D^n_k)>n^{2+\epsilon}$ for large $n$.
   - (C) $\Rightarrow$ (L) is route 23's Cor 2.2. (L) $\Rightarrow$ (C) is vacuous, since there are no such spans.
   - Sharper, in every frame: if $r^{1+\beta}<(1-\delta^2)N/(2\rho_k)$, then $\mathrm{cap}(V^{\mathcal F}_{<r^{-\beta}})\ge(1-\delta^2)/2$ for *every* stabilizer frame with $m_+\le r$. This is Thm 1.3 read backwards.
   - So a small approximant hides its capture in **every** basis. The conjecture asserts exactly that small approximants do not exist.
2. **Its uniform non-vacuous form is the capture program.** Consider the statement: every stabilizer-spanned $V$ of dimension $r$ has a basis with $\mathrm{cap}(V^S_{<r^{-\beta}})\le Cr^{a}F$.
   - It implies $\mathrm{cap}_r\le(r^{1+\beta}+Cr^a)F$, by Thm 1.3.
   - It is implied by $\mathrm{cap}_r\le Cr^aF$, since $\mathrm{cap}(V_<)\le\mathrm{cap}(V)$.
   - So the spectral split changes **where** one looks for capture. It does not change **what** must be proved.
3. **Its target-free strengthening is BG-hard.** Consider universal frame straightening UFS($a$): every stabilizer-spanned $V$ of dimension $r$ has a stabilizer frame $\mathcal F\subseteq V$ with $\lvert\mathcal F\rvert\le r^a$ and $T_{\mathcal F}\succeq r^{-a}$ on $V$.
   - Then every unit $x\in V$ has stabilizer extent $\xi(x)\le\lVert c\rVert_1^2\le\lvert\mathcal F\rvert\langle x,T^{-1}x\rangle\le r^{2a}$.
   - Apply this to the span of an optimal decomposition of $\ket T^{\otimes m}$. With $\xi(\ket T^{\otimes m})=(4-2\sqrt2)^m=2^{0.2284m}$ (extent is multiplicative on 1-qubit factors, Bravyi et al. 2019), this gives $\chi(T^{\otimes m})\ge2^{0.114m/a}$, an exponential lower bound.
   - So UFS is not provable with present methods. The paper's $\Lambda^+$ route and route 18's universal $\mu$ route are the basis special cases, and both are already known to be obstructed.
   - **Any proof of Conj 2.3 must use the target $\psi$.** Specifically, it must use that $\varphi$ is layer-shaped, not just that it lies in a small span.

**Basis-free replacement (Conjecture R, relative extent).** For every stabilizer-spanned $V$ with $\dim V=r\le n^{2+\epsilon}$,
$$\xi_V(\hat\varphi):=\min\Big\{\lVert c\rVert_1^2:\ \hat\varphi=\sum_jc_jt_j,\ t_j\in\mathrm{Stab}\cap V\Big\}\ \le\ C\,r^{1+\beta},\qquad \hat\varphi=\varphi/\lVert\varphi\rVert .$$
- **It implies the bound.** $\mathrm{cap}(V)=\lvert\langle\hat\varphi,\psi\rangle\rvert^2\le F\,\xi_V(\hat\varphi)$, so $\chi_\delta\ge((1-\delta^2)N/(C\rho_k))^{1/(1+\beta)}$.
- **Conj 2.3 in a basis implies Conj R** with the same $\beta$: $\xi_V\le r\lVert c\rVert_2^2$, and Cor 1.5(b).
- **Conj R is the weakest of the three formulations:** frames of any size are allowed, and the cost is $\ell^1$. Status: Conjecture. It is equivalent to the goal on approximant spans, as in item 1.

**Consequence for the round (Proved, from 2.1).** "Ill-conditioned directions capture little" is not a reduction. Its per-direction form is false (§3). Its amortised form is the capture program. The only leverage the spectral picture adds is **basis freedom**: frames, and free ψ-orthogonal states. The universal, target-free version of that freedom is BG-hard (item 3).

## 3. The key question: can an ill-conditioned eigen-direction capture much more than $\mathrm{polylog}/N$?

**Answer: yes, trivially, and in a web.** So per-direction bounds are false, and the correct statement is amortised.

**Example 3.1 (difference chain; Proved).** Let $X=\{x_1,\dots,x_a\}\subseteq\Lambda_k$ be distinct points, and take the basis
$$s_0=\delta_{x_1},\qquad s_i=(\delta_{x_i}-\delta_{x_{i+1}})/\sqrt2\quad(1\le i<a).$$
- Each $s_i$ is a stabilizer state: $\{x_i,x_{i+1}\}$ is a 1-flat, and the phase is $(-1)^{\ell}$ for an affine $\ell$.
- $V=\mathbb C^X$, $r=a$ and $\mathrm{cap}(V)=a/N$.
- $b_0=N^{-1/2}$ and $b_i=0$ for $i\ge1$, since the differences are balanced. So $E_S=1/N$.
- The family is a strictly glued chain of 1-flats (a 1-dimensional web).

Claims:
1. $\lambda_{\min}(G)\le3/a^2$.
2. $\mathrm{cap}(V^S_{<\tau})\ge(a-\tau^{-1})/N$ for every $\tau$.
3. $\dim V^S_{<\tau}\le1+a\sqrt{\tau/2}$.

Consequently, for $\tau=r^{-\beta}$ with $0<\beta<1$:
- $V^S_{<\tau}$ captures $\ge(1-a^{\beta-1})\,a/N$, i.e. almost all of $\mathrm{cap}(V)$;
- **some single eigen-direction with eigenvalue $<r^{-\beta}$ captures $\ge c\,a^{\beta/2}/N$**.

With $X=\Lambda_k$ (so $a=N$, $V=\mathbb C^{\Lambda_k}$): in this basis $\mathrm{cap}(V_{<N^{-\beta}})\ge1-N^{\beta-1}$. **Route 23's inequality fails maximally in the presented basis**, and one eigen-direction captures $\ge cN^{\beta/2-1}$, e.g. $\approx N^{-1/2}$ as $\beta\to1$. The point basis re-bases it to $\mu^+\ge1$, and $r=N$ anyway.

*Proof.*
- $T_S=\lvert\delta_{x_1}\rangle\langle\delta_{x_1}\rvert+\tfrac12L$, where $L=\sum_i(\delta_{x_i}-\delta_{x_{i+1}})(\cdot)^\ast$ is the path Laplacian on $a$ vertices, with eigenvalues $2-2\cos(\pi j/a)$, $0\le j<a$.
- (1) Test the ramp $u_i=i$: $\langle u,Tu\rangle=1+(a-1)/2$ and $\lVert u\rVert^2\ge a^3/3$.
- (2) $\varphi=\sqrt{a/N}\,\mathbf 1_X/\sqrt a$. Theorem 1.3 gives $\mathrm{cap}(V_\ge)\le E_S/\tau=1/(N\tau)$.
- (3) $T\succeq\tfrac12L$, so by Weyl $\lambda_j(T)\ge1-\cos(\pi j/a)\ge2j^2/a^2$, using $1-\cos u\ge2u^2/\pi^2$ on $[0,\pi]$.
- Per direction: the capture of $V_<$ is the sum of the captures of its eigen-directions. So some direction carries at least $(a-a^\beta)/(N(1+a^{1-\beta/2}/\sqrt2))\ge c\,a^{\beta/2}/N$. $\square$

*Remark (Sketch).* In the continuum limit the bottom eigenvector alone is $\approx\sin(\pi i/(2a))$. It carries $8/\pi^2\approx0.81$ of $\mathbf 1_X$, at eigenvalue $\approx\pi^2/(8a^2)$.

**Example 3.2 (high-dimensional, Kraft-full version; Proved).** Let $H$ be a $d$-dimensional subspace and $B_i=c_i+H$ ($1\le i\le a$) distinct cosets. Put $\tau_i=2^{-d/2}\mathbf 1_{B_i}$, and take the basis $s_0=\tau_1$, $s_i=(\tau_i-\tau_{i+1})/\sqrt2$.
- Each $s_i$ is a stabilizer state on the $(d+1)$-flat $c_i+(H\oplus\langle c_i+c_{i+1}\rangle)$, with phase $(-1)^\lambda$, where $\lambda\vert_H=0$ and $\lambda(c_i+c_{i+1})=1$.
- Consecutive pieces overlap in a $d$-flat, i.e. in **codimension 1**, and each piece has Kraft sum $1/2+1/2=1$: a Kraft-full near-duplicate chain.
- The pieces glue (constant $\Phi$ up to signs), so 10 Thm 1.4 bounds the capture of the whole span.
- With all $\lvert B_i\cap\Lambda_k\rvert=a_B$: $\mathrm{cap}(V)=a\,w_B/N$ with $w_B=a_B^22^{-d}$, and $E_S=w_B/N$.
- Exactly as in 3.1, $V_{<\tau}$ captures $\ge(a-\tau^{-1})w_B/N$, and one eigen-direction below $r^{-\beta}$ captures $\ge c\,a^{\beta/2}w_B/N$.

So near-agreeing (here exactly agreeing) Kraft-full webs do produce ill-conditioned directions carrying essentially all their capture. Nothing is amplified, though: the capture per term is $w_B/N\le F$.

### 3.3 In the residual regime, "ill-conditioned" is the same as "captured by the high pieces"

**Proposition 3.3 (Proved).** Let $\mathcal H$ be any family of stabilizer states of dimension $\ge T$, where $T$ is large enough that $d\mapsto D(d)^22^{-d}$ is decreasing on $[T,\infty)$ ($T\ge4k$ suffices, since $D(d+1)/D(d)\le1+k/(d+1-k)<\sqrt2$ there). Let $V_{\mathcal H}=\mathrm{span}\,\mathcal H$, and suppose $\mathrm{cap}(V_{\mathcal H})\ge\kappa$. Then in **every** frame $\mathcal F\subseteq\mathcal H\cup\{\text{states of }V_{\mathcal H}\text{ orthogonal to }\psi\}$, at least half of the capture sits at eigenvalues
$$\lambda\ <\ \frac{2E_{\mathcal F}}{\kappa}\ \le\ \frac{2\lvert\mathcal H\rvert\,D(T)^2\,2^{-T}}{N\kappa}.$$
*Proof.*
- Identity 1.2 and Markov: the capture at $\lambda\ge2E/\kappa$ is $\le\kappa/2$.
- $E_{\mathcal F}=\sum_{t\in\mathcal H}\lvert\langle t,\psi\rangle\rvert^2\le\sum_{t\in\mathcal H}w_t/N$, and $w_t\le\lvert A_t\cap\Lambda\rvert^22^{-d_t}\le D(d_t)^22^{-d_t}\le D(T)^22^{-T}$ by rigidity (04 Lemma 2.1). $\square$

**Reading.**
- In the residual regime ($T=n^{\Omega(1)}$, $\lvert\mathcal H\rvert\le n^{O(1)}$), *any* non-negligible capture by high pieces is carried by directions with $\lambda\le2^{-T(1-o(1))}$, in every basis and every frame drawn from $\mathcal H$ plus free states. The "ill-conditioned eigen-directions" of route 23 are then exactly the coherent-combination directions of the high pieces: the webs of 10/11/20/21 and the (K)/(W) residual of 21. Asking whether they capture much is the same as asking whether the high part captures at all, i.e. the CCP.
- The escape from Prop 3.3 is re-basing with new low-dimensional stabilizer states inside $V_{\mathcal H}$ (as the point basis does in 3.1). High-dimensional spans can contain low-dimensional stabilizer states (for example, the $2^d$ character states $(-1)^{\xi\cdot x}\mathbf 1_A$ on a $d$-flat span every point state $\delta_p$, $p\in A$). Such re-basing is exactly the band/straightening question of routes 05/07. Prop 3.3 shows it is the **only** way Conj 2.3 can hold for a span whose capture comes from high pieces.

## 4. Structure of hidden directions

**Proposition 4.1 (hidden directions avoid private pieces). Proved.** Let $S$ be a basis, and $\pi_j$ the private fraction of $s_j$ relative to all other states (03 §0). For every unit $x\in V^S_{<\tau}$ with coordinates $c$:
$$\lVert c\rVert^2\ge1/\tau,\qquad \sum_j\pi_j\lvert c_j\rvert^2\le1,\qquad \frac{\sum_{j:\pi_j\ge\eta}\lvert c_j\rvert^2}{\lVert c\rVert^2}\ \le\ \frac\tau\eta .$$
*Proof.* Lemma 1.4 with $x$ itself gives $1=\lVert P_<x\rVert^2\le\tau\lVert c\rVert^2$. On the private points of $s_j$, $x=c_js_j$, which gives the second bound (03 Lemma 2.1). The third follows from the first two. $\square$

So a hidden direction's coefficients live, up to a fraction $\tau/\eta$, on **crowded** states (private fraction $<\eta$). This is the spectral form of 03 Thm 6.1 / 10 Thm 5.1 / 21 Thm 5.1.

It is **not** a localisation of the vector. The private-rich part $\sum_{\pi_j\ge\eta}c_js_j$ has norm up to $\sqrt{\Gamma_L/\eta}$, where $\Gamma_L=\lambda_{\max}(G_{LL})$ over those states, and it need not be small. Route 23's approximate-localisation Sketch needs vector leakage $\le\eta\sqrt{\lambda_i}$, which does not follow. Example 3.1 fits the pattern.
- Its only private state is $s_{a-1}$ ($\pi=1/2$, private point $x_a$), In $\mathbf 1_X=a\,s_0-\sqrt2\sum_i(a-i)s_i$, its coefficient is $-\sqrt2$.
- The anchor $\delta_{x_1}$ is crowded, since $x_1\in\mathrm{supp}\,s_1$. It carries coefficient $a$, and the capture sits on it.

**Proposition 4.2 (private attachment to an arbitrary class; Proved).** Let $S=L\sqcup Q$ be any family (not necessarily independent), with $\pi_j\ge\eta$ for $j\in L$, $\Gamma_L=\lambda_{\max}(G_{LL})$ and $M_L=\lvert L\rvert$. Then
$$\sqrt{\mathrm{cap}(\mathrm{span}\,S)}\ \le\ \sqrt{M_LF/\eta}+\big(1+\sqrt{\Gamma_L/\eta}\big)\sqrt{\mathrm{cap}(\mathrm{span}\,Q)} .$$
*Proof.* Take a unit $v=v_L+v_Q\in\mathrm{span}\,S$ with any representation.
- 03 Lemma 2.1 gives $\lVert c_L\rVert^2\le1/\eta$, so $\lVert v_L\rVert^2=c_L^\ast G_{LL}c_L\le\Gamma_L/\eta$.
- $\lvert\langle v_L,\psi\rangle\rvert\le\lVert c_L\rVert(\sum_LF_j)^{1/2}\le\sqrt{M_LF/\eta}$.
- $\lvert\langle v_Q,\psi\rangle\rvert\le\lVert v_Q\rVert\sqrt{\mathrm{cap}(\mathrm{span}\,Q)}$, with $\lVert v_Q\rVert\le1+\lVert v_L\rVert$. $\square$

*Assessment.* This replaces the factor $1+\sqrt{M_L/\eta}$ of 10 Thm 3.3 / 21 Thm 3.3 by $1+\sqrt{\Gamma_L/\eta}$. It lets **any** capture class for $Q$ be combined with private pieces. It does not enlarge the classes in a way that matters for the exponent:
- Crowded pieces of dimension $\le2k\log_2n+2\log_2M$ are already paid by coverage ($D=\mathrm{polylog}$).
- Higher pieces have charges $\ll F/M^2$, so the old factor $M_L$ was already harmless (21, "Caution on the private factor").

So the gain is only in constants and polylogs. I record it because it is the cleanest general "attachment" statement.

**Proposition 4.3 (straightening needs many layer-touching states; Proved).** Let $\mathcal F\subseteq\mathrm{Stab}\cap V$ be any frame, and $\hat\varphi=\varphi/\lVert\varphi\rVert$. Then
$$\langle\hat\varphi,T_{\mathcal F}\hat\varphi\rangle=\frac{E_{\mathcal F}}{\mathrm{cap}(V)},\qquad 1\le\langle\hat\varphi,T_{\mathcal F}\hat\varphi\rangle\,\langle\hat\varphi,T_{\mathcal F}^{-1}\hat\varphi\rangle .$$
So a frame certifying $\langle\hat\varphi,T_{\mathcal F}^{-1}\hat\varphi\rangle\le K$ (Conj 2.3 in frame form, via Lemma 1.4) needs $E_{\mathcal F}\ge\mathrm{cap}(V)/K$. That means at least $\mathrm{cap}(V)\,N/(K\rho_k)$ **layer-touching** stabilizer states *inside $V$*.
- $\psi$-orthogonal states (off-layer, or balanced on $A_t\cap\Lambda_k$) cost nothing in $E_{\mathcal F}$, and they also cannot un-hide $\hat\varphi$: they contribute $0$ to $\langle\hat\varphi,T\hat\varphi\rangle$.

*Proof.* Identity 1.2 divided by $\mathrm{cap}(V)$. The second inequality is Cauchy–Schwarz: $1=\langle T^{1/2}\hat\varphi,T^{-1/2}\hat\varphi\rangle^2$. $\square$

**Reading.** For a span of dimension $r\approx n^2$ capturing a constant, Conj 2.3 / Conj R can hold only if $V$ contains at least $N/(\rho_kr^\beta)\gg r$ layer-touching stabilizer states, far more than its dimension (e.g. the point basis in Example 3.1, which has $a=N$ states). A **Conjecture-R-type theorem could be proved by a counting route**:
- (i) bound the number of layer-touching stabilizer states in any $r$-dimensional stabilizer-spanned $V$ by $r^{1+\gamma}$, *or* show that only $r^{1+\gamma}$ of them can carry non-negligible fidelity;
- (ii) combine with Prop 4.3.

But (i) is false in general. $V=\mathbb C^{2^q}\otimes\ket{y}$ with $q=\log_2r$ contains $2^{\Theta(q^2)}=r^{\Theta(\log r)}$ stabilizer states, and many of them can touch the layer. Worse, Prop 4.3 goes the wrong way for this purpose: it gives a *necessary* condition for the conjecture, not a sufficient one. **Sketch/assessment:** I see no counting route.

## 5. Adversary checks

These are consistency checks: everything above is an identity or an inequality valid for all families.

| family | where its capture sits | verdict for Conj 2.3 |
|---|---|---|
| tower $V_0^{\otimes m}$ on $3m$ qubits | $V_<$ lies in the tower block; $\mathrm{cap}\le\binom{3m}k/N$ | holds (23 localisation) |
| plane chain (route 40), presented basis | $V=\mathbb C^{\text{points}}$, $\mathrm{cap}\le m/N$ | holds; re-bases to points (23 Thm 1.3) |
| difference chain (Ex. 3.1), $X=\Lambda_k$ | $\ge1-N^{\beta-1}$ in $V_{<N^{-\beta}}$; one direction $\ge cN^{\beta/2-1}$ | **presented-basis form refuted**; Conj 2.3 holds (point basis), and $r=N$ |
| Kraft-full glued chain (Ex. 3.2) | all capture ($a\,w_B/N$) in $V_<$ | presented form fails; Thm 1.4 bounds the span; per term $\le F$ |
| Kerdock cluster, $p$ phases on a $\sigma$-flat | Prop 3.3: at $\lambda\lesssim pD(\sigma)^22^{-\sigma}/(N\kappa)$ | harmless: 06's point capture $2^{3p-\sigma}$, polylog class |
| 16/15 sieve pair | $\lambda_{\min}=15/16$; nothing hidden | trivial |
| 32/31 (6-sets through 0) | private pieces; Prop 4.1: nothing hidden on them | trivial |
| 21's 4.9 thickened drifting chain | Prop 3.3: any capture sits at $\lambda\le2^{-m(1-o(1))}$ | not an adversary (coverage), but every basis drawn from the family hides it |
| hypothetical approximant with $r\le n^{2+\epsilon}$ | Thm 1.3 backwards: $\ge(1-\delta^2)/2$ at $\lambda<r^{-\beta}$ in **every** frame | this *is* the content of Conj 2.3 (Prop 2.1) |

No family violates Conj 2.3 as stated ("some basis"). Its per-direction form and its presented-basis form are refuted by Examples 3.1–3.2.

## Hand-back

**Main results.**

| # | statement | label |
|---|---|---|
| 1.1 | $V^S_{<\tau}$ is the spectral subspace of the frame operator $T_S=\sum\lvert s_l\rangle\langle s_l\rvert$. Ill-conditioned directions are the directions with small frame energy $\sum_l\lvert\langle s_l,x\rangle\rvert^2$, i.e. hidden from the family | Proved |
| 1.2 | **Energy identity.** The capture of $V$ is distributed over the frame spectrum with total mass $\mathrm{cap}(V)$ and first moment $E_{\mathcal F}=\sum_j\lvert\langle t_j,\psi\rangle\rvert^2\le m_+F$ | Proved |
| 1.3 | Frame dichotomy: $\mathrm{cap}(V)\le E_{\mathcal F}/\tau+\mathrm{cap}(V^{\mathcal F}_{<\tau})$ for **any** stabilizer frame of $V$. This is route 23 Thm 2.1 as Markov's inequality, extended to frames; $\psi$-orthogonal (off-layer or balanced) states are free | Proved |
| 1.4–1.5 | $\lVert P_<x\rVert^2\le\tau\lVert c\rVert^2$ for every representation. Conj 2.3 in a frame $\iff$ an $\ell^2$-cheap near-decomposition, up to constants. $\ell^2$ rank bound: $m_+\lVert c\rVert_2^2\ge(1-\delta)^2N/\rho_k$ | Proved |
| 2.1 | Conj 2.3 on approximant spans is **equivalent** to $\chi_\delta>n^{2+\epsilon}$; a small approximant hides $\ge(1-\delta^2)/2$ of its capture in every frame. Uniform form $\iff$ capture program. Universal frame straightening $\Rightarrow\chi(T^m)\ge2^{0.114m/a}$ (BG-hard) | Proved |
| R | Relative extent: $\xi_V(\hat\varphi)\le Cr^{1+\beta}$. The weakest sufficient formulation; implied by Conj 2.3 | Conjecture |
| 3.1 | Difference chain: an eigen-direction with $\lambda<r^{-\beta}$ captures $\ge ca^{\beta/2}/N$ (up to $\approx N^{-1/2}$), and $V_{<N^{-\beta}}$ captures $1-o(1)$ of $\mathbb C^{\Lambda_k}$. **The per-direction and presented-basis forms of "ill-conditioned directions capture little" are false** | Proved (refutation) |
| 3.2 | Same for a Kraft-full codimension-1 glued chain of arbitrary dimension | Proved |
| 3.3 | For pieces of dimension $\ge T$, any capture $\kappa$ sits at $\lambda<2\lvert\mathcal H\rvert D(T)^22^{-T}/(N\kappa)$ in every frame drawn from them (plus free states). In the residual regime **ill-conditioned = captured by high pieces**, so the key question is the CCP | Proved |
| 4.1 | Hidden directions put $\le\tau/\eta$ of their coefficient mass on pieces of private fraction $\ge\eta$ (spectral anatomy). No vector localisation | Proved |
| 4.2 | Private attachment: $\sqrt{\mathrm{cap}}\le\sqrt{M_LF/\eta}+(1+\sqrt{\Gamma_L/\eta})\sqrt{\mathrm{cap}(Q)}$ for any class $Q$. It improves $M_L\to\Gamma_L$; the gain is only in constants/polylogs | Proved |
| 4.3 | Certifying Conj 2.3 in a frame needs $\ge\mathrm{cap}\cdot N/(K\rho_k)$ layer-touching stabilizer states inside $V$; $\psi$-orthogonal states cannot un-hide $\varphi$ | Proved |

**Answer to the key question.** Yes, an ill-conditioned eigen-direction of a web can capture far more than $\mathrm{polylog}/N$.
- It happens already for glued chains of line states or of Kraft-full codimension-1 flats (Ex. 3.1–3.2), where it is removed by re-basing.
- In the residual regime it is *forced*: whatever high pieces capture, they capture at eigenvalue $2^{-T(1-o(1))}$ in every frame drawn from them (Prop 3.3).
- So "each ill-conditioned direction captures $\le\mathrm{polylog}/N$" is false. The alternative "or it is removable by straightening" is, for high pieces, exactly the requirement that $V$ contain many low-dimensional layer-touching stabilizer states (Prop 4.3). Proving that is as hard as the capture bound.

**Class theorem.** I did not obtain one strictly larger than the refereed classes with an exponent gain. Prop 4.2 is the only new class statement, and its gain is polylog.

**Best exponent.** Nothing new, unconditionally. Conditionally: Conj 2.3 or Conj R with $\beta$ gives $n^{k/(1+\beta)}$, as before. But by Prop 2.1 these are reformulations of the goal, not reductions.

**Recommendation.**
1. **Retire Conj 2.3 (and 18's Conj 4.2) as an independent target.** The four lines do "converge" there, but only because on approximant spans it is the lower bound itself. The spectral split adds only basis/frame freedom, whose target-free version is BG-hard.
2. Keep Thm 1.3 as a **tool**: frames plus free $\psi$-orthogonal states, and the first-moment identity. It is the cleanest way to price well-conditioned parts inside hybrid class theorems.
3. The real residual is unchanged: (K) crowded wild clusters and (W) the radical window (21), i.e. the CCP for high pieces. Prop 3.3 shows the spectral language cannot see anything finer there: all high-piece capture is at $\lambda\le2^{-T}$.
4. For the paper: Example 3.1 is a clean illustration that the presented basis is irrelevant. With $X=\Lambda_k$, $\lambda_{\min}\le3/N^2$ and $V_<$ carries everything, while $\mu^+\ge1$.

**Needs from other routes.** None specific. Route 25 (Conj 5.3) and the (W) shell argument are where progress has to come from.
