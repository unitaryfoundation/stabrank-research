# Round 36 Z5 note: proofs behind S4121-S4124

Agent Z5, 2026-10-30. Everything not proved here is in the route or referee file named on the card. Notation is the card's. $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $\varpi^2=2i$.

Two facts are used throughout. (F1) For $\zeta\in\mu_4$: $v_\varpi(1+\zeta)\in\{1,2,\infty\}$, with $1+\zeta\in\varpi^2R$ iff $\zeta=\pm1$, and $1+\zeta\in\varpi^3R$ iff $\zeta=-1$. (F2) For $l\in H$ normalized, $\varpi^{e}c_l\equiv\varpi^{e-e_l}\pmod{\varpi^3R}$ whenever $e\ge e_l$.

## S4121 {#s4121}

Clause 1. Theorem 4.2 of `attacks/round24-k5/04-slack.md` (S0052, with the threshold noted in S0620) applies with $e=2$, resp. $e=0$: every high piece has valuation at least $-e$, and $T_*\ge T(e)\ge a_N-1+\frac k2(e+3)$. It gives $\Lambda_k\setminus U\subseteq\mathrm{cl}_k(U)$, hence $\Lambda_k\subseteq\mathrm{cl}_k(U)$, and $N\le h_U(k)\le|L|D_k(T_*)$.

Clause 2. S3906 gives $D_k(T(2))\le(1+T(2))^k=O_k((\log n)^k)$, and $\binom nk=\Omega_k(n^k)$. The rest is the contrapositive of clause 1 and $M\ge|L|$.

Clause 3. Put $g_l:=\varpi^2c_l\in R$, $l\in T$. At $x\in C_T^H\setminus U_{\le T_*}$ only pieces of $T$ are active, so $\sum_{l\in T}g_l\tau_l(x)=\varpi^2\mathbf 1_{\Lambda_k}(x)$.

The additive group of $R/\varpi^3R$ is $\mathbb Z_4\cdot1\oplus\mathbb Z_2\cdot\varpi$, since $2\equiv\varpi^2\not\equiv0$, $4\equiv0$ and $2\varpi\equiv0$. Let $a:R/\varpi^3R\to\mathbb Z_4$ be the first coordinate; it is additive. From $i=\varpi-1$: $a(1)=1$, $a(-1)=-1$, $a(i)=-1$, $a(-i)=1$. So for $\tau=i^{\lambda}(-1)^{q}$:
$$a(\tau)=1-2(\lambda\oplus q),\qquad a(\varpi\tau)=2\lambda,\qquad a(\varpi^2\tau)=2.$$
Each $g_l$ is $0$ or $\omega_l\varpi^{m_l}$ modulo $\varpi^3R$, with $\omega_l\in\mu_4$ and $m_l\in\{0,1,2\}$ (S2342(1)). The constant $\omega_l\kappa_l$ changes $\lambda_l$ by a constant and $q_l$ by an affine function of $\lambda_l$. Hence $a(g_l\tau_l(x))=C_l-2b_l(x)$ with $C_l\in\mathbb Z_4$ constant and $b_l$ an $\mathbb F_2$-affine combination of $1,\lambda_l,q_l$. Applying $a$ to the identity gives $2\mathbf 1_{\Lambda_k}(x)=C-2\sum_lb_l(x)$ in $\mathbb Z_4$, where $C=\sum_lC_l$. If the cell off $U_{\le T_*}$ is empty there is nothing to prove. Otherwise $C$ is even, and $P_T:=C/2+\sum_lb_l$ works. $\blacksquare$

## S4122 {#s4122}

