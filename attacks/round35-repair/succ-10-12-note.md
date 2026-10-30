# Round 35, agent succ-10-12: proofs for S3750-S3752 and counterexamples

Throughout $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $\varpi^2=2i$, so $2=-i\varpi^2$ and $i-1=i\varpi$.

## 1. Four-branch lock (S3750)

Setting of S3750: $T=\{l_1,l_2,l_3\}\subseteq H_{\mathrm{deep}}$, $e_{l_1}=e_{l_2}=e_1>e_3=e_{l_3}\ge e_{\mathrm{sh}}+3$, $\delta=e_1-e_3$, and $c_{l_j}=\varpi^{-e_{l_j}}u_j$ with $u_j\equiv1\pmod{\varpi^3R}$ for all three $j$. Fix $\zeta\in\mu_4$ with $\Omega_{T,\zeta}\ne\emptyset$ and put $c_{12}:=c_{l_1}+\zeta c_{l_2}$.

Step 0. At $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ the only active deep pieces are those of $T$, so S2240(1) gives $g(x):=\sum_jc_{l_j}\tau_{l_j}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. On $\Omega_{T,\zeta}$, with $\rho(x):=\overline{\tau_{l_1}(x)}\tau_{l_3}(x)\in\mu_4$,
$$c_{12}+c_{l_3}\rho(x)\in\varpi^{-e_{\mathrm{sh}}}R.\tag{1.1}$$

Step 1 (the value of $\zeta$). Multiply (1.1) by $\varpi^{e_1}$. Since $e_1-e_{\mathrm{sh}}\ge\delta+3\ge3$,
$$1+\zeta+\varpi^\delta\rho(x)\equiv0\pmod{\varpi^3R}.$$
The valuations are $v_\varpi(1+\zeta)=\infty,2,1,1$ for $\zeta=-1,1,i,-i$. Since $\rho(x)$ is a unit, $\delta\ge3$ forces $\zeta=-1$, $\delta=2$ forces $v_\varpi(1+\zeta)=2$, so $\zeta=1$, and $\delta=1$ forces $v_\varpi(1+\zeta)=1$, so $\zeta=\pm i$.

Step 2 (the third phase). Multiply (1.1) by $\varpi^{e_3}$. Since $e_3-e_{\mathrm{sh}}\ge3$ and $\varpi^{e_3}c_{l_3}=u_3\equiv1$,
$$\varpi^{e_3}c_{12}\equiv-\rho(x)\pmod{\varpi^3R}.$$
So $\varpi^{e_3}c_{12}\in R^\times$. By S2342(1) the reduction $\mu_4\to(R/\varpi^3R)^\times$ is a bijection, so there is a unique $\eta\in\mu_4$ with $\eta\equiv-\varpi^{e_3}c_{12}$, and $\rho(x)=\eta$ at every $x\in\Omega_{T,\zeta}$. The element $\eta$ is computed from $c_{l_1},c_{l_2},\zeta,e_3$ alone. The shell $e_3$ is fixed by $(c_{l_1},c_{l_2},\zeta)$: it is $e_1-1$ or $e_1-2$ for $\zeta\ne-1$, and $-v_\varpi(c_{l_1}-c_{l_2})$ for $\zeta=-1$, since then $v_\varpi(c_{12})=-e_3$.

Step 3 (the coefficient). Substituting $\tau_{l_1}=\bar\eta\tau_{l_3}$, $g(x)=(c_{l_3}+\bar\eta c_{12})\tau_{l_3}(x)$. Since $\tau_{l_3}(x)$ is a unit of $R$ and $g(x)\in\varpi^{-e_{\mathrm{sh}}}R$, $\tilde c:=c_{l_3}+\bar\eta c_{12}\in\varpi^{-e_{\mathrm{sh}}}R$. $\square$

Remarks. The argument uses only S2240(1) and S2342(1), not S2401, S2641 or S3080. All three pieces must be normalized: R14's example $(c_3,\tau_3)\to(-c_3,-\tau_3)$ flips $\eta$ for an unnormalized third piece. This is route 40 Thm 2.1 with the explicit table of $\eta$ replaced by its definition. The sealed table in S3081(2) is what R14 refutes.

## 2. Hull RREF layer bounds (S3752)

Setting of S3751, S3752. $k'=k-r_1\ge1$, $s:=s_{\max}^{(k)}(A)$, $d=\dim A^{(k)}$, $\mathrm{proj}_P:\widetilde A\to\mathbb F_2^P$ an affine bijection, $|P|=d$.

