# Line 09 (round 52, wave 2): W-stability

Status: W-stability (S32865, S32869) neither proved nor refuted. PROVED: a recursive construction (gadgets) that turns one high-dimensional identity into near-all-high-dimensional optimal decompositions of $W_{a^H}$; with the $5$-point gadget it gives optimal decompositions of $W_{5^H}$ in which all terms but one have support dimension $4$, so both conjectures need $w\ge4$ (the cards say $w\ge3$). PROVED tools: the two-coordinate fold lemma (every fold kills at most $e+1$ terms; folds are dimension-blind); two-term gadgets have dimension $\le4$. OPEN: does a gadget of dimension $\ge5$ exist? Unbounded gadget dimension refutes both conjectures.

Ids: S33000–S33029. Proposed cards: `cards-09/`.

## 0 Inputs read

`00-brief-wave2.md`, `00-brief.md`, `README.md`; `writeup/wstate/main.tex` (Sections 2-3: (P1)-(P3), Lemma upper, Example W4, Lemmas reduce, sep, xsparse, proof of Thm 1, Prop cert, Prop weighted); cards [[S0030]], [[S0031]], [[S0316]], [[S0373]], `cards-03/S32865`, `cards-03/S32869`; `03-d2-slope.md` Sections 1.5 and 2.

Notation. $E_m=\{e_1,\dots,e_m\}$, $W_m\propto\mathbf 1_{E_m}$, $O_m$ the odd-weight hyperplane, $\mathcal E_m$ the even-weight subspace. For a stabilizer state $t$: $A_t$ its support (affine), $d_t=\dim A_t$, $L_t$ its Lagrangian, $\mathrm{Stab}(t)$ its stabilizer group (signed). A decomposition of $\psi$ is a finite set $T$ of stabilizer states with $\psi\in\operatorname{span}T$; its excess is $e(T)=|T|-\chi(\psi)$. For coordinates $i\ne i'$ and $\alpha,\beta\in\{0,1\}$, $t_{\alpha\beta}$ is the slice $x_i=\alpha,x_{i'}=\beta$ on the other $m-2$ qubits.

## 1 Claims

### 1.1 Gadgets and the recursion (Theorem B, PROVED)

**Definition.** Let $a>b\ge0$ with $a\equiv b\pmod 2$, and $D\ge0$. An $(a,b,D)$-*gadget* is a set $P\subseteq\mathbb F_2^a\setminus E_a$ of $b$ linearly independent vectors, weights $\lambda_p\in\{\pm1,\pm i\}$ ($p\in P$), and a set $S$ of $s=\frac{a-b}2$ stabilizer states on $a$ qubits, each of support dimension $\ge D$, with
$$\mathbf 1_{E_a}+\sum_{p\in P}\lambda_p\delta_p\in\operatorname{span}S .$$
The points of $P$ are *exported*. An $(a,0,D)$-gadget ($a$ even) is the same thing as an optimal decomposition of $W_a$ all of whose terms have dimension $\ge D$.

Examples. (G4) Example W4 of `main.tex`: $2\mathbf 1_{E_4}=\mathbf 1_{O_4}+(-1)^{e_2}\mathbf 1_{O_4}$ with $e_2(x)=\sum_{k<l}x_kx_l$, a $(4,0,3)$-gadget. (G5) On $\mathbb F_2^5$, $e_2(x)\equiv\binom{|x|}2\pmod2$ is $0,1,0$ at $|x|=1,3,5$, so
$$\tfrac12\mathbf 1_{O_5}\big(1+(-1)^{e_2}\big)=\mathbf 1_{E_5}+\delta_{\mathbf 1_5},$$
a $(5,1,4)$-gadget with $P=\{\mathbf 1_5\}$, $\lambda=1$: both terms have support $O_5$, of dimension $4$.

