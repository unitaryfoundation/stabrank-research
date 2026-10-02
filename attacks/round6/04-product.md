# R4 — the product barrier $\chi(W_m\otimes W_m)$

**Summary.** Exact values, all Proved: $\chi(W_2\otimes W_2)=1$,
**$\chi(W_3\otimes W_3)=3$**, $\chi(W_3\otimes W_4)=4$, $\chi(W_4\otimes W_4)=4$. The first is
an explicit machine-verified $3$-term decomposition (C1) matching the new lower bound T1, so
**stabilizer rank is strictly sub-multiplicative**: $3<4=\chi(W_3)^2$, the first such example in
this programme. The other two are exhaustive searches made feasible by a lifting method
(section 8) — every term of a rank-$3$ decomposition must restrict to one of the five stabilizer
states occurring in the two rank-$3$ decompositions of $g_2\otimes g_2$, which cuts the
$3.15\cdot10^8$ stabilizer states of $6$ qubits down to $41925$ candidates. On the theory side I show that the
$W$-state induction **does** tensorise in the best possible form — every $X$-type Pauli
projection of $g_{m_1}\otimes g_{m_2}$ costs two qubits in *one* block only, whatever the other
block's Pauli does (T0, machine-verified) — but that this still yields only
$\chi(W_m\otimes W_{m'})\ge\lfloor(m-1)/2\rfloor+\lfloor(m'-1)/2\rfloor+1$ (T1, a factor-$2$
improvement on the trivial bound), because *any* one-term-per-projection induction on a
$2$-parameter family is capped at $O(m)$ (T2, a barrier; this is R2's Efficiency Principle in
this special case). Over $\mathbb F_2$ the shadow **is** multiplicative,
$\rho_2(\mathbf 1_{E_m}^{\otimes2})=\lceil m/2\rceil^2$ for $m=3,4$ (F1, F2, exhaustive) — but
$\rho_2(g_2\otimes g_2)=4>3=\chi$, so the shadow is *not* a lower bound for $\chi$ here and is a
misleading guide: C1 is a minimal explicit example of a decomposition produced entirely by
carries (F3). Finally, a correction to the brief: a sub-multiplicative example does **not**
tensor up, because $(W_m\otimes W_m)^{\otimes k}\ne W_{mk}\otimes W_{mk}$; the correct
composition law is grid tiling and the exponent is governed by
$c^{\ast\ast}=\inf_{p,q}\chi(W_p\otimes W_q)/(pq)$, currently $=1/4$ and *not* improved by C1
($3/9>1/4$). Refuting Conjecture H needs $\chi(W_p\otimes W_q)/(pq)\to0$; all data so far is
consistent with $c^{\ast\ast}=1/4$, i.e. with Conjecture H holding on the Dicke family.

## 0. Target and the standing reduction

Target: $\chi(W_m\otimes W_{m'})$, which by W2 fixes the growth exponent of $\chi(D^n_2)$.
Known $\lceil m/2\rceil\le\chi(W_m\otimes W_m)\le\lceil m/2\rceil^2$.

**Reduction R (Proved).** $\chi(W_m\otimes W_{m'})=\chi(g_{m-1}\otimes g_{m'-1})$, where
$g_k=\mathbf 1_{\{\lvert x\rvert\le1\}}$ on $\mathbb F_2^k$ (support $k+1$ points).
*Proof.* Lemma "reduce" of `writeup/wstate/main.tex` gives $\mathbf 1_{E_m}=U^{-1}(g_{m-1}\otimes\ket 1)$
for a CNOT circuit $U$; tensoring the two identities and using that Cliffords and
tensoring with $\ket1$ preserve $\chi$ gives the claim. $\square$

This saves two qubits and is what makes the small cases computable: $W_m\otimes W_{m'}$ on
$m+m'$ qubits becomes $g_{m-1}\otimes g_{m'-1}$ on $m+m'-2$ qubits. In particular
$\chi(W_2\otimes W_2)=\chi(g_1\otimes g_1)=1$ ($g_1=\ket0+\ket1$), matching $\lceil2/2\rceil^2=1$.

Table of cases (target on $n=m+m'-2$ qubits, $\lvert\mathrm{supp}\rvert=mm'$):

| $(m,m')$ | state | $n$ | supp | product bound $\lceil m/2\rceil\lceil m'/2\rceil$ |
| --- | --- | --- | --- | --- |
| $(2,2)$ | $g_1\otimes g_1$ | 2 | 4 | 1 |
| $(3,3)$ | $g_2\otimes g_2$ | 4 | 9 | 4 |
| $(3,4)$ | $g_2\otimes g_3$ | 5 | 12 | 4 |
| $(4,4)$ | $g_3\otimes g_3$ | 6 | 16 | 4 |
| $(4,5)$ | $g_3\otimes g_4$ | 7 | 20 | 6 |
| $(5,5)$ | $g_4\otimes g_4$ | 8 | 25 | 9 |

## 1. The $\mathbb F_2$ shadow (task iii)

$\rho_2(f)$ = least number of affine indicators summing to $f$ over $\mathbb F_2$. The same
reduction applies verbatim (restriction to an affine subspace and affine isomorphisms
preserve affine indicators), so $\rho_2(\mathbf 1_{E_m}\otimes\mathbf 1_{E_{m'}})=\rho_2(g_{m-1}\otimes g_{m'-1})$.
Over $\mathbb F_2$ a sum of indicators is an XOR of point-set bitmasks, so exhaustive search is
a clean branch-and-bound: the lowest point of the residual lies in an odd number of the
remaining terms, hence in at least one; branch over the affine subspaces through it
(`scripts/prod_f2.py`).

**F1 (Proved, computation).** $\rho_2(\mathbf 1_{E_3}\otimes\mathbf 1_{E_3})=\rho_2(g_2\otimes g_2)=4=\lceil3/2\rceil^2$
(exhaustive: no decomposition with $3$ affine indicators on $\mathbb F_2^4$; $307$ affine subspaces).

**F2 (Proved, computation).** $\rho_2(\mathbf 1_{E_4}\otimes\mathbf 1_{E_4})=\rho_2(g_3\otimes g_3)=4=\lceil4/2\rceil^2$
(exhaustive over the $26387$ affine subspaces of $\mathbb F_2^6$: no $3$-term XOR decomposition).

So the $\mathbb F_2$ shadow is multiplicative in the first two nontrivial cases.

## 2. $\chi(W_3\otimes W_3)=3$: stabilizer rank is NOT multiplicative

**C1 (Proved, exact identity).** With $\tau(z)=(-1)^{z_1z_2}$ on $\mathbb F_2^2$ (the state $CZ\ket{++}$),
$$g_2\otimes g_2=\tfrac12\,\mathbf 1_{\mathbb F_2^4}+\tfrac12\,\tau\otimes\tau-\delta_{(11,11)},$$
an exact decomposition into **three** stabilizer states. Hence
$$\chi(W_3\otimes W_3)=\chi(g_2\otimes g_2)\le3<4=\chi(W_3)^2 .$$
*Proof.* $g_2=\mathbf 1-\delta_{11}$ and $\tau=\mathbf 1-2\delta_{11}$ pointwise, so
$\tfrac12(\mathbf 1\otimes\mathbf 1+\tau\otimes\tau)=\mathbf 1-\delta_{11}\otimes\mathbf 1-\mathbf 1\otimes\delta_{11}+2\,\delta_{11}\otimes\delta_{11}$,
while $g_2\otimes g_2=\mathbf 1-\delta_{11}\otimes\mathbf 1-\mathbf 1\otimes\delta_{11}+\delta_{11}\otimes\delta_{11}$;
subtract. All three terms are stabilizer states ($\mathbf 1=\ket+^{\otimes4}$, $\tau\otimes\tau=(CZ\otimes CZ)\ket+^{\otimes4}$,
$\delta$ a computational basis vector). $\square$
Found by exhaustive machine search (`scripts/prod_rank3.py 2 2`) and re-verified
independently (`scripts/prod_verify.py 2 2 20336 15 28784`: residual $1.8\cdot10^{-15}$, each
term stabilised by a group of $16=2^4$ Weyl operators).

**C2 (Proved, computation).** $\chi(g_2\otimes g_2)\ge3$: the same exhaustive scan found no
$1$- or $2$-term decomposition among the $36720$ stabilizer states of $4$ qubits. (This also
follows from Theorem T1 below.) Hence $\chi(W_3\otimes W_3)=3$ exactly.

### The mechanism, in general form

**C3 (Proved).** Let $\psi$ lie in a $2$-dimensional subspace $P\subseteq(\mathbb C^2)^{\otimes n}$
that contains three pairwise non-proportional stabilizer states $s_1,s_2,s_3$. Then
$\chi(\psi\otimes\psi)\le3$.
*Proof.* $\psi\otimes\psi\in\mathrm{Sym}^2P$, which is $3$-dimensional, and the squares
$s_1^{\otimes2},s_2^{\otimes2},s_3^{\otimes2}$ of three pairwise independent vectors of a
$2$-dimensional space are linearly independent in $\mathrm{Sym}^2P$ (three distinct points of
the rational normal conic $\mathbb P^1\hookrightarrow\mathbb P(\mathrm{Sym}^2P)$ are in general
position). So they are a basis of $\mathrm{Sym}^2P$ and $\psi\otimes\psi$ is a combination of
the three stabilizer states $s_i\otimes s_i$. $\square$
For $g_2$: $P=\mathrm{span}(\mathbf 1,\tau)$ contains $\mathbf 1$, $\tau$ and $\mathbf 1-\tau=2\delta_{11}$.

**C3' (Proved, general $r$).** If $\psi\in P$ with $\dim P=r$ and $P$ contains $\binom{r+1}2$
stabilizer states whose squares span $\mathrm{Sym}^2P$, then $\chi(\psi\otimes\psi)\le\binom{r+1}2$.
Since $r\ge\chi(\psi)$ always, this mechanism can gain at most the factor $2$:
$\binom{r+1}{2}\approx\chi(\psi)^2/2$. It cannot by itself give $\chi(W_m\otimes W_m)=o(m^2)$.

## 3. Theory: the $g_n$ induction does tensorise — and that is not enough (task ii)

### 3.1 $X$-sparsity tensorises (contrary to the guess in the brief)

Write $G=g_{m_1}\otimes g_{m_2}$ on $\mathbb F_2^{m_1}\oplus\mathbb F_2^{m_2}$, and
$Q=W_{(a,b)}$ with $a=(a_1,a_2)$, $b=(b_1,b_2)$; then $Q=Q_1\otimes Q_2$ with $Q_i=W_{(a_i,b_i)}$ and
$$\Pi_{\epsilon Q}G=\tfrac12\big(g_{m_1}\otimes g_{m_2}+\epsilon\,(Q_1g_{m_1})\otimes(Q_2g_{m_2})\big).$$

**T0 (Proved). Tensorised $X$-sparsity.** Let $m_1\ge2$ and $a_1\ne0$ (the case $a_2\ne0$ is
symmetric). Then $\chi(\Pi_{\epsilon Q}G)\ge\chi(g_{m_1-2}\otimes g_{m_2})$ for every $a_2,b_1,b_2,\epsilon$.
*Proof.* Permuting block-1 coordinates we may assume $a_{1,m_1}=1$, $a_1=(\bar a_1,1)$.
Restricting the block-1 coordinate $x_{1,m_1}=0$, exactly as in Lemma $X$-sparsity,
$(Q_1g_{m_1})\lvert_{x_{1,m_1}=0}=\theta\,\delta_{\bar a_1}$, so
$$\Pi_{\epsilon Q}G\big\lvert_{x_{1,m_1}=0}=\tfrac12\Big(g_{m_1-1}\otimes g_{m_2}+\epsilon\theta\,\delta_{\bar a_1}\otimes(Q_2g_{m_2})\Big),$$
whatever $Q_2$ is: the correction lives on the single block-1 fibre over $\bar a_1$. Now use one
more restriction in block 1 only: if $\lvert\bar a_1\rvert\ge1$ pick $p$ with $\bar a_{1,p}=1$ and
restrict $x_{1,p}=0$, which deletes that fibre and leaves $\tfrac12 g_{m_1-2}\otimes g_{m_2}$;
if $\bar a_1=0$ restrict block 1 to its odd-weight hyperplane and apply the CNOT of
Lemma reduce, which deletes the fibre over $0$ and again leaves
$\tfrac12g_{m_1-2}\otimes g_{m_2}$. Restrictions and Cliffords do not increase $\chi$. $\square$
Verified by machine over all $(a,b,\epsilon)$ for $(m_1,m_2)=(3,3)$ ($7168$ cases) and $(4,3)$
($30720$ cases): `scripts/prod_xsparse_check.py`, zero failures.

So **the adversary cannot force a loss in both coordinates**: the "$a_1\ne0$ and $a_2\ne0$"
case, which the brief expected to be the bad one, is no worse than $a_2=0$, because the whole
reduction happens inside block 1 and never looks at $Q_2$. There is no analogue here of round
4's Bell-pair cap; the product structure is *not* what breaks.

### 3.2 The lower bound this yields

**T1 (Proved).** $\chi(g_{m_1}\otimes g_{m_2})\ge\lfloor m_1/2\rfloor+\lfloor m_2/2\rfloor+1$, i.e.
$$\chi(W_m\otimes W_{m'})\ \ge\ \Big\lfloor\tfrac{m-1}2\Big\rfloor+\Big\lfloor\tfrac{m'-1}2\Big\rfloor+1
\qquad\Big(\ \ge m-1\ \text{ for }m'=m\Big).$$
*Proof.* Induction on $m_1+m_2$. If $m_i\le1$ for some $i$ then $g_{m_i}$ is a stabilizer state
($g_0=\delta_0$, $g_1=\ket0+\ket1$) and $\chi=\chi(g_{m_{3-i}})=\lfloor m_{3-i}/2\rfloor+1$, which is
the claim. If $m_1,m_2\ge2$, apply projection–separation with $L_0=L_Z$: either
$\chi\ge\lvert\mathrm{supp}\rvert=(m_1+1)(m_2+1)$, which exceeds the claim, or
$\chi\ge1+\chi(\Pi_{\epsilon Q}G)$ for some $Q=W_{(a,b)}\notin L_Z$, i.e. $a\ne0$; then $a_1\ne0$
or $a_2\ne0$ and T0 gives $\chi(\Pi_{\epsilon Q}G)\ge\min\big(\chi(g_{m_1-2}\otimes g_{m_2}),\chi(g_{m_1}\otimes g_{m_2-2})\big)$,
which by induction is $\ge\lfloor m_1/2\rfloor+\lfloor m_2/2\rfloor$. $\square$

This is a factor-$2$ improvement on the trivial $\chi(W_m\otimes W_m)\ge\chi(W_m)=\lceil m/2\rceil$;
it says the product is at least *additive*, $\chi(W_m\otimes W_{m'})\gtrsim\chi(W_m)+\chi(W_{m'})$.
It already pins $\chi(W_3\otimes W_3)\ge3$, matching C1.

### 3.3 The real barrier: any one-term-per-projection induction is capped at $O(m)$

**T2 (Proved; barrier).** Suppose an argument has the shape: a family $\mathcal F$ of targets is
indexed by a parameter $\mu\in\mathbb Z_{\ge0}^d$; for $\psi_\mu\in\mathcal F$ non-trivial, every
admissible projection $\Pi_{\epsilon Q}$ (followed by restrictions/Cliffords) produces a member
$\psi_{\mu'}$ with $\mu'\ge\mu-\Delta$ for some $\Delta$ in a fixed finite set $\mathcal D$ of
nonzero vectors, and the conclusion is obtained by unrolling
$N(\mu)=\min\big(\text{supp}(\mu),\,1+\min_{\Delta\in\mathcal D}N(\mu-\Delta)\big)$.
Then $N(\mu)\le\lVert\mu\rVert_1/c+O(1)$ where $c=\min_{\Delta\in\mathcal D}\lVert\Delta\rVert_1$.
*Proof.* Along any chain each step decreases $\lVert\mu\rVert_1$ by at least $c$, so the chain has
at most $\lVert\mu\rVert_1/c$ steps and the recursion bottoms out there. $\square$

For $G=g_{m_1}\otimes g_{m_2}$ we have $\mathcal D=\{(2,0),(0,2)\}$ and $\lVert\mu\rVert_1=m_1+m_2$,
so **even in the ideal case established by T0 the method yields at most $(m_1+m_2)/2+1$: linear,
never quadratic.** The obstruction is not the projection lemma but the arithmetic of the
potential: a product target has a budget of size $m^2$ but a $2$-parameter index, and any chain
in $\mathbb Z^2_{\ge0}$ from $(m,m)$ to $0$ with $O(1)$ steps has length $O(m)$. Equivalently: each
killed term costs a *whole row or column* ($\Theta(m)$ support points), never $O(1)$ of them.

**Consequence.** A super-linear lower bound on $\chi(W_m\otimes W_m)$ *requires* a mechanism that
kills $\omega(1)$ terms per unit of potential — exactly Problem 8.2 (route R2). No refinement of
the $W$-state method (better potentials, cleverer Lagrangians $L_0$, sharper $X$-sparsity) can
get past $O(m)$ on this target. This is the honest verdict on task (ii).

## 4. What sub-multiplicativity does and does not buy (a correction to the brief)

Write $\gamma(p,q)=\chi(W_p\otimes W_q)$.

**T3 (Proved). Grid-tiling bound.** For any partition of the $m\times m$ grid $[m]\times[m]$ into
combinatorial rectangles $S_a\times T_a$,
$$\gamma(m,m)\ \le\ \sum_a\gamma(\lvert S_a\rvert,\lvert T_a\rvert),$$
because $\mathbf 1_{E_m\times E_m}=\sum_a\mathbf 1_{E_{S_a}}\otimes\mathbf 1_{E_{T_a}}$ pointwise and
$\chi(\mathbf 1_{E_S}\otimes\mathbf 1_{E_T})=\gamma(\lvert S\rvert,\lvert T\rvert)$ (padding with $\delta_0$'s
is free). Hence $\gamma$ is sub-multiplicative under grid refinement and
$$c^{\ast\ast}:=\lim_{m\to\infty}\frac{\gamma(m,m)}{m^2}=\inf_{p,q}\frac{\gamma(p,q)}{pq}.$$
By W2, $2c^\ast\le c^{\ast\ast}\le4c^\ast$ with $c^\ast=\lim\chi(D^n_2)/n^2$; in particular
**Conjecture H on the Dicke family $\Leftrightarrow c^{\ast\ast}>0$.**

**T4 (Proved; correction).** The composition law for this problem is grid tiling, *not* tensoring:
$(W_m\otimes W_m)^{\otimes k}$ is a state on $2mk$ qubits which is **not** $W_{mk}\otimes W_{mk}$, so a
sub-multiplicative example does not tensor up. The correct benchmark is not
$\gamma(p,q)<\lceil p/2\rceil\lceil q/2\rceil$ but $\gamma(p,q)<pq/4$. Current values:

| $(p,q)$ | $\gamma(p,q)$ | $\gamma/(pq)$ | status |
| --- | --- | --- | --- |
| $(2,2)$ | $1$ | $1/4$ | Proved ($W_2$ is a stabilizer state) |
| $(2,q)$ | $\lceil q/2\rceil$ | $\ge1/4$ | Proved ($W_2\otimes W_q\cong g_1\otimes g_{q-1}$, $g_1$ stabilizer) |
| $(3,3)$ | $3$ | $1/3$ | Proved (C1 + T1) |
| $(3,4)$ | $3$ or $4$ | $1/4$ or $1/3$ | open |
| $(4,4)$ | $3$ or $4$ | $3/16$ or $1/4$ | open |

So $\chi(W_3\otimes W_3)=3<4=\chi(W_3)^2$ is a genuine failure of multiplicativity — the first for
stabilizer rank of an explicit state, as far as this programme knows — but it **does not** refute
Conjecture H: $3/9>1/4$. The record $c^{\ast\ast}\le1/4$ still comes from the trivial $2\times2$
tiling. Refuting Conjecture H needs $\gamma(p,q)/(pq)\to0$, and by C3' the "$\mathrm{Sym}^2$"
mechanism that produced C1 can never give more than a factor $2$ ($\binom{r+1}2\sim r^2/2$ with
$r\ge\chi(W_m)=m/2$, i.e. $\ge m^2/8$). **A new mechanism is needed even to reach $c^{\ast\ast}\le1/8$.**

## 5. Back to the $\mathbb F_2$ shadow: it is multiplicative, and that is why it is useless here

**F3 (Proved).** $\rho_2(g_2\otimes g_2)=4>3=\chi(g_2\otimes g_2)$. So $\rho_2$ is **not** a lower
bound for $\chi$, and the $\mathbb F_2$ shadow is not faithful for the product problem.
*Why, explicitly.* Clearing denominators, C1 reads
$$2\,(g_2\otimes g_2)=\mathbf 1_{\mathbb F_2^4}+\tau\otimes\tau-2\,\delta_{(11,11)} .$$
Reduce modulo $\pi=1-\zeta_8$ as in Proposition "f2rank" of the writeup: $i\equiv1$, so
$\tau\otimes\tau\equiv\mathbf 1$, $v_\pi(2)=2$ so the last term dies, and the identity becomes
$0=\mathbf 1+\mathbf 1$ — the trivial identity. This is precisely the "$\bar M=0$, the target is
produced by carries" case flagged in the writeup, and C1 is an explicit, minimal example of it:
the $\mathbb F_2$ digit of the optimal decomposition carries no information at all.

Consequently, for task (iii) the answer is: **$\rho_2$ is multiplicative in the computable range
(F1, F2: $\lceil m/2\rceil^2$ for $m=3,4$), while $\chi$ is not (C1)**; the shadow over-estimates.
A proof that $\rho_2$ is multiplicative would therefore *not* be a template for the complex bound —
it would be a proof of something the complex world falsifies. (The same warning applies to the
$\mathbb F_2$ version of R3's question.)

### 5.1 Side result for R3 ($\mathbb F_2$ shadow of $D^n_2$)

`scripts/prod_f2_layer.py` (same exhaustive XOR search) gives, for
$\mathbf 1_{\{\lvert x\rvert=2\}}$ on $\mathbb F_2^n$: $\rho_2=2$ for $n=4$ and $\rho_2=3$ for $n=5$
(Proved, exhaustive over the $307$ resp. $2451$ affine subspaces); $n=6$ has $\rho_2\ge4$
(depth-3 exhausted) and the depth-4 search was not completed. These match
$\chi(D^4_2)=\chi(D^5_2)=2$, $\chi(D^6_2)=3$ exactly and are far below $\binom n2/4$, so the
$\mathbb F_2$ evidence at this size points *against* $\rho_2(\mathbf 1_{\{\lvert x\rvert=2\}})=\Theta(n^2)$
rather than for it. (Passed to R3; not pursued further here.)

### 5.2 Why cancellation is mandatory

**T5 (Proved).** The only affine subspaces of $\mathbb F_2^{2m}$ contained in the grid
$E_m\times E_m$ are the points and the $1\times2$, $2\times1$ and $2\times2$ sub-grids. *Proof.*
$E_m$ is affinely independent, so an affine subspace inside it has at most $2$ points; a
subspace $A\subseteq E_m\times E_m$ has both projections inside $E_m$, so $\lvert\pi_i(A)\rvert\le2$
and $\lvert A\rvert\le4$; the $2\times2$ sub-grid $\{e_i,e_{i'}\}\times\{e_j,e_{j'}\}$ is affine
(its four points sum to $0$ and it is a coset of $\langle(e_i+e_{i'},0),(0,e_j+e_{j'})\rangle$). $\square$
Hence any decomposition all of whose terms are supported *inside* the grid needs at least
$m^2/4$ terms: **$c^{\ast\ast}<1/4$ forces terms with support outside $\mathrm{supp}(\psi)$, i.e.
genuine cancellation**, exactly as in C1 (where two of the three terms have full support $2^4$).

## 6. The row lemma, and the shape of any future quadratic bound

**T6 (Proved). Row lemma.** Let $W_m\otimes W_{m'}=\sum_{j\le r}c_js_j$ with $s_j$ stabilizer
states on $\mathbb F_2^m\oplus\mathbb F_2^{m'}$, and for $x\in\mathbb F_2^m$ let
$s_j\lvert_x=s_j(x,\cdot)$ be the fibre (the restriction of $s_j$ to the affine subspace
$\{x\}\times\mathbb F_2^{m'}$, hence a stabilizer state on the second block or $0$). For every
$x\in E_m$ the fibres give $\mathbf 1_{E_{m'}}=\sum_{j\in J_x}c_js_j\lvert_x$ with
$J_x=\{j:s_j\lvert_x\ne0\}$, so $\lvert J_x\rvert\ge\chi(W_{m'})=\lceil m'/2\rceil$ and
$$\sum_{j\le r}\#\{x\in E_m:\ s_j\lvert_x\ne0\}\ \ge\ m\,\Big\lceil\frac{m'}2\Big\rceil .$$
Hence $r\ge m\lceil m'/2\rceil/t$ whenever every term is nonzero on at most $t$ rows.
*Barrier:* a term of full support meets all $m$ rows, so unconditionally this only re-proves
$r\ge\lceil m'/2\rceil$. **A quadratic lower bound is exactly the statement that terms meeting
$\omega(1)$ rows cannot be used efficiently** — and a term meeting many rows necessarily has
support far outside the grid (T5), where its values must cancel. This, rather than the
projection induction (T2), is where I would put the next effort.

*Partial rigidity (Sketch).* If for some row $x$ the fibre decomposition is optimal
($\lvert J_x\rvert=\lceil m'/2\rceil$) and every optimal decomposition of $W_{m'}$ is a pairing
(true for small $m'$; the remark after Theorem main in the writeup points this way), then each
$j\in J_x$ has fibre supported on a pair $\{e_a,e_b\}\subseteq E_{m'}$, its fibre direction space
is $V_j=\langle e_a+e_b\rangle$, and — because $E_{m'}$ is affinely independent, so the only pair
with difference $e_a+e_b$ is $\{e_a,e_b\}$ — the fibre of $s_j$ over *every* row it meets is the
same pair. So under tightness the grid part of each term is a rectangle
$R_j\times\{e_a,e_b\}$, and $\sum_j\lvert R_j\rvert\ge m\lceil m'/2\rceil$. This still allows
$\lvert R_j\rvert=m$, which is why it gives only $r\ge\lceil m'/2\rceil$; making it quadratic
requires showing that a term with $\lvert R_j\rvert$ large pays for its off-grid mass.

## 7. A conjecture, and its refutation in section 8

**Conjecture P (False, see C5).** $\gamma(p,q)=\chi(W_p\otimes W_q)=\lceil pq/4\rceil$.
Consistent with everything known: $\gamma(2,q)=\lceil q/2\rceil=\lceil 2q/4\rceil$ (Proved),
$\gamma(2,2)=1$, $\gamma(3,3)=3=\lceil9/4\rceil$ (Proved, C1+T1). It predicts
$\gamma(3,4)=3$ (below the tiling value $4$, so it needs a *new* cancellation construction) and
$\gamma(4,4)=4$. If true, $c^{\ast\ast}=1/4>0$ and **Conjecture H holds on the Dicke family**,
with $c^\ast\in[1/16,1/8]$, consistent with round 4's $c^\ast\le1/10$.
The competing possibility is $\gamma(p,q)=\lceil p/2\rceil\lceil q/2\rceil$ for all $(p,q)\ne(3,3)$,
i.e. that $(3,3)$ is an isolated coincidence; then also $c^{\ast\ast}=1/4$. **Both candidate
answers give $c^{\ast\ast}=1/4$, i.e. support Conjecture H.** The two are separated by
$\gamma(3,4)\in\{3,4\}$, which is decidable and is the computation now in progress.

> **Note for R7 (fibre counting).** T6 above was written before R7 was launched and is the
> fibre-counting mechanism in embryo ($\bra{e_i}\otimes I$ contractions, counting terms per
> fibre). I am **not** developing it further — it is R7's; T6 is recorded here only because it
> is where my analysis of section 6 landed, and the "partial rigidity" paragraph (each term's
> fibre over every row it meets is the *same* pair of columns, because $E_{m'}$ is affinely
> independent) may save R7 a step. Calibration values for R7: $\chi(W_2\otimes W_2)=1$,
> $\chi(W_3\otimes W_3)=3$ (exact), $\chi(W_3\otimes W_4),\chi(W_4\otimes W_4)\in\{3,4\}$.
> R1's Lemma 9.1 ($\chi((\bra\lambda\otimes I)\psi)\le\chi(\psi)$ for stabilizer $\ket\lambda$)
> is what makes T6's fibre step legitimate for arbitrary stabilizer $\ket\lambda$, not just
> computational-basis rows; T2 above is R2's Efficiency Principle specialised to this target
> (fractional cost $\epsilon=\Theta(1/m)$ per killed term, kill fraction $\eta=1/r$, so
> $\eta\le\epsilon$ and the method provably cannot exceed linear).

## 8. Exhaustive small values by lifting

**The lifting principle (Proved).** Setting coordinates $3,\dots,k_i$ of each block to zero maps
$g_{k_1}\otimes g_{k_2}$ to $g_2\otimes g_2$ and maps every stabilizer state to a stabilizer state
or $0$. Since $\chi(g_2\otimes g_2)=3$ *exactly*, a $3$-term decomposition of
$g_{k_1}\otimes g_{k_2}$ restricts to a $3$-term decomposition of $g_2\otimes g_2$ with **no term
lost**; so each of its terms restricts to a stabilizer state occurring in some rank-$3$
decomposition of $g_2\otimes g_2$. One streaming pass over all stabilizer states of
$n=k_1+k_2$ qubits therefore produces a complete candidate list.

**C4 (Proved, computation).** $g_2\otimes g_2$ has **exactly two** rank-$3$ decompositions (as
sets of stabilizer rays), found by a full scan over all $36720$ stabilizer states of $4$ qubits
(`prod_rank3_all.py`); they use $5$ distinct states in all. With $\tau(z)=(-1)^{z_1z_2}$,
$$g_2\otimes g_2=\tfrac12\big(\mathbf 1\otimes\mathbf 1+\tau\otimes\tau\big)-\delta\otimes\delta
=\tfrac12\big(\mathbf 1\otimes\tau+\tau\otimes\mathbf 1\big)+\delta\otimes\delta,
\qquad\delta=\delta_{11}.$$
(Both are instances of C3: the $2$-dimensional space $\mathrm{span}(\mathbf 1,\tau)=\mathrm{span}(\mathbf 1,\delta)$
contains exactly the three stabilizer rays $\mathbf 1,\tau,\delta$, and the three squares of any
three of them form a basis of the $3$-dimensional $\mathrm{Sym}^2$.)

**C5 (Proved, computation). $\chi(W_3\otimes W_4)=4$.** The lift filter leaves $325$ of the
$2423520$ stabilizer states of $5$ qubits as possible terms, and an exhaustive search over that
set finds **no** rank-$3$ decomposition of $g_2\otimes g_3$ (`prod_lift.py 2 3`,
`prod_lift_search.py 2 3`). With T1 ($\ge3$) and tiling ($\le4$) this gives $\gamma(3,4)=4$.

**Consequence: Conjecture P is False.** $\gamma(3,4)=4\ne3=\lceil12/4\rceil$. The surviving
pattern is $\gamma(p,q)=\lceil p/2\rceil\lceil q/2\rceil$ for all $(p,q)$ **except** $(3,3)$,
where it is $3$ instead of $4$. So the failure of multiplicativity at $(3,3)$ looks like an
isolated small-dimensional coincidence (it needs a $2$-dimensional space carrying three
stabilizer rays, which by the computation of `prod_span_count.py` exists through $g_2$ and
**not** through $g_3$: every $2$-dimensional space through $g_3$ contains at most two stabilizer
rays). Under this pattern $c^{\ast\ast}=1/4$ and **Conjecture H holds on the Dicke family.**

**C6 (Proved, computation). $\chi(W_4\otimes W_4)=4$.** The lift filter leaves $41925$ of the
$315057600$ stabilizer states of $6$ qubits (a $454$ s streaming pass), and the exhaustive search
over that set finds **no** rank-$3$ decomposition of $g_3\otimes g_3$
(`prod_lift.py 3 3`, `prod_lift_search.py 3 3`, $1660$ s). With the tiling upper bound,
$\gamma(4,4)=4$.

### 8.2 Final table of exact values

| $(p,q)$ | $\chi(W_p\otimes W_q)$ | $\lceil p/2\rceil\lceil q/2\rceil$ | $\chi/(pq)$ |
| --- | --- | --- | --- |
| $(2,q)$ | $\lceil q/2\rceil$ | $\lceil q/2\rceil$ | $\ge1/4$ |
| $(3,3)$ | $\mathbf 3$ | $4$ | $1/3$ |
| $(3,4)$ | $4$ | $4$ | $1/3$ |
| $(4,4)$ | $4$ | $4$ | $1/4$ |

All Proved (C1/C2, C5, C6 plus T1). The single deviation from multiplicativity is $(3,3)$; it is
not an improvement of $c^{\ast\ast}$, and the minimum of $\chi/(pq)$ over all known values is
still $1/4$, attained at $(2,2)$ and now also at $(4,4)$.

### 8.3 Summary table of the $\mathbb F_2$ shadow against the truth

| $(p,q)$ | $\rho_2(\mathbf 1_{E_p}\otimes\mathbf 1_{E_q})$ | $\chi(W_p\otimes W_q)$ | tiling $\lceil p/2\rceil\lceil q/2\rceil$ |
| --- | --- | --- | --- |
| $(2,2)$ | $1$ | $1$ | $1$ |
| $(3,3)$ | $4$ (F1) | $3$ (C1, C2) | $4$ |
| $(3,4)$ | $4$ | $4$ (C5) | $4$ |
| $(4,4)$ | $4$ (F2) | $3$ or $4$ | $4$ |

All $\rho_2$ values are exhaustive computations over the affine subspaces of $\mathbb F_2^{p+q-2}$
(`scripts/prod_f2.py`), all equal to the tiling value: **$\rho_2$ is multiplicative throughout
the computable range**, and it is *not* an upper bound obstruction for $\chi$ — it misses C1.

## 9. Where it breaks

1. **The induction is not the obstruction; the potential is.** T0 shows the $X$-sparsity lemma
   tensorises perfectly — the brief's expected failure mode ($a_1\ne0$ *and* $a_2\ne0$ forcing a
   loss in both coordinates) simply does not occur, because the reduction is carried out inside
   one block and never inspects the other block's Pauli. What fails is the accounting (T2): a
   $2$-parameter family admits only $O(m)$ steps of a one-term-per-step chain, so the method
   tops out at $\chi\ge m$ however good the per-step lemma is.
2. **The $\mathbb F_2$ shadow is multiplicative but lossy.** F1, F2 give
   $\rho_2=\lceil m/2\rceil^2$, yet $\chi(W_3\otimes W_3)=3$: the optimal complex decomposition
   reduces modulo $\pi=1-\zeta_8$ to the trivial identity $0=0$ (F3). So a proof that $\rho_2$ is
   multiplicative would prove a statement whose complex analogue is false; the shadow cannot be a
   template here.
3. **Sub-multiplicativity does not compose.** The composition law is grid tiling, not tensoring
   (T4); $\chi(W_3\otimes W_3)=3$ gives $3/9>1/4$ and therefore does not move $c^{\ast\ast}$.
   The $\mathrm{Sym}^2$ mechanism that produces it is capped at a factor $2$ (C3').
4. **Support-honest decompositions are stuck at $m^2/4$** (T5), so any improvement must use
   off-grid cancellation; C1 does, but only in a $4$-dimensional accident that does not recur
   at $g_3$ (`prod_span_count.py`: every $2$-dimensional space through $g_3$ contains at most
   two stabilizer rays, versus three through $g_2$).

## 10. Open lemmas (precise)

- **L1.** Is $\gamma(p,q)=\lceil p/2\rceil\lceil q/2\rceil$ for every $(p,q)\ne(3,3)$?
  Equivalently, is $c^{\ast\ast}=1/4$? A single $(p,q)$ with $\gamma(p,q)<pq/4$ improves the
  constant; $\gamma(p,q)/(pq)\to0$ refutes Conjecture H. The first undecided instances are
  $(4,4)$ (need $\le3$), $(4,5)$ (need $\le4$), $(5,5)$ (need $\le6$), $(6,6)$ (need $\le8$).
- **L2 (the breakthrough).** $\gamma(m,m)=\Omega(m^2)$. By T2 this cannot come from any
  chain induction; the only visible route is fibre/row counting (T6, now route R7) combined with
  a statement of the form "a term whose fibres are nonzero over $t$ rows of the grid must place
  $\Omega(t)$ mass off the grid, and that mass must itself be cancelled".
- **L3 (rigidity, computationally checkable).** Is every $\lceil m/2\rceil$-term decomposition of
  $W_m$ a pairing $\sum_k\mathbf 1_{\{e_{2k-1},e_{2k}\}}$ up to scalars? Needed to make T6's
  rigidity paragraph unconditional. `scripts/wstate_exact_rank.py` can decide $m\le7$.
- **L4.** For $k\ge3$, does every $2$-dimensional subspace containing $g_k$ contain at most two
  stabilizer rays? (Verified $k=3$.) More generally, what is the maximal number of stabilizer
  rays in an $r$-dimensional subspace containing $g_k$? This exactly controls the C3' mechanism.

*Note on L4.* The computation is only meaningful at the exact rank: for $g_3$ ($\chi=2$) the
$2$-dimensional spaces through it are the rank-$2$ decompositions and each contains exactly two
stabilizer rays, never three — this is the real content of "the C3 mechanism dies at $g_3$".
For $g_4$ ($\chi=3$) every $2$-dimensional space through it trivially contains one ray
(`prod_span_count.py 4`, max $=1$, as it must be); the informative question there is whether some
$3$-dimensional space through $g_4$ carries $6$ stabilizer rays with independent squares, which
would give $\gamma(5,5)\le6<25/4$. **This has now been computed: the answer is no** (C7,
section 12).

## 11. Verdict

- **No refutation of the Mehraban–Tahmasbi conjecture on this route**, and the evidence now leans
  the other way: every exactly-computed value of $\chi(W_p\otimes W_q)$ is at least $pq/4$, with
  equality at $(2,2)$ and $(4,4)$, so $c^{\ast\ast}=1/4$ and $\chi(D^n_2)=\Theta(n^2)$ is the
  likely truth on the Dicke family.
- **New results.** (i) $\chi(W_3\otimes W_3)=3<\chi(W_3)^2$: stabilizer rank is not multiplicative
  (C1, C2), with an explicit mechanism (C3: a $2$-dimensional space carrying three stabilizer
  rays, the squares of which are a basis of its $\mathrm{Sym}^2$) and a proof that this mechanism
  is capped at a factor $2$ (C3'). (ii) Exact values $\chi(W_3\otimes W_4)=\chi(W_4\otimes W_4)=4$
  (C5, C6), by a lifting method that makes $6$-qubit exact ranks tractable. (iii) A new lower
  bound $\chi(W_m\otimes W_{m'})\ge\lfloor(m-1)/2\rfloor+\lfloor(m'-1)/2\rfloor+1$ (T1), twice the
  previously known one, via a tensorised $X$-sparsity lemma (T0) that is *stronger* than the brief
  expected. (iv) A barrier (T2): no one-term-per-projection induction can exceed $O(m)$ here.
  (v) A correction to the round's premise (T4): sub-multiplicativity does not tensor up; the
  composition law is grid tiling and the benchmark is $pq/4$, not $\lceil p/2\rceil\lceil q/2\rceil$.
  (vi) The $\mathbb F_2$ shadow is multiplicative (F1, F2) yet strictly weaker than the truth (F3),
  so it is not a template.
- **What would change the picture.** Only L2 (a genuinely quadratic lower bound, which by T2 must
  come from fibre counting or a many-terms-at-once mechanism) or a single $(p,q)$ with
  $\chi(W_p\otimes W_q)<pq/4$. The cheapest remaining shot at the latter is the $g_4$
  $3$-dimensional-span search described under L4 (running as `prod_span3.py 4`).

## 12. The $\mathrm{Sym}^2$ mechanism dies above $m=3$ (L4 settled for $g_4$)

**C7 (Proved, computation).** Every $3$-dimensional subspace of $(\mathbb C^2)^{\otimes4}$
containing $g_4$ (equivalently, the span of any rank-$3$ decomposition of $g_4$; $\chi(g_4)=3$)
contains **at most $4$** stabilizer rays, and in no case does $g_4\otimes g_4$ lie in the span of
the squares of those rays. (`scripts/prod_span3.py 4`: exhaustive over all rank-$3$
decompositions of $g_4$, $30824$ candidate leading terms, $1290$ s.) So C3' gives nothing for
$\gamma(5,5)$: it does **not** yield $\chi(W_5\otimes W_5)\le6$, and $\gamma(5,5)\le9$ stands.

Together with "at most two stabilizer rays in any $2$-dimensional space through $g_3$", this says
the C3 coincidence is confined to $g_2$, i.e. to $W_3$: one needs a $2$-dimensional space with
three stabilizer rays through the target, and $\mathrm{span}(\mathbf 1,\delta_p)$ is such a space
only on $n\le2$ qubits, because $(-1)^{[x=p]}$ has degree $n$ and a stabilizer phase has degree
$\le2$. **L4 is therefore settled negatively for $g_3$ and $g_4$**, and the general statement
"$(3,3)$ is an isolated coincidence" is now supported at every computable point.
