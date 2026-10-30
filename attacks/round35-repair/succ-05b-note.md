# Round 35 succ-05b note: proofs for S3690-S3695

## 0. Setting

All objects are those of [[S2680]], [[S2240]], [[S2860]]: $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $\varpi^2=2i$; $L,H,U_{\le T_*}$ at cutoff $T_*$; $H_{\mathrm{deep}}=\{l\in H:e_l\ge e_{\mathrm{sh}}+1\}$; $\varpi^3$-normalized coefficients $c_l=\varpi^{-e_l}a_l$ with $a_l\equiv1\pmod{\varpi^3R}$ ([[S2342]](1)); $C_T^{\mathrm{deep}}=\{x:T_{\mathrm{deep}}(x)=T\}$ and $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$. On $A_{ij}$, $\omega_{ij}=\overline{\tau_{l_i}}\tau_{l_j}=i^{\ell_{ij}}(-1)^{\beta_{ij}}$.

Facts used throughout, all elementary:

- (F1) $1+i=\varpi$, $1-i=-i\varpi$, $2=-i\varpi^2$, and $i\equiv-i\equiv1+\varpi\pmod{\varpi^2R}$, $-1\equiv1\pmod{\varpi^2R}$. Hence $\omega\equiv1+\ell\varpi\pmod{\varpi^2R}$ for $\omega=i^\ell(-1)^\beta$.
- (F2) For $\omega=i(-1)^\beta$, $1+\omega=\varpi(-i)^\beta$. For $\omega\in\{\pm1\}$, $1+\omega=2$ or $0$. So for $u,v\in\mu_4$, $v(u+v)\in\{1,2,\infty\}$ and $u+v=\varpi^{v(u+v)}u'$ with $u'\in\mu_4$ when finite.
- (F3) $\mu_4\to(R/\varpi^3R)^\times$ is injective ([[S2342]](1)).
- (F4) $x\in\Omega_T^\circ$ implies $\sum_{l\in T}c_l\tau_l(x)=t_{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ ([[S2240]](1)).

## 1. Confinement table, and S3343 parts 1 and 3

**Lemma 1.** Let $T=\{l_1,\dots,l_4\}\subseteq H_{\mathrm{deep}}$ with $e_1=e_2>e_3\ge e_4$ and $e_1\ge e_{\mathrm{sh}}+3$ (automatic if $e_3>e_4$). Put $\delta_{13}=e_1-e_3$, $\delta_{34}=e_3-e_4$. Every $x\in\Omega_T^\circ$ satisfies:

| case | $\ell_{12}(x)$ | second lock |
|---|---|---|
| $e_3>e_4$, $\delta_{13}=1$ | $1$ | $\beta_{12}(x)\oplus\ell_{13}(x)=\mathbf 1_{\delta_{34}=1}$ |
| $e_3>e_4$, $\delta_{13}=2$ | $0$ | $\beta_{12}(x)=0$ |
| $e_3>e_4$, $\delta_{13}\ge3$ | $0$ | $\beta_{12}(x)=1$ |
| $e_3=e_4$, $\delta_{13}=1$ | $0$ | $\beta_{12}(x)\oplus\ell_{34}(x)=1$ |
| $e_3=e_4$, $\delta_{13}\ge2$ | $0$ | $\beta_{12}(x)=1$ |

This is the case $m=4$ of [[S3680]] and [[S3681]] (the two tables agree: $(m_1,m_2)$ is $(1,\mathbf 1_{\delta_{34}=1})$, $(0,1)$, $(0,0)$ in the first three rows), and [[S3682]] in the last two.

**S3343 part 1 needs no new card.** It is [[S3683]] at $m=4$: with $2\rho$ the rank of $B_{\beta_{12}}$ on $\operatorname{dir}(A_{1234})\cap W_{12}^0$, $|A_{1234}\cap(U_{\le T_*}\cup\mathrm{Ov}_5(H_{\mathrm{deep}}))|\ge\frac12(1-2^{-\rho})|A_{1234}|$, and $\rho\ge r_{12}-c$ for $c=\operatorname{codim}_{A_{12}}(A_{1234})$ by [[S2860]](2). The depth floor $e_1\ge e_{\mathrm{sh}}+3$ is the one S3343 dropped; [[S3689]] shows it cannot be lowered. For $e_3>e_4$ it is automatic.

**S3343 part 3 needs no new card either.** The only true form is the density form: [[S3684]] at $m=4$. With $d=\dim A_{1234}$, $2^d\ge16D_k(d)$, $2^d\ge16|L|2^{T_*}$, [[S3683]] gives the route's (1b): at least $\frac18|A_{1234}|$ lies in $\mathrm{Ov}_5$ off $\Lambda_k\cup U_{\le T_*}$, and pigeonhole gives a fifth piece with codimension at most $\lceil\log_2(|H_{\mathrm{deep}}|-4)\rceil+3$ in $A_{1234}$.

## 2. S3690 and the failure of S3343 part 2

**S3690.** Let $B\subseteq A_{12}$ be a non-empty subflat of codimension $c$, and let $\mathcal F$ be a family of affine flats $F\subseteq B$, each inside one set $\{\ell_{12}=a,\ \beta_{12}\oplus\ell'=b\}$ ($a,b,\ell'$ may depend on $F$). Then $|F|\le2^{c-r_{12}}|B|$ for every $F$, so $|\mathcal F|\ge2^{r_{12}-c}|S|/|B|$ for every $S\subseteq\bigcup\mathcal F$.

*Proof.* [[S2860]](4) gives $|F|\le2^{d_{12}-r_{12}}=2^{c-r_{12}}|B|$. Count. $\square$

Three separate failures of S3343 part 2, each with $d_{34}=c$:

- *Count, small $\Omega$ (the review's case).* If $\Omega_T^\circ$ is one point, one flat covers it. Nothing forces $|\mathcal F_T|\ge2^{r_{12}-c}$.
- *Count, full level set.* Take $B=A_{12}=\mathbb F_2^4$, $\ell_{12}\equiv0$, $\beta_{12}=x_1x_2+x_3x_4$, so $r_{12}=2$, $c=0$. The level set $\{\beta_{12}=0\}$ has 10 points and is the union of the three planes $\{x_1=x_3=0\}$, $\{x_2=x_4=0\}$, $\operatorname{span}\{(1,1,1,1),(1,0,0,1)\}$, which meet pairwise in $0$. So three flats cover it and $3<2^{r_{12}-c}=4$; S3690 gives $\ge10/4$, hence $\ge3$. So the sealed count does not follow from isotropy even when $\Omega_T^\circ$ fills the slice. (This is a statement about the quadric; no decomposition realising such a cell is claimed.)
- *Codimension.* The sealed $\operatorname{codim}_{A_{1234}}(F)\ge r_{12}-d_{34}+1$ is false when $\ell_{12}$ is constant on $A_{12}$: for $\beta_{12}=x_1x_2$ on $\mathbb F_2^2$ ($r_{12}=1$, $c=0$), the line $\{x_1=0\}$ lies in $\{\beta_{12}=0\}$ with codimension $1<2$. The correct bound is $r_{12}-c+\operatorname{codim}_{W_{12}}(W_{12}^0)$.

S3343 part 3 fails too: its hypotheses hold vacuously if $A_{1234}\subseteq U_{\le T_*}$ (then $\Omega_T^\circ=\emptyset$, and $(A_{1234}\cap H_T)\setminus U_{\le T_*}=\emptyset\subseteq\Omega_T^\circ$), with no constraint between $d_{34}$ and $r_{12}$. A density hypothesis is needed: section 1, contrapositive.

S3343 part 1 as sealed also needs $e_1\ge e_{\mathrm{sh}}+3$: at $e_1=e_{\mathrm{sh}}+2$, $e_3=e_4=e_{\mathrm{sh}}+1$ the only lock is modulo $\varpi^2$, which leaves $\beta_{12}$ free (the review's counterexample to S3341).

Route Theorem 2.1(2) is a different statement, a volume count over the 4-flats inside a non-isotropic $A_{123}$. It is [[S3683]] (contrapositive) plus S3690-style counting: each $A_{1234}$ avoiding the forcing has $c\ge r_{12}$, so $|A_{1234}|\le2^{d_{123}-(r_{12}-c_3)}$. No sealed card invokes it, so it gets no card.

## 3. S3691: branch-2 identity, sharp threshold

**S3691.** Let $e_1=e_2=e_3+1=e_4+1$ with $e_1\ge e_{\mathrm{sh}}+5$, and $c_{l_1}-c_{l_2},\,c_{l_3}-c_{l_4}\in\varpi^{5-e_1}R$. Every $x\in\Omega_T^\circ$ with $\ell_{34}(x)=1$ has $\tau_{l_2}(x)=\tau_{l_1}(x)$ and $\tau_{l_1}(x)+\tau_{l_2}(x)+\varpi(\tau_{l_3}(x)+\tau_{l_4}(x))=0$ in $\mathbb Z[i]$.

*Proof.* Lemma 1 (row 4) gives $\ell_{12}=0$, $\beta_{12}=0$, so $\tau_2=\tau_1$ and $\tau_1+\tau_2=-i\varpi^2\tau_1$. By (F2), $\tau_3+\tau_4=\varpi v$ with $v=(-i)^{\beta_{34}}\tau_3\in\mu_4$. Since $\varpi^{-e_{\mathrm{sh}}}R\subseteq\varpi^{5-e_1}R$, (F4) and the two coefficient differences give
$$c_{l_1}(\tau_1+\tau_2)+c_{l_3}(\tau_3+\tau_4)=\varpi^{2-e_1}(-ia_1\tau_1+a_3v)\in\varpi^{5-e_1}R.$$
So $-ia_1\tau_1+a_3v\in\varpi^3R$, and $a_1\equiv a_3\equiv1$ with (F3) gives $v=i\tau_1$. Then $\varpi(\tau_3+\tau_4)=\varpi^2v=2i\cdot i\tau_1=-2\tau_1=-(\tau_1+\tau_2)$. $\square$

*Threshold.* At $e_1=e_{\mathrm{sh}}+4$ the argument gives only $v=\pm i\tau_1$, and $v=-i\tau_1$ passes every congruence: with $e_{\mathrm{sh}}=0$, $c_{l_1}=c_{l_2}=\varpi^{-4}$, $c_{l_3}=c_{l_4}=\varpi^{-3}$ and $(\tau_1,\tau_2,\tau_3,\tau_4)=(1,1,1,-i)$ the sum $\sum_jc_{l_j}\tau_j=-1$ lies in $R$, while $\tau_1+\tau_2+\varpi(\tau_3+\tau_4)=4\ne0$. By [[S3688]] (all flats $\mathbb F_2^n$, constant phases, one block; scale by $\varpi^{-e_{\mathrm{sh}}}$ for general $e_{\mathrm{sh}}$) this is a genuine decomposition with this pattern on $\Omega_T^\circ$. So the route's reach $H_{\ge e_{\mathrm{sh}}+3}$ in Theorem 4.1(2b) is too generous by one, and the "exact $\mathbb Z[i]$ collapse" of S3348 part 1 is false even for $\tau\in\mu_4^4$: this tuple is a non-zero element of $\varpi^4R$, so it satisfies the sealed congruence modulo $\varpi^3$.

The Branch 1 congruence of S3348 is not repaired. With the unit restored it reads $(a_1-a_2)+\varpi\omega_{13}(a_3-a_4)\equiv0\pmod{\varpi^{e_1-e_{\mathrm{sh}}}}$ on $\omega_{12}=\omega_{34}=-1$; modulo $\varpi^3$, in the normalized setting, both terms vanish on their own, so the clause says nothing, and nothing uses it. The substantive content is the anti-alignment of both pairs under coherent coefficients, route Theorem 1.2(3) (05a's S3341 and its successors).

## 4. S3692: type 2+1+1 identity

**S3692.** Let $e_1=e_2>e_3>e_4$ with $e_4\ge e_{\mathrm{sh}}+3$, $\delta_{13}\in\{1,2\}$, $c_{l_1}-c_{l_2}\in\varpi^{3-e_4}R$, $c_{l_3}-\varpi^{\delta_{13}}c_{l_1}\in\varpi^{3-e_4}R$. If $\Omega_T^\circ\ne\emptyset$ then $\delta_{34}\in\{1,2\}$, and every $x\in\Omega_T^\circ$ has $\tau_1+\tau_2+\varpi^{\delta_{13}}\tau_3+\varpi^{\delta_{13}+\delta_{34}}\tau_4=0$ in $\mathbb Z[i]$.

*Proof.* By Lemma 1 and (F2), $\tau_1+\tau_2=\varpi^{\delta_{13}}u$ with $u\in\mu_4$. Put $D=\varpi^{\delta_{13}}c_{l_1}=\varpi^{-e_3}a_1$. By (F4), which lands in $\varpi^{-e_{\mathrm{sh}}}R\subseteq\varpi^{3-e_4}R$, and the two hypotheses,
$$D(u+\tau_3)+c_{l_4}\tau_4\in\varpi^{3-e_4}R.$$
As $v(c_{l_4})=-e_4$, this forces $u+\tau_3\ne0$ and $v(D(u+\tau_3))=-e_4$, so $v(u+\tau_3)=\delta_{34}\in\{1,2\}$ by (F2). Write $u+\tau_3=\varpi^{\delta_{34}}u'$, $u'\in\mu_4$. Then $\varpi^{-e_4}(a_1u'+a_4\tau_4)\in\varpi^{3-e_4}R$, so $\tau_4=-u'$ by (F3). Therefore the sum equals $\varpi^{\delta_{13}}(u+\tau_3)+\varpi^{\delta_{13}+\delta_{34}}\tau_4=\varpi^{\delta_{13}+\delta_{34}}(u'+\tau_4)=0$. $\square$

This is route Theorem 3.3(2) with its coefficient hypotheses stated, and the card-level replacement of S3348 part 2. The sealed threshold $e_1-e_{\mathrm{sh}}\ge\delta_{13}+\delta_{34}+2$ is one short: $(\tau_1,\dots,\tau_4)=(1,i,i,1)$ with $\delta_{13}=\delta_{34}=1$ gives $1+i+\varpi i+\varpi^2=4i\ne0$, a non-zero element of $\varpi^4R$. S3692's $e_4\ge e_{\mathrm{sh}}+3$ is $e_1-e_{\mathrm{sh}}\ge\delta_{13}+\delta_{34}+3$, and it is sharp: $e_{\mathrm{sh}}=0$, $c=(\varpi^{-4},\varpi^{-4},\varpi^{-3},\varpi^{-2})$, this $\tau$, deep sum $\varpi^{-4}\cdot4i=-i\in R$, realised by [[S3688]] as before. Here $e_4=e_{\mathrm{sh}}+2$, both coefficient hypotheses hold exactly, and the identity fails.

## 5. S3693: shift webs, and what route Theorem 4.1 needs

**S3693.** Let $d:H_{\mathrm{deep}}\to\mathbb Q(i)$ be any function with $c_l-d_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ for all $l$. Put $\widetilde G_d:=\sum_{l\in H_{\mathrm{sh}}}c_l\tau_l\mathbf 1_{A_l}+\sum_{l\in H_{\mathrm{deep}}}(c_l-d_l)\tau_l\mathbf 1_{A_l}$ and $\Delta_d:=\{x\notin U_{\le T_*}:\sum_{l\in T_{\mathrm{deep}}(x)}d_l\tau_l(x)\ne0\}$. Then $\widetilde G_d=\mathbf 1_{\Lambda_k}$ off $U_{\le T_*}\cup\Delta_d$, and at $T_*=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$,
$$\binom nk\le|L|\,D_k(T_*)+h_{\Delta_d}(k).$$

*Proof.* For $x\notin U_{\le T_*}$ no piece of $L$ is active, so $\mathbf 1_{\Lambda_k}(x)-\widetilde G_d(x)=\sum_{l\in T_{\mathrm{deep}}(x)}d_l\tau_l(x)$. Every flat of $\widetilde G_d$ has dimension $>T_*$ and coefficient in $\varpi^{-(e_{\mathrm{sh}}+2)}R$. Now apply [[S0052]] to $\widetilde G_d$ with exceptional set $U_{\le T_*}\cup\Delta_d$, word for word as in the last line of the proof of [[S2880]](3) (route 30, Theorem 1.1); that proof uses of its coefficients only these two properties, the $d$ of S2880 being $c_{r_{\mathcal K}}$ on $\mathcal K$ and $0$ elsewhere. $\square$

*Rooted forests give admissible $d$.* Let $\mathcal P$ be a partition of $H_{\ge e_{\mathrm{sh}}+3}$ into classes of constant depth with internal differences in $\varpi^{-(e_{\mathrm{sh}}+2)}R$ and chosen roots $r_{\mathcal K}$ (for instance $\equiv_{\mathrm{sh}}$-classes of [[S2952]]). Let $p$ be a parent map on a subset of $\mathcal P$, without cycles, with $e_{p(\mathcal K)}>e_{\mathcal K}$ and $c_{r_{\mathcal K}}-\varpi^{e_{p(\mathcal K)}-e_{\mathcal K}}c_{r_{p(\mathcal K)}}\in\varpi^{-(e_{\mathrm{sh}}+2)}R$. If $\mathcal K_*$ is the end of the $p$-chain of $\mathcal K$, put $d_l:=\varpi^{e_{\mathcal K_*}-e_{\mathcal K}}c_{r_{\mathcal K_*}}$ for $l\in\mathcal K$, and $d_l:=0$ on $H_{\le e_{\mathrm{sh}}+2}$. Telescoping along the chain gives $c_l-d_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$. Two classes on one tree have $d_{\mathcal K'}=\varpi^{e_{\mathcal K}-e_{\mathcal K'}}d_{\mathcal K}$, so:

- on a cell as in S3691 with both pairs in single classes on one tree, $\sum_{l\in T}d_l\tau_l=d_{\mathcal K_{12}}(\tau_1+\tau_2+\varpi(\tau_3+\tau_4))=0$ on $\{\ell_{34}=1\}$;
- on a cell as in S3692, likewise $=0$;
- on any point where $T_{\mathrm{deep}}(x)\cap\mathcal K$ splits into anti-aligned pairs for each $\mathcal K$, the sum is $0$ ([[S2880]](3c)).

Those points are outside $\Delta_d$. This is the true form of the "zero-cost absorption" of S3348 part 3.

*Three gaps in the route's Theorems 4.1 and 6.3.* (a) Route 4.1(1) takes an undirected spanning forest. Going up an edge divides by $\varpi^{\delta}$: if two descending chains from classes of equal depth merge after total drop $s\ge3$, their roots are only known to agree in $\varpi^{-(e_{\mathrm{sh}}+s)}R$, so $\tilde c_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ is unjustified. Hence the parent map above. (b) The sealed [[S3062]] is an amplitude statement on $\Sigma^n_k$, not the congruence route 4.1 cites. The congruence holds, by the proof of S3692: on a non-empty pure 3-cell with $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$, $\delta_{13}\in\{1,2\}$, $e_3\ge e_{\mathrm{sh}}+3$, one gets $\tau_1+\tau_2+\varpi^{\delta_{13}}\tau_3=0$ and $c_{l_3}-\varpi^{\delta_{13}}c_{l_1}\in\varpi^{-e_{\mathrm{sh}}}R$ ([[S2401]] supplies $\tau_1+\tau_2=\varpi^{\delta_{13}}u$). (c) Route 6.3 adds high-cell corrections $\tilde h_{S,a}$ supported on $A_{S,a}$. A low fibre $(T,a)$ with a high sub-tuple $S\subset T$ lies inside $A_{S,a|_S}$ and receives that correction, so $\Delta_T\equiv0$ no longer gives exactness there. The family $\mathcal F^{\max}_{\mathrm{lo,unlinked}}$ must keep such fibres. S3693 carries no high corrections and is not affected; it trades the $\binom M3$-type low family of [[S2942]] for $h_{\Delta_d}(k)$.

## 6. S3694: atom lock law

**S3694.** Let $m\ge1$, $T\in\binom{H_{\mathrm{deep}}}m$, $\zeta\in\mu_4^m$, $\zeta_1=1$, $Q_T(\zeta):=\{x\in A_T:\tau_{l_j}(x)\equiv\zeta_j\tau_{l_1}(x)\pmod{\varpi^{e_j-e_{\mathrm{sh}}}R}\ \forall j\}$. If $\Omega_T^\circ\cap Q_T(\zeta)\ne\emptyset$ then $\sum_j\zeta_jc_{l_j}\in\varpi^{-e_{\mathrm{sh}}}R$.

*Proof.* At $x$ in the intersection, $\sum_jc_{l_j}\tau_{l_j}(x)=\tau_{l_1}(x)\sum_j\zeta_jc_{l_j}+\sum_jc_{l_j}(\tau_{l_j}(x)-\zeta_j\tau_{l_1}(x))$. The left side is in $\varpi^{-e_{\mathrm{sh}}}R$ by (F4), the last sum by the definition of $Q_T(\zeta)$ and $v(c_{l_j})=-e_j$, and $\tau_{l_1}(x)$ is a unit. $\square$

The contrapositive is clause 1 of S3356 and the "phantom" half of S3350(2), S3353(II), S3355(1). The exact atom $\{\tau_{l_j}=\zeta_j\tau_{l_1}\}$ is contained in $Q_T(\zeta)$.

## 7. S3351: the two defects of the surgery

Write $G=\sum_lc_l\tau_l\mathbf 1_{A_l}$, $Q=\bigcap_{j\ge2}B_{l_1l_j}(\zeta_j)$, and $G'=G-\sum_{j\ge2}c_{l_j}\tau_{l_j}\mathbf 1_{B_{l_1l_j}}$ (the replacement in clause 3).

*Defect 1, crosstalk outside $Q$.* For $x\in B_{l_1l_j}\setminus Q$ with $l_1,l_j\in T_{\mathrm{deep}}(x)$ the value changes by $-c_{l_j}\tau_{l_j}(x)$, of valuation $-e_j<-e_{\mathrm{sh}}$. Clause 2 excludes only cells missing $l_1$; a pure 2-cell $\{l_1,l_j\}$ inside $B_{l_1l_j}\setminus Q$, or a pure 3-cell through $l_1,l_j$, is hit. (On a pure 2-cell with $e_j\ge e_{\mathrm{sh}}+3$ this needs $\zeta_j=-1$ by [[S2342]](2), which is the locked atom of Type $(2+2)$ with $\delta\ge2$.)

*Defect 2, on $Q$ itself.* $G'(x)$ keeps $c_{l_1}\tau_{l_1}(x)$ on $Q$ while the $T_m$-part of $G$ is shallow there. To restore the value one must subtract $c_{l_1}\tau_{l_1}\mathbf 1_Q$ modulo $\varpi^{-e_{\mathrm{sh}}}R$, a deep term on $Q$. The card's adjustment "by $\sum_{j=1}^m\zeta_jc_{l_j}$" is shallow only because it includes $j=1$; the term actually needed is $\sum_{j\ge2}\zeta_jc_{l_j}\equiv-c_{l_1}$. So the $m$-way set $Q$ is needed with a deep coefficient, contradicting "no $m$-way flat". The same computation refutes S3348 part 3 literally: on $\Omega_{T_4}^\circ\cap Q_{T_4}(\zeta)$ every indicator in $\Delta_{T_4}$ equals $1$, so $\Delta_{T_4}(x)=c_{l_1}\notin\varpi^{-e_{\mathrm{sh}}}R$.

*Both defects are realised.* Use [[S3688]] with $E=e_{\mathrm{sh}}$ and a coordinate $w$: pieces $l_1,l_2$ on $\mathbb F_2^n$ and $l_3,l_4$ on $\{w=0\}$, constant phases $\tau=(1,-1,1,-1)$, $c=(\varpi^{-E-3},\varpi^{-E-3},\varpi^{-E-1},\varpi^{-E-1})$. The deep sum is $0$ everywhere, so $H_{\mathrm{deep}}=\{l_1,\dots,l_4\}$ and, off $\Lambda_k$, $\{w=1\}$ is the pure 2-cell $\{l_1,l_2\}$ and $\{w=0\}$ the pure 4-cell, a Type $(2+2)$ cell with $\delta=2$. Take $\zeta=(1,-1,1,-1)$: locked, with $Q=\{w=0\}$. Then $B_{l_1l_2}(-1)=\mathbb F_2^n\supsetneq Q$. On $\{w=1\}$, $G=0$ while $G'=c_{l_1}$: Defect 1. On $Q$, $G'=c_{l_1}$ again, modulo nothing: Defect 2. And $\Delta_{T_4}=c_{l_1}$ on $Q$, so S3348 part 3 is false in a genuine decomposition.

*What survives.* Clause 2 is a true support statement with no use. Clause 1 is true for $e_j-e_{\mathrm{sh}}\in\{1,2\}$ (one flat or empty) with no use. The deep sum on a locked atom is a shallow multiple of $\tau_{l_1}$: that is [[S3346]](1). Route Theorem 5.2(1) is [[S3260]](1), refereed. Route Theorem 5.2(2),(3) belong to the S3262, S3264, S2981 family. So S3351 gets no successor.

## 8. S3356, S3357, S3358: what survives outside the toy model

| card, clause | status of the clause | where the true content lives |
|---|---|---|
| S3356(1) | true | S3694 |
| S3356(2) | false, section 7 | none |
| S3356(3) | true, restatement | [[S3346]] |
| S3356(4) | unjustified: needs $r\le k-1$, but $\dim A_l>T_*\ge k$ leaves $r_{12}$ unbounded; rests on (2) | none |
| route 6.3 | gap (c) of section 5 | S3693, without high corrections |
| S3357(1) | toy: nothing bounds $\dim A_{12}$ by $14$ or below by $10$ | none |
| S3357(2), first bullet | true without $M\le6$, for $e_1\ge e_{\mathrm{sh}}+3$ | [[S3683]] |
| S3357(2), second bullet | phantom half true; absorption false | S3694; [[S3346]] for 5-cell extinction |
| S3357(3),(4) | rest on (2) and on $M\le6$; $\mathrm{Ov}_5=\emptyset$ for $M\le4$ is trivial | none |
| route 7.1 | gap (c), and (i) sits on route 5.2 | [[S2947]](2), [[S2955]](2) with "unpaired" |
| S3358(1),(2) | toy: "ambient dimension $2k$", fixed numerical bounds on $r_{12}$ and $\dim A_{12}$ | [[S3346]] at $m=3$ for the leapfrog |
| route 7.2 | (1) is [[S2947]](1); (2) rests on routes 4.1, 5.2, 6.2, 6.3 | none new |

No clause of S3357 or S3358 is proved outside the toy model and absent from the ledger, so neither gets a successor. The rank clauses are not merely unproved: [[S3689]] with $r=6$ at $k=7$ (or $r=3$ at $k=3$) is a decomposition with $M=|H_{\mathrm{deep}}|=4$ and a 4-tuple of half-rank $r$ on $\operatorname{dir}(A_T)\cap W_{12}^0$, so $r_{12}\ge r$ exceeds the sealed ranges $\{0,\dots,5\}$ and $\{0,1,2\}$.
