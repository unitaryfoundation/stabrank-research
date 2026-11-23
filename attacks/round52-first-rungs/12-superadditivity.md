# Line 12: superadditivity of $\chi(D^n_2)$ without $W$-stability

Status: DONE (superadditivity for all large blocks not reached). Proved: a Sylvester bound across a cut, giving superadditivity up to one for product decompositions (Theorem 1, Corollary 2); an unconditional row step $\chi(D^n_2)\ge\chi(D^{n-3}_2)+1$ (Theorem 3), which gives superadditivity up to one whenever one block has at most six qubits and closes the cell $(3,7)$ of S32873; a code-step lemma killing several terms at once (Lemma 5) and the reduction "Hamming configurations imply slope $\frac47$" (Theorem 6), calibrated at $W_3\otimes W_b$ (Proposition 7). Ids S33090–S33098 (cards in `cards-12/`); S33099–S33119 unused.

Notation as in `03-d2-slope.md`: $\delta_n=\delta_{n,2}=\sum_{|x|=2}|x\rangle$, $\chi_n=\chi(D^n_2)=\chi(\delta_n)$ ($\chi_0=\chi_1=0$), $W_m=\sum_i|e_i\rangle$ unnormalized, $e_0=|0\cdots0\rangle$, $\gamma(a,b)=\chi(W_a\otimes W_b)$. For $[n]=A\sqcup B$, $|A|=a$, $|B|=b$:
$$\delta_{a+b}=\delta_a\otimes e_0+W_a\otimes W_b+e_0\otimes\delta_b,\qquad \delta_a\oplus\delta_b:=\delta_a\otimes e_0+e_0\otimes\delta_b=\Pi^A_+\delta_{a+b},$$
with $\Pi^A_\pm=\frac12(1\pm Z^A)$. A stabilizer state is $s=\mathbf 1_{p+V}i^q$ (`writeup/wstate/main.tex`, Preliminaries), $V=V_s$ its direction space, $L_s$ its Lagrangian; (P1), (P2) of that file: Pauli projections and restrictions send stabilizer states to stabilizer states or $0$.

## 0 Inputs read

- Briefs `00-brief-wave2.md`, `00-brief.md`, `README.md`; `03-d2-slope.md` (all), `07-referee-03.md` (all).
- Cards `cards-03/`: S32861, S32862, S32863, S32866, S32873, S32874, S32875. Ledger: [[S0001]] (via main.tex), [[S0030]], [[S0031]], [[S0311]], [[S0314]], [[S0316]], [[S0317]], [[S0320]], [[S0328]], [[S0338]], [[S0349]], [[S0363]], [[S0364]], [[S0371]], [[S0373]], [[S0760]], [[S0680]], [[S0681]], [[S3602]]; `ledger/TEMPLATE.md`. [[S0366]], [[S0350]], [[S0323]] only as cited in `03`/`07`; [[S0543]] only its INDEX line.
- `writeup/wstate/main.tex` lines 120–143 (stabilizer states as functions, Weyl operators, (P1)–(P3)).
- Grep of `ledger/cards/` and `attacks/round52-first-rungs/`: no card states a Sylvester-type bound across a cut, a row step $\chi_n\ge\chi_{n-3}+1$, or commuting multi-kill ("code") steps; the only $D^n_2$ row steps are for $\gamma$ ([[S0366]], S32960). Direct-sum cards ([[S0543]], [[S3602]]) are unrelated.

## 1 Claims

### 1.1 Theorem 1 (PROVED): a Sylvester bound across a cut

For $\psi$ on $A\sqcup B$ let $M_\psi$ be the $2^a\times2^b$ matrix $M_\psi[x_A,x_B]=\psi(x_A,x_B)$, $\mathrm{SR}(\psi)=\operatorname{rank}M_\psi$ (Schmidt rank across $A|B$), $\mathrm{Col}_A\psi$ its column space and $\mathrm{Col}_B\psi$ the column space of $M_\psi^T$. For a subspace $\mathcal W$ let $\chi(\mathcal W)$ be the least number of stabilizer states whose span contains $\mathcal W$ ($\chi(\mathbb C\phi)=\chi(\phi)$).

