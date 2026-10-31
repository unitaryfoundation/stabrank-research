# P02 note: sunflower and ambient slicing (round 38)

Proofs for S3366, S3369, S3265, S3276, S3277 and the new cards S4330-S4334. A reader needs only this file and the cards cited. Status of each cited card was checked; every cited card is `refereed` unless said otherwise.

Conventions. $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $v=v_\varpi$, $v(2)=2$. $\dim\emptyset=-1$, and a maximum over the empty set is $-1$. $A^{(k)}=\mathrm{aff}(A\cap\Lambda_k)$ (S3703). $g_T^H=\sum_{l\in T}c_l\tau_l$ on $A_T$ (S2621). The restriction of a Clifford phase to a subflat is a Clifford phase: compose with an affine parametrisation.

## S3366 {#s3366}

**Outcome A.** Both clauses are proved as sealed.

Reading: $\dim\emptyset=-1$ and $\max\emptyset=-1$, as in route 06 and S3708. This matters only for $M=1$ and for pieces missing $A_{l_1}^{(k)}$. $p_{\max}(\emptyset)=0$. "Maximal subset" means maximal under inclusion, so a maximum-size subset is covered. Such a subset exists since $g_\emptyset^H=0$.

### Clause 1

Put $B:=d_{\max}^{(2)}(l_1)+\lceil\log_2M\rceil+3$. Since $d_{\max}^{(2)}\ge-1$, we have $B\ge2$.

Let $\mathcal X=\{x_1,\dots,x_p\}\subseteq A_{l_1}\cap\Lambda_k$ be a sunflower. If $p\le2$ then $p\le B$. Let $p\ge3$. With $\iota$ as in S3360, put
$$F:=\{\iota(c):c\in\mathrm{Odd}(\mathbb F_2^p),\ c_1=c_2=1\}.$$
This is an affine flat of size $2^{p-3}$, since $\iota$ is an affine bijection and the free part $(c_3,\dots,c_p)$ ranges over the odd vectors of $\mathbb F_2^{p-2}$. Every such $c$ has $|c|\ge3$, so $F\cap\Lambda_k=\emptyset$ by S3360(1). By S3703 with $A=A_{l_1}$ and $I_A=[p]$, $F\subseteq F_p\subseteq A_{l_1}^{(k)}$.

Let $y\in F$. Then $y\in A_{l_1}$ and $\mathbf 1_{\Lambda_k}(y)=0$, so $0=c_{l_1}\tau_{l_1}(y)+\sum_{l\ne l_1}c_l\tau_l(y)\mathbf 1_{A_l}(y)$. The first term is non-zero, so $y\in A_{l_2}$ for some $l_2\ne l_1$. In particular $M\ge2$. By pigeonhole some $l_2\ne l_1$ has $|F\cap A_{l_2}|\ge2^{p-3}/(M-1)\ge2^{p-3-\lceil\log_2M\rceil}$. A non-empty intersection of flats is a flat, so
$$d_{\max}^{(2)}(l_1)\ge\dim(A_{l_1}^{(k)}\cap A_{l_2})\ge\dim(F\cap A_{l_2})\ge p-3-\lceil\log_2M\rceil.$$
So $p\le B$ in all cases, which is the first bound.

If $E:=A_{l_1}\cap\Lambda_k\ne\emptyset$, the last sentence of S4302(1) gives $|E|\le k!\,p_{\max}(E)^k\le k!\,B^k$. If $E=\emptyset$ the bound is trivial, since $B>0$.

Small example: $n=3$, $k=1$, $\mathbf 1_{\Lambda_1}=\mathbf 1_{\mathrm{Odd}}-\delta_{111}$, $l_1$ the odd flat. Then $d_{\max}^{(2)}=0$, $M=2$, $B=4$, $p_{\max}=3$, $|E|=3$. The proof gives $p\le3$ with $\lceil\log_2(M-1)\rceil$ in place of $\lceil\log_2M\rceil$, which is tight here.

### Clause 2

Keep the notation of the card and write $m:=|T_{\mathrm{act}}|\ge1$, $\delta:=\delta(s')$, $h:=g_{T_{\mathrm{act}}}^H|_{F'}$.

*Non-vanishing.* If $F'=\emptyset$ then $T_{\mathrm{phant}}=T$, which is excluded. If $h\equiv0$ then $g_T^H|_{F'}=g_{T_{\mathrm{phant}}}^H|_{F'}+h\equiv0$, and $T\supsetneq T_{\mathrm{phant}}$ contradicts maximality. So $h\not\equiv0$, and $g_T^H=h$ on $F'$.

*Support.* S2620(3) with $A=F'$, $T=T_{\mathrm{act}}$, $\mathcal S=\mathbb C\setminus\{0\}$ gives $|\mathrm{supp}\,h|\ge2^{d'-3(m-1)}$. S4103(3)(a) with $A=F'$, $s=m$ gives $|\mathrm{supp}\,h|\ge2^{d'-12\sqrt{m\log_2(2m)}}$. Hence $|\mathrm{supp}\,h|\ge2^{u}$ with $u:=d'-\psi_*(m)$. Neither card needs a hypothesis relating $d'$ to the degree of $\mathbf 1_{h\ne0}$. This is why the review's gap does not arise: no pinning of coordinates and no use of S3365(2) or S2882 is made. S2882(1) is about $g_{\mathrm{full}}$, and $T_{\mathrm{act}}$ need not be all pieces containing $F'$; S4103(3)(a) has no such restriction.

*Off-layer support.* The hypothesis reads $u>T_*+\lceil\log_2M\rceil+\delta$, and $T_*\ge1$, so $u\ge\lceil\log_2M\rceil+\delta+2$. Let $Y:=\mathrm{supp}(h)\setminus\Lambda_k$. By S3360(1), $F_p\cap\Lambda_k=\mathcal X$, so $F'\cap\Lambda_k=A_T\cap\mathcal X$ has $s'$ points and $|Y|\ge2^u-s'$. We claim $|Y|\ge2^{u-\delta}$.

