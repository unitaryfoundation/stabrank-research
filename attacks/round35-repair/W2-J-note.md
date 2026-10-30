# W2-J note: proofs for cards S3970-S3987 not already in route 44

## 0. Conventions {#sec-0}

Notation of S3970, S2880, S3760. $\varpi=1+i$, $R=\mathbb Z_{(2)}[i]$, $v=v_\varpi$. Then $v(2)=2$, $\varpi^{-1}=\frac{1-i}2$, every unit of $R$ is $\equiv1\pmod\varpi$. For $\zeta\in\mu_4$: $1+\zeta=2$ ($\zeta=1$), $0$ ($\zeta=-1$), $1\pm i$ ($\zeta=\pm i$), of valuation $2$, $\infty$, $1$. So for $\tau,\tau'\in\mu_4$:

(F) $\tau+\tau'\in\varpi^3R$ implies $\tau+\tau'=0$.

## 1. Effective basis inside the cell (S3972) {#sec-1}

Let $\rho:=\rho_{\mathrm{eff}}(T,F)$ and let $S\subseteq T$ attain the minimum. Choose $B\subseteq S$ such that $\{\tau_l|_F\}_{l\in B}$ is a basis of $\mathrm{span}\{\tau_l|_F:l\in S\}$. Then $|B|=\rho$ and $g_T^H|_F=\sum_{l\in B}\hat c_l\tau_l|_F$ with unique $\hat c_l$. If $\hat c_{l_0}=0$, then $S':=B\setminus\{l_0\}\subseteq T$ has $g_T^H|_F$ in its span and $\rho_{S'}(F)=\rho-1$, against minimality. So $I_F(T):=B$ works.

If all $c_l\in\mathbb Q(i)$, the matrix $(\tau_l(x))_{x\in F,\,l\in B}$ and the vector $g_T^H|_F$ have entries in $\mathbb Q(i)$, and the matrix has full column rank. Cramer's rule on a nonsingular maximal minor gives $\hat c_l\in\mathbb Q(i)$. $\blacksquare$

## 2. Nested phantom clusters (S3976) {#sec-2}

On $A_{T''}\subseteq A_P$, $g_S^H=g_{T''}^H-g_P^H=0$. So $S$ is a local phantom subcluster on $A_{T''}$ (take $T=T''$, $F=A_{T''}$ in S3970). S3971(2) gives $|S|\ge2$ and $\rho_S(A_{T''})\le|S|-1$.

Parity. Fix $x\in A_{T''}$ and put $e:=e_{\max}(S)$. Multiply $\sum_{l\in S}c_l\tau_l(x)=0$ by $\varpi^e$. Each term with $l\in S_{\max}$ is a unit of $R$, each other term lies in $\varpi R$. Reduce modulo $\varpi$: $|S_{\max}|\equiv0\pmod2$. $\blacksquare$

## 3. Effective rank at most 2 on a subflat (S3977) {#sec-3}

$\rho=1$: $g_T^H|_F=\hat c\,\tau_{l}|_F$ with $\hat c\ne0$ and $|\tau_l|=1$.

$\rho=2$: write $\hat c_j:=\hat c_{T,l_j}$ and $\psi:=\overline{\tau_{l_1}}\tau_{l_2}$ on $F$. By S3972 the two phases are independent, so $\psi$ is non-constant. A zero of $g_T^H$ on $F$ is a point with $\psi(x)=-\hat c_1/\hat c_2$. If this ratio is not in $\mu_4$ there is no zero. Otherwise put $\zeta:=-\hat c_1/\hat c_2$ and write $\psi=\omega\,i^{\lambda}(-1)^q$ as in S2620, with $\lambda$ affine, $\deg q\le2$.

- If $\lambda$ is non-constant on $F$, the set $\{\psi=\zeta\}$ lies in one of the two parallel hyperplanes $\{\lambda=0\},\{\lambda=1\}$, so $|\{\psi\ne\zeta\}|\ge2^{d-1}$.
- If $\lambda$ is constant, then $\psi=\omega'(-1)^q$ with $q$ non-constant, and $\{\psi\ne\zeta\}$ is the support of a polynomial $q\oplus b$ of degree $\le2$, non-zero on $F$ for the relevant $b\in\mathbb F_2$. (If $\zeta\notin\{\pm\omega'\}$ there is no zero.) The Reed-Muller minimum distance gives $2^{d-2}$. $\blacksquare$