**Theorem 1.** For every finite set $T$ of stabilizer states on $A\sqcup B$ with $\psi\in\operatorname{span}T$,
$$\sum_{s\in T}\mathrm{SR}(s)\ \ge\ \chi(\mathrm{Col}_A\psi)+\chi(\mathrm{Col}_B\psi)-\mathrm{SR}(\psi).$$

Proof. Write $\psi=\sum_sc_ss$ and drop the terms with $c_s=0$ (this lowers the left side, so it suffices to prove the bound for the rest). For each $s$ the columns $s(\cdot,y)$ of $M_s$ are restrictions of $s$ to $\{x_B=y\}$, hence stabilizer states or $0$ (P2); pick $m_s=\mathrm{SR}(s)$ of them, $u_{s,1},\dots,u_{s,m_s}$, forming a basis of $\mathrm{Col}(M_s)$, and write $M_s=\sum_ku_{s,k}w_{s,k}^T$. Since the $u_{s,k}$ are independent, $\operatorname{span}_k w_{s,k}=\mathrm{Col}(M_s^T)$, which is spanned by the rows $s(x,\cdot)$, again stabilizer states or $0$. Put $R=\sum_sm_s$, $X=[c_su_{s,k}]$ ($2^a\times R$), $Y=[w_{s,k}]^T$ ($R\times2^b$). Then $M_\psi=XY$, and Sylvester's inequality ($\operatorname{rank}XY=\operatorname{rank}Y-\dim(\operatorname{Im}Y\cap\ker X)\ge\operatorname{rank}Y-(R-\operatorname{rank}X)$) gives $\mathrm{SR}(\psi)\ge p+q-R$ with $p=\dim\sum_s\mathrm{Col}(M_s)$, $q=\dim\sum_s\mathrm{Col}(M_s^T)$. The space $\sum_s\mathrm{Col}(M_s)$ contains $\mathrm{Col}_A\psi$ and is spanned by stabilizer states, so it has a basis of $p$ stabilizer states and $\chi(\mathrm{Col}_A\psi)\le p$; likewise $\chi(\mathrm{Col}_B\psi)\le q$. $\square$

For product decompositions (all $\mathrm{SR}(s)=1$) this is a lower bound on $|T|$. For $\psi=\alpha\otimes\beta$ it says: every decomposition of $\alpha\otimes\beta$ into states that are products across $A|B$ has at least $\chi(\alpha)+\chi(\beta)-1$ terms.

### 1.2 Corollary 2 (PROVED): superadditivity up to one for product decompositions; the cross-CZ form

For $K\in\mathbb F_2^{A\times B}$ let $D_K=\operatorname{diag}\big((-1)^{x_A^TKx_B}\big)=\prod_{K_{ij}=1}CZ_{ij}$, a Clifford; $\mathrm{SR}(0)=0$.

**Corollary 2.** Let $a,b\ge2$ and let $T$ be any decomposition of $\delta_{a+b}$.
- (a) $\sum_{s\in T}\mathrm{SR}_{A|B}(s)\ge\chi_a+\chi_b-1$. In particular, if every term is a product across $A|B$, then $|T|\ge\chi_a+\chi_b-1$: the inequality of S32873 holds, for all $a,b\ge2$, in the product class.
- (b) For every $K$: $\sum_{s\in T}\mathrm{SR}(D_K\Pi^A_+s)\ge\chi_a+\chi_b-2$. The same bound holds for every decomposition of $\delta_a\oplus\delta_b$ (with $D_K$ alone), and it is attained at $(3,3)$.
- (c) Hence if $|T|\le\chi_a+\chi_b-C$, then across every split of type $(a,b)$: $\sum_s(\mathrm{SR}(s)-1)\ge C-1$, and $\sum_s(\mathrm{SR}(D_K\Pi^A_+s)-1)\ge C-2$ for every $K$.