Only (3b) differs from route Theorem 4.2. Let $x\in(C_T^{\ge e_1-2}\cup C_T^{\mathrm{deep}})\setminus U_{\le T_*}$. Every active piece of $H$ outside $T$ has depth at most $e_1-3$: in the first case by definition, in the second because it lies in $H_{\mathrm{sh}}$ and $e_{\mathrm{sh}}\le e_1-3$. Multiply $\sum_{l\in H}c_l\tau_l(x)=\mathbf 1_{\Lambda_k}(x)$ by $\varpi^{e_1}$, with $e_1\ge3$, and use (F2):
$$\tau_{l_1}(x)+\tau_{l_2}(x)+\varpi^\delta\big(\tau_{l_3}(x)+\tau_{l_4}(x)\big)\equiv0\pmod{\varpi^3R}.$$
Since $\tau_{l_3}+\tau_{l_4}\in\varpi R$ and $\delta\ge2$, the third term vanishes, and (F1) gives $\tau_{l_2}(x)=-\tau_{l_1}(x)$.

Now let $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ and $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$. By S2240(1), $\sum_jc_{l_j}\tau_{l_j}(x)\in\varpi^{-e_{\mathrm{sh}}}R$, and $c_{l_1}\tau_{l_1}(x)+c_{l_2}\tau_{l_2}(x)=(c_{l_1}-c_{l_2})\tau_{l_1}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. So $c_{l_3}\tau_{l_3}(x)+c_{l_4}\tau_{l_4}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Multiply by $\varpi^{e_3}$ with $e_3\ge e_{\mathrm{sh}}+3$: $\tau_{l_3}(x)+\tau_{l_4}(x)\equiv0\pmod{\varpi^3R}$, so $\tau_{l_4}(x)=-\tau_{l_3}(x)$ by (F1), and then $(c_{l_3}-c_{l_4})\tau_{l_3}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. $\blacksquare$

The hypothesis $T_{\mathrm{deep}}(x)=T$ is what S2683 dropped: on $C_T^{\ge e_1-2}$ a piece of depth $e_3-1$ may survive in the last step.

## S4123 {#s4123}

Clause 1, first two bullets, and clause 2: route 20 Theorem 6.1, proof of (1), (2). The density $|A_{123}\setminus Q_{123}(+1)|\ge2^{d-2}$ is direct: if $\ell_{12}|_{A_{123}}$ is non-constant, at least half of $A_{123}$ has $\ell_{12}=1$; if $\ell_{12}\equiv1$, all of it; if $\ell_{12}\equiv0$, then $\tau_{l_2}/\tau_{l_1}=(-1)^{f}$ with $f\not\equiv0$ of degree at most $2$, and Reed-Muller applies.

