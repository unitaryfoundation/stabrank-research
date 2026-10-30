# Round 35, W2-G note: proofs for the successors of routes 39 and 41

Cards S3900-S3913 in `cards-W2-G/`. Cards outrank this note. Nothing was run; every proof is by hand.

## 0. Conventions and closure facts {#sec-0}

$R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $v=v_\varpi$, $e_l=-v(c_l)$. Decompositions have coefficients in $\mathbb Q(i)$. A rank-attaining decomposition can be taken so, since its pieces are independent (S0052). $L,H,U_{\le T},H_{\mathrm{sh}},H_{\mathrm{deep}},C_T^{\mathrm{deep}}$ are as in S2240, and $H_{\ge s}:=\{l\in H:e_l\ge s\}$. All cells are subsets of $\mathbb F_2^n$ and contain off-layer points.

$\mathrm{cl}_k$ and $h_S(k)$ are the closure and the Hilbert function of S0047: $h_S(k)$ is the dimension of the space of degree-$\le k$ polynomial functions on $S$. For $S\subseteq\mathbb F_2^n$ put $S^{\ge k}:=\{x\in S:|x|\ge k\}$ and $S^{>k}:=\{x\in S:|x|>k\}$.

- (F1) $h$ is monotone and subadditive on unions, and $h_F(k)\le D_k(\dim F)$ for a flat $F$.
- (F2) Evaluations at the points of $\Lambda_k$ are independent on degree-$\le k$ polynomials: the monomial $x^{\mathrm{supp}\,y}$ is $1$ at $y$ and $0$ at the other layer points. So $h_S(k)=|S|$ for $S\subseteq\Lambda_k$. If $\Lambda_k\subseteq\mathrm{cl}_k(S)$, each such evaluation is a combination of evaluations on $S$, so $\binom nk\le h_S(k)$.
- (F3) For every $S$: $|S\cap\Lambda_k|\le h_{S^{\ge k}}(k)\le|S\cap\Lambda_k|+h_{S^{>k}}(k)$. The first bound is F2, the second F1 and F2.
- (F4, upward form of S3621(2), with $a=k$.) Let $\widetilde G=\sum_\alpha b_\alpha\tau_\alpha\mathbf 1_{F_\alpha}$ have every $\dim F_\alpha\ge k+\lceil\frac k2(e_\alpha+3)\rceil$, $e_\alpha=\max(0,-v(b_\alpha))$, and let $\widetilde G=\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n\setminus Z$. Then $\Lambda_k\subseteq\mathrm{cl}_k(Z^{\ge k})$, hence $\binom nk\le h_{Z^{\ge k}}(k)$.

Proof of F4. Points of $\Lambda_k\cap Z$ lie in $Z^{\ge k}$. For $y\in\Lambda_k\setminus Z$, S3621(2) gives $y\in\mathrm{cl}_k(Z\cap W_y)$ with $W_y=\{x:x_i=1\ \forall i\in\mathrm{supp}\,y\}$, and $Z\cap W_y\subseteq Z^{>k}$ since $y\notin Z$. Conclude by F2. $\square$

Only the points of $Z$ of weight at least $k$ matter, and the threshold has no $\log n$. F4 is why S3907 and S3908 hold at constant thresholds, and that removes the mismatch R15 found between $H_{\ge3}$ and $a_N+17$: depth $4$ needs dimension $\ge7+25=32$ at $k=7$, and $a_N+17\ge31$ once $a_N\ge14$, that is $n\ge16$.

## 1. Component-linked third pieces (S3900, S3901, S3902) {#sec-1}

