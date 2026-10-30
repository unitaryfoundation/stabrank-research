# Round 35, succ-14: proofs for the successor cards S3720-S3733

Date 2026-10-30. Everything below is new text of this repair round, not a result of round 32 route 14. Nothing here settles [[S0925]], [[S1322]] or [[S1546]].

## 0. Conventions

$R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $v=v_\varpi$, $K=\mathbb Q(i)$ ([[S0100]]). $\mu_4\to(R/\varpi^3R)^\times$ is a bijection ([[S2342]](1)), so every $\alpha\in R^\times$ has a unique $u\in\mu_4$ with $\alpha\equiv u\pmod{\varpi^3R}$; call $u$ the leading unit. For $t=\sum_lc_ls_l$ put $e_l=\max\{0,-v(c_l)\}$, and for $e_l\ge1$ write $c_l=\varpi^{-e_l}\alpha_l$, $u_l$ the leading unit of $\alpha_l$, $d_l=\varpi^{-e_l}u_l$. $\Omega_T$ and $W_T=\mathrm{aff}(\Omega_T)$ are as in [[S3521]]. Note that $\Omega_T$ is cut out by the supports $A_l$, not by the values of $t$.

## 1. Example E: the words "on $W_T$" fail, in a linearly independent decomposition of a $0/1$ vector

This is the $L=1$ chain of [[S0662]] (explicit example there, $m=4$, all $c=0$, $e^1_a=-1$) with two shallow pieces added so that the cell has four pieces. Coordinates $(x_0,x_1,x_2,x_3;\ell;y_1,y_2)\in\mathbb F_2^4\times\mathbb F_2\times\mathbb F_2^2$. Put $q_0=x_0x_1+x_2$, $F_1=\{x_0=x_2=0\}$, $F_2=\{x_0=1,x_2=x_1\}$, so $\{q_0=0\}=F_1\sqcup F_2$; put $N_0=\{q_0=1\}$. Let $\delta_{00}$ be the indicator of $y=00$. The eight stabilizer states and their coefficients are:

| state | coefficient | $e$ |
|---|---|---|
| $s_1=\mathbf 1_{\ell=0}\,\delta_{00}$ | $1/4$ | $4$ |
| $s_2=(-1)^{q_0}\mathbf 1_{\ell=0}\,\delta_{00}$ | $1/4$ | $4$ |
| $s_{3,a}=(-1)^\ell\mathbf 1_{F_a\times\mathbb F_2}\,\delta_{00}$ ($a=1,2$) | $-1/2$ | $2$ |
| $s_{4,a}=-(-1)^{x_3}\mathbf 1_{F_a\times\{1\}}\,\delta_{00}$ ($a=1,2$) | $-1/2$ | $2$ |
| $p_1=\mathbf 1_{\ell=0}$ | $1/(1-i)$ | $1$ |
| $p_2=i^{y_1}\mathbf 1_{\ell=0}$ | $-1/(1-i)$ | $1$ |

The sum is $t=\mathbf 1_{(\{q_0=0\}\cap\{x_3=0\})\times\{1\}\times\{00\}}+\mathbf 1_{\{\ell=0,\,y_1=1\}}$, a $0/1$ vector: at $\ell=0,y=00$ the first three rows give $\frac12\mathbf 1_{q_0=0}-\frac12\mathbf 1_{q_0=0}=0$; at $\ell=1,y=00$ on $F_a$ they give $\frac12+\frac12(-1)^{x_3}$; and $(p_1-p_2)/(1-i)=\mathbf 1_{\ell=0}\mathbf 1_{y_1=1}$.

Linear independence. In a relation, evaluation at $\ell=0$, $y=10$ and at $\ell=0$, $y=01$ kills the coefficients of $p_1,p_2$ ($\beta_1+i\beta_2=0$, $\beta_1+\beta_2=0$); evaluation at $\ell=1$, $y=00$ on $F_a$ kills $s_{3,a},s_{4,a}$ (the functions $1$ and $(-1)^{x_3}$ are independent on $F_a$); then $s_1,s_2$ are independent since $q_0$ is non-constant.

