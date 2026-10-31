# Z2 note: proofs for S4092 and S4093

Date 2026-10-30, round 36, agent Z2. The repairs are those of `attacks/round36-referee/referee-N02.md`, written out where that file gives only a sketch. Route means `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md`.

## 1. The Smith ceiling is monotone {#sec-1}

Let $s(\rho)=\max_{N'}v_\varpi(d_\rho(N'))$ over nonsingular $\rho\times\rho$ matrices with entries in $\mu_4$ (S2100(ii); definition in `attacks/round30-structure/22-cell-closure.md`, Lemma 1.4). The exponent of $R^\rho/N'R^\rho$ is $\varpi^{v_\varpi(d_\rho(N'))}$.

Claim: $s(\rho+1)\ge s(\rho)$.

Let $N$ attain $s(\rho)$, with first column $a$ and first row $r$, and let
$$N^+=\begin{pmatrix}N&a\\r&-a_1\end{pmatrix},$$
a $\mu_4$-matrix. Subtracting the first row of $N^+$ from its last row gives $N^{++}$ with last row $(0,\dots,0,-2a_1)$. So $N^+$ is nonsingular, with the same invariant factors as $N^{++}$. The map $v\mapsto(v,0)$ induces an injection $R^\rho/NR^\rho\hookrightarrow R^{\rho+1}/N^{++}R^{\rho+1}$: if $(v,0)=N^{++}(c,t)$ then $-2a_1t=0$, so $t=0$ and $v=Nc$. Hence the exponent does not drop. $\blacksquare$

The bordering sentence in route 22 Lemma 1.4 is replaced by this.

## 2. S4092, clause 1, second sentence {#sec-2}

Setting of S4092. Here $d_{\mathrm{cut}}$ decreases in $m$, $d_{\mathrm{cut}}(\mu_0+1)=T_*$, and $d_{\mathrm{cut}}(m)=d_{\mathrm{cut}}(m+1)+3m+\lceil\log_2M\rceil+1$. Induct on $m$ from $\mu_0$ down to $1$, claiming $\dim A_T\le d_{\mathrm{cut}}(m)$ for every $T\subseteq H_{\mathrm{deep}}$ with $|T|=m$ and $A_T\ne\emptyset$. Let $\bar T=\{l\in H_{\mathrm{deep}}:A_l\supseteq A_T\}$, so $A_{\bar T}=A_T$.

