# Line 03: structured block elimination

Status: DONE (2026-11-23). No exponent below $\frac12$. The step-cost lever of Sinha-Lovitz elimination is closed (fixed identities S39481; sparse targets, adaptive accounting included, S39483); free symmetric elimination is capped at $\Delta$ (S39484). The code lever is reduced to the open rich-cluster hypothesis RC$_a$ (S39486), which gives $\mathrm{fs}(W_m^{\otimes J})\ge n^{(1+a)/a-o(1)}$ (S39487). Cards S39480-S39487 in `cards-03/`.

## 0 Inputs read

- Brief `00-brief.md` (line 03); `attacks/round59-bk-star/README.md` (Outcome).
- Sinha-Lovitz engine: S2300, S2301, S2302, S2303 and the proofs in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` §1-§4 (clustering Lemma 1.3, block elimination Lemma 2.1, deficit recurrence §3).
- Rounds 38-39 on the same engine (INDEX rows, then cards): S3421 ($\mathcal B_{\rm DP}$), S4391 (adaptive $r$, constants $2\sqrt{2\log_2\gamma}$), S4394 ((A) constant 4; (B) constant $2\sqrt2$ on Regime I/II runs), S4450 (coset Gram), S4451 (leverage glue, tensor, trees $3s-2$), S4452 (separator, one-shot), S4453 (product density $s^{-\kappa}$), S4455 (certificate barrier $\frac23n^2$), S4465 (block-additive clusters, does not iterate).
- Stall structure: S38251, S38253, S38330, S38333, S38609, S38640, S38850, S39063, S39220, S39222.
- `ledger/TEMPLATE.md`. File `01-formulation.md` was a skeleton when read; I did not wait for lines 01, 02.
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`.

**Conventions.** $H$ is an abelian group of commuting Hermitian signed Paulis on $N$ qubits without $-I$, $|H|=2^h$, $P=\mathbb E_{g\in H}g$ its code projector, $Q_g=\frac12(I-g)$, $\Pi_\chi=\mathbb E_g\chi(g)g$ for characters $\chi$ of $H$ (syndromes). The Sinha-Lovitz (S-L) step is the identity
$$v=Pv+2\,\mathbb E_{g\in H}Q_gv,\qquad \Lambda(v)\le\sqrt D\|Pv\|+2\,\mathbb E_g\Lambda(Q_gv)$$
(S2301(1)). For $u=(I-P)v\ne0$ its **cost** is $\rho(u)=(2\,\mathbb E_g\|Q_gu\|)^2/\|u\|^2$; S-L bound it by $2$ (Jensen), and the DP is $b_t=D+\rho\,b_{t-q}$ ($\rho=2$ for states, $4$ with the deficit, S2302, S4394). "Hull" of a set of stabilizer states = the smallest stabilizer code containing it (the merged codes of S2300(2) are hulls).

## 1 Claims

**Summary.** The S-L step has two costs: the factor $\rho$ per eliminated cluster and the code dimension $D$ of the cluster. Exponent $\gamma<\frac12$ needs $\rho=1+O(r^{-\beta})$ or $\log D=O(r^a)$, $a<1$ (§1.1). The $\rho$ side is closed: $\rho=2$ is optimal for fixed identities (§1.2), and for sparse targets, which are the uncertainty targets, every Pauli-average step pays $2(1-o(1))$ even with adaptive accounting (§1.3-1.4). Free eliminations (target symmetries) are capped by $\Delta$ at a stall, and the W-tower target has only $J$ Weyl symmetries (§1.5). The $D$ side is open: stall structure does not control hulls (rich clusters exist in the $t_\pi$ family, §1.6), and code hulls are not necessary (paths, §1.6). Precise open statement RC$_a$ and its reduction (§1.8).

### 1.1 Elimination calculus (PROVED; card S39480)

**Lemma A.** Let $k\ge2$, $1\le r\le k$, $\rho\ge1$, $M\ge1$, $b_0=0$, and suppose for $1\le t\le k$: $b_t\le M$ if $t<r$; and for $t\ge r$, $b_t\le\max\{M,\ D+\rho\,b_{t-q}\}$ for some $q\in[r,t]$, with $D\le M$. Then
$$b_k\le M\sum_{j=0}^{\lfloor k/r\rfloor}\rho^j\le M\,(\lfloor k/r\rfloor+1)\,\rho^{\lfloor k/r\rfloor}.$$
*Proof.* Induction: $b_t\le MS_{\lfloor t/r\rfloor}$, $S_j=\sum_{i\le j}\rho^i$; the step uses $\lfloor(t-q)/r\rfloor\le\lfloor t/r\rfloor-1$ and $M+\rho MS_{j-1}=MS_j$. $\square$