The cell. $T=\{s_1,s_2,p_1,p_2\}$ has $\Omega_T=N_0\times\{0\}\times\{00\}$ and $W_T=\mathbb F_2^4\times\{0\}\times\{00\}$, because $N_0$ affinely spans $\mathbb F_2^4$ (from $(0,0,1,0)$ it contains the differences $(0,1,0,0)$, $(0,0,0,1)$, $(1,0,0,0)$, $(1,1,1,0)$). The valuations are $(4,4,1,1)$: a Type $(2+2)$ cell with $\delta=3$. On $\Omega_T$, $\frac14(s_1+s_2)=0$, so $\{s_1,s_2\}$ is an exact local phantom pair, a fortiori a congruence at every $d$. But $s_2/s_1=(-1)^{q_0}$ on $W_T$ takes both values.

So the following sealed clauses are false as written: [[S3521]](3) for every $d$, not only $d=2$ (its proof summary says "constant on $\Omega_T$ and hence on $W_T$"; a quadratic phase constant on a set need not be constant on the hull of that set); the first bullet of [[S3523]](2); the words "on $W_T=\mathrm{aff}(\Omega_T)$" in [[S3524]](2). What is true is constancy on $\Omega_T$, which is all that the proofs use ([[S3720]], and already [[S2504]](1b) on $4$-cells). [[S3522]] is not affected: its hypothesis holds on all of $W_T$, so [[S3720]] applies with $D=W_T$.

## 2. Pair lemmas (successors of S3521)

**S3720.** Let $D$ be a non-empty set, $\tau_1,\tau_2:D\to\mu_4$ arbitrary functions, $c_1,c_2\in K$ with $v(c_1)=v(c_2)=-e$, $d\ge3$ an integer, and suppose $c_1\tau_1(x)+c_2\tau_2(x)\in\varpi^{-(e-d)}R$ for all $x\in D$. Then $\tau_1=\zeta\tau_2$ on $D$ for a constant $\zeta\in\mu_4$, and $c_1\zeta+c_2\in\varpi^{-(e-d)}R$.

*Proof.* Put $\alpha_j=\varpi^ec_j\in R^\times$ and $\chi=\tau_1/\tau_2$. Dividing by the unit $\tau_2(x)$ gives $\alpha_1\chi(x)+\alpha_2\in\varpi^dR\subseteq\varpi^3R$, so $\chi(x)\equiv-\alpha_2/\alpha_1\pmod{\varpi^3R}$. The right side does not depend on $x$, and $\mu_4$ injects into $R/\varpi^3R$ ([[S2342]](1)), so $\chi$ is a constant $\zeta$. Finally $c_1\zeta+c_2=(c_1\tau_1(x)+c_2\tau_2(x))/\tau_2(x)$. $\square$

At $d=2$ this fails because $1\equiv-1\pmod{\varpi^2}$: on $D=\mathbb F_2$ take $\tau_1=1$, $\tau_2=(-1)^x$, $c_1=c_2=\frac12$; then $e=d=2$, the sum is $\delta_0$, integral, and $\tau_1/\tau_2$ is not constant. This is the review's reason for refuting [[S3521]](3). At $d=2$ one only gets $\chi(D)\subseteq\{\zeta,-\zeta\}$.

**S3721.** If $\sum_{l\in T}c_ls_l=t$ on a set $\Omega$ and pairwise disjoint $P_1,\dots,P_r\subseteq T$ have $\sum_{l\in P_q}c_ls_l=0$ on $\Omega$, then $\sum_{l\in T\setminus\sqcup P_q}c_ls_l=t$ on $\Omega$. Subtract. $\square$

**S3722.** If $t=\sum_{l=1}^Mc_ls_l$ with $M=\chi(t)$, then $\chi(\sum_{l\in P}c_ls_l)=|P|$ for every non-empty $P\subseteq[M]$. Indeed $\le$ is the given sum, and a shorter decomposition of $\sum_{l\in P}c_ls_l$ together with the terms outside $P$ would decompose $t$ with fewer than $M$ states. $\square$ (This is subadditivity of $\chi$; [[S0203]], which [[S3521]] cites, is about Pauli-invariant sub-webs and is not needed.)

## 3. Four-cell facts (successors of S3523)

Clause (3) of [[S3523]], Type $(3+1)$ impossible, is [[S2500]] and needs no successor.