Proof. (a) $M_{\delta_{a+b}}=\delta_ae_0^T+W_aW_b^T+e_0\delta_b^T$. The vectors $\delta_a,W_a,e_0$ have disjoint nonempty supports ($a\ge2$), likewise on $B$, so $\mathrm{SR}=3$ and $\mathrm{Col}_A=\operatorname{span}\{\delta_a,W_a,e_0\}$. Claim: $\chi(\mathrm{Col}_A)\ge\chi_a+1$. Let $S$ attain $\chi(\mathrm{Col}_A)$ and suppose $|S|\le\chi_a$. As $\delta_a\in\operatorname{span}S$, $|S|=\chi_a$, $S$ is independent and every coefficient of $\delta_a$ in $S$ is nonzero (else fewer states suffice): $S$ is an optimal decomposition of $\delta_a$. By [[S0316]] (for $a\ge3$; for $a=2$, $\delta_2=|11\rangle$ and $S=\{|11\rangle\}$) every element of $S$ is supported on even weight, so $W_a\notin\operatorname{span}S$, a contradiction. The same holds on $B$; Theorem 1 gives $(\chi_a+1)+(\chi_b+1)-3$.
(b) $D_K\Pi^A_+\delta_{a+b}=D_K(\delta_a\oplus\delta_b)=\delta_a\oplus\delta_b$, because $x_A^TKx_B=0$ whenever $x_A=0$ or $x_B=0$. $D_K\Pi^A_+$ sends stabilizer states to stabilizer states or $0$ (P1), so $\{D_K\Pi^A_+s\}$ is a decomposition of $\delta_a\oplus\delta_b$, whose matrix $\delta_ae_0^T+e_0\delta_b^T$ has rank $2$ and $\mathrm{Col}_A\ni\delta_a$. Theorem 1. Equality at $(3,3)$: the decomposition of [[S32875]], $\frac12(\mathbf 1_{E}\otimes\mathbf 1_{E}-(-1)^Q\mathbf 1_{E}\otimes(-1)^Q\mathbf 1_{E})$ with $E=E_3$ the even-weight plane, has two product terms and $2=2+2-2$; adding an optimal decomposition of $W_3\otimes W_3$ (terms on odd$\times$odd weight by [[S0316]], killed by $\Pi^A_+$) gives a decomposition of $\delta_6$ attaining (b) with $K=0$.
(c) Subtract $|T|$ from (a) and (b). $\square$

Remarks.
1. (PROVED) So merging of the S32875 kind is bounded for every block size: product terms save at most one term against $\chi_a+\chi_b$ for $\delta_{a+b}$, at most two for $\delta_a\oplus\delta_b$, and the second bound is sharp. Any failure of superadditivity by more than a constant is carried by entangled terms, with the entanglement measured by Schmidt rank across every split.
2. (PROVED) What (b) measures for full-support terms. Let $s=\mathbf 1_{E_{a+b}}i^{q}$ with $q=\ell\cdot x+2\sum_{j<k}b_{jk}x_jx_k$ an ambient $\mathbb Z_4$-quadratic ($\ell\in\mathbb Z_4^n$, $b_{jk}\in\mathbb F_2$; every quadratic function on the subspace $E_{a+b}$ is such a restriction), and let $B_s\in\mathbb F_2^{A\times B}$ be its cross block $(b_{jk})_{j\in A,k\in B}$. Then $D_K\Pi^A_+s=\mathbf 1_{E_a\times E_b}\,i^{q_A(x_A)+q_B(x_B)}(-1)^{x_A^T(B_s+K)x_B}$, whose Schmidt rank is $2^{\rho}$, $\rho$ the rank of the bilinear form $B_s+K$ on $E_a\times E_b$ (the character matrix of a bilinear form between two groups has rank $2^{\rm rank}$). Forms $\mathbf 1\otimes y$, $x\otimes\mathbf 1$ vanish on $E_a\times E_b$. So all terms whose cross blocks agree modulo these forms are disentangled by one $K$; for instance every $S_n$-symmetric term ($B_s\in\{0,J\}$, $J$ all ones), such as $\mathbf 1_{E_n}$ and $(-1)^{e_2}\mathbf 1_{E_n}$ in $\delta_n=\frac12\mathbf 1_{E_n}(1-(-1)^{e_2})$, $n=4,5$. A violation of $\mathrm{SA}(C)$ needs $(+,+)$-sectors with entangled supports or with cross forms that no single $K$ brings to low rank.

### 1.3 Lemma U (PROVED, routine; used only as a cap)

$\chi_n\le(n+1)^2/8$ for every $n\ge2$, and $\chi_n\le n^2/8$ for even $n\ge4$.