The field of the coefficients plays no role. This is the argument of S2781(3).

## 4. Deep pair lock (S3978) {#sec-4}

Let $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$. The active deep indices at $x$ are exactly $T$, so by S3971(3) and the premise of S2342,
$$t_{\mathrm{deep}}(x)=g_T^H(x)=c_{l_1}\tau_{l_1}(x)+c_{l_2}\tau_{l_2}(x)\in\varpi^{-e_{\mathrm{sh}}}R.$$
If $e_{l_1}>e_{l_2}$, the left side has valuation $-e_{l_1}<-e_{\mathrm{sh}}$, as $e_{l_1}\ge e_{\mathrm{sh}}+1$: contradiction, and symmetrically. So $e_{l_1}=e_{l_2}=:e\ge e_{\mathrm{sh}}+3$. Now the computation in the proof of S2342(2) applies verbatim: with $c_{l_j}=\varpi^{-e}(1+\varpi^3r_{l_j})$, multiplying by $\varpi^e$ gives $\tau_{l_1}(x)+\tau_{l_2}(x)\in\varpi^3R$, so the sum is $0$ by (F). Then $(c_{l_1}-c_{l_2})\tau_{l_1}(x)\in\varpi^{-e_{\mathrm{sh}}}R$, and $\tau_{l_1}(x)$ is a unit. $\blacksquare$

## 5. Corrected dimension bound (S3982) {#sec-5}

Facts: $D_k$ is non-decreasing and $D_k(d+1)\le2D_k(d)$, from $D_k(d)=\sum_{j\le k}\binom dj$ and Pascal's rule. From the recursion of S2622(2), $d_{\mathrm{cut}}(m)\ge T_*$ for $1\le m\le\mu_0+1$, and $d_{\mathrm{cut}}(1)-T_*\ge3(|T|-1)$ as $1\le|T|\le\mu_0$. Also $1\le\rho\le|T|$ by S3973, since $T$ is active.

Clause 1. The lower bound is S3980 with $D_{\mathrm{rel}}(T)\le3(\rho-1)$. Let $x\in\mathrm{supp}_{A_T}(P_T^{\in\mu_4})$ with $x\notin\Lambda_k\cup U_{\le T_*}$. If $x\in C_T^H$, then $g_T^H(x)=0$ by S2621(1), so $P_T^{\in\mu_4}(x)=0$, a contradiction. So $x\in A_T\cap A_{l'}=A_{T'_{l'}}$ for some $l'\in H\setminus T$, and that $l'$ is in $\mathcal N_{\mathrm{vis}}(T)$ by definition. Hence the support lies in $(A_T\cap\Lambda_k)\cup(A_T\cap U_{\le T_*})\cup\bigcup_{l'\in\mathcal N_{\mathrm{vis}}(T)}(A_{T'_{l'}}\cap\mathrm{supp})$. Use S2420(1) on the first set.

Clause 2. The second inequality follows from $\rho\le|T|$ and the recursion for $d_{\mathrm{cut}}$. For the first, put $d^+:=d_{\mathrm{cut}}(|T|+1)+3(\rho-1)+\lceil\log_2M\rceil+2$, suppose $d>d^+$, and put $b:=d-3(\rho-1)$. Then $b\ge d_{\mathrm{cut}}(|T|+1)+\lceil\log_2M\rceil+3$.

Claim: $D_k(d)<2^{b-1}$.
- If $d\le d_{\mathrm{cut}}(1)+1$: $D_k(d)\le D_k(d_{\mathrm{cut}}(1)+1)<2^{T_*-2}<2^{b-1}$, as $b\ge T_*+3$.
- If $d>d_{\mathrm{cut}}(1)+1$: $D_k(d)\le2^{d-d_{\mathrm{cut}}(1)-1}D_k(d_{\mathrm{cut}}(1)+1)<2^{d-d_{\mathrm{cut}}(1)+T_*-3}\le2^{d-3(\rho-1)-3}<2^{b-1}$, using $d_{\mathrm{cut}}(1)-T_*\ge3(|T|-1)\ge3(\rho-1)$.

