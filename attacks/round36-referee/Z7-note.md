# Z7 note: proofs for the round 36 successors

Agent Z7, id block S4140-S4149. Only what is not already in a repository file. Notation of the cards. $U:=U_{\le T_*}$.

## S4140 {#s4140}

**Clause 1 (N10).** Set $\rho=\rho_T(F)$. By S2303(2) on $F\cong\mathbb F_2^{d'}$, with $g_T^H(x_0)=1$, the support of $g_T^H|_F$ has density at least $2^{-12\sqrt{\rho\log_2(2\rho)}}$. It lies in $(F\cap\Lambda_k)\cup\big(F\cap(\bigcup_{S_{\mathrm{high}}}B_l\cup U)\big)$, and the second set has at most half that density. So $D_k(d')2^{-d'}\ge\frac12 2^{-12\sqrt{\rho\log_2(2\rho)}}$ by S4090(1). With $D_k(d')\le2d'^k$ for $d'\ge2k$ this is the first display.

Suppose $Z\ge0$. Since $d'\le\dim A_T$, the first display gives $12\sqrt{\rho\log_2(2\rho)}\ge Z$, that is $\rho\log_2(2\rho)\ge Z^2/144$. If $\rho<Z^2/(288\log_2\dim A_T)$, then, as $0\le Z\le\dim A_T$ and $\log_2\dim A_T\ge1$, we get $2\rho<(\dim A_T)^2$, so $\log_2(2\rho)<2\log_2\dim A_T$ and $\rho\log_2(2\rho)<Z^2/144$. Contradiction.