**Theorem B.** Suppose an $(a,b,D)$-gadget exists and let $H\ge1$. Then $W_{a^H}$ has a decomposition with $\lceil a^H/2\rceil=\chi(W_{a^H})$ terms of which at most $\lceil b^H/2\rceil$ have support dimension $<D$. If $a$ is odd, $W_{a^H+1}$ has a decomposition with $\frac{a^H+1}2=\chi(W_{a^H+1})$ terms of which at most $\frac{b^H+1}2$ have support dimension $<D$.

Proof. Two facts. (F1) If $q_1,\dots,q_N\in\mathbb F_2^m$ are linearly independent and $\omega_k\in\{\pm1,\pm i\}$, there is a Clifford $U=M\circ\Delta$ with $U(\mathbf 1_{E_N}\otimes|0^{m-N}\rangle)=\sum_k\omega_k\delta_{q_k}$: $\Delta=\prod_{k\le N}S_k^{\ell_k}$ with $i^{\ell_k}=\omega_k$ ($S_k$ the phase gate), and $M:|x\rangle\mapsto|Mx\rangle$ a CNOT circuit for a linear bijection with $Me_k=q_k$ (extend the $q_k$ to a basis). $U$ maps a stabilizer state with support $A$ to one with support $M(A)$, so it preserves support dimension, and $U(\delta_p\otimes|0\rangle)=\omega\,\delta_{\sum_kp_kq_k}$ with $\omega\in\{\pm1,\pm i\}$. (F2) Consequently a weighted configuration $\sum_k\omega_k\delta_{q_k}$ as in (F1) has a decomposition with $\lceil N/2\rceil$ terms (S0030), images of a pairing.

Put $m=a^H$, $Q_0=E_m$, $\omega\equiv1$, $\rho_0=\mathbf 1_{E_m}$. Inductively, for $0\le\ell<H$ we have a linearly independent set $Q_\ell$ of $a^{H-\ell}b^\ell$ vectors and $\rho_\ell=\sum_{q\in Q_\ell}\omega_q\delta_q$ with $\omega_q\in\{\pm1,\pm i\}$. Partition $Q_\ell$ into $a^{H-\ell-1}b^\ell$ groups $\Gamma=(q_1,\dots,q_a)$ and let $U_\Gamma$ be the Clifford of (F1) for $\Gamma$ and its weights. Applying $U_\Gamma$ to the gadget identity $\mathbf 1_{E_a}=\sum_{t\in S}c_tt-\sum_{p}\lambda_p\delta_p$ (tensored with $|0\rangle$),
$$\sum_{q\in\Gamma}\omega_q\delta_q=\sum_{t\in S}c_t\,U_\Gamma(t\otimes|0\rangle)-\sum_{p\in P}\lambda_p\omega_{\Gamma,p}\,\delta_{\sum_kp_kq_k}.$$
The $s$ states $U_\Gamma(t\otimes|0\rangle)$ have dimension $\ge D$. Let $Q_{\ell+1}$ be the set of all exported points $\sum_kp_kq_k$ over all groups and $p\in P$, and $\rho_{\ell+1}$ the sum of the exported terms. $Q_{\ell+1}$ is linearly independent: in the basis $Q_\ell$ of $\operatorname{span}Q_\ell$ it is block diagonal, one block per group, each block the independent set $P$. Its weights lie in $\{\pm1,\pm i\}$ and $|Q_{\ell+1}|=a^{H-\ell-1}b^{\ell+1}$. So $\rho_\ell=(\text{level-}\ell\text{ terms})+\rho_{\ell+1}$ with $\frac{a-b}2a^{H-\ell-1}b^\ell$ level-$\ell$ terms, all of dimension $\ge D$.

