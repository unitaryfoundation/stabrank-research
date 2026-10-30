# Round 35, W2-F note: proofs for the successors of S3023, S3026-S3029, S3040, S3044

Date 2026-10-30. Only what is not already in routes 37 and 38. Referee sources: `referee-R12.md`, `referee-R13.md`.

## 0. Setting and the slicing inequality {#sec-0}

Throughout, $\mathbf{1}_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n\ge k\ge2$) with $\varpi^3$-normalized coefficients as in S2880, $e_{\mathrm{sh}}\ge0$, $a_N=\lceil\log_2\binom nk\rceil$, $T_*=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$, and $D_k(d)=\sum_{j\le k}\binom dj$ (S2420). $L,H,H_{\mathrm{sh}},H_{\mathrm{deep}}$ are as in S2880. For a flat $F$ with $\dim F>T_*$, the sets $F_{\mathrm{full}}^{\mathrm{deep}}(F)$, $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$, $L(F)$, $U_{\le T_*}(F)$ and the sum $g_{\mathrm{full},F}^{\mathrm{deep}}$ are as in S2883. $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$ is the discrepancy locus of S2880 for the web $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ on $F$, as in S2883(2).

The **slicing inequality** on $F$ is
$$|F\cap\Lambda_k|\le h_{F\cap\Lambda_k}(k)\le|L(F)|\,D_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k).\tag{SI}$$

## 1. Slicing on a flat: closure and thresholds (S3881, S3882) {#sec-1}

**Lemma 1.1 (closure on a flat).** Let $W\subseteq F$ and let $G=\sum_ib_i\sigma_i\mathbf{1}_{B_i}$ be a finite sum of Clifford pieces on subflats $B_i\subseteq F$ with $b_i\in\mathbb{Q}(i)$ and $G=\mathbf{1}_{\Lambda_k}$ on $F\setminus W$. If $v(b_i)+2(\dim B_i-a_N)/k-2>0$ for every $i$, then $(F\cap\Lambda_k)\setminus W\subseteq\mathrm{cl}_k(W)$, hence $|F\cap\Lambda_k|\le h_{F\cap\Lambda_k}(k)\le h_W(k)$.

*Proof.* This is the proof of round 24 Theorem 4.2 (S0052) on $F$. Suppose $y\in(F\cap\Lambda_k)\setminus W$ and $p_1$ has degree $\le k$, $p_1|_W=0$, $p_1(y)=1$. Take a product $p_2$ of $a\le a_N$ affine forms with $p_2(y)=1$ and $p_2=0$ on the rest of $(F\cap\Lambda_k)\setminus W$. For $p=p_1p_2$: $1=\sum_{x\in F}p\,\mathbf{1}_{\Lambda_k}=\sum_ib_i\sum_{x\in B_i}\sigma_ip$. By Lemma 4.1 there, each inner sum has valuation $\ge2(\dim B_i-a)/k-2$, so each term has valuation $>0$. Valuations of elements of $\mathbb{Q}(i)$ are integers, so each term has valuation $\ge1$, a contradiction. $\square$

Two kinds of pieces satisfy the hypothesis:

- (A) $\dim B\ge T_*+1$ and $v(b)\ge-(e_{\mathrm{sh}}+2)$, for every $k\ge2$: $2(T_*+1-a_N)/k\ge e_{\mathrm{sh}}+5$, so the sum is $\ge1$.
- (B) $\dim B\ge a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+a+3)\rceil$ and $v(b)\ge-(e_{\mathrm{sh}}+a)$, for $k\ge3$: the sum is $\ge1-2/k>0$. At $k=2$ it is only $\ge0$, which is the off-by-one R12 records.