**Clause 2, the common count.** Let $m=|T|$, $d=\dim A_T$, $D:=d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m+1)\ge T_*$. For $d\ge d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m)+1$ we have $d\ge D+\lceil b^*(m)\rceil+\lceil\log_2M\rceil+2$, so $M2^D\le2^{d-\lceil b^*(m)\rceil-2}$. Let $\mathcal W$ be the web, $H_{\mathrm{deep}}$ in (a), $H$ in (b). If $T$ is flat-closed in $\mathcal W$ and $l\in\mathcal W\setminus T$ with $A_T\cap A_l\ne\emptyset$, then $A_T\cap A_l=A_{T'}$ for the closure $T'$ of $T\cup\{l\}$, and $T'\supsetneq T$. Hence, with the superset hypothesis, the set $W_T:=(A_T\cap U)\cup\bigcup_{l\in\mathcal W\setminus T}(A_T\cap A_l)$ has $|W_T|\le|L|2^{T_*}+|\mathcal W\setminus T|2^D<M2^D\le2^{d-\lceil b^*(m)\rceil-2}$. In (b), a closure that misses $A_T\setminus U$ lies inside $U$ and adds nothing to the union.

**(a).** Let $P:=\mathbf 1_{g\notin\varpi^{-e_{\mathrm{sh}}}R}$ on $A_T$, $g=\sum_{l\in T}c_l\tau_l$. Off $W_T$ the deep active set is $T$, so $g=t_{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ by S2240(1). Thus $\mathrm{supp}\,P\subseteq W_T$. Suppose $P\not\equiv0$.
- $m=1$: $g$ has constant valuation, so $P\equiv1$ and $|\mathrm{supp}\,P|=2^d$. Contradiction.
- $3\le m\le130$: here $\lceil b^*(m)\rceil=3(m-1)$, since $3(m-1)\le12\sqrt{m\log_2(2m)}$ for these $m$ (at $m=130$: $387<387.5$; at $m=131$: $390>389.3$). S2781(2) gives $|\mathrm{supp}\,P|\ge2^{d-3(m-1)}$. Contradiction.
- $m=2$: let $\zeta=\overline{\tau_{l_1}}\tau_{l_2}$ on $A_T$. If $e_1\ne e_2$ then $g$ has valuation $-\max(e_1,e_2)<-e_{\mathrm{sh}}$ everywhere, so $P\equiv1$. If $e_1=e_2=e$, then $P(x)=0$ iff $u_1+u_2\zeta(x)\in\varpi^{e-e_{\mathrm{sh}}}R$. At $e=e_{\mathrm{sh}}+1$ always, so $P\equiv0$. At $e=e_{\mathrm{sh}}+2$ this is one value of the affine bit $\tilde\lambda$, so the zero set of $P$ is empty, a hyperplane, or $A_T$. At $e\ge e_{\mathrm{sh}}+3$ the zero set lies in one atom (S2242(2)), of density $1$ or at most $\frac34$ (S2341(1)). In every case $P\not\equiv0$ gives $|\mathrm{supp}\,P|\ge2^{d-2}$. Contradiction with $|W_T|<2^{d-4}$.

**(b).** Suppose $g_T^H\not\equiv0$ on $A_T$. Then $|\mathrm{supp}\,g_T^H|\ge2^{d-b^*(m)}$: at $m=1$ it is nowhere zero; at $m=2$ it is nowhere zero or S2781(3) applies; at $m\ge3$ use S2781(2) and S2303(2) with $s=m$. Off $W_T$ the high active set is $T$, so $g_T^H=\mathbf 1_{\Lambda_k}$ there, and $\mathrm{supp}\,g_T^H\subseteq(A_T\cap\Lambda_k)\cup W_T$. Since $d\ge d^+_{\mathrm{SL-RM}}(m,k)$ and the inequality defining $d^+$ persists upward ($D_k(d+1)\le2D_k(d)$), S4090(1) gives $|A_T\cap\Lambda_k|\le D_k(d)<2^{d-b^*(m)-1}$. So $|\mathrm{supp}\,g_T^H|<2^{d-b^*(m)-1}+2^{d-b^*(m)-2}$, a contradiction. Then $g_T^H\equiv0$, and on $C_T^H\setminus U$ it equals $\mathbf 1_{\Lambda_k}$, so the cell misses $\Lambda_k$.

The hypothesis on $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$ of the root appears nowhere above.

## S4141 {#s4141}

Clauses 1 and 2 are route 25 Theorem 5.1(1),(2), checked by N10, with S3800 ($E=C_T^H\setminus U$, $G=A_l$) for the codimension and S4080(1) for the profile.

**Clause 3.** Put $\Psi:=(\tilde\lambda_{12},\tilde q_{12}\oplus\mathbf 1_{e_1-e_3=1}\tilde\lambda_{13})$ and let $\Psi^*$ be $(1,0)$, $(0,0)$, $(0,1)$ at gap $1$, $2$, $\ge3$. Let $S:=\{x\in F:\Psi(x)=\Psi^*\}$. Then $|S|\le\frac34|F|$. If the first coordinate is non-constant on $F$ then $|S|\le\frac12|F|$; if it is constant, then either $S=\emptyset$ or the second coordinate is a non-constant polynomial of degree at most $2$ (S2781(1)) and misses any given value on at least $\frac14|F|$ points.

(a) If $e_1\ge e_{\mathrm{sh}}+3$ then $\varpi^{e_1}t_{\mathrm{deep}}(x)\in\varpi^3R$ at every $x\in C_T^{\mathrm{deep}}\setminus U$ by S2240(1), so clause 2 gives $\Psi=\Psi^*$ there. A point of $F\setminus S$ is therefore not in $C_T^{\mathrm{deep}}\setminus U$; it lies in $A_{123}$, so it is in $U$ or in a fourth deep piece.

(b) Let $e_{\mathrm{sh}}=0$ and $x\in F\setminus(U\cup\mathrm{Ov}_4(H)\cup\Lambda_k)$. The high active set at $x$ is $T$, so $x\in C_T^{\mathrm{deep}}\setminus U$ and $t_{\mathrm{deep}}(x)=g_T^H(x)=\mathbf 1_{\Lambda_k}(x)=0$. Clause 2 gives $\Psi(x)=\Psi^*$. So $F\setminus S\subseteq U\cup\mathrm{Ov}_4(H)\cup\Lambda_k$, and $|F\cap\Lambda_k|\le D_k(\dim F)$ by S4090(1).

## S4143 {#s4143}

Fix $x\in\Delta_3\setminus\mathrm{Ov}_4(H_{\mathrm{deep}})$. Since $x\in\mathrm{Ov}_3(H_{\ge3})$ and the deep active set at $x$ has exactly three pieces, that set is $T\subseteq H_{\ge3}$, and $T$ is also the active set in $H_{\ge m}$ for every $m\le e_3$.

**Clause 1.** $e_1=e_2>e_3$ is S4080(1), and $e_3\ge3$ because $T\subseteq H_{\ge3}$. If $\delta\ge3$ then $e_1\ge6$. Then:
- If $c_{l_1}-c_{l_2}\in\varpi^{-2}R$, S2682(2) at $e_{\mathrm{sh}}=2$ empties $C_T^{\ge3}\setminus U$, which holds $x$. So $\delta\in\{1,2\}$.
- Let $\{l_1,l_2\}$ be an edge of $\widehat\Gamma_2^{\mathrm{deep}}$ at cutoff $2$, and $e_3\in\{3,4\}$. By S4080(2) at $e_{\mathrm{sh}}=2$, normalized, $\tau_{l_2}(x)=-\tau_{l_1}(x)$. Here $l_3$ lies in no component, and $l_1,l_2$ lie in one component, so the discrepancy of S2880(2) vanishes at $x$. So $x\notin\Delta_3$.
- Let $\{l_1,l_2\}$ be an edge and $e_3\ge5$. A 2-cell edge gives $c_{l_1}-c_{l_2}\in\varpi^{-2}R$, the first bullet. A Regime-A edge with third piece $l'$, $e_{l'}\in\{3,4\}$, gives $(c_{l_1}-c_{l_2})\tau_{l_1}=t_{\mathrm{deep}}-c_{l'}\tau_{l'}\in\varpi^{-4}R$ at a point of that 3-cell. Since $e_1\ge8$, S2682(2) at $e_{\mathrm{sh}}=4$ empties $C_T^{\ge5}\setminus U$, which holds $x$.

**Clause 2.** S2682(2) at $e_{\mathrm{sh}}=0$: the cell is non-empty and disjoint from $Q_{12}(-1)$.

**Clause 3.** $e_1\ge4$ at $\delta=1$ and $e_1\ge5$ at $\delta=2$. S2681(1),(4) give the confinement at $\delta=1$, S2681(2),(3) the even part (it is empty if $\ell_{12}\equiv1$ on $A_{123}$). S2682(1), (1a), (1b) give $\delta=2$. Each cell $C^{\ge e_1-j}$ contains $C_T^{\mathrm{deep}}$.

**Clause 4.** S4153 applies, with $E=e_1\ge4\ge e_{\mathrm{sh}}+3$. If $c:=\mathrm{codim}_{A_{12}}(A_{123})<r_{12}$, its alternative 1 fails, so alternative 2 gives at least $\frac18|A_{123}|$ points of $\mathrm{Ov}_4(H_{\mathrm{deep}})$ off $\Lambda_k\cup U$.

**Clause 5.** S2820(2),(3), S2821(2),(3), with the hypothesis $A_{123}\cap\Lambda_k\ne\emptyset$.

**Clause 6.** Put $d=d^{(k)}(A_{123})$, $D=d_4^{\mathrm{hull}}$. If $d<k+7$ there is nothing to prove. Otherwise $Q=P_T^{\ne0}|_{A_{123}^{(k)}}$ is non-zero of degree at most $6$ (S2621(1)), and S2824 gives a flat $F_+\subseteq A_{123}^{(k)}$ of dimension $d-k-1$, disjoint from $\Lambda_k$, with at least $2^{d-k-7}$ points where $g_T^H\ne0$. Each such point lies in $U$ or in some $A_{T\cup\{l'\}}\cap A_{123}^{(k)}$, so their number is below $M2^{D}$. Hence $d\le D+k+7+\lceil\log_2M\rceil$, which implies the sealed bound.

**Clause 7.** No disjoint pair: S4151(1), Case 1, branch (D). With a disjoint pair: S2840(3) for the translation, where the excluded points have support in $\mathrm{supp}(x_1)\sqcup\mathrm{supp}(x_2)$; the image lies in $F_T^{(k)}$ because an odd sum of points of $E_T$ does. The count is S2841(3) for $E=E_T$. Avoidance is S4156(1) with $m=3$, $A_T=A_{123}$, $\mathcal I=L\cup(H_{\mathrm{deep}}\setminus T)$; the points of $E_T$ lie in the punctured cell of that family, and a 3-sunflower sum or a translate $x_1+x_2+x$ is a 3-point sum.

## S4144 {#s4144}

**Clause 1.** Put $d=d^{(k)}(A_T)$. $Q=P_T^{\ne0}|_{A_T^{(k)}}$ has degree $r\le3(m-1)$ by S2621(1), and $Q(x_0)=1$. S2824(2) gives the flat, with at least $2^X$ points where $g_T^H\ne0$, $X:=d-k-3m+2$. Under the second hypothesis $X\ge T_*+2+\lceil\log_2M\rceil$, so $|L|2^{T_*}\le2^{X-2}$. The flat misses $\Lambda_k$, so at least $\frac342^X$ of these points lie in pieces of $H\setminus T$ (N10), and one piece holds at least $\frac342^X/M$ of them. Hence $\dim(A_{T\cup\{l'\}}\cap A_T^{(k)})\ge X-1-\lceil\log_2M\rceil$.

**Clause 2.** S2761(1),(2).

**Clause 3.** S4042 gives the target and $\mathrm{cl}_{\mathrm{fc}}(T)=F_{\mathrm{full}}(\mathcal Q_T)$. Weights $0,1,2$ are below $k$. For $q=c_0+\sum_ra_rx_r+2\sum_{r<s}b_{rs}x_rx_s$ the shells give $c_0=q(0)$, $a_r=q(e_r)-q(0)$ and $2b_{rs}=q(e_r+e_s)-q(e_r)-q(e_s)+q(0)$; S2740 has the same expansion.