- $|\bar T|>\mu_0$. Then $A_T\subseteq\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$, so $A_T\subseteq U_{\le T_*}$ by hypothesis, and $2^{\dim A_T}\le|L|2^{T_*}\le M2^{T_*}$. Thus $\dim A_T\le T_*+\lceil\log_2M\rceil\le d_{\mathrm{cut}}(m)$.
- $m<|\bar T|\le\mu_0$. By induction, $\dim A_T=\dim A_{\bar T}\le d_{\mathrm{cut}}(|\bar T|)\le d_{\mathrm{cut}}(m)$.
- $\bar T=T$. Suppose $\dim A_T>d_{\mathrm{cut}}(m)$. For $l\in H_{\mathrm{deep}}\setminus T$ with $A_T\cap A_l\ne\emptyset$ let $T'_l$ be the closure of $T\cup\{l\}$, so $|T'_l|\ge m+1$. If $|T'_l|\le\mu_0$ then $\dim(A_T\cap A_l)\le d_{\mathrm{cut}}(m+1)$ by induction. If $|T'_l|>\mu_0$ then $A_T\cap A_l\subseteq U_{\le T_*}$ as in the first case. So
$$\big|(A_T\cap U_{\le T_*})\cup U_T^{H_{\mathrm{deep}}}\big|\le|L|2^{T_*}+(M-|L|-m)2^{d_{\mathrm{cut}}(m+1)}<M2^{d_{\mathrm{cut}}(m+1)}\le2^{\dim A_T-3m-2}.$$
S4091(2) gives $g_T^{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ on $A_T$, and S4091(3b), with independent phases, gives $\max_{l\in T}(-v_\varpi(c_l))\le e_{\mathrm{sh}}+s(m)\le e_{\mathrm{sh}}+\bar s(\mu_0)$. This contradicts the band-free hypothesis, since $T\ne\emptyset$. $\blacksquare$

Adding flats $F_1,\dots,F_r$ of dimension $\le T_*$ as pieces with coefficient $0$ leaves the decomposition exact and puts them in $L$; $M$ then counts them. That is the absorbing remark of S4092.

## 3. S4093 {#sec-3}

Note $T_*\ge k$, so S2240 applies. Write $e=e(\mu_0)$.

**Clause 1.** Let $T\subseteq H_{\mathrm{deep}}$, $2\le|T|\le\mu_0$, $\Omega_T^\circ:=\{x\notin U_{\le T_*}:T_{\mathrm{deep}}(x)=T\}$. If $\Omega_T^\circ=\emptyset$ put $f_l(T)=0$. Otherwise let $N_T=(\tau_l(x))_{x\in\Omega_T^\circ,l\in T}$ have rank $\rho$, take $T'\subseteq T$ indexing independent columns, $|T'|=\rho$, and a nonsingular $\rho\times\rho$ row-submatrix $N'$ of $N_{T'}$. The vector $y=\varpi^{e_{\mathrm{sh}}}t_{\mathrm{deep}}|_{\Omega_T^\circ}$ is integral by S2240(1), and $y=N_{T'}c''$ for a unique $c''\in K^{T'}$. Then $c''=N'^{-1}y'$ with $y'$ integral, so $\varpi^{s(\rho)}c''$ is integral. Put $f_l(T)=\varpi^{-e_{\mathrm{sh}}}c''_l$ for $l\in T'$ and $0$ on $T\setminus T'$. Since $s(\rho)\le s(\mu_0)$ (section 1 for $\mu_0\ge5$; for $\mu_0\le4$ read off $s(1)=0$, $s(2)=2$, $s(3)\le3$, $s(4)=5$), $f_l(T)\in\varpi^{-e}R$, and $\sum_{l\in T}f_l(T)\tau_l=t_{\mathrm{deep}}$ on $\Omega_T^\circ$. Set
$$d_{l,T}=\sum_{l\in T'\subseteq T,\ |T'|\ge2}(-1)^{|T\setminus T'|}f_l(T').$$
Let $x\notin U_{\le T_*}\cup\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$ and $T^*=T_{\mathrm{deep}}(x)$; then $|T^*|\le\mu_0$ and $|T^*|\ne1$ by S2240(2). Boolean Moebius inversion over the subsets of $T^*$ of size $\ge2$ gives $\sum_T\sum_{l\in T}d_{l,T}\tau_l(x)\mathbf 1_{A_T}(x)=t_{\mathrm{deep}}(x)$ if $|T^*|\ge2$, and $0=t_{\mathrm{deep}}(x)$ if $T^*=\emptyset$. Add $t_{\mathrm{sh}}^H(x)$; the pieces of $L$ vanish at $x$.

**Clause 2.** Let $\widetilde G_{\mathrm{hi}}$ be the sum of the terms of $\widetilde G_{H,\mu_0}$ on flats of dimension $>T_*$, and $X=\mathrm{supp}(\mathbf 1_{\Lambda_k}-\widetilde G_{\mathrm{hi}})$. Then $\mathbf 1_{\Lambda_k}=\widetilde G_{\mathrm{hi}}+\sum_{x\in X}b_x\mathbf 1_{\{x\}}$ is an exact decomposition over $\mathbb Q(i)$. Its pieces of dimension $>T_*$ have valuation $\ge-e$, and $T_*\ge\log_2\binom nk+\frac k2(e+3)$. S0052 gives $\Lambda_k\subseteq X\cup\mathrm{cl}_k(X)$, so $\binom nk\le h_X(k)$. Off $U_{\le T_*}\cup E_{\mathrm{ov}}\cup\bigcup\mathcal F_{\mathrm{lo}}^{\max}$, clause 1 applies and every low term vanishes, so $X$ lies in that union. Subadditivity of $h$ and S0047 give the display.

**Clause 3.** With $M'$ the size of the modified decomposition, clause 2 gives $\delta\binom nk\le(M'+1)^{\mu_0}D_k(T_*)$, and $T_*=O_{k,\mu_0,e_{\mathrm{sh}}}(\log n)$. So $M'+1\ge\Omega((n/\log n)^{k/\mu_0})$. As $k/\mu_0>2+\epsilon$ for $\epsilon<\frac k{2\mu_0}-1$, this is $\omega(n^{2+\epsilon})$. If the hypothesis holds for all large $n$, this is S0622 at this $k$, and S0623 gives S0023. $\blacksquare$