- $s'=0$: clear.
- $s'=1$: $\delta=1$, $u\ge2$, and $2^u-1\ge2^{u-1}$.
- $s'\ge2$: $\delta=2$, so $u\ge\lceil\log_2M\rceil+4\ge4$ and $2^{u-2}\ge4M\ge4m$, since $m\le|T|\le M$. S3703 with $A=F'$ gives $2^{s'-1}\le2^{d'}$, so $s'\le d'+1=u+\psi_*(m)+1\le(u+1)+(3m-3)$. Now $u+1\le2^{u-1}$ for $u\ge3$, and $3m-3\le4m\le2^{u-2}$. So $s'\le3\cdot2^{u-2}$, which is the claim.

*Covering.* Let $y\in Y$. Then $y\in A_T$, $y\notin\Lambda_k$, $g_T^H(y)=h(y)\ne0$, and exactness at $y$ reads $0=g_T^H(y)+\sum_{l\notin T}c_l\tau_l(y)\mathbf 1_{A_l}(y)$. So $y\in A_l$ for some $l\in[M]\setminus T$. As $Y\ne\emptyset$, $M>|T|$, and by pigeonhole some $l'\notin T$ has
$$|F'\cap A_{l'}|\ge|Y|/(M-|T|)\ge2^{u-\delta-\lceil\log_2M\rceil}.$$
So $F'\cap A_{l'}$ is a non-empty flat with $\dim(F'\cap A_{l'})\ge u-\delta-\lceil\log_2M\rceil>T_*$. Hence $\dim A_{l'}>T_*$, that is $l'\in H\setminus T$. With $T'=T\cup\{l'\}$, $F_p\cap A_{T'}=F'\cap A_{l'}$, which is the first inequality of the display.

*Second inequality.* $m\mapsto3(m-1)$ and $m\mapsto\lceil12\sqrt{m\log_2(2m)}\rceil$ are non-decreasing, so $\psi_*$ is, and $|T_{\mathrm{act}}|\le|T|$. Also $\delta\le2$. $\square$

Range check. $M=1$: then $T=\{1\}$, $T_{\mathrm{act}}=T$, and the proof shows the hypothesis cannot hold (it would give $M>|T|$). $m=1$: $\psi_*(1)=0$, and $h$ is nowhere zero.

Uses, as they stand after this proof: S2620(3), S2621 (notation), S3360(1), S3703, S4103(3)(a), S4302(1). The route's S0425, S2142, S2240, S2303, S2822, S2882, S3365 are not needed.

## S3369 {#s3369}

**Outcome B.** Clause 1 is false as sealed, in two independent places. Clauses 2, 3 and the first half of the first bullet are true, and live cards hold them: S3706, S3708, summed in the new card S4330.

Readings. The setting names S3101, S3102, S3105, S3367 (deprecated) and S3091, S3093 (refuted). I read: $k=7$, $T:=T_*^{(2)}=a+24$ with $a=\lceil\log_2\binom n7\rceil$; $L,H,U$ at cutoff $T$; $H_{\ge s}$ as in S3102; $E^{\mathrm{np}}(A_{T_0},\mu)$ as in S3367(3), that is any subset of $(A_{T_0}\cap\mathrm{Ov}_\mu(H)\setminus U)\cap\Lambda_k$ whose sunflower hulls have $g_{T_0}^H\not\equiv0$. $H_{\mathrm{deep}}$ and $e_{\mathrm{sh}}$ are not fixed by the text. Since the hub is $T_0\subseteq H_{\ge3}$, the natural reading is $H_{\mathrm{deep}}=H_{\ge3}$, $e_{\mathrm{sh}}=2$ (S3625, Description).

### Counterexample 1: the per-hub bound of the second bullet

The sealed $d_{\max}^{(4)}$ ranges over $H_{\ge1}\setminus T_0$, while S3708 needs all of $H\setminus T_0$. A piece of depth at most $0$ is invisible to the sealed maximum and can carry the forced large intersection.

Take $n=4096$. Then $2^{71}<\binom{4096}7<2^{72}$, so $a=72$, $T=96$. Let $m=97$, $N=n-m=3999$, $B=\{x:x_i=0\ \forall i>N\}$, $V=\{x:x_i=0\ \forall i\le N\}$, $E=\Lambda_7\cap B$, so $|E|=\binom N7$. The pieces, all with $c_l\in\mathbb Q(i)\setminus\{0\}$, are:

- $l_1,l_2,l_3$ on $B$, phase $1$, coefficients $\varpi^{-4}$, $i\varpi^{-4}$, $1-\varpi^{-3}$; they sum to $\varpi^{-3}+1-\varpi^{-3}=1$;
- $l^*$ on $B$, phase $1$, coefficient $-1$;
- for $x\in E$, $w\in\mathbb F_2^m$: a piece on $x+V$ with phase $x+v\mapsto(-1)^{w\cdot v}$ and coefficient $2^{-m}$; summed over $w$ these give $\delta_x$;
- for $y\in\Lambda_7\setminus B$: the point piece $\delta_y$.

The sum is $\mathbf 1_{\Lambda_7}$. The point pieces are low, $U=\Lambda_7\setminus B$, the others have dimension $\ge97>T$. Depths: $e=4,4,3$ on $T_0=\{l_1,l_2,l_3\}\subseteq H_{\ge3}$, $0$ on $l^*$, and $2m$ on the pieces $x+V$. So $H_{\ge1}\setminus T_0$ is the set of pieces on the flats $x+V$, and each meets $A_{T_0}^{(7)}\subseteq B$ in the single point $x$. Thus $d_{\max}^{(4)}(T_0)=0$ and we may take $d_4^*=0$.

Every $x\in E$ lies off $U$, in three pieces of $H_{\ge3}$ and in more than four of $H_{\ge1}$, so $E\subseteq\mathcal E_4^{\mathrm{cut}}$. And $g_{T_0}^H\equiv1$ on $B$, so $E$ is a legal $E^{\mathrm{np}}(A_{T_0},4)$.

Count: $M\le4+2^m\binom n7\le2^{m+a+1}$, so $\lceil\log_2M\rceil\le170$. The sealed bound is at most $5040\cdot(96+170+9)^7=5040\cdot275^7<2^{69.1}$, while $|E|=\binom{3999}7>3993^7/5040>2^{71.4}$. So the sealed inequality fails.

There is no conflict with S3708: $l^*\in H\setminus T_0$ has $\dim(A_{T_0}^{(7)}\cap A_{l^*})=\dim A_{T_0}^{(7)}$, which is large. This example has large $M$, so it refutes the per-hub line and not the displayed sum over all triples. That sum rests on the per-hub line and is left without a proof; I did not try to refute it.

### Counterexample 2: the forcing of the first bullet

Take $n=100$, so $a=34$, $T=58<n$, and read $e_{\mathrm{sh}}=2$. Six pieces on $\mathbb F_2^n$ with phase $1$ and coefficients $\varpi^{-4},i\varpi^{-4},-\varpi^{-3},\varpi^{-1},-\varpi^{-1},1$ sum to $\mathbf 1_{\mathbb F_2^n}$. Add $-\delta_y$ for each $y\notin\Lambda_7$. Let $T_0$ be the first three pieces. Then $H_{\mathrm{deep}}=H_{\ge3}=T_0$, $g_{T_0}^{\mathrm{deep}}\equiv0$, and $U\cap\Lambda_7=\emptyset$. Each $x\in\Lambda_7$ lies in three pieces of $H_{\ge3}$ and five of $H_{\ge1}$, so $\Lambda_7\subseteq\mathcal E_4^{\mathrm{cut}}$. Every sunflower $\mathcal X\subseteq\Lambda_7$ meets the hypothesis, and no point of it lies in $\mathrm{Ov}_4(H_{\mathrm{deep}})$, let alone $\mathrm{Ov}_5$. This is the review's "4th piece of depth 1 or 2".

At $e_{\mathrm{sh}}=0$ the same bullet is true for points of $\mathrm{Ov}_4(H_{\ge1})$: $H_{\mathrm{deep}}=H_{\ge1}$ and S3706 gives five deep pieces. So the two readings differ in truth value, a fault of the card.

### What stands

- "All pure 4-cells are empty on $\mathcal X$" is S3706 with $T_0\subseteq H_{\mathrm{deep}}$, pointwise.
- The per-hub bound with $d$ over $H\setminus T_0$ is S3708 at $m_0=3$: $B=\max(T_*,d)+6+\lceil\log_2M\rceil+3$, matching the sealed $+9$.
- Clauses 2 and 3 are S3708 at $(k,m_0)=(5,2)$, $(9,4)$, with $3(m_0-1)=3,9$, matching the sealed $+6$, $+12$, once $d_{\max}$ is read over $H\setminus T_0$ as in S3367(3). The little-$o$ needs $T_*=O(\log(nM))$, which the setting of S3091 does not give ($T_*(0)$ there is a hull parameter). S4330 states this as a hypothesis.

### S4330 {#s4330}

**Statement.** See the card. **Proof.** For $T_0\in\mathcal T$ let $B(T_0):=\max(T_*,d(T_0))+3(m_0-1)+\lceil\log_2M\rceil+3$. S3708 gives $|E_{T_0}|\le k!\,B(T_0)^k$. Since $0<B(T_0)\le B$, summing over $\mathcal T$ gives the first display, and $|\mathcal T|\le\binom{|H|}{m_0}\le\binom M{m_0}$.

Asymptotics. Fix $k,m_0\ge1$ and let $M=o((n/\log n)^{k/m_0})$ and $\max(T_*,d^*)=O(\log n)$. Then $\log_2M=O(\log n)$, so $B=O(\log n)$, and $\binom M{m_0}k!\,B^k\le M^{m_0}k!\,B^k=o((n/\log n)^k)\cdot O((\log n)^k)=o(n^k)=o(\binom nk)$. $\square$

Example: one hub, $k=1$, $n=3$, $\mathbf 1_{\Lambda_1}=\mathbf 1_{\mathrm{Odd}}-\delta_{111}$, $T_*=1$, $T_0=\{1\}$, $m_0=1$, $E=\Lambda_1$. Here $H\setminus T_0=\emptyset$, $d=-1$, $B=1+0+1+3=5$, and $3\le5$.

## S3265 {#s3265}

**Outcome C.** Clause 1 and clause 2 are false, by explicit decompositions, under every reading I can give the undefined $[v_l]$. The true core is the new card S4331 (two locks under a real gap hypothesis), with S4332 for the elimination.

Readings. $[v_l]$ is defined nowhere in the ledger or the route. The route and the card's Proof Summary use exactly one property: $[v_1]=[v_2]$ means $q_1\equiv q_2$ modulo affine forms on $A_{12}$. **Reading P:** $v_l$ is the class of $q_l$ modulo affine forms, and the Types are by these classes, with no condition on valuations. **Reading V:** in addition the Types are the valuation Types of S2943 (the review's complaint). In both, $\delta=e_{l_1}-e_{\mathrm{sh}}$ with $l_1$ of largest depth, $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$ and $z_r=\lambda_{l_r}-\lambda_{l_1}$ mod 2 as in S2940. The cutoff is any $T_*\ge k$ with $T_*<n$, for instance $T_*^{(3)}$ at large $n$, and $k\ge3$ is odd.

All examples have the same form. Four pieces on $\mathbb F_2^n$ give a function $g$; for every $y$ with $g(y)\ne\mathbf 1_{\Lambda_k}(y)$ add the point piece $(\mathbf 1_{\Lambda_k}(y)-g(y))\delta_y$. This is exact, the point pieces are low, $H=H_{\mathrm{deep}}$ is the four pieces at $e_{\mathrm{sh}}=0$, and $\Omega_T^\circ=\{y:g(y)=\mathbf 1_{\Lambda_k}(y)\}$. Any off-layer zero of $g$ lies in $\Omega_T^\circ$. The number of pieces plays no role in the card.

**Example A (first sentence of clause 1, Reading P).** With $\theta=(-1)^{x_4x_5}$ take
$$\tau=\big(\theta,\ \theta i^{x_1},\ \theta(-1)^{x_2x_3},\ \theta(-1)^{x_2x_3}i^{x_1}\big),\qquad c=\varpi^{-2}(1,1,-1,-1).$$
Then $q_1=q_2$, $q_3=q_4$, $q_1-q_3=x_2x_3$ is not affine, $\delta=2$, and $g=\varpi^{-2}\theta(1+i^{x_1})(1-(-1)^{x_2x_3})$ vanishes where $x_2x_3=0$. So $0$ and $e_1$ lie in $\Omega_T^\circ$, with $z_2=0$ and $z_2=1$. There is no lock of $z_2$. At $e_1$, $\tau_1+\tau_2=\varpi\notin\{0,2\tau_1\}$.

**Example B (clause 2, Type (2+2), Readings P and V).** Let $\theta=(-1)^{x_6x_7}$, $\rho=i^{x_3}(-1)^{x_4x_5}$, $v=(-1)^{x_2}i^{x_3}$ and
$$\tau=\big(\theta,\ \theta(-1)^{x_1},\ \theta\rho,\ \theta\rho v\big),\qquad c=(\varpi^{-2},\varpi^{-2},\varpi^{-1},\varpi^{-1}).$$
Depths are $(2,2,1,1)$, so $\delta=2$ and the valuation Type is $(2+2)$. Also $\tau_4=\theta(-1)^{x_4x_5+x_2+x_3}$, so $q_3-q_4$ and $q_1-q_2$ are affine and $q_1-q_3$ is not. At $e_1+e_2$: $1+(-1)^{x_1}=0$, $v=-1$, so $g=0$. At $e_3$: $\varpi^{-2}\cdot2=-i$, $\varpi^{-1}(1+i)\rho=\rho=i$, so $g=0$. Both points are off-layer, and $\tau_4/\tau_3=v$ is $-1$ at the first and $i$ at the second. So $z_4-z_3$ is not locked, against the sealed "both $z_2=b_{12}^0$ and $z_4-z_3=b_{34}^0$".

**Example C (clause 2, Type (2+1+1), and the last part of clause 1, Readings P and V).** Let $\theta=(-1)^{x_8x_9}$ and
$$\tau=\big(\theta,\ \theta i(-1)^{x_1},\ \theta i^{1+3x_1}(-1)^{x_2+x_4x_5},\ -\theta i^{3x_1+3x_2}(-1)^{x_6x_7}\big),\qquad c=(\varpi^{-3},\varpi^{-3},\varpi^{-2},\varpi^{-1}).$$
Depths are $(3,3,2,1)$, $\delta=3$, the classes of $q_1=q_2$, $q_3$, $q_4$ are distinct modulo affine forms. Write $w=\tau_2/\tau_1$, $\alpha=\tau_3/\tau_1$, $\beta=\tau_4/\tau_1$ and $\rho=\varpi^{-1}(1+w)$, so $g=\theta\varpi^{-2}(\rho+\alpha+\varpi\beta)$. At $x=0$: $\rho=1,\alpha=i,\beta=-1$ and $1+i-\varpi=0$. At $x=e_2$: $\rho=1,\alpha=-i,\beta=i$ and $1-i+i\varpi=0$. At $x=e_1$: $\rho=-i,\alpha=1,\beta=i$ and $-i+1+i\varpi=0$. These are off-layer zeros of $g$, with $(z_2,z_3,z_4)=(1,1,0),(1,1,1),(1,0,1)$. So three parity tuples are active, $|W_T^{\mathrm{lock}}|\le2$ fails, and neither $z_3$ nor $z_4-z_3$ is locked. Also $\tau_1+\tau_2=\tau_1(1\pm i)\notin\{0,2\tau_1\}$ at every point, although $z_2$ is locked here: the route confuses a parity with a sign.

**Example D (depth claim of clause 1, Reading P, phase form).** With $\theta=(-1)^{x_4x_5}$ take $\tau=(\theta,\theta(-1)^{x_1},\theta(-1)^{x_2x_3},\theta(-1)^{x_1+x_2x_3})$ and $c=\frac14(1,1,1,1)$, $n\ge k+5$. Then $g=\theta\mathbf 1_{x_1=0}\mathbf 1_{x_2x_3=0}$, all relative parities vanish, and the sign rows $(\pm1)$ of all four patterns of $(x_1,x_2x_3)$ occur in $\Omega_T^\circ$: three at off-layer zeros, the fourth at a layer point with $x_1=x_2x_3=x_4x_5=0$. So this is a Hadamard atom of S3622, with $\epsilon=4$, and the solution $f=\frac14(1,1,1,1)$ is unique. Its depth is $e_{\mathrm{sh}}+4$, not $\le e_{\mathrm{sh}}+2$. In the constant form of S3262 the quantity $c^{(2)}_{T,a}$ is not a constant on this atom, so the sealed coefficient is not defined.

Why the proof failed. The sealed lock comes from depth, not from classes: Example A has four equal depths and only the sum $z_2+z_3+z_4$ can be locked. The second lock needs a real gap: see S4331.

### S4331 {#s4331}

Setting: S2240 with $c_l\in\mathbb Q(i)^\times$, $e_l=-v(c_l)$, phases as in S2940, $Q=\{l_1,l_2,l_3,l_4\}\subseteq H_{\mathrm{deep}}$, $\Omega_Q^\circ=\{x\notin U_{\le T_*}:T_{\mathrm{deep}}(x)=Q\}\ne\emptyset$, with $e_{l_1}=e_{l_2}>e_{l_3}\ge e_{l_4}$ and $D:=e_{l_1}-e_{l_3}\ge2$, and either (a) $e_{l_3}>e_{l_4}$, or (b) $e_{l_3}=e_{l_4}\ge e_{\mathrm{sh}}+2$.

Facts used. (F1) Every element of $\mu_4$ is $\equiv1$ mod $\varpi$. (F2) For distinct $\xi,\xi'\in\mu_4$, $v(\xi-\xi')=2$ if $\xi'=-\xi$, and $=1$ otherwise. (F3) Since $R/\varpi=\mathbb F_2$, two elements of valuation exactly $j$ differ by an element of valuation $\ge j+1$.