Slice bounds. Injectivity of $z\mapsto\mathrm{supp}(z)\cap P$ on $\widetilde A$ gives $m_w\le\binom dw$. If $0\in\widetilde A$, the point with empty trace on $P$ is $0\notin\Lambda_{k'}$, so $m_0\le1-\mathbf 1_{0\in\widetilde A}$.

Joint incidence. Count pairs $(S,z)$ with $S\in\binom P{k'-1}$, $z\in\widetilde A\cap\Lambda_{k'}$, $S\subseteq\mathrm{supp}(z)$. A point $z$ with $|\mathrm{supp}(z)\cap P|=k'$ lies in $k'$ pairs, with $k'-1$ in one pair, otherwise in none. Each $S$ lies in $|\mathrm{Ext}_{\widetilde A}(S)|\le s$ pairs by S3751. So $m_{k'-1}+k'm_{k'}=\sum_S|\mathrm{Ext}_{\widetilde A}(S)|\le s\binom d{k'-1}$.

Clause 2. Add $(k'-1)m_{k'-1}\le(k'-1)\binom d{k'-1}$ to the joint incidence and divide by $k'$: $m_{k'-1}+m_{k'}\le(1+\frac{s-1}{k'})\binom d{k'-1}$. For $k'\ge2$ add $\sum_{w\le k'-2}m_w\le D_{k'-2}(d)-\mathbf 1_{0\in\widetilde A}$. For $k'=1$: all points of $\widetilde A$ have odd weight by S2820(2), so $0\notin\widetilde A$ and the joint incidence alone gives $m_0+m_1\le s$.

Clause 3. If $r_1=0$ this is clause 2. If $r_1\ge1$, S2820(3) gives $|A\cap\Lambda_k|\le D_{k-1}(d)$ directly. $\square$

The chain "$b\le c$" of S3141(2) is false (R17); clauses 2 and 3 here are the two true outer bounds.

## 3. Counterexamples recorded for the report

All decompositions below are exact, with $c_l$ in canonical form $\varpi^{-e_l}(1+\varpi^3r_l)$. $n$ is large, $k\le T_*<n-1$, $e_{\mathrm{sh}}=2$. Point pieces are dimension-0 flats, so they lie in $L$.

E1, against S3461(2) and S3462(1) (parity at $\delta=1$):
$$\mathbf 1_{\Lambda_k}=\sum_{y\in\Lambda_k}\mathbf 1_{\{y\}}+\varpi^{-4}\cdot1+\varpi^{-4}\,i^{x_1}+\varpi^{-3}\cdot(-1)+\varpi^{-3}\,i\,\mathbf 1_{\{x_1=0\}}.$$
On $x_1=1$: $\varpi^{-4}(1+i)-\varpi^{-3}=0$. On $x_1=0$: $2\varpi^{-4}+(i-1)\varpi^{-3}=-i\varpi^{-2}+i\varpi^{-2}=0$. Here $U_{\le T_*}=\Lambda_k$, $H_{\mathrm{deep}}$ is the four big pieces, $T=\{1,2,3\}$ has $e=(4,4,3)$, $\delta=1$, $C_T^{\mathrm{deep}}=\{x_1=1\}$, and on it $\tilde\lambda_{l_2}\oplus\tilde\lambda_{l_1}=x_1=1$, not $0$.

E2, against S3462(3) (S2953(2) scaled from R09):
$$\mathbf 1_{\Lambda_k}=\sum_{y\in\Lambda_k}\mathbf 1_{\{y\}}+\varpi^{-5}+\varpi^{-5}(-1)^{x_1}+\varpi^{-3}\,i\,\mathbf 1_{\{x_1=0\}}.$$
On $x_1=1$: $0$. On $x_1=0$: $2\varpi^{-5}+i\varpi^{-3}=-i\varpi^{-3}+i\varpi^{-3}=0$. $e=(5,5,3)$, $c_{l_1}-c_{l_2}=0$ so $l_1\equiv_{\mathrm{sh}}l_2$, third piece deep and shallower, yet the 3-cell $\{x_1=0\}\setminus\Lambda_k$ is non-empty.

E3, against S3461(2) ($\delta\in\{1,2\}$ on all active deep 3-cells; scaled from R14's S3083 example):
$$\mathbf 1_{\Lambda_k}=\varpi^{-8}\cdot1+\varpi^{-8}(1+\varpi^3-\varpi^8)\cdot(-1)+\varpi^{-5}\cdot1-\sum_{y\notin\Lambda_k}\mathbf 1_{\{y\}}.$$
The first three terms sum to the constant $1$ on $\mathbb F_2^n$. $e=(8,8,5)$, $\delta=3$, $U_{\le T_*}=\mathbb F_2^n\setminus\Lambda_k$, cell $=\Lambda_k\ne\emptyset$.

E4, against S3140(3) second bullet even with "even" deleted (adds to R17). $k=3$, $A=\mathbb F_2^{\{a,b\}}\times\{1110,1101,1011,1000\}$. No weight-2 point in $A_{\mathrm{red}}$, so the second bullet applies with $s_0=2$. $A\cap\Lambda_3=\{(00,1110),(00,1101),(00,1011),(11,1000)\}$, and the sum of these four points is $(11,0000)$, so $e_a+e_b\in\mathrm{dir}(A^{(3)})$: $a,b$ are one hull swap class of size 2, not two singletons. The singleton split holds for $s_0\ge3$ only. No card uses S3140(3), so no successor carries it.