**Application.** Assume $g_{\mathrm{full},F}^{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ on $F$. As in route 37 Theorem 3.1(2), the proper deep sum lies in $\varpi^{-e_{\mathrm{sh}}}R$ on $F\setminus U_{\le T_*}(F)$, and S2880 on $F$ replaces its coefficients by $\tilde c_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$, matching off $U_{\le T_*}(F)\cup\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$ (R12 checks this transfer). Put $W:=U_{\le T_*}(F)\cup\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$, and let $G$ consist of the shallow pieces with dimension $>T_*$ on $F$, the replaced proper deep pieces, and a stabilizer expansion of $g_{\mathrm{full},F}^{\mathrm{deep}}$. The first two groups are of kind (A). So (SI) follows from Lemma 1.1 once the expansion uses admissible pieces. Write $e=e_{\mathrm{sh}}$, $\rho=\rho_{\mathrm{deep}}$, $d=\dim F$.

- $\rho=1$: $g=c\tau$ with $c\in\varpi^{-e}R$. Kind (A), since $d\ge T_*+1$.
- $\rho=2$: the ratio $\bar\tau_1\tau_2$ takes two values $\zeta\ne\zeta'$ on $F$, and $v(\zeta-\zeta')\le2$, so both coefficients lie in $\varpi^{-e-2}R$. Kind (A), at $d\ge T_*+1$.
- $\rho=3$, $d\ge T_*+3$: S0183 applied to $\varpi^eg$ gives a stabilizer basis of depth $\le2$ inside $V_{\mathrm{deep}}(F)$. By its list of exchanges its rays have codimension $\le2$ in $F$. Kind (A).
- $\rho=3$, $k\ge3$, $d\ge a_N-1+\lceil\frac k2(e+6)\rceil$: let $P$ be the $\mu_4$ matrix of a basis of the three phases on $F$, with Smith exponents $a_1\le a_2\le a_3$ over $R$. Every 2-minor is a difference of units, so $a_1+a_2\ge1$. Some 3-minor is non-zero with norm $\le27<32$ (Hadamard), so $a_1+a_2+a_3\le4$. Hence $a_3\le3$, and the coefficients lie in $\varpi^{-e-3}R$ on rays of dimension $d$. Kind (B) with $a=3$.
- Fibre regime (S3882): route 37 Theorem 3.1(2c) expands $g|_{F_a}$ into full-support rays on each fibre $F_a$, of dimension $d-r_{\lambda,\mathrm{rel}}$ and depth $\le e+a_{\mathrm{char}}^{\mathbb{R}}(\rho)$. Kind (B) with $a=a_{\mathrm{char}}^{\mathbb{R}}(\rho)$.

The kind (A) cases hold at $k=2$. The two kind (B) cases need $k\ge3$.

**S3023(2b) has no successor.** R12's example ($\rho=4$, $a_{\max}=2$, full-support depth $4$) shows that $a_{\max}$ does not control full-support rays. The fibre regime covers every $\rho\le8$ with full-support rays on fibres, at the cost of $r_{\lambda,\mathrm{rel}}$ in the threshold.

## 2. Tree inequality, escalation, regular flats (S3883, S3884, S3885) {#sec-2}

**S3883.** Write $D=D_k(T_*)$. At the root S2880(3) gives $\binom nk\le|L|D+h_{\Delta_3(H_{\mathrm{deep}})}(k)$; at other nodes use (SI). The convention $\Delta_3(F_{\mathrm{root}}):=\Delta_3(H_{\mathrm{deep}})$ is the route's; it is needed, because a deep piece with $A_l=\mathbb{F}_2^n$ would otherwise leave the proper web at the root (R12). Subadditivity of $h$ (S0047) and $h_S(k)=|S|$ for $S\subseteq\Lambda_k$ give, at every node,
$$|F_u\cap\Lambda_k|\le|L(F_u)|D+|\Delta_3^{\mathrm{in}}(F_u)|+h_{\Delta_3^{\mathrm{out}}(F_u)}(k).$$
Since $\Delta_3^{\mathrm{in}}(F_u)\subseteq\Lambda_k$, we have $|\Delta_3^{\mathrm{in}}(F_u)|\le|\Delta_{3,\mathrm{rem}}^{\mathrm{in}}(F_u)|+\sum_{v\in C(u)}|F_v\cap\Lambda_k|$. Expanding from the root over the finite tree gives the first inequality, and $|L(F_u)|\le M$ gives the second. Only (SI) at the non-root nodes is used, not the way the nodes are generated.

**S3884.** For $l\in T_{u_j}$, $F_{u_j}\subseteq A_l$, so $T_{u_1}\subseteq F_{\mathrm{full}}^{\mathrm{deep}}(F_{u_1})$. For $j\ge2$, $T_{u_j}\subseteq F_{\mathrm{prop}}^{\mathrm{deep}}(F_{u_{j-1}})$ is disjoint from $F_{\mathrm{full}}^{\mathrm{deep}}(F_{u_{j-1}})\subseteq F_{\mathrm{full}}^{\mathrm{deep}}(F_{u_j})$. Induction gives $s_{\mathrm{full}}^{\mathrm{deep}}(F_u)\ge\sum_jr_{u_j}$. A point of $\Delta_3(F_u)$ lies in $\ge3$ pieces of $F_{\mathrm{prop}}^{\mathrm{deep}}(F_u)$ and in all of $F_{\mathrm{full}}^{\mathrm{deep}}(F_u)$, and the two sets are disjoint. The root is excluded because of the convention above.