Proof. The three-part edge split of [[S0320]] with $|A|=4$, $\delta_{m+4}=\delta_4\otimes e_0+W_4\otimes W_m+e_0\otimes\delta_m$, and $\gamma(4,m)\le\chi(W_4)\chi(W_m)=2\lceil m/2\rceil$ ([[S0030]], tensor the two decompositions) give $\chi_{m+4}\le\chi_m+2+2\lceil m/2\rceil$. For even $m$ with $\chi_m\le m^2/8$ this is $\le(m+4)^2/8$; for odd $m$ with $\chi_m\le(m+1)^2/8$ it is $\le(m+1)^2/8+m+3=(m+5)^2/8$. Bases from [[S0371]]: $\chi_2=1$, $\chi_3=\chi_4=\chi_5=2$, $\chi_6=3$. $\square$

Not new as a growth rate ([[S0338]] records $c^*_2\le\frac3{16}$); it is only the explicit cap needed below.

### 1.4 Theorem 3 (PROVED): the row step of length three

**Theorem 3.** Let $n\ge3$ and let $T$ be a decomposition of $\delta_n$. If some $s\in T$ has a direction $u\in V_s$ with $|u|\ge3$, then $|T|\ge\chi_{n-3}+1$; otherwise $|T|\ge\lceil n(n-1)/8\rceil$. Consequently $\chi(D^n_2)\ge\chi(D^{n-3}_2)+1$ for every $n\ge3$.

Proof. *Step 1: every direction is an $X$-part of the Lagrangian.* Let $s=\mathbf 1_{p+V}i^q$ and $u\in V$. In affine coordinates $y$ on $p+V$, with $u\leftrightarrow w$, the linear part of $q$ changes by $\ell\cdot w-2\sum_k\ell_ky_kw_k$ and the quadratic part by $2\sum_{j<k}b_{jk}(y_jw_k+w_jy_k+w_jw_k)$; since $2z\bmod4$ depends only on $z\bmod2$, $q(y+w)-q(y)=c_w+2\lambda_w(y)$ with $\lambda_w$ an $\mathbb F_2$-affine form. Extending $\lambda_w$ to $\mathbb F_2^n$, $s(x+u)=\theta(-1)^{b\cdot x}s(x)$ for all $x$ (both sides vanish off $p+V$), for some $\theta\in\mathbb C$, $b\in\mathbb F_2^n$. By (eq:weyl) of `main.tex`, $\sigma_{(u,b)}s=i^{u\cdot b}(-1)^{b\cdot u}\theta\,s$; $\sigma_{(u,b)}$ is a Hermitian unitary, so $(u,b)\in L_s$.

*Step 2 (one term has a direction of weight $\ge3$).* Let $\sigma=\sigma_{(u,b)}$ as in Step 1 and $\epsilon$ the sign with $\Pi_{\epsilon\sigma}s=0$ (P1). Pick distinct $p_1,p_2,p_3\in\operatorname{supp}u$ and let $R$ be the restriction to $x_{p_1}=x_{p_2}=x_{p_3}=0$ (P2). For $x$ in that slice, $(\sigma\delta_n)(x)=i^{u\cdot b}(-1)^{b\cdot(x+u)}\delta_n(x+u)=0$, because $x+u$ has ones at $p_1,p_2,p_3$. Hence $R\Pi_{\epsilon\sigma}\delta_n=\frac12\delta_{n-3}$, and $\frac12\delta_{n-3}=\sum_{t\in T\setminus\{s\}}c_t\,R\Pi_{\epsilon\sigma}t$ with every $R\Pi_{\epsilon\sigma}t$ a stabilizer state or $0$. So $\chi_{n-3}\le|T|-1$.

*Step 3 (no such term).* Then every vector of every $V_s$ has weight $\le2$, so $\dim V_s\le2$: three vectors of a basis in reduced echelon form, with pivots $p_1,p_2,p_3$, sum to a vector with ones at all three pivots. So $|A_s|\le4$ for every $s$. Every edge $x\in\Lambda_2$ has $\delta_n(x)=1$, hence lies in some $A_s$: $|T|\ge\binom n2/4$.