After $H$ levels, $\mathbf 1_{E_m}=\sum_{\ell<H}(\text{level-}\ell\text{ terms})+\rho_H$, and $\rho_H$ has a decomposition with $\lceil b^H/2\rceil$ terms by (F2). The total is
$$\sum_{\ell<H}\tfrac{a-b}2a^{H-1-\ell}b^\ell+\big\lceil\tfrac{b^H}2\big\rceil=\tfrac{a^H-b^H}2+\big\lceil\tfrac{b^H}2\big\rceil=\big\lceil\tfrac{a^H}2\big\rceil,$$
using $a^H\equiv b^H\pmod2$. For odd $a$ (so $b$ odd), work on $m+1$ qubits with everything tensored by $|0\rangle$ on the last one, and at the end decompose $\rho_H+\delta_{e_{m+1}}$, a configuration of $b^H+1$ independent points, by (F2) with $\frac{b^H+1}2$ terms; the total is $\frac{a^H+1}2$. Optimality is S0030. $\square$

**Corollary B1 (PROVED).** If an $(a,b,D)$-gadget exists, then for every $w<D$ both conjectures fail with that $w$: S32869 for every $\epsilon,\beta>0$, S32865 for every $K\ge0$ (also with span dimension in place of support dimension, since span dimension $\ge$ support dimension). Indeed the decompositions of Theorem B have $\lceil m/2\rceil\le\frac m2+\frac12$ terms ($m=a^H$, or $m=a^H+1$ when $a$ is odd, so that $|S|=\frac m2$ exactly and $K=0$ is covered), and at most $\lceil b^H/2\rceil+1=o(m)$ terms of dimension $\le w$, because $b<a$. So gadgets with unbounded $D$ refute both conjectures for every $w$.

### 1.2 Theorem A (PROVED): $w\ge4$ is necessary

**Theorem A.** For every $H\ge1$, $W_{5^H}$ has an optimal decomposition in which $\frac{5^H-1}2$ terms have support dimension exactly $4$ and the remaining term is a point; $W_{5^H+1}$ has an optimal decomposition with $\frac{5^H-1}2$ terms of dimension $4$ and one term of dimension $1$ (a line). Hence S32865 (every $K\ge0$) and S32869 (every $\epsilon>0$) can hold only with $w\ge4$, against the calibration $w\ge3$ recorded on both cards.

Proof. Theorem B with the $(5,1,4)$-gadget (G5): $b=1$, so $\rho_H$ is a single weighted point $\omega\delta_{\mathbf 1}$ (one term), and for $m=5^H+1$ the last term is $\omega\delta_{(\mathbf 1,0)}+\delta_{e_{m+1}}$, a two-point state with phase in $\{\pm1,\pm i\}$. The count of dimension-$4$ terms is $2\sum_{\ell<H}5^{H-1-\ell}=\frac{5^H-1}2$. $\square$

Explicitly for $H=1$: $W_6=\frac12\mathbf 1_{O_5\times0}+\frac12(-1)^{e_2(x_{1..5})}\mathbf 1_{O_5\times0}+(\delta_{e_6}-\delta_{111110})$, dimensions $4,4,1$. For $H=2$ the level-2 terms are $\mp\frac12\mathbf 1_{\alpha(O_5)}(1+(-1)^{e_2\circ\alpha^{-1}})$ with $\alpha(y)=\sum_gy_g\mathbf 1_{F_g}$ over the five blocks $F_g$; their support is nonconstant in all $25$ coordinates although its dimension is $4$.

Remarks. (i) The recursion never mixes dimensions: every term of the family is the image of a term of (G5) under an injective affine map, so the family cannot give dimension $\ge5$. A higher-dimensional gadget is needed, and Section 1.4 shows it needs at least three terms.
(ii) Calibration for the coordinator's WS (`cards-10/S33037`): in the computational basis the family has $\sum_{v}2^{-\dim v}=\frac{5^H-1}{2}\cdot\frac1{16}+1\approx\frac m{32}$, so it satisfies WS with $\beta\approx\frac1{32}$ and does not threaten it; the $W_4$-blocks give $\frac m{16}$, pairings $\frac m4$. For any gadget, the family of Theorem B has $\frac{a^H-b^H}2$ gadget terms, each the affine image of a term of $S$, so $\sum_v2^{-\dim v}\ge\frac{a^H-b^H}2\,2^{-D_{\max}}$ with $D_{\max}$ the largest dimension in $S$. A counterexample to WS in the computational basis therefore needs gadgets whose terms are all of large dimension, and WS in addition lets the basis be chosen.