**S3885.** Regime (a) is the first display of S3021(2). Regimes (b), (c) are S3881, S3882. Regime (d) is S3886 (section 3), which uses only rays of kind (A), so no fault of S3023(2b) enters. A chain as in S3024 with all bad loci empty is a case of (d). The containment is the argument just given for S3884. It holds for every flat, whatever the regime.

S3025 cannot be re-pointed in full: its definition of hub-regular admits every regime of S3023(2), including (2b). Regimes (a)-(d) of S3885 are what is proved.

## 3. Block inheritance (S3886) {#sec-3}

Let $F_{\mathrm{full}}^{\mathrm{deep}}(F_v)=\bigsqcup_{i=1}^p\Delta F_i$, with $F_v\subseteq F_{w_i}$ and $\Delta g_i\in\varpi^{-e_{\mathrm{sh}}}R$ on $F_{w_i}$. Restriction gives $\Delta g_i\in\varpi^{-e_{\mathrm{sh}}}R$ on $F_v$, and the group property gives $g_{\mathrm{full},F_v}^{\mathrm{deep}}=\sum_i\Delta g_i\in\varpi^{-e_{\mathrm{sh}}}R$ on $F_v$.

Let $V_i$ be the span of $\{\tau_l|_{F_v}:l\in\Delta F_i\}$. Restriction does not raise rank, so $\dim V_i\le\Delta\rho_i$. Treat each block separately, as in section 1: if $\dim V_i\le2$, two ratio values give full-support depth $\le e_{\mathrm{sh}}+2$; if $\dim V_i=3$, S0183 gives rays of codimension $\le2$ in $F_v$ and depth $\le e_{\mathrm{sh}}+2$. These are pieces of kind (A) in the stated dimension ranges. Lemma 1.1 with the sum of the block expansions gives (SI). This is the proof of S3024(2) with the chain replaced by the partition.

The first bullet of S3027(1) is S3021(3) read on tree nodes: every node lies in each of its ancestors. It gets no separate card.

The formula in $a_{\mathrm{full}}(\Delta\rho_i)$ is dropped. For $\Delta\rho_i\ge4$ the depth $a_{\mathrm{full}}$ may need subflat rays (R12), and the parenthetical of the sealed card did not match the formula.

## 4. Free-cone cascade (S3889) {#sec-4}

Let $\mathcal{Q}_0\supsetneq\dots\supsetneq\mathcal{Q}_R$ with $n_R>T_*$. Put $\Delta F_1:=F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_1)$ and $\Delta F_j:=F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_j)\setminus F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_{j-1})$ for $j\ge2$. The sealed card removed $F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_0)$ from $\Delta F_1$ as well, and R12's example refutes that version.

If $g_{\mathrm{full},\mathcal{Q}}^H\equiv0$ on a flat $\mathcal{Q}$, then $g_{\mathrm{full},\mathcal{Q}}^{\mathrm{deep}}=-g_{\mathrm{full},\mathcal{Q}}^{\mathrm{sh}}\in\varpi^{-e_{\mathrm{sh}}}R$, so a phantom step is core-regular.

Let $j_0\in\{0,\dots,R\}$, with $\mathcal{Q}_{j_0}$ phantom when $j_0\ge1$, and let $\mathcal{Q}_j$ be core-regular for $j_0<j\le R$. For such $j$:

