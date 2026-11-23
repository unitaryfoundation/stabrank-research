# Round 54 line 04: $\gamma(m,m)$ through the operator picture (NORM-BASED)

Status: complete. No superlinear bound and no R2 gain for $\gamma(m,m)$. Task (1) is answered exactly (Theorem 1: loss $2^c$, tight). The warning (2) is confirmed and quantified (Lemma 3), graded and pigeonhole versions included. Task (3) gives a spectral barrier (Proposition 6), a dichotomy with the rows (Theorem 4), and a finishing statement TS between [[S0338]] and superlinearity (Propositions 7, 8). Every result below is NORM-BASED (Clifford extent / stable rank), except Lemma 5 and Proposition 6 (linear algebra). No 2-adic depth.

## 0 Inputs read

- `00-brief.md` (round 54).
- [[S2303]] and its proof file `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md`, Sections 1-4 (Lemmas 1.1-1.3, the deficit lemmas 4.2-4.6, Theorem 3.1, Theorem 4.1) and Section 7. Rows S2280-S2330 of `ledger/INDEX.md` (S2300-S2306, S2320-S2324), and the titles of S2545, S2782, S4103: all Sinha-Lovitz applications there are to full-support / flat sparsity of Dicke layers or to $\mathrm{MOD}_3$; none applies the uncertainty principle to $W_a\otimes W_b$ or to Schmidt-graded terms. Not redone.
- [[S0339]], [[S1125]]; INDEX rows of [[S0317]], [[S0318]], [[S0320]], [[S0337]], [[S0338]], [[S0350]]; [[S32800]] to [[S32807]], [[S32830]] to [[S32835]], [[S32860]] to [[S32875]], [[S32920]], [[S32940]] (read in full; it already states the $a=3$ pure case as "sums of $N$ Clifford encoders equal to $2|W_b\rangle\langle W_3|$"), [[S32807]] (deprecated form), `ledger/TEMPLATE.md`.

## 1 Claims

### 1.0 Conventions (definitions, no claim)

$A,B$ are qubit registers. For a vector $v$ on $A\cup B$ put $\mathrm{Op}(v)=\sum_{x,y}v(x,y)\,|y\rangle\langle x|:\mathbb C^{2^{|A|}}\to\mathbb C^{2^{|B|}}$. Its singular values are the Schmidt coefficients of $v$ across $A|B$; $\mathrm{Op}(\alpha\otimes\beta)=|\beta\rangle\langle\bar\alpha|$, so $\mathrm{Op}(W_m\otimes W_m)=|W_m\rangle\langle W_m|$ has rank one. For a stabilizer state $s$, $r_s$ is its Schmidt exponent across the cut ($\operatorname{rank}\mathrm{Op}(s)=2^{r_s}$), and for $|A|=|B|=n$ its deficit is $a(s)=n-r_s$, as in S2302's proof file, Section 3.