### 1.3 Lemma F (PROVED): the two-coordinate fold

The peel of S0031/`main.tex` (Lemma xsparse) written directly on $W_m$. Fix coordinates $i\ne i'$, a Pauli $P=X^\alpha Z^\beta$ on the other $m-2$ qubits and $\mu\in\{0,\pm1,\pm i\}$, and put
$$\varphi(t)=t_{00}+\mu\,P\,t_{11}.$$

**Lemma F.** (1) $\varphi$ maps stabilizer states to stabilizer states or $0$, and $\varphi(\mathbf 1_{E_m})=\mathbf 1_{E_{m-2}}$. (2) $\varphi(t)=0$ iff $t_{00}=-\mu Pt_{11}$ (for $\mu\ne0$ this includes $t_{00}=t_{11}=0$; if exactly one of $t_{00},t_{11}$ is $0$, $t$ is not killed). (3) If $T$ decomposes $W_m$ with excess $e=|T|-\lceil m/2\rceil$, then $|T|$ minus the number of distinct rays in $\varphi(T)\setminus\{0\}$ is at most $e+1$. (4) If $t_{00},t_{11}\ne0$, then exactly $2^{m-2}$ of the $4^{m-1}$ maps with $\mu\ne0$ kill $t$, a fraction $2^{-m}$ independent of $t$.