*Step 4.* For optimal $T$ and $n\ge5$, Step 3 gives $|T|\ge\lceil n(n-1)/8\rceil>(n-2)^2/8\ge\chi_{n-3}$ (Lemma U; $(n-2)^2<n(n-1)$ as $3n>4$), so $\chi_n\ge\chi_{n-3}+1$ in both cases. For $n=3,4$, $\chi_{n-3}=0<\chi_n$. $\square$

Remarks. (i) Step 2 is the case $|a|\ge3$ of the computation in S32862(c), read with the floor $\chi(D^{n-3}_2)$ instead of a $W$-floor. (ii) With two restrictions only, the image is $\frac12(\delta_{n-2}\pm\theta\,|u''\rangle)$, $u''=u+e_{p_1}+e_{p_2}$ (S32862); a clean step of length two would need $\chi(\delta_m+c|y\rangle)\ge\chi_m$ for one junk point $y$, which fails at $m=3$, $y=0$ ($\delta_3+e_0=\mathbf 1_{E_3}$, rank $1<2$). (iii) The step is a drop-one step (one term per three qubits), so it never moves the slope; its use is relative: strict growth of $\chi_n$ over every gap of three.

### 1.5 Corollary 4 (PROVED): superadditivity up to one when one block has at most six qubits

- (a) $\chi_{a+b}\ge\chi_a+\lfloor b/3\rfloor$ for all $a,b\ge0$: apply Theorem 3 at $n=a+b,a+b-3,\dots$ ($\lfloor b/3\rfloor$ times, each $n\ge3$), then monotonicity [[S0314]].
- (b) $\chi_{a+b}\ge\chi_a+\chi_b-1$ for all $a\ge1$ and $1\le b\le6$: by (a), since $\lfloor b/3\rfloor\ge\chi_b-1$ for $b\le6$ (the values $\chi_1,\dots,\chi_6=0,1,2,2,2,3$ of [[S0371]] against $\lfloor b/3\rfloor=0,0,1,1,1,2$). With $b=3$ it is tight at $a=3$ ($\chi_6=3$).
- (c) In particular $\chi(D^{10}_2)\ge\chi(D^7_2)+1$, which closes the cell $(3,7)$ left open in the small-cell check of S32873 (route `03` Section 1.7, referee `07` F6.1). So the inequality of S32873 holds at every cell with $\min(a,b)\le6$, hence at every cell with $a+b\le13$; the open range of S32873 ($a,b\ge7$) is exactly what is left. The first open cell is $(7,7)$: it asks $\chi_{14}\ge2\chi_7-1$, which is $\ge9$ if $\chi_7\ge5$ ([[S0328]]), while $\chi_{14}\ge8$ is known (S32860; Theorem 3 gives only $\chi_{14}\ge\chi_8+2\ge7$).
- (d) Only a finite gain transports: if $\chi_m\ge\frac m2+t$ then $\chi_{m+3k}\ge\frac{m+3k}2+t-\frac k2$. Superadditivity needs $\chi_b$ per block, i.e. one killed term per two qubits at least; Theorem 3 gives one per three.

### 1.6 Lemma 5 (PROVED): code steps

The step of Theorem 3 kills one term with three restricted qubits. Commuting Paulis kill several terms at once, provided their $X$-parts form a distance-3 code on the restricted qubits.

Definition. An $(m,k)$-configuration in a decomposition $T$ of $\delta_n$ is a set $P\subseteq[n]$ with $|P|=m$, distinct $s_1,\dots,s_k\in T$ and $q_i=(u_i,b_i)\in L_{s_i}$ with $\omega(q_i,q_j)=0$ for all $i,j$, such that every nonzero $u\in\operatorname{span}\{u_1,\dots,u_k\}$ has at least three ones in $P$.

**Lemma 5.** If $T$ contains an $(m,k)$-configuration, then $|T|\ge\chi(D^{n-m}_2)+k$.

