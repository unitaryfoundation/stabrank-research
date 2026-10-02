# 12: Consolidated refereed results of round 23 (robust capture bounds for $D^n_k$)

**Status (2026-09-27): complete.** Sections 1–7 and Hand-back written. No new error found in refereed items; all referee fixes applied; two minor notes (16/15 condition is $\rho(\Lambda_3)<30$; 04 Lemma 3.1 group structure) in the Hand-back.

This file rewrites, with complete proofs and all referee fixes applied, the refereed results of routes 02, 03, 04 and 05 (referees 06, 07, 09). It is meant to be self-contained and paper-ready.

**Labels.**
- **[Ref]**: refereed Correct (referee named); proof rewritten here.
- **[Ref+fix]**: refereed; the statement is corrected as the referee required, and the corrected form is proved here.
- **[Coord]**: verified by the round coordinator only, not by a referee agent; full proof given here.
- **[New]**: first written here, or extended here beyond what was refereed. Not refereed.
- **Conjecture**, **Open**: as usual.

No result below is a bound for *all* approximants, except where it says so (§2 coverage, §5 identities). Everything else is a **class theorem**, and class theorems do not feed the transfer to $\ket T$ (§1.6).

---

## 1. Setup

### 1.1 Stabilizer states and Clifford phases

A (unit) stabilizer state is $s=2^{-d/2}\omega\mathbf 1_A$, where $A\subseteq\mathbb F_2^n$ is affine of dimension $d$ (the support) and $\omega=c\,i^{\ell(x)}(-1)^{q(x)}$ on $A$, with $\lvert c\rvert=1$, $\ell(x)=\sum_i\alpha_ix_i$ ($\alpha_i\in\mathbb Z_4$, $x_i\in\{0,1\}$ lifted to $\mathbb Z$) and $q$ an $\mathbb F_2$-quadratic form. Such a unimodular $\omega$ is a **Clifford phase** on $A$.

