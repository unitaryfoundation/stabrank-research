# auto-S42940-young-blocks

## Claim

[[S42940]] (Conj CAP_poly: a $d$-dimensional stabilizer span captures at most $Ad^CF^n$ of $T^{\otimes n}$, uniformly in $n$). Priority high; CAP_poly implies LOWCAP ([[S44263]]), which reaches [[S41800]] through [[S44262]] and [[S43381]], all refereed. Agent B, run 89, 2026-12-04. Reserved ids: S46300-S46339 (open PRs reach S46299). No open PR claims S42940. Agent B did not state the card.

## Method

**Young-subgroup symmetrisation.** Split the qubits into blocks $B_1,\dots,B_m$ and let $H=S_{B_1}\times\dots\times S_{B_m}$, with $\Pi_H$ the projection onto $H$-invariant vectors. Since $T^{\otimes n}$ is $H$-invariant, $\mathrm{cap}_V\le\mathrm{cap}_{\Pi_HV}$ for every subspace $V$, as in Lemma 3.4 of `attacks/auto-S44260-lowcap/README.md` (PR 187, card S46260, not yet on main).

Full symmetrisation ($m=1$) loses $\binom nk$ on a state of defect $k$ and helps only near-symmetric lists. With blocks the loss is $\prod_b\binom{|B_b|}{k_b}$ for block defects $k_b$, and the target per block is $T^{\otimes|B_b|}$.

**Steps.**
1. A blockwise form of [[S43700]]: a stabilizer state whose defect in every block is at most $J_b$ is, in each block, a Pauli-basis GHZ block on all but $O(J_b)$ qubits. The basis may vary per block and the blocks may be entangled. Prove it, or find what replaces it.
2. A Gram floor for products of per-block Dicke states in mixed bases, and the resulting capture bound.
3. Which spans this reaches with polynomial dimension, beyond permutation-invariant spans: $H$-invariant spans by Schur–Weyl, and lists of block-near-symmetric terms.

**Hypothesis.** CAP_poly holds, with exponent 9 or so, on every $H$-invariant stabilizer span for every Young subgroup $H$ with blocks of size at least $c\log n$, or a clean barrier shows why entanglement across blocks breaks the blockwise structure theorem.

## Log

- 2026-12-04 run 89: claimed.
- 2026-12-04 run 89: the hypothesis holds for blocks of logarithmic size (`README.md#01-agent-young`, fresh-context agent; sections 0-3 checked line by line by agent B).
  - S46300: CAP_poly with $6D^{353}F^n$ on every Young-invariant stabilizer span with blocks of at least $\max(300,6\log_2n)$ qubits; a list bound charging each term to its block defects.
  - Barrier for constant blocks (Prop. 4.1): repetition-code encodings reduce CAP_poly for $T$ to CAP_poly for another qubit state.
  - Sent to a referee (`referees.md#02-referee-s46300`).
  - Referee: Correct, with fixes R1-R4 (wording and rounding), applied. S46300 is refereed. This is the PR's result.

# 01-agent-young

## Agent young: CAP_poly on Young-subgroup-invariant stabilizer spans

Target: S42940 (CAP_poly). Method: symmetrise over a Young subgroup $H=\prod_b S_{B_b}$.

### 0. Setup and sources read

Read: [[S42940]], [[S43700]] and [[S43701]] with their proofs (`attacks/auto-S42940-symmetric-capture/README.md`, Lemmas 2, 3, 5, 6, Theorem 7), [[S43861]], [[S43901]], and the brief's account of PR 187 (contraction lemma, $S_n$ case). Ledger search for "Young", "block-local", "blockwise", "symmetris": the Young cards [[S33620]], [[S33621]], [[S1664]], [[S33343]] concern Young-*invariant* stabilizer states and W-product decompositions, not capture of $T^{\otimes n}$; [[S43861]] (block-product terms, one partition, blocks $\le b$) and [[S43901]] (block entanglement $\le n/10$, small blocks) are capture results for a different restricted model (small blocks, few ebits across them). No card bounds capture by spans whose terms are near-symmetric inside large blocks. Novelty against the literature is not checked.

**Notation.** $F=\cos^2\frac\pi8$, $\rho=\tan^2\frac\pi8=(1-F)/F\approx0.1716$, $t_L=|T\rangle^{\otimes L}$, $\mathrm{cap}_V(\psi)=\|P_V\psi\|^2$. Blocks $B_1,\dots,B_m$ partition $[n]$, $L_b=|B_b|$, $H=\prod_bS_{B_b}$, $\Pi_H=\frac1{|H|}\sum_{h\in H}h=\bigotimes_b\Pi^{(b)}_{\rm sym}$. For a block $B$ of size $L$: $\Lambda_B=\sum_{x<y\in B}P_{xy}$ with $P_{xy}$ the singlet projector; $P^B_j$ the isotypic projector of block spin $L/2-j$ (acting as identity off $B$); $J_B(s)=\max\{j:P^B_js\ne0\}$ (block defect). For $\sigma\in\{X,Y,Z\}$, $D^\sigma_w(B)$ is the normalised $\sigma$-basis Dicke state of weight $w$ on $B$, and $S(r)=[0,r]\cup[L-r,L]$. $h$ is binary entropy, $g_L(j)=\log_2\binom Lj$. For a vector $s$ put $d_H(s)=\dim\mathrm{span}(Hs)$.