Proof. (1) $\mu=0$ is the restriction $x_i=x_{i'}=0$ (P2). For $\mu\ne0$ let $h_0=i^{\alpha\cdot\beta}X_iX_{i'}\otimes P$ and $h_1=i^{1+\alpha\cdot\beta}X_iZ_iX_{i'}\otimes P$; both are Hermitian Paulis, and $(h_0t)_{00}=i^{\alpha\cdot\beta}Pt_{11}$, $(h_1t)_{00}=-i^{1+\alpha\cdot\beta}Pt_{11}$ (since $Z_i=-1$ on $x_i=1$). So $(2\Pi_{\epsilon h_r}t)_{00}=t_{00}+\mu Pt_{11}$ with $\mu=\epsilon i^{\alpha\cdot\beta}$ ($r=0$) or $\mu=-\epsilon i^{1+\alpha\cdot\beta}$ ($r=1$), and the four choices of $(r,\epsilon)$ give all four $\mu$. A Pauli projector followed by a restriction preserves stabilizer states or gives $0$ (P1, P2). The $00$-slice of $\mathbf 1_{E_m}$ is $\mathbf 1_{E_{m-2}}$ and its $11$-slice is $0$. (2) is the definition. (3) $\varphi(T)\setminus\{0\}$ spans $\mathbf 1_{E_{m-2}}$, so it has at least $\lceil(m-2)/2\rceil=\lceil m/2\rceil-1$ distinct rays (S0030). (4) $t_{00}$ and $t_{11}$ are Pauli related: an element of $\mathrm{Stab}(t)$ whose $X$-part is a direction of $A_t$ with $1$ in both places $i,i'$ (it exists because both slices of $A_t$ are nonempty) maps one slice to the other, so $t_{11}=\nu Qt_{00}$. Then $t$ is killed iff $-\mu\nu PQ$ fixes $t_{00}$; this needs $PQ$ in the stabilizer group of $t_{00}$ up to phase ($2^{m-2}$ classes of $P$) and then fixes $\mu$ uniquely. $\square$

**Corollaries (PROVED).** Let $T$ decompose $W_m$ with excess $e$, all terms supported in $O_m$ (as in every optimal decomposition, S0316).
(a) For every pair $\{i,i'\}$, at most $e+1$ terms are supported in $\{x_i\ne x_{i'}\}$ (every fold kills them).
(b) No $e+2$ terms share a signed stabilizer element $g$ ($gt=\sigma t$ with the same $\sigma$) with nonzero $X$-part $a$: pick $i,i'$ in the support of $a$ ($|a|\ge2$ is even); $\Pi_{-\sigma g}$ followed by $x_i=x_{i'}=0$ is one of the maps $\varphi$ and kills all of them.
(c) At $e=0$: the kill sets of distinct terms are disjoint; if some term lies in $\{x_i\ne x_{i'}\}$, every other term meets $\{x_i=x_{i'}=0\}$ and misses $\{x_i=x_{i'}=1\}$ (a second term with both slices nonzero would be killed by some fold together with the first; one with $t_{00}=0$ by the restriction $\mu=0$).
(d) At $e=0$, every non-point term $s$ is killed by some fold (take $g\in\mathrm{Stab}(s)$ with nonzero $X$-part, as in (b)), and that fold kills nothing else. So the rigidity "all but $e$ peel steps kill exactly one term" puts no condition on the dimension of the term killed: the step can be aimed at any term.

(4) and (d) are the obstruction to steering the induction: uniform folds kill every spread term with the same probability $2^{-m}$, and aimed folds can always remove a high-dimensional term at no cost. Theorem A is consistent with this: the induction runs through its dimension-$4$ terms.

### 1.4 Lemma C (PROVED): two-term gadgets have dimension at most 4

**Lemma C.** Every $(b+4,b,D)$-gadget ($s=2$ terms) has $D\le4$. So (G5) is optimal among two-term gadgets, and a gadget beating Theorem A has at least three terms.

Proof. Let $a=b+4$, $f=\mathbf 1_{E_a}+\sum_P\lambda_p\delta_p=c_1t_1+c_2t_2$, $N=\operatorname{supp}f=E_a\cup P$, $|N|=2a-4$; $A_j$ the supports, $d_j=\dim A_j$, $d_1\ge d_2$. An affine flat of dimension $d$ contains at most $d+1$ affinely independent points, and $E_a$ is affinely independent.
If $c_1c_2=0$, $N$ is a flat containing $E_a$, so $2a-4=|N|\ge2^{a-1}$, impossible. So $c_1c_2\ne0$. From $E_a\subseteq A_1\cup A_2$: $a\le d_1+d_2+2$, so $|N|\le2(d_1+d_2)\le4d_1$.
Case $A_1\ne A_2$. Then $A_1\not\subseteq A_2$ (sizes), $A_1\cap A_2$ is a proper flat of $A_1$ or empty, so $|A_1\setminus A_2|\ge2^{d_1-1}$, and $f=c_1t_1\ne0$ there: $2^{d_1-1}\le4d_1$, so $d_1\le5$. If $d_1=d_2=5$ then also $|A_2\setminus A_1|\ge16$, disjoint from $A_1\setminus A_2$, so $|N|\ge32>20$. Hence $d_2\le4$.
Case $A_1=A_2=A$, $d=\dim A$. Now $a\le d+1$ and $|N|\le2d-2$. On $A$, $f=c_1t_1(1+\kappa\psi)$ with $\psi$ a $\{\pm1,\pm i\}$-valued stabilizer phase, $\psi=i^R$ in affine coordinates. If $-1/\kappa\notin\{\pm1,\pm i\}$, $N=A$ and $2^d\le2d-2$ fails. Otherwise $N=A\setminus\{\psi=v\}$. If the low bit $R\bmod2$ (an affine function) is nonconstant, $\{\psi=v\}$ lies in a hyperplane of $A$ and $|N|\ge2^{d-1}$, so $2^{d-1}\le2d-2$ and $d\le3$. If it is constant, $\psi=\pm i^c(-1)^q$ with $q$ quadratic and $N=\{q=q_0\}$, the support of a nonzero codeword of $\mathrm{RM}(2,d)$, so $|N|\ge2^{d-2}$ with equality only for affine $(d-2)$-flats (minimum-weight codewords of Reed–Muller codes). $2^{d-2}\le2d-2$ gives $d\le5$; at $d=5$, $|N|=8$ forces $N$ to be a $3$-flat with $a=6$ affinely independent points, impossible. So $d\le4$. $\square$

### 1.5 Remarks (PROVED unless labelled)

- Full-support case. If every term of a decomposition $T$ of $W_m$ has support $O_m$ ($m\ge3$), slicing at $x_i=1$ gives $\delta_0=\sum c_jv_j$ on $\mathcal E_{m-1}\cong\mathbb F_2^{m-2}$ with full-support $v_j$, so $|T|\ge Q(m-2)$, the full-support rank of the point ([[S4522]]). With $Q(4)=4$: $W_6$ has no optimal decomposition by full-support terms, i.e. no $(6,0,5)$-gadget. With [[S4518]] this recovers $|T|\ge\lceil m/2\rceil$ for full-support decompositions; a bound $Q(N)\ge(\frac12+\eta)N$ would make full-support decompositions linearly non-optimal.
- Slices. In an optimal decomposition of $W_{2k}$, S0373(4) applied at any coordinate $i$ shows every term has nonzero $x_i=0$ slice (no term has $x_i\equiv1$ on its support) and the $x_i=1$ slices of the terms nonconstant in $x_i$ decompose $\delta_0$; if at most two terms are nonconstant in $x_i$, they have dimension $\le3$ (two stabilizer states summing to a point have dimension $\le2$, by the level-set count of Lemma C).
- SKETCH. Same-support gadgets with $s$ terms have $D\le3s+\log_2(2D+2)-3$ (Warning's second theorem: the fibres of the $s-1$ phase ratios are cut out by $s-1$ linear and $s-1$ quadratic equations, so every nonempty fibre has $\ge2^{D-3(s-1)}$ points, while $N$ is a nonempty union of fibres with $|N|\le2D+2$). Since a gadget has $s\approx a/2\ge D/2$, this does not bound $D$.

## 2 Obstruction

What blocks a proof (labels per item).
1. (PROVED, Lemma F(4), (d)) The peel cannot be steered toward low dimension: aimed folds remove any non-point term at no cost, and uniform folds kill every term with both slices nonzero with the same probability $2^{-m}$. The excess-$K$ rigidity only says that at most $K$ steps kill two terms, and two terms die together only if they share a signed stabilizer element with $X$-part (Corollary b) or a kill coset of Lemma F(4), which generic high-dimensional terms do not.
2. (PROVED, Theorem A) Near-optimal decompositions can be almost entirely high-dimensional once "high" means $\ge4$: the obstruction is not a local-to-global loss but a recursion that exports one point per gadget. Any proof must separate dimension $4$ from dimension $\ge5$ (or from unbounded dimension).
3. (PROVED for the bound, SKETCH for its limits) Polynomial method: for a decomposition of $g_n$ by real full-support phases, Warning's theorem at the point $x\in\{|y|\le1\}$ restricted to a hyperplane through $x$ avoiding the other points gives $|T|\ge\frac{n+1}2$, tight; complex phases cost $3$ per term instead of $2$ ($\ge n/3$), and small terms make the restricted space trivial. It favours none of the classes the conjecture needs.
4. (NORM-BASED, PROVED) A term of dimension $d$ has $|\langle W_m|t\rangle|\le(d+1)2^{-d/2}m^{-1/2}$ (`main.tex`, Prop FW), so a decomposition all of whose terms have dimension $\ge w$ has $\|c\|_1\ge\sqrt m\,2^{w/2}/(w+1)$. Large coefficients are allowed (cancellation), and without a Gram floor this gives no term count.

Smallest precise open statements.
- **(Q-G, card S33004) Gadget question.** Is there, for some $a>b\ge0$, an $(a,b,5)$-gadget? For every $D$ an $(a,b,D)$-gadget? A yes to the second refutes S32865 and S32869 for every $w$ (Corollary B1). Known: $D=4$ is attained by (G5); two-term gadgets have $D\le4$ (Lemma C); $(6,0,5)$ does not exist (Remark 1.5). First open cases, all finite: three-term $(7,1,5)$, $(8,2,5)$, $(9,3,5)$; four-term $(8,0,5)$, $(9,1,5)$. For $(7,1,\cdot)$ with $P=\{\mathbf 1_7\}$, restricting $x_7=0$ leaves an optimal decomposition of $W_6$ with all dimensions $\ge4$, so the case reduces to listing the optimal decompositions of $W_6$ (a computation, outside this round's rules).
- **(W4) Sharp W-stability.** S32865 and S32869 with $w=4$. By Theorem A no smaller $w$ is possible; the families of Theorem B built from gadgets with $D\le4$ satisfy it (each of the $\frac{a^H-b^H}{a-b}$ gadget copies contributes a term of dimension $\le4$).
- For R1 the coordinator's WS (S33037) is weaker: every gadget family with bounded maximal dimension satisfies it in the computational basis (Remark (ii) of 1.2).

## Hand-back

W-stability (S32865, S32869) is not settled; no proof, no counterexample. Results:
- **PROVED, Theorem B (S33001).** Definition of an $(a,b,D)$-gadget (a decomposition of $\mathbf 1_{E_a}+\sum_{p\in P}\lambda_p\delta_p$ by $\frac{a-b}2$ states of dimension $\ge D$, $|P|=b$ independent exported points). A gadget gives optimal decompositions of $W_{a^H}$ (and $W_{a^H+1}$ for odd $a$) with at most $\lceil b^H/2\rceil+1=o(m)$ terms of dimension $<D$, by recursing on the exported points. So gadgets of unbounded dimension refute both conjectures for every $w$.
- **PROVED, Theorem A (S33000).** With the $5$-gadget $\frac12\mathbf 1_{O_5}(1+(-1)^{e_2})=\mathbf 1_{E_5}+\delta_{\mathbf 1}$: $W_{5^H}$ has an optimal decomposition with $\frac{5^H-1}2$ terms of dimension $4$ and one point ($W_6$: dimensions $4,4,1$). Both conjectures need $w\ge4$; the cards' calibration says $w\ge3$ and should be updated. The family satisfies the coordinator's WS in the computational basis with $\beta\approx\frac1{32}$.
- **PROVED, Lemma F (S33002).** Two-coordinate folds $t\mapsto t_{00}+\mu Pt_{11}$, for every Pauli $P$ and $\mu\in\{0,\pm1,\pm i\}$, map $W_m\to W_{m-2}$ and kill at most $e+1$ terms. Corollaries: at most $e+1$ terms lie in any $\{x_i\ne x_{i'}\}$; no $e+2$ terms share a signed stabilizer element with $X$-part. Obstruction: the folds are dimension-blind (every term with both slices nonzero is killed by a fraction $2^{-m}$ of them), and at excess $0$ any non-point term can be peeled alone. So the peel cannot be steered.
- **PROVED, Lemma C (S33003).** Two-term gadgets have $D\le4$. Also, by $Q(4)=4$ (S4522), $W_6$ has no full-support optimal decomposition.
- **OPEN, Q-G (S33004).** Is there an $(a,b,5)$-gadget, and are there gadgets of every dimension? The first cases are finite: $(7,1,5)$, $(8,2,5)$, $(8,0,5)$, $(9,1,5)$. The sharpest form of W-stability still possible is $w=4$.

Proposed cards: `cards-09/S33000`–`S33004`. Ids S33005–S33029 unused. File: `attacks/round52-first-rungs/09-w-stability-proof.md`.