**Fact 1.1 (intrinsic coordinates) [Ref: 06 §1, 09 §4].** Let $W=x_0+U\subseteq A$ be a subflat with affine coordinates $y\in\mathbb F_2^s$, $x=x_0\oplus\bigoplus_jy_jg_j$. Then $\omega\vert_W$, written in $y$, is again of the form $c'i^{\ell'(y)}(-1)^{q'(y)}$. Clifford phases on a flat form a group under pointwise products and conjugation.

*Proof.* For bits, $u\oplus v=u+v-2uv$ over $\mathbb Z$, so for $u,v\in\mathbb F_2^n$ (lifted to $0/1$ vectors) $\ell(u\oplus v)=\ell(u)+\ell(v)-2\sum_i\alpha_iu_iv_i$, and $i^{-2m}=(-1)^m$ depends only on $m\bmod2$. Iterating over the summands of $x_0\oplus\bigoplus_jy_jg_j$ gives $i^{\ell(x)}=i^{\ell(x_0)+\sum_jy_j\ell(g_j)}(-1)^{\beta(y)}$ with $\beta$ an $\mathbb F_2$-quadratic polynomial in $y$ (each correction is a product of two $\mathbb F_2$-affine functions of $y$). And $q$ composed with an affine map is quadratic. Products and conjugates: $\mathbb Z_4$-linear forms add, quadratics add. $\square$

For $h$ in the direction space of a flat $W$ and a phase $r$ on $W$ put $D_hr(y)=r(y+h)\overline{r(y)}$.

**Lemma 1.2 (autocorrelation) [Ref: (a)–(c) are referee 06 §2; (d) New, one line].** Let $r$ be a Clifford phase on a flat $W$ of dimension $s$, with direction space $\vec W$.
- (a) Each $D_hr$ is a constant times a $\pm1$ character of $W$.
- (b) $R=\{h\in\vec W:D_hr\text{ constant}\}$ is a subspace, and writing $D_hr\equiv c_h$ on $R$, $h\mapsto c_h$ is a homomorphism $R\to\{\pm1\}$.
- (c) $\lvert\mathbb E_{y\in W}r(y)\rvert^2=2^{-s}\sum_{h\in R}c_h$, which is $2^{-s}\lvert R\rvert$ if $c\equiv1$ on $R$ and $0$ otherwise.
- (d) If $r$ is not constant, then $\lvert\mathbb E_Wr\rvert^2\le\tfrac12$.

*Proof.* (a) In intrinsic coordinates (Fact 1.1), with $\ell(y)=\sum_i\alpha_iy_i$: for one coordinate $\alpha((y\oplus h)-y)=\alpha h-2\alpha hy$, so $i^{\ell(y\oplus h)-\ell(y)}=i^{\ell(h)}(-1)^{\sum_i\alpha_ih_iy_i}$; and $q(y+h)-q(y)$ is affine in $y$. (b) The cocycle identity $D_{h+h'}r(y)=D_hr(y+h')\,D_{h'}r(y)$ shows $R$ is closed under addition and $c_{h+h'}=c_hc_{h'}$; $D_0r=1$ and $h+h=0$ give $c_h^2=1$. (c) $\lvert\mathbb E r\rvert^2=\mathbb E_{y,y'}r(y')\overline{r(y)}=\mathbb E_h\mathbb E_yD_hr(y)$. For $h\notin R$, $D_hr$ is a constant times a nontrivial character, whose mean is $0$. (d) If $R=\vec W$ and $c\equiv1$, then $r(y+h)=r(y)$ for all $h$, so $r$ is constant. Otherwise either $c\not\equiv1$ (value $0$) or $\lvert R\rvert\le2^{s-1}$. $\square$

Consequence: for $s_i=2^{-s/2}\omega_i\mathbf 1_W$, $s_j=2^{-s/2}\omega_j\mathbf 1_W$ with common support, $\langle s_i,s_j\rangle=\mathbb E_W\overline{\omega_i}\omega_j$ has modulus $0$ or $2^{-(s-\dim R)/2}$, where $R$ is computed for $r=\overline{\omega_i}\omega_j$. We call $\dim R$ the **relative radical** of the pair.

**Definition (post-R5).** A family of states on a common flat $W$ is **post-R5** if for every pair the relative phase $r=\overline{\omega_i}\omega_j$ has no nonzero period: there is no $h\ne0$ with $D_hr\equiv1$. (Equivalently: no two members share a stabilizer $X^hZ^b$, $h\ne0$, with equal sign.) On the layer this is a **hypothesis on the approximant**, not a reduction (06 §2).

By Lemma 1.2(b,c), post-R5 means $\ker c=0$, so $\lvert R\rvert\le2$ and $\lvert\langle s_i,s_j\rangle\rvert\in\{0,2^{-s/2}\}$ (relative radical effectively $0$).

### 1.2 Capture

For a subspace $V$ and a target $\psi$, $\mathrm{cap}(V)=\lVert P_V\psi\rVert^2=\sup_{0\ne v\in V}\lvert\langle v,\psi\rangle\rvert^2/\lVert v\rVert^2$. For a family $S$ of stabilizer states, $\mathrm{cap}_S=\mathrm{cap}(\mathrm{span}\,S)$, and $\mathrm{cap}_M=\max_{\lvert S\rvert=M}\mathrm{cap}_S$. Then (paper, `thm:capture`)
$$\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}.$$
**Class bounds.** If a class $\mathcal K$ of families satisfies $\mathrm{cap}_S<1-\delta^2$ for all $S\in\mathcal K$ with $\lvert S\rvert=M$, then no $\delta$-approximant with $M$ terms has its term set in $\mathcal K$: its span contains a vector within $\delta$ of $\psi$, so $\lVert P_V\psi\rVert^2\ge1-\delta^2$.

The **point capture** of $V$ at $x$ is $c_V(x)=\lVert P_V\delta_x\rVert^2=\sup_{0\ne v\in V}\lvert v(x)\rvert^2/\lVert v\rVert^2$. It is monotone in $V$, and invariant under multiplying $V$ by a unimodular function.

### 1.3 Flat targets

For $L\subseteq\mathbb F_2^n$ put $u_L=\lvert L\rvert^{-1/2}\mathbf 1_L$ and $\rho(L)=\max_A\lvert A\cap L\rvert^22^{-\dim A}$ over affine $A$. Then $F(u_L)=\rho(L)/\lvert L\rvert$ (paper, `lem:flatF`).

**Lemma 1.3 (restriction property) [Ref: 09 §1 remark (b)].** For a stabilizer state $\tau$ on a flat $B$ of dimension $m$, and every $L'\subseteq L$,
$$\big\lvert\langle\tau,\lvert L\rvert^{-1/2}\mathbf 1_{L'}\rangle\big\rvert^2\ \le\ \lvert B\cap L\rvert^2\,2^{-m}/\lvert L\rvert\ \le\ F(u_L).$$
*Proof.* $\lvert\sum_{x\in B\cap L'}\tau(x)\rvert\le2^{-m/2}\lvert B\cap L'\rvert\le2^{-m/2}\lvert B\cap L\rvert$, then the definition of $\rho$. $\square$

This is the **only** property of the target used in §4. It fails for targets with signs, where restricting can increase an overlap; this is exactly where the layer differs from the flat targets of round 21 with Gauss-sum overlaps.

### 1.4 The Dicke layer

$\Lambda_k=\{x:\lvert x\rvert=k\}$, $N=\binom nk$, $\psi=D^n_k=N^{-1/2}\mathbf 1_{\Lambda_k}$, $\rho_k=\rho(\Lambda_k)$ (non-decreasing in $n$), $F=F(D^n_k)=\rho_k/N=\Theta_k(n^{-k})$. Put
$$D(d):=\binom{d}{\le k}=\sum_{j=0}^k\binom dj\ \le\ (d+1)^k,$$
and let $d_k$ be the least integer with $(d+1)^{2k}\le2^{d/2}$ for all $d\ge d_k$ ($d_k=O(k\log k)$). Always $\rho_k\ge1$ (a point is a $0$-flat), and $\rho_k\le\max_dD(d)^22^{-d}=O_k(1)$ by Lemma 2.1 below. For any $\delta$-approximation question we may assume $M<N$, since the point states give $\chi(D^n_k)\le N$; then $\log_2M<k\log_2n$.

Reference values (parity subcube $A_m=\{x\subseteq[m],\ \lvert x\rvert\text{ odd}\}$, $\dim A_m=m-1$): $\binom{10}3^2/2^9=28.125$ at $k=3$, $\binom{17}5^2/2^{16}\approx584.3$ at $k=5$. Parity subcubes are known to be extremal only for $n\le8$ (brief). **Conjecture 1.4 (route 02, Conj 0.1):** $\rho(\Lambda_3)=28.125$ and $\rho(\Lambda_5)=6188^2/2^{16}$ for all $n$.

### 1.5 The program

A bound $\mathrm{cap}_M(D^n_k)\le CM^aF$ for all $M$ gives $\chi_\delta(D^n_k)\ge((1-\delta^2)/(CF))^{1/a}=\Omega_k(n^{k/a})$ at every constant $\delta$, hence also at $\delta=n^{-O(1)}$ ($\chi_\delta$ is non-increasing in $\delta$).

### 1.6 The transfer (paper, `prop:transfer`, `cor:beta2`)

$\chi_\delta(\ket T^{\otimes m})\ge\chi_{\delta+\epsilon}(\psi)$ whenever $m\ge\tau_\epsilon(\psi)$, the $T$-count to accuracy $\epsilon$; and $\tau_\epsilon(D^n_k)=O(kn\log(kn/\epsilon))$. Hence $\chi_{n^{-C}}(D^n_k)=\Omega(n^\beta)$ for one fixed $k$ gives $\chi(\ket T^{\otimes m})=\tilde\Omega(m^\beta/k^\beta)$ for the **exact** rank, and any $\beta>2$ beats the record $\tilde\Omega(m^2)$ (Mehraban–Tahmasbi). The transfer quantifies over **all** approximants: an approximant of $D^n_k$ obtained from a decomposition of $\ket T^{\otimes m}$ by teleportation can have terms of any dimension and any overlap pattern. So none of the class theorems of §§2–5 transfers.

---

## 2. Polynomial rigidity and coverage (valid for all approximants)

**Lemma 2.1 (polynomial rigidity) [Coord; found independently by routes 04 (Lemma 2.1) and 05 (Lemma 1.1)].** For every affine flat $A\subseteq\mathbb F_2^n$ of dimension $d$,
$$\lvert A\cap\Lambda_k\rvert\ \le\ D(d)=\binom d{\le k}.$$
More generally $\lvert A\cap\{\lvert x\rvert\le w\}\rvert\le\binom d{\le w}$.

*Proof.* Write $A=a+U$ and pick a basis of $U$ as rows of a $d\times n$ matrix of rank $d$. There is a set $B$ of $d$ coordinates on which its columns are independent, so the coordinate projection $\pi_B:U\to\mathbb F_2^B$ is a bijection, and so is its translate $\pi_B:A\to\mathbb F_2^B$. For $x\in A$ with $\lvert x\rvert\le w$ we have $\lvert\pi_B(x)\rvert\le w$. So $\pi_B$ injects $A\cap\{\lvert x\rvert\le w\}$ into the Hamming ball of radius $w$ in $\mathbb F_2^d$. $\square$

Tight to leading order: $A=\mathbb F_2^{[d]}\times0$ meets $\Lambda_k$ in $\binom dk$ points. It beats the rigidity bound $\sqrt{\rho_k}2^{d/2}$ (definition of $\rho_k$) once $d\gtrsim2k\log_2d$ (at $k=5$ the crossing is near $d=18$), and exponentially for large $d$.

**Corollary 2.2 (coverage) [Coord].** For any stabilizer states $s_1,\dots,s_M$ on flats $A_l$ of dimensions $d_l$, with $U=\bigcup_lA_l$,
$$\mathrm{cap}_S(D^n_k)\ \le\ \frac{\lvert\Lambda_k\cap U\rvert}N\ \le\ \frac1N\sum_{l=1}^M\min\big(D(d_l),\ \sqrt{\rho_k}\,2^{d_l/2}\big).$$
*Proof.* $V=\mathrm{span}\,S\subseteq L^2(U)$, so $\lvert\langle v,\psi\rangle\rvert=\lvert\langle v,\mathbf 1_U\psi\rangle\rvert\le\lVert v\rVert\,\lVert\mathbf 1_U\psi\rVert$ and $\lVert\mathbf 1_U\psi\rVert^2=\lvert\Lambda_k\cap U\rvert/N$. Then a union bound, Lemma 2.1 and the definition of $\rho_k$. $\square$

No conditioning, overlap or phase hypothesis enters. The same argument gives, for any $x$ supported in $U$: $\lvert\langle\psi,x\rangle\rvert\le\lVert x\rVert\sqrt{\lvert\Lambda_k\cap U\rvert/N}$ (used in §5 as (F2)).

**Corollary 2.3 (dimension-restricted class) [Coord].** If every term of a $\delta$-approximant of $D^n_k$ has affine dimension $\le d_{\max}$, then
$$M\ \ge\ (1-\delta^2)\,N\big/D(d_{\max})\ \ge\ (1-\delta^2)\Big(\frac{n}{k(d_{\max}+1)}\Big)^k .$$
In particular, for $k\ge3$ and $d_{\max}+1\le n^{1-2/k-\epsilon}$: $M\ge(1-\delta^2)k^{-k}n^{2+k\epsilon}$. That is
- $k=3$: all terms of dimension $<n^{1/3-\epsilon}$ force $M=\Omega(n^{2+3\epsilon})$;
- $k=5$: all terms of dimension $<n^{3/5-\epsilon}$ force $M=\Omega(n^{2+5\epsilon})$;
- $d_{\max}=\mathrm{polylog}(n)$ forces $\tilde\Omega(n^k)$.

*Proof.* Cor 2.2 with $\mathrm{cap}_S\ge1-\delta^2$, $D(d)\le(d+1)^k$ and $N\ge(n/k)^k$. $\square$

This holds at every $\delta<1$. The paper's `thm:dimcoverage` reached only $d_{\max}=O(\log n)$.

**Corollary 2.4 (where the mass must be) [New, immediate].** Let $\phi=\sum_{l\le M}c_ls_l$ be a $\delta$-approximant and $T$ a threshold with $M\,D(T)\le\tfrac12(1-\delta^2)N$. Then the terms of dimension $>T$ have supports covering at least $\tfrac12(1-\delta^2)N$ points of $\Lambda_k$. Each such term puts a fraction $\le D(d_l)2^{-d_l}$ of its own mass on $\Lambda_k$.

*Proof.* Cor 2.2 (first inequality) applied to all terms, minus the at most $M\,D(T)$ points covered by the low terms. $\square$

With $M\le n^{2+\epsilon}$ one may take $T=c_kn^{1-(2+\epsilon)/k}$: $n^{1/3-\epsilon/3}$ at $k=3$, $n^{3/5-\epsilon/5}$ at $k=5$. So a counterexample to $\beta>2$ lives in polynomial dimension, where each term is junk up to a factor $2^{-\Omega(d)}$, and the junk must cancel.

**Remark 2.5 (scope) [Ref: 06 §8].** Every round-21 adversary (nested chains, Fibonacci plane chain, path basis, rigid 3-dimensional subspaces, tensor towers) has terms of dimension $O(\log n)$, so each of them **in isolation** is killed by Cor 2.3. Mixed components (e.g. round 21 route 47's interlacing example: a chain plus an unrelated high-dimensional close pair) are not.

---

## 3. Single-flat clusters: amplification is polylogarithmic on the layer

Throughout this section $A$ is a flat of dimension $d$, identified with $\mathbb F_2^d$ by Fact 1.1, and a **cluster** is a family of $N$ stabilizer states supported exactly on $A$, $s_j=2^{-d/2}\omega_j\mathbf 1_A$. Write $V$ for its span.

### 3.1 Point capture

**Lemma 3.1 (fibre spaces) [Ref: 06 §1].** Let $\Phi:A\to Y$ be any map and $W_\Phi=\{f\circ\Phi\}$. Then $c_{W_\Phi}(x)=1/\lvert Z_x\rvert$ with $Z_x=\Phi^{-1}(\Phi(x))$.

*Proof.* $W_\Phi$ has orthonormal basis $\mathbf 1_Z/\lvert Z\rvert^{1/2}$ over the fibres $Z$, and $P_{W_\Phi}\delta_x=\mathbf 1_{Z_x}/\lvert Z_x\rvert$. $\square$

**Warning's second theorem.** If polynomials over $\mathbb F_2$ in $d$ variables with total degree sum $\Delta$ have a common zero, they have at least $2^{d-\Delta}$ common zeros.

**Bit equations.** Write a Clifford phase as $c\,i^{e(y)}$ with $e=\ell+2q\in\mathbb Z_4$, $\ell(y)=\sum_i\alpha_iy_i$. Split $\ell(y)=S+2T'$ over $\mathbb Z$, with $S=\sum_{\alpha_i\text{ odd}}y_i$ and $T'=\sum_i\lfloor\alpha_i/2\rfloor y_i$. Then bit 0 of $e$ is $S\bmod2$ (degree 1), and bit 1 of $e$ is $e_2\big((y_i)_{\alpha_i\text{ odd}}\big)+T'+q(y)\bmod2$ (degree 2), because bit 1 of $S$ is $\binom S2\bmod2$ (Lucas). So "$e(y)=e(x)$" is a system of degree sum $3$, and degree sum $2$ if $e\bmod2$ is constant.

**Proposition 3.2 (point capture of clusters).**
- (a) **[Ref: 04 Lemma 3.1, 06 §1]** If $\{\omega_j\}$ is a group $\Gamma$ of order $N$ under pointwise multiplication (or a subset of one, or a coset $\omega_0\Gamma$), then $c_V\le N^22^{-d}$.
- (b) **[Ref: 06 §1 remark 2, 09 §7 item 3]** For **any** $N$ Clifford phases, $c_V\le2^{3(N-1)-d}$.
- (c) **[Ref: 06 §2, 09 §7 item 1]** If distinct members have pairwise overlaps $\le2^{-(d-r)/2}$ (relative radical $\le r$; post-R5 is $r=0$), then $c_V\le2N2^{-d}$ when $N\le2^{(d-r)/2}/2$, and in all cases $c_V\le4\cdot2^rN^22^{-d}$.

The bound (a) is sharp: on $\mathbb F_2^2$, $\omega=(-1)^{1+(1+y_1)(1+y_2)}$ is $+1$ at $0$ and $-1$ elsewhere, so $\tfrac12(1+\omega)=\delta_0$ and $c(0)=1=N^22^{-d}$ with $N=2$, $d=2$; tensor powers give $N=2^t$, $d=2t$, $c=1$.

*Proof.* (a) For $y\in A$ let $\chi_y\in\widehat\Gamma$ be evaluation, $\chi_y(\omega)=\omega(y)$. The characters of $\widehat\Gamma$ are the evaluations at $\omega\in\Gamma$ (Pontryagin), so every $f:\widehat\Gamma\to\mathbb C$ is $\sum_\omega\hat f(\omega)\mathrm{ev}_\omega$, whence $f(\chi_y)=\sum_\omega\hat f(\omega)\omega(y)\in\mathrm{span}\,\Gamma$; conversely $\omega(y)=\mathrm{ev}_\omega(\chi_y)$. So $\mathrm{span}\,\Gamma=W_\chi$, and $c_V(x)=1/\lvert Z_x\rvert$ by Lemma 3.1. Decompose $\Gamma=\prod_{i\le t}\langle g_i\rangle$ into cyclic factors of orders $o_i$, $\prod o_i=N$; then $\chi_y=\chi_x$ iff $g_i(y)=g_i(x)$ for all $i$. For $g_i=c_i\,i^{e_i}$ this is $e_i(y)=e_i(x)$: degree sum $\le3\le2\log_2o_i$ if $o_i\ge3$; and if $o_i=2$ then $c_i^2i^{2e_i}\equiv1$, so $e_i\bmod2$ is constant and the degree sum is $2=2\log_2o_i$. Total $\le2\log_2N$, and $Z_x\ni x$ is nonempty, so Warning gives $\lvert Z_x\rvert\ge2^{d}/N^2$. Subsets: monotonicity. Cosets: multiplying $V$ by the unimodular $\omega_0$ does not change point capture.

(b) $V=\omega_1\cdot\mathrm{span}\{r_j\}$ with $r_j=\overline{\omega_1}\omega_j$, $r_1=1$. Each $r_j=c_j\,i^{e_j}$ is a Clifford phase (Fact 1.1), so $\mathrm{span}\{r_j\}\subseteq W_\Phi$ with $\Phi=(e_2,\dots,e_N)$. The fibre $Z_x$ is cut out by bit equations of degree sum $\le3(N-1)$; Warning and Lemma 3.1.

(c) Gershgorin: $\lambda_{\min}(\mathrm{Gram})\ge1-(N-1)2^{-(d-r)/2}\ge\tfrac12$ when $N\le2^{(d-r)/2}/2$. For $v=\sum_jc_js_j$, $\lvert v(x)\rvert^2\le\lVert c\rVert^2\sum_j\lvert s_j(x)\rvert^2=\lVert c\rVert^2N2^{-d}$ and $\lVert v\rVert^2\ge\tfrac12\lVert c\rVert^2$, so $c_V(x)\le2N2^{-d}$. Otherwise $4\cdot2^rN^22^{-d}>1\ge c_V(x)$. For post-R5, overlaps are $0$ or $2^{-d/2}$ by Lemma 1.2, so $r=0$. $\square$

Post-R5 clusters are thus **linear** ($2N2^{-d}$) in the non-trivial regime; the $N^2$ is only the trivial regime.

### 3.2 From point capture to layer capture

**Lemma 3.3 (transfer to the layer) [Ref: 04 Lemma 4.1, 06 §3].** Let $V\subseteq L^2(A)$ with $\sup_{x\in A}c_V(x)\le\gamma$, and $L_A=A\cap\Lambda_k$. Then
$$N\,\mathrm{cap}(V)=\lVert P_V\mathbf 1_{L_A}\rVert^2\ \le\ \min\big(\lvert L_A\rvert,\ \gamma\lvert L_A\rvert^2\big)\ \le\ \min\big(D(d),\ \gamma D(d)^2\big).$$
*Proof.* $\mathbf 1_{A^c}\psi\perp V$, so $P_V\psi=N^{-1/2}P_V\mathbf 1_{L_A}$. Then $\lVert P_V\mathbf 1_{L_A}\rVert\le\sum_{x\in L_A}\lVert P_V\delta_x\rVert\le\lvert L_A\rvert\sqrt\gamma$, and trivially $\lVert P_V\mathbf 1_{L_A}\rVert^2\le\lvert L_A\rvert$. Lemma 2.1. $\square$

Only **point** capture is transferred (never capture of a flat state), and the triangle inequality over $L_A$, lossy in general, is harmless because $\lvert L_A\rvert$ is polynomial in $d$.

**Theorem 3.4 (single-flat amplification is polylogarithmic) [Ref: 04 Thm 4.2, 06 §4; stated here in a uniform form].** If $V\subseteq L^2(A)$ and $c_V\le K2^{-d}$ on $A$ with $K\ge1$, then
$$N\,\mathrm{cap}(V)\ \le\ \big(\max(d_k,\ 2\log_2K)+1\big)^k .$$
*Proof.* Put $T=\max(d_k,2\log_2K)$. If $d\le T$, Lemma 3.3 gives $\le D(d)\le(T+1)^k$. If $d>T$, then $d\ge d_k$, so $D(d)^2\le(d+1)^{2k}\le2^{d/2}$ and Lemma 3.3 gives $\le KD(d)^22^{-d}\le K2^{-d/2}<K2^{-T/2}\le1$. $\square$

**Corollary 3.5.** A cluster of $N$ states on one flat has $N_{\rm layer}\mathrm{cap}\le$ (writing $N_{\rm layer}=\binom nk$ to avoid a clash):
- phase group (or subset/coset of one) of order $N$: $(\max(d_k,4\log_2N)+1)^k$;
- post-R5: $g_k(N):=(\max(d_k,4\log_2N+4)+1)^k=O_k(\log^k(N+1))$; relative radical $\le r$: $(\max(d_k,4\log_2N+2r+4)+1)^k$;
- **arbitrary** (no hypothesis) **[Ref: 06 §1]**: $(\max(d_k,6(N-1))+1)^k=O_k(N^k)$.

In units of the fidelity, $\mathrm{cap}\le\rho_k^{-1}g_k(N)\,F$ for groups and post-R5 clusters, against $\approx N^2F$ for Kerdock-dual clusters on flat targets (round 21). *Proof:* Theorem 3.4 with $K=N^2$, $4\cdot2^rN^2$, $2^{3(N-1)}$ (Prop 3.2). $\square$

*Mechanism.* Quadratic amplification needs $2^d\lesssim N^2$, and such a flat holds only $D(d)=O(\log^kN)$ layer points. On a flat target the analogous count is $2^d$, which is why $N^2$ survives there. **Scope [06 §4 wording fix]:** this shows that no partial Gauss-sum estimate is needed for **single-flat** clusters on the layer; for multi-flat components the Gauss-sum question is exactly the open residual (§7).

### 3.3 Refinement and nested chains

**Lemma 3.6 (refinement) [Ref: 04 Lemma 5.1, 06 §6].** If pairwise disjoint flats $E_1,\dots,E_p$ are such that every support in a family is a union of some $E_i$, then $V\subseteq\bigoplus_iV_i$ with $V_i=\mathrm{span}\{s_l\vert_{E_i}\}$, each $s_l\vert_{E_i}$ a multiple of a stabilizer state on $E_i$ or $0$, and $\mathrm{cap}(V)\le\sum_i\mathrm{cap}(V_i)$.
*Proof.* $s_l=\sum_is_l\vert_{E_i}$; the $V_i$ are mutually orthogonal; capture is monotone under inclusion and additive on orthogonal sums; Fact 1.1. $\square$

**Corollary 3.7 (nested chains) [Ref+fix: 04 Cor 5.2, 06 §6].** Let $A_1\subset\dots\subset A_t$ with codimension-one steps, so the shells $E_j=A_j\setminus A_{j-1}$ are flats. If on every shell the (deduplicated) restrictions of the family generate a phase group of order $\le N$, or form a post-R5 family of size $\le N$, then $N_{\rm layer}\mathrm{cap}\le t\,g_k(N)$, whatever the conditioning.
- Refining a chain with larger steps to codimension one preserves the group hypothesis but **not** post-R5; post-R5 must be checked on the refined shells.
- The bound is $t\,g_k(N)$ with $t\le n$, not per term: it is polylog per term only when $t=O(\#\text{terms})$.
- The round-21 nested chain ($\delta_0$ and $2^{-j/2}(-1)^{x_j}\mathbf 1_{A_j}$) has characters on each shell, hence point capture $\le N2^{-\dim E_j}$: covered.

### 3.4 The overlap-component class

**Theorem 3.8 (overlap-component class) [Ref: 04 Thm 4.3, 06 §5; type (a$'$) added per 06].** Let $S$ be $M$ stabilizer states, split into the connected components $K_1,\dots,K_t$ of the graph "supports intersect". Suppose each component is of one of the types
- (a) all members have one common support and form a phase group (subset, coset) or a post-R5 family — **post-R5 being a hypothesis on the approximant**;
- (a$'$) all members have one common support, arbitrary phases;
- (b) all members have dimension $\le d_{\max}$;
- (c) at most two members.

Then, with $N_i=\lvert K_i\rvert$,
$$N_{\rm layer}\,\mathrm{cap}_S(D^n_k)\ \le\ \sum_{(a)}g_k(N_i)+\sum_{(a')}\big(\max(d_k,6(N_i-1))+1\big)^k+\sum_{(b)}N_iD(d_{\max})+\sum_{(c)}\frac{2\rho_k}{1-2^{-1/2}} .$$
*Proof.* States in different components have disjoint supports, so all cross inner products vanish, $V=\bigoplus_iV_i$ orthogonally and $\mathrm{cap}(V)=\sum_i\mathrm{cap}(V_i)$. Types (a), (a$'$): Cor 3.5. Type (b): Cor 2.2 restricted to the component. Type (c): two distinct stabilizer rays have overlap $\le2^{-1/2}$, so $\lambda_{\min}(\mathrm{Gram})\ge1-2^{-1/2}$ and $\mathrm{cap}\le\sum_j\lvert\langle s_j,\psi\rangle\rvert^2/\lambda_{\min}\le2F/(1-2^{-1/2})$. $\square$

**Corollary 3.9.** A $\delta$-approximant in this class whose (a$'$) components have size $\le L$ has
$$M\ \ge\ (1-\delta^2)\,N_{\rm layer}\big/\max\big(g_k(M),\ D(d_{\max}),\ 7\rho_k,\ (\max(d_k,6L)+1)^k\big),$$
which is $\Omega_k(n^k/\log^kn)$ when $d_{\max},L=O(\log n)$.
*Proof.* Per term, each component is charged at most the displayed maximum ($g_k(N_i)\le N_ig_k(M)$, $2/(1-2^{-1/2})<7$); sum over $\le M$ terms; $M<N_{\rm layer}$ WLOG, so $g_k(M)=O_k(\log^kn)$. $\square$

*Scope.* The class strictly contains the disjoint class, the size-$\le2$ class and the bounded-dimension class, and it contains arbitrarily ill-conditioned common-support families (Kerdock duals are post-R5; Delsarte–Goethals sets are groups). It is conditioning-free. It does **not** contain mixed components (Remark 2.5).

---

## 4. Private mass: one-shot class theorems for arbitrary overlap patterns (route 03)

**Notation.** A family $\mathcal S=\{\tau_1,\dots,\tau_M\}$, $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{B_j}$, $\dim B_j=m_j$; $V=\mathrm{span}\,\mathcal S$; $u=D^n_k$ (everything in this section holds verbatim for any flat target $u_L$, by Lemma 1.3). Put $a_j=\langle\tau_j,u\rangle$, so $\lvert a_j\rvert^2\le F$. The **intersection set** is $I=\bigcup_{j\ne l}(B_j\cap B_l)$, the **private part** $P_j=B_j\setminus I$, and the **private fraction** $\pi_j=\lvert P_j\rvert2^{-m_j}$. Note $B_j\cap I=\bigcup_{l\ne j}(B_j\cap B_l)$: a point of $B_j$ lying in some $B_a\cap B_b$ lies in $B_j\cap B_a$ or $B_j\cap B_b$ with index $\ne j$.

**Lemma 4.1 (private Gram) [Ref: 03 Lemma 2.1, 09 §1].** For every coefficient vector $c$, $\lVert\sum_jc_j\tau_j\rVert^2\ge\lVert\Pi_{I^c}\sum_jc_j\tau_j\rVert^2=\sum_j\lvert c_j\rvert^2\pi_j$.
*Proof.* On $I^c$ each point lies in at most one support, so $\Pi_{I^c}\sum_jc_j\tau_j=\sum_jc_j\Pi_{P_j}\tau_j$ with the $P_j$ pairwise disjoint, and $\lVert\Pi_{P_j}\tau_j\rVert^2=\pi_j$. $\square$

Linear dependence is harmless: a piece in the span of the others has $B_l\subseteq\bigcup_{j\ne l}B_j$, hence $\pi_l=0$.

**Theorem 4.2 (private-mass theorem) [Ref: 03 Thm 2.2, 09 §1].** Fix $\eta\in(0,1]$. Declare a set of pieces **light**, each with $\pi_j\ge\eta$ (one may declare any further pieces heavy), let $M_L$ be their number and $R$ the union of the supports of the remaining (**heavy**) pieces. Then
$$\mathrm{cap}(\mathcal S)\ \le\ \Big(\sqrt{\lvert\Lambda_k\cap R\rvert/N}+\sqrt{M_LF/\eta}\Big)^2\ \le\ \frac{2\lvert\Lambda_k\cap R\rvert}N+\frac{2M_LF}\eta .$$
No hypothesis on dimensions, phases, overlaps, conditioning or independence.

*Proof.* Let $v=\sum_jc_j\tau_j$. Then $\lvert\langle\Pi_Rv,u\rangle\rvert\le\lVert v\rVert\,\lVert\Pi_Ru\rVert=\lVert v\rVert\sqrt{\lvert\Lambda_k\cap R\rvert/N}$. Heavy pieces vanish off $R$, so $\Pi_{R^c}v=\sum_{\rm light}c_j\Pi_{R^c}\tau_j$, and $\lvert\langle\Pi_{R^c}\tau_j,u\rangle\rvert\le\sqrt F$ by Lemma 1.3. By Cauchy–Schwarz and Lemma 4.1,
$$\lvert\langle\Pi_{R^c}v,u\rangle\rvert\le\Big(\sum_{\rm light}\lvert c_j\rvert^2\Big)^{1/2}(M_LF)^{1/2}\le\Big(\eta^{-1}\sum_j\lvert c_j\rvert^2\pi_j\Big)^{1/2}(M_LF)^{1/2}\le\lVert v\rVert\sqrt{M_LF/\eta}.$$
Add, divide by $\lVert v\rVert$, square. $\square$

**Caveat [09 §1(b)].** The target enters only through Lemma 1.3 (sub-target overlaps $\le\sqrt F$). The theorem holds for every flat target and every sub-layer target $N^{-1/2}\mathbf 1_{\Lambda'}$; it fails for signed targets.

**Corollary 4.3 (private-fraction class) [Ref: 03 Cor 2.3, 09 §1].** If $\pi_j\ge\eta$ for all $j$, then $\mathrm{Gram}\succeq\eta I$ and $\mathrm{cap}\le MF/\eta$; so $\chi_\delta\ge\eta(1-\delta^2)/F$ on this class, at every layer, with any dimensions and overlap pattern (stars and hubs through few points included).

*Sharpness (32/31, $k=2$) [09 §1].* Let $B_j$ be the even-weight code on pairwise disjoint 6-sets $S_j$ ($\dim5$), so $B_j\cap B_l=\{0\}$ and $\pi_j=31/32$. Use **two phase types in balanced numbers**: constant (P) and $-(-1)^{\lvert x\rvert/2}$ (Q; a quadratic form on the even-weight code). Both have $a_j=\sqrt F$ (with $\rho_2$ attained by this subcube), and origin values $\pm2^{-5/2}$. So $G=(1-\theta)I+\theta ss^T$ with $\theta=2^{-5}$, $s_j=\pm1$ the type. For $M$ even and $\mathbf 1\perp s$, $\mathrm{cap}=F\,\mathbf 1^TG^{-1}\mathbf 1=MF/(1-2^{-5})=\tfrac{32}{31}MF$: equality in Cor 4.3. A single phase type gives $MF/(1+(M-1)\theta)<MF$.

**Theorem 4.4 (bounded pairwise intersections) [Ref+fix: 03 Thm 3.1, 09 §2; binomial replaced by $D$].** If $\dim(B_j\cap B_l)\le t$ for all $j\ne l$ (empty allowed), then (reading $D(x)$ as $D(\lfloor x\rfloor)$)
$$\mathrm{cap}(\mathcal S)\ \le\ M\Big(4F+\frac2N\,D\big(t+1+\log_2M\big)\Big),\qquad \chi_\delta(D^n_k)\ \ge\ \min\Big(N,\ \frac{(1-\delta^2)N}{4\rho_k+2D(t+1+k\log_2n)}\Big)=\Omega_k\Big(\frac{(1-\delta^2)n^k}{(t+\log n)^k}\Big)$$
on this class.
*Proof.* $\lvert B_j\cap I\rvert\le\sum_{l\ne j}\lvert B_j\cap B_l\rvert\le(M-1)2^t$. Take $\eta=\tfrac12$ and call $j$ heavy iff $\pi_j<\tfrac12$; then $2^{m_j-1}<(M-1)2^t$, so $m_j<t+1+\log_2M$, and $\lvert\Lambda_k\cap R\rvert\le M_HD(t+1+\log_2M)$ by Lemma 2.1. Theorem 4.2. For the consequence, either $M\ge N$ or $\log_2M<k\log_2n$; use $\rho_k=O_k(1)$ and $N\ge(n/k)^k$. $\square$

*Exponents.* With $t\le n^\gamma$: $\tilde\Omega(n^{k(1-\gamma)})$, superquadratic iff $\gamma<1-2/k$ ($t<n^{1/3}$ at $k=3$, $t<n^{3/5}$ at $k=5$); $t=O(\log n)$ gives $a=1+o(1)$.

*The class (descriptive fix, 09 §2).* Phases and the overlap graph never enter, and a piece of dimension $\ge t+1+\log_2M$ is automatically light. But the class does **not** contain "any number of full-dimensional pieces": two flats of dimensions $m,m'$ that meet do so in dimension $\ge m+m'-n$, so **pieces of dimension $>(n+t)/2$ are pairwise disjoint**, and a piece of dimension $n$ forces all others to dimension $\le t$. So the high-dimensional part of the class is a disjoint family plus low-dimensional material; the class never contains near-duplicates, nested chains of large flats, or common-support clusters.

**Corollary 4.5 (Kraft criterion) [Ref: 03 Cor 6.2, 09 §3].** Let $\kappa_j=\sum_{l\ne j}\lvert B_j\cap B_l\rvert2^{-m_j}=\sum_{l\ne j}2^{-\mathrm{codim}_{B_j}(B_j\cap B_l)}$ (empty intersections contribute $0$). Then $\pi_j\ge1-\kappa_j$, and:
- if $\kappa_j\le1-\eta$ for all $j$: $\mathrm{Gram}\succeq\eta I$ and $\mathrm{cap}\le MF/\eta$;
- in general $\mathrm{cap}\le2MF/\eta+2\lvert\Lambda_k\cap\bigcup_{\kappa_j>1-\eta}B_j\rvert/N$.

*Proof.* $\lvert B_j\cap I\rvert\le\sum_{l\ne j}\lvert B_j\cap B_l\rvert$; Cor 4.3, and Thm 4.2 with the pieces $\kappa_j>1-\eta$ declared heavy. $\square$

Consequences and corrected commentary:
- A web (chain, tree, anything) in which every piece meets at most $\Delta$ others, each in codimension $\ge\log_2(2\Delta)$, has $\kappa_j\le\tfrac12$, hence $\mathrm{cap}\le2MF$ at every scale simultaneously, with any dimensions, phases and conditioning.
- Theorem 4.4 is **not** a special case of the Kraft bullet alone; it is the general bullet plus Lemma 2.1 [09 §3].
- Codimension helps exactly when it exceeds $\log_2$ of the degree. A **hub-like web**, with about $2^c$ partners at codimension $c$, has $\kappa_j\approx1$ and is uncovered at every $c$, including intermediate $c$ [09 §3].

### 4.1 Only phase-agreeing overlaps can cancel

**Lemma 4.6 (agreement lemma) [Ref: 03 Lemma 6.3, 09 §4, with the $\mathbb Z_4$ restriction step made explicit].** Let $W=B_j\cap B_l\ne\emptyset$ and suppose the relative phase $\overline{\omega_j}\omega_l$ is **not constant** on $W$. Then for all $c_j,c_l\in\mathbb C$,
$$\sum_{x\in W}\lvert c_j\tau_j(x)+c_l\tau_l(x)\rvert^2\ \ge\ (1-2^{-1/2})\big(\lvert c_j\rvert^22^{-m_j}+\lvert c_l\rvert^22^{-m_l}\big)\lvert W\rvert .$$
*Proof.* By Fact 1.1 (this is the $\mathbb Z_4$ restriction line: $\ell(u\oplus v)=\ell(u)+\ell(v)-2\sum_i\alpha_iu_iv_i$), $r=\overline{\omega_j}\omega_l\vert_W$ is a Clifford phase on the flat $W$, and it is non-constant, so $\lvert\sum_Wr\rvert\le2^{-1/2}\lvert W\rvert$ by Lemma 1.2(d). Expanding, the cross term is $2\mathrm{Re}\big(\overline{c_j}c_l2^{-(m_j+m_l)/2}\sum_Wr\big)\ge-2^{-1/2}\cdot2\lvert c_j\rvert\lvert c_l\rvert2^{-(m_j+m_l)/2}\lvert W\rvert\ge-2^{-1/2}(\lvert c_j\rvert^22^{-m_j}+\lvert c_l\rvert^22^{-m_l})\lvert W\rvert$ (AM–GM), while the diagonal terms give $(\lvert c_j\rvert^22^{-m_j}+\lvert c_l\rvert^22^{-m_l})\lvert W\rvert$. $\square$

The constant is sharp: $W=\{0,e\}$ with pieces $\mathbf 1_W$ and $(1,i)$ on $W$. A pair meeting in a single point always "agrees".

Call a pair $(j,l)$ with $W_{jl}=B_j\cap B_l\ne\emptyset$ **clean** if $W_{jl}$ meets no third support and the relative phase is non-constant on $W_{jl}$; otherwise **non-clean**. Let $Q$ be the union of the non-clean $W_{jl}$, and $\pi'_j=\lvert B_j\setminus Q\rvert2^{-m_j}\ge\pi_j$ the **clean fraction**.

**Theorem 4.7 (clean private-mass theorem) [Ref: 03 Thm 6.4, 09 §4].** For every family and $\eta\in(0,1]$, with light meaning $\pi'_j\ge\eta$ and $R'$ the union of the other supports,
$$\mathrm{cap}(\mathcal S)\ \le\ \Big(\sqrt{\lvert\Lambda_k\cap R'\rvert/N}+\sqrt{M_LF/((1-2^{-1/2})\eta)}\Big)^2 .$$
*Proof.* A point of $Q^c$ lies in one support, or in exactly two supports forming a clean pair (a triple point lies in a non-clean $W$). A clean $W_{jl}$ is disjoint from $Q$ (a common point would be a triple point), and for fixed $j$ distinct clean $W_{jl},W_{jl'}$ are disjoint. So $B_j\setminus Q=P_j\sqcup\bigsqcup_{l\text{ clean}}W_{jl}$, and summing Lemma 4.6 over clean pairs,
$$\lVert v\rVert^2\ge\lVert\Pi_{Q^c}v\rVert^2\ge\sum_j\lvert c_j\rvert^22^{-m_j}\Big(\lvert P_j\rvert+(1-2^{-1/2})\sum_{l\text{ clean}}\lvert W_{jl}\rvert\Big)\ge(1-2^{-1/2})\sum_j\lvert c_j\rvert^2\pi'_j .$$
Then the proof of Theorem 4.2 with $(1-2^{-1/2})\pi'_j$ in place of $\pi_j$. $\square$

**Corollary 4.8 (multiplicity-two families) [Ref+fix: 03 Cor 6.5, 09 §4].** If no point lies in three supports and no two pieces have constant relative phase on their nonempty intersection, then $\mathrm{Gram}\succeq(1-2^{-1/2})I$ and $\mathrm{cap}\le MF/(1-2^{-1/2})\approx3.414\,MF$. Arbitrary chains, cycles and grids of non-agreeing pairwise overlaps are allowed.
- **Fix:** this does **not** contain the paper's Cor cluster(ii) (components of size 2): agreeing pairs, e.g. $B\subset B'$ of codimension 1 with constant phases, or two pieces meeting in one point, are excluded. Size-2 components are covered instead by Theorem 3.8(c) and by the block form (Remark after Lemma 4.10).
- The path basis (multiplicity 2, point overlaps, $\lambda_{\min}=\Theta(d^{-2})$) shows the agreement hypothesis cannot be dropped.
- Check: the 16/15 sieve pair of §6 (common 9-flat, overlap $2^{-4}$, relative phase $i^{\lvert x\rvert}$ non-constant) is in the class; true capture $60/N$ ($=\tfrac{32}{15}F$ if $\rho_3=28.125$) against the bound $2F/(1-2^{-1/2})\ge56.25/(0.293N)$. Consistent.

### 4.2 Blocks and common-support clusters

Partition $\mathcal S$ into blocks $C_1,\dots,C_q$ ($p_a=\lvert C_a\rvert$, span $V_a$, support union $U_a$). Put $I_{\rm ext}=\bigcup\{B_j\cap B_l:j,l\text{ in different blocks}\}$, $P_a=U_a\setminus I_{\rm ext}$, **exposure** $\epsilon_j=\lvert B_j\cap I_{\rm ext}\rvert2^{-m_j}$, **privacy** $\eta_a=\inf_{0\ne w\in V_a}\lVert\Pi_{P_a}w\rVert^2/\lVert w\rVert^2$.

**Theorem 4.9 (block private mass) [Ref: 03 Thm 4.1, 09 §6].** Fix $\eta$; call blocks with $\eta_a\ge\eta$ light, the rest heavy; $R=\bigcup_{\rm heavy}U_a$; $\kappa_a=\sup_{0\ne w\in V_a}\lvert\langle w,\Pi_{R^c}u\rangle\rvert^2/\lVert w\rVert^2$. Then
$$\mathrm{cap}(\mathcal S)\ \le\ \Big(\sqrt{\lvert\Lambda_k\cap R\rvert/N}+\sqrt{\eta^{-1}\textstyle\sum_{\rm light}\kappa_a}\Big)^2 .$$
*Proof.* Write $v=\sum_av_a$, $v_a\in V_a$. Off $I_{\rm ext}$ the sets $U_a$ are disjoint (a point of $U_a\cap U_b$ lies in some $B_j\cap B_l$, $j\in C_a$, $l\in C_b$), so $\Pi_{I_{\rm ext}^c}v=\sum_a\Pi_{P_a}v_a$ and $\lVert v\rVert^2\ge\sum_a\lVert\Pi_{P_a}v_a\rVert^2\ge\eta\sum_{\rm light}\lVert v_a\rVert^2$. Heavy $v_a$ vanish off $R$, so $\lvert\langle\Pi_{R^c}v,u\rangle\rvert\le\sum_{\rm light}\lVert v_a\rVert\sqrt{\kappa_a}\le\lVert v\rVert(\eta^{-1}\sum\kappa_a)^{1/2}$. The $R$-part is as in Theorem 4.2. $\square$

**Lemma 4.10 (conditioned, weakly exposed blocks are light) [Ref: 03 Lemma 4.2].** If $\mathrm{Gram}(C_a)\succeq\lambda_aI$ and $\epsilon_j\le\epsilon$ for $j\in C_a$, then $\eta_a\ge1-p_a\epsilon/\lambda_a$ and $\kappa_a\le p_aF/\lambda_a$.
*Proof.* For $w=\sum_{j\in C_a}c_j\tau_j$: $\lVert\Pi_{I_{\rm ext}}w\rVert\le\sum_j\lvert c_j\rvert\sqrt{\epsilon_j}\le\sqrt{p_a\epsilon}\lVert c\rVert\le\sqrt{p_a\epsilon/\lambda_a}\lVert w\rVert$, and $\lVert\Pi_{P_a}w\rVert^2=\lVert w\rVert^2-\lVert\Pi_{I_{\rm ext}}w\rVert^2$. For $\kappa_a$: $\lvert\langle w,\Pi_{R^c}u\rangle\rvert^2\le\lVert c\rVert^2p_aF\le\lVert w\rVert^2p_aF/\lambda_a$ by Lemma 1.3. $\square$

*Remark (size-2 blocks).* Distinct stabilizer rays give $\lambda\ge1-2^{-1/2}$, so a two-piece block is light as soon as $2\epsilon\le(1-2^{-1/2})/2$.

**Lemma 4.11 (one common-support cluster) [Ref: 03 Lemma 4.3, 09 §6].** Let $C$ be $p$ pieces on a common support $S$, $\dim S=\sigma$, with pairwise overlaps $\le2^{-(\sigma-r)/2}$ (post-R5: $r=0$). Then for every sub-target $u'=N^{-1/2}\mathbf 1_{\Lambda'}$, $\Lambda'\subseteq\Lambda_k$: $\mathrm{cap}_C(u')\le2^{1+r/2}pF$; and $\mathrm{Gram}(C)\succeq\tfrac12I$ if $p\le2^{(\sigma-r)/2}/2$.
*Proof.* Small case: Gershgorin, $\mathrm{Gram}\succeq\tfrac12I$, $\mathrm{cap}\le2pF$ (Lemma 1.3). Big case: $2^{\sigma/2}<2^{1+r/2}p$, and $\mathrm{cap}\le\lvert S\cap\Lambda_k\rvert/N\le\sqrt{\rho_k}2^{\sigma/2}/N<2^{1+r/2}p\sqrt{\rho_k}/N\le2^{1+r/2}pF$, using $\rho_k\ge1$. $\square$

The exponent drops from $2$ (flat targets: up to $4p^22^{-d}$, attained by Kerdock up to constants) to $1$: the big branch pays the target's mass on $S$, which is $\sqrt{\rho_k}2^{\sigma/2}$ points on the layer, and $2^{\sigma/2}$ is exactly the Gershgorin threshold.

**Theorem 4.12 (cluster families) [Ref: 03 Thm 4.4, 09 §6, with the clarification that $M_{\rm big}$ counts pieces].** Let every block be a common-support cluster $C_a$ on $S_a$ ($\dim\sigma_a$), and fix $\lambda_0\in(0,1]$. With $\epsilon_a=\lvert S_a\cap I_{\rm ext}\rvert2^{-\sigma_a}$, call $C_a$
- *small* if $\mathrm{Gram}(C_a)\succeq\lambda_0I$ and $p_a\epsilon_a\le\lambda_0/2$;
- *big* if it has pairwise overlaps $\le2^{-(\sigma_a-r)/2}$ and $p_a>2^{(\sigma_a-r)/2}/2$;
- *exposed* otherwise.

Let $M_{\rm small}$, $M_{\rm big}$ be the numbers of **pieces** in small, resp. big clusters. Then
$$\mathrm{cap}(\mathcal S)\ \le\ \frac{4M_{\rm small}F}{\lambda_0}+\frac{2^{2+r/2}}{\sqrt{\rho_k}}M_{\rm big}F+\frac2N\sum_{\rm exposed}D(\sigma_a).$$
*Proof.* Theorem 4.9 with $\eta=\tfrac12$. Small clusters are light with $\kappa_a\le p_aF/\lambda_0$ (Lemma 4.10; every piece of $C_a$ has $\epsilon_j=\epsilon_a$). Big and exposed clusters are declared heavy. A big cluster has $\lvert S_a\cap\Lambda_k\rvert\le\sqrt{\rho_k}2^{\sigma_a/2}<2^{1+r/2}\sqrt{\rho_k}\,p_a$; an exposed one $\le D(\sigma_a)$ (Lemma 2.1). Then $(x+y)^2\le2x^2+2y^2$. $\square$

**Corollary 4.13 (cluster class) [Ref: 03 Cor 4.5, 09 §6].** Suppose every same-support class of $\mathcal S$ has pairwise overlaps $\le2^{-(\sigma-r)/2}$ (relative radical $\le r$), and supports of distinct classes meet in dimension $\le t$. Then
$$\mathrm{cap}(\mathcal S)\ \le\ M\Big(\big(8+2^{2+r/2}\big)F+\frac2N\,D\big(t+2+2\log_2M\big)\Big),\qquad \chi_\delta=\Omega_k\Big(\frac{(1-\delta^2)n^k}{2^{r/2}+(t+\log n)^k}\Big)$$
on this class.
*Proof.* Take the same-support classes as clusters (pieces with equal support must be in one cluster, else $t\ge\sigma$) and $\lambda_0=\tfrac12$. A non-big cluster has $\mathrm{Gram}\succeq\tfrac12I$ (Lemma 4.11), so it is exposed only if $p_a\epsilon_a>\tfrac14$. As $\lvert S_a\cap I_{\rm ext}\rvert\le\sum_{b\ne a}\lvert S_a\cap S_b\rvert\le M2^t$, this forces $2^{\sigma_a}<4p_aM2^t\le4M^22^t$, i.e. $\sigma_a<t+2+2\log_2M$. There are $\le M$ clusters; drop $\rho_k^{-1/2}\le1$. The $\chi_\delta$ form uses $M<N$ WLOG and $\rho_k=O_k(1)$. $\square$

With $r=O(1)$, $t=O(\log n)$ this is $a=1+o(1)$ on the class, at every $k$. The class contains Theorem 4.4's (singleton clusters) and adds arbitrary Kerdock / post-R5 common-support clusters of any size and dimension, with overlaps between clusters.

### 4.3 Anatomy of a counterexample

**Theorem 4.14 (anatomy) [Ref: 03 Thm 6.1 items 1–3, 09 §5; item 4 restated as 09 requires; clean version with the constant fixed by 09].** Let $\mathrm{cap}(\mathcal S)\ge1-\delta^2$ with
$$M\ \le\ (1-\delta^2)/(8F).$$
Call $j$ heavy if $\pi_j<\tfrac12$. Let $D_\ast$ be the least integer $D$ with $M\,D(D)\ge\tfrac18(1-\delta^2)N$; then $D_\ast+1\ge\frac nk\big(\frac{1-\delta^2}{8M}\big)^{1/k}$.
1. The heavy supports cover at least $\tfrac14(1-\delta^2)N$ points of $\Lambda_k$.
2. The heavy pieces of dimension $\ge D_\ast$ cover at least $\tfrac18(1-\delta^2)N$ points of $\Lambda_k$. In particular some heavy piece has dimension $m$ with $m+1\ge\frac nk\big(\frac{1-\delta^2}{4M}\big)^{1/k}$.
3. Every heavy piece $j$ has a partner $l$ with $\dim(B_j\cap B_l)>m_j-1-\log_2M$.
4. (Restated.) If moreover $M<(1-\delta^2)\big/\big((8+2^{2+r/2})F+2D(t+2+2\log_2M)/N\big)$, then $\mathcal S$ is not in the class of Corollary 4.13 with parameters $(r,t)$; the analogous statements hold for the classes of Theorems 3.8, 4.4 and Corollaries 4.3, 4.5, 4.8 with their thresholds. (This is the contrapositive of those theorems.)

*Proof.* (1) Theorem 4.2 with $\eta=\tfrac12$: $1-\delta^2\le2\lvert\Lambda_k\cap R\rvert/N+4MF$ and $4MF\le\tfrac12(1-\delta^2)$. (2) By minimality, heavy pieces of dimension $\le D_\ast-1$ cover $\le MD(D_\ast-1)<\tfrac18(1-\delta^2)N$ points. The bound on $D_\ast$ uses $D(D_\ast)\le(D_\ast+1)^k$ and $N\ge(n/k)^k$. For the last claim, some heavy piece covers $\ge(1-\delta^2)N/(4M)$ layer points, so $(m+1)^k\ge D(m)\ge(1-\delta^2)(n/k)^k/(4M)$. (3) $B_j\cap I$ has $>2^{m_j-1}$ points and is a union of $\le M-1$ flats $B_j\cap B_l$. (4) Contrapositive. $\square$

**Open (the informal item 4 of 03).** The stronger statement "the *heavy part* of $\mathcal S$ is not a union of weakly exposed well-conditioned blocks, nor of bounded-radical clusters meeting in dimension $O(\log n)$" is **not proved**: Theorems 4.9 and 4.12 constrain the whole family, and I see no version constraining only the heavy sub-family (light pieces can be exposed to heavy ones). It is left open.

**Theorem 4.14$'$ (clean anatomy) [Ref: 03 §6.3, 09 §5, New: the non-clean partner].** If $\mathrm{cap}(\mathcal S)\ge1-\delta^2$ and $M\le(1-2^{-1/2})(1-\delta^2)/(8F)$, then items 1–2 hold with "heavy" meaning $\pi'_j<\tfrac12$. Each such piece has more than half of its support in $Q$, i.e. in triple-cover regions or in intersections with **phase-agreeing** partners (relative phase constant on the intersection; point intersections included), and it has a **non-clean** partner $l$ with $\lvert B_j\cap B_l\rvert>2^{m_j-1}/(M-1)$.
*Proof.* Theorem 4.7 at $\eta=\tfrac12$: $1-\delta^2\le2\lvert\Lambda_k\cap R'\rvert/N+4MF/(1-2^{-1/2})$, and the second term is $\le\tfrac12(1-\delta^2)$; then as before. For the partner: a point $y\in B_j\cap Q$ lies in a non-clean $W_{ab}$. If $j\in\{a,b\}$ it lies in a non-clean $W_{jl}$. Otherwise $y\in B_j\cap B_a\cap B_b$, so $W_{ja}$ meets the third support $B_b$ and $(j,a)$ is non-clean. So $B_j\cap Q\subseteq\bigcup_{l:(j,l)\text{ non-clean}}W_{jl}$, and pigeonhole. $\square$

So below $M\approx c/F$, a capturing family must contain pieces of dimension $\ge c_knM^{-1/k}$ ($n^{1/3-o(1)}$ at $k=3$, $n^{3/5-o(1)}$ at $k=5$ for $M=n^{2+o(1)}$), jointly covering a constant fraction of $\Lambda_k$, each more than half covered by triple regions or phase-agreeing near-duplicates (a partner at codimension $\le1+\log_2M$, or Kraft-full coverage by many partners). Only the heavy pieces of dimension $\ge D_\ast$ are guaranteed all these properties simultaneously.

---

## 5. Pricing the junk of high-dimensional terms, and layer-weighted straightening (route 05)

**Setting.** $\phi=\sum_{l\le M}c_ls_l$ with $\lVert\psi-\phi\rVert\le\delta$, $\psi=D^n_k$, $A_l=\mathrm{supp}\,s_l$, $d_l=\dim A_l$, $a_l=\lvert A_l\cap\Lambda_k\rvert$, and $\pi_k(d):=\min(\sqrt{\rho_k}2^{d/2},D(d),N)$, which is non-decreasing and bounds $a_l$ (Lemma 2.1). Fix a threshold $T$ and split $L=\{l:d_l\le T\}$, $H=\{l:d_l>T\}$, $\phi=\phi_L+\phi_H$, $U_L=\bigcup_{l\in L}A_l$, $\mathrm{Cov}_L=\lvert\Lambda_k\cap U_L\rvert\le\lvert L\rvert\pi_k(T)$. Two facts:
- (F1) $\mathrm{Re}\langle\psi,\phi\rangle=1-\mathrm{Re}\langle\psi,\psi-\phi\rangle\ge1-\delta$, and $\lVert\phi\rVert\le1+\delta$.
- (F2) For $x$ supported in $U_L$: $\lvert\langle\psi,x\rangle\rvert\le\lVert x\rVert\sqrt{\mathrm{Cov}_L/N}$ (Cauchy–Schwarz on $\Lambda_k\cap U_L$).

**Theorem 5.1 (amplitude-priced deletion) [Ref: 05 Thm 2.1, 07 §1].** Let $\alpha_H=\sum_{l\in H}\lvert c_l\rvert2^{-d_l/2}$ (a pointwise bound on $\lvert\phi_H\rvert$) and $\delta'=\delta+\alpha_H\sqrt{N+\lvert U_L\rvert}$. If $\delta'<1$, then $\phi_L$ is a $\delta'$-approximant and $\sum_{l\in L}\pi_k(d_l)\ge\mathrm{Cov}_L\ge(1-\delta'^2)N$.
*Proof.* Put $\Omega=U_L\cup\Lambda_k$. Off $\Omega$ both $\psi$ and $\phi_L$ vanish; on $\Omega$, $\psi-\phi_L=(\psi-\phi)+\phi_H$. So $\lVert\psi-\phi_L\rVert\le\delta+\alpha_H\sqrt{\lvert\Omega\rvert}\le\delta'$. Since $\phi_L$ vanishes off $U_L$, $\lvert\Lambda_k\setminus U_L\rvert/N=\lVert\mathbf 1_{\Lambda_k\setminus U_L}(\psi-\phi_L)\rVert^2\le\delta'^2$. $\square$

*Gap corollary.* If no term has dimension in $(T,b]$ and $K_1=\sum_{l\in H}\lvert c_l\rvert$, then $\alpha_H\le K_12^{-b/2}$ and $\lvert U_L\rvert\le M2^T$, so the high terms can be deleted at cost $\delta\to\delta+\eta$ once $b\ge\log_2(N+M2^T)+2\log_2(K_1/\eta)$: a gap of width $O(\log n)$ above $T$ suffices **when $K_1$ is polynomial**. That hypothesis is strong; Prop 5.2(B) shows it fails in the dangerous regime.

**Proposition 5.2 (junk dichotomy) [Ref: 05 Prop 2.3, 07 §2, wording fixed].** For every $T$, at least one of:
- (A) $\lVert\phi_L\rVert\ge\tfrac{1-\delta}2\sqrt{N/\mathrm{Cov}_L}\ge\tfrac{1-\delta}2\sqrt{N/(M\pi_k(T))}$;
- (B) $\sum_{l\in H}\lvert c_l\rvert a_l2^{-d_l/2}\ge\tfrac{1-\delta}2\sqrt N$, hence $\sum_{l\in H}\lvert c_l\rvert\ge(1-\delta)\sqrt N\big/\big(2\max_{d>T}\pi_k(d)2^{-d/2}\big)$.

*Proof.* By (F1), $1-\delta\le\lvert\langle\psi,\phi_L\rangle\rvert+\lvert\langle\psi,\phi_H\rangle\rvert$. The first is $\le\lVert\phi_L\rVert\sqrt{\mathrm{Cov}_L/N}$ by (F2); the second is $\le N^{-1/2}\sum_{l\in H}\lvert c_l\rvert a_l2^{-d_l/2}$. One is $\ge(1-\delta)/2$. $\square$

*Reading at $k=5$, $M\le n^{2+\epsilon}$, $T=n^s$, $s<3/5$.* In case (A), $\lVert\phi_L\rVert\ge c\,n^{(3-\epsilon-5s)/2}$ and $\lVert\phi_H\rVert\ge\lVert\phi_L\rVert-1-\delta$: the high part cancels the junk of a polynomially large low part (leakage mode). In case (B), the high part has $\ell_1$ coefficient mass $\ge2^{T/2}/\mathrm{poly}(n)$. **Wording fix [07]:** this makes $G_H$ exponentially ill-conditioned in the given basis only if $\lVert\phi_H\rVert$ is polynomially bounded ($\lambda_{\min}(G_H)\le\lVert\phi_H\rVert^2\lvert H\rvert/\lVert c_H\rVert_1^2$); otherwise $\lVert\phi_H\rVert$ is exponentially large and must be cancelled by an exponentially large $\phi_L$, which is again case (A). So "exponentially large coefficients, or polynomially large low/high cancellation" is exhaustive.

**Theorem 5.3 (angle-priced coverage) [Ref+fix: 05 Thm 2.2, 07 §3a].** Let $V_L$ be the span of **any** family of at most $M$ stabilizer states of dimension $\le T$ (for instance the members of dimension $\le T$ of any stabilizer basis of the span of $\phi$), with $\mathrm{Cov}_L$ computed for their supports, and $V_H$ any subspace with $V_L\cap V_H=0$ and $\phi\in V_L\oplus V_H$. Let $\cos\theta=\sup\{\lvert\langle x,y\rangle\rvert:x\in V_L,\ y\in V_H\text{ unit}\}$ ($<1$ automatically). Then
$$\frac{\mathrm{Cov}_L}N+\mathrm{cap}(V_H)\ \ge\ \Big(\frac{1-\delta}{1+\delta}\Big)^2(1-\cos\theta),\qquad\text{so}\qquad M\,\pi_k(T)\ \ge\ N\Big[\Big(\frac{1-\delta}{1+\delta}\Big)^2(1-\cos\theta)-\mathrm{cap}(V_H)\Big].$$
*Proof.* Write $\phi=x+y$, $x\in V_L$, $y\in V_H$. Then $\lVert x+y\rVert^2\ge\lVert x\rVert^2+\lVert y\rVert^2-2\cos\theta\lVert x\rVert\lVert y\rVert\ge(1-\cos\theta)(\lVert x\rVert^2+\lVert y\rVert^2)$, so $\lVert x\rVert^2+\lVert y\rVert^2\le(1+\delta)^2/(1-\cos\theta)$. By (F1), (F2) and $\lvert\langle\psi,y\rangle\rvert\le\lVert y\rVert\sqrt{\mathrm{cap}(V_H)}$, Cauchy–Schwarz in $\mathbb R^2$ gives $1-\delta\le\sqrt{\mathrm{Cov}_L/N+\mathrm{cap}(V_H)}\,\sqrt{\lVert x\rVert^2+\lVert y\rVert^2}$. Combine; finally $\mathrm{Cov}_L\le M\pi_k(T)$. $\square$

The orthogonal version ($\mathrm{cap}(V)=\lVert P_{V_L}\psi\rVert^2+\lVert P_{V\ominus V_L}\psi\rVert^2$) is a tautology, since $V\ominus V_L$ is not stabilizer-spanned. Theorem 5.3 pays the angle and keeps $V_H$ spanned by high-dimensional states.

**Proposition 5.4 (when $\mathrm{cap}(V_H)$ is small) [Ref+fix: 05 Prop 2.5, 07 §3b–c].**
- (i) *Fattenings.* If, after permuting qubits, $V_H\subseteq\mathbb C^{2^{n-D}}\otimes\ket\sigma$ with $\sigma$ a state on $D\ge2k$ qubits of flat modulus $2^{-D/2}$, then $\mathrm{cap}(V_H)\le\binom Dk2^{-D}$, however ill-conditioned $V_H$ is (tight at $n=D$, $\sigma=\ket+^{\otimes n}$).
- (ii) *Weighted conditioning.* For any stabilizer basis $(s_h)_{h\in H'}$ of $V_H$: $\mathrm{cap}(V_H)\le\lvert H'\rvert\max_ha_h^22^{-d_h}/(N\lambda_{\min}(G_{H'}))$. If all $d_h>T$, then $\max_ha_h^22^{-d_h}\le\omega_k(T):=\max_{d>T}\pi_k(d)^22^{-d}$, which is $\lesssim T^{2k}2^{-T}/(k!)^2$ for $T\ge T_0(k)\approx3.4k$.

*Proof.* (i) For $w=v\otimes\sigma$ with $v$ a unit vector, $\langle\psi,w\rangle=N^{-1/2}\sum_yv(y)\sum_{\lvert z\rvert=k-\lvert y\rvert}\sigma(z)$, and the inner sum has modulus $\le b(y):=\binom D{k-\lvert y\rvert}2^{-D/2}$. So $\lvert\langle\psi,w\rangle\rvert^2\le N^{-1}\sum_yb(y)^2\le N^{-1}\max_yb(y)\sum_yb(y)$, and $\sum_y\binom D{k-\lvert y\rvert}=\sum_j\binom{n-D}j\binom D{k-j}=N$ (Vandermonde). Hence $\le2^{-D}\max_j\binom D{k-j}=\binom Dk2^{-D}$ for $D\ge2k$. (ii) $\lvert\langle\psi,\sum c_hs_h\rangle\rvert\le N^{-1/2}\sum\lvert c_h\rvert a_h2^{-d_h/2}\le N^{-1/2}\lVert c\rVert\sqrt{\lvert H'\rvert\max_ha_h^22^{-d_h}}$ and $\lVert c\rVert^2\le\lVert y\rVert^2/\lambda_{\min}$. $\square$

**Fix [07].** (i) does **not** make "any fattening" satisfy the hypothesis of Cor 5.5: that needs $D\ge\log_2\frac1{1-\cos\theta}+k\log_2D+2\log_2\frac{1+\delta}{1-\delta}+O(1)$, i.e. $D\gtrsim(3-5s)\log_2n$ in Cor 5.5's regime. In (ii) the basis states must all have dimension $>T$ (straightening inside $V_H$ can produce low-dimensional states, which then belong to $V_L$).

**Corollary 5.5 ($k=5$ reduction) [Ref+fix: 05 Cor 2.4, 07 §3d].** Suppose a $\delta$-approximant of $D^n_5$ admits a split at $T=n^s$ ($s<3/5$, $T\ge T_0\approx10$) with $1-\cos\theta\ge n^{5s-3+2\epsilon}$ and $\mathrm{cap}(V_H)\le\tfrac12(\frac{1-\delta}{1+\delta})^2(1-\cos\theta)$. Then $M\ge c(\frac{1-\delta}{1+\delta})^2n^{2+2\epsilon}$. For $T=C\log n$ the angle hypothesis must read $1-\cos\theta\ge n^{-3+2\epsilon}(\log n)^5$.
*Proof.* Theorem 5.3 with $\pi_5(T)\le D(T)\le2T^5/120$ ($T\ge T_0$) and $N\ge n^5/240$. $\square$

**Remark (the band has no known witness) [Ref: 07 §4].** In the round-21 nested chain the presented-basis split has $1-\cos\theta\le2^{-(t-T)}$, but $\{\mathbf 1_{A_t},\hat s_1,\dots,\hat s_t\}$ is an orthogonal stabilizer basis of the same span (from $\delta_0=2^{-t}\mathbf 1_{A_t}+\sum_{j\le t}2^{-j}\hat s_j$), so after re-basing $\theta=\pi/2$. The plane chain and route 47's flat-fattened leakage chain span coordinate subspaces (downward induction peeling point masses). So the band obstruction (high terms of dimension in $(T,T+O(\log M)]$ cancelling low junk) has **no witness modulo re-basing**; a candidate must stay ill-conditioned in every stabilizer basis (rigid spans are the natural place).

### 5.1 Layer-weighted straightening (corrected)

For a linearly independent family $S=(s_l)$ of stabilizer states, with $a_l=\lvert A_l\cap\Lambda_k\rvert$, put
$$\mu(S)=\inf\Big\{\frac{\lVert\sum_lc_ls_l\rVert^2}{\sum_la_l^22^{-d_l}\lvert c_l\rvert^2}\ :\ \sum_la_l^22^{-d_l}\lvert c_l\rvert^2>0\Big\},\qquad\mu^+(V)=\max_S\mu(S)$$
over stabilizer bases $S$ of a stabilizer-spanned $V$, and $\mu^+_{\inf}(r)=\inf\{\mu^+(V):\dim V=r\}$.

**Theorem 5.6 (layer-weighted straightening, corrected) [Ref+fix: 05 Thm 3.3 is WRONG as stated; corrected form from 07 §7a].**
- (a) For every $\delta$-approximant with $M$ terms and span $V$: $M\ge\dim V\ge\big(\frac{1-\delta}{1+\delta}\big)^2N\,\mu^+(V)$.
- (b) $\chi_\delta(D^n_k)\ge\big(\frac{1-\delta}{1+\delta}\big)^2N\,\mu^+_{\inf}(\chi_\delta(D^n_k))$.
- (c) $\mu(S)\ge\lambda_{\min}(G_S)/\max_la_l^22^{-d_l}\ge\lambda_{\min}(G_S)/\rho_k$, so $\mu^+(V)\ge\Lambda^+(V)/\rho_k$ and, since $N/\rho_k=1/F$, (b) contains the robust `thm:straighten` of the paper for $D^n_k$ (more generally for flat targets; not for general targets nor for the $\delta=0$ extent version).

**The original statement is false.** It read "for every $\delta$-approximant with span $V$, $\chi_\delta\ge(\frac{1-\delta}{1+\delta})^2N\mu^+(V)$". Counterexample (07): $\phi=\psi$ in the point basis $\{\delta_x\}_{x\in\Lambda_k}$ has $\mu=1$, hence $\mu^+\ge1$, and the statement would give $\chi_\delta\ge(\frac{1-\delta}{1+\delta})^2N$; but pairing the points of $\Lambda_k$ into affine lines gives $\chi(D^n_k)\le\lceil N/2\rceil$ (at $k=1$, $\chi(W_n)=\lceil n/2\rceil$). Contradiction for $\delta=0.1$, $N\ge7$. The error: the proof bounds the size of **this** approximant, not $\chi_\delta$.

*Proof.* (a) Let $S'$ be any stabilizer basis of $V$ (it exists since $V$ is spanned by the terms), $r=\dim V\le M$, and write $\phi=\sum_lc_ls'_l$. With $M_+\le r$ the number of $l$ with $a_l>0$, (F1) and Cauchy–Schwarz give
$$1-\delta\le N^{-1/2}\sum_l\lvert c_l\rvert a_l2^{-d_l/2}\le N^{-1/2}\sqrt{M_+}\Big(\sum_la_l^22^{-d_l}\lvert c_l\rvert^2\Big)^{1/2}\le N^{-1/2}\sqrt r\,\frac{\lVert\phi\rVert}{\sqrt{\mu(S')}}\le N^{-1/2}\sqrt r\,\frac{1+\delta}{\sqrt{\mu(S')}}.$$
(If the middle sum is $0$ then $\langle\psi,\phi\rangle=0$, impossible.) Maximise over $S'$. (b) An optimal $\delta$-approximant has $\chi_\delta$ linearly independent terms (a dependent term could be dropped), so its span has dimension exactly $\chi_\delta$; apply (a). (c) $\sum_la_l^22^{-d_l}\lvert c_l\rvert^2\le\max_la_l^22^{-d_l}\lVert c\rVert^2\le\max_la_l^22^{-d_l}\lVert\sum c_ls_l\rVert^2/\lambda_{\min}(G_S)$, and $a_l^22^{-d_l}\le\rho_k$. $\square$

**Remark 5.7 (the target-free proxy $\mu_k$) [Ref+fix: 05 §3.2–3.3, 07 §7b–c; proofs in 05, not rewritten].** Write $G_S=D_SM_SD_S$ with $D_S=\mathrm{diag}(2^{-d_l/2})$ and $M_S$ the integral Gram matrix (entries in $\mathbb Z[i]$, diagonal $2^{d_l}$), and $\Pi=\mathrm{diag}(\pi_k(d_l))$. Then $\mu(S)\ge\mu_k(S):=\lambda_{\min}(\Pi^{-1}M_S\Pi^{-1})$.
- Correct form of 05's Sketch: $\mu_k\ge\lambda_{\min}(G)/\rho_k$ always; $\mu_k\le\lambda_{\min}(G)$ when $\pi_k(d_l)\ge2^{d_l/2}$ for all $l$ (at $k=5$, $d\lesssim60$). The claim "$\mu_k=\lambda_{\min}(G)/\rho_k$ exactly in bounded dimension" is wrong (the point basis has $\mu_k=1$).
- Towers: for rigid $V$ with integral Gram $M_V$, $\lambda_{\min}(M_V)^m/\max\pi_k^2\le\mu_k^+(V^{\otimes m})\le\lambda_{\min}(M_V)^m$, and $\mu_k^+$ is non-increasing in $r$. For $V_\ast=\mathrm{span}(\ket{000},\ket{{+}{+}{+}})$, $M=\begin{pmatrix}1&1\\1&8\end{pmatrix}$, $\lambda_{\min}=(9-\sqrt{53})/2\approx0.85995$, tower exponent $\log_2(1/0.85995)\approx0.2177$ (against $0.6293$ for $\Lambda^+$). **This is an obstruction for $\mu_k$ only, not for the target-relative $\mu$** (tower states may have $a_l\ll\pi_k(d_l)$). Whether the paper's $1.0458$ tower obstructs $\mu_k$ depends on the dimension profile of the $\Lambda^+(3)=(3-\sqrt3)/4$ extremiser (common dimension $\ge2$: no decay; common dimension $1$ impossible; mixed $(0,3,3)$ possible): **Open, computation requested**.
- If $\mu^+_{\inf}(r)\gtrsim r^{-\beta}$ then Theorem 5.6(b) gives $\chi_\delta(D^n_k)=\Omega(n^{k/(1+\beta)})$.

---

## 6. Constructions: the efficiency-14 tile and the 16/15 sieve pair

### 6.1 The mod-4 sieve on a 7-set

Let $B\subseteq[n]$ with $\lvert B\rvert=7$ and $A_B=\{x:\mathrm{supp}\,x\subseteq B,\ \lvert x\rvert\text{ odd}\}$, a $6$-dimensional flat (the odd coset). On $A_B$ the weights are $1,3,5,7$ and $i\cdot i^{\lvert x\rvert}$ equals $-1,+1,-1,+1$ there, so
$$\mathbf 1\big[x\subseteq B,\ \lvert x\rvert\equiv3\ (4)\big]=\tfrac12\big(\mathbf 1_{A_B}+i\,i^{\lvert x\rvert}\mathbf 1_{A_B}\big)=\mathbf 1_{\Lambda_3(B)}+\delta_{1_B},$$
where $\Lambda_3(B)$ is the set of $35$ triples inside $B$ and $1_B$ is the all-ones vector on $B$ (weight $7$). Both $\mathbf 1_{A_B}$ and $i^{\lvert x\rvert}\mathbf 1_{A_B}$ are stabilizer states ($i^{\lvert x\rvert}=\prod_ji^{x_j}$ is $\mathbb Z_4$-linear). Equivalently, on odd weights $i\,i^{\lvert x\rvert}=-(-1)^{e_2(x)}$, the paper's `lem:sieve`.

**Theorem 6.1 (efficiency-14 tile) [Coord: 02 §3.2; re-derived here; not refereed].**
- (a) If $B,B'$ are 7-sets with $\lvert B\cap B'\rvert\le2$, then $\mathbf 1_{\Lambda_3(B)}+\mathbf 1_{\Lambda_3(B')}$ (70 distinct triples) is a combination of $5$ stabilizer states.
- (b) $\chi(D^n_3)\le\frac1{14}\binom n3(1+o(1))$ as $n\to\infty$. (The paper has $\tfrac1{12}$, `thm:layerrecords`.)

*Proof.* (a) By §6.1, $\mathbf 1_{\Lambda_3(B)}+\mathbf 1_{\Lambda_3(B')}=\tfrac12(\mathbf 1_{A_B}+i\,i^{\lvert x\rvert}\mathbf 1_{A_B})+\tfrac12(\mathbf 1_{A_{B'}}+i\,i^{\lvert x\rvert}\mathbf 1_{A_{B'}})-(\delta_{1_B}+\delta_{1_{B'}})$. The last term is a stabilizer state: $\{1_B,1_{B'}\}$ is an affine line ($1_B\ne1_{B'}$). The triple sets are disjoint since a common triple would give $\lvert B\cap B'\rvert\ge3$. (b) By Rödl's nibble (or Keevash's existence of designs $S(3,7,n)$ for admissible $n$), there is a family $\mathcal B$ of 7-subsets of $[n]$, pairwise meeting in $\le2$ points, whose triple sets are pairwise disjoint and cover all but $o(n^3)$ triples. Pair up the blocks arbitrarily (at most one left over, costing $3$ terms), use (a) on each pair, and cover each uncovered triple $x$ by the point state $\delta_x$. Since the triple sets are disjoint, the sum is exactly $\mathbf 1_{\Lambda_3}$, with $5\lvert\mathcal B\rvert/2+3+o(n^3)\le\frac5{70}\binom n3+o(n^3)$ terms. $\square$

The junk points $1_B$ (weight 7) are cancelled **exactly**, at cost $\tfrac12$ term per block. Route 02 (Lemma 3.4, not refereed) shows that with pairwise $\le2$-intersecting 7-blocks no 2-flat passes through $\ge3$ junk points, so 14 is the ceiling of this family. Route 02 also records $c^\ast_5\le c^\ast_2c^\ast_3\le\frac{19}{120}\cdot\frac1{14}=\frac{19}{1680}$ via supermultiplicativity of efficiency and round 21's $120/19$ record (**not checked**). Relative to capture, exact tiles are weak: $14/\rho_3\le14/28.125\approx0.50$.

### 6.2 The 16/15 sieve pair (capture above $MF$ at $k=3$, conditionally)

**Proposition 6.2 [Coord: 02 Cor 4.3, arithmetic re-checked by referee 09 §4 and here; not separately refereed].** Let $n\ge10$, $B$ a 10-set, $A$ the odd coset of $\mathbb F_2^B$ ($\dim9$), $s_+=2^{-9/2}\mathbf 1_A$ and $s_-=2^{-9/2}(-1)^{e_2(x)}\mathbf 1_A$.
- (a) $\mathrm{cap}\big(\mathrm{span}(s_+,s_-)\big)=60/N$ exactly.
- (b) If $B_1,\dots,B_P$ are 10-sets pairwise meeting in $\le2$ points, the $M=2P$ states $s^{B_i}_\pm$ capture at least $60P/N=30M/N$.
- (c) Hence $\mathrm{cap}_M(D^n_3)/(MF)\ge30/\rho(\Lambda_3)$ for these $M$. Since this subcube gives $\rho(\Lambda_3)\ge\binom{10}3^2/2^9=28.125$, the ratio is at most $16/15$, with equality iff $\rho(\Lambda_3)=28.125$ (Conjecture 1.4). **It refutes $\mathrm{cap}_M\le MF$ at $k=3$ iff $\rho(\Lambda_3)<30$**, which is not known for $n\ge10$.

*Proof.* On odd weights $w=1,3,5,7,9$, $(-1)^{e_2}=(-1)^{\binom w2}=+,-,+,-,+$. So $F_B:=\tfrac12(\mathbf 1_A-(-1)^{e_2}\mathbf 1_A)=\mathbf 1[x\subseteq B,\ \lvert x\rvert\in\{3,7\}]$ lies in the span, with $\lVert F_B\rVert^2=\binom{10}3+\binom{10}7=240$ and $\langle F_B,\mathbf 1_{\Lambda_3}\rangle=120$, so the capture is $\ge120^2/(240N)=60/N$. Exactly: $g=\langle s_+,s_-\rangle=2^{-9}\sum_{w\text{ odd}}(-1)^{\binom w2}\binom{10}w=(10-120+252-120+10)/512=\tfrac1{16}$, the target overlaps are $(a,-a)$ with $a^2=120^2/(2^9N)$, and $\mathrm{cap}=(a,-a)G^{-1}(a,-a)^T=2a^2/(1-g)=60/N$. (b) The $F_{B_i}$ are supported on 3- and 7-subsets of $B_i$, and two blocks sharing $\le2$ points share none, so the $F_{B_i}$ are pairwise orthogonal and the capture of their span is $\sum_i60/N$. (c) $F=\rho(\Lambda_3)/N$. $\square$

*Mechanism.* A same-support pair with **positive** overlap $1/16$ and **opposite** target signs (since $(-1)^{e_2}=-1$ on weight 3): capture $2a^2/(1-g)$. It is a Gershgorin-scale constant, not a growing factor, and the packing saturates at capture $\le\tfrac12$ (each $F_B$ has half its mass on weight 7). At $k=5$ the analogous gain has the wrong sign at the fidelity-optimal sizes (route 02 Remark 4.4, not refereed: best symmetric ratio $0.9965$). The 32/31 even-$k$ mechanism (disjoint 6-sets through the origin) is impossible at odd $k$; this is a different, odd-$k$ mechanism.

---

## 7. The open residual and the conjectures

### 7.1 What is proved (all class theorems, none transfers)

| class | bound | exponent | source |
|---|---|---|---|
| all terms of dimension $\le d_{\max}$ | $M\ge(1-\delta^2)N/D(d_{\max})$ | $\beta=k(1-\gamma)$ for $d_{\max}=n^\gamma$ | Cor 2.3 |
| overlap components = single-flat clusters (group/post-R5; arbitrary of size $\le L$), low-dimensional components, pairs | $\Omega_k(n^k/\log^kn)$ | $a=1+o(1)$ | Thm 3.8 |
| private fraction $\ge\eta$ / Kraft sums $\le1-\eta$ | $\mathrm{cap}\le MF/\eta$ | $a=1$ | Cor 4.3, 4.5 |
| pairwise support intersections of dimension $\le t$ | $\Omega_k(n^k/(t+\log n)^k)$ | $a=1+o(1)$ for $t=\mathrm{polylog}$ | Thm 4.4 |
| no triple points, no agreeing pairs | $\mathrm{cap}\le3.414MF$ | $a=1$ | Cor 4.8 |
| relative-radical-$\le r$ clusters meeting in dimension $\le t$ | $\Omega_k(n^k/(2^{r/2}+(t+\log n)^k))$ | $a=1+o(1)$ | Cor 4.13 |
| high part a fattening with $D\gtrsim(3-5s)\log n$, or well conditioned to $2^{-n^s}$, plus an angle bound | $n^{2+2\epsilon}$ at $k=5$ | conditional | Cor 5.5 |

### 7.2 The residual, stated precisely

By Theorem 4.14$'$, Corollary 2.4 and Proposition 5.2, every family $\mathcal S$ with $\mathrm{cap}_{\mathcal S}(D^n_k)\ge1-\delta^2$ and $M\le(1-2^{-1/2})(1-\delta^2)/(8F)$ contains a sub-family $\mathcal H$ (the clean-heavy pieces of dimension $\ge D_\ast$) such that:
- (R1) every piece of $\mathcal H$ has dimension $\ge D_\ast$, where $D_\ast+1\ge\frac nk(\frac{1-\delta^2}{8M})^{1/k}$; for $M=n^{2+\epsilon}$ this is $n^{1-(2+\epsilon)/k}$ up to constants ($n^{1/3-\epsilon/3}$ at $k=3$, $n^{3/5-\epsilon/5}$ at $k=5$);
- (R2) the supports of $\mathcal H$ cover $\ge\tfrac18(1-\delta^2)N$ points of $\Lambda_k$, while each piece has only a fraction $\le D(d)2^{-d}$ of its mass there;
- (R3) every $j\in\mathcal H$ has more than half of $B_j$ inside $Q$: triple-cover regions, or intersections $W_{jl}$ on which $\overline{\omega_j}\omega_l$ is constant; so $\sum_{l:(j,l)\text{ non-clean}}2^{-\mathrm{codim}_{B_j}W_{jl}}>\tfrac12$, and some non-clean partner meets $B_j$ in codimension $<1+\log_2M$;
- (R4) $\mathcal S$ lies in none of the classes of §7.1 with the relevant parameters (Theorem 4.14 item 4); in particular it is not a union of support-disjoint single-flat clusters, and its high-dimensional pieces have pairwise intersections of dimension $\ge n^{1-2/k-o(1)}$ somewhere;
- (R5) for every threshold $T$, the approximant either has high-part $\ell_1$ coefficient mass $\ge2^{T/2}/\mathrm{poly}(n)$ or cancels the junk of a low part of norm $\ge c\sqrt{N/(M\pi_k(T))}$ (Prop 5.2).

**Open Problem 7.1 (phase-agreeing high-dimensional webs).** Decide whether a family satisfying (R1)–(R4) with $M\le n^{2+\epsilon}$ (fixed $k\ge3$, small fixed $\epsilon>0$) can capture a constant. A negative answer for all such families, at one fixed $k$, is exactly what the program needs (§1.5–1.6), since families outside the residual are already excluded. Configurations known to be *not* covered: **hub-like webs**, pieces with about $2^c$ phase-agreeing partners at codimension $c$ for some $c\le\log_2M+O(1)$, the hull drifting across the web ("drifting covers"). No construction of this type with any gain is known. Two halves:
- (a) *Phase-consistent webs (phase-free).* If the agreeing overlaps glue to one global unimodular function $\Phi$, i.e. $\tau_j=c_j\Phi\,2^{-m_j/2}\mathbf 1_{B_j}$ on $\mathcal H$, then for $v=\Phi f$ with $f\in\mathrm{span}\{\mathbf 1_{B_j}\}$: $\lvert\langle v,u\rangle\rvert\le N^{-1/2}\lVert f\mathbf 1_{\Lambda_k}\rVert_1$ and $\lVert v\rVert=\lVert f\rVert$. So it suffices to show: **for $M$ flats of dimension $\ge n^{1-2/k}$ and $f$ in the span of their indicators, $\lVert f\mathbf 1_{\Lambda_k}\rVert_1^2\le C_kM\,\mathrm{polylog}(M)\,\rho_k\lVert f\rVert_2^2$** [New reduction, elementary; the inequality is Open]. It is an inclusion–exclusion problem on flat arrangements with no Gauss sums; for $M=1$ it is the definition of $\rho_k$. (Route 10.)
- (b) *Non-consistent agreement* (agreement cocycles with nontrivial holonomy), and triple-cover regions. Open. A $\mu$-piece agreement lemma (a dimension-free $\lambda_{\min}\ge f(\mu)$ for $\mu$ pairwise non-proportional stabilizer states on one flat) would make all non-agreeing regions of bounded multiplicity private.

Related open cores (all Open):
- **Common-support Nikolskii (04 Conj 3.2):** $c_V\le CN^22^{-d}$ for all $N$ Clifford phases on $\mathbb F_2^d$. Under $H^{\otimes d}$ it is equivalent to round 21's CCP for relatively nondegenerate pieces without R5 (03 Prop 7.1, refereed Correct by 09 after fixing "radical" to mean the radical of the symmetric, non-alternating form $\beta(a,y)=\tfrac12(Q(a\oplus y)-Q(a)-Q(y))\bmod2$ of the $\mathbb Z_4$ phase $i^Q$). For the layer the weak form $c_V\le N^a2^{-\epsilon d}$ suffices (then $N_{\rm layer}\mathrm{cap}\le\min(D(d),N^a2^{-\epsilon d}D(d)^2)=O_{k,a,\epsilon}(\log^kN)$), and only $N\ge d/6$ with large relative radicals is open (Prop 3.2(b) covers $N\le d/6$).
- **Pointwise CCP (PCCP$_a$):** if $N$ states all have dimension $\ge d$ then $c_V\le CN^a2^{-d}$. Needs $a\ge2$ (tensored $\delta_0$ gadget). Under it, families with all terms of dimension $\ge k\log_2n+a\log_2M+\log_2C+2$ capture $\le\tfrac14$ [06's corrected threshold; 04's original $(k+a)\log_2n$ threshold is wrong for $M\gg n$], and the problem reduces to an empty dimension window of width $(a+1)\log_2M+O(1)$ inside $[k\log_2n+a\log_2M,\ n^{1-2/k-\epsilon}]$, which pigeonhole does not supply for $M\approx n^2$.

### 7.3 Conjectures and what each would give

**Conjecture 7.2 (near-linear capture; route 04 Conj 7.3).** For each $k$ there is $C_k$ with $\mathrm{cap}_M(D^n_k)\le C_kM\log^k(M+1)\,F(D^n_k)$ for all $n,M$.

**Conjecture 7.3 (linear capture; route 02 Conj 6.8).** $\mathrm{cap}_M(D^n_k)\le C_kMF(D^n_k)$ for all $n,M$. Necessarily $C_2\ge32/31$ and $C_3\ge30/\rho(\Lambda_3)$ ($=16/15$ under Conjecture 1.4). $C_5=1$ is plausible (route 02; no gain found at $k=5$).

**Conjecture 7.4 (what suffices).** At one fixed $k$: $\mathrm{cap}_M(D^n_k)\le CM^aF$ for all $M$ with some $a<k/2$ ($a<3/2$ at $k=3$, $a<5/2$ at $k=5$); or $\mathrm{cap}_M\le CM^an^{-b}$ with $b/a>2$; or merely: no family of $M\le n^{2+\epsilon}$ stabilizer states captures a constant (Open Problem 7.1).

**Implications (Proved; elementary).**
- Conjecture 7.2 at fixed $k$ $\Rightarrow$ for every constant $\delta<1$: $1-\delta^2\le C_kM\log^k(M+1)\rho_k/N$ with $M<N$ WLOG, so $\chi_\delta(D^n_k)\ge(1-\delta^2)N/\big(C_k\rho_k(k\log_2n+1)^k\big)=\Omega_k(n^k/\log^kn)$; the same holds at $\delta=n^{-C}$ (monotonicity), so by §1.6 $\chi(\ket T^{\otimes m})=\tilde\Omega_k(m^k)$: **cubic at $k=3$**, and superpolynomially growing exponents if it holds for every fixed $k$.
- Conjecture 7.3 $\Rightarrow$ the same without the logarithm in the Dicke bound: $\chi_\delta(D^n_k)\ge(1-\delta^2)/(C_kF)$, Conjecture H on the layer at constant $\delta$.
- Conjecture 7.4 with exponent $a$ $\Rightarrow$ $\chi_\delta(D^n_k)\ge((1-\delta^2)/(CF))^{1/a}=\Omega_k(n^{k/a})$ $\Rightarrow$ $\chi(\ket T^{\otimes m})=\tilde\Omega(m^{k/a})$, beating the record $\tilde\Omega(m^2)$ iff $a<k/2$.
- A proof on any **restricted class** (§7.1) gives none of these: the transfer quantifies over all approximants.

**Evidence.** Conjectures 7.2 and 7.3 hold (the second with the listed constants, up to polylog) on every class of §7.1 and on every family of the round-23 zoo (packed extremisers, sieve pairs, exact tiles, Fourier and Kerdock clusters, sliding windows, drifting chains with codimension-$\ge2$ steps, fat paths, products); best constants $16/15$ at $k=3$ (conditional on $\rho_3$) and $1$ at $k=5$. No family with growing $\mathrm{cap}/(MF)$ is known.

**Calibration (route 02 §8.5, not refereed).** At $k=1$ everything specialises to $W_n$ ($D(d)=d+1$, $\rho_1=9/4$), and $\chi_\delta(W_n)=\Omega(n)$ at constant $\delta$ appears to be open, although $\chi(W_n)=\lceil n/2\rceil$ exactly. Any argument for the residual should be run at $k=1$ first.

---

## Hand-back

**Consolidated (with complete proofs, all referee fixes applied).**
1. Setup: capture formulation, flat targets, $F=\rho_k/N$, the restriction property (Lemma 1.3, the one place flatness is used), Clifford phases on flats (Fact 1.1), autocorrelation of Clifford phases (Lemma 1.2), post-R5 as a hypothesis, the transfer and why class theorems do not transfer.
2. §2: polynomial rigidity $\lvert A\cap\Lambda_k\rvert\le\binom d{\le k}$ [Coord]; coverage $\mathrm{cap}_S\le N^{-1}\sum_l\min(D(d_l),\sqrt{\rho_k}2^{d_l/2})$ [Coord]; dimension $\le n^{1-2/k-\epsilon}$ forces $M=\Omega(n^{2+k\epsilon})$ [Coord].
3. §3: point capture for groups ($N^22^{-d}$, sharp), arbitrary $N$ phases ($2^{3(N-1)-d}$), post-R5 and bounded relative radical (direct Gershgorin proof of 06, not route 42); transfer Lemma 3.3; polylog amplification in a uniform form (Thm 3.4, Cor 3.5); refinement and nested chains with 06's fixes; the overlap-component class with type (a$'$) (Thm 3.8, Cor 3.9) and the scope restriction on mixed components. [Ref: 06]
4. §4: private Gram, private-mass theorem with the flat-target caveat, Cor 4.3 with the balanced two-type 32/31 sharpness, bounded intersections with the descriptive fix (pieces of dimension $>(n+t)/2$ are pairwise disjoint), Kraft criterion with corrected commentary, agreement lemma with the $\mathbb Z_4$ restriction line, clean theorem, Cor 4.8 without the false containment claim, block theorem, cluster theorem ($M_{\rm big}$ counts pieces), cluster class, anatomy items 1–3, item 4 restated as the contrapositive with explicit thresholds, the informal version marked Open, and the clean anatomy with the corrected constant. [Ref: 09]
5. §5: amplitude-priced deletion and gap corollary, junk dichotomy (wording fix), angle-priced coverage (any low family), fattening and weighted-conditioning bounds with 07's quantitative fix, the $k=5$ reduction with cosmetic fixes, and the **corrected** layer-weighted straightening (Thm 5.6: $M\ge\dim V\ge(\frac{1-\delta}{1+\delta})^2N\mu^+(V)$, hence $\chi_\delta\ge(\cdot)^2N\mu^+_{\inf}(\chi_\delta)$), with the counterexample to the original. [Ref: 07]
6. §6: $\chi(D^n_3)\le\frac1{14}\binom n3(1+o(1))$ [Coord, re-derived]; the 16/15 sieve pair with exact capture $60/N$ [Coord, re-derived].
7. §7: residual (R1)–(R5), Open Problem 7.1 with a phase-free sufficient inequality for the phase-consistent half, the related open cores (Nikolskii, PCCP with 06's corrected threshold), Conjectures 7.2–7.4 and their exact consequences via the transfer.

**Issues found while rewriting.** No error found in any refereed item beyond those the referees already flagged (all applied). Points to note:
- **16/15 dependence is sharper than stated in 02/REPORT.** The ratio is exactly $30/\rho(\Lambda_3)$; it refutes $\mathrm{cap}_M\le MF$ at $k=3$ iff $\rho(\Lambda_3)<30$, not only under $\rho(\Lambda_3)=28.125$ (§6.2).
- **Minor gap in 04 Lemma 3.1 (harmless).** 04 writes "$\omega^4=1$, so $\Gamma\cong\mathbb Z_2^a\times\mathbb Z_4^b$". With Clifford phases defined up to arbitrary unimodular constants, a finite group of them can have cyclic factors of other orders (e.g. a constant cube root of unity). The bound $N^22^{-d}$ still holds: Prop 3.2(a) here decomposes into arbitrary cyclic factors (degree sum $\le3\le2\log_2o$ for $o\ge3$, and $2$ for $o=2$).
- **03 Cor 2.3 "strictly contains the paper's Cor multiplicity"**: not checked by 09 against `main.tex`; omitted here.
- **Theorem 4.14 item 4**: only the contrapositive form is proved. The "heavy part" version is recorded as Open.
- 04's uniform constant: Cor 3.5 uses $4\log_2N+4$ (post-R5) instead of 04's $4\log_2(N+1)+4$; both are valid.

**Not refereed and flagged as such:** Theorem 6.1 and Proposition 6.2 (coordinator-verified, re-derived here); Corollary 2.4 and the non-clean-partner clause of Theorem 4.14$'$ (new, one-line); the phase-free reduction in Open Problem 7.1(a); $c^\ast_5\le19/1680$ (not checked); the $k=1$ calibration remark.

**Best exponent.** Unconditionally for all approximants: nothing beyond the paper (coverage only). On restricted classes: $a=1+o(1)$ (i.e. $\tilde\Omega(n^k)$) for the classes of Theorems 3.8, 4.4, Corollary 4.13; $\beta=k(1-\gamma)$ for dimension $\le n^\gamma$.

**Next step.** Open Problem 7.1(a), the phase-free flat-arrangement inequality (route 10), and a test of every candidate argument at $k=1$ ($W_n$).