With $L=\log_2(2k)$:
- (i) **Cheap steps.** If $\rho\le1+\kappa r^{-\beta}$ ($\kappa,\beta>0$) and $\log_2M\le A\,rL$ (S-L codes: $M=(2k)^{4r}$, $A=4$), then $\log_2b_k\le ArL+1.45\kappa kr^{-1-\beta}+\log_2(k+1)$, and $r=\lceil(\kappa k/(AL))^{1/(2+\beta)}\rceil$ gives $\log_2b_k=O_{A,\kappa,\beta}\big(k^{\frac1{2+\beta}}L^{\frac{1+\beta}{2+\beta}}\big)$. So $\gamma=\frac1{2+\beta}<\frac12$; $\rho=1+O(1/r)$ gives $\gamma=\frac13$.
- (ii) **Rich clusters.** If $\rho\le4$ and $\log_2M\le C\,r^aL$ ($0<a\le1$), then $r=\lceil(k/L)^{1/(1+a)}\rceil$ gives $\log_2b_k\le(C2^a+2)\,k^{\frac a{1+a}}L^{\frac1{1+a}}+\log_2(k+1)$, so $\gamma=\frac a{1+a}$.
- (iii) **Floor.** If $\rho\ge2$ and $M\ge2^{c(r-1)}$ for every admissible $r$, the right side of Lemma A is $\ge2^{\max(c(r-1),\lfloor k/r\rfloor)}\ge2^{\sqrt{ck}-c-1}$ for every $r$.

(ii): $r^a\le2^a(k/L)^{a/(1+a)}$ and $2\lfloor k/r\rfloor\le2k^{a/(1+a)}L^{1/(1+a)}$. (iii): if $c(r-1)<\sqrt{ck}-c$ then $r<\sqrt{k/c}$ and $\lfloor k/r\rfloor\ge\sqrt{ck}-1$. Reading: with $\rho\ge2$ and codes exponential in the cluster size, $\gamma=\frac12$ is the end of the method, whatever the log factors; S4391 had the case $D=(2t)^{2(q-1)}$. To go below $\frac12$, one of the two levers must improve by a power of $r$.

### 1.2 The factor 2 is optimal for fixed identities (PROVED, barrier; card S39481)

**Theorem B.** Let $H$, $P$ be as above, $|H|=2^h\ge2$, $Y=\mathrm{range}(I-P)$, $d=\dim Y=2^N(1-2^{-h})$. Suppose
$$I-P=\sum_{\alpha}\lambda_\alpha W_\alpha\Pi_\alpha$$
with $\lambda_\alpha\in\mathbb C$, $\Pi_\alpha$ orthogonal projectors with $\Pi_\alpha P=0$ and $\mathrm{rank}\,\Pi_\alpha\le R$, and $W_\alpha$ isometric on $\mathrm{range}\,\Pi_\alpha$ (every elimination map of S-L type: Clifford, or a Clifford followed by discarding and re-preparing qubits, after a Pauli code projection killing the cluster code). Then for $u$ uniform on the unit sphere of $Y$,
$$\mathbb E_u\sum_\alpha|\lambda_\alpha|\,\|W_\alpha\Pi_\alpha u\|\ \ge\ \sqrt{d/(R+1)} .$$
Hence $\sup_{u\in Y}\big(\sum_\alpha|\lambda_\alpha|\|W_\alpha\Pi_\alpha u\|/\|u\|\big)^2\ge d/(R+1)$, and if every $\Pi_\alpha$ is a stabilizer code projector $\ne I$ ($R\le2^{N-1}$), the worst-case cost is $\ge2(1-2^{-h})/(1+2^{1-N})$.

(b) The S-L identity ($\lambda=2/|H|$, $W=I$, $\Pi_g=Q_g$) has $\rho(u)\le2$ for all $u$, and $\rho((I-P)s)=2(1-2^{-h})$ for every normalized stabilizer state $s$ with $\pm g\notin G_s$ for all $g\in H\setminus\{I\}$.

*Proof.* $\Pi_\alpha P=0$ gives $\mathrm{range}\,\Pi_\alpha\subseteq Y$. Trace: $d=\mathrm{Tr}(I-P)=\sum\lambda_\alpha\mathrm{Tr}(W_\alpha\Pi_\alpha)$ and $|\mathrm{Tr}(W_\alpha\Pi_\alpha)|\le\|W_\alpha\Pi_\alpha\|_1=R_\alpha$, so $\sum|\lambda_\alpha|R_\alpha\ge d$. Moments: $\|\Pi_\alpha u\|^2\sim\mathrm{Beta}(R_\alpha,d-R_\alpha)$, so $\mathbb EX^2=R/d$, $\mathbb EX^4=\frac{R(R+1)}{d(d+1)}$ for $X=\|\Pi_\alpha u\|$, and Hölder $\mathbb EX\ge(\mathbb EX^2)^{3/2}(\mathbb EX^4)^{-1/2}$ gives $\mathbb EX\ge R_\alpha/\sqrt{(R_\alpha+1)d}$. Sum: $\ge\sum|\lambda_\alpha|R_\alpha/\sqrt{(R+1)d}\ge\sqrt{d/(R+1)}$. (b): $\|\Pi_\chi s\|^2=\mathbb E_g\chi(g)\langle s|g|s\rangle=2^{-h}$ for every $\chi$; so $\|Q_gu\|^2=\frac12$ for $g\ne I$, $\|u\|^2=1-2^{-h}$, $\rho=4(1-2^{-h})^2\cdot\frac12/(1-2^{-h})$. $\square$

