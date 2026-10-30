# Round 35, W2-C: proofs for the successor cards

Only proofs that no route file holds. Throughout $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $v=v_\varpi$.

## Conventions

$h_E(k)$ is the Hilbert function of S0047: the dimension of the polynomials of degree $\le k$ restricted to $E$. Facts used:
- (a) $h_{E\cup E'}(k)\le h_E(k)+h_{E'}(k)$, and $h_E(k)\le|E|$.
- (b) $|E\cap\Lambda_k|\le h_E(k)$. The gap can be large: see `referee-R16.md` on S3104.
- (c) For a flat $F$, $h_F(k)=D_k(\dim F)$ with $D_k(d)=\binom d{\le k}$ (S0047, S0740). This is not the slice maximum of S2140.

## S3820

Fix $x$ in the cell. S2240(1) gives $c_{l_1}\tau_{l_1}(x)+c_{l_2}\tau_{l_2}(x)+c_{l_3}\tau_{l_3}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Multiply by $\varpi^e\bar\tau_{l_1}(x)$:
$$u_1+u_2\zeta_{12}(x)+\varpi^\Delta u_3\zeta_{13}(x)\in\varpi^{e-e_{\mathrm{sh}}}R\subseteq\varpi^3R.$$
Valuations of $u_1+u_2\zeta$, $\zeta\in\mu_4$. By definition $v(u_1+u_2\zeta_0)\ge3$. Next $u_1-u_2\zeta_0=(u_1+u_2\zeta_0)-2u_2\zeta_0$ has valuation exactly $2$, and $u_1\pm iu_2\zeta_0=(u_1+u_2\zeta_0)+u_2\zeta_0(\pm i-1)$ has valuation exactly $1$.

- $\Delta=1$: $\varpi u_3\zeta_{13}(x)$ has valuation $1$, so $v(u_1+u_2\zeta_{12}(x))=1$ and $\zeta_{12}(x)\in\{\pm i\zeta_0\}$.
- $\Delta=2$: $\varpi^2u_3\zeta_{13}(x)$ has valuation $2$, so $v(u_1+u_2\zeta_{12}(x))=2$ and $\zeta_{12}(x)=-\zeta_0$.
- $\Delta\ge3$: $v(u_1+u_2\zeta_{12}(x))\ge3$ and $\zeta_{12}(x)=\zeta_0$. $\blacksquare$

The slip in route 16 Lemma 2.1: it wrote $-\varpi u_3\zeta_{13}\equiv\varpi^2$ or $0\pmod{\varpi^2}$; that element has valuation exactly $1$. The bullets $\Delta=2,3$ of the route are correct.

## S3821

