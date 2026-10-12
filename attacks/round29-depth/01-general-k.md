# Route 01: the reduction at general layer $k$

**Status:** DONE 2026-10-10. General-$k$ reduction proved: layer depth inequality at every $k$ (S0620); $A_{01}(M)\le CM^\theta$ gives $\chi(D^n_k)=\Omega(n^{k/(1+k\theta)})$, so any $\theta<1/2$ gives the goal; dichotomy in qubit form; log law gives $(n/\log n)^k$ at every $k$; two-parameter criterion $a+2b<1$. Pure reasoning, no computation. Cards S0620 to S0634 in `cards-01/`.

## 0. Sources and notation

Notation of S0041, S0100, S0585: $\Lambda=\Lambda_k\subseteq\mathbb F_2^n$, $N=\binom nk$, $D_k(d)=\sum_{j\le k}\binom dj$, $a_N=\lceil\log_2N\rceil$, $\varpi=1+i$, $v=v_\varpi$, $R=\mathbb Z[i]_{(\varpi)}$. For a stabilizer-spanned $V\ni t$: $e^{\min}(V,t)$, $a_{\max}(V)$, $e^{\min}(t)$ (S0100), $A_{01}(M)$ (S0585). Elementary bounds used throughout: $N\ge(n/k)^k$ for $n\ge k$; $D_k(T)\le(T+1)^k$ for integers $T\ge0$ (each of the $\binom Tj$ subsets of size $j\le k$ is a word of length $k$ over $\{0,1,\dots,T\}$, injectively, by listing its elements and padding with $0$); $\log_2N\le k\log_2n$.

The goal S0023 fails means: for every $\epsilon>0$ there are infinitely many $m$ with $\chi(T^{\otimes m})<m^{2+\epsilon}$.

## 1. Audit of the ingredients for hidden uses of $k=5$

Checked against the text of `attacks/round24-k5/10-exact.md` §1 and the cards.

