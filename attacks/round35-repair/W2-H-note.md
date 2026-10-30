# Round 35 wave 2, agent W2-H: proofs for the successors of route 40

Cards S3920-S3934 in `attacks/round35-repair/cards-W2-H/`. Route file: `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md`. Nothing was run.

## 0. Setting and the threshold decision {#sec-0}

All objects are those of card S3920. In short: an exact decomposition $\mathbf 1_{\Lambda_k}=\sum_lc_l\tau_l\mathbf 1_{A_l}$ with $c_l\in\mathbb Q(i)^\times$; $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $v=v_\varpi$, $e_l=-v(c_l)$; integers $e_{\mathrm{cut}}\ge0$, $T_*\ge k$; $L,H,U=U_{\le T_*},H_{\mathrm{deep}}$ of S2240 at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$; $H_{\mathrm{top}}=\{l\in H:e_l\ge e_{\mathrm{cut}}+3\}$; $J(x)=\{l\in H_{\mathrm{deep}}:x\in A_l\}$; every piece of $H_{\mathrm{deep}}$ normalized, $c_l=\varpi^{-e_l}(1+\varpi^3r_l)$ (S2342(1)).

An **admissible shift** is $d:H\to\mathbb Q(i)$ with (a) $d_l=0$ off $H_{\mathrm{top}}$; (b) $\tilde c_l:=c_l-d_l\in\varpi^{-e_{\mathrm{cut}}}R$ on $H_{\mathrm{top}}$; (c) $d_l=d_{l'}$ whenever $l,l'\in H_{\mathrm{top}}$ and $J(x)=\{l,l'\}$ for some $x\notin U$. Then $\tilde c_l\in\varpi^{-(e_{\mathrm{cut}}+2)}R$ on all of $H$, and for $x\notin U$
$$\sum_{l\in H}\tilde c_l\tau_l(x)\mathbf 1_{A_l}(x)=\mathbf 1_{\Lambda_k}(x)-\Delta_d(x),\qquad\Delta_d:=\sum_{l\in H}d_l\tau_l\mathbf 1_{A_l}=\sum_{l\in J(x)}d_l\tau_l(x).\tag{0.1}$$

A **branch** is $(T,\zeta)$ with $T=\{l_1,l_2,l_3\}\subseteq H_{\mathrm{deep}}$, $e_{l_1}=e_{l_2}\ge e_{\mathrm{cut}}+3$, $e_{l_1}>e_{l_3}$, and $\Omega_{T,\zeta}:=\{x\notin U:J(x)=T,\ \tau_{l_2}(x)=\zeta\tau_{l_1}(x)\}\ne\emptyset$. Its hull is $F(T,\zeta)=\mathrm{aff}_{\mathbb F_2}\Omega_{T,\zeta}\subseteq A_T$.

**The threshold.** S3090-S3093 take $T_*(e_{\mathrm{cut}})$ to be the hull parameter of S3080, $L$ all pieces. CE-A of `referee-R15.md` (pairwise disjoint pieces, so hull parameter $0$) refutes every inequality of that shape. The route's threshold is a dimension cutoff on pieces, with $L$ the low pieces, and that is the right shape. Decision:
$$a_\#:=\min\big(k,\lceil\log_2\tbinom nk\rceil\big),\qquad T^\flat=T^\flat(k,e_{\mathrm{cut}}):=a_\#-1+\big\lceil\tfrac k2(e_{\mathrm{cut}}+5)\big\rceil,$$
and every statement holds for every cutoff $T_*\ge T^\flat$. Reasons:
- $T^\flat$ is the threshold of S3621 at depth $e_{\mathrm{cut}}+2$, the depth of the shifted web (it equals $T_*(e_{\mathrm{sh}}+2)$ of S3624). S3621 is the closure with an exception set that S0052's proof gives; its subcube $W_y$ isolates a layer point at codimension $k$, so $\log_2\binom nk$ is not needed.
- The route's $a_{N_{\mathrm{eff}}}$, with $N_{\mathrm{eff}}=\lfloor(e_{\mathrm{cut}}+2)/2\rfloor+2$, has no definition: S0052 has no such index. Read as $a_N=\lceil\log_2\binom nk\rceil$ (route 03, S3100) it gives a cutoff $\ge T^\flat$, so the route's numerics $a+12,a+17,a+7,a+10,a+24$ are instances. For $n$ large $a_\#=k$ and $T^\flat$ is a constant.
- $D_k(d)=\sum_{j\le k}\binom dj$ (S0041), which is what closure pays: $h_F(k)=D_k(\dim F)$. The sealed sum to $k-1$ and the route's $D_5(a+12)=O(\log^2n)$ use other functions and have no proof.

Cost of a hull: a hull enters only through the test $\dim F(T,\zeta)>T_*$, which decides whether a branch is corrected or paid for.

## 1. Admissible shifts and slicing (S3921, S3922) {#sec-1}

**S3921(1), the root shift is admissible.** Let $G_2$ be the deep 2-cell graph of S2342(3). A component of $G_2$ containing a piece of $H_{\mathrm{top}}$ has constant depth $\ge e_{\mathrm{cut}}+3$ (S2342(2)), so it lies in $H_{\mathrm{top}}$. For each such component $\mathcal K$ fix a root $l_0$ and set $d_l:=c_{l_0}$ on $\mathcal K$; set $d_l:=0$ off $H_{\mathrm{top}}$. Then (a) and (c) hold by construction and (b) is S2342(3).

**S3921(2).** Let $d$ be admissible, $x\notin U$, $\Delta_d(x)\ne0$, $J=J(x)$. By (0.1) some $l\in J$ has $d_l\ne0$, so $J\cap H_{\mathrm{top}}\ne\emptyset$ and $\max_Je_l\ge e_{\mathrm{cut}}+3$. By S2400(1) the deepest pieces of $J$ are even in number, so $|J\cap H_{\mathrm{top}}|\ge2$. If $|J|=2$ then $J=\{l,l'\}\subseteq H_{\mathrm{top}}$, S2342(2) gives $\tau_{l'}(x)=-\tau_l(x)$, and (c) gives $\Delta_d(x)=(d_l-d_{l'})\tau_l(x)=0$, a contradiction. So $|J|\ge3$, that is
$$\mathcal E(d)\subseteq\big(\mathrm{Ov}_2(H_{\mathrm{top}})\cap\mathrm{Ov}_3(H_{\mathrm{deep}})\big)\setminus U.\qquad\square$$

This is route Theorem 1.1(1)-(2) for every admissible $d$. The route's exclusion list is this inclusion together with S2400(1), S2401(1) (equi-shell 3-cells empty) and S2682(2) ($\delta\ge3$ cells with $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{cut}}}R$ empty).

**S3922.** Let $T_*\ge T^\flat$, $d$ admissible, $E:=U\cup\mathcal E(d)$. If $\Lambda_k\subseteq E$ then $\binom nk=h_{\Lambda_k}(k)\le h_E(k)$. Otherwise apply S3621 with $\widetilde G=\sum_{l\in H}\tilde c_l\tau_l\mathbf 1_{A_l}$ and $a=a_\#$:
- $\dim A_l\ge T_*+1\ge a_\#+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil\ge a_\#+\lceil\frac k2(e_l'+3)\rceil$, where $e_l':=\max(0,-v(\tilde c_l))\le e_{\mathrm{cut}}+2$;
- for $x\notin E$, (0.1) and $\Delta_d(x)=0$ give $\widetilde G(x)=\mathbf 1_{\Lambda_k}(x)$.
So $\binom nk\le h_E(k)$ in both cases. Subadditivity of $h$ and $h_{A_l}(k)=D_k(\dim A_l)$ (S0047) give
$$\binom nk\le h_E(k)\le|L|\,D_k(T_*)+h_{\mathcal E(d)}(k).\qquad\square$$

Here $h$ is the Hilbert function of a subset of $\mathbb F_2^n$. The exception set must contain the off-layer points of $\mathcal E(d)$ (the condition of `referee-R11.md`).

## 2. Local locks on 3-cells (S3923, S3924, S3925, S3926) {#sec-2}

Here $e_{\mathrm{sh}}\ge0$ is the cutoff of S3750. Write $e_1=e_{l_1}=e_{l_2}$, $e_3=e_{l_3}$, $r_j=r_{l_j}$, all pieces normalized, and for $\zeta\in\mu_4$ with $\varpi^{e_3}(c_{l_1}+\zeta c_{l_2})\in R^\times$ let $\eta(\zeta)\in\mu_4$ be defined by $\eta(\zeta)\equiv-\varpi^{e_3}(c_{l_1}+\zeta c_{l_2})\pmod{\varpi^3R}$ (S2342(1)). This is the $\eta$ of S3750.

**S3923, the table of $\eta$ (route (2.1)-(2.3) and Thm 2.1(1)).** Let $\epsilon\in\{0,1\}$ be the residue of $r_1+r_2$ mod $\varpi$. Recall $\varpi^2=2i$, $1+\varpi^2\equiv-1$ and $i\equiv1\pmod\varpi$.
- $\delta=1$, $\zeta=i$: $\varpi^{e_3}(c_{l_1}+ic_{l_2})=\varpi^{-1}(1+i)+\varpi^2(r_1+ir_2)=1+\varpi^2(r_1+ir_2)\equiv(-1)^\epsilon$, so $\eta(i)=-(-1)^\epsilon$.
- $\delta=1$, $\zeta=-i$: since $1-i=-i\varpi$, $\varpi^{e_3}(c_{l_1}-ic_{l_2})=-i+\varpi^2(r_1-ir_2)=-i\big(1+i\varpi^2(r_1-ir_2)\big)\equiv-i(-1)^\epsilon$, so $\eta(-i)=i(-1)^\epsilon=-i\,\eta(i)$.
- $\delta=2$, $\zeta=1$: since $2=-i\varpi^2$, $\varpi^{e_3}(c_{l_1}+c_{l_2})=-i+\varpi(r_1+r_2)$, so $\eta(1)\equiv i-\varpi(r_1+r_2)\pmod{\varpi^3R}$. If $r_1\equiv r_2\pmod{\varpi^2R}$ then $r_1+r_2\in\varpi^2R$ and $\eta(1)=i$.
Each value is a unit, so $\eta(\zeta)$ is defined whether or not the branch is realized. Check against `referee-R14.md`: $u=(1,-1+2i,1)$, $e=(4,4,3)$ has $r=(0,1)$, $\epsilon=1$, $\eta(i)=1$, $\eta(-i)=-i$. $\square$

**S3924 (route Thm 3.1(1), first part of (2), (3)).** Let $\delta=1$, $e_3=e_1-1\ge e_{\mathrm{sh}}+3$, and let $l_3,l_3'$ have depth $e_3$ with $\Omega_{\{l_1,l_2,l_3\},i}\ne\emptyset$ and $\Omega_{\{l_1,l_2,l_3'\},-i}\ne\emptyset$. S3750 gives $\tilde c^+=c_{l_3}+\overline{\eta(i)}(c_{l_1}+ic_{l_2})$ and $\tilde c^-=c_{l_3'}+\overline{\eta(-i)}(c_{l_1}-ic_{l_2})$ in $\varpi^{-e_{\mathrm{sh}}}R$. By S3923 $\overline{\eta(-i)}=i\,\overline{\eta(i)}$, and $-(c_{l_1}+ic_{l_2})+i(c_{l_1}-ic_{l_2})=(i-1)(c_{l_1}-c_{l_2})=i\varpi(c_{l_1}-c_{l_2})$. Subtracting,
$$c_{l_3}-c_{l_3'}=\tilde c^+-\tilde c^-+i\,\overline{\eta(i)}\,\varpi\,(c_{l_1}-c_{l_2}).$$
If $l_3=l_3'$ the left side is $0$, so $c_{l_1}-c_{l_2}\in\varpi^{-(e_{\mathrm{sh}}+1)}R$. Contrapositive: if $-v(c_{l_1}-c_{l_2})\ge e_{\mathrm{sh}}+2$, a $\delta=1$ cell meets at most one of $\zeta=\pm i$. $\square$

Route clause dropped: "moreover $\epsilon_{12}=0$ and $r_{l_1}\equiv r_{l_2}\equiv r_{l_3}$". From $c_{l_1}-c_{l_2}=\varpi^{-(e_1-3)}(r_1-r_2)$ one gets only $r_1-r_2\in\varpi^{e_3-e_{\mathrm{sh}}-3}R$, so at $e_3=e_{\mathrm{sh}}+3$ nothing follows and $\epsilon=1$ is arithmetically possible. For $e_3\ge e_{\mathrm{sh}}+4$ one has $\epsilon=0$.

**S3925 (route Thm 4.1(1)-(2)).** Take $e_{\mathrm{sh}}=0$, $e_3\ge3$, and $x\notin U$ with $\{l\in H:x\in A_l\}=T$ and $\tau_{l_2}(x)=\zeta\tau_{l_1}(x)$; call $\Omega^H$ the set of such $x$. No other piece of $H$ and no piece of $L$ is active, so $\sum_{j}c_{l_j}\tau_{l_j}(x)=\mathbf 1_{\Lambda_k}(x)$. Since $\Omega^H\subseteq\Omega_{T,\zeta}$, S3750 gives $\mathbf 1_{\Lambda_k}=\tilde c\,\tau_{l_3}$ on $\Omega^H$. If $\tilde c=0$, $\Omega^H\cap\Lambda_k=\emptyset$. If $\tilde c\ne0$, every point has value $\ne0$, so $\Omega^H\subseteq\Lambda_k$, $\tau_{l_3}=\tilde c^{-1}$ is constant, $\tilde c\in\mu_4$, and $\tau_{l_1}=\bar\eta\tau_{l_3}$, $\tau_{l_2}=\zeta\tau_{l_1}$ are constant. $\square$

The in-layer case occurs at $\delta=3$ (`referee-R14.md`, notes on S3083), so the sealed claim that $\mathbf 1_{\Lambda_k}=0$ on the branch at $\delta\ge2$ is false.

**S3926 (route Thm 5.1(1)).** Fix $(l_1,l_2)$, $\zeta$. If $l_3,l_3'$ both have $e\ge e_{\mathrm{sh}}+3$ and realized $\zeta$-branches, S3750 gives $\varpi^{e}(c_{l_1}+\zeta c_{l_2})\in R^\times$ for each, so $e_{l_3}=e_{l_3'}=-v(c_{l_1}+\zeta c_{l_2})$. Then $\eta$ is the same for both, and subtracting the two relations $\tilde c=c+\bar\eta(c_{l_1}+\zeta c_{l_2})$ gives $c_{l_3}-c_{l_3'}\in\varpi^{-e_{\mathrm{sh}}}R$. $\square$

Normalization of the third pieces is what makes $\eta$ common; R14's example $(c_3',\tau_3')=(-c_3,-\tau_3)$ is excluded by it. The route's dual lock (Thm 5.1(2)) is one subtraction and has no user.

## 3. Atom classification and Type 2+1+1 cells (S3927, S3928) {#sec-3}

**Lemma 3.1.** Let $\zeta\in\mu_4$, $w\in\mu_4\cup\{0\}$, and $g\ge1$ an integer. If $1+\zeta+\varpi^gw+y\equiv0\pmod{\varpi^3R}$, where $y\in\varpi^{g+1}R$ and $w\ne0$ when $g\le2$, then $\zeta=-1$ if $g\ge3$, $\zeta=1$ if $g=2$, $\zeta\in\{\pm i\}$ if $g=1$.

*Proof.* $v(1+\zeta)$ is $\infty,2,1$ for $\zeta=-1,1,\pm i$. If $g\ge3$ then $v(1+\zeta)\ge3$, so $\zeta=-1$. If $g=2$ then $\varpi^2w+y$ has valuation exactly $2$, so $v(1+\zeta)=2$. If $g=1$ then $\varpi w+y$ has valuation exactly $1$, so $v(1+\zeta)=1$. $\square$

**S3927 (route Thm 9.1, the shell of each atom).** Let $e_{\mathrm{sh}}\ge0$, $T=\{l_1,l_2,l_3\}\subseteq H_{\mathrm{deep}}$ normalized, $e_1\ge e_{\mathrm{sh}}+3$, $e_{\mathrm{sh}}+1\le e_3<e_1$, $x\notin U$, $J(x)=T$, $\zeta=\tau_{l_2}(x)\overline{\tau_{l_1}(x)}$. By S2240(1), $t:=\sum_jc_{l_j}\tau_{l_j}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Multiply by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$: since $e_1-e_{\mathrm{sh}}\ge3$ and each $u_j\equiv1\pmod{\varpi^3}$,
$$1+\zeta+\varpi^{\delta}\,\tau_{l_3}(x)\overline{\tau_{l_1}(x)}\equiv0\pmod{\varpi^3R},$$
and Lemma 3.1 with $y=0$ gives $\zeta=-1,+1,\pm i$ for $\delta\ge3,=2,=1$. Next, $(c_{l_1}+\zeta c_{l_2})\tau_{l_1}(x)=t-c_{l_3}\tau_{l_3}(x)$ with $v(t)>-e_3$, so $v(c_{l_1}+\zeta c_{l_2})=-e_3$. In particular $e_3=-v(c_{l_1}-c_{l_2})$ when $\delta\ge3$. $\square$

This extends S3750's classification to the boundary shells $e_3\in\{e_{\mathrm{sh}}+1,e_{\mathrm{sh}}+2\}$. S2401 Regime B has $e_3\ge e_{\mathrm{sh}}+2$ for the single atom; with both leaders normalized mod $\varpi^3$ only $e_1\ge e_{\mathrm{sh}}+3$ is needed. Route Thm 9.1 is this plus citations of cards that stand on their own: S2682(2) (no pure cell on $Q_{12}(-1)$ if $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$), S2682(1a,b) and S2681(3) (punctures), S2683(3a), and S3926 (one star per atom). Sealed S3088 errs at the first clause: $v(c_{l_1}+c_{l_2})=-(e_1-2)$, not $-(e_1-1)$, so 3-cells on $Q_{12}(+1)$ have $\delta=2$; its atoms are not flats in general (R15).

**S3928 (route Thm 10.1(2)).** Let $Q=\{l_1,l_2,l_3,l_4\}\subseteq H_{\mathrm{deep}}$ normalized, $e_{l_1}=e_{l_2}=e_1\ge e_{\mathrm{sh}}+3$, $e_1>e_3>e_4\ge e_{\mathrm{sh}}+1$, $x\notin U$, $J(x)=Q$, $\zeta=\tau_{l_2}(x)\overline{\tau_{l_1}(x)}$, $\delta_{13}=e_1-e_3$. Then $t:=\sum_jc_{l_j}\tau_{l_j}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Multiplying by $\varpi^{e_1}\overline{\tau_{l_1}(x)}$ gives $1+\zeta+\varpi^{\delta_{13}}w_3+\varpi^{\delta_{13}+(e_3-e_4)}w_4\equiv0\pmod{\varpi^3R}$ with $w_3,w_4\in\mu_4$. Lemma 3.1 with $y=\varpi^{\delta_{13}+e_3-e_4}w_4$ gives $\zeta=-1,+1,\pm i$ for $\delta_{13}\ge3,=2,=1$. Next, $(c_{l_1}+\zeta c_{l_2})\tau_{l_1}(x)=t-c_{l_3}\tau_{l_3}(x)-c_{l_4}\tau_{l_4}(x)$, where the right side has valuation exactly $-e_3$ because $e_3>e_4$ and $e_3>e_{\mathrm{sh}}$. So $v(c_{l_1}+\zeta c_{l_2})=-e_3$. If $\delta_{13}\ge3$ this reads $e_3=-v(c_{l_1}-c_{l_2})$. Hence if $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$, then $\delta_{13}\in\{1,2\}$: the cells with $\delta_{13}\ge3$ are empty. $\square$

This covers $e_4\ge e_{\mathrm{sh}}+1$; S3660, S3661 cover $e_4\ge e_{\mathrm{sh}}+3$ with the extra lock of $\tau_{l_4}$. Sealed S3089(2) has "$\Omega_Q^\circ\subset\Lambda_k$ whenever $e_1-e_3\ge2$ and $e_{\mathrm{diff}}\ne e_3$", which omits the atom $\zeta=+1$ of $\delta_{13}=2$; R15's point $(6,6,4,1)$ has $\zeta=1$, in accord with S3928. The other parts of route Thm 10.1 are carded: (1) by S2683(3b), S3664(2)-(3), S3667; (3) by S2683(2), S3667.

## 4. Rank-one discrepancy and hull separation (S3929, S3930) {#sec-4}

Setting of §0, with $d$ admissible and $(T,\zeta)$ a branch.

**S3929 (route Thm 8.1(1)).** Define
$$\gamma_{T,\zeta}(d):=\begin{cases}\bar\eta\,(d_{l_1}+\zeta d_{l_2})+d_{l_3},\quad\sigma_{T,\zeta}:=\tau_{l_3}&\text{if }e_{l_3}\ge e_{\mathrm{cut}}+3\ (\eta\text{ of S3750 at }e_{\mathrm{sh}}=e_{\mathrm{cut}}),\\ d_{l_1}+\zeta d_{l_2},\quad\sigma_{T,\zeta}:=\tau_{l_1}&\text{if }e_{l_3}\le e_{\mathrm{cut}}+2.\end{cases}$$
Then $\Delta_d=\gamma_{T,\zeta}(d)\,\sigma_{T,\zeta}$ on $\Omega_{T,\zeta}$, and $\gamma_{T,\zeta}(d)\in\varpi^{-(e_{\mathrm{cut}}+2)}R$.

*Proof.* On $\Omega_{T,\zeta}$, $J(x)=T$, so $\Delta_d=\sum_{j}d_{l_j}\tau_{l_j}$ by (0.1). Case $e_{l_3}\ge e_{\mathrm{cut}}+3$: S3750 gives $\tau_{l_1}=\bar\eta\tau_{l_3}$, $\tau_{l_2}=\zeta\bar\eta\tau_{l_3}$, which is the formula. With $\tilde c$ of S3750 and all three pieces in $H_{\mathrm{top}}$,
$$\gamma_{T,\zeta}(d)=\tilde c-\big(\bar\eta(\tilde c_{l_1}+\zeta\tilde c_{l_2})+\tilde c_{l_3}\big)\in\varpi^{-e_{\mathrm{cut}}}R.$$
Case $e_{l_3}\le e_{\mathrm{cut}}+2$: $d_{l_3}=0$ by (a) and $\tau_{l_2}=\zeta\tau_{l_1}$ by definition of the branch, which is the formula. By S3927, $v(c_{l_1}+\zeta c_{l_2})=-e_{l_3}$, so $\gamma_{T,\zeta}(d)=(c_{l_1}+\zeta c_{l_2})-(\tilde c_{l_1}+\zeta\tilde c_{l_2})\in\varpi^{-e_{l_3}}R\subseteq\varpi^{-(e_{\mathrm{cut}}+2)}R$. $\square$

Since $|\sigma_{T,\zeta}|=1$: $\Delta_d$ vanishes at every point of $\Omega_{T,\zeta}$ if $\gamma_{T,\zeta}(d)=0$, and at no point otherwise. So $\gamma=0$ is the condition "tree-pivoted" of S3085, S3086, for those shifts.

**S3930 (route Thm 8.1(2), repaired).** Suppose $(T,\zeta)$, $(T,\zeta')$ are branches with $\zeta\ne\zeta'$. By S3927, $\delta=1$ and $\{\zeta,\zeta'\}=\{i,-i\}$. Since $e_1\ge e_{\mathrm{cut}}+3$ we have $e_3=e_1-1\ge e_{\mathrm{cut}}+2$. Put $w_\pm:=\varpi^{e_3}(c_{l_1}\pm ic_{l_2})$. From the computation in S3923, $w_+\equiv1$ and $w_-\equiv-i\equiv i\pmod{\varpi^2R}$. At $x\in\Omega_{T,\pm i}$, S2240(1) gives $(c_{l_1}\pm ic_{l_2})\tau_{l_1}(x)+c_{l_3}\tau_{l_3}(x)\in\varpi^{-e_{\mathrm{cut}}}R$. Multiply by $\varpi^{e_3}\overline{\tau_{l_1}(x)}$:
$$w_\pm+(1+\varpi^3r_{l_3})\,\tau_{l_3}(x)\overline{\tau_{l_1}(x)}\in\varpi^{e_3-e_{\mathrm{cut}}}R\subseteq\varpi^2R.$$
Since $-1\equiv1\pmod{\varpi^2}$ and $1\not\equiv i\pmod{\varpi^2}$, this gives $\tau_{l_3}\overline{\tau_{l_1}}\in\{\pm1\}$ on $\Omega_{T,i}$ and $\in\{\pm i\}$ on $\Omega_{T,-i}$. In the notation of S2680, $\ell:=\tilde\lambda_{l_3}-\tilde\lambda_{l_1}$ is affine on $A_T$, equal to $0$ on $\Omega_{T,i}$ and $1$ on $\Omega_{T,-i}$. An affine form constant on a set is constant on its hull, so $F(T,i)\subseteq\{\ell=0\}$, $F(T,-i)\subseteq\{\ell=1\}$, and the hulls are disjoint. $\square$

The route proves this only for $e_3\ge e_{\mathrm{cut}}+3$, through the lock of $\tau_{l_3}$. The proof above needs only a congruence mod $\varpi^2$, so it also covers $e_3=e_{\mathrm{cut}}+2$, the case R15 found uncovered. Route 26 avoids the issue by splitting on the parity outright. The bound of the route's clause (2) for $T\ne T'$ is the inclusion $F(T,\zeta)\cap F(T',\zeta')\subseteq A_{T\cup T'}\subseteq\mathrm{Ov}_4(H_{\mathrm{deep}})$, which needs no proof.

## 5. The master inequality (S3931) {#sec-5}

Setting of §0 with $T_*\ge T^\flat$, $d$ admissible. Let $\mathcal B$ be the set of branches, and
$$\mathcal B^{*}:=\{(T,\zeta)\in\mathcal B:\gamma_{T,\zeta}(d)\ne0\},\quad\mathcal B^{\mathrm{hi}}:=\{(T,\zeta)\in\mathcal B^*:\dim F(T,\zeta)>T_*\},\quad\mathcal B^{\mathrm{lo}}:=\mathcal B^*\setminus\mathcal B^{\mathrm{hi}},$$
$$\mathcal E^{\mathrm{lo}}(d):=\bigcup_{(T,\zeta)\in\mathcal B^{\mathrm{lo}}}\Omega_{T,\zeta},\qquad\mathcal O(d):=\Big\{x\in\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U:\ \Delta_d(x)\ne0\ \text{ or }\ x\in\bigcup_{(T,\zeta)\in\mathcal B^{\mathrm{hi}}}F(T,\zeta)\Big\}.$$

**S3931.** With $E:=U\cup\mathcal E^{\mathrm{lo}}(d)\cup\mathcal O(d)$,
$$\binom nk\le h_E(k)\le|L|\,D_k(T_*)+h_{\mathcal E^{\mathrm{lo}}(d)}(k)+h_{\mathcal O(d)}(k),$$
where $h_{\mathcal E^{\mathrm{lo}}(d)}(k)\le|\mathcal B^{\mathrm{lo}}|\,D_k(T_*)\le2\binom{|H_{\mathrm{deep}}|}3D_k(T_*)$ and $\mathcal O(d)\subseteq\mathrm{Ov}_2(H_{\mathrm{top}})$.

*Proof.* Put
$$G^+:=\sum_{l\in H}\tilde c_l\tau_l\mathbf 1_{A_l}+\sum_{(T,\zeta)\in\mathcal B^{\mathrm{hi}}}\gamma_{T,\zeta}(d)\,\sigma_{T,\zeta}\mathbf 1_{F(T,\zeta)}.$$
Every flat has dimension $\ge T_*+1$, every coefficient lies in $\varpi^{-(e_{\mathrm{cut}}+2)}R$ (S3929), and $\sigma_{T,\zeta}$ restricts to a Clifford phase on $F(T,\zeta)\subseteq A_T$.

Claim: $G^+(x)=\mathbf 1_{\Lambda_k}(x)$ for $x\notin E$. Let $J=J(x)$. By (0.1), the first sum is $\mathbf 1_{\Lambda_k}(x)-\Delta_d(x)$. A hull $F(T,\zeta)$ lies in $A_T$, so it contains $x$ only if $T\subseteq J$.
- $|J|\ge4$: $x\notin\mathcal O(d)$ means $\Delta_d(x)=0$ and $x$ is in no hull of $\mathcal B^{\mathrm{hi}}$. So $G^+(x)=\mathbf 1_{\Lambda_k}(x)$.
- $|J|\le2$: no hull contains $x$, and $\Delta_d(x)=0$ by S3921(2).
- $|J|=3$, $J\cap H_{\mathrm{top}}=\emptyset$: $\Delta_d(x)=0$, and a hull through $x$ would have $T=J$, while a branch has two leaders in $H_{\mathrm{top}}$. So no hull contains $x$.
- $|J|=3$, $J\cap H_{\mathrm{top}}\ne\emptyset$: by S2401(1) $J=\{l_1,l_2,l_3\}$ with $e_{l_1}=e_{l_2}>e_{l_3}$ and $e_{l_1}\ge e_{\mathrm{cut}}+3$. With $\zeta_x:=\tau_{l_2}(x)\overline{\tau_{l_1}(x)}$, $(J,\zeta_x)$ is a branch and $x\in\Omega_{J,\zeta_x}$. The only hulls that can contain $x$ are $F(J,\zeta)$, and by S3930 $x\notin F(J,\zeta)$ for $\zeta\ne\zeta_x$. By S3929, $\Delta_d(x)=\gamma\,\sigma(x)$ with $\gamma=\gamma_{J,\zeta_x}(d)$. If $\gamma=0$ the branch is not in $\mathcal B^*$, so there is no hull term and $\Delta_d(x)=0$. If $\gamma\ne0$ then, as $x\notin\mathcal E^{\mathrm{lo}}(d)$, the branch is in $\mathcal B^{\mathrm{hi}}$, and $G^+(x)=\mathbf 1_{\Lambda_k}(x)-\gamma\sigma(x)+\gamma\sigma(x)$.

If $\Lambda_k\subseteq E$ then $\binom nk\le h_E(k)$ directly. Otherwise S3621 with $a=a_\#$ applies to $G^+$ exactly as in S3922, and gives $\binom nk\le h_E(k)$. Subadditivity of $h$ and $h_{A_l}(k)=D_k(\dim A_l)$ give the second inequality. Each $\Omega_{T,\zeta}$ of $\mathcal B^{\mathrm{lo}}$ lies in a flat of dimension $\le T_*$, which gives the bound on $h_{\mathcal E^{\mathrm{lo}}(d)}(k)$; each $T$ carries at most two branches (S3927). Finally, by S3921(2) a point with $\Delta_d(x)\ne0$ lies in $\mathrm{Ov}_2(H_{\mathrm{top}})$, and a point of a hull lies on two leaders in $H_{\mathrm{top}}$. $\square$

Cuts against the route.
- Route Thm 8.1(3) says the corrected web is right off $\mathcal E\cap\mathrm{Ov}_4$. It is right only off $\mathcal O(d)$: a correction supported on $F(T,\zeta)$ changes the value at a point of $\mathrm{Ov}_4$ with $\Delta_d=0$ that lies on the hull. Route 26 Thm 3.1 has it right, keeping all of $\mathrm{Ov}_4$. So the "excludes" list of route Thm 11.1(2) (linked 4-cells) holds for the $\Delta_d\ne0$ part of $\mathcal O(d)$ only. That part is pruned by S3667 and S3928; the hull part is not.
- Route Thm 8.1(3), last sentence ($\Omega_{T,b}^\circ\cap\Lambda_k=\emptyset$ for high hulls) rests on sealed S2802(2), which route 26 does not prove (`referee-R11.md`). Dropped; S3931 does not need it.
- Sanity: CE-A has $H=\emptyset$, so $U\supseteq\Lambda_k$ and the bound reads $\binom nk\le(\binom nk-1)D_k(T_*)$. True.
- For a shift from S3085, S3086 (sign reversed: their $c'=c+d$), tree-pivoted branches have $\gamma=0$ and leave $\mathcal B^*$. Grouping $\mathcal B^{\mathrm{lo}}$ by leader pairs as in S2805 uses $\Omega_{T,\zeta}\subseteq A_{l_1}\cap A_{l_2}$ and needs nothing new.

## 6. Specializations (S3932, S3933, S3934) {#sec-6}

Table of $T^\flat=a_\#-1+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$ with S3921(1) supplying an admissible shift:

| $k$ | $e_{\mathrm{cut}}$ | $\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$ | $T^\flat$ | $T^\flat$ when $a_\#=k$ | route's value |
|---|---|---|---|---|---|
| 3 | 0 | 8 | $a_\#+7$ | 10 | $a_2+7$ |
| 3 | 2 | 11 | $a_\#+10$ | 13 | $a_4+10$ |
| 5 | 0 | 13 | $a_\#+12$ | 17 | $a_2+12$ |
| 5 | 2 | 18 | $a_\#+17$ | 22 | $a_4+17$ |
| 7 | 2 | 25 | $a_\#+24$ | 31 | $a_4+24$ |

$a_\#=k$ as soon as $\binom nk>2^{k-1}$: $n\ge5$ at $k=3$, $n\ge7$ at $k=5$, $n\ge10$ at $k=7$.

**S3932, S3933 ($k=5$, $k=3$).** S3931 with $T_*=T^\flat$: if $h_{\mathcal E^{\mathrm{lo}}(d)}(k)+h_{\mathcal O(d)}(k)\le(1-\delta)\binom nk$ for some admissible $d$ of a decomposition with $M$ pieces, then $M\ge|L|\ge\delta\binom nk/D_k(T^\flat)$. For large $n$ this is $\ge c_{k,\delta}n^k$ with no logarithm. $\square$

**S3934 ($k=7$, $e_{\mathrm{cut}}=2$).** $H_{\mathrm{deep}}=H_{\ge3}$, $H_{\mathrm{top}}=H_{\ge5}$, depth $4$, $T_*=T^\flat$. S3931 gives
$$\binom n7\le\Big(|L|+2\tbinom{|H_{\ge3}|}3\Big)D_7(T^\flat)+h_{\mathcal O(d)}(7).$$
If $h_{\mathcal O(d)}(7)\le(1-\delta)\binom n7$ then, as $M+2\binom M3\le M^3$ for $M\ge2$, $M^3D_7(31)\ge\delta\binom n7$ for $n\ge10$, so $M\ge c_\delta n^{7/3}$. $\square$

Conditional only. The hypothesis is about $\mathcal O(d)$, a subset of $\mathbb F_2^n$, and no card proves it. S3093's cubic ceiling is recovered with the route's $\log$ removed. S3625 and S3641 carry cubic budgets on the ambient web one level up, at $\mathrm{Ov}_5$; this card stays at level 4, where $\mathcal O(d)$ can be smaller than all of $\mathrm{Ov}_4$. S3934 is not a proof of S0622. Under a hypothesis on $\mathcal O(d)$ for every rank-attaining decomposition it would give $\chi(D^n_7)\ge c_\delta n^{7/3}$; the route's "settling S0622, S0023" means no more than that.

Dropped from S3091, S3093: the carry-degree clauses. S2668(2) stops at depth $2$, the display $\max_j2^{2-j}(j+4)=6$ is false (the max is $16$), and closure via S3621 never uses a carry degree. At depth $2$ the bound is S2668(2) itself.

## 7. Errors of route 40, for a reader of that file {#sec-7}

The route's local algebra (Theorems 2.1, 4.1, 5.1(1), 6.1, 7.1) stands. These points do not.

| place | error | fix |
|---|---|---|
| Thm 1.1, $a_{N_{\mathrm{eff}}}$ | index undefined | $T^\flat$ of §0 |
| Thm 1.1(3), carry degree at depth $4$ | "follows from the proof of S2668(2)"; no such proof | dropped, unused |
| §11, $D_k$ growth | $O(\log^2n)$, $O(\log n)$ use a bound false for subcubes | $D_k$ of S0041, constant at $T^\flat$ for large $n$ |
| Thm 3.1(2), "moreover" | exponent one short; $\epsilon_{12}=0$ unproved at $e_3=e_{\mathrm{sh}}+3$ | dropped, S3924 |
| Thm 8.1(2) | parity separation only for $e_3\ge e_{\mathrm{cut}}+3$ | S3930 |
| Thm 8.1(3), Thm 11.1(2) | high hulls corrupt $\mathrm{Ov}_4$ points with $\Delta=0$ | $\mathcal O(d)$, S3931 |
| Thm 8.1(3), last sentence | rests on sealed S2802(2) | dropped |
| Thm 10.1(1) | "connecting $\{l_3,l_4\}$" adds an edge to the graph | hypothesis of S3667 |
| Thm 11.4 | $\log$ exponent from the wrong $D_k$ | S3934 |