Proof. Let $\sigma_i=\sigma_{q_i}$, $\epsilon_i$ the sign with $\Pi_{\epsilon_i\sigma_i}s_i=0$ (P1), $R_P$ the restriction to $x_P=0$, and $\Phi=R_P\prod_i\Pi_{\epsilon_i\sigma_i}$ (the factors commute). $\Phi$ sends stabilizer states to stabilizer states or $0$ and kills $s_1,\dots,s_k$. Expanding, $\prod_i\Pi_{\epsilon_i\sigma_i}=2^{-k}\sum_{S\subseteq[k]}(\prod_{i\in S}\epsilon_i)\sigma_S$, $\sigma_S=\prod_{i\in S}\sigma_i$, a phase times a Pauli with $X$-part $u_S=\sum_{i\in S}u_i$. For $S\ne\emptyset$ and $x_P=0$, $(\sigma_S\delta_n)(x)$ is a multiple of $\delta_n(x+u_S)=0$, since $x+u_S$ has at least three ones in $P$. So $\Phi\delta_n=2^{-k}\delta_{n-m}$, which lies in the span of the at most $|T|-k$ nonzero vectors $\Phi t$, $t\notin\{s_i\}$. $\square$

Theorem 3 is the case $(m,k)=(3,1)$ (repetition code). The rate $k/m$ is bounded by the rate of a binary code of length $m$ and distance $3$; $(6,3)$ has rate $\frac12$ and the Hamming code gives $(7,4)$, rate $\frac47$.

Unlike the "drop $\ge2$" mechanism of route `03` Section 2 item 4 (one Pauli in two Lagrangians), the $k$ terms are killed by $k$ different Paulis; only pairwise commutation and the code condition on $P$ are needed, and the image is exactly a smaller Dicke vector, with no junk.

### 1.7 Theorem 6 (PROVED reduction): configurations of rate above one half give R2

$\mathrm{Conf}(m,k)$: there is $n_0$ such that for every $n\ge n_0$ some optimal decomposition of $\delta_n$ contains an $(m,k)$-configuration.

**Theorem 6.** $\mathrm{Conf}(m,k)$ implies $\liminf_n\chi(D^n_2)/n\ge k/m$. In particular (OPEN $\mathrm{Conf}(7,4)$ $\Rightarrow$ OPEN S32867) $\mathrm{Conf}(7,4)$ gives slope $\ge\frac47$; and $\mathrm{Conf}(6,3)$ gives $\chi_n-\frac n2\ge\chi_{n-6}-\frac{n-6}2$ for $n\ge n_0$ (the excess is nondecreasing along each residue class mod $6$).

Proof. Lemma 5 applied to the optimal decomposition supplied by $\mathrm{Conf}(m,k)$ gives $\chi_n\ge\chi_{n-m}+k$ for $n\ge n_0$. Iterating down to $[n_0-m,n_0)$, $\chi_n\ge k\lfloor(n-n_0)/m\rfloor$; divide by $n$. $\square$

The superadditivity version: Lemma 5 with $P=B$ applied to $\delta_{a+b}$ gives $\chi_{a+b}\ge\chi_a+k$. So $\mathrm{SA}(C)$ at $(a,b)$ follows from a configuration with $P=B$ and $k\ge\chi_b-C$ in one optimal decomposition of $\delta_{a+b}$ (PROVED). By the Hamming bound $k\le b-\lceil\log_2(b+1)\rceil$, so this certificate can exist only while $\chi_b\le b-\log_2(b+1)+C$.

### 1.8 Proposition 7 (PROVED): the configuration hypothesis is substantive (calibration at $W_3\otimes W_b$)

For $\psi_{a,b}=W_a\otimes W_b$ ($L|R$ as in [[S0363]]) call an $R$-side $(m,k)$-configuration the same data with $P\subseteq R$ and "at least two ones in $P$" in place of three. (i) Then $|T|\ge\gamma(a,b-m)+k$, by the proof of Lemma 5: for $x_P=0$ the string $x+u_S$ has $R$-weight $\ge2$, so $\psi_{a,b}(x+u_S)=0$. The case $(2,1)$ is the row step $\gamma(a,b)\ge\gamma(a,b-2)+1$ ([[S0364]], [[S0363]]). (ii) For every $m\ge7$ there are infinitely many $b$ such that no optimal decomposition of $\psi_{3,b}$ contains an $R$-side $(m,m-1)$-configuration (the even-weight code on $P$). Otherwise (i) gives $\gamma(3,b)\ge\gamma(3,b-m)+m-1$ for all large $b$, so $\lambda(3)\ge\frac{m-1}m>\frac56$, against $\lambda(3)\le\frac56$ ([[S0350]]). $\square$

