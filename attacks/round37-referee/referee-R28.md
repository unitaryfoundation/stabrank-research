# Referee R28 (round 37)

Date 2026-10-31. Cards: S3705, S3780, S3827, S3830, S3833, S3847. Each verdict was reached before reading the card's History or any referee file.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3705 | Correct | yes | $\widetilde W_A\cap\mathbb F_2^{I_A}$ is a flat containing the hyperplane Odd, so it is Odd or everything, decided by $0$; $\tilde\iota(\mathbb F_2^{I_A})$ is the stated subcube. |
| S3780 | Correct | yes | Sign ratio, kernel and trace expansion check; a Pauli fixing $\mathcal C_i$ lies in $H_i$ by Pauli independence; $|G_1\cap G_2|\ge2^n/(d_1d_2)$ gives $2d_1d_2$. |
| S3827 | Correct | yes | S3825 identity, S2721(3) at $s_1=0$ and S2561(2) at $r=3$ sum to the bound; I rederived the $r=3$ bound by information set and packing. |
| S3830 | Correct | yes | Double count over $\mathcal N_3$, S2700(1) where $0\in A_T$, S2700(2) otherwise, $P_b=N_2^{\mathrm{odd}}$, $s_b=s_1$. Both identities rederived by hand. |
| S3833 | Correct | yes | Sum is $(\frac1{32}+o(1))n^3$ against $\frac14\binom n3\sim\frac{n^3}{24}$; $T_1\ge T_2\ge T_*=O(\log n)$ for large $n$; S3832 gives the Hilbert bound. |
| S3847 | Minor | yes | On $W$ the $\tau_l$ are orthogonal, so $f_l=c_l$ has the depth; odd puncture fixed by the unit $2^d-m$. Description cites refuted S2165(3) where S4192(3) is meant. |

## Clauses that stand

No card is below Minor, so every clause of all six stands.

## `uses` corrections

- S3705: none. S3703 and S3360 supply the setting only.
- S3780: S0001 is listed and never invoked (it defines rank and the T state, not codes). Harmless; may be removed.
- S3827: none.
- S3830: none. S2724 fixes the meaning of $H^{(0)}_{\mathrm{deep}}$, reached through S3829.
- S3833: none.
- S3847: S0001 is listed and not invoked directly (S2940 carries it). S0424, which the route cites, is not needed: the direct orthogonality below replaces it, so it rightly stays in `related`.

## Notes

**S3705.** $\tilde\iota$ is an affine isomorphism and $\tilde\iota(e_i)=x_i$, so $\widetilde W_A$ is a flat with $e_i\in\widetilde W_A$ for $i\in I_A$. Intersected with the subspace $\mathbb F_2^{I_A}$ it is a non-empty flat containing $\mathrm{aff}\{e_i\}=\mathrm{Odd}(\mathbb F_2^{I_A})$, of size $2^{s_A-1}$. So it has that size or $2^{s_A}$; the second holds iff it contains an even vector iff it contains $0$ (a flat strictly larger than Odd is everything). $\tilde\iota(0)=\mathbf 1_S$ and $\tilde\iota(\mathbb F_2^{I_A})=\mathbf 1_S+\mathrm{span}(\mathbf 1_{P_i}:i\in I_A)$, of dimension $s_A$ since the petals are disjoint and non-empty. Check: $k=2$, $x_1=110$, $x_2=101$, $A=\{x_1=1\}$ gives the full cube; $A=\{110,101\}$ gives Odd.

**S3780.** Write $W_p=i^{a\cdot u}X^aZ^u$, a tensor of $I,X,Z,Y$. Every $h\in H_i$ is $\pm W_p$ with a unique sign, as $-I\notin H_i$. Commuting Hermitian Paulis give $W_pW_q=\sigma(p,q)W_{p+q}$ with $\sigma=\pm1$; $\sigma^2=1$ makes $\delta_{12}$ a homomorphism. Kernel: $\epsilon_1(p)=\epsilon_2(p)$ iff $\epsilon_1(p)W_p\in H_1\cap H_2$. $\mathrm{Tr}(P_1P_2)=\frac{2^n}{|H_1||H_2|}\sum_p\delta_{12}(p)$ and $\mathrm{Tr}(P_1P_2)=\|P_1P_2\|_F^2$ give the iff. Smallest code: $gP_i=P_i$ forces $gH_i=H_i$, so $g\in H_i$, so $H'\le H_1\cap H_2$ and $\mathcal C'\supseteq\mathcal C_{12}$. $|H_1\cap H_2|=|\ker\delta_{12}|\ge\frac12|G_1\cap G_2|$. Isotropic: $|G_1||G_2|/|G_1\cap G_2|=|G_1+G_2|\le2^n$. Check: $|00\rangle,|11\rangle$ give $\dim\mathcal C_{12}=2$.

**S3827.** For $x\in A\cap\Lambda_3$, $w_{\min}\ge2$ leaves only $|z|=2$ with two classes summing to $b$, or $|z|=3$ in three distinct classes; this is S3825. $N_2^{\mathrm{odd}}\le s_{\max}^2N_2(\bar A)$ with $N_2(\bar A)\le d_{\mathrm{code}}+1$: the $t-1$ differences are independent in $\bar A_0$. For $r=3$: take an information set $I$ of $\bar A_0$. A word of $\bar A$ is determined on $I$, so at most $\binom{d_{\mathrm{code}}}{\le2}$ weight-3 words have $|u|_I|\le2$. Words with support in $I$ pairwise meet in at most one point (distance at least $3$), so a $2$-subset lies in at most one, giving $\frac13\binom{d_{\mathrm{code}}}2$. $D_2=\binom{\cdot}{\le2}$ by S0041. Check: $d_{\mathrm{code}}=1$, $c=1^6$, $u=111000$ gives $N_3=2$, the bound, so the $r=3$ term is tight there.