The other terms of clause 1: $|A_T\cap U_{\le T_*}|\le|L|2^{T_*}$ and each visible term is at most $2^{d_{\mathrm{cut}}(|T|+1)}$, with $|L|+|\mathcal N_{\mathrm{vis}}(T)|\le M$ and $T_*\le d_{\mathrm{cut}}(|T|+1)$. Their sum is at most $M2^{d_{\mathrm{cut}}(|T|+1)}\le2^{b-3}$.

So clause 1 gives $2^b\le D_k(d)+2^{b-3}<2^{b-1}+2^{b-3}<2^b$, a contradiction. $\blacksquare$

## 6. Residual core of size two (S3985) {#sec-6}

Let $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$. By S3983, $r_{\mathrm{deep}}(x)=c_{r_1}\tau_{l_1}(x)+c_{r_2}\tau_{l_2}(x)$, with $c_{r_j}:=c_{r_{\mathcal K(l_j)}}$, and $r_{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)-\widetilde G_H(x)\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ by S2880(1). Both depths are at least $e_{\mathrm{sh}}+3$. If they differ, the sum has valuation $-\max\le-(e_{\mathrm{sh}}+3)$, a contradiction. So they are equal, to $e$ say.

Let $e\ge e_{\mathrm{sh}}+5$. As $c_{r_j}=\varpi^{-e}(1+\varpi^3w_j)$ with $w_j\in R$, multiplying by $\varpi^e$ gives
$$\tau_{l_1}(x)+\tau_{l_2}(x)+\varpi^3(w_1\tau_{l_1}(x)+w_2\tau_{l_2}(x))\in\varpi^{e-e_{\mathrm{sh}}-2}R\subseteq\varpi^3R,$$
so $\tau_{l_1}(x)+\tau_{l_2}(x)=0$ by (F). If $\mathcal K(l_1)=\mathcal K(l_2)$, then $c_{r_1}=c_{r_2}$ and $r_{\mathrm{deep}}(x)=0$, that is, $x\notin\Delta_3(H_{\mathrm{deep}})$. $\blacksquare$

At $e=e_{\mathrm{sh}}+4$ the inclusion only gives $v(\tau_{l_1}+\tau_{l_2})\ge2$, which allows $\tau_{l_1}=\tau_{l_2}$: referee R18's example.

## 7. Phantom-reduced layer count (S3986) {#sec-7}

Let $x\in\Lambda_k\setminus U_{\le T_*}$ and $T:=\{l\in H:x\in A_l\}$. The decomposition at $x$ reads $1=\sum_{l\in T}c_l\tau_l(x)$, so $T\ne\emptyset$, $A_T\ne\emptyset$, $x\in C_T^H$, and $T$ is active with $x\in\Omega_T^\circ$. Thus the sets $\Omega_T^\circ$, $T$ active, partition $\Lambda_k\setminus U_{\le T_*}$. By S3971(3), $g_{T_{\mathrm{red}}}^H(x)=g_T^H(x)=1$ for $x\in\Omega_T^\circ$, so $T_{\mathrm{red}}\ne\emptyset$. By S2420(1), $|\Lambda_k\cap U_{\le T_*}|\le\sum_{l\in L}D_k(\dim A_l)\le|L|D_k(T_*)$ and $|\Omega_T^\circ|\le|F_*(T)\cap\Lambda_k|\le D_k(\dim F_*(T))$. Sum over $T$. $\blacksquare$

## 8. Anchor law for an arbitrary expansion (S3987) {#sec-8}

Clause 1. By S3761, for $x\in F_*(T,a)$, $\overline{\tau_{l_1}(x)}\tau_{l_j}(x)=(1-2\hat q_{1j}(x))\zeta_{1j}^*$, with $\hat q_{11}:=0$, $\zeta_{11}^*:=1$. Multiply the expansion by $\overline{\tau_{l_1}(x)}$:
$$\overline{\tau_{l_1}(x)}\,g_T^H(x)=\sum_{j=1}^mb_{l_j}\zeta_{1j}^*-2\Sigma(x).$$
At $x=x_0\in E$: $\hat q_{1j}(x_0)=0$ and $g_T^H(x_0)=1$ by S2621(1), so $\sum_jb_{l_j}\zeta_{1j}^*=\eta_0$.