Route 39 Theorem 1.1 is carded elsewhere: S3750 (phases and lock), S3923 (values of $\eta$), S3924 (single-sign confinement). Two claims of the route's Theorem 1.1 are false and are not in those cards. (a) "$\zeta_{13}\in\{\pm i\}$ at $\delta=2$": the proof reads $\zeta_{13}\equiv i$ mod $\varpi$, which says nothing, since all of $\mu_4$ is $\equiv1$. For $r_1=i$, $r_2=0$, $c_3=\varpi^{-(E-2)}$ one has $c_1+c_2+c_3=0$, so $\zeta_{13}=+1$ at $\tau_1=\tau_2=\tau_3$. (b) "$\omega_{13}=-i^{(s-1)/2}$" at $\delta=1$ holds only for $r_1+r_2\in\varpi R$: for $r_1=1$, $r_2=0$, $r_3=i$, $e_3=E-1$ one has $c_1+ic_2+c_3=0$, so $\omega_{13}=+1$ on $Q_{12}(+i)$. The proof's $\varepsilon_{12}$ is right, the theorem's text drops it.

**S3900.** Setting of S3750, with $\delta=e_1-e_3\in\{1,2\}$ and $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$. By S2342 this holds on a component of the 2-cell graph.

*Proof.* $c_{l_1}-c_{l_2}=\varpi^{-(e_1-3)}(r_1-r_2)$ gives $r_1-r_2\in\varpi^{e_1-3-e_{\mathrm{sh}}}R$, and $e_1\ge e_{\mathrm{sh}}+3+\delta$. So $r_1\equiv r_2$ mod $\varpi^\delta$, and $r_1+r_2=(r_1-r_2)+2r_2$ lies in $\varpi^\delta R$. S3923 gives, for $\delta=1$: $\zeta=i$, $\eta=-1$, or $\zeta=-i$, $\eta=i$. For $\delta=2$: $\zeta=1$, $\eta=i$. Phases: $1+i+\varpi(-1)=0$; $1-i+\varpi i=0$; $2+\varpi^2i=0$. Coefficients, by S3750 with $\tilde c=c_{l_3}+\bar\eta(c_{l_1}+\zeta c_{l_2})\in\varpi^{-e_{\mathrm{sh}}}R$: for $(\zeta,\eta)=(i,-1)$, $c_{l_1}+ic_{l_2}=\varpi c_{l_1}+i(c_{l_2}-c_{l_1})$; for $(-i,i)$, $ic_{l_1}+c_{l_2}=\varpi c_{l_1}+(c_{l_2}-c_{l_1})$; for $(1,i)$, $i(c_{l_1}+c_{l_2})=\varpi^2c_{l_1}+i(c_{l_2}-c_{l_1})$. $\square$

The route's "$r_{l_1}\equiv r_{l_2}$ mod $\varpi^2$" for all $E\ge e_{\mathrm{sh}}+4$ is off by one at $E=e_{\mathrm{sh}}+4$, harmless at $\delta=1$.

**S3901.** Put $S_2=\varpi^{-(e_{\mathrm{sh}}+2)}R$, $a=c_{r_{\mathcal K}}$, $e=e_{\mathcal K}$. S2880(1) gives $c_{l_1}\equiv c_{l_2}\equiv a$ and $c_{l_3}\equiv c_{r_{\mathcal K_3}}$ mod $S_2$. S3750 gives $c_{l_3}\equiv-\bar\eta(1+\zeta)a$ mod $S_2$. The route applies Theorem 2.1(2) with $e_{\mathrm{sh}}+2$, which would need $e_3\ge e_{\mathrm{sh}}+5$; the direct computation covers $e_3\ge e_{\mathrm{sh}}+3$. Put $\theta=\bar\eta(1+\zeta)+\varpi^\delta$. It suffices that $\theta a\in S_2$.

- $\delta=1$: by S3923(1), $\theta=\varpi(1-(-1)^\epsilon)$ for both $\zeta=\pm i$. So $\theta=0$ or $v(\theta)=3$. If $\epsilon=1$ then $r_1-r_2$ is a unit, so $v(c_{l_1}-c_{l_2})=3-e$, and $c_{l_1}-c_{l_2}\in S_2$ gives $e\le e_{\mathrm{sh}}+5$, so $v(\theta a)=3-e\ge-(e_{\mathrm{sh}}+2)$.
- $\delta=2$: $\zeta=1$, $\theta=2(\bar\eta+i)$, and S3923(2) says $\eta\equiv i-\varpi u$ mod $\varpi^3$, $u=r_1+r_2$. If $\eta=i$, $\theta=0$. If $\eta=-i$, $v(\theta)=4$ and $v(u)=1$, so $v(r_1-r_2)=1$, $e\le e_{\mathrm{sh}}+6$, $v(\theta a)=4-e$. If $\eta=\pm1$, $v(\theta)=3$ and $u$ is a unit, so $e\le e_{\mathrm{sh}}+5$. In each case $\theta a\in S_2$.

