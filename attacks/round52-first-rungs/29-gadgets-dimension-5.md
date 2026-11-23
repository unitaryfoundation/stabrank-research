# Line 29 (round 52, wave 3): gadgets of dimension 5

Status: DONE, partly decided. PROVED: no $(a,b,5)$-gadget has at most four terms, so every first case listed in [[S33004]] ($(7,1,5)$, $(8,2,5)$, $(9,3,5)$, $(8,0,5)$, $(9,1,5)$) is impossible. More generally an $s$-term gadget ($s\ge3$) has $D\le F(s-1)+2\le2s-4$, where $F(r)$ is the largest gap between the dimension of a stabilizer state and the least dimension in a span of it by $r$ states; $F(2)=F(3)=2$, $F(4)=4$. On the way: the exported points have pairwise disjoint supports ($b\le s$, $a\le3s$); a point is never spanned by three states of dimension $\ge3$; $Q(n)\ge\lceil n/2\rceil+2$ for $n\ge3$; full-support gadgets exist only with two terms; $W_6$ has no optimal decomposition with all dimensions $\ge4$. OPEN: five-term gadgets of dimension $5$ or $6$ (first case $(10,0,5)$), and whether gadget dimension is bounded.

Ids: S33500–S33529. Proposed cards: `cards-29/`.

## 0 Inputs read

`00-brief-wave3.md`, `00-brief.md`, `README.md`; `09-w-stability-proof.md` (gadget definition, Theorems A/B, Lemma C, Q-G), `22-referee-09.md`; `cards-09/S33004`, `cards-22/` (S33210, S33211); `11-w-stability-adversary.md` (Lemma K, constructions), `cards-11/S33065`; `16-w-stability-local-counting.md` Sections 1.2–1.8 (Theorem 4), `cards-16/S33313`, `cards-24/S33402`; ledger [[S0316]], [[S0030]], [[S4522]], [[S0373]]; for cross-checks the statements of [[S4518]], [[S2385]] and the INDEX entries for $Q(n)$ ([[S4523]], [[S4532]], [[S4476]]). Cards searched: INDEX for full-support rank of the point and for gadgets; nothing on $F(r)$ or on spans of points by high-dimensional states beyond $Q(n)$ and line 11's lifts ([[S33060]]).

## 1 Claims

### 1.1 Setup and structural facts (PROVED)

Notation as in line 09. A gadget is $f:=\mathbf 1_{E_a}+\sum_{p\in P}\lambda_p\delta_p=\sum_{j=1}^sc_jt_j$, $s=\frac{a-b}2$, $\lambda_p\in\mu_4=\{\pm1,\pm i\}$, $P$ linearly independent, $P\cap E_a=\emptyset$; $A_j$, $V_j$, $d_j$ support, direction space, dimension of $t_j$. The *frame*: $m=a$ if $a$ is even, $m=a+1$ if $a$ is odd; the gadget terms (tensored with $|0\rangle$ if $m=a+1$) plus a pairing of the independent weighted points $-\lambda_p\delta_p$ (plus $\delta_{e_{a+1}}$ if $m=a+1$) form a decomposition of $W_m$ with $\frac m2=\chi(W_m)$ terms ([[S33001]] at $H=1$, [[S0030]]). Call it $S_f$; it is optimal, and $m$ is even.

**(O) Odd sector.** By [[S0316]] applied to $S_f$, every $A_j\subseteq O_a$ and every $p\in P$ has odd weight (each pair term $\delta_p+\omega\delta_q$ lies in $O$). So $|p|\ge3$, $d_j\le a-1$, and $\chi(f)=s$ (fewer terms would give fewer than $\frac m2$ terms for $W_m$).

**Lemma 1 (column lemma).** Every coordinate $i\in[a]$ lies in the support of at most one $p\in P$. Hence the supports of the exported points are pairwise disjoint, $3b\le\sum_p|p|\le a=2s+b$, so
$$b\le s,\qquad a\le3s .$$