$Q\subseteq A_l$. By S2240(2), every $x\in Q\setminus U_{\le T_*}$ lies in some $A_{l'}$, $l'\in H_{\mathrm{deep}}\setminus\{l\}$. So $2^{\dim Q}-|Q\cap U_{\le T_*}|\le\sum_{l'}|Q\cap A_{l'}|$. Now $|Q\cap U_{\le T_*}|\le|L|2^{T_*}$. Divide by $2^{\dim Q}$. $\blacksquare$

## S3822

Write $\bar\tau_{l_1}\tau_{l_2}=i^{\lambda}(-1)^{q}$ on $A_{12}$ with $\lambda$ affine and $q$ of degree $\le2$ (notation of S2242(3)), and $\zeta_{12}=i^{b}(-1)^{c}$, $b\in\{0,1\}$. Let $B:=Q\setminus Q_{12}(\zeta_{12})$. Suppose the ratio is not identically $\zeta_{12}$ on $Q$, i.e. $B\ne\emptyset$.

$|B|\ge\frac14|Q|$:
- If $\lambda|_Q$ is non-constant, then $B\supseteq\{\lambda\ne b\}\cap Q$ has density $\frac12$.
- If $\lambda|_Q\equiv b+1$, then $B=Q$.
- If $\lambda|_Q\equiv b$, then $B=\{q\ne c\}\cap Q$ is the support of a non-zero polynomial of degree $\le2$ on $Q$, of density $\ge\frac14$ by Reed-Muller distance.

By S2242(3), $B\subseteq U_{\le T_*}\cup\bigcup_{l_3}A_{l_3}$ with $l_3\in H_{\mathrm{deep}}\setminus\{l_1,l_2\}$. So $\frac14 2^{\dim Q}-|L|2^{T_*}\le\sum_{l_3}|Q\cap A_{l_3}|$. Divide by $2^{\dim Q}$. $\blacksquare$

Why S2706 fails. Its second bullets kept the term $\binom{s}{k}2^{-s}$, which the cover does not need, and then asserted a lower bound $\frac1{16}$. The route's $\binom{s_0}k\le2^{s_0}/16$ is false at $s_0=2k+3$. Counterexample to the sealed chain (`referee-R05.md`), rechecked here: $k=3$, $n=9$, $T_*=6$, $e_{\mathrm{sh}}=18$, $g=\mathbf 1_{\Lambda_3}-\mathbf 1_{\{0\}}$, $q=x_2x_3$, $c=2^{-11}$,
$$\mathbf 1_{\Lambda_3}=\mathbf 1_{\{0\}}+\sum_S\hat g(S)(-1)^{S\cdot x}+c(-1)^q+c(-1)^{q+x_1}-2c(-1)^q\mathbf 1_{x_1=0}.$$
The last three terms sum to $0$. Fourier coefficients have $v\ge-18$. The last three pieces have depths $22,22,20$. So $L=\{\{0\}\}$ and $T=\{l_1,l_2\}$ has $A_T=\mathbb F_2^9$, $s_0=9$, non-empty 2-cell $\{x_1=1\}$, ratio $(-1)^{x_1}$. The sealed middle term is $\frac14-\frac{84+64}{512}=-\frac5{128}<\frac1{16}$. The Kraft sum itself is $\frac12$.

## S3828

Put $\sigma=s_{\max}(A)$, $s_0=s_0(A)$, $Q=n-s_0$, $N_2=N_2^{\mathrm{odd}}(A)=P_b(A)$, $N_3=N_3^{\mathrm{odd}}(A)$. Since $0\notin A$, $b\ne0$, so $Q\ge1$ and $\sigma\ge1$.

$N_2$ counts coordinate pairs $\{i,j\}\subseteq[n]\setminus C_0(A)$ with $Me_i+Me_j=b$, and $N_3$ counts triples of coordinates in three distinct non-zero classes with column sum $b$. A pair inside such a triple has column sum $b+Me_k\ne b$, so it is not counted by $N_2$. A pair lies in at most $\sigma$ such triples: the third class is determined. Counting pairs,
$$3N_3\le\sigma\Big(\binom Q2-N_2\Big).$$
Also $N_2\le\frac\sigma2Q$ (S2721(3)). Hence $s_0N_2+N_3\le\frac\sigma3\binom Q2+(s_0-\frac\sigma3)N_2$.

- If $s_0\le\sigma/3$: the bound is at most $\frac\sigma3\binom n2\le\frac38\sigma\binom n2$.
- If $s_0>\sigma/3$, so $s_0\ge1$: with $N_2\le\frac\sigma2Q$ and $\sigma\ge1$ the bound is at most $\sigma\big(\frac{s_0Q}2+\frac{Q(Q-2)}6\big)$. With $y=Q-3s_0$,
$$48\Big(\tfrac38\tbinom{Q+s_0}2-\tfrac{s_0Q}2-\tfrac{Q(Q-2)}6\Big)=y^2+7y+12s_0=(y+3)(y+4)+12(s_0-1)\ge0. \ \blacksquare$$

The route's identity is wrong: $9n(n-1)-8(n-s_0)(n+2s_0-1)=(n-4s_0)^2-n-8s_0$, negative near $s_0=n/4$. So the link from $\frac\sigma6(n-s_0)(n+2s_0-1)$ to $\frac38\sigma\binom n2$ is false, and the cap needs the pair count above. The argument is due to `referee-R06.md`; here it is written out, with the last step checked.

## S3831

Normalize by S2342(1): this moves a unit of $\mu_4$ from $c_l$ into $\tau_l$ and changes no flat and no depth, so $L$, $U_{\le T_*}$, $H_{\mathrm{deep}}$ and the terms of S3829 are unchanged. Take S2880(3) at $e_{\mathrm{sh}}=0$, so its threshold is $T_*=a_N-1+\lceil5k/2\rceil$, with cover $E_{\mathrm{ov}}:=E=\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}\supseteq\Delta_3(H_{\mathrm{deep}})$:
$$\binom nk\le|L|D_k(T_*)+h_E(k)\le|L|D_k(T_*)+h_{E_{\mathrm{off}}}(k)+|Y|.$$
The second step is fact (a), as $E=E_{\mathrm{off}}\sqcup Y$. S3829 at $\mu=t=3$ gives $|Y|\le\rho$. With the hypothesis, $\delta\binom nk\le|L|D_k(T_*)$. If $M=\chi(D^n_k)$ then $\chi(D^n_k)\ge|L|$. Finally $T_*=O_k(\log n)$ gives $D_k(T_*)=O_k((\log n)^k)$ (S3100). $\blacksquare$