Clause 2. Multiplication by $\overline{\tau_{l_1}(x)}\in\mu_4$ preserves $\mu_4$ and $R^\times$. First: $\eta_0-2\Sigma\in\mu_4\iff\Sigma\in\frac12(\eta_0-\mu_4)$; the list follows from $\omega=1,-1,i,-i$ in $\frac12(1-\omega)\eta_0$, with $\frac{1-i}2=\varpi^{-1}$, $\frac{1+i}2=i\varpi^{-1}$. Second: as $\eta_0\equiv1\pmod\varpi$, $\eta_0-2\Sigma\in R^\times\iff2\Sigma\in\varpi R\iff v(\Sigma)\ge-1$, by $v(2)=2$.

Clause 3. By clauses 1, 2 each indicator at $x$ depends only on $\Sigma(x)$, hence on $(\hat q_{1j}(x))_j$. A function of $m-1$ polynomials of degree $\le2$ (S3761) has degree $\le2(m-1)$.

Clause 4. Clause 1 with $g_T^H(x)=1$, resp. $0$, by S2621(1).

Clause 5. On $E\cap\Omega_{T,a}^\circ$, clause 4 gives $\Sigma(x)=\frac12(\eta_0-\overline{\tau_{l_1}(x)})$, which is $0$ or $\eta_0$ when $\overline{\tau_{l_1}(x)}=\pm\eta_0$, of valuation $\ne-1$, and of valuation $-1$ when $\overline{\tau_{l_1}(x)}=\pm i\eta_0$. With $\tau_{l_1}^2=\kappa_{l_1}^2(-1)^{\lambda_{l_1}}$, the hypothesis says $\lambda_{l_1}$ is constant on $E\cap\Omega_{T,a}^\circ$. Being affine, it is constant on the hull. By S3761 each $\lambda_{l_j}\oplus\lambda_{l_1}$ is constant on $F_*(T,a)$. If all $\hat q_{1j}$ vanish at $x$, then $\Sigma(x)=0$, so $\tau_{l_1}(x)=\tau_{l_1}(x_0)$ and $\tau_{l_j}(x)=\tau_{l_1}(x)\zeta_{1j}^*=\tau_{l_j}(x_0)$. $\blacksquare$

## 9. New proof of S3522 from S3979 {#sec-9}

S3522 is sealed with citations of S3521(3) (refuted) and S3161. Neither is needed. Setting of S3522: $c_{l_1}\tilde s_{l_1}+c_{l_2}\tilde s_{l_2}+c_{l_3}\tilde s_{l_3}=0$ on $W_T$, coefficients in $\mathbb Q(i)^\times$, $e_{l_1}\ge e_{l_2}\ge e_{l_3}$, and the $\tilde s_l$ are Clifford phases on the flat $W_T$.

Clause 1 and $\delta\ne0$. Fix $x\in W_T$, multiply by $\varpi^{e_{l_1}}$ and reduce modulo $\varpi$: the number of indices of depth $e_{l_1}$ is even, and it is $1$, $2$ or $3$. So it is $2$: $e_{l_1}=e_{l_2}=:e>e_{l_3}$.

Clause 2. If $\tilde s_{l_1},\tilde s_{l_2}$ are not proportional on $W_T$, then the span has dimension $2$, so S3979 Regime II applies. Its depth pattern is two equal depths and a third one less. With $e_{l_1}=e_{l_2}>e_{l_3}$ this gives $\delta=1$, so $\delta\in\{1,2\}$ holds, and $\delta\ge3$ forces proportionality, as the card says.

Clause 3. Non-colinear means dimension $2$; Regime II gives the affine form $\ell$, whose two level sets are the half-flats $Q^\pm$ of codimension 1. $\blacksquare$

This proof uses neither S2502, S2506 nor S3521.