- **S0047 (closure lemma).** Stated and proved for every $k$ and every $D\ge k+\lceil\log_2|P|\rceil$; the layer enters only through the monomials $x^S$, $|S|=k$, separating layer points. No use of $k=5$.
- **S0052 (04 Thm 4.2).** Stated for every $k$: every piece of dimension $>T$ has $v\ge-e$ and $T\ge\log_2N+\frac k2(e+3)$ give $\Lambda_k\setminus U\subseteq\mathrm{cl}_k(U)$ and $M\ge N/D_k(T)$. The rate $2d'/k$ (Lemma 4.1: a sum of $\tau\cdot(-1)^{p}$ over a $d'$-flat, $\tau$ a Clifford phase, $\deg p\le k$, has $v\ge2d'/k$) is the only place $k$ enters, and it enters as a parameter. No use of $k=5$.
- **Lemma 10.0.** (a), (c) are linear algebra; (b) scales a depth-$e^\ast_T$ solution by $\varpi^{e^\ast_T}$ times an odd integer (a unit of $R$) to land in $\mathbb Z[i]^H$. No $k$ at all.
- **Thm 10.1(1).** $p_2$ (02 Lemma 2.1: $a=\lceil\log_2|\Lambda\setminus U|\rceil$ affine indicators isolating $y$) and $p_1$ (degree $\le k$, $p_1|_U=0$, $p_1(y)=1$) are general; each high term is $g_h$ times a sum over the flat $A_h\cap\{p_2=1\}$ of dimension $d'\ge T+1-a$ (or empty), of valuation $\ge\lceil2d'/k\rceil-2$ by Lemma 4.1 and $v(2)=2$. The threshold $\frac2k(T+1-a)-3$ is $1$ below $\frac2k(T+1-a)-2$. General $k$.
- **Cor 10.2.** The inequality $N\le|\mathrm{Deep}_T|+h_U(k)\le|\mathrm{Deep}_T|+\sum_{\rm low}D_k(d_l)(+D_{k-1}(n))$ is general. Only its last sentence ("$MD_5(T)\le n^{2+\epsilon}T^5/100=o(N)$", range $T\le n^{3/5-\epsilon'}$) is $k=5$. The shell is optional (§2).
- **S0302.** $\chi(D^n_k)\le\chi(T^{\otimes(4n-4)})$ for **all** $0\le k\le n$ (Lean-checked), so S0303 holds at every fixed $k$.
- **S0111, S0357, S0587, S0155** are stated at $k=5$; their proofs use $k=5$ only through the count in Cor 10.2 and the exponent $3/10=\frac12(1-\frac25)$.

**Verdict (Proved, by inspection).** No ingredient uses $k=5$ beyond the final count. In fact S0052 alone (with the definition S0100; S0101 is not needed) gives every statement of this route except the off-$U$ sharpening Prop 3.2, without Thm 10.1 or Cor 10.2: see §2.

## 2. Corollary 10.2 at layer $k$ (threshold range, count, shell, depth)

Source checked: `attacks/round24-k5/04-slack.md` §4. Thm 4.2 there is stated and proved for every $k\ge2$ with the threshold $T\ge a_N-1+\frac k2(e_H(T)+3)$ (the card S0052 records the slightly weaker $T\ge\log_2N+\frac k2(e+3)$; either works below). Lemma 4.1's rate is $|R|\min(1,2/k)$ per monomial, valid for $k\ge2$.

**Proposition 2.1 (layer depth inequality, every $k$). Proved.** Let $k\ge2$, $n\ge k$, and let $V\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned with $\mathbf 1_{\Lambda_k}\in V$, $M=\dim V$, $e=e^{\min}(V,\mathbf 1_{\Lambda_k})$. Put $T_e=a_N-1+\lceil\frac k2(e+3)\rceil$. Then
$$M\cdot D_k(T_e)\ \ge\ \binom nk .$$
Consequently (using $D_k(T)\le(T+1)^k$, $N\ge(n/k)^k$, $a_N\le k\log_2n+1$)
$$e^{\min}(V,\mathbf 1_{\Lambda_k})\ \ge\ \frac2k\Big(\frac{n}{k\,M^{1/k}}-k\log_2n-2\Big)-3,\qquad a_{\max}(V)\ge e^{\min}(V,\mathbf 1_{\Lambda_k}).$$
*Proof.* $\Sigma(V)$ is finite, so some stabilizer basis $B$ of $V$ attains $e(B,\mathbf 1_{\Lambda_k})=e$ (S0100). Writing $\mathbf 1_{\Lambda_k}$ in $B$ is an exact decomposition $(\ast)$ with $M$ pieces and $b\in\mathbb Q(i)^M$, every coefficient of valuation $\ge-e$, so $e_H(T)\le e$ at every $T$. At $T=T_e$ the hypothesis of 04 Thm 4.2 (S0052) holds, so $N\le|L|D_k(T_e)\le MD_k(T_e)$. For the second display: $(T_e+1)^k\ge N/M\ge n^k/(k^kM)$, so $T_e+1\ge n/(kM^{1/k})$, and $T_e+1\le a_N+\frac k2(e+3)+1\le k\log_2n+2+\frac k2(e+3)$; solve for $e$. The last inequality is S0103. $\square$

Remarks. (i) $V$ need not be rank-attaining: the inequality holds for **every** stabilizer-spanned $V$ containing the layer. (ii) No shell and no Thm 10.1 are needed; Thm 10.1/Cor 10.2 (pointwise, off-$U$ system $e^\ast_T\le e_H(T)\le e$) give the same count and are needed only for the (W)-type sharpening where the depth is measured on the off-$U$ kernel coset (§3, Prop 3.2). (iii) The shell $\Sigma=\{|x|\le k-1\}$ costs $h_\Sigma(k)=D_{k-1}(n)\le(n+1)^{k-1}\le2^{k-1}n^{k-1}$ and $D_{k-1}(n)/N\le(2k)^k/n\to0$ for fixed $k$; it is never needed here.

**Corollary 2.2 (Cor 10.2 at layer $k$: the threshold range). Proved.** Fix $k\ge3$, $\epsilon\ge0$, $\epsilon'>\epsilon/k$ with $\epsilon'<1-\frac2k$. If $M\le n^{2+\epsilon}$ and $T\le n^{1-2/k-\epsilon'}$, then
$$\frac{M\,D_k(T)}N\ \le\ \frac{n^{2+\epsilon}(T+1)^k}{(n/k)^k}\ \le\ (2k)^k\,n^{\epsilon-k\epsilon'}\ \longrightarrow\ 0 ,$$
(using $T+1\le2n^{1-2/k-\epsilon'}$, valid when $T\ge1$; for $T=0$, $D_k(0)=1$). So for any decomposition with $M\le n^{2+\epsilon}$ terms, Cor 10.2 gives $|\mathrm{Deep}_T|\ge N-MD_k(T)=(1-o(1))N$ at every such $T$; and by Prop 2.1 every stabilizer-spanned $V\ni\mathbf 1_{\Lambda_k}$ of dimension $\le n^{2+\epsilon}$ has $e^{\min}(V,\mathbf 1_{\Lambda_k})>\frac2k(T+1-a_N)-3$ at every integer $T\le n^{1-2/k-\epsilon'}$ once $n\ge n_0(k,\epsilon,\epsilon')$, in particular
$$e^{\min}(V,\mathbf 1_{\Lambda_k})\ \ge\ \tfrac1k\,n^{1-2/k-\epsilon'}\qquad(n\ge n_1(k,\epsilon,\epsilon')).$$
*Proof.* The count is displayed. If $e\le\frac2k(T+1-a_N)-3$ then $T\ge T_e$ up to the ceiling: $\frac k2(e+3)\le T+1-a_N$ gives $T_e\le T$ (as $T+1-a_N$ is an integer), so $MD_k(T)\ge MD_k(T_e)\ge N$, contradicting the count for $n\ge n_0$. For the last line take $T=\lfloor n^{1-2/k-\epsilon'}\rfloor$: $\frac2k(T+1-a_N)-3\ge\frac2kn^{1-2/k-\epsilon'}-2\log_2n-5\ge\frac1kn^{1-2/k-\epsilon'}$ for large $n$, since $1-2/k-\epsilon'>0$. $\square$

Constants recorded: rate $\frac2k$ per dimension (Lemma 4.1), offset $a_N-1\le k\log_2n$ (isolating product $p_2$), additive $-3$ (the factor $\frac12$ in $\frac12(1-(-1)^{p_1})$ costs $2$, plus $1$ for strictness), count constant $(2k)^k$. The range $T\le n^{1-2/k-\epsilon'}$ is nonempty only for $k\ge3$: **at $k=2$ the method gives nothing superquadratic** (consistent: trivially $\chi(D^n_2)\le\binom n2$, so no depth law can force more).

## 3. Law (W) at layer $k$: $A_{01}(M)\le CM^\theta$, $\theta<\frac12-\frac1k$

**Theorem 3.1 (polynomial $0/1$ law at layer $k$). Proved.** Let $k\ge2$, $C\ge1$, $\theta\ge0$, and suppose $A_{01}(M)\le CM^\theta$ for all $M\ge1$. Then for all $n\ge\max(k,2)$
$$\chi(D^n_k)\ \ge\ \min\Big\{\Big(\frac n{10k^2\log_2n}\Big)^k,\ \Big(\frac n{k^2C}\Big)^{k/(1+k\theta)}\Big\}.$$
Hence $\chi(D^n_k)=\Omega_{k,C}(n^{k/(1+k\theta)})$ if $\theta>0$ and $\Omega_{k,C}((n/\log n)^k)$ if $\theta=0$. If $\theta<\frac12-\frac1k$ (so $k\ge3$), then $\chi(D^n_k)\ge n^{2+\epsilon}$ for every $\epsilon<\epsilon_k(\theta):=\frac{k-2-2k\theta}{1+k\theta}$ and all large $n$, and (for $\theta>0$) $\chi(T^{\otimes m})=\Omega(m^{k/(1+k\theta)})$, which is the goal S0023 (for $\theta=0$ see §6).

*Proof.* Let $M=\chi(D^n_k)=\chi(\mathbf 1_{\Lambda_k})$ (positive multiple, S0004, S0041). Rank-attaining spans of $\mathbf 1_{\Lambda_k}$ are finitely many ($\Sigma$ of $n$ qubits is finite), so some rank-attaining $V$ has $e^{\min}(V,\mathbf 1_{\Lambda_k})=e^{\min}(\mathbf 1_{\Lambda_k})=:e$, and $e\le A_{01}(M)\le CM^\theta$ by S0585 ($\mathbf 1_{\Lambda_k}$ is a $0/1$ vector of rank $M$). Prop 2.1: $N\le M(T_e+1)^k$ with $T_e+1\le k\log_2n+2+\frac k2(CM^\theta+3)\le\max(10k\log_2n,\ kCM^\theta)$ (as $k\log_2n+4k\le5k\log_2n$ for $n\ge2$ and $a+b\le2\max(a,b)$). With $N\ge(n/k)^k$: in the first case $M\ge(n/k)^k/(10k\log_2n)^k$; in the second $M^{1+k\theta}\ge(n/k)^k/(kC)^k$. The exponent: $k/(1+k\theta)>2\iff\theta<\frac12-\frac1k$, and $k/(1+k\theta)-2=\epsilon_k(\theta)$. Transfer: S0303 at layer $k$ with $\alpha=k/(1+k\theta)>2$ (S0302 holds at every $k$). $\square$

*Hypothesis only for large $M$.* If $A_{01}(M)\le CM^\theta$ only for $M\ge M_0$, then it holds for all $M$ with $C'=\max(C,M_0\log_2M_0)$, since $A_{01}(M)\le A(M)\le M\log_2M$ (S0585, S0392, S0103). So "for all $M$" costs nothing.

*Check against the (W) bookkeeping.* The contradiction route of S0111 at layer $k$: if $M<n^{2+\epsilon}$ then $e\le Cn^{(2+\epsilon)\theta}$, and Cor 2.2 is violated as soon as $(2+\epsilon)\theta<1-\frac2k-\epsilon'$ with $\epsilon<k\epsilon'$; eliminating $\epsilon'$ gives $\epsilon(\theta+\frac1k)<1-\frac2k-2\theta$, i.e. exactly $\epsilon<\epsilon_k(\theta)$. At $k=5$: $5/(1+5\theta)>2\iff\theta<3/10$, $\epsilon_5(\theta)=(3-10\theta)/(1+5\theta)$, matching S0587/S0111. At $\theta=0$, $\epsilon_k(0)=k-2$, consistent with the log form (§6).

**Proposition 3.2 ((W) at layer $k$; general-$k$ form of S0111). Proved.** Fix $k\ge3$ and $0<\epsilon'<1-\frac2k$. Suppose $(\mathrm W_k)$: for all large $n$ there are an integer $T\le n^{1-2/k-\epsilon'}$ and a rank-attaining decomposition $B$ of $\mathbf 1_{\Lambda_k}$ whose off-$U_B$ system (10-exact Def 10.0) has a solution of depth $e^\ast_T(B)\le\frac2k(T+1-a_N)-3$. Then $\chi(D^n_k)\ge n^{2+\epsilon}$ for every $\epsilon<k\epsilon'$ and all large $n$, hence S0023. Sufficient for $(\mathrm W_k)$: $e^{\min}(\mathbf 1_{\Lambda_k})\le\frac1kn^{1-2/k-\epsilon'}$ for large $n$ (since $e^\ast_T(B)\le e_H(B,T)\le e(B,\mathbf 1_{\Lambda_k})$ for every $B$, and Cor 2.2's last line).
*Proof.* If $M=\chi(D^n_k)<n^{2+\epsilon}$ at a large $n$, Cor 2.2's count gives $MD_k(T)<N$, so by Cor 10.2 (general $k$, §1) $\mathrm{Deep}_T\neq\emptyset$; but Lemma 10.0(b) gives $\nu_T(y)\le e^\ast_T(B)\le\frac2k(T+1-a_N)-3$ at every $y\in\Lambda\setminus U$, so $\mathrm{Deep}_T=\emptyset$. Transfer by S0303. $\square$

## 4. Every $\theta<1/2$ suffices for some $k$

**Corollary 4.1. Proved.** If $A_{01}(M)\le CM^\theta$ for all $M$ with some $C$ and $\theta<\frac12$, then $\chi(T^{\otimes m})\ge m^{\alpha}$ for every $\alpha<1/\theta$ (every $\alpha$ if $\theta=0$) and all large $m$; in particular the goal S0023 holds. The layer to use is any $k>\frac2{1-2\theta}$; the best exponent comes from $k\to\infty$.
*Proof.* $\sup_kk/(1+k\theta)=1/\theta$, approached as $k\to\infty$; for $k>2/(1-2\theta)$ one has $\theta<\frac12-\frac1k$ and $k\ge3$. Theorem 3.1 and S0303. $\square$

**Corollary 4.2 (subpolynomial law). Proved.** If $A_{01}(M)=M^{o(1)}$, then $\chi(T^{\otimes m})=m^{\omega(1)}$ (superpolynomial). *Proof.* For each $\theta>0$ the law $A_{01}\le C_\theta M^\theta$ holds for all $M$ (remark after Thm 3.1); apply Cor 4.1. $\square$

## 5. The dichotomy in qubit form

**Lemma 5.0 (failure of the goal at all layers at once). Proved.** If S0023 fails, then for every $\epsilon>0$ there are infinitely many $n$ with $\chi(D^n_k)<(4n)^{2+\epsilon}$ **for every** $0\le k\le n$ simultaneously.
*Proof.* Failure means: for every $\epsilon>0$ infinitely many $m$ have $\chi(T^{\otimes m})<m^{2+\epsilon}$ (§0). For such $m$ put $n=\lfloor m/4\rfloor+1$, so $4n-4\le m<4n$. $\chi(T^{\otimes j})$ is nondecreasing in $j$ (apply $\langle0|$ to one factor: $\langle0|T\rangle\ne0$ and a one-qubit projection of a stabilizer state is a stabilizer state or $0$; this is the monotonicity used in S0303). By S0302, for every $k\le n$: $\chi(D^n_k)\le\chi(T^{\otimes(4n-4)})\le\chi(T^{\otimes m})<m^{2+\epsilon}<(4n)^{2+\epsilon}$. Distinct large $m$ give infinitely many $n$. $\square$

**Theorem 5.1 (dichotomy, layer form). Proved.** Suppose S0023 fails. Let $0<\epsilon\le1$ and $k\ge3$. For each of the infinitely many $n$ of Lemma 5.0, every stabilizer-spanned $V\ni\mathbf 1_{\Lambda_k}$ on $n$ qubits with $\dim V<(4n)^{2+\epsilon}$ (in particular every rank-attaining span of $\mathbf 1_{\Lambda_k}$, which exists with $\dim V=\chi(D^n_k)$) satisfies
$$a_{\max}(V)\ \ge\ e^{\min}(V,\mathbf 1_{\Lambda_k})\ >\ \frac2k\Big(\frac{n^{1-(2+\epsilon)/k}}{4k}-k\log_2n-2\Big)-3 .$$
*Proof.* Prop 2.1 with $M<(4n)^{2+\epsilon}$: $M^{1/k}<4^{(2+\epsilon)/k}n^{(2+\epsilon)/k}\le4n^{(2+\epsilon)/k}$ since $(2+\epsilon)/k\le1$. $\square$

**Corollary 5.2 (dichotomy, qubit form). Proved.** At least one of the following holds.
1. The goal S0023: there is $\epsilon>0$ with $\chi(T^{\otimes m})\ge m^{2+\epsilon}$ for all large $m$.
2. For every $\delta>0$ and every $\epsilon>0$ there are infinitely many $n$ for which some stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ has $\dim V<(4n)^{2+\epsilon}$ and $a_{\max}(V)\ge e^{\min}(V,t)\ge n^{1-\delta}$, where $t=\mathbf 1_{\Lambda_k}$ is a $0/1$ vector with $\chi(t)=\dim V$ (so $V$ is a rank-attaining span of $t$) and $k=k(\delta,\epsilon)$ is any integer $\ge3$ with $k>(2+\epsilon)/\delta$.

*Proof.* If 1 fails, fix $\delta$, $\epsilon$; replacing $\epsilon$ by $\min(\epsilon,1/2)$ only strengthens 2, so assume $\epsilon\le1/2$; then $(2+\epsilon)/k<1$ for every $k\ge3$. Take $k\ge3$ with $(2+\epsilon)/k<\delta$, the $n$ of Lemma 5.0, and $V$ a rank-attaining span of $\mathbf 1_{\Lambda_k}$. Theorem 5.1's bound equals $\frac1{2k^2}n^{1-(2+\epsilon)/k}-2\log_2n-\frac4k-3\ge\frac1{4k^2}n^{1-(2+\epsilon)/k}$ for large $n$ (the exponent $1-(2+\epsilon)/k$ is positive), which is $\ge n^{1-\delta}$ for large $n$. $\square$

**Corollary 5.3 (one sequence). Proved.** If S0023 fails, there are $n_j\to\infty$, $k_j\ge3$, and rank-attaining spans $V_j$ of $\mathbf 1_{\Lambda_{k_j}}\in\mathbb Q(i)^{2^{n_j}}$ with $\dim V_j\le n_j^{2+o(1)}$ and $e^{\min}(V_j,\mathbf 1_{\Lambda_{k_j}})\ge n_j^{1-o(1)}$. Also $A_{01}(M)\ge M^{1/2-o(1)}$ along an infinite set of $M$, i.e. $\limsup_M\log A_{01}(M)/\log M\ge\frac12$.
*Proof.* Diagonalise Cor 5.2 over $\delta=\epsilon=1/j$, choosing $n_j>n_{j-1}$ with $(4n_j)^{2+1/j}\le n_j^{2+2/j}$. For the second clause: $M_j=\dim V_j$ satisfies $A_{01}(M_j)\ge e^{\min}(\mathbf 1_{\Lambda_{k_j}})\ge n_j^{1-1/j}$ (the bound of Theorem 5.1 holds for **every** rank-attaining span, so it bounds $e^{\min}(t)$, not only $e^{\min}(V_j,t)$), and $M_j\le n_j^{2+2/j}$; also $M_j\to\infty$ since $A_{01}(M)\le M\log_2M$. $\square$

*Quantifiers, stated plainly.* Branch 2 asserts depth $n^{1-\delta}$ only at **infinitely many** $n$ (those where $T^{\otimes m}$ is cheap), and the dimension bound is an upper bound $n^{2+\epsilon}$, not an equality (the known lower bound is $\dim V=\chi(D^n_k)\ge\lceil(n-k+1)/2\rceil$, S0311). The vector is a $0/1$ layer indicator and $V$ is rank-attaining for it, so branch 2 is a statement about $e^{\min}$ of $0/1$ targets, stronger than one about $a_{\max}$. The dichotomy is one-way: branch 2 does not imply that the goal fails.

**Corollary 5.4 (what the universal route needs, contrapositive). Proved.** If there are $\delta>0$, $\epsilon>0$ such that for all large $n$ every stabilizer-spanned $V$ on $n$ qubits with $\dim V\le(4n)^{2+\epsilon}$ has $a_{\max}(V)<n^{1-\delta}$ (or only: every such $V$ that is rank-attaining for some $0/1$ vector $t$ has $e^{\min}(V,t)<n^{1-\delta}$), then S0023 holds. (Cor 5.2. The explicit exponent is in §7.)

## 6. The log form

**Theorem 6.1 (logarithmic $0/1$ law at every layer). Proved.** Suppose $A_{01}(M)\le C\log_2M+C'$ for all $M\ge2$ ($C,C'\ge0$). Then for every $k\ge2$ and $n\ge\max(k,2)$
$$\chi(D^n_k)\ \ge\ \Big(\frac{n}{k\,c_k\log_2n}\Big)^k,\qquad c_k=2+\tfrac{k}{2}\big(Ck+C'+5\big),$$
so $\chi(D^n_k)=\Omega_k((n/\log n)^k)$ for every fixed $k$, and $\chi(T^{\otimes m})=\Omega_k((m/\log m)^k)$ for every $k$: $\chi(T^{\otimes m})=m^{\omega(1)}$.
*Proof.* $M=\chi(D^n_k)\le N\le n^k$ (the layer is a sum of $N$ point states), and $A_{01}(1)=0$ (a $0/1$ vector of rank $1$ is a stabilizer state; its span is a line, $L_S=L_V$). So $e=e^{\min}(\mathbf 1_{\Lambda_k})\le Ck\log_2n+C'$. Prop 2.1: $T_e+1\le k\log_2n+2+\frac k2(Ck\log_2n+C'+3)\le c_k\log_2n$ for $n\ge2$; then $(n/k)^k\le N\le M(c_k\log_2n)^k$. Transfer: Lemma 5.0's argument read forwards, $\chi(T^{\otimes m})\ge\chi(D^n_k)$ with $n=\lfloor m/4\rfloor+1\ge m/4$, $4n-4\le m$ (S0302 and monotonicity). $\square$

Same conclusion under $a_{\max}(V)\le C\log_2\dim V+C'$ for all stabilizer-spanned $V$ (S0132, S0426 with $C=2$), since $e^{\min}(\mathbf 1_{\Lambda_k})\le a_{\max}(V)$ for a rank-attaining $V$. At $k=5$ this is S0359/S0360 (which record $(n/\log n)^5$ and $n^{2+\epsilon}$); at general $k$ the log law therefore gives a **superpolynomial** lower bound on $\chi(T^{\otimes m})$, not merely the goal. Under S0426 ($C=2$, $C'=0$): $c_k=2+\frac k2(2k+5)$.

## 7. The two-parameter version $a_{\max}(V)\le f(n,M)$

**Theorem 7.1 (two-parameter criterion). Proved.** Let $k\ge2$ and $f:\mathbb N\times\mathbb N\to\mathbb R_{\ge0}$. Suppose that for some $n\ge\max(k,2)$ some rank-attaining span $V$ of $\mathbf 1_{\Lambda_k}$ on $n$ qubits has $e^{\min}(V,\mathbf 1_{\Lambda_k})\le f(n,\dim V)$ (implied by $a_{\max}(V)\le f(n,\dim V)$). Then, with $M=\chi(D^n_k)$,
$$M\Big(k\log_2n+2+\tfrac k2\big(f(n,M)+3\big)\Big)^k\ \ge\ \Big(\frac nk\Big)^k .$$
*Proof.* Prop 2.1 with $e\le f(n,M)$ and $D_k$ nondecreasing. $\square$

**Corollary 7.2 (power form). Proved.** Suppose there are $C\ge1$ and $a,b\ge0$ with $a+2b<1$ such that for all large $n$ every stabilizer-spanned $V$ on $n$ qubits that is rank-attaining for some $0/1$ vector $t$ has $e^{\min}(V,t)\le Cn^a(\dim V)^b$ (implied by $a_{\max}(V)\le Cn^a(\dim V)^b$ for all stabilizer-spanned $V$). Then for every $k\ge2$ and large $n$
$$\chi(D^n_k)\ \ge\ \min\Big\{\Big(\frac n{10k^2\log_2n}\Big)^k,\ \Big(\frac{n^{1-a}}{k^2C}\Big)^{k/(1+kb)}\Big\},$$
so $\chi(T^{\otimes m})\ge m^{\alpha}$ for every $\alpha<(1-a)/b$ ($=\infty$ if $b=0$), and S0023 holds since $(1-a)/b>2\iff a+2b<1$.
*Proof.* As Theorem 3.1 with $Cn^a$ in place of $C$: $T_e+1\le\max(10k\log_2n,\ kCn^aM^b)$, and in the second case $M^{1+kb}\ge(n/k)^k/(kCn^a)^k$. $\sup_kk(1-a)/(1+kb)=(1-a)/b$. $\square$

**Remarks 7.3 (Proved, one line each).**
- $b=0$ (a bound in the number of qubits alone): $a_{\max}\le Cn^a$ with $a<1$ would give $\chi(D^n_k)\ge c\,n^{k(1-a)}$ at every $k$, a superpolynomial $T$-bound. In the $a_{\max}$ form for all spans it is **false** (the $e^{\min}$-of-$0/1$-targets form is open; S0588 is the first test): sieve towers $V_2^{\otimes m}$ have $a_{\max}=2m$ on $5m$ qubits and $V_4^{\otimes m}$ has $4m$ on $4m$ qubits (S0125, S0546, S0104/S0124), i.e. $a_{\max}=2n/5$, resp. $a_{\max}=n$, linear in $n$. Their dimensions are exponential in $n$, so they do not contradict Cor 5.4, whose hypothesis is restricted to $\dim V\le n^{2+\epsilon}$.
- A **linear** bound $a_{\max}(V)\le Cn$ (route 04's Question 3.7) gives nothing: in Theorem 7.1 the bracket is $\ge\frac k2Cn>n$, so the inequality is implied by $M\ge1$. The route needs $n^{1-\delta}$ at polynomial dimension, never $O(n)$.
- $a=0$ is Theorem 3.1 for $A$ in place of $A_{01}$; $b=0$, $a$ arbitrary at $\dim V\le n^{2+\epsilon}$ is Cor 5.4. In Theorem 7.1 only $f(n,\chi(D^n_k))$ matters, i.e. one dimension per $n$.
- Sharpness of the method: by Prop 2.1 the depth that a dimension-$M$ span of the layer is **forced** to have is $\approx\frac2{k^2}nM^{-1/k}$; any $f$ below this at $M=n^{2+\epsilon}$ for one $k$ suffices. Conversely, if $f(n,M)\ge\frac2{k^2}nM^{-1/k}$ then $M=n^2$ satisfies the inequality of Theorem 7.1 (the bracket is $\ge\frac1kn^{1-2/k}$), so Theorem 7.1 alone cannot give more than quadratic at that $k$; at polynomial $M$ the threshold over all $k$ is depth $n^{1-o(1)}$.

## 8. Proposed cards

All in `attacks/round29-depth/cards-01/`. Ids S0620 to S0634 used; S0635 to S0639 free.

| id | kind | status | content | reduction |
|---|---|---|---|---|
| S0620 | theorem | proved | layer depth inequality, every $k$, every span (Prop 2.1) | |
| S0621 | theorem | proved | Cor 10.2 at layer $k$, range $T\le n^{1-2/k-\epsilon'}$ (Cor 2.2) | |
| S0622 | conjecture | stated | some fixed $k\ge3$ has $\chi(D^n_k)\ge n^{2+\epsilon}$ | |
| S0623 | theorem | proved | S0622 $\Rightarrow$ S0023 (S0303 at layer $k$) | S0622 to S0023 |
| S0624 | conjecture | stated | $e^{\min}(\mathbf 1_{\Lambda_k})\le n^{1-2/k-\delta}$ for some $k\ge3$ | |
| S0625 | theorem | proved | (W) at layer $k$, general S0111 (Prop 3.2) | S0624 to S0622 |
| S0626 | theorem | proved | $A_{01}\le CM^\theta$ gives $n^{k/(1+k\theta)}$ (Thm 3.1) | S0386 to S0045 |
| S0627 | conjecture | stated | $A_{01}(M)\le CM^\theta$, $\theta<1/2$ | |
| S0628 | theorem | proved | S0627 $\Rightarrow$ $T$-exponent $1/\theta$ (Cor 4.1) | S0627 to S0622, S0023 |
| S0629 | lemma | proved | goal fails $\Rightarrow$ cheap at all layers for the same $n$ (Lemma 5.0) | |
| S0630 | theorem | proved | the dichotomy (Thm 5.1, Cor 5.2, 5.3) | |
| S0631 | question | stated | polynomial-dimension spans have $a_{\max}\le n^{1-\delta}$? | |
| S0632 | theorem | proved | S0631 $\Rightarrow$ goal, explicit (Cor 5.4) | S0631 to S0622, S0023 |
| S0633 | theorem | proved | log law gives $(n/\log n)^k$ at every $k$ (Thm 6.1) | S0157 to S0045, S0622, S0023 |
| S0634 | theorem | proved | two-parameter power criterion (Cor 7.2) | |

No existing card is settled (no `SETTLES.md`). Suggested History lines for the coordinator (not edits by me): S0052 "the proof in 04 §4 has the sharper threshold $T\ge a_N-1+\frac k2(e_H+3)$ at every $k\ge2$; general-$k$ use in S0620"; S0111, S0587 "general-$k$ forms S0625, S0626; the exponent $3/10$ is the layer-$5$ instance of $\frac12-\frac1k$".

## Hand-back

**Status: DONE.** Pure reasoning, no Bash, no ledger edits. Cards S0620 to S0634.

Results (all **Proved**, labels in §§1 to 7):
1. **Audit (§1).** No hidden use of $k=5$ in S0047, S0052 (04 Thm 4.2, Lemma 4.1: rate $|R|\min(1,2/k)$, $k\ge2$), Lemma 10.0, Thm 10.1(1), Cor 10.2; only Cor 10.2's last count and the number $3/10$ are layer-$5$. S0302 holds at every $k$.
2. **Engine (S0620).** For **every** stabilizer span $V\ni\mathbf 1_{\Lambda_k}$, $\dim V\cdot D_k(a_N-1+\lceil\frac k2(e+3)\rceil)\ge\binom nk$, $e=e^{\min}(V,\mathbf 1_{\Lambda_k})$; so $e\ge\frac2k(\frac n{kM^{1/k}}-k\log_2n-2)-3$. Direct from S0052 with a depth-attaining basis; no pointwise closure, no shell needed.
3. **Cor 10.2 at layer $k$ (S0621).** $M\le n^{2+\epsilon}$, $T\le n^{1-2/k-\epsilon'}$, $\epsilon'>\epsilon/k$: $MD_k(T)\le(2k)^kn^{\epsilon-k\epsilon'}N$; depth forced $>\frac2k(T+1-a_N)-3\ge\frac1kn^{1-2/k-\epsilon'}$. Shell cost $D_{k-1}(n)\le(2k)^kN/n$. Empty range at $k=2$.
4. **(W) at layer $k$ (S0625)** and **$A_{01}$ law (S0626):** $A_{01}(M)\le CM^\theta$ gives $\chi(D^n_k)\ge\min\{(n/(10k^2\log_2n))^k,(n/(k^2C))^{k/(1+k\theta)}\}$; superquadratic iff $\theta<\frac12-\frac1k$, explicit $\epsilon<\frac{k-2-2k\theta}{1+k\theta}$ (at $k=5$: $\theta<3/10$, matching S0587/S0111).
5. **Every $\theta<1/2$ (S0628):** the law gives $\chi(T^{\otimes m})\ge m^\alpha$ for all $\alpha<1/\theta$, using $k>2/(1-2\theta)$; subpolynomial law gives superpolynomial $\chi(T^{\otimes m})$.
6. **Dichotomy (S0629, S0630):** if the goal fails, then for every $\delta>0$, $\epsilon\in(0,\frac12]$, $k\ge3$ with $k>(2+\epsilon)/\delta$, at **infinitely many** $n$ every rank-attaining span of $\mathbf 1_{\Lambda_k}$ has $\dim<(4n)^{2+\epsilon}$ and $e^{\min}\ge n^{1-\delta}$; one diagonal sequence with dim $n^{2+o(1)}$, depth $n^{1-o(1)}$; and $\limsup\log A_{01}(M)/\log M\ge\frac12$. One-way only.
7. **Qubit form (S0631 question, S0632 reduction):** $a_{\max}\le n^{1-\delta}$ at $\dim\le(4n)^{2+\epsilon}$ gives $\chi(D^n_k)\ge n^{2+\epsilon}$ for $k>(2+\epsilon)/\delta$, hence the goal.
8. **Log form (S0633):** $A_{01}(M)\le C\log_2M+C'$ gives $\chi(D^n_k)\ge(n/(kc_k\log_2n))^k$, $c_k=2+\frac k2(Ck+C'+5)$, every $k$: $\chi(T^{\otimes m})=m^{\omega(1)}$.
9. **Two-parameter (S0634):** $e^{\min}\le Cn^a(\dim V)^b$ with $a+2b<1$ suffices ($T$-exponent up to $(1-a)/b$). A linear bound $a_{\max}\le Cn$ gives nothing; the qubit-only form ($b=0$) is false for $a_{\max}$ (sieve towers, $V_4^{\otimes m}$: linear depth at exponential dimension), open for $e^{\min}$ of $0/1$ targets.

Constants: rate $\frac2k$, offset $a_N-1$, additive $-3$, count $(2k)^k$, forced depth $\approx\frac2{k^2}nM^{-1/k}$.

For the dichotomy: the universal route lives or dies on depth at **polynomial** dimension; sign chains (routes 02, 03) are the deciding test, and route 07 may target S0624 at any single $k$ with $e^{\min}(\mathbf 1_{\Lambda_k})\le n^{1-\delta}$, $k>2/\delta$.

Referee checks: (i) 04 Thm 4.2 at general $k$, in particular Lemma 4.1's valuation count and the threshold $a_N-1+\frac k2(e+3)$ (S0052 card states $\log_2N+\dots$, either suffices); (ii) the existence of a basis attaining $e^{\min}(V,t)$ and that all its coefficients, not only high ones, have $v\ge-e$; (iii) the elementary bounds $D_k(T)\le(T+1)^k$, $\binom nk\ge(n/k)^k$, $T_e+1\le\max(10k\log_2n,kCM^\theta)$; (iv) quantifiers in S0629/S0630 (infinitely many $n$; same $n$ for all $k$; monotonicity of $\chi(T^{\otimes m})$).