**S3723 (Type $(2+1+1)$, gap $\ge3$).** Let $e_1=e_2>e_3>e_4$ on $\Omega_T\neq\emptyset$ with $e_1-e_3\ge3$, $t$ integral. Then $e_3\ge1$ and $e_1\ge4$. On $\Omega_T$, $c_1s_1+c_2s_2=t-c_3s_3-c_4s_4\in\varpi^{-e_3}R$, so [[S3720]] with $D=\Omega_T$, $d=e_1-e_3$ gives $s_1=\zeta s_2$ on $\Omega_T$ and $c_{\mathrm{eff}}:=c_1\zeta+c_2\in\varpi^{-e_3}R$. Since $v(c_4)>-e_3$ and $v(c_3)=-e_3<0$, integrality of $t$ at a point of $\Omega_T$ forces $v(c_{\mathrm{eff}})=-e_3$; in particular $c_{\mathrm{eff}}\ne0$. Mod $\varpi^3R$, $u_1\zeta+u_2\equiv\alpha_1\zeta+\alpha_2\equiv0$, and a sum of two elements of $\mu_4$ with valuation $\ge3$ is $0$; hence $d_1s_1+d_2s_2=\varpi^{-e_1}(u_1\zeta+u_2)s_2=0$ on $\Omega_T$. $\square$

No bound on $e_3-e_4$ follows. Sealed example (the card has no independence hypothesis): on $\mathbb F_2^2$ take $s_1=\mathbf 1$, $s_2=(-1)^{x_1}$, $s_3=(-1)^{x_2}$, $s_4=(-1)^{x_1+x_2}$ with $c_1=\varpi^{-10}$, $c_2=-\varpi^{-10}+\varpi^{-5}$, $c_3=-\varpi^{-5}+\varpi^{-1}$, $c_4=1-\varpi^{-1}$, plus the three point states $\delta_{01},\delta_{10},\delta_{11}$ with the coefficients that make the sum $0$ there. Then $t=\delta_{00}$, $T=\{1,2,3,4\}$ is realised at $\Omega_T=\{00\}$, and $(e_1,\dots,e_4)=(10,10,5,1)$, so $\delta_{13}=5$, $\delta_{34}=4$. All ratios are trivially constant on a single point, so nothing pins the step: this is the "not forced" of the review.

**S3724 (Type $(2+2)$, $\delta\ge2$).** Let $e_1=e_2=e\ge3$, $e_3=e_4$, $\delta=e-e_3\ge2$. If $e_3\ge1$, then $\varpi^{e_3}(c_3s_3+c_4s_4)$ is a sum of two units, so $c_3s_3+c_4s_4\in\varpi^{-(e_3-1)}R$ on $\Omega_T$ and $c_1s_1+c_2s_2\in\varpi^{-(e-d)}R$ with $d=\delta+1\ge3$. If $e_3=0$ then $c_3,c_4\in R$ and the same holds with $d=e\ge3$. Now [[S3720]] with $D=\Omega_T$ gives $s_1=\zeta s_2$ on $\Omega_T$, and $d_1s_1+d_2s_2=0$ on $\Omega_T$ as in S3723. $\square$

The route reaches $\delta\ge2$ through the false $d=2$ case; the conclusion survives only because the lower pair gains one extra valuation. Example E shows that $\Omega_T$ cannot be replaced by $W_T$.

**S3725 (flat Type $(4)$).** Let $e_1=\dots=e_4=e\ge3$ and $\eta_j(x)=u_js_j(x)$. At $x\in\Omega_T$, $\sum_j\alpha_js_j(x)=\varpi^et(x)\in\varpi^3R$, so $\sum_j\eta_j(x)\in\varpi^3R$. Let $p+qi$ be this sum, $|p|+|q|\le4$. Since $\varpi^3R\cap\mathbb Z[i]=2\varpi\mathbb Z[i]$, the sum lies in $\varpi^3R$ iff $p,q$ are even and $(p+q)/2$ is even, i.e. $(p,q)\in\{(0,0),(\pm2,\pm2),(\pm4,0),(0,\pm4)\}$. These are exactly the multisets, up to a common factor in $\mu_4$: $\{1,1,-1,-1\}$, $\{1,-1,i,-i\}$, $\{1,1,i,i\}$, $\{1,1,1,1\}$. $\square$

Only the first two contain opposite pairs. So the pairing of [[S3523]](4) fails in two of the four orbits; read literally "modulo $\varpi R$" it says nothing, since all units are $\equiv1$. The orbit $\{1,1,i,i\}$ occurs: at a single point take $c_1=\varpi^{-3}(1+i\varpi^3)$, $c_2=\varpi^{-3}$, $c_3=c_4=\varpi^{-3}i$ with all $s_j=1$; the sum is $0$.