So multi-kill configurations of high rate do fail at the neighbouring target $\psi_{3,b}$, through its cheap block decompositions. For $\delta_n$ no linear upper bound on $\chi_n$ is known, and none of the known values contradicts $\chi_n\ge\chi_{n-7}+4$ ($n\le10$: $4,4,5,6$ against $\chi_7\ge5$, $\chi_8\ge5$, $\chi_9\ge5$, $\chi_{10}\ge6$). A family with $\chi_n\le cn$, $c<\frac47$, would refute $\mathrm{Conf}(7,4)$.

## 2 Obstruction

What is proved toward superadditivity. (1) In the product class, and more generally whenever some split of type $(a,b)$ (or some cross-CZ frame of the $(+,+)$-sectors) carries total Schmidt excess at most $C-1$ (resp. $C-2$), $\chi_{a+b}\ge\chi_a+\chi_b-C$ (Corollary 2). (2) Unconditionally, $\chi_{a+b}\ge\chi_a+\chi_b-1$ when $\min(a,b)\le6$ (Corollary 4), so S32873 is open exactly on its stated range $a,b\ge7$, first at $(7,7)$. Neither gives $\mathrm{SA}(C)$ for all large $a,b$, hence neither gives line 03's dichotomy.

Why each method stops.
1. (PROVED) Theorem 1 charges a term its full Schmidt rank, and as an inequality for arbitrary targets this cannot be improved: at $\psi=s$, a single stabilizer state of Schmidt rank $2^e$, it reads $2^e\ge2^e+2^e-2^e$. Any improvement must use that the target is $\delta_{a+b}$.
2. (SKETCH) By S32863, a decomposition with $\frac n2+O(1)$ terms consists, up to $o(n)$ terms, of terms of span dimension $\ge\log_2n-\omega(1)$. For full-support terms the $(+,+)$ Schmidt rank in frame $K$ is $2^{\operatorname{rank}(B_s+K)}$ (Corollary 2, Remark 2). If the cross blocks $B_s$ fall into many classes modulo $\{x\otimes\mathbf 1,\mathbf 1\otimes y\}$, no single $K$ makes $\sum_s(\mathrm{SR}-1)$ bounded, and nothing in the target forces the cross blocks to agree.
3. (PROVED) Kill certificates of the shape of Lemma 5 with $P=B$ kill at most $b-\lceil\log_2(b+1)\rceil$ terms (the $u_i|_B$ are independent and span a distance-3 code; Hamming bound). Theorem 3 realises one kill per three qubits; superadditivity needs $\chi_b-C$ kills from $b$ qubits, i.e. rate at least $\frac12$, from commuting Paulis of *different* terms.
4. (PROVED, Proposition 7) The analogous rate condition fails infinitely often at $\psi_{3,b}$, so a proof of a configuration statement for $\delta_n$ must use something $\psi_{3,b}$ lacks (the full permutation symmetry, or the absence of cheap block decompositions).
5. (SKETCH) Schmidt rank two is already open. For terms $u\otimes v+Pu\otimes Qv$ whose second Schmidt piece vanishes on both faces ($(Pu)(0)=(Qv)(0)=0$), the face restrictions are single stabilizer states, and the second pieces are free to cancel the off-face parts of the first; Theorem 1 then gives only $|T|\ge\frac12(\chi_a+\chi_b)-1$. I found neither a construction that merges more than two terms this way nor an argument that excludes it.

Smallest precise open statements found.
- (OPEN, S33096) $\mathrm{Conf}(7,4)$: for all large $n$ some optimal decomposition of $\delta_{n,2}$ has four terms with pairwise commuting Lagrangian elements whose $X$-parts, restricted to some $7$ qubits, span a Hamming code (every nonzero combination has $\ge3$ ones there). It implies slope $\ge\frac47$ (Theorem 6, S33097), hence R2 and S32866. Any $\mathrm{Conf}(m,k)$ with $2k>m$ suffices.
- (OPEN, not carded) For superadditivity itself: for all $a,b\ge a_0$ some optimal decomposition of $\delta_{a+b}$ has a configuration with $P=B$ and $k\ge\chi_b-C$. It implies $\mathrm{SA}(C)$ (Section 1.7), but it can hold only if $\chi_b\le b-\log_2(b+1)+C$, so it presupposes a strong upper bound; I do not card it.
- (OPEN) The first entangled class: $|T|\ge\chi_a+\chi_b-C$ for decompositions of $\delta_a\oplus\delta_b$ all of whose terms have Schmidt rank $\le2$ across $A|B$.