$\mathrm{sr}(X)=\|X\|_F^2/\|X\|_{\mathrm{op}}^2$. $\Lambda_C(X)$ is the least $\sum|a_j|$ over $X=\sum_j a_jC_j$ with $C_j\in\mathrm{Cliff}_n$. With $\mathcal B(k)=2^{12\sqrt{k\log_2(2k)}}$,
$$\mathcal B_*(k)=\min\Bigl\{\tfrac{4^k-1}3,\ \min_{2\le r\le k}(2k)^{4r}\tfrac{4^{\lfloor k/r\rfloor+1}-1}3\Bigr\}\le\mathcal B(k)$$
(S2303's file, Theorem 4.1(2)). $\mathcal B_*$ is nondecreasing: each candidate increases in $k$, and the new candidate $r=k+1$ at $k+1$ exceeds $(4^k-1)/3$.

A **scaled partial Clifford of corank $c$** on $n$ qubits is $X=\lambda C_1\Pi_cC_2$ with $\lambda\ne0$, $C_1,C_2\in\mathrm{Cliff}_n$, $\Pi_c=\mathbb 1^{\otimes(n-c)}\otimes|0\rangle\langle0|^{\otimes c}$. It has rank $2^{n-c}$ and all nonzero singular values equal $|\lambda|$.

**Lemma 0 (PROVED).** For $|A|=|B|=n$, $v$ is a nonzero multiple of a stabilizer state of Schmidt exponent $n-c$ iff $\mathrm{Op}(v)$ is a scaled partial Clifford of corank $c$.

*Proof.* Bipartite normal form (used in S2302's file, Lemma 4.2): $s=(U_A\otimes U_B)\bigl(|\Phi_2\rangle^{\otimes r}\otimes|0\rangle_A^{\otimes(n-r)}\otimes|0\rangle_B^{\otimes(n-r)}\bigr)$ with local Cliffords, $|\Phi_2\rangle$ the Bell pairs across the cut. Then $\mathrm{Op}(s)=2^{-r/2}U_B\Pi_{n-r}U_A^{T}$, and $U_A^T=\overline{U_A^\dagger}$ is Clifford. Conversely $\mathrm{Op}^{-1}(\lambda C_1\Pi_cC_2)=\lambda 2^{(n-c)/2}(C_2^{T}\otimes C_1)(|\Phi_2\rangle^{\otimes(n-c)}|0\rangle|0\rangle)$ is a multiple of a stabilizer state. $\square$

**Padding.** For an unbalanced cut $|S|=p<q=|S^c|$, append $q-p$ ancillas in $|0\rangle$ to $S$. Stabilizer states stay stabilizer states with the same $r_s$; $\mathrm{Op}$ of the target keeps its singular values. So everything below holds across every bipartition, with $n:=\max(|S|,|S^c|)$ and corank $n-r_s$.

### 1.1 Task (1): the corank extension of S2303(1)

**Theorem 1 (PROVED, NORM-BASED; card S35900).** Let $n,k\ge1$, $0\le c\le n$, and let $X=\sum_{\nu=1}^{t}X_\nu\ne0$ with $t\le k$ and every $X_\nu$ a scaled partial Clifford of corank at most $c$. Then
$$\Lambda_C(X)^2\le2^{c}\,\mathcal B_*(k)\,2^{-n}\|X\|_F^2,\qquad \mathrm{sr}(X)\ge\frac{2^{\,n-c}}{\mathcal B_*(k)}\ge2^{\,n-c-12\sqrt{k\log_2(2k)}}.$$
The loss $2^c$ is exact: at $k=1$, $X=\Pi_c$ has $\mathrm{sr}=2^{n-c}$ and $\mathcal B_*(1)=1$.

*Proof.* Write $|X\rangle\rangle=(X\otimes\mathbb 1)|\Phi_{2^n}\rangle$ as in S2302's file, Section 3, so $\||X\rangle\rangle\|^2=2^{-n}\|X\|_F^2$ and $\Lambda_C(X)=\Lambda_{\mathcal M}(|X\rangle\rangle)$, $\mathcal M$ the stabilizer states of deficit $0$. By Lemma 0 (applied to the transpose convention of $|\cdot\rangle\rangle$, which differs from $\mathrm{Op}$ by a swap of the two registers), $|X_\nu\rangle\rangle=\mu_\nu s_\nu$ with $s_\nu$ a unit stabilizer state of deficit $\le c$. So $|X\rangle\rangle$ is a combination of $t\le k$ stabilizer states of deficit $\le c$.

Fix $K=k$, $2\le r\le k$, $D=(2k)^{4r}$, $b_t=D\frac{4^{\lfloor t/r\rfloor+1}-1}3$. Claim $P(t)$, for $0\le t\le k$: *for every $a\ge0$, every combination $v$ of at most $t$ unit stabilizer states of deficit $\le a$ has $\Lambda_{\mathcal M}(v)^2\le2^ab_t\|v\|^2$.* This is the induction that proves S2302 ("inducting on $t$ simultaneously over all deficits", file Section 3, proof of Theorem 3.1); S2302's card records only $a=0$. For completeness:

- Run the clustering of Lemma 1.3 (card [[S2300]]) on the $t$ states. In the no-large-cluster branch every cluster code $\mathcal C_j$ contains one of the original states, of deficit $\le a$; Lemma 4.4 (Pauli translates of that state preserve Schmidt rank) gives an orthonormal stabilizer basis of $\mathcal C_j$ of deficit $\le a$, and Lemma 4.2 ($\Lambda_{\mathcal M}\le2^{a/2}$ per basis state) with Cauchy-Schwarz gives $\Lambda_{\mathcal M}(v_j)^2\le2^ad_j\|v_j\|^2$. The near-orthogonality step of Lemma 1.3 then gives $\Lambda_{\mathcal M}(v)^2\le2^a(2k)^{2r-3}\|v\|^2\le2^aD\|v\|^2$. This covers $t<r$.
- Otherwise a code $\mathcal C$ (projector $P$, group $H$, $\dim\le D$) contains $\ge r$ of the states. For $g\in H$, $Q_g=(\mathbb 1-g)/2$ kills those, and maps each other state to $0$ or to a multiple of a stabilizer state of deficit $\le a+1$ (Lemma 4.3). By $P(t-r)$ at deficit $a+1$, $\Lambda_{\mathcal M}(Q_gv)^2\le2^{a+1}b_{t-r}\|Q_gv\|^2$. With $v=Pv+2\mathbb E_gQ_gv$, $\mathbb E_g\|Q_gv\|^2=\frac12\|(\mathbb 1-P)v\|^2$, Jensen and Lemma 4.4 for $Pv$:
$$\Lambda_{\mathcal M}(v)\le2^{a/2}\bigl(\sqrt D\|Pv\|+2\sqrt{b_{t-r}}\|(\mathbb 1-P)v\|\bigr)\le2^{a/2}\sqrt{D+4b_{t-r}}\,\|v\|=2^{a/2}\sqrt{b_t}\,\|v\|.$$

Deficits never exceed $n$, so the claim at $a>n$ follows from the claim at $a=n$; the induction is well founded. The one-at-a-time version ($D=1$, $r=1$, recurrence $b_t=1+4b_{t-1}$) gives $\frac{4^t-1}3$. Taking $t\le k$, $a=c$ and the best $r$ gives $\Lambda_C(X)^2\le2^c\mathcal B_*(k)2^{-n}\|X\|_F^2$. Finally $\|X\|_{\mathrm{op}}\le\Lambda_C(X)$ because Cliffords have operator norm $1$. $\square$

Answer to task (1): the proof of S2303(1) extends verbatim, with loss exactly $2^{c}$; nothing else replaces it, and $2^{n-c}/\mathcal B_*(k)$ is tight at $k=1$ for every $c$.

**Corollary 2 (PROVED, NORM-BASED; card S35901). Schmidt-separated decompositions.** Let $v\ne0$ be a vector on a bipartition $S|S^c$ with $\sigma:=\mathrm{sr}(\mathrm{Op}(v))$, and let $v=\sum_{s\in T}c_ss$ with every $r_s\ge r$ across $S|S^c$. Then $\mathcal B_*(|T|)\ge2^r/\sigma$; hence $12\sqrt{N\log_2(2N)}\ge r-\log_2\sigma$ and $N>(r-\log_2\sigma)/2$, $N=|T|$. In particular:
1. $W_m\otimes W_m$ across $A|B$ ($\sigma=1$): $N\ge\dfrac{r^2}{288\log_2r+144}$ for $r\ge2$. All terms of Schmidt exponent $\ge\delta m$ force $N=\Omega(\delta^2m^2/\log m)$.
2. $D^n_2$ across any $S$ with $2\le|S|\le n-2$: $\mathrm{Op}$ has singular values $\sqrt{\binom p2},\sqrt{p(n-p)},\sqrt{\binom{n-p}2}$ ($p=|S|$), so $\sigma\le3$, and $\sigma=2-\frac2n<2$ when $p=n/2$. All terms of Schmidt exponent $\ge r$ across one such cut force $12\sqrt{N\log_2(2N)}\ge r-\log_23$.
3. (Growing-$a$ pure case of [[S32940]].) If $N$ Clifford encoders $J_\nu$ of the odd space $\mathcal O_a$ of $a$ qubits into $b\ge a-1$ qubits satisfy $\sum_\nu c_\nu J_\nu=\kappa|W_b\rangle\langle W_a|$ on $\mathcal O_a$ ($\kappa\ne0$), then $\mathcal B_*(N)\ge2^{a-1}$, i.e. $N=\Omega(a^2/\log a)$, independently of $b$.

*Proof.* Pad (Section 1.0) to $n:n$ with $n=\max(|S|,|S^c|)$; each term has corank $n-r_s\le n-r$, so Theorem 1 gives $\sigma\ge2^{r}/\mathcal B_*(N)$. The bound $\mathcal B_*(N)\le\frac{4^N-1}3<4^N$ gives $N>(r-\log_2\sigma)/2$. For (1): from $144N\log_2(2N)\ge r^2$, either $N\ge r^2$, or $\log_2(2N)<2\log_2r+1$ and $N\ge r^2/(288\log_2r+144)$. For (2): $\sum_{|x|=2}|x\rangle=|D^S\rangle|0\rangle+(\sum_{i\in S}|e_i\rangle)(\sum_{j\notin S}|e_j\rangle)+|0\rangle|D^{S^c}\rangle$ with orthogonal left and orthogonal right factors, so the singular values are the products of the norms; at $p=n/2$, $\sigma=\binom n2/(n/2)^2$. For (3): $s_\nu=\sum_{o}|o\rangle\otimes J_\nu|o\rangle$ ($o$ over the logical basis of $\mathcal O_a$) is a stabilizer state of Schmidt exponent $a-1$ across $L|R$ (S32940's Description), and the target has $\sigma=1$. $\square$

Item 3 is useless at $a=3$ ($\mathcal B_*(N)\ge4$ holds for $N\ge2$): across the $3|b$ cut the uncertainty principle sees only the $2$ logical qubits, consistent with S32940's remark that a proof must work on $R$.

### 1.2 Task (2): one threshold, all thresholds, pigeonhole

**Lemma 3 (PROVED, NORM-BASED; card S35902). Kraft-gap inequality.** Let $X=\mathrm{Op}(v)$ across a bipartition, $R_X=\operatorname{rank}X$, and $v=\sum_{s\in T}c_ss$, $N=|T|$. For $\rho\ge0$ put $T_{\ge\rho}=\{s:r_s\ge\rho\}$ and $H_\rho=\sum_{s\in T_{\ge\rho}}c_s\mathrm{Op}(s)$.
- (a) If $H_\rho\ne0$ (automatic when $T$ is optimal and $T_{\ge\rho}\ne\emptyset$, since a vanishing sub-sum could be deleted), then $$R_X+\sum_{s:\,r_s<\rho}2^{r_s}\ \ge\ \frac{2^\rho}{\mathcal B_*(|T_{\ge\rho}|)}.$$
- (b) (gap) If in addition no term has $r_s\in[\rho-g,\rho)$ and $2^{\rho-g}\ge R_X$, then $g\le\log_2\mathcal B_*(N)+\log_2(N+1)$.
- (c) (vacuity) For a fixed $\rho$, (a) holds as soon as one term has $r_s\ge\rho-\log_2\mathcal B_*(N)$. The system (a) over all $\rho$ and all cuts holds for every decomposition all of whose terms are product states across every cut (all $r_s=0$), in particular for one-term decompositions.
- (d) (invisibility for every uncertainty function) Let $\beta$ be nondecreasing with $\mathrm{sr}(Y)\ge2^n/\beta(k)$ for every nonzero sum $Y$ of $k$ Clifford unitaries on $n$ qubits, for all $n$. Then $\beta(k)\ge4^{\lfloor\log_2k\rfloor}>k^2/4$. So with any such $\beta$ in place of $\mathcal B_*$, (a) is met by a single term with $r_s\ge\rho-2\log_2N+2$: Schmidt ranks up to $N^2/4$ are invisible to every stable-rank inequality.

*Proof.* (a) The terms of $H_\rho$ have corank $\le n-\rho$ after padding, so Theorem 1 gives $\mathrm{sr}(H_\rho)\ge2^\rho/\mathcal B_*(|T_{\ge\rho}|)$. Also $H_\rho=X-\sum_{r_s<\rho}c_s\mathrm{Op}(s)$, so $\mathrm{sr}(H_\rho)\le\operatorname{rank}H_\rho\le R_X+\sum_{r_s<\rho}2^{r_s}$. (b) The left side of (a) is at most $R_X+N2^{\rho-g}\le(N+1)2^{\rho-g}$, and $\mathcal B_*(|T_{\ge\rho}|)\le\mathcal B_*(N)$. (c) One such term contributes $2^{r_s}\ge2^\rho/\mathcal B_*(N)$. If all $r_s=0$, $T_{\ge\rho}\ne\emptyset$ only for $\rho\le0$, where (a) reads $R_X+\dots\ge2^\rho$ with $R_X\ge1$. (d) On $n=2t$ qubits, $\mathrm{diag}(\mathbf 1[x=0])=\prod_{i=1}^t\frac12(\mathbb 1+D_i)$ with $D_i=\mathrm{diag}((-1)^{x_{2i-1}+x_{2i}+x_{2i-1}x_{2i}})=Z_{2i-1}Z_{2i}CZ_{2i-1,2i}$, check $x\in\{00,01,10,11\}$; expanding gives $2^t$ commuting diagonal Cliffords with sum of stable rank $1$. So $\beta(2^t)\ge4^t$, and monotonicity gives the rest. $\square$

**The warning, checked (task 2).** It is correct, and Lemma 3 is the exact content of a threshold split. A split at $\rho$ yields only (a): the low part must have rank mass at least $2^\rho/\mathcal B_*(N)-R_X$, which one low term of exponent $\rho-12\sqrt{N\log_2(2N)}$ supplies. Running all thresholds at once gives the gap form (b): the exponents present form a ladder with steps at most $\lambda(N):=\log_2\mathcal B_*(N)+\log_2(N+1)$, from $r_{\max}$ down to $\log_2R_X$. A ladder of $\lceil r_{\max}/\lambda(N)\rceil$ terms already satisfies every instance of (a), so the graded system bounds nothing beyond $N\ge r_{\max}/\lambda(N)$, which is at most $m^{2/3}$ in size.

**Pigeonhole over coranks (PROVED that it fails in the linear regime).** $N$ exponents in $[0,m]$ leave a free window of length only $m/(N+1)$, while (b) needs windows longer than $\lambda(N)\ge2\log_2N-2$ (any $\beta$, by (d)), and $\lambda(N)\approx12\sqrt{N\log_2N}$ for $\mathcal B_*$. A forced empty window exists only when $m/(N+1)>\lambda(N)$, i.e. $N=O((m^2/\log m)^{1/3})$ with $\mathcal B_*$ and $N=O(m/\log m)$ with the best conceivable $\beta$. In neither case does it reach $N\approx m$. Even when an empty window exists, (b) only says that an optimal decomposition has no term above it, which every decomposition with all $r_s\le\lambda(N)$ satisfies; so it gives no lower bound on $N$ by itself.

**Graded rank mass (all coranks with weights $2^{r_s}$).** The weight-$2^{r}$ grading has a norm-free counterpart:

**Lemma 5 (PROVED, linear algebra; card S35904). Graded Sylvester.** For every decomposition $v=\sum_{s\in T}c_ss$ across a bipartition, with $U_B=\sum_s\operatorname{range}\mathrm{Op}(s)$ and $U_A=\sum_s\operatorname{range}\mathrm{Op}(s)^\dagger$,
$$\sum_{s\in T}2^{r_s}\ \ge\ \dim U_A+\dim U_B-\operatorname{rank}\mathrm{Op}(v).$$
*Proof.* Factor $c_s\mathrm{Op}(s)=Q_sP_s^\dagger$ with $Q_s,P_s$ of full column rank $2^{r_s}$, and concatenate: $\mathrm{Op}(v)=QP^\dagger$ with inner dimension $K=\sum_s2^{r_s}$, $\operatorname{rank}Q=\dim U_B$, $\operatorname{rank}P=\dim U_A$. Sylvester: $\operatorname{rank}(QP^\dagger)\ge\operatorname{rank}Q+\operatorname{rank}P-K$. $\square$

For $W_m\otimes W_m$ it reads $\sum_s2^{r_s}\ge\dim U_A+\dim U_B-1$. It turns span dimensions into rank mass, but the only lower bound on $\dim U_A$ I can prove is $\dim U_A\ge\lceil m/2\rceil$ ($W_m\in U_A$, and $U_A$ is spanned by the Schmidt vectors of the terms, which can be taken to be stabilizer states by the normal form of Lemma 0). So it gives $\sum_s2^{r_s}\ge m-1$, the additive bound [[S0317]] again. A superlinear lower bound on the span of the $A$-sides of the terms would make it bite. For product decompositions ($r_s=0$) it is exactly $N\ge\dim U_A+\dim U_B-1$.

### 1.3 Combining with target-specific data: the dichotomy

Everything in 1.1-1.2 sees the target only through its cut ranks and stable ranks (Proposition 6 below shows that this alone cannot give more than $1$). The cheapest $W$-specific input is the row count. For a term $s$ and a cut $S|S^c$, let $d_s$ be the dimension of $\mathrm{supp}_{S^c}(s)$, the projection of the affine support of $s$ to the $S^c$ coordinates. The $S^c$-marginal of $s$ has rank $2^{r_s}$ and lives on $\mathrm{span}\{|y\rangle:y\in\mathrm{supp}_{S^c}(s)\}$, so $r_s\le d_s$.

**Theorem 4 (PROVED, NORM-BASED; card S35903). High-Schmidt or low-dimension.** Let $v=\sum_{s\in T}c_ss$, $N=|T|$, be any stabilizer decomposition, and $D\ge0$.
1. $v=W_m\otimes W_m$, cut $A|B$ ($S^c=B$). If every term with $d_s>D$ has $r_s>D+\log_2\mathcal B_*(N)+\log_2(N+1)$, then $N\ge m\lceil m/2\rceil/(D+1)$.
2. $v=D^n_2$, any cut with $2\le|S|\le n-2$. If every term with $d_s>D$ has $r_s>D+\log_2\mathcal B_*(N)+\log_2(N+3)$, then $N\ge|S^c|\lceil|S|/2\rceil/(D+1)$. The hypothesis is needed at one cut only.

*Proof.* (1) Let $H=\{s:d_s>D\}$, $L=T\setminus H$, $Y_H=\sum_{s\in H}c_s\mathrm{Op}(s)$. Terms of $L$ have $r_s\le d_s\le D$. If $Y_H\ne0$, Theorem 1 with $\rho_H=\min_{s\in H}r_s$ gives $\mathrm{sr}(Y_H)\ge2^{\rho_H}/\mathcal B_*(N)$, while $\operatorname{rank}Y_H\le1+|L|2^D\le(N+1)2^D$. So $\rho_H\le D+\log_2\mathcal B_*(N)+\log_2(N+1)$, against the hypothesis. Hence $Y_H=0$ and $L$ is a decomposition of $W_m\otimes W_m$ with all $d_s\le D$.

Rows: for $j\in B$, $\langle e_j|_B(W_m\otimes W_m)=m^{-1/2}W_m$, and $\langle e_j|_Bs$ is $0$ or a nonzero multiple of a stabilizer state on $A$, nonzero iff $e_j\in\mathrm{supp}_B(s)$. By [[S0030]], at least $\lceil m/2\rceil$ terms of $L$ have $e_j\in\mathrm{supp}_B(s)$. Distinct unit vectors are affinely independent over $\mathbb F_2$ (an even nonempty set of them never sums to $0$), so an affine space of dimension $d$ contains at most $d+1$ of them. Summing over $j$: $m\lceil m/2\rceil\le\sum_{s\in L}(d_s+1)\le N(D+1)$.

(2) The same, with $R_X=3$ (Corollary 2(2)) in place of $1$, and the bras $\langle e_j|_{S^c}$ ($j\in S^c$): $\langle e_j|_{S^c}\sum_{|x|=2}|x\rangle=\sum_{i\in S}|e_i\rangle$, of rank $\lceil|S|/2\rceil$. $\square$

Reading. Take $D=\lfloor m^{1-\kappa}\rfloor$. Any decomposition with fewer than $m\lceil m/2\rceil/(D+1)\approx\frac12m^{1+\kappa}$ terms must contain a **wall term**: $d_s>D$ but $r_s\le D+\lambda(N)$, $\lambda(N)=\log_2\mathcal B_*(N)+\log_2(N+1)$, which is $O(m^{(1+\kappa)/2}\sqrt{\log m})$ for such $N$. (For $\kappa<1/3$ this is $\ll D$; for larger $\kappa$ the hypothesis is only harder to meet.) This is the precise form of the warning plus the rows. Wall terms are terms of large support dimension whose Schmidt exponent across the cut exceeds the dimension threshold by at most $\lambda(N)$, for example products $\alpha\otimes\beta$ of high-dimensional states, of Schmidt exponent $0$. The block-dimension reach (round 53, S35500) forces high-dimensional terms into every linear decomposition; the wall is the part of them with low Schmidt exponent. Theorem 4 is an R2-type gain only in the restricted class without wall terms, where it gives $N\ge m/(2\delta)$ at $D=\delta m$.

**Several cuts at once (task 2, last item).** For $D^{2m}_2$ every balanced cut gives an instance of Lemma 3 and of Theorem 4(2), and Theorem 4(2) needs its hypothesis at one cut only. That is the whole multi-cut gain I can prove. It cannot remove wall terms: the product state $|+\rangle^{\otimes K}\otimes|0\rangle^{\otimes([n]\setminus K)}$ has Schmidt exponent $0$ across every cut and $d_s=|K\cap S^c|$, which is about $|K|/2$ at a random balanced cut.

**Round-52 Schmidt-rank-4 terms.** At $a=3$ the wall terms of [[S32940]] are maximal-Schmidt terms across $L|R$, so Corollary 2(3) applies to them and gives nothing, because across $L|R$ the uncertainty principle lives on $2$ logical qubits. Across a cut $L\cup R_1|R_2$ inside $R$, the target $W_3\otimes W_b$ has rank $2$, but an encoder whose code is a small code on $O(1)$ qubits joined to a uniform superposition over a parity class of the remaining qubits (a GHZ state in the $X$ basis, Schmidt rank $2$ across every cut, compatible with $Z_R$-oddness) has Schmidt exponent $O(1)$ across every such cut and large $R$-dimension. So the operator picture is silent there as well (SKETCH: no counting beyond these two observations).

### 1.4 Task (3): the barrier

**Proposition 6 (PROVED; card S35905). Spectral barrier.** Let $\mathrm{GHZ}_m=(|0^m\rangle+|1^m\rangle)/\sqrt2$ and, for $n\ge4$, $\psi_3=|0^n\rangle+|1^n\rangle+|+\rangle^{\otimes n}$.
1. For every bipartition $S|S^c$ of $A\cup B$ ($|A|=|B|=m\ge2$), $W_m\otimes W_m$ and $\mathrm{GHZ}_m\otimes\mathrm{GHZ}_m$ have the same Schmidt rank. If $m$ is even and $|S\cap A|,|S\cap B|\in\{0,m/2,m\}$, they have the same Schmidt coefficients.
2. For every bipartition of the $n$ qubits, $D^n_2$ and $\psi_3$ have the same Schmidt rank ($1$, $2$ or $3$), and $\chi(\psi_3)\le3$.
3. Hence any lower bound $F$ with $F(\text{cut-rank profile of }v)\le\chi(v)$ for all $v$ gives $F\le1$ at $W_m\otimes W_m$ and $F\le3$ at $D^n_2$; the same for Schmidt spectra on the cut family $\mathcal F$ of (1). Concretely: the constraints of Lemma 3 at every cut (they see $v$ only through $R_X$) and of Corollary 2 at the cuts of $\mathcal F$ (they see $v$ only through $\mathrm{sr}$) hold for the one-term decomposition $\{\mathrm{GHZ}_m\otimes\mathrm{GHZ}_m\}$, resp. the three-term decomposition $\{|0^n\rangle,|1^n\rangle,|+\rangle^{\otimes n}\}$, of a vector with the same data. So the operator picture without non-spectral target data proves at most $\gamma(m,m)\ge1$ and $\chi(D^n_2)\ge3$.

*Proof.* (1) For $\alpha_A\otimes\beta_B$ and $S=S_A\cup S_B$, the Schmidt decomposition across $S$ is the tensor product of those of $\alpha$ across $S_A$ and $\beta$ across $S_B$. Across $S_A$ with $p=|S_A|$, $W_m=\sqrt{p/m}\,W_{S_A}|0\rangle+\sqrt{1-p/m}\,|0\rangle W_{A\setminus S_A}$ has rank $2$ and coefficients $(\sqrt{p/m},\sqrt{1-p/m})$ for $0<p<m$. $\mathrm{GHZ}_m$ has rank $2$ and coefficients $(2^{-1/2},2^{-1/2})$. Both have rank $1$ at $p\in\{0,m\}$. They agree at $p=m/2$. (2) For $2\le|S|\le n-2$, $D^n_2$ has rank $3$ (Corollary 2(2)). $|0_S\rangle,|1_S\rangle,|+_S\rangle$ are independent when $|S|\ge2$, and likewise on $S^c$, so $\psi_3$ has rank $3$. For $|S|=1$: $D^n_2=|0\rangle D^{n-1}_2+|1\rangle D^{n-1}_1$ has rank $2$, and the three left factors of $\psi_3$ span $\mathbb C^2$ while its right factors are independent, so it also has rank $2$. (3) For a one-term decomposition $\{s\}$, Lemma 3(a) at a cut applies only for $\rho\le r_s$ and reads $R_X\ge2^\rho$, true since $R_X=2^{r_s}$ (same ranks). Corollary 2 at a cut of $\mathcal F$ with $r\le r_s$ reads $\mathcal B_*(1)=1\ge2^r/\sigma$, true since $\sigma=\mathrm{sr}$ of the flat spectrum of $s$, which is $2^{r_s}$ (same spectra). The three product terms of $\psi_3$ make Lemma 3 vacuous by Lemma 3(c), and Corollary 2 applies to them only with $r=0$. $\square$

Off $\mathcal F$ the spectra differ: at $|S_A|=p$ with $0<p<m$, $p\ne m/2$, $W_m\otimes W_m$ has the smaller stable rank, by a factor at most $2$ per side. So the barrier for Corollary 2 at those cuts holds up to $2$ bits in $r$.

So the brief's aim (3) is answered by a precise barrier, at the strongest level available here: the operator picture, run on spectral data of the target, cannot even reach the additive bound. Once the $W$-rows are added (Theorem 4), it handles exactly the decompositions without wall terms, and in that class it gives $N\ge m\lceil m/2\rceil/(D+1)$.

## 2 Obstruction

**The wall.** For a decomposition $T$ and a level $D$: terms with $d_s>D$ and $r_s\le D+\lambda(|T|)$. Every decomposition with fewer than $m\lceil m/2\rceil/(D+1)$ terms has one (Theorem 4). By Lemma 3(d) no stable-rank inequality, with any uncertainty function, can see Schmidt ranks below $|T|^2/4$. So the wall is not a weakness of the constant $12$ in $\mathcal B$.

**Smallest finishing statement (OPEN; card S35906).** Put $\theta(N,D)=D+\log_2\mathcal B_*(N)+\log_2(N+1)$. Call a decomposition of $W_{m'}\otimes W_{m'}$ *wall-free at level $D$* if every term with $d_s>D$ (B-support dimension) has $r_s>\theta(|T|,D)$ across $A'|B'$.

> **(TS) Wall removal.** There are $C\ge1$, $\kappa\in(0,1)$, $m_0$ such that for every $m\ge m_0$ and every stabilizer decomposition $T$ of $W_m\otimes W_m$ there are $m'\ge m/C$ and a decomposition $T'$ of $W_{m'}\otimes W_{m'}$ with $|T'|\le C|T|$, wall-free at level $\lfloor m'^{1-\kappa}\rfloor$.

**Proposition 7 (PROVED; card S35907). TS gives superlinear rank.** TS implies $\gamma(m,m)\ge c\,m^{1+\kappa}$ for $m\ge m_0$, with $c=1/(4C^{2+\kappa})$; hence $\chi(D^{2m}_2)\ge\gamma(m,m)$ ([[S0320]]) gives [[S1125]] with $\epsilon=\kappa/2$.

*Proof.* Theorem 4(1) applies to $T'$ (it needs no optimality) with $D=\lfloor m'^{1-\kappa}\rfloor$: $C|T|\ge|T'|\ge m'\lceil m'/2\rceil/(D+1)\ge m'^2/(4m'^{1-\kappa})=m'^{1+\kappa}/4\ge(m/C)^{1+\kappa}/4$. Then $\chi(D^n_2)\ge\gamma(\lfloor n/2\rfloor,\lfloor n/2\rfloor)$ by [[S0320]] and monotonicity [[S0314]], which is $\ge n^{1+\kappa/2}$ for large $n$. $\square$

**Proposition 8 (PROVED; card S35908). The quadratic milestone gives TS.** [[S0338]] (in the form $\gamma(m,m)\ge c_0m^2$) implies TS for every $\kappa\in(0,1)$, with $m'=m$ and $C=\max(1,1/c_0)$.

*Proof.* Let $T'$ be the product decomposition $\bigl(\sum_i\sigma_i\bigr)\otimes\bigl(\sum_j\sigma_j\bigr)$ with $\sigma_i\propto|e_{2i-1}\rangle+|e_{2i}\rangle$ (and $|e_m\rangle$ for odd $m$), so $|T'|=\lceil m/2\rceil^2\le(m+1)^2/4\le m^2\le|T|/c_0$. Every term has $d_s\le1\le\lfloor m^{1-\kappa}\rfloor$, so the wall-free condition is empty. $\square$

**Not a restatement.** TS sits between [[S0338]] (Proposition 8) and superlinearity of $\gamma(m,m)$ (Proposition 7). It does not follow from superlinearity as far as I can see. Superlinearity says nothing about how small a wall-free decomposition can be relative to an arbitrary decomposition of size between $m^{1+\epsilon}$ and $o(m^2)$, and TS is not vacuous there. TS is also not the bare implication "operator picture + rows $\Rightarrow$ target": it asks for a transformation of decompositions, the piece Theorem 4 lacks. It is strictly about wall terms: a TS-type step would be a new exchange (replacing a high-dimensional low-Schmidt term by high-Schmidt or low-dimensional ones at constant cost) — presumably the only route by which the operator picture can contribute.

**Necessary sub-goal (OPEN, not carded).** By Lemma 3(d), any proof of superlinearity must show, by non-spectral means, that decompositions of $W_m\otimes W_m$ into stabilizer states of Schmidt rank at most $m^2$ across $A|B$ (in particular product decompositions) need $m^{1+\epsilon}$ terms. This follows from the target (restricting the dictionary can only raise the rank) but does not imply it (mixing high and low terms is allowed by Lemma 3). For product decompositions, Lemma 5 reduces it to a lower bound $\dim U_A+\dim U_B\ge m^{1+\epsilon}$ on the spans of the factors.

## Hand-back

Line 04 (operator picture, NORM-BASED). No superlinear or R2 bound for $\gamma(m,m)$.
- PROVED Theorem 1 (task 1): if $X\ne0$ is a sum of $\le k$ scaled partial Cliffords of corank $\le c$, then $\Lambda_C(X)^2\le2^c\mathcal B_*(k)2^{-n}\|X\|_F^2$ and $\mathrm{sr}(X)\ge2^{n-c}/\mathcal B_*(k)$. This is the deficit-graded induction inside S2302's proof. The loss $2^c$ is tight at $k=1$.
- PROVED Corollary 2: all terms of Schmidt exponent $\ge r$ force $12\sqrt{N\log_2 2N}\ge r-\log_2\mathrm{sr}$. So $W_m\otimes W_m$ needs $r^2/(288\log_2r+144)$ terms, and $\Omega(\delta^2m^2/\log m)$ if all $r_s\ge\delta m$. The same holds for $D^n_2$ at any cut ($\mathrm{sr}\le3$). For the growing-$a$ pure case of S32940 it gives $\Omega(a^2/\log a)$, and nothing at $a=3$.
- PROVED Lemma 3 (task 2, warning confirmed): a threshold split yields only the Kraft inequality $R_X+\sum_{r_s<\rho}2^{r_s}\ge2^\rho/\mathcal B_*$. All thresholds together give gaps $\le\lambda(N)$, which a ladder satisfies; pigeonhole over coranks fails for $N\gg m^{2/3}$. Any uncertainty function $\beta$ has $\beta(k)>k^2/4$, so Schmidt ranks $\le N^2/4$ are invisible to every stable-rank inequality.
- PROVED Lemma 5: graded Sylvester, $\sum_s2^{r_s}\ge\dim U_A+\dim U_B-\operatorname{rank}$. For $W\otimes W$ it gives only $m-1$.
- PROVED Theorem 4: if every term of $B$-dimension $>D$ has $r_s>D+\log_2\mathcal B_*(N)+\log_2(N+1)$, then $N\ge m\lceil m/2\rceil/(D+1)$. For $D^n_2$ the hypothesis is needed at one cut only. This handles exactly the wall-free class.
- PROVED Proposition 6 (barrier, task 3): $\mathrm{GHZ}_m^{\otimes2}$ has the cut ranks of $W_m^{\otimes2}$ at every cut and its spectra at the doubly balanced cuts. $|0^n\rangle+|1^n\rangle+|+^n\rangle$ ($\chi\le3$) has the cut ranks of $D^n_2$. So the spectral operator picture proves at most $1$, resp. $3$.
- OPEN TS (wall removal to constant cost). PROVED: TS implies $\gamma(m,m)\ge cm^{1+\kappa}$, hence S1125 (Prop. 7); S0338 implies TS (Prop. 8). Not a restatement.
- SKETCH: round-52 Schmidt-rank-4 terms and multi-cut add nothing beyond Theorem 4(2).

Proposed cards, in `attacks/round54-second-layer/cards-04/`:
`S35900-corank-clifford-uncertainty.md`, `S35901-schmidt-separated-decompositions-W-and-dicke.md`, `S35902-kraft-gap-inequality-schmidt-exponents.md`, `S35903-high-schmidt-or-low-dimension-dichotomy.md`, `S35904-graded-sylvester-rank-mass.md`, `S35905-spectral-barrier-ghz-products.md`, `S35906-Q-wall-removal-TS.md`, `S35907-TS-implies-superlinear-second-layer.md`, `S35908-quadratic-milestone-implies-TS.md`.
