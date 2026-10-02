# 04: global Fourier / uncertainty route for capture on $\Lambda_k$

**Status (2026-09-27, final):** done. Main outputs: (1) **Proved** polynomial rigidity $\lvert A\cap\Lambda_k\rvert\le\binom{d}{\le k}$ (Sauer–Shelah type), which sharpens dimension–coverage from $d=O(\log n)$ to $d\le n^{1-2/k-\epsilon}$ (so $k=5$: every approximant with all terms of dimension $\le n^{3/5-\epsilon}$ needs $n^{2+5\epsilon}$ terms). (2) **Proved** Warning-type point capture $\le N^22^{-d}$ for phase groups. (3) **Proved** (groups; post-R5 via refereed route 42 Thm 18.2): a common-support cluster of $N$ states captures at most $O_k(\log^k N)$ layer points' worth, i.e. **coherent amplification on a common flat is only polylogarithmic on $\Lambda_k$**; approximants whose overlap components are such clusters or low-dimensional need $\Omega_k(n^k/\log^kn)$ terms. (4) Nested chains closed by a shell decomposition. (5) Dead directions recorded. Residual isolated: cross-flat junk cancellation among terms of dimension $\ge n^{1-2/k}$ in general position.

Notation: $D(d):=\binom{d}{\le k}=\sum_{j=0}^k\binom dj$. $L_A:=A\cap\Lambda_k$. $\psi=D^n_k=\binom nk^{-1/2}\mathbf 1_{\Lambda_k}$. For a subspace $V$, $\mathrm{cap}(V)=\lVert P_V\psi\rVert^2$. $c_V(x):=\lVert P_V\delta_x\rVert^2$ is the point capture.

---

## 1. Exact reformulations and what they do not give

**1.1 Fourier side (Proved, standard).** $H^{\otimes n}\mathbf 1_{\{S\}}$ is the character $\prod_{i\in S}y_i$ with $y_i=(-1)^{\xi_i}$, so $\widehat{\psi}(\xi)=2^{-n/2}\binom nk^{-1/2}e_k(y_1,\dots,y_n)=2^{-n/2}\binom nk^{-1/2}K_k(\lvert\xi\rvert)$. Hadamard maps stabilizer states to stabilizer states, a state on a $d$-flat with quadratic part of rank $r$ going to one on an $(n-d+r)$-flat. $\max_\xi\lvert\widehat\psi(\xi)\rvert^2=\binom nk2^{-n}$ (at $\xi=0,\mathbf 1$), and $\lvert\widehat\psi\rvert^2\approx2^{-n}$ on the bulk: the target is *flat* in the Fourier frame. So Fourier-side support arguments can only price terms with Fourier dimension $\le n-(k+1)\log_2n$, i.e. $d-r\ge(k+1)\log_2 n$ (nearly linear phases on huge flats, e.g. $\ket+^{\otimes n}$).