Why this differs from the sealed clause and from the repair in `referee-R06.md`. That repair reads $h_{\mathrm{Ov}_3\setminus U}(k)=|Y|$ from S2345, whose Statement defines $h$ as a layer count. But the proof of S2345(1) goes from S0052 to "$W_k\subseteq U\cup E$", and S0052 and S0047 give only $\Lambda_k\subseteq\mathrm{cl}_k(U\cup E)$. So what is proved is $N\le h_{U\cup E}(k)$ with Hilbert $h$, and the same goes for S2346. In-layer counts do not bound it: `referee-R11.md` (conditions on S3000) and `referee-R16.md` (S3104) say so, and off-layer points of $E$ must be paid for. Hence the term $h_{E_{\mathrm{off}}}(k)$. For the same reason the low pieces cost $D_k(T_*)=\binom{T_*}{\le k}$, not the slice maximum, and the exponent of $\log n$ is $k$, not $\lfloor k/2\rfloor$.

## S3832

Apply S2243 with threshold $T_1$ ($T_1\ge T_*\ge k$). It gives a web $\widetilde G=\sum_{l\in H_{\mathrm{sh}}}c_l\tau_l\mathbf 1_{A_l}+\sum_P\mathbf 1_{A_P}\tilde g_P$ with $H_{\mathrm{sh}}$ the pieces of dimension $>T_1$ and valuation $\ge-2$, each $\tilde g_P$ a sum of two stabilizer pieces on $A_P$ with coefficients in $\varpi^{-4}R$, and $\widetilde G=\mathbf 1_{\Lambda_k}$ at every point of $\mathbb F_2^n$ off $U_{\le T_1}\cup\mathrm{Ov}_3(H_{\mathrm{deep}}^{>T_1})$.

Let $W$ be $\widetilde G$ without the pairs $P$ with $\dim A_P\le T_2$, and $E:=U^{\mathrm{pair}}_{T_1,T_2}\cup E_{\mathrm{ov}}$. Off $E$ we have $W=\widetilde G=\mathbf 1_{\Lambda_k}$, on and off the layer. So $\rho:=\mathbf 1_{\Lambda_k}-W$ has $\mathrm{supp}\,\rho\subseteq E$, and
$$\mathbf 1_{\Lambda_k}=W+\sum_{x\in\mathrm{supp}\,\rho}\rho(x)\,\mathbf 1_{\{x\}}$$
is an exact decomposition with coefficients in $\mathbb Q(i)$. Its pieces of dimension above $T_*$ are those of $W$, all of dimension $>T_2\ge T_*$ and valuation $\ge-4$. The point pieces have dimension $0$, and S0052 leaves low coefficients free. Since $T_*=a_N+\lceil7k/2\rceil\ge\log_2N+\frac k2(4+3)$, S0052 gives $\Lambda_k\setminus\mathrm{supp}\,\rho\subseteq\mathrm{cl}_k(\mathrm{supp}\,\rho)$, and the closure count of S0047 gives $N\le h_{\mathrm{supp}\,\rho}(k)\le h_E(k)$. By fact (a) and (c),
$$\binom nk\le|L_{T_1}|D_k(T_1)+\binom{|H_{\mathrm{deep}}^{>T_1}|}2D_k(T_2)+h_{E_{\mathrm{ov}}}(k). \ \blacksquare$$

This is the proof of route 14 Theorem 5.1 with $a_N$ corrected. The route's $a_N=\lceil\log_2(M+\binom M2)\rceil$ can be below $\log_2N$, and then S0052 does not apply. The term $D_{k-1}(n)$ of the route is not needed. $E_{\mathrm{ov}}$ must be a cover in $\mathbb F_2^n$, not only on $\Lambda_k$; the proof uses that.

## S3834

Take $E_{\mathrm{hi}}:=E$ in S2705(1), where $h$ is the Hilbert function (`referee-R05.md`, S2705). By fact (a),
$$h_E(3)\le h_{E_{\mathrm{off}}}(3)+|E\cap\Lambda_3|\le h_{E_{\mathrm{off}}}(3)+\sum_{T\in\mathcal T_{\mathrm{cov}}}|A_T\cap\Lambda_3|,$$
and S2700 identifies each $|A_T\cap\Lambda_3|$ with the bracket in the hypothesis. So S2705(1) and the hypothesis give $\binom n3\le|L|D_3(T_*)+(1-\delta)\binom n3$, and $\chi(D^n_3)=M\ge|L|$. Finally $T_*=a_2+7$, and $D_3(a_2+7)=\Theta(\log^3n)$. $\blacksquare$

The sealed S2708 charged only $|A_T\cap\Lambda_3|$ for a cover on $\Lambda_3$, while S2705(1) needs a cover of the off-layer points too. S2422 does not remove them (`referee-R05.md`). The term $h_{E_{\mathrm{off}}}(3)$ pays for them; it vanishes when $E\subseteq\Lambda_3$.