With only 2-cell edges, S3900 gives the congruence mod $\varpi^{-e_{\mathrm{sh}}}R$ at once. $\square$

**S3902.** Telescope from the root. If $\mathcal K_3$ is a child of $\mathcal K$ with drop $\delta$ and $c_{r_{\mathcal K}}-d_{\mathcal K}\in\varpi^{-e_{\mathrm{sh}}}R$, then $\varpi^\delta(c_{r_{\mathcal K}}-d_{\mathcal K})\in\varpi^{-e_{\mathrm{sh}}}R$, and S3901 gives $c_{r_{\mathcal K_3}}\equiv\varpi^\delta c_{r_{\mathcal K}}$, so $c_{r_{\mathcal K_3}}-d_{\mathcal K_3}\in\varpi^{-e_{\mathrm{sh}}}R$. Depth never grows on a descent, at any height. For the identity: $d_{\mathcal K_3}=\varpi^\delta d_{\mathcal K}$ holds for any two components of one tree whose depths differ by $\delta$, by the closed formula, and S3900 gives $d_{\mathcal K}(\tau_{l_1}+\tau_{l_2}+\varpi^\delta\tau_{l_3})=0$. $\square$

**Example E1: route Theorem 2.2(2), first bullet, is false on undirected forests.** Take $e_{\mathrm{sh}}=0$, $a=\varpi^{-6}$, $b=\varpi^{-6}(1+\varpi^3)$. Pieces: $u_1,u_2$ with coefficient $a$; $u_1',u_2'$ with $b$; $m_1,m_2$ with $\varpi a$; $m_1',m_2'$ with $\varpi b$; $w$ with $\varpi^{-3}$. Choose affinely independent points, all off-layer except $x_4$:
- $y_1,y_2,y_3,y_4$, each on exactly one pair of $\{u_1,u_2\},\{u_1',u_2'\},\{m_1,m_2\},\{m_1',m_2'\}$, phases $(1,-1)$, sum $0$;
- $x_1\in\{u_1,u_2,m_1\}$, $x_2\in\{u_1',u_2',m_1'\}$, phases $(1,i,-1)$, sum $0$;
- $x_3\in\{m_1,m_2,w\}$, phases $(1,1,i)$, sum $2\varpi^{-5}+i\varpi^{-3}=0$;
- $x_4\in\{m_1',m_2',w\}$, phases $(i,i,-1)$, sum $2i(\varpi^{-5}+\varpi^{-2})-\varpi^{-3}=1$, a layer point.

Take flats of dimension $>T_*$ through these points, missing the others, and Clifford phases with these values. Pad with singletons at every point where the sum differs from $\mathbf 1_{\Lambda_k}$. The named points stay off $U_{\le T_*}$. The graph $\mathcal G_{2,3}$ is the path $\{u\}\to\{m\}\to\{w\}\leftarrow\{m'\}\leftarrow\{u'\}$, a tree. With root $u_1$ the route sets $d=a$ on $\{u'\}$, so $\tilde c_{u_1'}=b-a=\varpi^{-3}\notin\varpi^{-2}R$. Longer ascents lose more. The last bullet also fails: at $e_3\le e_{\mathrm{sh}}+2$ the third piece has $d=0$ while $\tau_{l_1}+\tau_{l_2}\ne0$. Example: $c=(\varpi^{-3},\varpi^{-3},\varpi^{-2})$, $\tau=(1,i,-1)$.

## 2. Route 39 Theorem 3.1 and the even-hyperplane triple (S3903) {#sec-2}

**S3903** is the route's Theorem 3.1(2), with one line of proof: at $x\in B\setminus U_{\le T_*}$ lying in exactly $l_1,l_2,l_3$ among the high pieces, $\mathbf 1_{\Lambda_k}(x)=C_{123}\tau_{l_1}(x)$.

**Example E2: route Theorems 3.1(1),(3) and 5.1(2) are false.** Let $k$ be odd, $F$ the even-weight hyperplane, $n$ large. Decompose
$$\mathbf 1_{\Lambda_k}=\sum_{y\in\Lambda_k}\mathbf 1_{\{y\}}+\varpi^{-4}\mathbf 1_F+\varpi^{-4}\mathbf 1_F+\varpi^{-2}\,i\,\mathbf 1_F,$$
exact because $2\varpi^{-4}=-i\varpi^{-2}$. Then $U_{\le T_*}=\Lambda_k$ misses $F$, $H=\{l_1,l_2,l_3\}$ with depths $(4,4,2)$, and $\Omega_T^\circ=F$. So $\dim F_*(T)=n-1>T_*+1$, and $\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$. The pair $l_1,l_2$ has no 2-cell, so it is not linked, and $\dim A_{12}=n-1$ passes the size hypothesis of route 5.1. The route's "at least $\frac34$" and "$\frac{13}{16}$" both fail. Its citation of S2802(2) as a dimension bound is the error: route 26 Theorem 3.1 corrects high cells, it does not empty them (R11, R16). The decomposition is not minimal; route 39 assumes no minimality.

Route Theorem 5.1 has no further content: its first bullet is S2682(2), its second S3900 and S3902, its third rests on 3.1(3). Route Theorem 5.2(1) needs a depth-2 forest web, so its true form is S3693 with the rooted $d$ of S3902.

## 3. Tree bound on the merged code (S3904, S3905) {#sec-3}

Notation of S2340: $G_l=\{(a,b):a\in W_l,\ b|_{W_l}=\widetilde B_{\tau_l}(a,\cdot)\}$. For $C=\{l_1,\dots,l_m\}$ put $G_C=\bigcap_lG_l$, $W_C=\bigcap_lW_l$, $d_C=\dim W_C$, $\mathcal C(C)=\mathcal C(\bigcap_lH_l)$. Root a spanning tree at $l_1$ and order so that each $l_{j+1}$ has its parent $p$ among $l_1,\dots,l_j$. For a non-root $v$ with parent $p(v)$ put $c(v)=\mathrm{codim}_{W_v}(W_v\cap W_{p(v)})$ and $\tilde r_v=\mathrm{rank}\,(\widetilde B_{\tau_v}-\widetilde B_{\tau_{p(v)}})|_{W_v\cap W_{p(v)}}$.

**Example E3: the middle display of route Theorem 4.1(1) is false.** Let $W_1=W_2=W_C\oplus P$, $W_3=W_C$, $\dim W_C=\dim P=d$, all flats through $0$, with basis $w_i$ of $W_C$, $p_i$ of $P$. Put $\tau_3\equiv1$, $\tau_2\equiv1$, $\tau_1=(-1)^{\sum_i\langle w_i^*,x\rangle\langle p_i^*,x\rangle}$. The three forms agree on $W_C$ (all zero), so $K_C=W_C$ and the route's display reads $\log_2\dim\mathcal C(C)\le2+2d-d$. But $(a,b)\in G_1\cap G_2$ forces $\widetilde B_{\tau_1}(a,\cdot)=0$ on $W_1$, and that form is nondegenerate, so $a=0$. Hence $|G_C|=2^{n-2d}$, the signs agree, and $\log_2\dim\mathcal C(C)=2d>d+2$ for $d\ge3$. The route's step "for each $w\in K_C$ the common extensions exist" uses agreement on $W_C$, while extension needs agreement on $W_1\cap W_2\supsetneq W_C$. The final tree display survives, with another proof.

**S3904.** Let $G^{(j)}=\bigcap_{i\le j}G_{l_i}$, $V_j=\sum_{i\le j}W_{l_i}$, $W^{(j)}=\bigcap_{i\le j}W_{l_i}$, $K^{(j)}$ the projection of $G^{(j)}$ to the first coordinate. The kernel of the projection is $V_j^\perp$, so $n-\log_2|G^{(j)}|=\rho_j:=\dim V_j-\dim K^{(j)}$, and $\rho_1=0$.

Step $j\to j+1$, with $\ell=l_{j+1}$, parent $p$, $P=W_\ell\cap W_p$, $\sigma=\dim(W_\ell\cap V_j)-\dim P$. Put $K=K^{(j)}\cap W_\ell=K^{(j)}\cap W^{(j+1)}$, so $\dim K\ge\dim K^{(j)}-(\dim W^{(j)}-\dim W^{(j+1)})$. For $a\in K$ pick $(a,b)\in G^{(j)}$. The class of $b$ is determined modulo $V_j^\perp$, so $\theta(a):=(b-\widetilde B_{\tau_\ell}(a,\cdot))|_{W_\ell\cap V_j}$ is well defined and linear in $a$. A functional on $W_\ell$ extends by zero on $V_j$ iff it vanishes on $W_\ell\cap V_j$, so $K^{(j+1)}=\ker\theta$. Since $(a,b)\in G_p$ and $a\in P$, we have $\theta(a)|_P=(\widetilde B_{\tau_p}-\widetilde B_{\tau_\ell})(a,\cdot)|_P$, of rank $\le\tilde r_\ell$. So $\mathrm{rank}\,\theta\le\tilde r_\ell+\sigma$. Also $\dim V_{j+1}=\dim V_j+c(\ell)-\sigma$. Therefore
$$\rho_{j+1}\le\rho_j+c(\ell)+\tilde r_\ell+(\dim W^{(j)}-\dim W^{(j+1)}),$$
with $\sigma$ cancelling. Summing gives $n-\log_2|G_C|\le(\dim W_{l_1}-d_C)+\sum_{v\ne l_1}(c(v)+\tilde r_v)$. By S2340(1), $\bigcap_lH_l$ is the common kernel of the $m-1$ sign ratios along the tree, so it has index $\le2^{m-1}$ in $G_C$, and $\log_2\dim\mathcal C(C)=n-\log_2|\bigcap_lH_l|$. $\square$

By S2860(1), $\tilde r_v\le2r_{v,p(v)}+2$, which gives the route's final display.

**S3905** is the route's proof of Theorem 4.1(2): take isotropic subspaces edge by edge (a form of rank $2r$ on $X$ has an isotropic subspace of codimension $r$, and restriction does not raise rank). On a coset of $U$ each $\ell_{uv}$ is constant and each $\beta_{uv}$ is affine. Cut by the $m-1$ affine forms. Ratios to $\tau_{l_1}$ are products along tree paths.

Route Theorem 4.1(3) gets no successor: it restates S2881-S2883 on $A_C$ and has no user.

## 4. Slicing at k=7 (S3907, S3908, S3912) {#sec-4}

The route's proof of Theorem 4.1 does not stand (R16): "$\Delta_T=0$ by S2800" is in neither S2800 nor route 26, and $\Delta_T\mathbf 1_{C_T}$ is not a web on flats. Here is the repair R16 outlined, on ambient flats as in S3000, with F4 for the closure.

**S3907.** $k=7$, $T\ge24$ an integer, $L,H,U=U_{\le T}$ at $T$. Run S2664 at $e_{\mathrm{sh}}=2$ (any $T\ge k$ is allowed there). Terminal coefficients $c_l^{(2)}\in\varpi^{-2}R$, and pieces of depth $\le2$ are untouched, since a piece never enters an effective shell above its own depth. By S2664(2), $\widetilde G^{(2)}=\sum_Hc_l^{(2)}\tau_l\mathbf 1_{A_l}$ equals $\mathbf 1_{\Lambda_7}$ off $U\cup\mathcal E_{\mathrm{sh}}$. By S2664(3), a point of $\mathcal N_e^{\mathrm{eff}}$ has at least two pieces of $H^{\mathrm{eff}}_{=e}\subseteq H_{\ge3}$ and at least three of $H_{\ge1}$, as $e\ge3$ and $H^{\mathrm{eff}}_{=e-1},H^{\mathrm{eff}}_{=e-2}\subseteq H_{\ge1}$. So $\mathcal E_{\mathrm{sh}}\subseteq(\mathrm{Ov}_2(H_{\ge3})\cap\mathrm{Ov}_3(H_{\ge1}))\setminus U$, as in S2669(1).

Now work at $e_{\mathrm{sh}}=0$, $H_{\mathrm{deep}}=H_{\ge1}$, with $T_{\ge s}(x)=\{l\in H_{\ge s}:x\in A_l\}$. Let $\mathcal T$ be the set of $Q\in\binom{H_{\ge1}}3$ with $|Q\cap H_{\ge3}|\ge2$ and $\Omega_Q^\circ:=C_Q^{\mathrm{deep}}\setminus U\ne\emptyset$. By S2401, $Q=\{l_1,l_2,l_3\}$ has $e_1=e_2>e_3$, so $l_1,l_2\in H_{\ge3}$ and $|\mathcal T|\le\binom{|H_{\ge3}|}2|H_{\ge1}|$, and $\lambda_{l_1}-\lambda_{l_2}$ has a constant parity $b_Q$ on $\Omega_Q^\circ$. Put $A_{Q,a}=\{x\in A_Q:\lambda_{l_1}-\lambda_{l_2}\equiv b_Q,\ \lambda_{l_1}-\lambda_{l_3}\equiv a\}$, $\Omega_{Q,a}^\circ=\Omega_Q^\circ\cap A_{Q,a}$. As in S3000(2), S0420 gives $f_{l,Q,a}\in\varpi^{-2}R$ with $\sum_{l\in Q}f_{l,Q,a}\tau_l=t_{\mathrm{deep}}$ on $\Omega_{Q,a}^\circ$; here $t_{\mathrm{deep}}\in R$ by S2240(1). Let
$$G=\widetilde G^{(2)}+\sum_{Q\in\mathcal T,\ \dim A_{Q,a}>T}\ \sum_{l\in Q}(f_{l,Q,a}-c_l^{(2)})\tau_l\mathbf 1_{A_{Q,a}}.$$
Every term has depth $\le2$ on a flat of dimension $\ge T+1\ge25=7+\lceil\frac72\cdot5\rceil$. Let $\mathcal R=\bigcup\{\Omega_{Q,a}^\circ:Q\in\mathcal T,\ \dim A_{Q,a}\le T\}$ and $Z=U\cup\mathcal R\cup\mathcal E_4^{\mathrm{strat}}(H)$.

*Claim: $G=\mathbf 1_{\Lambda_7}$ off $Z$.* Let $x\notin Z$, so $x\notin U$. If $|T_{\ge3}(x)|\le1$ or $|T_{\ge1}(x)|\le2$: no $Q\in\mathcal T$ has $x\in A_Q$, and $x\notin\mathcal E_{\mathrm{sh}}$, so $G(x)=\widetilde G^{(2)}(x)=\mathbf 1_{\Lambda_7}(x)$. Otherwise $|T_{\ge3}(x)|\ge2$, and $|T_{\ge1}(x)|\ge4$ would put $x$ in $\mathcal E_4^{\mathrm{strat}}$, so $Q_0:=T_{\ge1}(x)$ has size $3$, $Q_0\in\mathcal T$, and $x\in\Omega_{Q_0,a_0}^\circ$ for one $a_0$. Since $x\notin\mathcal R$, $\dim A_{Q_0,a_0}>T$. No other correction is active: another $Q$ has $Q\not\subseteq Q_0$, and the other parity misses $x$. So $G(x)=\sum_{l\in H\setminus H_{\ge1}}c_l\tau_l(x)\mathbf 1_{A_l}(x)+\sum_{l\in Q_0}f_{l,Q_0,a_0}\tau_l(x)=t^H_{\mathrm{sh}}(x)+t_{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_7}(x)$. $\square$

F4, then F1: $\binom n7\le h_{Z^{\ge7}}(7)\le|L|D_7(T)+2|\mathcal T|D_7(T)+h_{(\mathcal E_4^{\mathrm{strat}})^{\ge7}}(7)$. $\square$

**S3908.** $T\ge31$. Apply S3000(2) at $e_{\mathrm{sh}}=2$, so $H_{\mathrm{deep}}=H_{\ge3}$. The web has depth $\le4$ on flats of dimension $\ge T+1\ge32=7+\lceil\frac72\cdot7\rceil$, and equals $\mathbf 1_{\Lambda_7}$ off $Z=U\cup\mathcal R'\cup(\mathrm{Ov}_4(H_{\ge3})\setminus U)$, with $\mathcal R'$ inside at most $2\binom{|H_{\ge3}|}3$ flats $A_{Q,a}$ of dimension $\le T$. F4 and F1 finish. $\square$ This is the route-26 mechanism with the pairing of S3621 in place of S0052; compare S3931, S3934, which have a smaller residual and no upward refinement.

**S3912.** Same web and $Z$. Cover $\mathcal R'$ differently. An atom $\Omega_{Q,a}^\circ$ with $\dim A_{Q,a}\le T$ has leaders $l_1,l_2$ of equal depth (S2401). If $\dim(A_{l_1}\cap A_{l_2})\le d_2$ it lies in that pair flat. Otherwise it lies in $A_{Q,a}$, and each $l_3$ gives at most $2$ such flats. $\square$

## 5. The gap in S3104 (S3909, S3910, S3911) {#sec-5}

**What S3104 needs.** Write $\mathcal E$ for $\mathcal E_4^{\mathrm{strat}}(H)$ or $\mathcal E_4^{\mathrm{cut}}(H)$. S3907, S3908 give $\binom n7\le(\text{cubic budget})D_7+h_{\mathcal E^{\ge7}}(7)$, and by F3
$$|\mathcal E\cap\Lambda_7|\ \le\ h_{\mathcal E^{\ge7}}(7)\ \le\ |\mathcal E\cap\Lambda_7|+h_{\mathcal E^{>7}}(7).$$
S3103 bounds the left end. The reduction needs the middle term $\le(1-\delta)\binom n7$. So the missing input is exactly a bound on the part of $\mathcal E$ strictly above the layer: S3103 with constant $\delta$ together with $h_{\mathcal E^{>7}}(7)\le\frac\delta2\binom n7$ would suffice. Points of $\mathcal E$ of weight $<7$ cost nothing.

The closing statement behind all of this is qualitative. S3621(2) says: if $y\in\Lambda_7\setminus Z$ then $y\in\mathrm{cl}_7(Z\cap W_y)$. So one point $y\in\Lambda_7\setminus Z$ with $y\notin\mathrm{cl}_7(Z\cap W_y)$ already contradicts low rank. By duality this means that no word of $\mathrm{RM}(n-15,n-7)$ on $W_y\cong\mathbb F_2^{n-7}$ containing $y$ has its support in $\{y\}\cup(Z\cap W_y)$. Any bound on $h_{\mathcal E^{\ge7}}$ is a counting route to that. S3103 gives points $y\notin Z$ and says nothing about $Z\cap W_y$, because that set consists of points of weight $>7$.

**S3909: no general lemma can supply the bound.** Let $n\ge26$, $T<n-1$, $F$ the even-weight hyperplane. Take
$$\mathbf 1_{\Lambda_7}=\sum_{y\in\Lambda_7}\mathbf 1_{\{y\}}+\varpi^{-6}\big(\mathbf 1_F-\mathbf 1_F+i\mathbf 1_F-i\mathbf 1_F\big).$$
Then $U_{\le T}=\Lambda_7$ misses $F$, $H=H_{\ge3}=H_{\ge1}$ is the four pieces, and $\mathcal E_4^{\mathrm{strat}}(H)=\mathcal E_4^{\mathrm{cut}}(H)=F$. So $\mathcal E\cap\Lambda_7=\emptyset$. Identify $F$ with $\mathbb F_2^{n-1}$ by dropping $x_n$; degree-$\le7$ functions on $F$ are $\mathrm{RM}(7,n-1)$, of minimum weight $2^{n-8}$. A function among them vanishing on $F^{\ge8}$ has support in the even points of weight $\le6$, of which there are at most $\sum_{j\le3}\binom n{2j}<2^{n-8}$ for $n\ge26$. So it is zero, and $h_{F^{\ge8}}(7)=D_7(n-1)\ge\binom{n-1}7+\binom{n-1}6=\binom n7$. $\square$

The decomposition is not minimal, so this refutes nothing about S3103. It shows that the implication cannot come from a lemma on exact decompositions alone: minimality or the $Cn^2$ modification must be used. Note also that $h$ overstates what closure needs here: $\mathrm{cl}_7(F)=F$ misses $\Lambda_7$ entirely. The Hilbert count is a sufficient condition, and the local closure above is the sharper one.

**S3911.** Let $\delta,C,n_0$ be as in S3910, $n$ large, and let $M\le\chi(D^n_7)+Cn^2$ be the rank of the modified decomposition. In case (a), S3907 at $T=T_*=a_N+17\ge24$ gives $\binom n7\le(M+M^3)D_7(T_*)+(1-\delta)\binom n7$, using $2\binom{|H_{\ge3}|}2|H_{\ge1}|\le M^3$. In case (b), S3908 at $T_*^{(2)}=a_N+24\ge31$ and monotonicity, since $\mathrm{Ov}_4(H_{\ge3})\setminus U\subseteq\mathcal E_4^{\mathrm{cut}}(H)$, give the same with $M+2\binom M3$ and $D_7(T_*^{(2)})$. Either way $\delta\binom n7\le2M^3D_7(a_N+24)$. With $a_N\le7\log_2n+1$, $D_7(a_N+24)\le(8\log_2n)^7$ for large $n$, and $\binom n7\ge(n/7)^7$:
$$M\ \ge\ (\delta/2)^{1/3}\,56^{-7/3}\,(n/\log_2n)^{7/3},$$
and $\chi(D^n_7)\ge M-Cn^2$, which is of the same order. For $\epsilon<\frac13$ this exceeds $n^{2+\epsilon}$ for large $n$: S0622 with $k=7$. S0023 follows by S0623. The rate $\chi(T^{\otimes m})=\Omega_\delta((m/\log m)^{7/3})$ follows from S0302 with $n=\lfloor m/4\rfloor+1$, as $\chi(T^{\otimes m})$ is monotone in $m$ by projection. $\square$

Everything in the route's proof other than the identification of $h$ checks (R16). The thresholds of S3103 are kept, so S3910 implies S3103 by F3. Since S3907, S3908 hold at $T=24$, $T=31$, one could state S3910 at those constants and lose the logarithm; I keep the sealed thresholds so that the relation to S3103 stays literal.

## 6. General multiplicity (S3913) {#sec-6}

S2624 at $e_{\mathrm{sh}}=2$ and $e_*=e^*_{\mathrm{acell}}(\mu_0)=4+s_{\mathbb R}(\mu_0)$ has $T_*(\mu_0)=a_N-1+\lceil\frac k2(7+s_{\mathbb R}(\mu_0))\rceil$, $H_{\mathrm{deep}}=H_{\ge3}$, and its family lives on $H_{\ge5}$:
$$\binom nk\le\Big(|L|+\sum_{j=3}^{\mu_0}2^{j-1}\binom{|H_{\ge5}|}j\Big)D_k(T_*(\mu_0))+h_{\mathrm{Ov}_{\mu_0+1}(H_{\ge3})\setminus U}(k).$$
If the last term is $\le(1-\delta)\binom nk$ then $\delta\binom nk\le2^{\mu_0+1}M^{\mu_0}D_k(T_*(\mu_0))$. Since $D_k(T_*(\mu_0))=O_{k,\mu_0}((\log n)^k)$ and $\binom nk\ge(n/k)^k$, the rank bound follows. $\square$

The sealed S3105 took $5+\bar e$ with $H_{\ge3}$, the same mismatch as S3101, and set $\bar e_{\mathrm{acell}}(7)\le6$, against $s_{\mathbb R}(7)=8$. Its second inequality (no $2^{j-1}$) is unproved: S2623(1) sums over all active $T$ and gives neither $j\ge3$ nor deepness (R16).