Clause 1, third bullet. Put $d:=\dim A_{123}$, $D:=\max(T_*,d_4'(T))$. Since $d_4'\ge d_4$, the second bullet gives $\ell_{12}\equiv1$ on $A_{123}$. Here $e_1=e_3+1\ge e_{\mathrm{sh}}+3$, so S2681(4), third bullet, gives $P:=\hat q_{12}+\ell_{13}=0$ on $C_T^{\ge e_1-2}\setminus U_{\le T_*}$. Hence
$$\mathrm{supp}\,P\subseteq(A_{123}\cap U_{\le T_*})\cup\bigcup_{l_4\in H_{\ge e_1-2}\setminus T}(A_{123}\cap A_{l_4}),$$
of size at most $(M-3)2^{D}<2^{D+\lceil\log_2M\rceil}$. If $P\not\equiv0$, Reed-Muller gives $|\mathrm{supp}\,P|\ge2^{d-2}\ge2^{D+\lceil\log_2M\rceil}$, a contradiction. So $\hat q_{12}\equiv\ell_{13}$. With $\ell_{12}\equiv1$ one has $\tilde\lambda_{l_2}-\tilde\lambda_{l_1}=1-2\tilde\lambda_{l_1}$ in $\mathbb Z$, so $\tau_{l_2}/\tau_{l_1}=i(-1)^{\hat q_{12}}=i(-1)^{\ell_{13}}$ on $A_{123}$. The exponent is affine, so $r_{12}(A_{123})=0$. $\blacksquare$

Clause 3. Under the dimension hypothesis, $A_{123}\subseteq H_{12}^{\mathrm{odd}}$ at $\delta=1$, by clause 1, and $A_{123}\subseteq Q_{12}(+1)$ at $\delta=2$, by clause 2. Both are disjoint from $Q_{12}(-1)$, so $A_{123}\ne A_{12}$. For the last sentence: let the 2-cell be non-empty and let $l_3\in H_{\ge e_{\mathrm{sh}}+2}\setminus\{l_1,l_2\}$ have non-empty deep 3-cell. S2400(1) excludes $e_3\ge e_1$, by the odd number of leaders. So $e_1>e_3\ge e_{\mathrm{sh}}+2$, hence $e_1\ge e_{\mathrm{sh}}+3$, and S2342(2) gives $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$. Then S2682(2b) excludes $\delta\ge3$. $\blacksquare$

## S4124 {#s4124}

Clause 1. Let $x\in W$. By S2240(1), $g(x):=\sum_{r=1}^3c_{l_r}\tau_{l_r}(x)\in\varpi^{-e_{\mathrm{sh}}}R$, since $T_{\mathrm{deep}}(x)=T$. Also $e_1\ge e_{\mathrm{sh}}+2$, so multiplying by $\varpi^{e_1}$ and using (F2) gives $\tau_{l_1}(x)+\tau_{l_2}(x)+\varpi^\delta\tau_{l_3}(x)\equiv0\pmod{\varpi^2R}$. At $\delta=1$: $\tau_{l_1}+\tau_{l_2}\notin\varpi^2R$, so $\tau_{l_2}/\tau_{l_1}=\pm i$ by (F1). At $\delta\ge2$: $\tau_{l_1}+\tau_{l_2}\in\varpi^2R$, so $\tau_{l_2}/\tau_{l_1}=\pm1$. Thus $\tilde\lambda_{l_1}\oplus\tilde\lambda_{l_2}=b$ at every point of $W$.

For bits with $\lambda'=\lambda\oplus s$, one has $\lambda'-\lambda=s(1-2\lambda)$ in $\mathbb Z$, so $i^{\lambda'-\lambda}=i^{s}(-1)^{s\lambda}$. With $s=b$ and $s=L_3$ this gives the two displays. The degrees are clear, $L_3$ being affine. On $W_a$, $L_3$ is constant, so the ratios lie in $\{\pm i^b\}$ and $\{\pm i^a\}$. $W_a$ is the fibre of an affine function on $W$.

Clause 2. On $C_T^H\setminus U_{\le T_*}$ only $T$ is active, so $g=\mathbf 1_{\Lambda_k}$ on $W$. By clause 1, $g=\tau_{l_1}\cdot G(\hat q_{12},L_3,\hat q_{13})$ on $W$, with
$$G(u,a,v):=c_{l_1}+c_{l_2}i^b(-1)^u+c_{l_3}i^a(-1)^v,\qquad(u,a,v)\in\mathbb F_2^3.$$
Since $\tau_{l_1}$ is a unit, $P_T^{\ne0}=B(\hat q_{12},L_3,\hat q_{13})$ for the Boolean function $B=\mathbf 1[G\ne0]$ on $\mathbb F_2^3$. A monomial $u^{\alpha}a^{\beta}v^{\gamma}$ becomes a polynomial of degree at most $2+1+2=5$.

Clause 3. If $W\cap\Lambda_k\ne\emptyset$, then $P_T^{\ne0}\not\equiv0$, so Reed-Muller gives $|W\cap\Lambda_k|\ge2^{d_0-5}$. S0065 Lemma 2.1 gives $|W\cap\Lambda_k|\le D_k(d_0)$. This contradicts $2^{d_0-5}>D_k(d_0)$. Ranges: $D_3(14)=470<2^9$, $D_3(13)=378>2^8$, $D_5(20)=21700<2^{15}$, $D_5(19)=16664>2^{14}$, and $D_k(d+1)\le2D_k(d)$ makes the condition monotone in $d_0$. $\blacksquare$