Proof. Let $P^0_i=\{p\in P:p_i=0\}$. Restrict the gadget identity to $\{x_i=0\}\cong\mathbb F_2^{[a]\setminus i}$ (restrictions of stabilizer states are stabilizer states or $0$, (P2) of `main.tex`): $\mathbf 1_{E_{a-1}}=\sum_jc_jt_j|_{x_i=0}-\sum_{p\in P^0_i}\lambda_p\delta_p$, and $P^0_i$ stays linearly independent. If $a$ is even, pair $P^0_i$: $\chi(W_{a-1})=\frac a2=s+\frac b2\le s+\lceil|P^0_i|/2\rceil$, so $|P^0_i|\ge b-1$. If $a$ is odd, tensor with $|0\rangle$ on a new coordinate $a+1$ and add $\delta_{e_{a+1}}$: $\mathbf 1_{E_a}$ on $([a]\setminus i)\cup\{a+1\}$ is spanned by the $s$ restricted terms and a pairing of the $|P^0_i|+1$ independent weighted points $(P^0_i\times0)\cup\{e_{a+1}\}$, so $\frac{a+1}2=s+\frac{b+1}2\le s+\lceil(|P^0_i|+1)/2\rceil$, so again $|P^0_i|\ge b-1$. In both cases at most one $p$ has $p_i=1$. The count uses $|p|\ge3$ from (O). $\square$

**Lemma 2 (restriction).** (a) For every $i\in[a]$ and every $j$, $t_j|_{x_i=0}\ne0$ (no $A_j$ lies in $\{x_i=1\}$). (b) If $i\in\operatorname{supp}p_0$, $p_0\in P$, then the restrictions $t_j|_{x_i=0}$ form an $(a-1,b-1,D')$-gadget with exported set $P\setminus\{p_0\}$, the same number $s$ of terms, and $D'\ge D-1$.

Proof. (a) In the proof of Lemma 1, $|P^0_i|\in\{b-1,b\}$ gives equality in both parities ($a$ even, $|P^0_i|=b$: $s+\frac b2=\frac a2$; $|P^0_i|=b-1$: $s+\frac b2$ again; $a$ odd: $s+\lceil(|P^0_i|+1)/2\rceil=s+\frac{b+1}2$ for both). So a vanishing restriction would decompose $W_{a-1}$ (resp. $W_a$) with fewer than $\chi$ terms. (b) $|P^0_i|=b-1$, all $s$ terms survive by (a), $s=\frac{(a-1)-(b-1)}2$, the weights stay in $\mu_4$, and restriction to a hyperplane lowers support dimension by at most one. $\square$

Example: (G5) restricted to $x_1=0$ is the $W_4$-block $\frac12\mathbf 1_{O_4}(1+(-1)^{e_2})=\mathbf 1_{E_4}$, a $(4,0,3)$-gadget.

### 1.2 Small targets in the span of few high-dimensional terms (PROVED)

All stabilizer states below live on some $\mathbb F_2^n$; $\dim$ means support dimension. A stabilizer state $\tau$ of dimension $e$ has $|\operatorname{supp}\tau|=2^e$.

**Lemma 3 (two terms).** Let $t_1,t_2$ be non-proportional stabilizer states, $c_1c_2\ne0$, $g=c_1t_1+c_2t_2\ne0$. Then $|\operatorname{supp}g|\ge2^{\max(d_1,d_2)-2}$. In particular a stabilizer state of dimension $e$ in the span of two stabilizer states forces $\max(d_1,d_2)\le e+2$.

Proof. Line 09's Lemma C argument. If $A_1\ne A_2$, say $d_1\ge d_2$; then $A_1\not\subseteq A_2$, $A_1\cap A_2$ is empty or a proper subflat, and $g=c_1t_1\ne0$ on $A_1\setminus A_2$, which has $\ge2^{d_1-1}$ points. If $A_1=A_2=A$, normalise $t_1,t_2$ to be $\mu_4$-valued on $A$; then $g=c_1t_1(1+\kappa\psi)$ with $\psi=t_2/t_1=i^R$, $R=r_0+l\cdot y+2q(y)$ in affine coordinates. If $-1/\kappa\notin\mu_4$, $\operatorname{supp}g=A$. Otherwise the zero set is a level set $\{\psi=v\}$. If $R\bmod2$ is nonconstant the level set lies in an affine hyperplane, so $|\operatorname{supp}g|\ge2^{d-1}$. If it is constant, $\psi=i^{r_0}(-1)^{q'}$ with $q'$ an $\mathbb F_2$-quadratic, $\operatorname{supp}g=\{q'\ne c\}$ is the support of a nonzero codeword of $\mathrm{RM}(2,d)$, of size $\ge2^{d-2}$. $\square$