**Lemma 0.1 (contraction, PR 187).** For every subspace $V$: $\mathrm{cap}_V(t_n)\le\mathrm{cap}_{\Pi_HV}(t_n)$.
*Proof.* $\Pi_H$ is the orthogonal projector onto $H$-invariant vectors and $\Pi_Ht_n=t_n$. So $\|P_Vt_n\|^2=\langle t_n|P_Vt_n\rangle=\langle t_n|\Pi_HP_Vt_n\rangle\le\|P_{\Pi_HV}t_n\|\,\|\Pi_HP_Vt_n\|\le\|P_{\Pi_HV}t_n\|\,\|P_Vt_n\|$, using $\Pi_HP_Vt_n\in\Pi_HV$. Divide. $\square$

**Lemma 0.2 (capture through a Gram floor).** Let $e_1,\dots,e_N$ be vectors whose Gram matrix $G$ has $\lambda_{\min}(G)\ge\lambda>0$, and $M=\mathrm{span}\{e_\kappa\}$. Then $\mathrm{cap}_M(t)\le\lambda^{-1}\sum_\kappa|\langle e_\kappa|t\rangle|^2$; the same holds for every sub-family, since a principal submatrix has $\lambda_{\min}\ge\lambda_{\min}(G)$.
*Proof.* With $E=[e_1\cdots e_N]$, $P_M=EG^{-1}E^*$ and $\langle t|P_M|t\rangle=c^*G^{-1}c\le\|c\|^2/\lambda$ for $c=E^*t$. $\square$

**Lemma 0.3 (Schur–Weyl for $H$).** $(\mathbb C^2)^{\otimes n}=\bigoplus_{\vec j}\big(\bigotimes_bS^{(b)}_{j_b}\big)\otimes\big(\bigotimes_bV^{(b)}_{j_b}\big)$, the $H$-irreps $\bigotimes_bS^{(b)}_{j_b}$ pairwise non-isomorphic, isotypic projectors $P_{\vec j}=\prod_bP^{B_b}_{j_b}$ in the group algebra of $H$. Hence if $W$ is $H$-invariant and $P_{\vec j}W\ne0$ then $\dim W\ge\prod_bf^{(b)}_{j_b}$, $f^{(b)}_j=\binom{L_b}j-\binom{L_b}{j-1}$. In particular for any vector $s$ and any $\vec j$ with $P_{\vec j}s\ne0$: $d_H(s)\ge\prod_bf^{(b)}_{j_b}$.
*Proof.* Tensor product of the $m$ copies of Lemma 3 of `attacks/auto-S42940-symmetric-capture/README.md` (the proof file of S43701); $P_{\vec j}W\subseteq W$ is a nonzero invariant subspace of the $\vec j$-isotypic component and contains an irrep. $\square$

**Lemma 0.4.** For $L\ge300$ and $0\le j\le L/2$: $f_j\ge\binom Lj^{5/6}$.
*Proof.* $j=0$: equality. $f_j=\binom Lj\frac{L-2j+1}{L-j+1}$. If $1\le j\le L/3$: the fraction is $\ge\frac12$ and $\binom Lj\ge L\ge64$, so $\binom Lj^{-1/6}\le\frac12$. If $L/3<j\le L/2$: the fraction is $\ge\frac1{L+1}$ and $\binom Lj\ge\binom L{\lceil L/3\rceil}\ge2^{Lh(1/3)}/(L+1)\ge(L+1)^6$, because $0.918L\ge7\log_2(L+1)$ for $L\ge300$ ($275.4\ge57.7$ at $300$, and the left side grows faster). $\square$

### 1. Blockwise structure theorem

The proof of [[S43700]] localises verbatim: every step uses only correlators $\langle s|\sigma_a\sigma_b|s\rangle$ of the *global* stabilizer state, the singlet sum over pairs inside one set of qubits, and commutation of two-qubit Paulis inside that set. Entanglement with the outside plays no role. I restate it with the hypothesis on the mean $\langle\Lambda_B\rangle$ rather than on the defect, because Lemma 1.2 needs that form.

**Lemma 1.0 (block singlet sum).** $\Lambda_B$ acts on the range of $P^B_j$ as $j(L+1-j)/2$. Hence $\langle s|\Lambda_B|s\rangle=\sum_j\|P^B_js\|^2\,j(L+1-j)/2$, and $\langle s|\Lambda_B|s\rangle\le J(L+1-J)/2$ if $J_B(s)\le J\le(L+1)/2$.
*Proof.* $\vec S_x\cdot\vec S_y=\frac14-P_{xy}$ gives $S_B^2=\frac{L(L+2)}4-2\Lambda_B$; block spin $L/2-j$ gives $S_B^2=(L/2-j)(L/2-j+1)$; subtract. $j(L+1-j)$ increases for $j\le(L+1)/2$. $\square$