Reading. No fixed linear identity built from postselection maps beats S-L's $\rho=2$ by more than $1+2^{1-N}$, and one stabilizer residual already realizes it. A cheaper step must depend on the residual (adaptive accounting) or use maps that are not of the form "isometry after code projection". Scope: the Haar average is over all of $Y$; the DP needs only residuals of stabilizer combinations, and (b) shows they include worst cases for the S-L identity. For other identities restricted to stabilizer residuals: SKETCH (stabilizer states are a 3-design; the fourth moment is not Haar).

### 1.3 Adaptive cost of one S-L step (PROVED; card S39482)

For $0\ne u\in Y$ put $p_\chi=\|\Pi_\chi u\|^2/\|u\|^2$ over nontrivial $\chi$ ($\sum p_\chi=1$), $p_{\max}=\max p_\chi$, $\mathrm{coll}=\sum p_\chi^2$.

**Proposition C.**
- (a) $1\le\rho(u)\le2$, and $\rho(u)=1$ iff $u$ lies in one syndrome space.
- (b) $\rho(u)\ge2(1-\mathrm{coll}/2)^2\ge2(1-\mathrm{coll})\ge2(1-p_{\max})$.
- (c) $\rho(u)\le(\sqrt{p_{\max}}+\sqrt{2(1-p_{\max})})^2\le1+4\sqrt{1-p_{\max}}$.
- (d) If $hu=u$ for all $h$ in a subgroup $H_0\le H$ of index $2^{h_1}$, then $\rho(u)\le2(1-2^{-h_1})$; $h_1=1$ gives $\rho=1$.
- (e) Inheritance: if $hv=v$ for $h\in H_0\le H$ and $g\in H$, then $hQ_gv=Q_gv$ and $gQ_gv=-Q_gv$.

*Proof.* $X_g:=\|Q_gu\|^2/\|u\|^2=\sum_{\chi(g)=-1}p_\chi$; over uniform $g\in H$ each nontrivial $\chi$ has $\Pr[\chi(g)=-1]=\frac12$, and two distinct nontrivial $\chi,\chi'$ give independent signs. So $\mathbb EX=\frac12$, $\mathbb EX^2=\frac14+\frac14\mathrm{coll}$, and $\rho=4(\mathbb E\sqrt X)^2$. (a) Jensen for the upper bound; $\sqrt X\ge X$ on $[0,1]$ gives $\rho\ge1$, with equality iff $X_g\in\{0,1\}$ for all $g$, i.e. $u$ is a joint eigenvector. (b) For $y\ge0$, $\sqrt y\ge1+\frac{y-1}2-\frac{(y-1)^2}2$ (equality at $0,1$; the difference is $\ge0$ on $[0,\infty)$). Put $y=2X$: $\mathbb E(y-1)=0$, $\mathbb E(y-1)^2=4\mathrm{Var}X=\mathrm{coll}$, so $\mathbb E\sqrt X\ge\sqrt{1/2}\,(1-\mathrm{coll}/2)$. (c) Split $u=u_0+u_1$, $u_0$ the heaviest syndrome component: $2\mathbb E\|Q_gu_0\|=\|u_0\|$ and $2\mathbb E\|Q_gu_1\|\le\sqrt2\|u_1\|$; then expand. (d) $Q_gu$ depends on $gH_0$ only and vanishes on $H_0$; Cauchy-Schwarz over the $2^{h_1}-1$ nontrivial cosets with $\sum_{\bar g}\|Q_{\bar g}u\|^2=2^{h_1-1}\|u\|^2$ gives $4\cdot2^{-2h_1}(2^{h_1}-1)2^{h_1-1}$. (e) $H$ is abelian. $\square$

Reading. Cheap steps ($\rho=1+O(r^{-\beta})$) happen exactly when residuals are nearly single-syndrome: $1-\mathrm{coll}=O(r^{-\beta})$ is necessary by (b) and $1-p_{\max}=O(r^{-2\beta})$ sufficient by (c). Symmetries of the vector that lie in the cluster group help by (d) and are inherited by (e), but only those commuting with later groups survive.

### 1.4 Sparse targets pay the full factor 2 (PROVED, barrier, NORM-BASED; card S39483)

