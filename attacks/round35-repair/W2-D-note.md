# W2-D note: proofs for the successors of routes 33 and 34

Date 2026-10-30. Agent W2-D, round 35. Cards in `attacks/round35-repair/cards-W2-D/`. Sections are cited from the cards as `W2-D-note.md#sec-N`. Everything not proved here is in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (route 33) or `attacks/round31-argon/34-singleton-pinning-downward-cascade.md` (route 34).

## 0. Conventions {#sec-0}

- $D_k(d)=\sum_{j\le k}\binom dj$ throughout, as in S0041, S0065, S2420. This is $h_F(k)$ for a $d$-flat $F$ (the dimension of $\mathrm{RM}(k,F)$) and it is the bound in S0047, S0052, S0620. $h_E(k)$ is the Hilbert function of S0047, subadditive under union.
- Route 33 sections 4 and 7 use a different function, $\sum_j\binom k{2j}\binom{T-k+j}j$, taken from S2345 and called the exact flat-slice maximum of S2140. It is no slice bound and no capacity. For $F=\mathbb F_2^T\times\{0\}$ one has $|F\cap\Lambda_k|=\binom Tk$, and $h_F(k)=D_k(T)$. At $k=3$, $T=6$: $20>13=3T-5$. S2140 classifies flats contained in a layer; it states no such bound. So every fixed-$k$ rate of route 33 section 7 loses log factors: the exponent of $\log n$ is $k/s$ for an $M^s$ budget, not $\lfloor k/2\rfloor/s$. R09 checked those rates against the sealed $D_k$; this point was flagged by R08 only.
- $a_N=\lceil\log_2\binom nk\rceil$. The symbols $a_2,a_3$ of route 33 section 7 stand for this number (R08, R09).
- $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ is the full cell, as in S2940, not its in-layer part. Exception sets are subsets of $\mathbb F_2^n$. Both matter for the S0052 pairing (R11, section on S3000).
- $s_{\mathbb R}(\rho)=0,2,2,4,4,6,8,10$ for $\rho=1,\dots,8$: S2100(ii) for $\rho\le6$, S2260(b) for $\rho=7$, S2221(1) for $\rho=8$.

## 1. Corrected telescoping web (S3840) {#sec-1}

The route's Theorem 2.2 is right once the ceiling is right. The sealed S2942 sets $\bar e_{\mathrm{acell}}=6$ at $\mu_0\in\{7,8\}$, which only holds in the S2902/S2904/S2905 regime (R08). S3840 takes the ceiling as a parameter and isolates the one property the proof uses.

**Hypothesis (R).** For $3\le m\le\mu_0$ and $(T,a)\in\mathcal H_m$ there are $f_{l,T,a}\in\varpi^{-e_*}R$ ($l\in T$) with $\sum_{l\in T}f_{l,T,a}\tau_l=t_{\mathrm{deep}}$ on $\Omega_{T,a}^\circ$.

**(R) at $\bar e=s_{\mathbb R}(\mu_0)$.** By S2940(4), on $A_{T,a}$ one has $\tau_l=\eta_l\tau_{l_1}(-1)^{\tilde q_l}$ with $\eta_l\in\mu_4$ constant. Let $N$ be the real sign matrix $((-1)^{\tilde q_l(x)})_{x\in\Omega_{T,a}^\circ,\,l\in T}$, of rank $\rho\le m$, and $J\subseteq T$ a set of $\rho$ independent columns. The vector $\overline{\tau_{l_1}}\,t_{\mathrm{deep}}$ on $\Omega_{T,a}^\circ$ lies in the $\mathbb Q(i)$-column span of $N$ (take $c_l\eta_l$) and in $\varpi^{-e_{\mathrm{sh}}}R$ entrywise by S2240(1). So it is $N_Jz$ with $\varpi^{e_{\mathrm{sh}}+s_{\mathbb R}(\rho)}z\in R^J$. Put $f_l=\bar\eta_lz_l$ on $J$ and $0$ off $J$. Only the rows present are used, so punctures do no harm. This is the step S2462(2) records on a single flat; here $s_{\mathbb R}(\rho)\le s_{\mathbb R}(\mu_0)$ by the table.