## 4. Recursive collapse (successor of S3524)

**S3726.** Let $\Omega\neq\emptyset$, $t:\Omega\to R$, and $(b_j,\tau_j)_{j\in J}$ a finite family with $b_j\in K^\times$, $\tau_j:\Omega\to\mu_4$, $\sum_jb_j\tau_j=t$ on $\Omega$. Call a *collapse* this move: if $e:=\max_j(-v(b_j))\ge3$ is attained by exactly two indices $j_1,j_2$ and every other index has $-v(b_j)\le e-3$, replace these two terms by $(b_{j_1}\zeta+b_{j_2},\tau_{j_2})$, or delete both if that coefficient is $0$. Then a collapse is defined with a constant $\zeta\in\mu_4$ and preserves the equation on $\Omega$; the process stops after at most $|J|$ moves; and at the end either $J=\emptyset$, or $e^*:=\max_j(-v(b_j))\le2$, or $e^*\ge3$ with an even number $\ge4$ of top terms, or $e^*\ge3$ with exactly two top terms and step $e^*-e'\in\{1,2\}$, $e'$ the next shell.

*Proof.* $b_{j_1}\tau_{j_1}+b_{j_2}\tau_{j_2}=t-\sum_{j\ne j_1,j_2}b_j\tau_j\in\varpi^{-(e-3)}R$ on $\Omega$ (here $e\ge3$ is used for $t$), so [[S3720]] with $d=3$ applies. $|J|$ drops at each move. At the end, if $e^*\ge1$ the number of top terms is even (reduce $\varpi^{e^*}\sum_jb_j\tau_j$ mod $\varpi$, as in [[S2500]], [[S2501]](2)); if it is $2$ and $e^*\ge3$, no collapse applies, so some other term has $-v(b_j)>e^*-3$. $\square$

This is [[S3524]] with $\Omega_T$ in place of $W_T$ in clause (2) and a stopping rule that is consistent; the parity clause (1) is [[S2501]](2). [[S3524]](1) and (3) are true as sealed, (2) is true except for the words "on $W_T$", which Example E refutes.

## 5. Lifted stabilizer states (successors of S3530)

**S3727.** Let $\varphi\in\mu_4^{2^k}$, $f:\mathbb F_2^n\times\mathbb F_2^k\to K$ any function, $f'(x,z)=\sum_y\varphi(y)(-1)^{z\cdot y}f(x,y)$. If $f'(x,z)=0$ for all $z$ and all $x\notin A$, then $f(x,y)=0$ for all $y$ and all $x\notin A$. Indeed $f(x,y)=2^{-k}\overline{\varphi(y)}\sum_z(-1)^{z\cdot y}f'(x,z)$. $\square$ This is [[S3530]](1), with the only thing the proof needs.

**S3728.** Let $\varphi\in\mu_4^{2^k}$ be a full-support stabilizer state, $\tilde s$ a stabilizer state on $\mathbb F_2^n\times\mathbb F_2^k$ with $\Phi_\varphi\tilde s=\sigma r$, $\sigma\ne0$, $r$ a stabilizer state with support flat $A$, and suppose $\mathrm{supp}(\tilde s)\subseteq A\times\mathbb F_2^k$. Let $h=v(\sigma)$, $U=\{z:(\Phi_{\varphi_z}\tilde s)\neq0\}$, $\varphi_z(y)=\varphi(y)(-1)^{z\cdot y}$.

(i) $\mathrm{supp}(\tilde s)$ is a flat whose projection to $\mathbb F_2^n$ is $A$: it lies in $A$ by hypothesis and contains $A$ since $\sigma r(x)=\sum_y\varphi(y)\tilde s(x,y)\ne0$ on $A$. So the fibres $F(x)=\{y:\tilde s(x,y)\ne0\}$, $x\in A$, are the cosets of one subspace $D\le\mathbb F_2^k$, $d:=\dim D$, and $x\mapsto F(x)$ is an affine map $A\to\mathbb F_2^k/D$.

(ii) $\dim U=k+d-h$ and $d\le h\le2d$. The first is the Parseval count of the referee note on [[S2180]]: $|\sigma|^2|U||A|=2^k|\mathrm{supp}(\tilde s)|=2^k|A|2^d$, using that every active slice is $\sigma$ times a Pauli image of $r$. So $|\sigma|^2=2^{k+d-\dim U}$; since $\sigma\in\mathbb Z[i]$ ([[S1320]](1)), an element of norm a power of $2$ is $\mu_4\varpi^j$ with $|\sigma|^2=2^j$, so $j=h$ and $\dim U=k+d-h$. $\dim U\le k$ gives $h\ge d$, and $|\sigma|=|\sum_{y\in F(x)}\varphi(y)\tilde s(x,y)|\le2^d$ gives $h\le2d$. $\square$