Work on functions $f:\mathbb F_2^n\to\mathbb C$ ($N=n$; for the QUP, S2303(2), the Choi-picture codes of diagonal Cliffords contain the diagonal group $\{Z^w\otimes Z^w\}$, so their effective action on diagonals is a Weyl group on functions, S4270). Every $g\in H$ is $\pm i^{\cdot}X^{u_g}Z^{w_g}$. Put $H_Z=\{g:u_g=0\}$, $U=\{u_g:g\in H\}$ (so $|U|=|H|/|H_Z|$; $H_Z=\{I\}$, "graph type", for every cluster of full-support phases and on all Regime I/II runs of S4394(B)), and $\sigma_U(f)=\max_x|\mathrm{supp}f\cap(x+U)|$.

**Theorem D.** (a) For every character $\chi$, $\|\Pi_\chi f\|^2\le\frac{\sigma_U(f)}{|U|}\|f\|^2$.
(b) If $\varepsilon=\sigma_U(f)/|U|\le\frac14$ and $u=(I-P)f$, then $\|Pf\|^2\le\varepsilon\|f\|^2$, $p_{\max}(u)\le\frac{\varepsilon}{1-\varepsilon}$ and $\rho(u)\ge2(1-\tfrac43\varepsilon)$.
(c) $\mathrm{supp}\,Q_gf\subseteq\mathrm{supp}f\cup(\mathrm{supp}f+u_g)$, so $\sigma_{U'}(Q_gf)\le2\sigma_{U'}(f)$ for every subspace $U'$.
(d) (Run bound.) Let a certificate tree for $f_0$ have at each internal node $\nu$ a group $H_\nu$, children $Q_gf_\nu$ ($g\in H_\nu$) and value $c_\nu\ge2\,\mathbb E_{g}c_{\nu g}$ (every S-L-identity certificate, adaptive or not, with or without deficit factors), $c_\nu\ge\|f_\nu\|$ at every node (true for any valid certificate, $\Lambda\ge\|\cdot\|$), and every leaf carrying a nonzero vector at depth $\ge L$. If every node at depth $\ell<L$ has $\varepsilon_\ell:=2^\ell\sigma_{U_\nu}(f_0)/|U_\nu|\le2^{\ell-L-2}$, then
$$c_{\rm root}^2\ \ge\ 2^L\prod_{j\ge3}\big(1-\tfrac43 2^{-j}\big)\big(1-2^{-j}\big)\,\|f_0\|^2\ \ge\ 2^{L-1}\|f_0\|^2 .$$

*Proof.* (a) Each $g$ maps functions on a coset $c=x+U$ to functions on $c$, so $\|\Pi_\chi f\|^2=\sum_c\|\Pi_\chi f|_c\|^2$. Abelianness gives $u_g\cdot w_{g'}=0$ for $g'\in H_Z$, so $H_Z$ acts on functions on $c$ by scalars. If $\varphi$ on $c$ is a joint $\chi$-eigenvector, then $(g\varphi)(y)=\theta(y)\varphi(y+u_g)$ with $|\theta|=1$ forces $|\varphi(y+u)|=|\varphi(y)|$ for $u\in U$: $|\varphi|$ is constant, so the eigenspace on $c$ has dimension $\le1$ and is spanned by $e$ with $|e|\equiv1$. Then $\|\Pi_\chi f|_c\|^2=|\langle e,f|_c\rangle|^2/|U|\le|\mathrm{supp}f\cap c|\,\|f|_c\|^2/|U|$; sum over $c$. (b) $\|(I-P)f\|^2\ge(1-\varepsilon)\|f\|^2$, and $\Pi_\chi u=\Pi_\chi f$ for $\chi\ne1$; then Proposition C(b) with $\mathrm{coll}\le p_{\max}\le\frac43\varepsilon$. (c) $(Q_gf)(y)=\frac12(f(y)-\theta(y)f(y+u_g))$, and the shifted part meets $x+U'$ in a translate of $\mathrm{supp}f\cap(x+u_g+U')$. (d) By (c), $\sigma_{U_\nu}(f_\nu)\le2^\ell\sigma_{U_\nu}(f_0)$. Induct from depth $L$ with $c_\nu\ge\beta_\ell\|f_\nu\|$: $c_\nu\ge2\beta_{\ell+1}\mathbb E_g\|Q_gf_\nu\|=\beta_{\ell+1}\sqrt{\rho(u_\nu)}\,\|(I-P_\nu)f_\nu\|\ge\beta_{\ell+1}\sqrt{2(1-\frac43\varepsilon_\ell)(1-\varepsilon_\ell)}\,\|f_\nu\|$. The product over $j=L+2-\ell\ge3$ is $\ge0.54$. $\square$

Reading. For the uncertainty targets ($1_{E^J}$, $\delta_0$, $|\mathrm{supp}f_0|=\sigma_0$) the hypothesis of (d) is $L+2+\log_2\sigma_0+\log_2D_\nu+\log_2|H_{Z,\nu}|\le n$ at every node, which is exactly the regime where a depth-$L$ certificate could still yield a contradiction ($c^2/\|f_0\|^2$ must stay below about $2^n/\sigma_0$). There every level costs $2(1-O(2^{\ell-L}))$: adaptive accounting gains at most a factor $2$ over $\rho=2$. A gain needs shallow trees (few levels, i.e. large clusters with small hulls, or early terminal separation): the $D$ side. The sparsity that defines the uncertainty problem is what spreads the syndromes (it is the uncertainty principle on $U$ itself). Scope: certificates built from the S-L identity; S4465's telescoping and S4452's separators are other step types.