**Lemma 1.1 (blockwise S43700).** Let $s$ be an $n$-qubit stabilizer state with signed stabilizer group $G$, $B\subseteq[n]$ with $|B|=L\ge64$, and suppose $\langle s|\Lambda_B|s\rangle\le J(L+1-J)/2$ for a real $0\le J\le L/64$. Then there are $\sigma\in\{X,Y,Z\}$ and $B'\subseteq B$ with $r:=|B\setminus B'|\le8J$, $|B'|\ge(3L-1)/4$, and $+\sigma_x\sigma_y\in G$ for all $x,y\in B'$. Consequently, in any product basis that is the $\sigma$-eigenbasis on $B$, every basis string in the support of $s$ is constant on $B'$, and $J_B(s)\le r$.

*Proof.* (a) *Triplet pairs.* For $x\ne y$ in $B$, $\langle\sigma_x\sigma_y\rangle\in\{0,\pm1\}$ and $(X_xX_y)(Y_xY_y)=-Z_xZ_y$, so $\Sigma_{xy}=\langle XX\rangle+\langle YY\rangle+\langle ZZ\rangle\in\{0,1,-1,-3\}$ and $\langle P_{xy}\rangle=(1-\Sigma_{xy})/4$. Call $\{x,y\}$ triplet if $\langle P_{xy}\rangle=0$, i.e. $\Sigma=1$, which forces at least one $\langle\sigma\sigma\rangle=+1$ (referee R1: not exactly one, e.g. a Bell pair; step (b) makes the colour unique anyway), i.e. $+\sigma_x\sigma_y\in G$ for some $\sigma$. Non-triplet pairs have $\langle P_{xy}\rangle\ge\frac14$. So the number $N$ of non-triplet pairs inside $B$ satisfies $N\le4\langle\Lambda_B\rangle\le2J(L+1)$.
(b) *Colours.* If $y\in B$ has triplet partners $c\ne c'$ in $B$ with $+\sigma_y\sigma_c,+\tau_y\tau_{c'}\in G$, these commute; they overlap only at $y$, so $\sigma=\tau$. Thus such $y$ has a single colour $\kappa_y$.
(c) *Large class.* Let $D_y$ be the number of non-triplet partners of $y$ inside $B$ ($\sum_yD_y=2N$) and $H_0=\{y\in B:D_y\le L/4\}$. Then $|B\setminus H_0|\le8N/L\le16J(L+1)/L\le(L+1)/4$. Each $y\in H_0$ has $\ge\frac34L-1$ triplet partners in $B$; two points $y,y'\in H_0$ have at least $2(\frac34L-2)-(L-2)=\frac L2-2\ge1$ common triplet partners $c\notin\{y,y'\}$, and $c$ (having two triplet partners) is coloured, so $\kappa_y=\kappa_c=\kappa_{y'}=:\sigma$ and $+\sigma_y\sigma_{y'}=(\sigma_y\sigma_c)(\sigma_c\sigma_{y'})\in G$. Put $B'=H_0\cup\{a\in B:+\sigma_a\sigma_h\in G\text{ for some }h\in H_0\}$; chaining through $H_0$ gives $+\sigma_a\sigma_{a'}\in G$ for all $a,a'\in B'$, and $|B'|\ge|H_0|\ge(3L-1)/4$.
(d) *The rest.* Let $y\in B\setminus B'$, $a\in B'$ and suppose $+\tau_a\tau_y\in G$. Take $a'\in B'\setminus\{a\}$; $+\sigma_a\sigma_{a'}\in G$ and commutation at $a$ forces $\tau=\sigma$ (note $a'\ne y$). If $a\in H_0$ then $y\in B'$ by definition; otherwise $+\sigma_a\sigma_h\in G$ for some $h\in H_0$ and $+\sigma_h\sigma_y=(\sigma_h\sigma_a)(\sigma_a\sigma_y)\in G$, so again $y\in B'$: a contradiction. So $D_y\ge|B'|$ for $y\in B\setminus B'$, hence $r|B'|\le2N\le4J(L+1)$ and $r\le\frac{16J(L+1)}{3L-1}\le8J$ (as $2(L+1)\le3L-1$).
(e) *Form and defect.* $s$ is fixed by every $\sigma_a\sigma_{a'}$, $a,a'\in B'$, so its support strings are constant on $B'$ in the $\sigma$-basis. Each $|c\rangle_\sigma^{\otimes B'}$ lies in the symmetric subspace of $B'$ (spin $|B'|/2$), so $s\in\mathrm{Sym}(B')\otimes(\text{rest})$; coupling spin $|B'|/2$ with the $r$ spins of $B\setminus B'$ gives block spin $\ge(|B'|-r)/2=L/2-r$, i.e. $J_B(s)\le r$. $\square$

With $J=J_B(s)$ (Lemma 1.0) this is the brief's Task 1, **proved**: *if $L_b\ge64$ and $J_b(s)\le L_b/64$, then on block $b$ there are $\sigma_b$ and $R_b=B_b\setminus B'_b$ with $|R_b|\le8J_b(s)$ and $+\sigma_{b,x}\sigma_{b,y}\in G$ for $x,y\in B'_b$*, for every block simultaneously, whatever the entanglement across blocks. All these operators lie in one abelian group $G$, so in the mixed product basis ($\sigma_b$-basis on $B_b$) the support of $s$ is constant on every $B'_b$ at once:
$$s=\sum_{\epsilon\in\{0,1\}^m}\Big(\bigotimes_b|\epsilon_b\rangle_{\sigma_b}^{\otimes B'_b}\Big)\otimes\phi_\epsilon,\qquad\phi_\epsilon\text{ on }\textstyle\bigcup_bR_b,$$
with the "block bits" $\epsilon$ arbitrarily correlated (e.g. one GHZ state across all of $[n]$: $J_b=0$, $R_b=\emptyset$ for all $b$). No counterexample exists in the regime $J_b\le L_b/64$, $L_b\ge64$. For $J_b>L_b/64$ the statement is not claimed (and is false in general: a random stabilizer state has $J_b\approx L_b/2$).

### 1b. Mean versus maximum block defect, and simultaneous defects

**Lemma 1.2 (mean defect).** Let $s$ be a stabilizer state, $|B|=L\ge64$, $J^*=J_B(s)$, and $p(j)=\|P^B_js\|^2$. Then $\mathbb E_p[j]\ge\frac{63}{64}\min(J^*/8,\,L/64)\ge\frac{63}{2048}J^*$.
*Proof.* Trivial if $J^*=0$. Let $J_0=\min(J^*/8,L/64)$. For every real $J\in[0,J_0)$: if $\langle\Lambda_B\rangle\le J(L+1-J)/2$, Lemma 1.1 would give $J^*\le r\le8J<J^*$. So $\langle\Lambda_B\rangle>J(L+1-J)/2$ for all such $J$, hence $\langle\Lambda_B\rangle\ge J_0(L+1-J_0)/2$. By Lemma 1.0, $\langle\Lambda_B\rangle\le\frac{L+1}2\mathbb E[j]$. So $\mathbb E[j]\ge J_0(1-\frac{J_0}{L+1})\ge\frac{63}{64}J_0$. Finally $J^*\le L/2$ gives $L/64\ge J^*/32$. $\square$

So for stabilizer states the maximum and the mean of the block defect agree up to the factor $2048/63\approx32.5$. This is what defeats the "different blocks, different components" problem for a single state.

**Lemma 1.3 (simultaneous defects; orbit dimension).** Let $H$ be a Young subgroup with all $L_b\ge300$ and $s$ a stabilizer state. Then
$$\prod_b\binom{L_b}{J_b(s)}\le d_H(s)^{39.1}.$$
*Proof.* Let $\vec j$ be distributed by $p(\vec j)=\|P_{\vec j}s\|^2$ (the $P^{B_b}_{j}$ for different blocks commute), with marginals as in Lemma 1.2. On $\{0,\dots,\lfloor L/2\rfloor\}$, $g_L(j)=\log_2\binom Lj$ is concave with $g(0)=0$, so $g(j)\ge\frac j{J^*}g(J^*)$ for $0\le j\le J^*$; every $j$ in the support satisfies $j\le J^*_b=J_b(s)$. Hence by Lemma 1.2, $\mathbb E\,g_{L_b}(j_b)\ge\frac{63}{2048}g_{L_b}(J_b(s))$ for each $b$. By linearity some $\vec j$ with $P_{\vec j}s\ne0$ has $\sum_bg_{L_b}(j_b)\ge\frac{63}{2048}\sum_bg_{L_b}(J_b(s))$. Lemmas 0.3 and 0.4 give $\log_2d_H(s)\ge\frac56\sum_bg_{L_b}(j_b)$. And $\frac65\cdot\frac{2048}{63}=39.01$. $\square$

### 2. Per-block Dicke spans; the Gram floor across basis patterns

Fix $H$ with blocks of size $L_b\ge300$, and stabilizer states $s_1,\dots,s_k$. Call block $b$ **good for $i$** if $J_b(s_i)\le L_b/160$, else **bad for $i$**. For good $(i,b)$, Lemma 1.1 with $J=J_b(s_i)$ (Lemma 1.0) gives $\sigma^{(i)}_b$ and $r^{(i)}_b\le8J_b(s_i)\le L_b/20$, with $J_b(s_i)\le r^{(i)}_b$ (so $r^{(i)}_b=0$ iff $J_b(s_i)=0$).

**Lemma 2.1 (cover).** $\Pi_Hs_i\in X^{(i)}:=\bigotimes_{b\text{ good}}U^{(i)}_b\otimes\bigotimes_{b\text{ bad}}\mathcal H_{B_b}$ with $U^{(i)}_b=\mathrm{span}\{D^{\sigma^{(i)}_b}_w(B_b):w\in S(r^{(i)}_b)\}$.
*Proof.* Expand $s_i$ in the product basis that is the $\sigma^{(i)}_b$-basis on good blocks (any basis on bad ones). By Lemma 1.1 and the remark after it, every support string has weight in $S(r^{(i)}_b)$ on each good block. $\Pi_H=\bigotimes_b\Pi^{(b)}_{\rm sym}$ maps $|x_{B_b}\rangle_\sigma$ to $\binom{L_b}{|x_{B_b}|}^{-1/2}D^\sigma_{|x_{B_b}|}$. $\square$

**Per-block system.** Let $r_b=\max\{r^{(i)}_b:b\text{ good for }i\}$ (if no $i$ is good on $b$, set $\mathcal D_b=\emptyset$). Let $\mathcal D_b=\{D^\sigma_w(B_b):\sigma\in\{X,Y,Z\},w\in S(r_b)\}$ ($\le6(r_b+1)$ vectors), $\mathcal O_b$ an orthonormal basis of $(\mathrm{span}\,\mathcal D_b)^\perp\subseteq\mathcal H_{B_b}$, and $\mathcal E_b=\mathcal D_b\cup\mathcal O_b$. The product system is $\mathcal E=\{\bigotimes_be_b:e_b\in\mathcal E_b\}$.

**Lemma 2.2 (Gram floor, no $3^m$).** (Put $\epsilon_b=0$ on a block where no $s_i$ is good, since then $\mathcal D_b=\emptyset$ and $G(\mathcal E_b)=I$.) $\lambda_{\min}G(\mathcal D_b)\ge1-\epsilon_b$ with $\epsilon_b=4(r_b+1)2^{-L_b/2}\binom{L_b}{r_b}\le2^{-0.18L_b}$, and $\lambda_{\min}G(\mathcal E)\ge\prod_b(1-\epsilon_b)$.
*Proof.* Same-basis vectors are orthonormal ($S(r_b)$ is two disjoint intervals as $r_b\le L_b/20$). The product eigenbases of $X,Y,Z$ are mutually unbiased, $|\langle x_\sigma|y_\tau\rangle|=2^{-L/2}$, so $|\langle D^\sigma_w|D^\tau_{w'}\rangle|\le2^{-L/2}\sqrt{\binom Lw\binom L{w'}}\le2^{-L/2}\binom L{r_b}$ for $w,w'\in S(r_b)$, $\sigma\ne\tau$. Each row has $\le4(r_b+1)$ such entries: Gershgorin. Numerically $\binom L{r}\le2^{Lh(1/20)}=2^{0.2864L}$, and $4(L/20+1)\le2^{0.0336L}$ for $L\ge300$ ($64\le2^{10.08}$, ratio increasing), giving $\epsilon_b\le2^{-0.18L}$. $G(\mathcal E_b)=G(\mathcal D_b)\oplus I$, and $G(\mathcal E)=\bigotimes_bG(\mathcal E_b)$ (Kronecker product of positive definite matrices), whose eigenvalues are products. $\square$

So the basis patterns $(\sigma_1,\dots,\sigma_m)\in\{X,Y,Z\}^m$ cost nothing: all patterns live in one tensor-product system whose Gram floor is a product of per-block floors, each $1-2^{-0.18L_b}$. The only requirement is $\sum_b\epsilon_b$ bounded, i.e. blocks of size $\Omega(\log n)$.

### 3. Capture bounds: lists, and CAP_poly for H-invariant spans

**Theorem 3.1 (Young capture for lists).** Let $H=\prod_bS_{B_b}$ (then $n\ge300$ automatically) a Young subgroup all of whose blocks have $L_b\ge\max(300,\,6\log_2n)$. For all stabilizer states $s_1,\dots,s_k$ and $V=\mathrm{span}\{s_i\}$:
$$\mathrm{cap}_V(t_n)\ \le\ 2e\,F^n\sum_{i=1}^k\prod_b\binom{L_b}{J_b(s_i)}^9\ \le\ 2e\,F^n\sum_{i=1}^k d_H(s_i)^{352}.$$

*Proof.* By Lemma 0.1, $\mathrm{cap}_V\le\mathrm{cap}_{\Pi_HV}$, and $\Pi_HV=\mathrm{span}\{\Pi_Hs_i\}\subseteq\sum_iX^{(i)}$ (Lemma 2.1). Each $U^{(i)}_b$ is spanned by a subset $\mathcal D^{(i)}_b\subseteq\mathcal D_b$ (since $r^{(i)}_b\le r_b$), and $\mathcal H_{B_b}$ by $\mathcal E_b$. So $X^{(i)}$ is spanned by the product sub-family $\mathcal E^{(i)}=\prod_{b\text{ good}}\mathcal D^{(i)}_b\times\prod_{b\text{ bad}}\mathcal E_b\subseteq\mathcal E$, and $\Pi_HV\subseteq\mathrm{span}\,\mathcal K$ with $\mathcal K=\bigcup_i\mathcal E^{(i)}$. Lemma 0.2 with Lemma 2.2:
$$\mathrm{cap}_V(t_n)\le\lambda^{-1}\sum_{\kappa\in\mathcal K}|\langle e_\kappa|t_n\rangle|^2\le\lambda^{-1}\sum_i\sum_{\kappa\in\mathcal E^{(i)}}|\langle e_\kappa|t_n\rangle|^2=\lambda^{-1}F^n\sum_i\Gamma_i,\qquad\Gamma_i=\prod_b\phi^{(i)}_b,$$
by factorisation over blocks, where $\phi^{(i)}_b=F^{-L_b}\sum_{e\in\mathcal D^{(i)}_b}|\langle e|t_{L_b}\rangle|^2$ for good $b$ and $\phi^{(i)}_b=F^{-L_b}\sum_{e\in\mathcal E_b}|\langle e|t_{L_b}\rangle|^2$ for bad $b$.

*Dicke overlaps.* With $p=|\langle0_\sigma|T\rangle|^2\in\{\frac12,F,1-F\}$, all strings of weight $w$ have the same amplitude, so $|\langle D^\sigma_w|t_L\rangle|^2=\binom Lwp^{L-w}(1-p)^w\le\binom LwF^L$, and $\sum_w$ over one basis is $\le1$.
- Good, $J_b(s_i)=0$ ($r=0$): $\phi=F^{-L}(p^L+(1-p)^L)$, which is $1+\rho^L$ for $\sigma\in\{X,Y\}$ and $2(2F)^{-L}$ for $\sigma=Z$; both $\le1+2\cdot0.6^L$.
- Good, $J^*:=J_b(s_i)\ge1$: $\phi\le2(r+1)\binom Lr$ with $r\le8J^*\le L/20$, so $\binom Lr\le\binom L{8J^*}\le(eL/8J^*)^{8J^*}\le(L/J^*)^{8J^*}\le\binom L{J^*}^8$, and $2(r+1)\le18J^*\le\binom L{J^*}$ ($J^*=1$: $18\le300$; $J^*\ge2$: $\binom L{J^*}\ge160^{J^*}$). So $\phi\le\binom L{J^*}^9$.
- Bad ($J^*>L/160$): $\sum_{e\in\mathcal D_b}|\langle e|t\rangle|^2\le3$ and $\|P_{\mathcal O_b}t\|^2\le1$, so $\phi\le4F^{-L}$. With $k_0=\lceil L/160\rceil\le J^*\le L/2$, $\binom L{J^*}\ge\binom L{k_0}\ge(L/k_0)^{k_0}$ and $L/k_0\ge160L/(L+160)\ge104$, so $\log_2\binom L{J^*}\ge\frac{\log_2104}{160}L\ge0.041878L$, while $\log_2(4F^{-L})=2+0.22845L\le0.2513L=6\cdot0.041878L$ for $L\ge88$ (referee R2 corrected the rounding). So $\phi\le\binom L{J^*}^6$.

Hence $\Gamma_i\le\prod_b(1+2\cdot0.6^{L_b})\cdot\prod_b\binom{L_b}{J_b(s_i)}^9$. The number of blocks is $m\le n/300$, and $0.6^{L_b}\le0.6^{6\log_2n}=n^{-4.42}$, so the first product is $\le e^{2n^{-3.4}}\le e$. For $\lambda$: $\sum_b\epsilon_b\le m\,2^{-0.18L_{\min}}\le n\min(2^{-54},n^{-1.08})<\frac12$ (if $n\le2^{50}$ use $2^{-54}$, else $n^{-0.08}<2^{-4}$), so $\lambda\ge\prod(1-\epsilon_b)\ge\frac12$. This gives the first inequality; Lemma 1.3 gives the second ($9\times39.1=351.9$). $\square$

**Corollary 3.2 (CAP_poly on Young-invariant spans).** Let $H$ be as in Theorem 3.1 and $W$ an $H$-invariant stabilizer span of dimension $D$. Then
$$\|P_WT^{\otimes n}\|^2\le2e\,D^{353}F^n\le6\,D^{353}F^n.$$
*Proof.* $W$ has a basis of stabilizer states $s_1,\dots,s_D$; $V=W$, and $d_H(s_i)\le D$ because $\mathrm{span}(Hs_i)\subseteq W$. Apply Theorem 3.1 with $k=D$. $\square$

This is CAP_poly ([[S42940]]) with $A=6$, $C=353$ on the class of $H$-invariant stabilizer spans, uniformly in $n$, for every Young subgroup with all blocks $\ge\max(300,6\log_2n)$; the case $m=1$ reproduces the PR 187 / [[S43701]] situation with a worse exponent. The exponent is not optimised: it is $1+9\times39$, the $39$ coming from the mean-versus-max ratio $2048/63$ of Lemma 1.2 and the $9$ from $\binom L{8J}\le\binom LJ^8$. No factor $3^m$ or $\prod_b(r_b+1)$ survives: patterns are absorbed by Lemma 2.2, and $\prod_b(r_b+1)$ is charged per state to $\binom{L_b}{J_b(s_i)}$, which Lemma 1.3 charges to $d_H(s_i)$ *simultaneously over blocks*.

**Remarks.** (1) The class is genuinely larger than $S_n$-invariant spans: it contains $W_1\otimes\cdots\otimes W_m$ for $S_{L_b}$-invariant stabilizer spans $W_b$ (dimension $\prod\dim W_b$), sums of $H$-orbit spans of states entangled across blocks (e.g. a GHZ state on $[n]$ with a few qubits of each block rotated), and orbit spans whose terms have defect in some blocks only. (2) Theorem 3.1 is a list statement that needs no invariance: a $d$-dimensional span with a stabilizer basis whose members have $H$-orbit dimension $\le d^{c}$ for one admissible $H$ satisfies CAP_poly with exponent $1+352c$. (3) Small blocks can be added at a price: a block treated as bad with $\phi\le F^{-L}$ (use an orthonormal basis of $\mathcal H_{B_b}$ only) costs an uncharged factor $F^{-L_b}$; so if blocks of total size $n_{\rm s}$ are below $\max(300,6\log_2n)$, the bound is $6D^{353}F^{n-n_{\rm s}}$.

### 4. Where the method stops: constant-size blocks

Nothing in Task 1 breaks (Section 1). What needs blocks of size $\Omega(\log n)$ is the uniformity in $n$: the Gram floor $\prod_b(1-\epsilon_b)$ and the zero-defect factors $\prod_b(1+\rho^{L_b})$. The following shows that this is not an artefact of the proof.

**Proposition 4.1 (repetition-code barrier).** Fix $L\ge1$, let $n=mL$ and $H=S_L^{\,m}$ (consecutive blocks). Let $\mathrm{Enc}:(\mathbb C^2)^{\otimes m}\to(\mathbb C^2)^{\otimes n}$ be the isometry $|\epsilon\rangle\mapsto\bigotimes_b|\pm\rangle^{\otimes B_b}$ ($+$ for $\epsilon_b=0$, $-$ for $\epsilon_b=1$). Put $a=\langle+|T\rangle$, $\beta=\langle-|T\rangle$ (so $|a|^2=F$, $|\beta|^2=1-F$), $u_L=\bar a^{\,L}|0\rangle+\bar\beta^{\,L}|1\rangle$ and $\hat u_L=u_L/\|u_L\|$. Then:
1. $\mathrm{Enc}$ maps stabilizer states to stabilizer states and every $m$-qubit stabilizer span $\bar W$ to an $H$-invariant stabilizer span $\mathrm{Enc}\,\bar W$ of the same dimension.
2. $\mathrm{cap}_{\mathrm{Enc}\bar W}(t_n)=(F^L+(1-F)^L)^m\,\mathrm{cap}_{\bar W}(\hat u_L^{\otimes m})$.
3. $\hat u_L$ has stabilizer fidelity $F_u=F^L/(F^L+(1-F)^L)=1/(1+\rho^L)<1$, so $F^n=(F^L+(1-F)^L)^mF_u^m$, and on the class $\{\mathrm{Enc}\,\bar W\}$ the inequality $\mathrm{cap}\le Ad^CF^n$ is *equivalent* to $\mathrm{cap}_{\bar W}(\hat u_L^{\otimes m})\le Ad^CF_u^m$ for all $m$ and all $\bar W$: CAP_poly for the non-stabilizer qubit state $\hat u_L$.

*Proof.* (1) $\mathrm{Enc}=H^{\otimes n}\circ(\text{CNOT fan-out of each logical qubit to }L-1\text{ fresh }|0\rangle\text{ ancillas})$, a Clifford circuit with stabilizer ancillas. Its image lies in $\bigotimes_b\mathrm{Sym}^{L}$, which $\Pi_H$ fixes pointwise, so every subspace of it is $H$-invariant. (2) $P_{\mathrm{Enc}\bar W}=\mathrm{Enc}\,P_{\bar W}\,\mathrm{Enc}^*$, so $\mathrm{cap}=\|P_{\bar W}\mathrm{Enc}^*t_n\|^2$, and $\mathrm{Enc}^*t_n=\bigotimes_b(\langle+|^{\otimes L}t_L\,|0\rangle+\langle-|^{\otimes L}t_L\,|1\rangle)=u_L^{\otimes m}$ (up to the conjugation convention), with $\|u_L\|^2=F^L+(1-F)^L$. (3) The Bloch vector of $\hat u_L$ has $z=\frac{F^L-(1-F)^L}{F^L+(1-F)^L}\ge2F-1=\frac1{\sqrt2}$ and $x^2+y^2=1-z^2\le z^2$, so the closest of the six stabilizer states is $|0\rangle$, with fidelity $(1+z)/2=F_u$. $\square$

So for **constant** block size $L$, CAP_poly on $H$-invariant stabilizer spans contains CAP_poly for $\hat u_L^{\otimes m}$, an open problem of the same type as [[S42940]] (for $L=1$, $\hat u_1$ is the complex conjugate of $H|T\rangle$, and complex conjugation and Cliffords preserve stabilizer spans and capture, so it is S42940 itself). The gap $(1+\rho^L)^m$ between the trivial bound $\|u_L\|^{2m}$ and $F^n$ is exponential in $m=n/L$; it becomes $O(1)$ exactly when $m\rho^L=O(1)$, i.e. $L\ge\log_2n/\log_2(1/\rho)\approx0.39\log_2n$. Theorem 3.1 needs $L\ge6\log_2n$; the constant $6$ is not optimised, but Proposition 4.1 shows that *some* $\Omega(\log n)$ lower bound on block size is necessary for any proof that does not also settle CAP_poly for $\hat u_L$. In this sense Young symmetrisation with $\Omega(\log n)$ blocks is as far as symmetrisation alone can go.

**Why this does not reach general spans.** Typical stabilizer states have block defect $J_b(s)$ near $L_b/2$ in every block of every admissible $H$, so the charge $\prod_b\binom{L_b}{J_b(s)}$ of Theorem 3.1 is $2^{\Theta(n)}$ and the bound is vacuous for spans containing such terms. Any partition into blocks of size $\ge6\log_2n$ leaves at most $n/(6\log_2 n)$ blocks, and a term near-symmetric on all of them is a "GHZ-on-blocks" state with $O(1)$ defect per block on average; random stabilizer states are not. The method is a restricted-model theorem, like [[S43861]] and [[S43901]] but in the opposite regime (large blocks, terms near-symmetric inside blocks, arbitrary entanglement across blocks, any list length).

**What I did not do.** Optimise the exponent $353$ (the obvious levers: replace the Gershgorin threshold $L/160$ by a larger one, and use the true Dicke tail $\binom Lr\rho^r$ instead of $\binom Lr$, which would give a factor $\binom{L}{r}\rho^{r}$ per block). Check whether CAP_poly for $\hat u_L$ with fixed $L\ge2$ is any easier than S42940 (e.g. via S42942-type monotonicity in the state).

### Hand-back

Proved (complete proofs in this file, constants explicit; not refereed; novelty only checked against ledger cards, not the literature):
- **Lemma 1.1 (Task 1, blockwise S43700), Section 1.** For a stabilizer state $s$, block $B$ of size $L\ge64$, $\langle\Lambda_B\rangle\le J(L+1-J)/2$, $J\le L/64$ (in particular $J_B(s)\le J$): $\sigma$ and $B'\subseteq B$, $|B\setminus B'|\le8J$, with $+\sigma_x\sigma_y\in G$ on $B'$, and $J_B(s)\le|B\setminus B'|$. The S43700 proof localises verbatim; entanglement across blocks is irrelevant; holds in all blocks at once. No counterexample exists in this regime.
- **Lemma 1.2, 1.3, Section 1b.** Mean block defect $\ge\frac{63}{2048}$ max; hence $\prod_b\binom{L_b}{J_b(s)}\le d_H(s)^{39.1}$ (blocks $\ge300$), $d_H(s)=\dim\mathrm{span}(Hs)$: one state forces all its block defects into one Schur–Weyl component.
- **Lemma 2.2, Section 2.** Per-block 3-basis Dicke systems have Gram floor $1-2^{-0.18L}$ (defect $\le L/160$); the product over blocks has the product floor, so basis patterns cost no $3^m$.
- **Theorem 3.1, Section 3.** Blocks $L_b\ge\max(300,6\log_2n)$, any stabilizer list: $\mathrm{cap}\le2eF^n\sum_i\prod_b\binom{L_b}{J_b(s_i)}^9\le2eF^n\sum_id_H(s_i)^{352}$.
- **Corollary 3.2.** CAP_poly with $A=6$, $C=353$ on every $H$-invariant stabilizer span, $H$ Young with all blocks $\ge\max(300,6\log_2n)$; includes tensor products of symmetric spans over blocks and orbit spans of states entangled across blocks. Small blocks of total size $n_s$ cost $F^{-n_s}$ (Remark 3).

Barrier (Proposition 4.1, Section 4, complete): for constant block size $L$, the $H$-invariant class contains the repetition-encoded copies $\mathrm{Enc}\,\bar W$ of all $m$-qubit stabilizer spans, and CAP_poly on them is equivalent to CAP_poly for the non-stabilizer qubit state $\hat u_L\propto\bar a^L|0\rangle+\bar\beta^L|1\rangle$ (stabilizer fidelity $1/(1+\rho^L)$). So some $\Omega(\log n)$ block size is necessary for any symmetrisation proof that does not settle that problem; the threshold for the trivial bound is $L\approx0.39\log_2n$.

Open: exponent $353$ is crude (levers in Section 4); CAP_poly for $\hat u_L$ at fixed $L\ge2$; general spans (typical terms have block defect $\approx L_b/2$, charge $2^{\Theta(n)}$, Theorem 3.1 vacuous).

Methods:
- blockwise localisation of S43700 (singlet sum per block): proved
- mean-vs-max defect + concavity to get simultaneous block defects for one state: proved
- tensor-product Gram floor across basis patterns: proved (needs blocks $\Omega(\log n)$)
- CAP_poly on Young-invariant spans via per-state charging to orbit dimension: proved (blocks $\ge\max(300,6\log_2n)$, $C=353$)
- constant-size blocks: barrier (equivalent to CAP_poly for $\hat u_L$, repetition encoding)
- extension to general spans: stalled (typical block defects linear)