Let $u_r:=\varpi^{e_{l_r}}c_{l_r}\in R^\times$, $G:=e_{l_3}-e_{l_4}\ge0$, $E:=e_{l_3}-e_{\mathrm{sh}}\ge1$. For $x\in\Omega_Q^\circ$ put $\zeta_r=\tau_{l_r}(x)$, $w=\zeta_2/\zeta_1$, $\xi=\zeta_3/\zeta_1$, $\eta=\zeta_4/\zeta_1$. By S2240(1), $\sum_rc_{l_r}\zeta_r=t_{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Multiply by $\varpi^{e_{l_3}}\zeta_1^{-1}$:
$$\varpi^{-D}(u_1+u_2w)+u_3\xi+\varpi^Gu_4\eta\in\varpi^ER.\tag{$*$}$$
In case (a), $G\ge1$, $E\ge G+1\ge2$, and (F1) reduces $(*)$ to: $\varpi^{-D}(u_1+u_2w)$ is a unit. So $v(u_1+u_2w)=D$. In case (b), $G=0$, $E\ge2$, $u_3\xi+u_4\eta\in\varpi R$ by (F1), so $v(u_1+u_2w)\ge D+1$.

*$w$ is constant.* Let $w\ne w'$ occur at two points. In case (a), (F3) gives $v(u_2(w-w'))\ge D+1\ge3$. In case (b), $v(u_2(w-w'))\ge D+1\ge3$ directly. Both contradict (F2). So $\hat u:=\varpi^{-D}(u_1+u_2w)$ is a constant, a unit in (a) and in $\varpi R$ in (b).

*Case (a), parity of $\xi$.* Subtract $(*)$ at two points: $u_3(\xi-\xi')+\varpi^Gu_4(\eta-\eta')\in\varpi^2R$. By (F1), $\eta-\eta'\in\varpi R$, and $G\ge1$, so $\xi-\xi'\in\varpi^2R$. By (F2), $\xi'=\pm\xi$, so $\xi^2$ is constant.

*Case (b), parity of $\omega:=\zeta_4/\zeta_3$.* $(*)$ reads $\hat u+\xi(u_3+u_4\omega)\in\varpi^2R$. So $v(u_3+u_4\omega)=1$ at all points if $v(\hat u)=1$, and $\ge2$ at all points if $v(\hat u)\ge2$. If $\omega'/\omega=\pm i$ at two points, then $(u_3+u_4\omega)-(u_3+u_4\omega')$ has valuation exactly $1$. Two elements both of valuation $1$, or both of valuation $\ge2$, have difference of valuation $\ge2$ (F3). This is a contradiction, so $\omega^2$ is constant.

*Translation.* $(\tau_l/\tau_{l'})^2=(\kappa_l/\kappa_{l'})^2(-1)^{\lambda_l-\lambda_{l'}}$. So $z_2$ is constant, and $z_3$ in (a), $z_4-z_3$ in (b). The two forms are independent on $W_Q$, so $r_{\mathrm{lock}}\ge2$.

*No Hadamard atom.* On an atom, columns $l_1,l_2$ of the sign matrix $N$ of S3622 are proportional, since $\tau_{l_2}/\tau_{l_1}$ is constant on $\Omega_Q^\circ$. So $N$ has rank at most $3$, and a $4\times4$ Hadamard matrix has rank $4$. $\square$

Normalization by S2342(1) multiplies each $\tau_l$ by a constant and does not change any depth, so the conclusions hold for normalized phases.

Sharpness, all at $e_{\mathrm{sh}}=0$. $D=1$ fails in (a), Example C, and in (b), Example B at $(2,2,1,1)$. $E=1$ fails in (b) at $(3,3,1,1)$: take $c=(\varpi^{-3},-\varpi^{-3},\varpi^{-1},\varpi^{-1})$, $\tau_1=\tau_2=\tau_3\equiv1$, $\tau_4=i^{x_1}(-1)^{x_2}$. Then $g=\varpi^{-1}(1+\tau_4)$; the off-layer point $e_2$ has $g=0$ and $\tau_4=-1$, and a layer point with $x_1=1$, $x_2=0$ has $g=1$ and $\tau_4=i$. Test of (a) at $(4,4,2,1)$: $c=(\varpi^{-4},\varpi^{-4},\varpi^{-2},\varpi^{-1})$, $w=1$, $\hat u=-i$; $-i+\xi+\varpi\eta\in\varpi^2R$ holds for $\xi=\pm1$ and fails for $\xi=\pm i$. Test of (b) at $(4,4,2,2)$: $c=\varpi^{-4}(1,-1)$, $\varpi^{-2}(1,1)$ forces $w=1$, then $1+\omega\in\varpi^2R$, so $\omega=\pm1$.

### S4335 {#s4335}

Setting of S3622 with $m=4$, $Q$ with a Hadamard atom $(Q,a)$. Claim: either the four depths are equal, or $\max_{l\in Q}e_l\le e_{\mathrm{sh}}+2$.

$N$ has rank $4$, so the solution of $\sum_{l\in Q}f_l\tau_l=t_{\mathrm{deep}}$ on $\Omega_{Q,a}^\circ$ is unique, and $f_l=c_l$ is a solution. Choose points $x_1,\dots,x_4$ of the atom whose rows form a Hadamard matrix $N_0$, so $N_0^{-1}=\frac14N_0^{\mathsf T}$. With $\tau_l=\eta_l\tau_{l_1}\epsilon_l$ on $A_{Q,a}$ as in S3622, put $f'_l=\eta_lc_l$ and $t'_j=\varpi^{e_{\mathrm{sh}}}t_{\mathrm{deep}}(x_j)\overline{\tau_{l_1}(x_j)}$, which lies in $R$ by S2240(1). Then $\varpi^{e_{\mathrm{sh}}}N_0f'=t'$, so $\varpi^{e_{\mathrm{sh}}}f'=\frac14s$ with $s:=N_0^{\mathsf T}t'\in R^4$. Since $\pm1\equiv1$ mod $2$, all $s_l$ are congruent mod $2R=\varpi^2R$. And $e_l=e_{\mathrm{sh}}+4-v(s_l)$, as $v(4)=4$ and $s_l\ne0$.

If some $v(s_l)\le1$, then congruence mod $\varpi^2$ forces all four valuations equal, so all depths are equal. Otherwise all $v(s_l)\ge2$, that is $e_l\le e_{\mathrm{sh}}+2$ for all $l\in Q$. $\square$

Consequence in the web of S3623. In the second case, $f_{l,Q,a}$ is $c_l$ (for normalized phases), so it lies in $\varpi^{-(e_{\mathrm{sh}}+2)}R$. Since $\tilde c_l$ (S2343(2)) and the 3-level terms $g_{l,S,a|_S}$ (S3623 with $\bar\epsilon=2$ by S3622) lie there too, $g_{l,Q,a}\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ and $e(Q,a)\le e_{\mathrm{sh}}+2$. With S3622 for non-Hadamard atoms and the argument of S3626, in the setting of S3624 at $\mu_0=4$: a 4-cell with an active atom outside $\mathcal H_4$ whose four depths are not all equal has $\dim A_Q\le T_*(e_{\mathrm{sh}}+2)+\Delta_4+3$.

So depths $e_{\mathrm{sh}}+3$, $e_{\mathrm{sh}}+4$ on a Hadamard atom occur only in valuation Type (4). This is the true content of the depth sentence of S3265(1) under Reading V, and it needs no gap. Example with unequal depths: $e_{\mathrm{sh}}=0$, $f'=(\frac12,\frac12,\varpi^{-1},\varpi^{-1})$; on the Hadamard rows the values are $2-i,\ i,\ 0,\ 0$, all in $R$, and the depth is $2$.

### S4332 {#s4332}

This is the true form of the elimination in S3265(2): dropping locked equations at the top level, as S3626 and `attacks/round35-repair/succ-01-note.md` Section 3 say is possible.

Setting of S3624 at $\mu_0=4$, cutoff $T=T_*(e_{\mathrm{sh}}+2)$, phases normalized. Let $\mathcal L$ be the set of $4$-cells $Q$ with $\Omega_Q^\circ\ne\emptyset$ that satisfy the hypotheses of S4331 for some ordering, with that ordering fixed. On $A_Q$ write $z_r=\lambda_{l_r}-\lambda_{l_1}$ mod $2$, affine forms (S2940), and let $\pi_Q:=z_4$ in case (a), $\pi_Q:=z_3$ in case (b). By S4331 the values of $(z_2,z_3,z_4)$ on $\Omega_Q^\circ$ have $z_2$ fixed and, in case (a), $z_3$ fixed, in case (b), $z_4-z_3$ fixed. So $\pi_Q$ separates the active atoms of $Q$, and there are at most two. For an active atom $(Q,a)$ with $Q\in\mathcal L$ put $B_{Q,a}:=\{x\in A_Q:\pi_Q(x)=\pi_Q(a)\}\supseteq A_{Q,a}$, a flat with $\dim B_{Q,a}\ge\dim A_Q-1$. For $Q\notin\mathcal L$ put $B_{Q,a}:=A_{Q,a}$.

Selection: level $3$ as in S3624, and $(Q,a)\in\mathcal H_4\iff\dim B_{Q,a}>T_*(e(Q,a))+\Delta_4$, where $e(Q,a)$ depends only on level $3$. S3623 allows any choice of $\mathcal H_m$, so with this choice $\widetilde G=\mathbf 1_{\Lambda_k}$ off $E$. Let $\widetilde G^\sharp$ be $\widetilde G$ with each top-level flat $A_{Q,a}$, $(Q,a)\in\mathcal H_4$, replaced by $B_{Q,a}$; the phases $\tau_l$ are defined there, since $B_{Q,a}\subseteq A_Q\subseteq A_l$.

*Exactness.* Let $x\in B_{Q,a}\setminus A_{Q,a}$ with $Q\in\mathcal L$, and suppose $x\notin U\cup\mathrm{Ov}_5(H_{\mathrm{deep}})$. Then $Q\subseteq T_{\mathrm{deep}}(x)$ and $|T_{\mathrm{deep}}(x)|\le4$, so $T_{\mathrm{deep}}(x)=Q$, so $x\in\Omega_Q^\circ$. Then the parity tuple of $x$ is that of an active atom, and it has $\pi_Q(x)=\pi_Q(a)$, so it is $a$, that is $x\in A_{Q,a}$. This is a contradiction. So $\widetilde G^\sharp-\widetilde G$ vanishes off $U\cup\mathrm{Ov}_5(H_{\mathrm{deep}})\subseteq E$, and $\widetilde G^\sharp=\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n\setminus E$.

*Closure.* Apply S3621 with $a=a_\#$ to $\widetilde G^\sharp$, as in the proof of S3624 (`attacks/round35-repair/succ-01-note.md`, Theorem 4.1). Pieces of $H_{\mathrm{sh}}$, $H_{\mathrm{deep}}$ and level $3$ are unchanged. A top piece $g_{l,Q,a}\tau_l\mathbf 1_{B_{Q,a}}$ has depth $\le e(Q,a)$ and $\dim B_{Q,a}\ge T_*(e(Q,a))+1\ge a_\#+\lceil\frac k2(e_\alpha+3)\rceil$ with $e_\alpha$ its depth, as $T_*$ is non-decreasing. If $\Lambda_k\subseteq E$ the count below is immediate, since layer points are independent for degree-$k$ evaluation. So $\binom nk\le h_E(k)$, and subadditivity gives the same display as S3624, with $\mathrm{Res}_3,\mathrm{Res}_4$ for this selection.

*Cap.* Let $Q\in\mathcal L$ and let $(Q,a)$ be active and not in $\mathcal H_4$. By S4331 no atom of $Q$ is Hadamard, so S3622 and the depth clause of S3623 give $e(Q,a)\le e_{\mathrm{sh}}+2$. Then $\dim A_Q-1\le\dim B_{Q,a}\le T_*(e_{\mathrm{sh}}+2)+\Delta_4$. $\square$

So every $Q\in\mathcal L$ with $\dim A_Q\ge T_*(e_{\mathrm{sh}}+2)+\Delta_4+2$ has all atoms selected and contributes nothing to $\mathrm{Res}_4$. At $\Delta_4=0$ this is the sealed threshold $T_*^{(3)}+2$, on the corrected class of cells. Reduction at level $3$ is not available, since the $4$-cell level needs vertical containment (S3626, Description).

## S3276 {#s3276}

**Outcome B.** The sealed text overclaims and rests on a deprecated web. S3624 holds the slicing; the new card S4333 holds the caps and the capacity count at every $\mu_0\le8$.

Faults.

1. The web. The sealed web is that of S3263, deprecated. Its corrections are constants on $A_{T,a}$, and the Description of S3623 explains why these fail the exactness hypothesis of S3621 at off-layer points. So "eliminated at zero degree-$k$ closure cost" has no content for that web.
2. Depth. Clause 1 needs depth $\le e_{\mathrm{sh}}+m-1$. At $m=4$ this is false in the phase form: Example D of S3265 has $k$ odd arbitrary, say $k\ge9$, $\mu_0=4$, $\dim A_{T,0}=n$, and the unique solution has depth $e_{\mathrm{sh}}+4$. So an atom with $\dim A_{T,a}>T_*(e_{\mathrm{sh}}+3)$ need not clear the threshold of its own depth. The cap needs $T_*(e_{\mathrm{sh}}+s_{\mathbb R}(m))$. At $m=3,4,5,6,7,8$ this is $e_{\mathrm{sh}}+2,4,4,6,8,10$ against the sealed $+2,3,4,5,6,7$.
3. Capacity. "$D_k(\dim A_T)\le\binom{\dim A_T}k$" is false for every value, with $D_k$ of S0041: $D_k(d)=\sum_{j\le k}\binom dj>\binom dk$. Nor is $\binom dk$ an in-layer bound: for odd $k$, the flat of odd-weight vectors on $d+1$ coordinates has dimension $d$ and contains $\binom{d+1}k>\binom dk$ points of $\Lambda_k$. The rate $o(\binom nk)$ survives with $D_k$.
4. The reduction. "Subcompleteness" is undefined. It must be a Hilbert count, as in S3624: closure is not containment (S3627).

### S4333 {#s4333}

Setting of S3624 with $\mu_0\le8$; $T=T_*(e_{\mathrm{sh}}+2)$, $s_{\mathbb R}$ as defined in S4104, $s_{\mathbb R}(3),\dots,s_{\mathbb R}(8)=2,4,4,6,8,10$ (S3840), $t_m:=T_*(e_{\mathrm{sh}}+s_{\mathbb R}(m))+\Delta_m+m-1$.

*Step 1: $\epsilon(S,b)\le s_{\mathbb R}(|S|)$ for every active atom.* Let $N$ be the sign matrix of S3622, of rank $r\ge1$, with $|S|$ columns. Write the Smith form $N=PDQ$ over $R$, with non-zero invariants $d_1\mid\dots\mid d_r$. Take a nonsingular $r\times r$ submatrix $N'$ on rows $I$, columns $J$. Then $N'=P'D_rQ'$, where $P'$ is $P$ on rows $I$ and the first $r$ columns, $Q'$ is $Q$ on the first $r$ rows and columns $J$, $D_r=\mathrm{diag}(d_1,\dots,d_r)$. All three are nonsingular matrices over $R$, and $D_r^{-1}=Q'N'^{-1}P'$. Since $d_{\mathrm{top}}(N')N'^{-1}$ has entries in $R$, so does $d_{\mathrm{top}}(N')D_r^{-1}$, that is $v(d_r)\le v(d_{\mathrm{top}}(N'))$. By the definition in S4104, the latter is at most $s_{\mathbb R}(r)\le s_{\mathbb R}(|S|)$.

*Step 2: depth.* Let $(Q,a)$ be active, $|Q|=m$. For $S\subseteq Q$ with $|S|\ge3$, Step 1 gives $\epsilon(S,a|_S)\le s_{\mathbb R}(|S|)\le s_{\mathbb R}(m)$, as $s_{\mathbb R}$ is non-decreasing by definition, and $s_{\mathbb R}(m)\ge2$. The depth clause of S3623 gives $e(Q,a)\le e_{\mathrm{sh}}+s_{\mathbb R}(m)$.

*Step 3: cap.* If $(Q,a)$ is active and outside $\mathcal H_m$, the selection rule of S3624 gives $\dim A_{Q,a}\le T_*(e(Q,a))+\Delta_m\le T_*(e_{\mathrm{sh}}+s_{\mathbb R}(m))+\Delta_m$, since $T_*$ is non-decreasing. $A_{Q,a}$ is a non-empty fibre of an affine map $A_Q\to\mathbb F_2^{m-1}$ (S2940), so $\dim A_Q\le\dim A_{Q,a}+m-1\le t_m$.

*Step 4: inequality.* $\mathrm{Res}_m$ lies in the union of the $A_Q$ over the $m$-cells $Q$ with an unselected active atom. Subadditivity of $h$ and $h_A(k)=D_k(\dim A)$ on flats (S3844) give $h_{\mathrm{Res}_m}(k)\le\binom{M_{\mathrm{deep}}}mD_k(t_m)$. Insert this in S3624.

*Step 5: rank.* Let the last term be at most $(1-\delta)\binom nk$, and $t:=\max_mt_m\ge t_3\ge T$. Then $\delta\binom nk\le\big(|L|+\sum_{m=3}^{\mu_0}\binom{M_{\mathrm{deep}}}m\big)D_k(t)$, and $|L|+\sum_m\binom{M_{\mathrm{deep}}}m\le M+\sum_{m\ge3}^{\mu_0}M^m/m!\le2M^{\mu_0}$ as $M\ge1$, $\mu_0\ge3$. $\square$

Reading. Since $a_\#\le k$, $T_*(e)\le k-1+\lceil\frac k2(e+3)\rceil$. So for fixed $k,\mu_0,e_{\mathrm{sh}},\Delta_m$, $t$ is a constant and $M\ge c\,n^{k/\mu_0}$ with no logarithm. For $e_{\mathrm{sh}},\Delta_m=O(\log n)$, $t=O(\log n)$ and $M\ge c\,(n/\log n)^{k/\mu_0}$, the sealed rate. This exceeds $n^2$ for $k>2\mu_0$. The hypothesis on the Hilbert function is open in every case.

Check at $\mu_0=4$: $t_3=T_3+2$, $t_4=T_4+3$ in the notation of S3626, the same caps.

## S3277 {#s3277}

**Outcome B.** Thresholds of the sealed text are right at even $e_{\mathrm{sh}}$, and the containment of clause 2 is true. The rest needs repair. Live cards hold the core: S3626 for the caps, S3844 for the containment, S3624 for the slicing. The new card S4334 is the sound form of clauses 2 and 3, at every $k$, and S4332 is the cap on locked cells.

Faults.

1. "Surviving" refers to the web of S3262, S3264, S3265, which are deprecated or refuted, with constant corrections. So clause 1 has no defined subject. For the web of S3623 the caps are those of S3626: $T_3+2$ at 3-cells, not $T_*^{(3)}+1$, because level $3$ flats carry both equations. At 4-cells: $T_4+3$ with $T_4=T_*(e_{\mathrm{sh}}+4)+\Delta_4$, since Hadamard atoms carry depth $e_{\mathrm{sh}}+4$ (S3622).
2. The case "$\le T_*^{(3)}+1$ if Type $(2+2)$ or $(2+1+1)$ with $\delta\ge2$" rests on S3265(2), refuted. On the corrected class it is S4332.
3. Arithmetic. $T_*(e_{\mathrm{sh}}+2)=a_N+12+\lfloor2.5e_{\mathrm{sh}}\rfloor$ is right. But $T_*(e_{\mathrm{sh}}+3)=a_N+14+\lceil2.5e_{\mathrm{sh}}\rceil$, one more than the sealed $T_*^{(4)}$ at odd $e_{\mathrm{sh}}$.
4. Capacity. $\binom{d_2^*}5$ is neither the Hilbert capacity $D_5(d_2^*)$ nor an in-layer bound: the odd-weight flat of dimension $d$ on $d+1$ coordinates contains $\binom{d+1}5>\binom d5$ layer points. $O(M^2(\log n)^5)$ survives.
5. Clause 3 is an in-layer statement ("outside $o(\binom n5)$ points"), which does not feed S3621. The Hilbert form is S4334.

### S4334 {#s4334}

Setting of S3624 at $\mu_0=4$, $T=T_*(e_{\mathrm{sh}}+2)$, $U=U_{\le T}$, $d\ge0$ an integer. Let $V$ be the union of the flats $A_{\{l,l'\}}\ne\emptyset$, $\{l,l'\}\in\binom{H_{\mathrm{deep}}}2$, of dimension at most $d$. For $m=3,4$ let $\mathcal J^{(m)}$ be the union of the atoms $\Omega_{Q,a}^\circ$ over active $(Q,a)\notin\mathcal H_m$ with $|Q|=m$ and $\dim A_{\{l,l'\}}>d$ for all pairs in $Q$.

Let $x\in\mathrm{Res}_m$, on an atom of $Q$. For each pair in $Q$, $x\in A_Q\subseteq A_{\{l,l'\}}$ (S3844). If some pair has dimension at most $d$, then $x\in V$; otherwise $x\in\mathcal J^{(m)}$. So $\mathrm{Res}_3\cup\mathrm{Res}_4\subseteq V\cup\mathcal J^{(3)}\cup\mathcal J^{(4)}$. Monotonicity and subadditivity of $h$, with $h_A(k)=D_k(\dim A)$ on flats, give $h_V(k)\le\binom{M_{\mathrm{deep}}}2D_k(d)$, and S3624 gives the inequality. Each cell contributing to $\mathcal J^{(m)}$ has $\dim A_Q\le T_3+2$ for $m=3$, $\le T_4+3$ for $m=4$ (S3626), so $h_{\mathcal J^{(m)}}(k)\le J_mD_k(\cdot)$ with $J_m$ the number of such cells. $\square$

Reading at $k=5$. For $\binom n5>2^4$, $a_\#=5$ and $T=17+\lfloor2.5e_{\mathrm{sh}}\rfloor$. Fix $e_{\mathrm{sh}}$, take $d=\Theta(\log n)$ and $M=o((n/\log n)^{5/2})$. Then $|L|D_5(T)=O(M)$ and $\binom{M_{\mathrm{deep}}}2D_5(d)=O(M^2(\log n)^5)=o(n^5)$, so $h_{\mathcal J^{(3)}}(5)+h_{\mathcal J^{(4)}}(5)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U}(5)\ge(1-o(1))\binom n5$. These three sets are the sealed residual list, as Hilbert functions. This is a statement about where a cheap decomposition lives, not a lower bound on $M$.

Example. With $H_{\mathrm{deep}}=\emptyset$ all terms but the first vanish, and the inequality reads $\binom nk\le|L|D_k(T)$. For $\mathbf 1_{\Lambda_k}=\sum_x\delta_x$ this is $\binom nk\le\binom nkD_k(T)$.