No NORM-BASED and no 2-adic argument is used.

## Hand-back

Superadditivity for all large blocks (S32873, any $C$) and S32866 stay open. Results (all proofs in this file; cards in `cards-12/`, ids S33090–S33098; S33099–S33119 unused):
- PROVED (S33090) Sylvester bound: for any decomposition $T$ of any $\psi$ on $A\sqcup B$, $\sum_{s\in T}\mathrm{SR}_{A|B}(s)\ge\chi(\mathrm{Col}_A\psi)+\chi(\mathrm{Col}_B\psi)-\mathrm{SR}(\psi)$. Elementary (Sylvester's rank inequality), not in the ledger.
- PROVED (S33091) for $\delta_{a+b}$, $a,b\ge2$: $\sum_s\mathrm{SR}(s)\ge\chi_a+\chi_b-1$, so S32873's inequality holds for every $a,b$ in the class of product decompositions; and $\sum_s\mathrm{SR}(D_K\Pi^A_+s)\ge\chi_a+\chi_b-2$ for every cross-CZ pattern $K$, sharp at $(3,3)$ by S32875. Merging is bounded for product terms at every size; any failure of $\mathrm{SA}(C)$ needs total Schmidt excess $\ge C-2$ in every split and every frame.
- PROVED (S33093, new, unconditional) row step of length three: $\chi(D^n_2)\ge\chi(D^{n-3}_2)+1$ for all $n\ge3$. A Pauli in the Lagrangian of a term with $X$-part of weight $\ge3$, then three restrictions inside its support, leaves exactly $\frac12\delta_{n-3}$; if no term has such a direction, every term has $\le4$ points and $|T|\ge\binom n2/4$, above the cap $\chi_{n-3}\le(n-2)^2/8$ (S33092, routine from S0320).
- PROVED (S33094) consequences: $\chi_{a+b}\ge\chi_a+\lfloor b/3\rfloor$; $\chi_{a+b}\ge\chi_a+\chi_b-1$ whenever $\min(a,b)\le6$; $\chi(D^{10}_2)\ge\chi(D^7_2)+1$, which closes the open cell $(3,7)$ of S32873's small-cell check (referee 07 F6.1). S32873 is now open exactly on $a,b\ge7$, first at $(7,7)$.
- PROVED (S33095) code-step lemma: $k$ terms with pairwise commuting Lagrangian elements whose $X$-parts restricted to $m$ qubits span a distance-3 code give $|T|\ge\chi(D^{n-m}_2)+k$ (no junk). Theorem 3 is $(m,k)=(3,1)$.
- PROVED reduction (S33097): OPEN S33096 ($\mathrm{Conf}(7,4)$: for large $n$ some optimal decomposition of $\delta_{n,2}$ has a Hamming $(7,4)$-configuration) implies $\liminf\chi(D^n_2)/n\ge\frac47$, i.e. S32867 (R2) and S32866. Any rate $k/m>\frac12$ works.
- PROVED calibration (S33098): the $W_3\otimes W_b$ analogue (distance-2 codes) fails infinitely often at rate $>\frac56$, by $\lambda(3)\le\frac56$ (S0350); so configuration hypotheses are substantive. No linear upper bound on $\chi(D^n_2)$ is known, so $\mathrm{Conf}(7,4)$ is not refuted.
- Obstruction (Section 2): Theorem 1 is sharp for general targets; spread terms with diverse cross forms escape every frame; kill certificates need rate $\ge\frac12$ from commuting Paulis of different terms; Schmidt rank two is already open. Smallest open statements: S33096, and $\mathrm{SA}(C)$ for Schmidt-rank-$\le2$ decompositions of $\delta_a\oplus\delta_b$.
- No NORM-BASED, no 2-adic arguments. Not refereed.