**Clauses 1, 2.** As route Theorem 2.2. Closure of $\varpi^{-e_*}R$ under addition gives clause 1 once $\bar e\ge2$, since $\tilde c_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ (S2343(2) or S2952(1)). Clause 2 is the case analysis of the route, read with the full cell. Only (R) and $t_{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ are used. The value of $\bar e$ enters only through $e_*$ and $T_*$.

**Clause 3.** Let $E'$ be the exception set and $G$ the web. Then $\mathbf 1_{\Lambda_k}=G+\sum_{x\in E'}(\mathbf 1_{\Lambda_k}-G)(x)\,\mathbf 1_{\{x\}}$ is an exact decomposition: pieces of dimension above $T_*$ have valuation $\ge-e_*$, and the point pieces have dimension $0\le T_*$, with union inside $E'$. S0052 (threshold as in S0620) gives $\Lambda_k\setminus E'\subseteq\mathrm{cl}_k(E')$, so $\binom nk\le h_{E'}(k)$, and subadditivity finishes. Pieces of $G$ with coefficient $0$ are dropped.

No ceiling at $\mu_0\in\{7,8\}$ below $8$, $10$ is claimed without (R).

## 2. Downward induction (S3843) {#sec-2}

Let $d:=\dim F>d^{\mathrm{par}}_{\mathrm{cut}}(m)$ and suppose all punctures have dimension $\le d^{\mathrm{par}}_{\mathrm{cut}}(m+1)$. Write $D=d^{\mathrm{par}}_{\mathrm{cut}}$.

- First size hypothesis of S3842: $D(m)\ge T_*+2(m-1)+\lceil\log_2M\rceil+2\ge T_*+2(m-1)+\lceil\log_2(4|L|)\rceil$.
- Second size hypothesis. Put $d_0:=D(2)+1$. By $D(j)\ge D(m)\ge T_*+2(m-1)$ for $j\le m\le\mu_0$ we have $d_0\ge T_*+2(m-1)$. If $d\le d_0$: $D_k(d)\le D_k(d_0)<2^{T_*-2}\le2^{d-2(m-1)-2}$. If $d>d_0$: $D_k(d+1)\le2D_k(d)$ gives $D_k(d)\le2^{d-d_0}D_k(d_0)<2^{d-d_0+T_*-2}\le2^{d-2(m-1)-2}$.
- S3842 then gives $l$ with $\mathrm{codim}_F(F\cap A_l)\le2(m-1)+\lceil\log_2M\rceil+1$, so $\dim(F\cap A_l)\ge D(m)+1-(2(m-1)+\lceil\log_2M\rceil+1)=D(m+1)+2>D(m+1)$, a contradiction.

The closed form: $\sum_{j=m}^{\mu_0}2(j-1)=(\mu_0-m+1)(\mu_0+m-2)$.

## 3. Zero-residual exemption (S3846, and the union forms) {#sec-3}