So $d=0\Rightarrow U=\mathbb F_2^k$, but $U=\mathbb F_2^k$ means only $h=d$. Examples with $U$ full and $d>0$: $\tilde s=r(x)(-1)^{y_1y_2}$, $\varphi=\mathbf 1$, $k=2$ ($d=h=2$, the review's example); $\tilde s=r\otimes(1,1)$, $\varphi=(1,i)$ ($d=h=1$, the example of the note on [[S2180]]). [[S3530]](2) asserts $d=k-\dim U$ and that $F(x)$ is a coset of $U^\perp$; both fail in these examples.

## 6. Deep two-strand chain lifts (successors of S3532, S3533, and the part of S3535 that survives)

Setting of [[S2282]]: $V$ the span of a non-degenerate two-strand chain with pieces $r_l$, $l\in\mathcal B$, $A_l=\mathrm{supp}\,r_l$, $S_V=\bigcup_lA_l$, $M=4L+2$; $c=\sum_lx_lr_l\in V\cap\mathbb Z[i]^{2^n}$ of depth $2L+\delta\ge2L+1$, $\gamma=c|_{N_0\times\{0\}}$; $\tilde t=\sum_l\gamma_l\tilde s_l\in\{0,1\}^{2^{n+k}}$, $\gamma_l=x_l/\sigma_l$, a lift in $V$ ([[S1680]]) through a full-support stabilizer functional $\varphi$; $\hat s_l=\sigma_l^{-1}\tilde s_l$, $s'_l(x,z)=\sum_y\varphi(y)(-1)^{z\cdot y}\hat s_l(x,y)$ (normalisation of the note on [[S2180]]), so $\tilde t=\sum_lx_l\hat s_l$ and $b_z=\sum_lx_ls'_l(\cdot,z)$. **Regime (R)** means: either (a) $\gamma\ne0$ and $\mathrm{supp}(b_z)\subseteq S_V$ for all $z$, or (b) $\delta=2$ and $\gamma\notin B_z(0)$ for all $z\neq0$. In both cases $\gamma\ne0$, since $0\in B_z(0)$.

**S3729.** In regime (R), for all $l$ and all $z$: $s'_l(\cdot,z)\ne0$, $\mathrm{supp}(s'_l(\cdot,z))=A_l$, $\mathrm{supp}(\tilde s_l)\subseteq A_l\times\mathbb F_2^k$, and every fibre $F_l(x)$, $x\in A_l$, is non-empty. Proof: [[S2282]](1),(2) give $o_{u^0}\ne0$ and $k_0(z)=0$ for all $z$; [[S2281]](2) gives the support statement; [[S3727]] gives the cylinder; $r_l(x)\neq0$ gives non-empty fibres. $\square$

**S3730.** In regime (R), for $x\in N_0\times\{0\}$ and $F_x=\{y:\tilde t(x,y)=1\}$: $\gamma=\sum_{y\in F_x}\varphi(y)$ and $|F_x|=|\gamma|^2$. The same holds on $N^j_a\times\{j\}$ ($1\le j\le L-1$) with $n^j_a$ when $n^j_a\ne0$. Proof: by [[S2282]](3) and its proof, $b_z(x)=\gamma s'_{u^0}(x,z)$ for all $z$, and $|s'_{u^0}(x,z)|=1$ by S3729. Also $b_z(x)=\sum_{y\in F_x}\varphi(y)(-1)^{z\cdot y}$. Parseval on $\mathbb F_2^k$ gives $2^k|\gamma|^2=\sum_z|b_z(x)|^2=2^k|F_x|$. $z=0$ gives the formula for $\gamma$. For $n^j_a$ the same with $s'_{B^{j-1}_a}$; note that $|F_x|=|n^j_a|^2$ needs no $\gamma$ beyond (R). $\square$

Consequences: $\gamma\in\mu_4\iff|F_x|=1$, and for $\varphi=\mathbf 1_k$, where $\gamma=|F_x|$, one gets $\gamma=|\gamma|^2$, so $\gamma=1$. This sharpens the value list $\{0,1,2,\dots,2^k\}$ of [[S2283]](2) to $\{0,1\}$. It replaces the singleton claim of [[S3532]](2).