**Kill step.** Let $t$ be a stabilizer state and $u\in V_t$, $u\ne0$. There is a Hermitian Pauli $g$ with $X$-part $u$ and $gt=t$ (the $X$-parts of the stabilizer group of $t$ are exactly $V_t$). Then $\Pi:=\frac12(1-g)$ kills $t$, and for any stabilizer state $t'$: if $u\notin V_{t'}$, $\Pi t'$ is a stabilizer state with support $A_{t'}\sqcup(A_{t'}+u)$, of dimension $d_{t'}+1$; if $u\in V_{t'}$, $\Pi t'$ is $0$, $t'$, or a stabilizer state supported in $A_{t'}$ of dimension $\ge d_{t'}-1$. In particular for a stabilizer state $\tau$ with $u\notin V_\tau$, $\Pi\tau\ne0$ has dimension $\dim\tau+1$.

Proof. (P1) of `main.tex`: $\Pi t'$ is $0$, $t'$ or a stabilizer state. If $u\notin V_{t'}$, $gt'$ is supported on the coset $A_{t'}+u\ne A_{t'}$, disjoint from $A_{t'}$, so $\Pi t'=\frac12(t'-gt')$ has support $A_{t'}\sqcup(A_{t'}+u)$, a flat of dimension $d_{t'}+1$. If $u\in V_{t'}$ and $g\notin\pm\mathrm{Stab}(t')$, the new Lagrangian is $\langle g\rangle+(\mathcal L_{t'}\cap g^\perp)$; $\mathcal L_{t'}\cap g^\perp$ is a hyperplane of $\mathcal L_{t'}$ and contains $\mathcal L_{t'}\cap L_Z=\{Z^v:v\in V_{t'}^\perp\}$ (because $u\cdot v=0$), so its $X$-part is a hyperplane of $V_{t'}$; the support lies in $A_{t'}$. $\square$

The drop to $d_{t'}-1$ does happen: with $q=y_1y_2+y_1+y_2$ and $g=X_1$, $\frac12(1-X_1)(-1)^q=(-1)^q\mathbf 1_{\{y_2=0\}}$.

**Lemma 4 (three terms).** If a stabilizer state $\tau$ of dimension $e$ lies in the span of three stabilizer states $t_1,t_2,t_3$, then $\min_jd_j\le e+2$. (Tight: $\delta_{00}=\frac12(\mathbf 1+(-1)^{y_1y_2+y_1+y_2})$ has $e=0$ and two terms of dimension $2$.)

Proof. Suppose all $d_j\ge e+3$ and $\tau=\sum_jc_jt_j$. If one term suffices, $\tau\propto t_j$ and $d_j=e$; if two non-proportional terms with nonzero coefficients suffice, Lemma 3 gives $\max d\le e+2$. So all $c_j\ne0$ and the $t_j$ are pairwise non-proportional.

Case A: there are $j$, $u\in V_j\setminus V_\tau$ and $k\ne j$ with $u\notin V_k$. Apply the kill step to $t_j$ and $u$. $\Pi\tau\ne0$ has dimension $e+1$; $\Pi t_j=0$; $\Pi t_k$ has dimension $d_k+1\ge e+4$; let $l$ be the third index. So $\Pi\tau=c_k\Pi t_k+c_l\Pi t_l$. If $\Pi t_l=0$ or $\Pi t_l\propto\Pi t_k$, $\Pi\tau$ is a multiple of $\Pi t_k$, of the wrong dimension. Otherwise Lemma 3 gives $2^{e+1}\ge2^{e+4-2}$. Contradiction.

Case B: for all $j$, $V_j\setminus V_\tau\subseteq V_k$ for both $k\ne j$. Since $d_j>e\ge\dim(V_j\cap V_\tau)$, the set $V_j\setminus V_\tau$ is the complement of a proper subspace of $V_j$ and spans $V_j$; so $V_j\subseteq V_k$ for all $j,k$, and all $V_j$ equal one $V$ of dimension $d\ge e+3$. The supports are cosets of $V$. For a coset $C$ let $J_C=\{j:A_j=C\}$; then $\sum_{j\in J_C}c_jt_j=\tau|_C$. $|J_C|=1$ forces $C\subseteq\operatorname{supp}\tau$, impossible as $d>e$. $|J_C|=2$: if $\tau|_C=0$ the two terms are proportional; otherwise Lemma 3 gives $2^e\ge2^{d-2}$. So all three terms have one support $C\supseteq\operatorname{supp}\tau$. Pick $y_0\in\operatorname{supp}\tau$ and a complement $V'$ of $V_\tau$ in $V$; on $B=y_0+V'$, of dimension $d-e\ge3$, $\tau|_B=\tau(y_0)\delta_{y_0}$ and the $t_j|_B$ are full-support stabilizer phases. An affine bijection $B\to\mathbb F_2^{d-e}$, $y_0\mapsto0$ (a CNOT/$X$ circuit), keeps them stabilizer phases, so $Q(d-e)\le3$. But $Q(n)\ge Q(3)=4$ for $n\ge3$ (restrict to a $3$-dimensional subspace; [[S4522]]). Contradiction. $\square$

**Corollary 5.** (a) A point is not in the span of three stabilizer states of dimension $\ge3$; with the double quadratic lift ([[S33060]]) the least number of stabilizer states of dimension $\ge d$ spanning a point is $\rho(3)=\rho(4)=4$. (b) A line $\delta_x+\omega\delta_y$ ($\omega\in\mu_4$) is not in the span of three stabilizer states of dimension $\ge4$.

### 1.3 Three-term gadgets (PROVED)

**Slice identity.** For $i\in[a]$, the $x_i=1$ slice of $f$ is $\tau_i:=\delta_{e_i}$ if no $p\in P$ has $p_i=1$ (call $i$ *free*), and $\tau_i:=\delta_{e_i}+\lambda_p\delta_p$ if $i\in\operatorname{supp}p$ (Lemma 1: at most one such $p$). So $\tau_i$ is a stabilizer state of dimension $0$ or $1$, and
$$\tau_i=\sum_{j\in T_i}c_j\,(t_j)_{x_i=1},\qquad T_i=\{j:A_j\cap\{x_i=1\}\ne\emptyset\},$$
where each slice $(t_j)_{x_i=1}$, $j\in T_i$, is a stabilizer state ([[S0373]](1)) of dimension $d_j-1$ (or $d_j$ if $A_j\subseteq\{x_i=1\}$, excluded by Lemma 2(a)).

**Theorem 6.** Every gadget with $s=3$ terms has $D\le4$. With [[S33211]]: every gadget with at most three terms has $D\le4$, so an $(a,b,5)$-gadget has at least four terms, and the cases $(7,1,5)$, $(8,2,5)$, $(9,3,5)$ of [[S33004]] do not exist. (By Lemma 1 the three-term gadgets are exactly the types $(6,0)$, $(7,1)$, $(8,2)$, $(9,3)$.)

Proof. If $D\ge5$, every slice in the slice identity has dimension $\ge4$, and $\tau_i$ is a point or a line in the span of $|T_i|\le3$ of them. Corollary 5 forbids both. $\square$

### 1.4 The general bound: $D\le F(s-1)+2$ (PROVED)

**Definition.** For $r\ge1$ let $F(r)$ be the largest value of $\min_j\dim t_j-\dim\tau$ over all stabilizer states $\tau$ and all sets of at most $r$ stabilizer states $t_j$ with $\tau\in\operatorname{span}\{t_j\}$ (any number of qubits).

**Lemma 7.** $F(1)=0$, $F(2)=F(3)=2$, $F(4)=4$, and $F(r)\le F(r-1)+2$; so $F(r)\le2r-4$ for $r\ge3$.

Proof. $F(1)=0$: $\tau\propto t_1$. $F(2)\le2$ is Lemma 3, $F(3)\le2$ is Lemma 4; $\delta_{00}=\frac12(\mathbf 1+(-1)^{y_1y_2+y_1+y_2})$ gives $F(2),F(3)\ge2$, and $\delta_{0000}=\frac14(\mathbf 1+(-1)^{q_{12}})(\mathbf 1+(-1)^{q_{34}})$ ($q_{kl}=y_ky_l+y_k+y_l$, four full-support terms) gives $F(4)\ge4$. Recursion: let $\tau=\sum_{j\le r}c_jt_j$, $\dim\tau=e$, $d=\min d_j>e$. Pick $u\in V_{t_1}\setminus V_\tau$ and apply the kill step: $\Pi\tau$ has dimension $e+1$, $\Pi t_1=0$, and each $\Pi t_k$ is $0$ or of dimension $\ge d_k-1\ge d-1$. So $(d-1)-(e+1)\le F(r-1)$. With $F(3)=2$ this gives $F(4)\le4$ and $F(r)\le2r-4$. $\square$

**Corollary 8 (full-support rank of the point).** $Q(n)\ge\lceil n/2\rceil+2$ for every $n\ge3$, where $Q$ is the full-support rank of $\delta_0$ ([[S4522]]). This is one more than [[S4518]] ($\lceil n/2\rceil+1$) for every $n\ge3$, and recovers [[S4523]] ($Q(5)\ge5$).

Proof. $r$ full-support phases on $\mathbb F_2^n$ spanning $\delta_0$ give $n\le F(r)$; $r\le2$ forces $n\le2$, and $r\ge3$ gives $n\le2r-4$. $\square$

The only inputs are Lemma 3, the kill step and $Q(3)=4$. (The unrefereed [[S2385]] claims $Q(n)\ge n^2/(144\log_2 2n)$, stronger from $n$ of order $10^3$ on.)

**Lemma 9 (supports through a small target).** Let $r\ge2$ and let $\sigma_1,\dots,\sigma_r$ be stabilizer states of dimension $\ge F(r-1)+2$ spanning $\tau$. (a) If $\tau=\delta_x$, every $A_{\sigma_k}$ contains $x$. (b) If $\tau=\delta_x+\omega\delta_y$ ($x\ne y$, $\omega\in\mu_4$), every $A_{\sigma_k}$ either contains both $x,y$, or contains neither and has $x+y\in V_{\sigma_k}$.

Proof. Two disjoint affine flats $F_1=f+U_1$, $F_2=g+U_2$ of $\mathbb F_2^n$ are separated by an affine hyperplane: $f+g\notin U_1+U_2$, so some linear $\ell$ vanishes on $U_1+U_2$ with $\ell(f+g)=1$. (a) If $x\notin A_{\sigma_1}$, restrict to a hyperplane $H\ni x$ with $H\cap A_{\sigma_1}=\emptyset$: $\delta_x$ is spanned by the at most $r-1$ restrictions $\sigma_k|_H$, each $0$ or of dimension $\ge F(r-1)+1$, so $F(r-1)\ge F(r-1)+1$. (b) If $y\in A_{\sigma_1}\not\ni x$, the same $H$ misses $y$ and the target becomes $\delta_x$; same contradiction. If $x,y\notin A_{\sigma_1}$ and $x+y\notin V_{\sigma_1}$, the flats $\{x\}$ and $A_{\sigma_1}\cup(y+V_{\sigma_1})$ (the affine span of $A_{\sigma_1}\cup\{y\}$, a flat not containing $x$) are disjoint, so a hyperplane $H\ni x$ misses $A_{\sigma_1}$ and $y$; same contradiction. $\square$

**Theorem 10.** Every $(a,b,D)$-gadget with $s\ge3$ terms has $D\le F(s-1)+2$. Hence $D\le4$ for $s\in\{3,4\}$, $D\le6$ for $s=5$, and $D\le2s-4$ for $s\ge4$.

Proof. Suppose $D\ge F(s-1)+3$.
(1) Every term meets $\{x_i=1\}$, for every $i$: otherwise the slice identity writes $\tau_i$ (dimension $e\le1$) with at most $s-1$ states of dimension $\ge D-1\ge F(s-1)+e+1$.
(2) Free $i$: the $s$ slices $\sigma_j=(t_j)_{x_i=1}$ have dimension $\ge D-1\ge F(s-1)+2$ and span $\delta_{e_i}$; Lemma 9(a) gives $e_i\in A_j$ for every $j$.
(3) $i\in\operatorname{supp}p$: the slices span $\delta_{e_i}+\lambda_p\delta_p$ (both points have $x_i=1$). By Lemma 9(b), for each $j$: either $e_i,p\in A_j$, or $e_i,p\notin A_j$ and $e_i+p\in V_j$ (the direction space of a slice lies in $V_j$). If $p\in A_j$, the first alternative holds at every $i\in\operatorname{supp}p$, so $e_i\in A_j$ for all of them. If $p\notin A_j$, the second holds at every $i\in\operatorname{supp}p$; for $i\ne i'$ in $\operatorname{supp}p$ ($|p|\ge2$ because $p\notin E_a\cup\{0\}$) this gives $e_i+e_{i'}=(e_i+p)+(e_{i'}+p)\in V_j$ while $e_i\notin A_j$. But $t_j$ is a term of the optimal decomposition $S_f$ of $W_m$ with $m$ even, and [[S33313]](iv) says a pair direction $e_i+e_{i'}\in V_j$ has $e_i,e_{i'}\in A_j$. So this case is empty.
(4) By (2), (3) and Lemma 1, $E_a\subseteq A_j$ for every $j$. $E_a$ is affinely independent with affine span $O_a$, so $d_j\ge a-1$, and every slice has dimension $\ge a-2$. The slice identity at any $i$ gives $(a-2)-1\le F(s)\le2s-4$, i.e. $a\le2s-1$, while $a=2s+b\ge2s$. Contradiction.
The numerical forms follow from Lemma 7. $\square$

**Corollary 11.** (a) No $(a,b,5)$-gadget has fewer than five terms: all cases of [[S33004]] with three or four terms, $(7,1,5)$, $(8,2,5)$, $(9,3,5)$, $(8,0,5)$, $(9,1,5)$ (and $(10,2,5)$, $(11,3,5)$, $(12,4,5)$), are impossible. A dimension-$5$ gadget has $s\ge5$, $a\ge10$; a dimension-$7$ gadget has $s\ge6$.
(b) A gadget of dimension $D\ge5$ has at least $\frac D2+2$ terms. So the gadget families of [[S33001]] can refute W-stability at $w$ only through gadgets with at least $\frac w2+2.5$ terms.
(c) (Full-support subclass.) Gadgets all of whose terms have support $O_a$ exist only for $s\le2$, i.e. they are the two-term gadgets of line 09 (dimension $\le4$). Proof: by step (4)'s count, which needs only $d_j\ge a-1$; equivalently, slicing gives $Q(a-2)\le s$ or $Q(a-3)\le s$ with $a\ge2s$, against Corollary 8.

**Remark 12 (free coordinates; dimension $4$ with three terms).** At a free coordinate the slice identity alone gives $D-1\le F(s)$. For $s=3$ this is $D\le3$: a three-term gadget of dimension $4$ has no free coordinate, so it is of type $(7,1)$ with $P=\{\mathbf 1_7\}$, $(8,2)$ with weights $(3,5)$, or $(9,3)$ with weights $(3,3,3)$. In particular there is no $(6,0,4)$-gadget: $W_6$ has no optimal decomposition with all three terms of dimension $\ge4$ (the question left open in `22-referee-09.md` Section 6). Whether the three remaining types occur at dimension $4$ is not decided here.

**Remark 13 (what the method needs at $s=5$).** For $s=5$, $D=5$ every step of Theorem 10 fails by one: four states of dimension $\ge4$ do span a point (the double lift), so a term may miss a half $\{x_i=1\}$ (step 1) and a restricted slice need not pass through the target (Lemma 9). An extremal four-term point decomposition is rigid (all four supports contain the point by Lemma 9(a), and a covering argument with the kill step forces all four dimensions to be exactly $4$; SKETCH, details not written), but I did not turn this into a proof for $s=5$.

## 2 Obstruction

1. (PROVED) The method bounds gadget dimension by the number of terms, not absolutely: $D\le F(s-1)+2$, and $F$ is unbounded, since iterated quadratic lifts give $F(2^g)\ge2g$ and [[S4532]] ($E(6)\le7$) gives $F(7)\ge6$. Every step uses only the slice identity at single coordinates (a point or a line spanned by at most $s$ slices) plus one global input, [[S33313]](iv), which turns "every slice passes through the target" into $E_a\subseteq A_j$. An $s$-term gadget whose slices are $F$-extremal at every coordinate is not excluded by any step.
2. (PROVED) Where it stops: $s=5$, $D\in\{5,6\}$. At $D=5$ four slices of dimension $4$ can span a point (double lift), so neither step (1) nor Lemma 9 applies (Remark 13).
3. Construction side: no candidate. Every known high-dimensional mechanism is a two-term quadric $\frac12\mathbf 1_A(1+(-1)^q)$ (line 09, Lemma C) or a lift; Corollary 11(c) excludes the full-support class for $s\ge3$ entirely, and Lemma K ([[S33065]]) excludes merges. A five-term gadget of dimension $5$ must have terms with different supports and, at each coordinate, slices that form a near-extremal decomposition of a point or line.

Smallest precise open statements.
- **(Q-G5)** Is there a gadget with five terms and dimension $\ge5$, i.e. an $(a,a-10,5)$-gadget for some $10\le a\le15$? (By Corollary 11 this is now the first open case of [[S33004]]; first instance $(10,0,5)$: an optimal decomposition of $W_{10}$ by five stabilizer states of dimension $\ge5$.)
- **(P5)** What a proof of "no five-term gadget of dimension $5$" through the slices would need: (i) the conclusion of Lemma 9 for five states of dimension $\ge4$ (OPEN), and (ii) a substitute for step (1), i.e. a reason why a term cannot lie in $\{x_i=0\}$ while the other four slices span $\tau_i$. Part (ii) is not a statement about slices alone, since four states of dimension $4$ do span a point; it has to use the term that is missing, for instance through the restriction $\{x_i=0\}$, which is an optimal decomposition of $W_{m-1}$ ([[S0373]](4)).
- The second question of [[S33004]] (gadgets of every dimension) is unchanged: a yes needs $s\ge\frac D2+2$ terms (Corollary 11(b)).

## Hand-back

Q-G (S33004) is decided for four terms or fewer: no such gadget has dimension 5. Five-term gadgets of dimension 5 or 6 remain open, and so does whether gadget dimension is bounded.

- **PROVED, S33500 (column lemma).** In any gadget the exported points have pairwise disjoint supports of odd weight $\ge3$, so $b\le s$ and $a\le3s$. No term lies in a half $\{x_i=1\}$. Restricting $x_i=0$ at a coordinate of an exported point gives an $(a-1,b-1,\ge D-1)$-gadget with the same $s$. So every slice $x_i=1$ of the target is a point or a line.
- **PROVED, S33501 (small spans).** Let $F(r)$ be the largest gap $\min\dim t_j-\dim\tau$ over stabilizer states $\tau$ spanned by at most $r$ stabilizer states. Then $F(2)=F(3)=2$, $F(4)=4$ and $F(r)\le F(r-1)+2$. Tools: a two-term support bound (Reed–Muller), a kill step (Pauli projection) and $Q(3)=4$. In particular no point is spanned by three states of dimension $\ge3$, and no line by three of dimension $\ge4$.
- **PROVED, S33502.** $Q(n)\ge\lceil n/2\rceil+2$ for all $n\ge3$: one more than the refereed S4518, and it recovers S4523.
- **PROVED, S33503.** If $r$ states of dimension $\ge F(r-1)+2$ span a point, every support contains it. If they span a line, every support contains both points, or neither with their difference in its direction space.
- **PROVED, S33504 (main).** An $s$-term gadget with $s\ge3$ has $D\le F(s-1)+2$. So $D\le4$ for $s\le4$ (with S33003, S33211), $D\le6$ for $s=5$, and $D\le2s-4$ in general.
  - Proof idea: by S33503 and S33313(iv) every support contains $E_a$, hence $O_a$, and the slice count then fails.
  - All first cases of S33004 are impossible: $(7,1,5)$, $(8,2,5)$, $(9,3,5)$, $(8,0,5)$, $(9,1,5)$, and also $(10,2,5)$, $(11,3,5)$, $(12,4,5)$.
  - A 5-gadget needs $s\ge5$ and $a\ge10$. A gadget that refutes W-stability at threshold $w$ needs at least $\frac w2+2.5$ terms.
- **PROVED, S33505.** Gadgets whose terms all have full support $O_a$ have at most two terms. $W_6$ has no optimal decomposition with all terms of dimension $\ge4$; this was $(6,0,4)$, left open by referee 22. Three-term gadgets of dimension 4 have no free coordinate, so they are of types $(7,1)$, $(8,2)$ or $(9,3)$; whether those occur is open.
- **SKETCH:** in a four-term span of a point by states of dimension $\ge4$, all four have dimension exactly 4 (Remark 13).
- **OPEN, S33506 (Q-G5).** Is there an $(a,a-10,5)$-gadget for some $10\le a\le15$? The first case is an optimal decomposition of $W_{10}$ by five states of dimension $\ge5$.
  - The slice method stops here because four states of dimension 4 span a point (the double lift).
  - A proof would need a five-state version of S33503 at dimension 4, plus an argument for terms lying in $\{x_i=0\}$.
  - No construction candidate was found.

Proposed cards: `cards-29/S33500`–`S33506`; ids S33507–S33529 unused. File: `attacks/round52-first-rungs/29-gadgets-dimension-5.md`.