- if $j=1$, then $\Delta g_1=g_{\mathrm{full},\mathcal{Q}_1}^{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ on $\mathcal{Q}_1$;
- if $j\ge2$, then $j-1\ge j_0$ and $j-1\ge1$, so $\mathcal{Q}_{j-1}$ is core-regular, and $\Delta g_j=g_{\mathrm{full},\mathcal{Q}_j}^{\mathrm{deep}}-g_{\mathrm{full},\mathcal{Q}_{j-1}}^{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ on $\mathcal{Q}_j$.

Case $j_0=0$: S3886 applies directly with $w_j=\mathcal{Q}_j$.

Case $j_0\ge1$: all of $F_{\mathrm{full}}^H(\mathcal{Q}_{j_0})$ sums to $0$ on $\mathcal{Q}_R\subseteq\mathcal{Q}_{j_0}$ and is deleted from $G$ in Lemma 1.1, as in S3021. What remains of the full-support sector on $\mathcal{Q}_R$ is shallow pieces of dimension $n_R$ and the blocks $\Delta F_j$, $j>j_0$. The blocks with $j\le j_0$ are inside $F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_{j_0})$ and are gone. Expand each remaining block as in section 3.

In both cases $g_{\mathrm{full},\mathcal{Q}_R}^{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ on $\mathcal{Q}_R$, so the proper deep sum is unchanged and S2880 on $\mathcal{Q}_R$ applies with the same $\Delta_3$. Lemma 1.1 gives (SI), and $|\mathcal{Q}_R\cap\Lambda_k|=\binom{n_R}{k}$ on a coordinate subcube. Steps $j<j_0$ play no role.

## 5. Rates (S3891-S3894) {#sec-5}

Here $e_{\mathrm{sh}}=0$, so $T_*=a_N-1+\lceil5k/2\rceil\le k\log_2n+O_k(1)$. With $D_k$ of S2420, $D_k(T_*)=O_k((\log n)^k)$, not $O_k((\log n)^{\lfloor k/2\rfloor})$ (R13: a $T$-dimensional coordinate subcube has $\binom Tk$ layer points). A $\varpi^3$-normalized decomposition with $M=\chi(D^n_k)$ pieces exists: minimal pieces are independent, so the coefficients lie in $\mathbb{Q}(i)$ (`attacks/round24-k5/04-slack.md`, section 4), and S2342(1) normalizes.

**S3891.** S3883 and the hypothesis give $\delta\binom nk\le(B_{\mathrm{tot}}+1)MD_k(T_*)$. If $B_{\mathrm{tot}}\le n^{k-2-\epsilon_0}$ with $0<\epsilon_0\le k-2$, then $B_{\mathrm{tot}}+1\le2n^{k-2-\epsilon_0}$, and $M=\Omega_{k,\delta}(n^{2+\epsilon_0}/(\log n)^k)$.

**S3892.** S3887 and the hypothesis give $\delta\binom nk\le(|\mathcal{L}_{\mathrm{lo}}|+M|\mathcal{L}_{\mathrm{reg}}|)D_k(T_*)\le M|\mathcal{L}_{\mathrm{term}}|D_k(T_*)$, since $M\ge1$. This also avoids dividing by $|\mathcal{L}_{\mathrm{reg}}|$.

**S3893.** The tree has the root and one leaf for each pair. By S2880(3) at the root, $\binom n7\le|L|D_7(T_*)+|\Delta_3^{\mathrm{in}}|+h_{\Delta_3^{\mathrm{out}}}(7)$. Also $|\Delta_3^{\mathrm{in}}|\le|\Delta_{3,\mathrm{rem}}^{\mathrm{in}}|+\sum|A_{12}\cap\Lambda_7|$, and (SI) bounds each summand. The leaf terms stay as $h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}))}(7)$, which is (R13) what the route's proof gives, not the split form of S3883. Since $B_1\le\binom M2$, $1+B_1\le M^2$. So a residual $\le(1-\delta)\binom n7$ gives $\delta\binom n7\le M^3D_7(T_*)$ and $M=\Omega_\delta((n/\log n)^{7/3})$. This is $\omega(n^{2.33})$ because $7/3>2.33$.

**S3894.** With $B_{\mathrm{tot}}\le cM^{3/2-\epsilon_0}$, $0<\epsilon_0\le3/2$, $M\ge1$: $B_{\mathrm{tot}}+1\le(c+1)M^{3/2-\epsilon_0}$. So $\delta\binom n5\le(c+1)M^{5/2-\epsilon_0}D_5(T_*)$ and $M=\Omega_{\delta,c}((n/\log n)^{10/(5-2\epsilon_0)})$. The exponent is $2+\frac{4\epsilon_0}{5-2\epsilon_0}>2$. The bound $\epsilon_0\le3/2$ is needed for $B_{\mathrm{tot}}+1\le(c+1)M^{3/2-\epsilon_0}$.