**S3731.** In regime (R), for every $x\in S_V$ all pieces $l$ with $x\in A_l$ have the same fibre $F_l(x)$. Hence there is one $d$ with $|F_l(x)|=2^d$ for all $l$ and $x\in A_l$, and $|\sigma_l|^2=2^d$ for all $l$.

*Proof.* Sign laws. By [[S2280]](2), [[S2281]](1) (Possibility A at every level, by regime (R)) and the proof of [[S2282]](3), for every $z$: $s'_{u'^0}=-s'_{u^0}$ on $N_0\times\{0\}$, $s'_{u'^0}=+s'_{u^0}$ on $Z_0\times\{0\}$; and for $1\le j\le L-1$: $s'_{u'^j_a}=-s'_{B^{j-1}_a}$ on $N^j_a\times\{j\}$, $s'_{u'^j_a}=+s'_{B^{j-1}_a}$ on $F^j_a\times\{j\}$. Inverting the Walsh transform in $z$, the same signs hold between $\hat s_{u'^0}(x,\cdot)$ and $\hat s_{u^0}(x,\cdot)$, and between $\hat s_{u'^j_a}(x,\cdot)$ and $\hat s_{B^{j-1}_a}(x,\cdot)$. So $u'^0$ has the fibres of $u^0$ on level $0$, and $u'^j_a$ the fibres of $B^{j-1}_a$ on $T^j_a\times\{j\}$, $j<L$.

Valuations. If $y\in F_l(x)$ then $v(\hat s_l(x,y))=-v(\sigma_l)\le0$. By [[S1541]](3), $v(x_{B^j_a})=-\delta-2(L-j-1)<0$ for $0\le j\le L-1$ and $v(x_{u'^L_a})=-\delta<0$.

Level $0$. For $x\in F^0_a\times\{0\}$ only $u^0,u'^0,B^0_a$ cover $x$, so $\tilde t(x,y)=P\hat s_{u^0}(x,y)+x_{B^0_a}\hat s_{B^0_a}(x,y)$ with $P=x_{u^0}+x_{u'^0}$. Integrality of $c(x)=Pr_{u^0}(x)+x_{B^0_a}r_{B^0_a}(x)$ gives $v(P)=v(x_{B^0_a})<0$. If $y$ lay in exactly one of the fibres, $\tilde t(x,y)$ would have negative valuation. So $F_{B^0_a}(x)=F_{u^0}(x)$.

Levels $1\le j\le L-1$. For $x\in F^j_a\times\{j\}$ only $B^{j-1}_a,u'^j_a,B^j_a$ cover $x$; the same argument with $P=x_{B^{j-1}_a}+x_{u'^j_a}$ gives $F_{B^j_a}(x)=F_{B^{j-1}_a}(x)$.

Level $L$. For $x\in T^L_a\times\{L\}$ only $B^{L-1}_a,u'^L_a$ cover $x$, both coordinates have valuation $-\delta<0$, and a point in exactly one fibre again gives a non-integral value.

Fibres of one piece have constant size ([[S3728]](i)), and the relation "two pieces share a fibre over some point" connects all of $\mathcal B$ along the two strands, so $d$ is common. Finally $s'_l(\cdot,z)\neq0$ for all $z$ gives $\dim U_l=k$, so $v(\sigma_l)=d$ by [[S3728]](ii). $\square$

**S3732.** In regime (R), if $\gamma\in\mu_4$ then every $\sigma_l\in\mu_4$, $c(x)\in\{0\}\cup\mu_4$ for all $x$, and $\chi(c)\le2L+3<M$. Proof: by S3730, $|F_x|=1$ on the atom; by [[S2282]](3) with $\gamma\ne0$, $F_x=F_{u^0}(x)$; so $d=0$ and $|\sigma_l|=1$ by S3731, and $\sigma_l\in\mathbb Z[i]$ gives $\sigma_l\in\mu_4$. Then $\tilde r_l=\sigma_l^{-1}\tilde s_l$ are stabilizer states with $\Phi_\varphi\tilde r_l=r_l$ and $\tilde t=\sum_lx_l\tilde r_l$, and [[S1542]] applies. $\square$

**S3733.** If $\varphi=\mathbf 1_k$, $\gamma\neq0$, and $c$ is as above, then $\gamma=1$ and $\chi(c)\le2L+3<M$. Proof: for $\varphi=\mathbf 1_k$, $c(x)=0$ forces $\tilde t(x,\cdot)=0$, so $\mathrm{supp}(b_z)\subseteq\mathrm{supp}(c)\subseteq S_V$ and (a) holds; S3730 gives $\gamma=1$; apply S3732. $\square$

So a deep $c$ with $\chi(c)=M$ and a lift in $V$ through $\mathbf 1_k$ has $\gamma=0$. Scope: S3732 and S3733 are exclusions for lifts in $V$ with $\gamma\neq0$ only. The cases $\gamma=0$, $v(\gamma)\ge1$ with general $\varphi$, and lifts not in $V$, stay open; [[S1546]] and [[S1322]] are not settled.

## 7. The $L=5$ chain: S3528, S3529, S3539

Take a non-degenerate two-strand chain with $L=5$ ($m=8$, example of [[S0662]]) and leaf signs $e^L_1=e^L_2=1$. By [[S0562]], $\pm\mathbf 1_{Z_L\times L}\in V$, so $t=\mathbf 1_{Z_L\times L}$ is a $0/1$ vector in $V$; by [[S0663]], $e^{\min}(V,t)=2(L+1)=12$; $M=22$, and $2\log_2M+2<10.92$. The chain has multiplicity $\le3$ ([[S0562]]), so $(B,t)$ is phantom-collapsible above any shell ([[S3525]]: there is no cell with $|T|\ge4$), and the piece basis attains $e^{\min}$ with minimal top shell ([[S1541]](1),(2): every ray basis contains $u^0,u'^0$). This refutes the bound claimed for "all phantom-collapsible hypergraphs" in [[S3529]] and in [[S3539]](1). [[S0924]] alone does not: it stops at $L=4$, where $2L+2=10<10.34$.

[[S3528]] has in addition the lineage hypothesis, written in its Statement as: every downward step at depth $>2$ merges two distinct lineages, "or any shared ancestor is reducible via cut-ideal elimination `S3527`". In the chain every step has its two parents in one cluster, and every cluster is reducible in that sense: $r_p=2$, $d_p\le2$, $N_p\ne\emptyset$, one bridge piece per bridge cell, $s_b=0$ (and the rank deficit is real, [[S0921]]). So the hypothesis of [[S3528]] holds as sealed and its conclusion fails at $L=5$. The repair is rank attainment, which [[S2510]] has and [[S3528]] lacks; with it the statement is a case of [[S0925]], which stays open.

## 8. A real lift that breaks S3532(1) and S3533(2)

Let $L\ge1$, $t_L$ a $0/1$ chain target as in Section 7, $c_0=t_L+\frac12(u^0-u'^0)=t_L+\mathbf 1_{N_0\times\{0\}}$, a $0/1$ vector of depth $2L+2$ with $\gamma_0=1$. Let $k=1$, $\varphi=(1,i)$, $\tilde s_l=r_l\otimes(1,1)$, $\sigma_l=1+i$, $\tilde t=c_0\otimes(1,1)$, $c=\Phi_\varphi\tilde t=\varpi c_0$, of depth $2L+1$. Then $\gamma=\varpi\ne0$, $b_z=(1+i(-1)^z)c_0$ has support in $S_V$, and $s'_l(\cdot,1)=-ir_l$. So regime (a) holds, $U_l=\mathbb F_2$, $\mathrm{supp}\,s'_l(\cdot,z)=A_l$ for all $l,z$: all hypotheses of [[S3532]] and [[S3533]](a). But every fibre is $\mathbb F_2$, not a point. This agrees with S3730 ($|F_x|=2=|\gamma|^2$) and S3731 ($d=1$, $|\sigma_l|^2=2$).

Separately, the same $c_0$ with $\tilde t=c_0\otimes\delta_0$, $\varphi=\mathbf 1$ refutes [[S3532]](2): $\tilde t(x,y)=\gamma_{u^0}\tilde s_{u^0}(x,y)$ cannot hold on $N_0\times\{0\}$, since $v(\gamma_{u^0})=-(2L+2)$; two pieces, $u^0$ and $u'^0$, cover $N_0$. And [[S3533]](2)'s "both level-0 bridge pieces are non-zero on $F_{u^0}(x)$ for all $x\in Q_0$" fails there, since $B^0_2$ vanishes on $F^0_1$.