### 1.5 Free elimination by symmetries is stall-capped (PROVED; card S39484)

The only elimination with no norm loss uses symmetries of the vector itself.

**Proposition E.** (a) Let $\Phi=\sum_{t\in T}c_tt$ with $T$ linearly independent normalized stabilizer states and $G$ an abelian group of signed Paulis with $g\Phi=\Phi$ for all $g\in G$, $\Pi_G$ its code projector. Then $\Phi=\sum_{t:\Pi_Gt\ne0}c_t\Pi_Gt$, each $\Pi_Gt=2^{-a_t/2}t'$ with $t'$ a normalized stabilizer state and $a_t\ge0$; so $\Lambda_S(\Phi)\le\sum_{t:\Pi_Gt\ne0}|c_t|2^{-a_t/2}$, the list loses the $\Pi_G$-killed terms at no cost, and the other terms shrink.
(b) If $\Phi=W_m\otimes\Psi$, $T$ is optimal and $|T|<(1+\delta)\chi(\Psi)$, then at most $\Delta=|T|-\chi(\Psi)$ terms have $\Pi_Gt=0$, for every such $G$.
(c) For $m\ge3$, the signed Paulis $X^uZ^w$ (any phase) on $\mathbb F_2^{mJ}$ having $1_{E^J}$ as an eigenvector ($E$ the units of $\mathbb F_2^m$) are exactly those with $u=0$ and $w\in\mathrm{span}\{1_{B_1},\dots,1_{B_J}\}$ (block parities). The same holds for the Weyl action on the diagonal of the Choi state of $\mathrm{diag}(1_{E^J})$, modulo the trivial group $\{Z^w\otimes Z^w\}$.

*Proof.* (a) A code projector maps a stabilizer state to $0$ or to $2^{-a/2}$ times a normalized stabilizer state. (b) $\Pi_G$ is admissible with $\chi(\Pi_G\Phi)=\chi(\Phi)\ge\chi(\Psi)$, so $\dim(\mathrm{span}T\cap\ker\Pi_G)\le\Delta$ by S38609(a); the killed terms are independent vectors of that kernel. (c) $X^uZ^w1_{E^J}=\lambda1_{E^J}$ needs $E^J+u=E^J$, hence $E+u_b=E$ per block; for $m\ge3$ and $u_b\ne0$, $u_b$ would be $e_i+e_j$ and then $e_k+u_b$ has weight 3 for $k\notin\{i,j\}$. With $u=0$, $(-1)^{w\cdot x}$ is constant on $E^J$ iff each $w_b$ is constant on units. $\square$

Reading. The brief's "Pauli projectors that fix $\Phi$" are exactly the free eliminations, and $\Delta$-injectivity (S38609, S38640) is an upper bound on them: at a stall they remove at most $\Delta<\delta K$ terms, a $(1+\delta)$ effect. In the QUP picture the W-tower target has only the $J$ parities (already used by S38850(a) to pass to $O^J$), so Proposition C(d) can save only on the $J$ parity directions of a cluster group. The S-L maps $Q_g$ do not fix $\Phi$, so $\Delta$-injectivity says nothing about them.

### 1.6 The $D$ side: hulls are not controlled by stall structure, and not necessary (PROVED; card S39485)

**Proposition F.** (a) (Rich clusters in the barrier family of S38253(i).) Let $|C|=|R'|=m$, $t_\pi=\sum_x|x\rangle_C|\pi x\rangle_{R'}$, fix $\pi_0\in GL_m(\mathbb F_2)$, $0\ne u\in\mathbb F_2^m$ and a subspace $V\le\mathbb F_2^m$ with $\pi_0+uv^{\mathsf T}$ invertible for $v\in V$. The $2^{\dim V}$ states $t_{\pi_0+uv^{\mathsf T}}$, $v\in V$, have full $C$-support, Schmidt rank $2^m$ across $C|R'$, pairwise normalized overlaps $\frac12$ (so one threshold-merging run puts them in one cluster), and their hull has dimension $2^{1+\dim V}=2|V|$.
(b) (Paths.) For the path family of S4451(3) ($\pi_f=(-1)^{x_fy_f}$ on disjoint 2-bit blocks, $\phi_{v_i}=\prod_{j\le i}\pi_{f_j}$), adjacent phases have overlap $\frac12$, the run merges $q$ consecutive vertices into one cluster, and its hull has dimension $4^{q-1}$; yet $\mathcal B(\mathrm{span})=3s-2$ (S4451(3)).