**S3830.** $x\in Y$ lies in at least $\mu$ flats of $H_{\mathrm{deep}}$, so in $A_T$ for at least $\binom\mu3$ tuples, all in $\mathcal N_3$; hence $\binom\mu3|Y|\le\sum_{T\in\mathcal N_3}|A_T\cap\Lambda_3|$. $T\subseteq H^{(0)}_{\mathrm{deep}}$ gives $0\in A_T$ (S2724), and otherwise $0\notin A_T$. By hand on $b=0$: $j=0,1,2,3$ non-free coordinates give $\binom{s_0}3,0,s_0P,N_3^{\mathrm{odd}}$. On $b\ne0$: $0,\binom{s_0}2s_b,s_0P_b$, and for $j=3$ the patterns $vvv$, $vvw$, $uvw$ give $\binom{s_b}3$, $s_b\sum_{v\ne b}\binom{s_v}2$, $N_3^{\mathrm{odd}}$. $P_b=N_2^{\mathrm{odd}}$ since $P_b$ counts each $\{v,v+b\}$ twice with the factor $\frac12$. On $T\notin\mathcal N_3^{(0)}\cup\mathcal T_3^{(1)}$, $s_1=0$ kills the second bracket. $n<3$ is trivial: $Y=\emptyset$. The route's $s_1\cdot\frac13\binom{s_1-1}2$ equals the card's $\binom{s_1}3$.

**S3833.** $k=3$: $T_*=a_N+11$, $a_N\le3\log_2n$. $D_3(T)=(T^3+5T+6)/6\le(T+3)^3/6$ and $T_1,T_2\to\infty$, so $M\,D_3(T_1)\le\frac{n^3}{48}(1+o(1))$ and $\binom M2D_3(T_2)\le\frac{n^3}{96}(1+o(1))$, using only $|L_{T_1}|,|H^{>T_1}_{\mathrm{deep}}|\le M$. The sum $\frac{n^3}{32}$ is below $\frac14\binom n3\sim\frac{n^3}{24}$, with $n_0$ depending on $\epsilon$ alone. $T_1\ge T_2$ since $\frac12+\frac\epsilon3\ge\frac{2\epsilon}3$. S3832 then gives $h_{E_{\mathrm{ov}}}(3)\ge\binom n3-\frac14\binom n3$. The route's $D_2(n)$ term and other $T_*$ are superseded by S3832.

**S3847.** Convention: $\lambda_l:A_l\to\{0,1\}$ affine (S2103, S2260). On $A_{T,a}$, $\lambda_l-\lambda_{l_1}$ is constant only mod 2: if $a_l\ne a_{l_1}$ then $\lambda_l=1-\lambda_{l_1}$ and $i^{\lambda_l-\lambda_{l_1}}=i(-1)^{\lambda_{l_1}}$, a constant times an affine sign. So the Description's "constant" is loose; its conclusion holds. $B_{q_l}=0$ on $U$ makes each $q_l$ affine on a coset. $W\subseteq\beta$ has $\mathrm{dir}\,W\le U$, so on $W$ the ratios are $\mu_4$ constants times affine signs, and non-proportional means orthogonal: $\sum_{x\in W}\overline{\tau_l}\tau_{l'}=2^d\delta_{ll'}$, $d=\lceil\log_2m\rceil$. On $\Omega_T^\circ$, $t_{\mathrm{deep}}=\sum_{l\in T}c_l\tau_l$. Unpunctured: $c_l=2^{-d}\sum_{x\in W}\overline{\tau_l(x)}t_{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}-2d}R$ by S2240(1); take $f_l=c_l$.
Punctured at $x_*$, with $\widehat y=\sum_{l\in T}c_l\tau_l$ on $W$ and $r_{l}=\sum_{x\in W\setminus x_*}\overline{\tau_{l}(x)}\widehat y(x)\in\varpi^{-e_{\mathrm{sh}}}R$: $2^dc_{l}=r_{l}+\overline{\tau_{l}(x_*)}\widehat y(x_*)$, so $(2^d-m)\widehat y(x_*)=\sum_{l\in T}\tau_{l}(x_*)r_{l}$. $2^d-m$ is odd, so $\widehat y(x_*)\in\varpi^{-e_{\mathrm{sh}}}R$ and $c_l$ has the same depth. This is S4192(3) scaled by $\varpi^{e_{\mathrm{sh}}}$. Repair for the Minor: read S2165(3) in the Description as S4192(3), which is in `uses`. The route's proof rests on S0424 and S2165; the argument above needs neither.

## Flags outside the batch

- S2940 (sealed) leaves the range of $\lambda_l$ implicit; S3847 and its users need $\lambda_l\in\{0,1\}$ affine as in S2103. With an integer-sum $\lambda$, $i^{\lambda}$ on an even-weight flat has a non-affine sign and $B_{q_l}$ isotropy would not suffice.
- S3360 writes $\tau_l=\kappa_li^{q_l}$ with $q_l$ $\mathbb Z_4$-valued; S2940 and S2103 write $\kappa_li^{\lambda_l}(-1)^{q_l}$. The same symbol $q_l$ names different objects across those cards.