In each case, if the hypotheses hold for all large $n$ with a fixed exponent $2+\epsilon_1>2$ in the rate ($\epsilon_1=\epsilon_0$ in S3891, S3892; $1/3$ in S3893; $4\epsilon_0/(5-2\epsilon_0)$ in S3894), then $\chi(D^n_k)\ge n^{2+\epsilon}$ for every $\epsilon<\epsilon_1$ and all large $n$, and S0623 gives $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\epsilon_1$.

## 6. Lucas degree law (S3897) {#sec-6}

The route's proof of the lower bound is wrong (R13): "$r-2^b+k>r-k$" fails at $k=3$, $r=31$, and $w=2^b-1\notin[k,r]$ at $r=k=3$. Replacement:

On $Q_J\cong\mathbb{F}_2^r$, Moebius inversion over $\mathbb{F}_2$ says the coefficient of $\prod_{i\in I}y_i$ in the algebraic normal form of $f$ is $\sum_{u\subseteq I}f(\mathbf{1}_u)$. For $f=\mathbf{1}_{|y|=k}$ this is the number of $k$-subsets of $I$, that is, $\binom{|I|}{k}$ modulo $2$. So the exact degree is $w_{\max}:=\max\{w\le r:\binom wk\text{ odd}\}$, and $w_{\max}\in[k,r]$ because $\binom kk=1$.

By Lucas, $\binom wk$ is odd iff the binary digits of $k$ are contained in those of $w$.

- $w_{\max}\ge k$: as above.
- $w_{\max}\ge r-k$: let $w$ be the bitwise OR of $r-k$ and $k$. Then $w\ge\max(r-k,k)$, $w\le(r-k)+k=r$, and $w$ contains the digits of $k$.
- $w_{\max}\ge2^b-1$, $b=\lfloor\log_2r\rfloor$: if $k\le2^b-1$, then $w=2^b-1\le r$ has all digits below $b$ set. If $k\ge2^b$, then $w_{\max}\ge k>2^b-1$.

For the consequence: if $Q_J\subseteq C_T^H\setminus U_{\le T_*}$ then $P_T^{\ne0}=\mathbf{1}_{\Lambda_k}$ on $Q_J$ (S2621(1)), so $r-k\le w_{\max}\le D_T^{\mathrm{rel}}$, and $r\ge D_T^{\mathrm{rel}}+k+1$ is impossible.

## 7. Free-cone-free layer bound (S3899) {#sec-7}

An active cell is flat-closed: $x\in C_T^H$ lies in exactly the pieces of $T$ among $H$, so any $l\in H$ with $A_T\subseteq A_l$ lies in $T$.

S2763(2) gives $s_0(A_T)\le d_{\mathrm{cut}}(|T|)+k-1$ and $s_{\max}(A_T)\le d_{\mathrm{cut}}(|T|)+k$. Its proof bounds $\lvert E_{\ker}^{(0)}(x_0)\cap A_{l'}\rvert$ off $U_{\le T_*}$ only, so the hypothesis need only concern supersets meeting $(E_{\ker}^{(0)}(x_0)\setminus\{x_0\})\setminus U_{\le T_*}$ (R13). S2821(1) gives $s_{\max}^{(k)}(A_T)\le\max(s_0(A_T),s_{\max}(A_T))\le d_{\mathrm{cut}}(|T|)+k$.

S2821(3) then gives the bound with $c_k=\frac{k-1}2+\frac1k$. If $r_1=k$, then $A_T^{(k)}$ is one point and $|A_T\cap\Lambda_k|=1$, so the final bound still holds, although the intermediate form in $D_{k-1-r_1}$ of the sealed card is meaningless there. The successor states only the final bound.

Dropped from S3044(2), both per R13: the rate "$O_{k,\mu_0}(\log(nM))$", which needs $T_*=O(\log(nM))$; and "$s_0(A_T)\le d_{\mathrm{cut}}^{\mathrm{fc}}(|T|)+k$", because the hypothesis bounds dimensions by $d_{\mathrm{cut}}(|T|+1)\ge d_{\mathrm{cut}}^{\mathrm{fc}}(|T|+1)$, too weak for S3042(3).

Dropped from S3044(3): (i) and (iii), refuted by R13's decomposition. (ii) is S2821(3) for $A=A_T$ and needs no card.