**1.2 Frame combination (Proved, but weak).** If $V=V_1+V_2$ with $V_1\subseteq L^2(U)$ and $V_2\subseteq H^{\otimes n}L^2(U')$, then (Friedrichs angle, $\lVert\mathbf 1_UH^{\otimes n}\mathbf 1_{U'}\rVert^2\le\lvert U\rvert\lvert U'\rvert2^{-n}=:c^2<1$)
$$\mathrm{cap}(V)\le\frac{\lVert\mathbf 1_U\psi\rVert^2+\lVert\mathbf 1_{U'}\widehat\psi\rVert^2}{1-c}.$$
*Proof:* for $v=v_1+v_2$, $\lVert v\rVert^2\ge(1-c)(\lVert v_1\rVert^2+\lVert v_2\rVert^2)$ and $\lvert\langle v,\psi\rangle\rvert\le\lVert v_1\rVert\lVert\mathbf 1_U\psi\rVert+\lVert v_2\rVert\lVert\mathbf 1_{U'}\widehat\psi\rVert$, then Cauchy–Schwarz. $\square$
*Verdict:* the condition $\lvert U\rvert\lvert U'\rvert<2^n$ plus the need $\lvert U'\rvert\le2^{n-(k+2)\log n}$ leaves only computational terms of dimension $O(\log n)$, already handled by dimension–coverage. Not pursued.

**1.3 Symmetrization (Proved, useless as a bound).** $\mathrm{cap}(V)=\langle\psi,\bar P\psi\rangle$ with $\bar P=\mathbb E_{\pi\in S_n}\pi P_V\pi^{-1}$, $0\preceq\bar P\preceq I$, $\mathrm{tr}\bar P=M$. Schur–Weyl: $\bar P=\bigoplus_{j}I_{\dim\lambda_j}\otimes B_j$, and the trivial block $B_0$ (on $\mathrm{Sym}_n$, dimension $n+1$) has $\mathrm{tr}B_0=\sum_{j=0}^n\lVert P_VD^n_j\rVert^2$, which is $\ge1$ already for $M=1$ ($D^n_0$ is a stabilizer state). The trace constraint lives mainly on non-trivial isotypic blocks, so no bound on the trivial block follows from trace counting. Any use of symmetry must enter through the stabilizer structure, not through representation counting.

**1.4 Dual certificates by projection (Refuted as a route).** For any subspace $\mathcal W\ni\psi$, $\mathrm{cap}(V)\le\mathrm{cap}(P_{\mathcal W}V)$ (since $\langle v,\psi\rangle=\langle P_{\mathcal W}v,\psi\rangle$ and $\lVert P_{\mathcal W}v\rVert\le\lVert v\rVert$). Both natural choices are vacuous:
- $\mathcal W=L^2(\Lambda_k)$ (ignore junk): $\mathbf 1_{\Lambda_k}\ket+^{\otimes n}\propto\psi$, so one state captures everything. **Junk pricing is indispensable**, as the brief says.
- $\mathcal W=\mathrm{Sym}_n$ or a Young-subgroup-invariant space: $P_{\mathrm{Sym}}\delta_x\propto D^n_{\lvert x\rvert}$, again capture $1$ with $M=1$ after projection.
The loss is exactly $\lVert P_{\mathcal W^\perp}v\rVert^2$, i.e. the junk. The genuine dual object is $w\in V^\perp$ with $\lvert\langle w,\psi\rangle\rvert\ge\delta\lVert w\rVert$, and $w$ must carry off-layer mass (to be orthogonal to $\ket+^{\otimes n}$-like terms). The atomic-norm dual (extent) reproduces the known $F\,\Xi(M)$.

**1.5 $U^3$ / inverse theory (Sketch of why it does not apply directly).** Everything is sparse: relevant stabilizer supports have $2^d\ll2^n$ and the target has density $\binom nk2^{-n}$. Dense inverse theorems are vacuous at these densities. What *does* transfer is the "degree" intuition: see §2, where the layer turns out to have affine VC-dimension $k$, the correct sparse substitute.

---

## 2. Polynomial rigidity and sharpened coverage

**Lemma 2.1 (polynomial rigidity; Proved).** For every affine flat $A\subseteq\F_2^n$ of dimension $d$,
$$\lvert A\cap\Lambda_k\rvert\ \le\ D(d)=\sum_{j=0}^k\binom dj .$$
*Proof.* Write $A=a+U$ and let $G$ be a $d\times n$ matrix whose rows are a basis of $U$. It has rank $d$, so there is a set $B$ of $d$ coordinates on which the columns of $G$ are independent. The projection $\pi_B:A\to\F_2^B$ is then a bijection, since it is a translate of the bijection $U\to\F_2^B$. For $x\in A\cap\Lambda_k$ we have $\lvert\pi_B(x)\rvert\le\lvert x\rvert=k$. So $\pi_B$ injects $A\cap\Lambda_k$ into the Hamming ball of radius $k$ in $\F_2^d$. $\square$

This is tight up to lower-order terms ($A=\F_2^{[d]}\times0$ gives $\binom dk$). It improves the paper's $\sqrt{\rho_k}2^{d/2}$ as soon as $d\gtrsim2k\log_2d$. In VC language, $\Lambda_k$ has affine VC-dimension $k$ in the sense that no $d$-flat meets it in more than a radius-$k$ Hamming ball.

**Corollary 2.2 (sharpened coverage; Proved).** For any $M$ stabilizer states on flats $A_1,\dots,A_M$ of dimensions $d_l$,
$$\mathrm{cap}_S(D^n_k)\ \le\ \binom nk^{-1}\Big\lvert\Lambda_k\cap\bigcup_lA_l\Big\rvert\ \le\ \binom nk^{-1}\sum_l\min\big(D(d_l),\sqrt{\rho_k}\,2^{d_l/2}\big).$$
*Proof.* $V\subseteq L^2(\bigcup_lA_l)$, so $\lVert P_V\psi\rVert\le\lVert\mathbf 1_{\cup A_l}\psi\rVert$. Then apply Lemma 2.1 and the paper's rigidity to each flat. $\square$

**Corollary 2.3 (a restricted class beating the record; Proved).** If every term of a $\delta$-approximant of $D^n_k$ has affine dimension $\le d_{\max}$, then
$$M\ \ge\ (1-\delta^2)\binom nk\Big/D(d_{\max})\ =\ \Omega_k\big((n/d_{\max})^k\big).$$
Hence $M\ge n^{2+\epsilon'}$ whenever $d_{\max}\le n^{1-2/k-\epsilon}$:
- $k=3$: all terms of dimension $\le n^{1/3-\epsilon}$ gives $M=\Omega(n^{2+3\epsilon})$;
- $k=5$: all terms of dimension $\le n^{3/5-\epsilon}$ gives $M=\Omega(n^{2+5\epsilon})$;
- $d_{\max}=\mathrm{polylog}(n)$ gives $\tilde\Omega(n^k)$.

This is robust at every $\delta<1$ and needs no conditioning. The previous class (`thm:dimcoverage`) reached only $d_{\max}=O(\log n)$. **Consequence for the program:** a sub-$n^{2+\epsilon}$ approximant of $D^n_3$ (resp. $D^n_5$) must contain terms of dimension $\ge n^{1/3-o(1)}$ (resp. $n^{3/5-o(1)}$) that together cover a constant fraction of the layer, with their off-layer mass (a $1-2^{-\Omega(d)}$ fraction of each) cancelling.

**Remark 2.4 (every zoo adversary is low-dimensional).** The round-21 adversaries are the nested chain, the Fibonacci plane chain (dimension $\le2$), the path basis (dimension $\le1$) and rigid 3-dimensional subspaces. The plane chain, the path basis and rigid subspaces have bounded dimension and fall under Cor 2.3. The nested chain has unbounded dimension, but it is closed on $\Lambda_k$ by the shell decomposition (§5). Kerdock-type clusters live on a common flat, and §3–4 show that on $\Lambda_k$ they buy only a polylogarithmic factor.

---

## 3. Point capture of common-support clusters (a Nikolskii inequality)

Fix a $d$-flat $A$, identified with $\F_2^d$. A **cluster** is a family of $N$ stabilizer states supported exactly on $A$, $s_j=2^{-d/2}\omega_j$ with $\omega_j=i^{\ell_j}(-1)^{q_j}$. For $V=\mathrm{span}(s_j)$ and $x\in A$,
$$c_V(x)=2^{-d}\,\sup_{w\in\mathrm{span}(\omega_j)}\frac{\lvert w(x)\rvert^2}{\mathbb E_{y\in A}\lvert w(y)\rvert^2}.$$
So a point-capture bound $c_V\le CN^a2^{-d}$ is exactly a **Nikolskii inequality** $\lVert w\rVert_\infty^2\le CN^a\lVert w\rVert_{L^2}^2$ for $N$-term sums of quadratic ($\Z_4$) phases. For characters it holds with $a=1$ (orthogonality). For quadratic phases $a=2$ is forced: $\tfrac12(1+(-1)^{1+(1+y_1)(1+y_2)})=\delta_0$ on $\F_2^2$ gives ratio $4=N^2$, and its tensor powers give $N^2$ for every $N=2^t$.

**Lemma 3.1 (Warning point capture for phase groups; Proved).** Suppose $\{\omega_j\}$ is a group $\Gamma$ under pointwise multiplication (it contains $1$; the $\omega_j$ are $\mu_4$-valued Clifford phases), with $\lvert\Gamma\rvert=N$. Then
$$c_V(x)\ \le\ N^2\,2^{-d}\qquad\text{for every }x\in A.$$
*Proof.*
1. **Span = functions of the fibres.** Each $y$ defines a character $\chi_y:\omega\mapsto\omega(y)$ of $\Gamma$. By Fourier analysis on $\widehat\Gamma$, $\mathrm{span}(\Gamma)$ is exactly the set of functions of $\chi_y$. So $V$ is the space of functions constant on the fibres $Z_c=\{y:\chi_y=c\}$, and $c_V(x)=1/\lvert Z_{\chi_x}\rvert$.
2. **Group structure.** $\omega^4=1$, so $\Gamma\cong\Z_2^a\times\Z_4^b$ with $a+2b=\log_2N$.
3. **Degrees of the fibre equations.** Fix generators. For an order-2 generator $(-1)^{q}$ (with $\ell$ even), the fibre condition is one equation of degree $\le2$. For an order-4 generator $i^{\ell(y)}(-1)^{q(y)}$, the exponent $\ell(y)+2q(y)\bmod4$ has low bit $\sum_ia_iy_i\bmod2$ (degree 1), and high bit $\sum_i\lfloor a_i/2\rfloor y_i+\sum_{i<j,\ a_i,a_j\text{ odd}}y_iy_j+q(y)\bmod2$ (degree 2). So each fibre is the common zero set of polynomials of total degree $\le2a+3b\le2\log_2N$.
4. **Warning's second theorem.** A nonempty common zero set of polynomials over $\F_2$ in $d$ variables with degree sum $\Delta$ has at least $2^{d-\Delta}$ points. So $\lvert Z_c\rvert\ge2^{d}/N^2$. $\square$

This is sharp (the $\delta_0$ gadget above). It covers the Kerdock and Delsarte–Goethals groups, and it needs no R5 hypothesis. Route 42 Thm 18.2 (refereed Correct by route 70) gives $c_V\le4N^22^{-d}$ for common-support clusters that are **post-R5** (no two pieces share a nonzero-$X$ stabilizer with equal sign), groups or not.

**Conjecture 3.2 (common-support Nikolskii).** For *every* set of $N$ Clifford phases on $\F_2^d$, $\lVert w\rVert_\infty^2\le CN^2\lVert w\rVert_2^2$ on their span. Only some polynomial $N^{a}$ is needed below.
*Evidence (Sketch):*
- A pair sharing a stabilizer $P=X^hZ^b$ with equal sign lies in the $+1$ eigenspace of $P$. Projecting $\delta_x$ there halves its norm$^2$ and turns it into a point of the quotient $A/\langle h\rangle$ of dimension $d-1$, so an $N^22^{-d}$ induction is self-consistent under R5 quotients. The difficulty is only that different subfamilies share different stabilizers.
- The path-type family $\omega_j=\prod_{i<j}(-1)^{y_{2i-1}y_{2i}}$ has Kac–Murdock–Szegő Gram matrix ($\rho=\tfrac12$), which is well conditioned, so $a=1$ there.

I did not find a counterexample.

---

## 4. On $\Lambda_k$, coherent amplification on a common flat is polylogarithmic

**Lemma 4.1 (layer capture from point capture; Proved).** Let $V\subseteq L^2(A)$ with $\dim A=d$ and $\sup_{x\in A}c_V(x)\le\gamma$. Then
$$\binom nk\,\mathrm{cap}(V)=\lVert P_V\mathbf 1_{L_A}\rVert^2\ \le\ \min\big(\lvert L_A\rvert,\ \gamma\lvert L_A\rvert^2\big)\ \le\ \min\big(D(d),\ \gamma D(d)^2\big).$$
*Proof.* $P_V\psi=P_V\mathbf 1_A\psi$. Bound $\lVert P_V\mathbf 1_{L_A}\rVert\le\sum_{x\in L_A}\lVert P_V\delta_x\rVert\le\lvert L_A\rvert\sqrt\gamma$, and trivially $\lVert P_V\mathbf 1_{L_A}\rVert^2\le\lvert L_A\rvert$. Then apply Lemma 2.1. $\square$

The triangle inequality over $L_A$ is lossy in general. It is harmless here only because Lemma 2.1 makes $\lvert L_A\rvert$ polynomial in $d$.

**Theorem 4.2 (cluster amplification is polylog; Proved for phase groups, and for post-R5 clusters given route 42 Thm 18.2).** Let $V$ be spanned by a cluster of $N$ states on one $d$-flat, with $c_V\le C_0N^22^{-d}$ ($C_0=1$ for groups by Lemma 3.1; $C_0=4$ post-R5). Let $d_k$ be the least integer with $(d+1)^{2k}\le2^{d/2}$ for all $d\ge d_k$ (so $d_k=O(k\log k)$). Then
$$\binom nk\,\mathrm{cap}(V)\ \le\ g_k(N):=\big(\max(d_k,\ 4\log_2(N+1)+2\log_2C_0)+1\big)^k=O_k\big(\log^k(N+1)\big).$$
In units of the fidelity, $\mathrm{cap}(V)\le\rho_k^{-1}g_k(N)\,F(D^n_k)$. Compare $N^2F$ for Kerdock-dual clusters on flat targets (round 21).
*Proof.* Put $T=\max(d_k,4\log_2(N+1)+2\log_2C_0)$.
- If $d\le T$: by Lemma 4.1 the capture is $\le D(d)\le(d+1)^k\le(T+1)^k$.
- If $d>T$: by Lemma 4.1 the capture is $\le C_0N^2D(d)^22^{-d}\le C_0N^2(d+1)^{2k}2^{-d}\le C_0N^22^{-d/2}<C_0N^2\,2^{-2\log_2(N+1)-\log_2C_0}<1$. $\square$

*Mechanism.* Quadratic amplification needs the flat to be small, $2^d\lesssim N^2$. A small flat holds only $D(d)=O(\log^kN)$ layer points, so there is nothing to amplify. On a flat target (round 21) the analogous count is $\lvert A\cap T\rvert\approx2^{d}$, which is why $N^2$ survives there. **The "partial Gauss sum over coset $\cap$ support" that round 21 needed is not needed on the layer: the trivial bound suffices, because coset $\cap$ layer is polynomially small.**

**Theorem 4.3 (a class containing Kerdock-type clusters; Proved modulo the post-R5 citation).** Let $S$ be $M$ stabilizer states, and split them into overlap components $K_1,\dots,K_t$ (two states are adjacent iff their supports meet). Suppose each component is one of the following:
- (a) a cluster on one common flat that is a phase group, or post-R5;
- (b) a component all of whose terms have dimension $\le d_{\max}$;
- (c) a component of size $\le2$.

Then
$$\binom nk\,\mathrm{cap}_S(D^n_k)\ \le\ \sum_{(a)}g_k(N_i)+\sum_{(b)}N_iD(d_{\max})+\sum_{(c)}\frac{2\rho_k}{1-2^{-1/2}} .$$
In particular a $\delta$-approximant in this class has
$$M\ \ge\ (1-\delta^2)\binom nk\Big/\max\big(g_k(M),D(d_{\max}),7\rho_k\big),$$
which is $\Omega_k(n^k/\log^kn)$ when $d_{\max}=O(\log n)$.
*Proof.* The unions of supports of different components are disjoint, so $V=\bigoplus_iV_i$ is an orthogonal sum and $\mathrm{cap}=\sum_i\mathrm{cap}(V_i)$. Bound each type as follows.
- (a): Theorem 4.2.
- (b): Cor 2.2 restricted to the component.
- (c): the paper's $\lambda_{\min}\ge1-2^{-1/2}$, which gives $\mathrm{cap}(V_i)\le N_iF/\lambda_{\min}$.

For the final bound, use $M\le\binom nk$ (WLOG), so $\log M\le k\log_2n$. $\square$

*Scope.* This class strictly contains the known ones (disjoint supports; components of size $\le2$; dimension $O(1)$). It also contains arbitrarily ill-conditioned common-support families (Delsarte–Goethals groups have singular-looking Grams), so it is **conditioning-free**.

---

## 5. Beyond one flat: shells, algebras, and where it stops

**Lemma 5.1 (refinement principle; Proved).** Let $E_1,\dots,E_p$ be pairwise disjoint flats such that every support $A_l$ in a component is a union of some of the $E_i$. Then $V\subseteq\bigoplus_iV_i$ with $V_i:=\mathrm{span}\{s_l\vert_{E_i}\}$, and $s_l\vert_{E_i}$ is a (rescaled) stabilizer state on $E_i$ or zero. Hence
$$\mathrm{cap}(V)\le\sum_i\mathrm{cap}(V_i).$$
*Proof.* $V\subseteq\bigoplus_iV_i$ holds termwise. The capture is monotone under inclusion, and the $V_i$ are mutually orthogonal. The restriction of a quadratic phase on $A$ to a subflat is a quadratic phase on the subflat. $\square$

**Corollary 5.2 (nested chains; Proved).** Take a chain $A_1\subset A_2\subset\dots\subset A_t$ of flats with codimension-one steps, and any states $s_l$ on $A_{j(l)}$ whose phases, restricted to each shell $E_j=A_j\setminus A_{j-1}$ (a flat), form a phase group or a post-R5 family. Then
$$\binom nk\,\mathrm{cap}\le\sum_jg_k(N)\le t\,g_k(N).$$
This holds whatever the conditioning. It covers the round-21 nested-chain counterexample, where the phases are linear, so their restrictions to a shell are characters: orthogonal or duplicate, and $c\le N2^{-\dim E_j}$.

**Proposition 5.3 (linear–quadratic algebra families; Proved).** Suppose all states of a component lie in a hull flat $H$ ($\dim H=h$). Suppose every support is a fibre of a fixed linear map $\lambda:H\to\F_2^{\lambda_0}$, and every phase extends to $H$ inside a phase group $\Gamma$. Then $V$ consists of functions of the fibres of $(\lambda,\chi_\cdot)$, and by Warning $c_V\le2^{\lambda_0}\lvert\Gamma\rvert^22^{-h}$. So
$$\binom nk\,\mathrm{cap}\le\min\big(D(h),\ 2^{\lambda_0}\lvert\Gamma\rvert^2D(h)^22^{-h}\big),$$
which is polylog in $2^{\lambda_0}\lvert\Gamma\rvert$.
*Proof.* As in Lemma 3.1, adding $\lambda_0$ linear equations of degree 1. $\square$

**Lemma 5.4 (far clusters decouple; Proved).** Let $V_A$ and $V_B$ be clusters on flats $A$ and $B$ with $c_{V_B}\le C_0N_B^22^{-\dim B}$. If $A\cap B$ has codimension $\ge2\log_2N_B+\log_2C_0+2$ in $B$, then every unit $u\in V_B$ has $\lVert P_{V_A}u\rVert^2\le\tfrac14$.
*Proof.* $\lVert P_{V_A}u\rVert^2\le\lVert\mathbf 1_Au\rVert^2\le\lvert A\cap B\rvert\sup_xc_{V_B}(x)\le2^{\dim B-\mathrm{codim}}\,C_0N_B^22^{-\dim B}\le\tfrac14$. $\square$

Two decoupled clusters cost at most a factor $2$ (Friedrichs, as in 1.2). For *many* clusters, pairwise decoupling does not give joint decoupling without Gershgorin-type losses. This is the round-21 multi-cluster problem.

**Proposition 5.5 ($s$ near clusters; Proved).** Let a component consist of phase-group clusters $\Gamma_1,\dots,\Gamma_s$ (orders $N_i$) on flats $A_i$ inside a hull $H$ of dimension $h$. Put $U_0=\bigcap_i\vec A_i$ (directions) and $e=\dim U_0$. Then
$$\binom nk\,\mathrm{cap}\ \le\ \min\Big(D(h),\ \big(\textstyle\prod_iN_i\big)^2D(h)^2\,2^{-e}\Big).$$
*Proof.* Each $A_i$ is a union of cosets $E$ of $U_0$. On each $E$ the restricted phases lie in the group generated by the $\Gamma_i\vert_E$, which has order $\le\prod N_i$ (restriction is a homomorphism). Apply Lemma 3.1 on $E$, Lemma 5.1 across cosets, and $\sum_E\lvert E\cap\Lambda_k\rvert^2\le(\sum_E\lvert E\cap\Lambda_k\rvert)^2\le D(h)^2$. $\square$

So a component is harmless (polylog in $\prod N_i$) whenever its flats are *near-equal*, i.e. $h-e=O(\log\prod N_i)$. Together with Lemma 5.4, the bad configurations for a bounded number of clusters are **intermediate** ones: some pairs intersect in codimension between $\approx2\log N$ and $\approx h-2\log\prod N$. These are exactly round 21's drifting chains.

**Where it stops (Sketch).** Each of these closes a component by one of two routes:
- it exhibits a *small algebra* (polynomially many fibres with a Warning floor), or
- it partitions the support into flats that each carry a cluster.

The residual is a component whose supports $A_l$ are high-dimensional flats in general position. Then:
- the Boolean algebra they generate has exponentially many atoms, and the atoms are not flats;
- the linear map $\lambda$ has $\lambda_0\approx\sum_l\operatorname{codim}_HA_l$, which is not $O(\log N)$;
- the phase group generated is exponential.

Coherence across such flats is exactly round 21's "heavy-overlap chains of unbounded branching" and the open CCP. By Cor 2.3, on $\Lambda_3$ the relevant flats have dimension $\ge n^{1/3-o(1)}$, and on $\Lambda_5$ dimension $\ge n^{3/5-o(1)}$.

---

## 6. Conditional: pointwise CCP would finish the high-dimensional part

**(PCCP$_a$)** (pointwise form of round 21's CCP; **Conjecture**): if $N$ stabilizer states all have dimension $\ge d$, then $c_V(x)\le CN^a2^{-d}$ for every $x$.

**Proposition 6.1 (Proved, conditional on PCCP$_a$).** If all $M$ terms have dimension $\ge d$, then $\mathrm{cap}\le C\binom nkM^a2^{-d}$. So under PCCP$_a$, families whose terms all have dimension $\ge(k+a)\log_2n+\log_2C+2$ capture $o(1)$.
*Proof.* Lemma 4.1 with $L=\Lambda_k\cap U$ and $\lvert L\rvert\le\binom nk$. $\square$

**Proposition 6.2 (gap version; Proved, conditional on PCCP$_a$).** Split the terms into low (dimension $\le\ell$) and high (dimension $\ge h$). Suppose
$$C M^a2^{-h}\cdot M2^{\ell}\le\tfrac14\qquad\text{and}\qquad h\ge(k+a)\log_2n+\log_2C+3.$$
Then
$$\mathrm{cap}\le4\Big(\binom nk^{-1}M D(\ell)+C\binom nkM^a2^{-h}\Big).$$
*Proof.* For a unit $u\in V_{\rm hi}$: $\lVert P_{V_{\rm lo}}u\rVert^2\le\lVert\mathbf 1_{U_{\rm lo}}u\rVert^2\le\lvert U_{\rm lo}\rvert\sup_xc_{V_{\rm hi}}(x)\le M2^\ell CM^a2^{-h}\le\tfrac14$. So the cosine between $V_{\rm lo}$ and $V_{\rm hi}$ is $\le\tfrac12$. Now apply the Friedrichs argument of 1.2, then Cor 2.2 and Prop 6.1. $\square$

So under PCCP the whole problem reduces to an **empty dimension window** $(\ell,\ell+(a+1)\log_2M+O(1))$ with $\ell\le n^{1-2/k-\epsilon}$. By pigeonhole this exists only if $M\lesssim n^{1-2/k}/\log n$, far below $n^2$. **The window problem is the same wall as round 21's Thm 32.1 / Conj 32.2 (geometric runaway when windows are absorbed).**

The layer helps in one respect: the admissible window positions range over $[(k+a)\log n,\ n^{1-2/k-\epsilon}]$, a polynomially long range rather than $O(\log n)$. A multi-scale version with *additive* rather than multiplicative losses per scale would therefore suffice. I could not obtain one: Friedrichs constants compound.

---

## 7. Remarks

**7.1 What the layer contributes, abstractly.** Everything in §2–5 uses only the growth function $\phi_L(d)=\max_{\dim A=d}\lvert A\cap L\rvert$ of the target support $L$. For $L=\Lambda_k$, $\phi_L(d)\le D(d)=O(d^k)$. The same theorems hold verbatim for any target $\mathbf 1_L/\sqrt{\lvert L\rvert}$ with polynomial $\phi_L$ (bounded affine VC-dimension); only the amplification bound $g$ changes, to $\phi_L(O(\log N))$. For the magic state ($\phi=2^d$, full support) all of this is vacuous. So the transfer via Dicke states is exactly what makes the rigidity available.

**7.2 Mod 4 and Lucas.** Symmetric phase groups on symmetric flats have fibres that are unions of classes $\lvert x\rvert\bmod4$: the high bit of $\lvert x\rvert\bmod4$ is $e_2(x)\bmod2$, by Lucas. So such a fibre containing $\Lambda_k$ has size $\ge2^{n-3}$ and captures $\le8\binom nk2^{-n}$. This is the round-15 mod-4 wall in the fibre language. Any amplification must be asymmetric *and* on small flats, and Theorem 4.2 caps it there.

**7.3 Conjecture 7.3 (near-linear capture).** $\mathrm{cap}_M(D^n_k)\le C_kM\log^k(M+1)\,F(D^n_k)$ for all $M$. Evidence:
- proved on the class of Theorem 4.3, on nested chains, and on near-equal multi-clusters;
- every zoo adversary known to me falls in a proved class.

It would give $\chi_\delta(D^n_k)=\tilde\Omega(n^k)$, i.e. $\chi(T^{\otimes m})=\tilde\Omega(m^3)$ from $k=3$.

---

## Hand-back

**Main results.**
1. **Proved** — Lemma 2.1, polynomial rigidity: $\lvert A\cap\Lambda_k\rvert\le\binom{d}{\le k}$ (information-set projection).
2. **Proved** — Cor 2.2/2.3, sharpened coverage. Approximants with all terms of dimension $\le d_{\max}$ need $M\ge(1-\delta^2)\binom nk/\binom{d_{\max}}{\le k}$. This beats the record for $d_{\max}\le n^{1-2/k-\epsilon}$: $n^{1/3-\epsilon}$ at $k=3$, and **$n^{3/5-\epsilon}$ at $k=5$**. Previously only $O(\log n)$ was covered.
3. **Proved** — Lemma 3.1, Warning point capture: a phase group of order $N$ on a $d$-flat has point capture $\le N^22^{-d}$ (sharp), with no R5 hypothesis.
4. **Proved** (groups; post-R5 via refereed route 42 Thm 18.2) — Theorem 4.2: on $\Lambda_k$ a common-flat cluster of $N$ states captures $\le O_k(\log^k N)\binom nk^{-1}$, i.e. $O(\log^kN)\cdot F$. **Coherent (Kerdock-type) amplification on a common support does not happen on the layer**, because quadratic amplification needs $2^d\lesssim N^2$ and such flats hold only polylog layer points.
5. **Proved** — Theorem 4.3: every $\delta$-approximant whose overlap components are group/post-R5 clusters, low-dimensional components or pairs has $M=\Omega_k(n^k/\log^kn)$. The class is conditioning-free and strictly larger than the known ones.
6. **Proved** — §5: nested chains (shell decomposition), linear–quadratic algebra families, two far clusters (decoupling), and $s$ near-equal clusters are all polylog.
7. **Proved conditional on pointwise CCP** — Prop 6.1/6.2: high-dimensional-only families capture $o(1)$, and the whole problem reduces to an empty dimension window. This is the same window wall as round 21.
8. **Refuted as routes** — §1: layer-restricted and symmetric-projection dual certificates (one state already captures after projection), Schur–Weyl trace counting, dense $U^3$ inverse theory, and Fourier-frame coverage (only $O(\log n)$-dimensional terms).
9. **Conjecture** — Conj 3.2 (common-support Nikolskii, exponent 2 for all phase sets) and Conj 7.3 ($\mathrm{cap}_M\le C M\log^kM\cdot F$).

**Best exponent.** Unconditionally on the full class: none beyond the known ones. On restricted classes: $a=1+o(1)$ (i.e. $\tilde\Omega(n^k)$) for Theorem 4.3's class. For the dimension-restricted class, $\beta=k(1-\theta)$ when all terms have dimension $\le n^\theta$ ($\beta>2$ iff $\theta<1-2/k$).

**Next step.** The whole residual is **cross-flat coherence among terms of dimension $\ge n^{1-2/k-o(1)}$ whose flats meet in intermediate codimension (drifting chains / general position)**. The Gauss-sum part of round 21's missing ingredient is *not* needed on the layer (trivial bounds suffice via rigidity). Two concrete targets:
- (i) a multi-scale decoupling with *additive* losses. The layer offers a polynomially long range of admissible windows $[(k+a)\log n,\ n^{1-2/k}]$, so any per-scale loss of $1+O(1/\log n)$ would suffice.
- (ii) Prop 5.5 for drifting chains: bound the capture of a chain of phase-group clusters $A_1,A_2,\dots$ with consecutive intersections of codimension $\approx2\log N$, using rigidity on the union.

**Needs from other routes.**
- **02 (zoo):** is there *any* adversary on $\Lambda_3$ or $\Lambda_5$ that is not in Theorem 4.3's class, or not low-dimensional? In particular a high-dimensional drifting chain with layer-coherent junk cancellation. That is the only place a counterexample to Conj 7.3 can live.
- **01 (experiment):** for the best capturing sets found, report the overlap components, their flat dimensions and whether they are single-flat clusters. By Theorem 4.3, any measured $a$ noticeably above $1$ must come from multi-flat components.
- **03 (cluster):** Conj 3.2 (Nikolskii for arbitrary phase sets) would remove the group/post-R5 hypothesis from Theorem 4.2. Lemma 4.1 + Lemma 2.1 convert any polynomial point-capture bound into polylog layer amplification.