**Pointwise formula.** Let $x\notin U_{\le T_*}\cup\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$, $T_0:=T_{\mathrm{deep}}(x)$, $m_0:=|T_0|\ge3$, $a_0:=\Lambda_{T_0}^{\mathrm{rel}}(x)$. By S2940(3) a correction $\tilde h_{S,b}$ is non-zero at $x$ only if $S\subseteq T_0$ and $b=a_0|_S$. For $S\subsetneq T_0$ one has $|S|<\mu_0$, so its support is $A_{S,b}\ni x$. Hence, by the definition of $\widehat c$,
$$G(x)=t^H_{\mathrm{sh}}(x)+\sum_{l\in T_0}\widehat c_{l,T_0,a_0}\tau_l(x)+\mathbf 1_{(T_0,a_0)\in\mathcal H_{m_0}}\sum_{l\in T_0}(f_{l,T_0,a_0}-\widehat c_{l,T_0,a_0})\tau_l(x).$$
So $G(x)=\mathbf 1_{\Lambda_k}(x)$ if $(T_0,a_0)$ is high (the route's Case 2) or a zero-residual low fibre. This holds at every $x$, on and off the layer.

**S3846.** Put $E':=U_{\le T_*}\cup\bigcup_j\bigcup\mathcal P_j\cup\bigcup_m\bigcup\mathcal J_m\cup E$. Take $x\notin E'$. If $m_0\le2$, S2343(1) or S2952(1) applies, since no correction reaches $x$ (S2940(1)). If $m_0\ge3$ and $(T_0,a_0)$ is a non-zero-residual low fibre, then either some $S\subset T_0$ has $\dim A_S\le d_{|S|}^*$, and then $x\in A_{T_0}\subseteq A_S\subseteq\bigcup\mathcal P_{|S|}$ (S3844), or $(T_0,a_0)$ is pure jump and $x\in\bigcup\mathcal J_{m_0}$. Both contradict $x\notin E'$. So $G=\mathbf 1_{\Lambda_k}$ off $E'$. The exact decomposition of section 1 and S0052 give $\binom nk\le h_{E'}(k)$. Subadditivity and $h_F(k)=D_k(\dim F)$ (S0047, S0041) give the inequality.

**Union forms.** The same argument with exception set $Y\cup Z$, where $Y$ is any union of counted flats and $Z$ covers the rest, gives $\binom nk\le\sum_{F\in Y}D_k(\dim F)+h_Z(k)$. This is what S3850, S3851, S3853 use.

**Zero-residual examples.** If no $(S,a|_S)$, $S\subset T$, lies in any $\mathcal H_j$, then $\widehat c_{l,T,a}=\tilde c_l$, and with $\tilde c$ from S2952 the fibres of S2952(2)-(3) and of S3848 satisfy $\sum_{l\in T}\tilde c_l\tau_l=\sum_{l\in T}c_l\tau_l=t_{\mathrm{deep}}$ on the fibre. The no-sub-fibre condition is automatic for Type (4) (S2344(2)) and for Type (2+2) with $\delta\ge3$ (S2682(2) for $\{l_1,l_2,l_j\}$, S2344(1) for $\{l_1,l_3,l_4\}$), and is a real condition at $\delta=2$ (R09).

## 4. Domino absorption and extinction (S3848, S3849) {#sec-4}

Write $c_{l_j}=\varpi^{-e_j}u_j$ with $u_j\equiv1\pmod{\varpi^3}$ (S2342(1)), $\tau_j:=\tau_{l_j}(x)$, $x\in\Omega_T^\circ$. By S2240(1), $\sum_{l\in T}c_l\tau_l(x)=t_{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Two facts: $\tau+\tau'\in\varpi R$ for $\tau,\tau'\in\mu_4$; and for $\tau,\tau'\in\mu_4$, $\tau+\tau'\in\varpi^3R$ iff $\tau'=-\tau$ (S2342(1), the four units are distinct mod $\varpi^3$).

**Tier step.** Suppose tiers $1,\dots,j-1$ have pair sum in $\varpi^{-e_{\mathrm{sh}}}R$. Subtract them and multiply by $\varpi^{e_{2j}}$:
$$u_{2j-1}\tau_{2j-1}+u_{2j}\tau_{2j}+\sum_{i>2j}\varpi^{e_{2j}-e_i}u_i\tau_i\in\varpi^{e_{2j}-e_{\mathrm{sh}}}R.$$
- In S3848 with $j\le m-1$: the lower terms come in equal-depth pairs with $e_{2j}-e_i\ge\delta_j\ge2$, so each pair is in $\varpi^{\delta_j+1}R\subseteq\varpi^3R$. And $e_{2j}\ge e_{\mathrm{sh}}+3$ because the gaps sum to at least $2$ above $e_{2m}\ge e_{\mathrm{sh}}+1$. So $\tau_{2j-1}+\tau_{2j}\in\varpi^3R$ and $\tau_{2j}=-\tau_{2j-1}$. Then the pair sum is $(c_{2j-1}-c_{2j})\tau_{2j-1}\in\varpi^{-e_{\mathrm{sh}}}R$ by $l_{2j-1}\equiv_{\mathrm{sh}}l_{2j}$, and the induction continues.
- This is where the route's reduction mod $\varpi^{-e_{2j}+2}R$ falls short: mod $\varpi^2$ it only gives $\tau_{2j}=\pm\tau_{2j-1}$.

**S3848.** After tiers $1,\dots,m-1$ the bottom pair sum is in $\varpi^{-e_{\mathrm{sh}}}R$, clause 2. If $e_{2m}\ge e_{\mathrm{sh}}+3$, multiply by $\varpi^{e_{2m}}$: $\tau_{2m-1}+\tau_{2m}\in\varpi^3R$, so anti-aligned, and $(c_{2m-1}-c_{2m})\tau_{2m-1}\in\varpi^{-e_{\mathrm{sh}}}R$ gives $l_{2m-1}\equiv_{\mathrm{sh}}l_{2m}$. Clause 3: for $j\le m-1$, and for $j=m$ when $e_{2m}\ge e_{\mathrm{sh}}+3$, S2952(1) gives $\tilde c_{2j-1}-\tilde c_{2j}=c_{2j-1}-c_{2j}$, so $\tilde c_{2j-1}\tau_{2j-1}+\tilde c_{2j}\tau_{2j}=c_{2j-1}\tau_{2j-1}+c_{2j}\tau_{2j}$. If $e_{2m}\le e_{\mathrm{sh}}+2$ then $\tilde c=c$ on the bottom pair by definition. Summing, $\sum_{l\in T}\tilde c_l\tau_l(x)=\sum_{l\in T}c_l\tau_l(x)$, and since $x\in\Omega_T^\circ$ the web at $x$ is $t^H_{\mathrm{sh}}(x)+\sum_{l\in T}\tilde c_l\tau_l(x)=\mathbf 1_{\Lambda_k}(x)$.

**S3849.** Suppose $x\in\Omega_T^\circ$. All pairs have depth $\ge e_{\mathrm{sh}}+4$ (bottom gap $\ge3$ above $e_{2m+1}\ge e_{\mathrm{sh}}+1$). For $j\le m-1$ the tier step applies; the terms of $B$ are in $\varpi^{e_{2j}-e_{2m+1}}R\subseteq\varpi^3R$. For $j=m$ the terms of $B$ are in $\varpi^3R$ because the bottom gap is $\ge3$, so $\tau_{2m}=-\tau_{2m-1}$, and the pair sum is in $\varpi^{-e_{\mathrm{sh}}}R$ by $l_{2m-1}\equiv_{\mathrm{sh}}l_{2m}$. Subtracting all pairs, $\sum_{l\in B}c_l\tau_l(x)\in\varpi^{-e_{\mathrm{sh}}}R$. But this sum has exact valuation $-e_{2m+1}<-e_{\mathrm{sh}}$: one piece, or two pieces with $e_{2m+1}>e_{2m+2}$. Contradiction. At bottom gap $2$ the step fails: $\tau_{2m-1}+\tau_{2m}+\varpi^2\tau_{2m+1}\equiv0\pmod{\varpi^3}$ means $\tau_{2m-1}+\tau_{2m}$ has valuation exactly $2$, so $\tau_{2m}=+\tau_{2m-1}$.

## 5. Fixed-$k$ arithmetic (S3850 to S3853) {#sec-5}

Cutoffs at $e_{\mathrm{sh}}=0$: $\mu_0=3$, $\bar e=2$: $\lceil5k/2\rceil=8,13,18$ for $k=3,5,7$. $\mu_0=4$, $\bar e=4$: $\lceil7k/2\rceil=11,18,25$. So $T_*=a_N+7,a_N+12,a_N+17$ and $a_N+10,a_N+17,a_N+24$, all $O_k(\log n)$. Throughout, $D_k(T)=\Theta_k(T^k)$ for $T\to\infty$ and $\binom nk=\Theta_k(n^k)$.

**3-cell fibres.** A realized 3-cell has $e_1=e_2>e_3$, and S2401(2)-(4) confines $\overline{\tau_{l_1}}\tau_{l_2}$ on $\Omega_T^\circ$ to $\{\pm\zeta\}$ or $\{\pm i\zeta\}$ with $\zeta$ fixed, in each of the three regimes $\delta\ge3$, $\delta=2$, $\delta=1$. So $\lambda_{l_1}-\lambda_{l_2}$ is constant mod 2 on $\Omega_T^\circ$, and at most $2$ elements of $W_T\cong\mathbb F_2^2$ are active.

**S3850.** Union form of section 3 with $Y=U_{\le T_*}\cup\bigcup\mathcal P_2$, $Z=X$: $\binom n5\le|L|D_5(T_*)+|\mathcal P_2|D_5(d_2^*)+h_X(5)$. With $|L|\le M$, $|\mathcal P_2|\le\binom M2$, $D_5(T_*)\le D_5(d_2^*)$ and the hypothesis, $(M+\binom M2)D_5(d_2^*)\ge\delta\binom n5$. If $d_2^*=O(\log n)$ then $M^2(\log n)^5\gg_\delta n^5$.

**S3851.** Section 3 with $Y=U_{\le T_*}$, $Z=X$. Every point of $\mathbb F_2^n\setminus(U_{\le T_*}\cup X)$ has $G=\mathbf 1_{\Lambda_k}$ by the pointwise formula, directly, with no ancestor flats. So $\binom nk\le|L|D_k(T_*)+h_X(k)$.

**S3852.** S3840(3) at $\mu_0=3$, with $|\mathcal F|\le2\binom{|H_{\mathrm{deep}}|}3$. Then $(M+2\binom M3)D_7(T_*)\ge\delta\binom n7$ and $M^3(\log n)^7\gg_\delta n^7$.

**S3853.** Let $Y$ be the union of $U_{\le T_*}$, of $A_S$ over triples with $\dim A_S\le d_3^*$, of the at most two low hulls of each other triple, and of $\bigcup\mathcal J$. Take $x\notin Y\cup E$. If $m_0\le2$ the web is exact. If $m_0=3$ and $(T_0,a_0)$ is low, then $x$ lies in $A_{T_0}$ or in a low hull of $T_0$, so in $Y$; if high, exact. If $m_0=4$: high or zero-residual, exact; otherwise a 3-subset with $\dim A_S\le d_3^*$ gives $x\in A_S$, and if no such subset exists, $x\in\bigcup\mathcal J$. So $G=\mathbf 1_{\Lambda_7}$ off $Y\cup E$, and each triple contributes at most $2D_7(d_3^*)$.

## 6. Kernel Kraft laws (S3854 to S3856) {#sec-6}

**Support lower bound.** Let $F$ be a flat, $S$ a set of pieces with $F\subseteq A_S$, and $g:=\sum_{l\in S}c_l\tau_l$ with $c_l\in\mathbb C$, $g\not\equiv0$ on $F$. Then $|\mathrm{supp}_F(g)|\ge2^{\dim F-b^*(S,F)}$.
- $|S|=1$: $g$ is nowhere zero.
- $|S|\ge3$: S2620(3) and S2303(2) (the latter for any complex combination of $\rho$ phases).
- $|S|=2$: S2781(3) is sealed for $\mathbb Q(i)$; for complex $c_l$ use R10's repair. The zero locus is a level set of $\overline{\tau_{l_1}}\tau_{l_2}=\kappa i^\lambda(-1)^q$. If $\lambda$ varies it lies in a hyperplane, and if $\lambda$ is constant it is a level of a quadratic form with non-empty complement. Either way the non-zero set has density $\ge\frac14$.

**S3854.** R10 confirmed route 34 Theorem 2.1(1). $g_T^H(x_0)=1$ by S2621(1). For $y\in E_0$ off $x_0$, $U_{\le T_*}$ and all $A_{l'}$, $l'\in H\setminus T$: $y\in C_T^H\setminus U_{\le T_*}$ and $y\notin\Lambda_k$ by S2761(2), so $g_T^H(y)=0$. S2960(3) removes the non-refining $l'$. Count with $|E_0\cap U_{\le T_*}|\le|L|2^{\min(d_0,T_*)}$ and $|E_0\cap A_{l'}|=2^{d_0-c_{E_0}(A_{l'})}$.

**S3855.** S2761(3) with $H'=H$ gives $E_{T'}\cap\Lambda_k=\emptyset$. Let $y\in E_{T'}$ lie off $U_{\le T_*}$ and off every $A_{l''}$, $l''\in H\setminus T'$. Then $y\in C_{T'}^H\setminus U_{\le T_*}$, and S2621(1) gives $g_{T'}^H(y)=\mathbf 1_{\Lambda_k}(y)=0$. This is the support inclusion. The Kraft line follows from the support lower bound on $E_{T'}$. No use of $\mathrm{Ref}_H$ is made, so R10's counterexamples do not apply.

**S3856.** The cluster identities are additivity on $E_{T''}\subseteq E_{T'}$. Apply the support lower bound to $g_{T''\setminus T'}$ on $E_{T''}$ and the support inclusion of S3855 with $T''$ in place of $T'$. If $T''\setminus T'=\{l''\}$ then $g_{T''}^H=c_{l''}\tau_{l''}\ne0$ everywhere on $E_{T''}$, while $g_{T''}^H=0$ on the pure cell by S3855, so the pure cell is empty.

**Effect on S2962.** Branch (ii) of its parenthetical is R10's induction, and with S3855 it reads: the support on $E_{T'}$ has size at most $(|L|+|H\setminus T'|)2^{d^{\mathrm{SL-RM}}_{\mathrm{cut}}(m+1)}$. So $\dim E_{T'}\le d^{\mathrm{SL-RM}}_{\mathrm{cut}}(m)-1$, with the hypotheses as sealed.