*Proof.* (a) The stabilizer group of $t_\pi$ is $\{X^xZ^{\pi^{\mathsf T}z}\otimes X^{\pi x}Z^z\}$, all with sign $+1$. The common subgroup over the family consists of the pairs $(x,z)$ with $x\in\bigcap_{v\ne v'}\ker(u(v-v')^{\mathsf T})=V^\perp$ and $z\in\ker u^{\mathsf T}$, of dimension $(m-\dim V)+(m-1)$ out of $2m$; the hull has dimension $2^{2m-(2m-1-\dim V)}$. Overlap: $2^{-m}|\{x:(\pi-\pi')x=0\}|=2^{-m}2^{m-1}$. Near-full and maximal entanglement are clear. (b) In the Weyl picture the cluster group is a graph over the translations $U$ that fix the relative phases $\prod\pi_{f_j}$; a translation touching block $f_j$ ($j<q$) changes the derivative of exactly the phases containing $\pi_{f_j}$, so $U$ avoids the $q-1$ blocks, and $D=2^n/|U|=4^{q-1}$. $\square$

Reading. (a) The family that S38253(i) built to meet every kill inequality of a stall (near-full, maximally entangled, incoherent) has clusters with hull linear in their size; so no "stall forces exponential hulls" barrier exists at the level of those properties, and RC (§1.8) is not refuted by stall structure. (b) A family with linear peak has exponential hulls along the run: code hulls overcharge chains, so the $D$ side of S-L-type elimination is a sufficient, not a necessary, measure. The mechanism that is cheap on paths is exact independence (S4451), which does not iterate (S4452).

### 1.7 The listed stall inputs at the cluster scale (SKETCH)

Near-fullness, incoherence, heredity and the support-code budget (S38251(a)-(e), S38609(b)-(d), S38850(c), S39222(a)) each bound a count of terms or dimensions by $O(\Delta\,\mathrm{poly}(m))$ or an average over all terms. The S-L clusters live at size $r\approx k^{1/(1+a)}\ll\delta k$. So these inputs say nothing about any set of $o(\Delta)$ terms, which is where cluster hulls are decided. Example: a C-local sunflower cluster ($t_i=\varphi_i(x_C)\pi$) has all its members twisted by the same Pauli between two unit slices, so S38251(d) caps it at $5\Delta$ members: true, but $5\Delta\gg r$. Near-fullness enters only the conversion cost $2^{t_0}$ of S4394(A) (line 02), not $\rho$ or $D$. Heredity restricts a stall to $W_l\otimes\Psi$ with the same terms; per-block uncertainty is capped at $O(m^2)$ (S37853, S38333).

### 1.8 Rich-cluster hypothesis RC$_a$ and its reduction (OPEN card S39486; PROVED reduction S39487)

**Run tree.** For a list $\mathcal L_0$ of $s$ normalized stabilizer states, fix the threshold $(2s)^{-1}$ and $r=\lceil(s/\log_2(2s))^{1/(1+a)}\rceil$. At a node with list $\mathcal L$, run the merging of S2300(3) with hull codes; if it stops at a cluster $I$ in a code $\mathcal C$, the children are the lists of nonzero normalized $Q_g\psi$, $\psi\in\mathcal L\setminus I$, $g\in H_{\mathcal C}$ (as in S4394). This is the $a$-run tree of $\mathcal L_0$.

**RC$_a(f_*)$, constant $C$:** for every list $\mathcal L_0$ of $s=\mathrm{fs}(f_*)$ full-support $\mathbb Z_4$-quadratic phase states whose span contains $f_*$, every cluster $I$ formed anywhere in its $a$-run tree has hull dimension at most $(2s)^{C|I|^a}$.

S-L's merging bound (S2300(2): $(2s)^{2(|I|-1)}$) is RC$_1$ with $C=2$, a theorem. **Conjecture (S39486):** RC$_a(1_{E^J})$ holds for some $a<1$, $C$, uniformly in $m\ge3$, $J\ge1$.

**Theorem G (S39487).** If RC$_a(f_*)$ holds with constant $C$, then with $s=\mathrm{fs}(f_*)$, $L=\log_2(2s)$,
$$\log_2\frac{\|f_*\|_\infty^2}{\mathbb E|f_*|^2}\ \le\ \big((1+C2^a)2^a+2\big)\,s^{\frac a{1+a}}L^{\frac1{1+a}}+\log_2(s+1).$$
For $f_*=1_{E^J}$ on $n=mJ$ bits the left side is $J(m-\log_2m)$, so $\mathrm{fs}(W_m^{\otimes J})\ge\big(J(m-\log_2m)/(C''L^{1/(1+a)})\big)^{(1+a)/a}(1-o(1))=n^{\frac{1+a}a-o(1)}$ for $J\le m^{o(1)}$.

*Proof.* Run the induction of S4394(A) (Clifford/deficit form, step $D+4b$) on the $a$-run tree, with the merging-code bound $(2s)^{2(q-1)}$ replaced by $(2s)^{C q^a}$ and the terminal bound $2t(2s)^{2(r-2)}$ by $2s(2s)^{Cr^a}$ (the terminal estimate of S2300(3) uses only pairwise separation and $\sum_jd_j$). Stop clusters have $q\le2r-2$, so $M\le(2s)^{1+C(2r)^a}$ and $\log_2M\le(1+C2^a)r^aL$. Lemma A(ii) with $\rho=4$. For $1_{E^J}$: $\|f\|_\infty=1$, $\mathbb E|f|^2=m^J2^{-n}$. $\square$

**Restatement check of S39486.** (1) Not a scalar law (S39063): it is span-dependent hull data along one run, with no fidelity, extent or $\lambda_{\min}$; its conclusion is a support bound. (2) Not its own conclusion in disguise: RC$\Rightarrow$ peak bound, but a linear peak coexists with exponential hulls (Proposition F(b)); the converse fails on general families. (3) Not a growth law (S38721 pattern): one height $J$, no rank ratio. (4) S38253(ii): the conclusion is informative up to $s\approx n^{(1+a)/a}>n^2$. (5) S4455 does not apply: the terminal step is near-orthogonality, not pure elimination. (6) Theorem D: RC does not lower $\rho$; it shortens the tree to $O(s^{a/(1+a)})$ levels, each paying 2. (7) Calibrations: rich clusters occur in the $t_\pi$ family (F(a)); stars across $q\le J+1$ blocks of a product list have hull $c^q\le(2s)^{Cq^a}$ while $q^{1-a}\le C\log_2(2s)/\log_2c$, so product decompositions do not refute it at heights $J\le(\log s)^{1/(1-a)}$; within one block, minimal lists of $W_m$ are unknown, so $J=1$ is untested. (8) Base-uniform analogue: RC$_a(\delta_0)$ would give $\mathrm{fs}(|0^n\rangle)\ge n^{(1+a)/a-o(1)}$, the AND question of line 05; the sparse support $E^J$ is W-specific, as allowed.

### 1.9 Dead ends checked (no cards)

- **Adaptive code part.** For a sparse residual, $\|Pf\|^2\le\varepsilon\|f\|^2$ (Theorem D(a)), so the code term $\sqrt D\|Pf\|$ costs only $D\varepsilon=D^2\sigma|H_Z|/2^n$ in place of $D$. But the contradiction threshold scales the same way: the unrolled certificate is $\lesssim\|f_0\|\sum_\ell2^\ell D_\ell\sqrt{\sigma_0|H_Z|/2^n}$, and it beats $\|f_0\|\sqrt{2^n/\sigma_0}$ iff $\sum_\ell2^\ell D_\ell\lesssim2^n/(\sigma_0\sqrt{|H_Z|})$, the non-adaptive condition $D2^L<2^n/\sigma_0$. No gain (SKETCH; same arithmetic as Theorem D).
- **Block-local sunflowers via incoherence** (§1.7): capped at $5\Delta$, which is far above the cluster scale.
- **One-step symmetry saving at the root** (C(d) with the $J$ parities): changes one level by a constant.
- **Product structure.** Peak is multiplicative across tensors (S4451(2)) and density $s^{-\kappa}$ survives tensoring for product families (S4453); a stall is entangled with every block (S38252), and the separator bound S4452 is weak on the tower (every balanced cut has separator of order $n$). Nothing to add.
## 2 Obstruction

**What this line closes.** Within elimination by Pauli postselection (the engine of S2300-S2303, S3421, S4394), the per-cluster factor cannot go below 2: not by a better fixed identity (S39481), and not by charging each actual residual of a sparse target (S39483), which covers every S-L-type certificate of the uncertainty targets $1_{E^J}$ and $\delta_0$ in the regime where it could still produce a contradiction. "Eliminate $r$ terms at cost $1+O(1/r)$" is therefore impossible for these steps. Free eliminations (symmetries of $\Phi$) are exactly what $\Delta$-injectivity caps, at $\Delta$ terms (S39484). The stall inputs listed in the brief are all $O(\Delta)$-scale and silent at the cluster scale $k^{1/(1+a)}\ll\delta k$ (§1.7, SKETCH).

**Smallest open statement for this route: RC$_a$ (S39486).** Some $a<1$, $C$ such that every merging cluster $I$ in the run tree of a minimal full-support list spanning $1_{E^J}$ has hull dimension $\le(2s)^{C|I|^a}$. By S39487 it gives $\mathrm{fs}(W_m^{\otimes J})\ge n^{(1+a)/a-o(1)}$, i.e. the absolute uncertainty form with $\gamma=\frac a{1+a}<\frac12$ for the W-tower target. The chain to S0023 then needs line 02 (a decomposition of $W_m^{\otimes J}$ with $K$ terms gives a full-support list with $K_{\rm eff}\le K\,n^{o(1)}$, or any $K_{\rm eff}\le K\cdot n^{(1+a)/a-2-\epsilon}$) and the height lemma S38018 via line 01. Restatement check: §1.8 (not a scalar law, so S39063 does not apply; strictly stronger than its conclusion on general families; no rank ratio; informative above $n^2$; not pure elimination).

**Why RC may be the wrong target.** It is sufficient, not necessary: paths have linear peak and exponential hulls (S39485(b)). If minimal W-tower lists contain long merging chains, RC fails and the route needs a step whose cost is not a code dimension and that iterates. Known non-code steps do not iterate: S4465 (block-additive clusters; truncation destroys block structure) and S4452 (separators; restriction to cosets raises cut rank). Equivalently: the exponent $\frac12$ of Sinha-Lovitz on sparse targets is the product of a forced factor 2 per level and the number of levels; only a mechanism that removes $k^{1-\gamma}$ terms per level at cost $2^{O(k^{\gamma})}$ can beat it, and S4451-type independence is the only known mechanism that is cheap on chains.

**Not attempted.** Line 04's embedding question (whether skeleton sums are as hard as general phase sums) decides whether RC for $1_{E^J}$ is easier than RC for $\delta_0$; this line found no property of stall terms that bounds hulls (the stall-compatible $t_\pi$ family has rich clusters, which is evidence for RC, not a proof).

## Hand-back

Line 03 (structured block elimination), ids S39480-S39487 used (S39488-S39519 free). No exponent below $\frac12$; the step-cost lever is closed by two refereeable barriers, the code lever is reduced to one open card.

- PROVED `cards-03/S39480-elimination-calculus-cost-rho-and-code-dimension-D-give-the-exponent.md`: step factor $\rho=1+\kappa r^{-\beta}$ gives $\gamma=\frac1{2+\beta}$; code bound $\log M\le Cr^aL$ gives $\gamma=\frac a{1+a}$; $\rho\ge2$ with exponential codes pins $\frac12$.
- PROVED barrier `cards-03/S39481-fixed-elimination-identities-cost-at-least-two-the-Sinha-Lovitz-factor-is-optimal.md`: every fixed identity from postselection maps costs $\ge2(1-2^{-h})/(1+2^{1-N})$; S-L's 2 is optimal and attained on one stabilizer residual.
- PROVED `cards-03/S39482-adaptive-cost-of-a-Pauli-average-step-syndrome-collision-and-symmetry.md`: $2(1-\mathrm{coll}/2)^2\le\rho\le1+4\sqrt{1-p_{\max}}$; cheap steps need single-syndrome residuals; symmetry saving and inheritance.
- PROVED barrier, NORM-BASED `cards-03/S39483-sparse-targets-pay-the-full-factor-two-in-every-Pauli-average-step.md`: each syndrome carries $\le\sigma_U/|U|$ of a function's mass, so every S-L-type certificate of a sparse target (adaptive or not) with all leaves at depth $\ge L$ costs $\ge2^{L-1}$ whenever $L+2+\log\sigma_0+\log D+\log|H_Z|\le n$. Cost $1+O(1/r)$ is impossible for these steps.
- PROVED `cards-03/S39484-free-symmetric-elimination-is-stall-capped-and-the-W-tower-has-only-block-parities.md`: projectors fixing $\Phi$ eliminate for free but at most $\Delta$ terms at a stall (S38609); $1_{E^J}$ has only the $J$ block parities as Pauli symmetries.
- PROVED calibration `cards-03/S39485-hull-growth-rich-clusters-in-the-t-pi-family-exponential-hulls-on-paths.md`: the stall-compatible $t_\pi$ family has merging clusters with hull $2|V|$; paths have hull $4^{q-1}$ but peak $3s-2$ (hulls are sufficient, not necessary).
- OPEN `cards-03/S39486-Conj-RC-a-rich-clusters-in-run-trees-of-minimal-W-tower-phase-lists.md`: RC$_a$, hulls $\le(2s)^{C|I|^a}$ along the run tree of a minimal list spanning $1_{E^J}$ ($a=1$ is S2300). Restatement-checked: not a scalar law (S39063), strictly stronger than its conclusion, no rank ratio, informative above $n^2$.
- PROVED reduction `cards-03/S39487-RC-a-implies-peak-bound-and-full-support-rank-of-W-tower-n-to-the-1-plus-a-over-a.md`: RC$_a$ (one minimal list) gives $\mathrm{fs}(W_m^{\otimes J})\ge n^{(1+a)/a-o(1)}$. The link to $\chi$ and S0023 needs line 02's $K_{\rm eff}$ and line 01; not claimed.

Obstruction: S-L elimination pays exactly 2 per level on sparse targets, so $\gamma<\frac12$ needs removing $k^{1-\gamma}$ terms per level at cost $2^{O(k^\gamma)}$. RC$_a$ is the code form; if minimal lists contain merging chains it fails, and the route needs an iterable non-code step (S4465, S4452 do not iterate). Stall inputs ($\Delta$-injectivity, near-fullness, incoherence, heredity) act at scale $\Delta\gg$ cluster size and do not help (SKETCH). Referee targets: S39483(a),(d) and S39481(a).
