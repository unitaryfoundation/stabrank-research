# Route 29: distinct-phase hubs (residual (C2) of route 25)

**Status (2026-09-27): DONE; see Hand-back.** (C2) is not an independent obstruction. High-dimensional hubs are tame stars (conditioning-free). 25 Prop 2.1 holds with collision numbers in place of $s$. The explicit covering Grassmannian hub family on $\Lambda_3$ captures $2^{-\Omega(\sqrt n)}$. The residual is (C1$^+$), creeping drift on a graph of stars, which is a sign question, plus (W).

Labels: **Proved** (full proof here, or a one-line reduction to a refereed / Proved lemma of routes 04, 06, 10, 21, 25), **Sketch**, **Conjecture**, **Refuted**. Notation as in `21-wild-charge.md` and `25-crossframe.md`: $N=\binom nk$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$, pieces $\tau_l=2^{-m_l/2}\omega_l\mathbf 1_{A_l}$, $\hat P_S$, $\Sigma(R)$ (10 Lemma 1.3), global frames $Q$, $Q$-radical $R_Q(\tau)$, $\mathrm{rk}_Q(\tau)=m-\dim R_Q(\tau)$. For two pieces with $W_{jl}=A_j\cap A_l\ne\emptyset$: $c_{jl}=\mathrm{codim}_{A_j}W_{jl}$, $\rho_{jl}=\mathrm{rk}(\bar\omega_j\omega_l\vert_{W_{jl}})$. "Form" of a Clifford phase means its symmetric second-difference form over $\F_2$, with the $\Z_4$ diagonal allowed (15 (L1)); rank and radical refer to it.

## 0. Verdict

1. **(C2) is not an independent obstruction at high dimension.** A crowded piece (21 Cor 3.2) has Gauss–Kraft row $>\tfrac12$ only through neighbours with $\rho<2\log_2(4M)$. Two consequences:
   - **Kerdock-type hubs are low-dimensional (Prop 3.1, Proved).** A hub whose neighbours have full relative rank on the overlaps is crowded only if the overlaps have dimension $<2\log_2(4M)$. So it lives in the regime of dimension-coverage (04 Cor 2.2): polylog per piece.
   - **High-dimensional hubs are tame stars (Prop 3.2, Proved).** Every compatible, balanced neighbour of a hub $\tau_0$ is tame of order $\ge m-\rho-2e$ in the frame $Q_0$ extending $\omega_0$. So the star is one tame class, and 10 Thm 1.4 gives capture $\le\sum_lD(r_l)2^{-r_l}$ with **no conditioning hypothesis**, however large the Gauss–Kraft row.
2. **Reduction to single-flat clusters (Goal 1).** Excision (Lemma 2.2) is free: $\mathrm{cap}(V)\le\sum_E\mathrm{cap}(\mathbf 1_EV)$ for any partition into flats. With the Warning hull lemma (Lemma 2.4) it reduces a hub to a single-flat cluster on the hub region, and closes it when $p(c+3)\le m/2$. It fails in general for a precise reason: the neighbours' **extension span** (Prop 3.3). Slicing along a codimension-$t$ subspace costs a factor $2^t$ in pieces, so it works only when all extensions live in $O(\log M)$ common directions. The tame-star route does not need the reduction.
3. **Prop 2.1 at $s>1$ (Goal 2).**
   - **Proved (Prop 4.1):** in 25 Prop 2.1 the factor $s_i$ may be replaced by the **collision number** $\nu_i$: the largest number of the $s_i$ Fourier cosets that agree on $R^{(i)}\cap R_Z$.
   - For "spread" hubs (distinct phases that differ on the radical of the frame difference) $\nu\le2$, so the entry is the glued entry up to a factor $2$.
   - **Proved in a model (Prop 4.4):** for "concentrated isotropic" hubs the factor $s$ is attained exactly. There the true cosine really is $s$ times the glued one. The cluster then hides a glued sub-cluster whose core is smaller by $\log_2s$, and the factor $s$ is exactly that core shrink (Remark 4.5).
   - **Thm 4.2 (tame-class Gershgorin with collision entries) and Thm 4.6 (Proved):** the closure anatomy of 25 Thm 6.1 with star classes. Hub rows disappear from the seed. The only seeds left are star–star rows, and Cor 4.3 bounds these by $\sqrt{pp'}\,2^{(z-m)+g-\mathrm{rk}_Z/2}$: a merge-or-separate window of width $O(\log M)$ (Cor 4.7). So **(C2) reduces to (C1$^+$), creeping drift on a graph of star frames, plus (W) shifted up by $O(\log M)$**.
   - **Cor 4.8 (Proved):** hub families whose Kraft mass runs across classes with private regions satisfy $\mathrm{cap}\le2\eta^{-1}MF$.
4. **Adversaries on $\Lambda_3$ (Goal 3).**
   - **Proved (Thm 5.4):** the *Grassmannian distinct-phase family* $\mathcal G(n,\epsilon)$ covers $\ge N/3$ layer points with $M\le22n^{2+2\epsilon}$ pieces of dimension $\sqrt n+2$. Every piece is a (C2) hub with Gauss–Kraft row $\ge n^{2\epsilon}/8$, relative rank $2<2c$ at codimension $c=2$, and no private point. The proof reduces it to codimension-$0$ hubs by tensor reduction (Lemma 5.2), then applies tame-class Gershgorin with collision numbers $\nu\le2$ (Lemma 5.3). Capture is $\le2^{-\Omega(\sqrt n)}$. **Without the collision refinement Gershgorin fails by a factor $n^{2\epsilon}$.**
   - **Proved:** two further closure tools. Class-private mass (Lemma 2.3) closes distinct-phase line thickenings, with a factor $2$. Tensor thickening (Lemma 2.5) is free for any product family: the capture is a convex combination of base captures of lower layers.
   - No genuine hub adversary was found. §5.2 lists what one must avoid, and **Conj 5.5** states the remaining target (C1$^+$).
   - **Proved:** stalled drift lattices with positive Gauss signs are well conditioned in every dimension ($\lambda_{\min}\ge\tfrac12+\tfrac123^{-D}$), although their Gershgorin rows are $4$ already at $D=2$. So the residual is purely a sign question.
5. **Best exponent.** Unconditionally nothing new. On the new classes $a=1+o(1)$.

## 1. Setting

**Definition 1.1.** Fix a family of $M$ pieces and put $g_M=2\log_2(4M)$.
- A neighbour $l$ of $j$ is **compatible** if $\rho_{jl}<g_M$.
- Piece $j$ is **crowded** (21 Cor 3.2) if $\kappa^{\rm c}_j=\sum_{l\ \rm compatible}2^{-c_{jl}}>\tfrac14$.
- A **hub** (route 25's (C2)) is a crowded piece $j$ whose compatible neighbours have pairwise distinct phases on their overlaps with $A_j$. Rank-$0$ neighbours (equal phase up to a character) are excluded, as in 25; they are glued (25 Lemma 4.2).
- Write $e_{jl}=\mathrm{codim}_{A_l}W_{jl}$. The hub is **$e$-balanced** if $e_{jl}\le e$ for all its compatible neighbours.
- The **star** of $j$ is $K_j=\{j\}\cup\{l\ \text{compatible}\}$. The **extension span** of the star is $\mathrm{Ext}_j=\sum_l\vec A_l+\vec A_j$ modulo $\vec A_j$, of dimension $\epsilon_j$.

Why only compatible neighbours matter: by 21 Cor 3.2, neighbours with $\rho\ge g_M$ contribute $\le M\cdot2^{-g_M/2}=\tfrac14$ in total. So a Gauss–Kraft row $>\tfrac12$ forces compatible Kraft mass $>\tfrac14$, i.e. at least $2^{c}/4$ compatible neighbours at codimension $\le c$ for some $c$.

## 2. Tools

**Lemma 2.1 (rank transport). Proved.** Let $Q$ be a global frame and let $\tau,\tau'$ be pieces with $W=A\cap A'\ne\emptyset$, $e'=\mathrm{codim}_{A'}W$ and $\rho=\mathrm{rk}(\bar\omega\omega'\vert_W)$. Then
$$\mathrm{rk}_Q(\tau')\ \le\ \mathrm{rk}_Q(\tau)+\rho+2e' .$$
Along a path $\tau_0,\tau_1,\dots,\tau_t$ of overlapping pieces, $\mathrm{rk}_Q(\tau_t)\le\mathrm{rk}_Q(\tau_0)+\sum_{s=1}^t(\rho_{s-1,s}+2e_{s-1,s})$.

*Proof.*
- Forms are additive under products of phases: $D_hD_{h'}$ of a product is the product of the $D_hD_{h'}$. So on $\vec W$, $\beta_{\bar Q\omega'}=\beta_{\bar Q\omega}+\beta_{\bar\omega\omega'}$.
- Rank is subadditive, and restricting a symmetric form to a subspace does not raise its rank. So $\mathrm{rk}(\beta_{\bar Q\omega'}\vert_{\vec W})\le\mathrm{rk}_Q(\tau)+\rho$.
- $\vec W$ has codimension $e'$ in $\vec A'$. Deleting $e'$ rows and columns of a symmetric matrix lowers its rank by at most $2e'$, and this holds over $\F_2$ with arbitrary diagonal (15 (L1), used in 25 Cor 2.4). So $\mathrm{rk}_Q(\tau')\le\mathrm{rk}(\beta_{\bar Q\omega'}\vert_{\vec W})+2e'$.
- The path version follows by induction. $\square$

**Lemma 2.2 (excision / slicing). Proved.** Let $E_1,\dots,E_q$ be any partition of $\F_2^n$. For any subspace $V$ and any target $u$,
$$\mathrm{cap}(V;u)\ \le\ \sum_i\mathrm{cap}(\mathbf 1_{E_i}V;u).$$
If the $E_i$ are flats and $V$ is spanned by stabilizer pieces, then $\mathbf 1_{E_i}V$ is spanned by the stabilizer pieces $\tau_l\vert_{E_i}$ on the flats $A_l\cap E_i$. For the partition into cosets of a subspace $U$ of codimension $t$, each piece meets at most $2^{\dim\vec A_l-\dim(\vec A_l\cap U)}\le2^t$ cells, and its cell pieces have dimension $\dim(\vec A_l\cap U)\ge m_l-t$.

*Proof.* $v=\sum_i\mathbf 1_{E_i}v$, so $V\subseteq\bigoplus_i\mathbf 1_{E_i}V$, an orthogonal sum. Capture is monotone under inclusion, and $\mathrm{cap}(\bigoplus_iV_i;u)=\sum_i\lVert P_{V_i}u\rVert^2$ for mutually orthogonal $V_i$. The restriction of a Clifford phase on $A$ to a subflat is a Clifford phase there (06, intrinsic coordinates). $A_l\cap(x+U)$ is empty or a coset of $\vec A_l\cap U$. $\square$

*Remark.* This generalises 04 Lemma 5.1 (refinement): the cells need **not** be compatible with the supports. Excision never costs conditioning. Its only cost is that the cell families can have more pieces (up to $2^t M$) and smaller dimensions.

**Lemma 2.3 (class-private mass). Proved.** Partition the pieces into classes $\mathcal C_1,\dots,\mathcal C_q$ with spans $V_f$. Suppose there are pairwise disjoint sets $P_1,\dots,P_q$ such that:
- $P_f$ is disjoint from the supports of all pieces in $\mathcal C_g$, $g\ne f$;
- $\lVert\mathbf 1_{P_f}v\rVert^2\ge\eta\lVert v\rVert^2$ for **every** $v\in V_f$.

Then $\mathrm{cap}(V;u)\le\eta^{-1}\sum_f\mathrm{cap}(V_f;u)$.

*Proof.* Write $v=\sum_fv_f$ with $v_f\in V_f$. On $P_f$ only $v_f$ is nonzero, so $\lVert v\rVert^2\ge\sum_f\lVert\mathbf 1_{P_f}v_f\rVert^2\ge\eta\sum_f\lVert v_f\rVert^2$. Also $\lvert\langle v,u\rangle\rvert\le\sum_f\lVert v_f\rVert\,\mathrm{cap}(V_f;u)^{1/2}\le(\sum_f\lVert v_f\rVert^2)^{1/2}(\sum_f\mathrm{cap}(V_f;u))^{1/2}$. Square and divide. $\square$

This is 03 Lemma 2.1 lifted from pieces to classes. The span condition holds, for example, when every piece of $\mathcal C_f$ has the form $a\otimes\beta_f$ with one fixed $\beta_f$ on thickening coordinates carrying mass $\ge\eta$ on $P_f$. Then $\mathbf 1_{P_f}(a\otimes\beta_f)=a\otimes\mathbf 1_{P_f}\beta_f$, and $\lVert a\otimes\mathbf 1_{P_f}\beta_f\rVert^2\ge\eta\lVert a\otimes\beta_f\rVert^2$ holds for all linear combinations at once.

**Lemma 2.4 (Warning hull lemma). Proved.** Let $H$ be an $h$-flat, and let $V$ be spanned by $p$ stabilizer pieces on subflats $A_l\subseteq H$ of codimension $c_l$ in $H$ (phases arbitrary, no group or R5 hypothesis). Then for every $x\in H$,
$$c_V(x)\ \le\ 2^{\Delta-h},\qquad \Delta=\sum_{l=1}^p(c_l+3),\qquad\text{so}\qquad \binom nk\,\mathrm{cap}(V)\ \le\ \min\big(D(h),\ 2^{\Delta-h}D(h)^2\big).$$
*Proof.*
- Extend each $\omega_l$ to a Clifford phase $\tilde\omega_l$ on $H$ (every stabilizer phase on a flat extends; 21 §0). Then $\tau_l=\mathrm{const}\cdot\mathbf 1_{A_l}\tilde\omega_l$.
- $\mathbf 1_{A_l}$ is a function of $c_l$ affine-linear forms on $H$. By 06 §1, $\tilde\omega_l(y)=\lambda_li^{e_l(y)}$, where the low bit of $e_l$ has degree $1$ and the high bit degree $2$.
- So $V$ lies in the space of functions of the map $\Theta$ collecting all these bits. As in 04 Lemma 3.1 step 1, $c_V(x)\le1/\lvert\Theta^{-1}(\Theta(x))\rvert$.
- The fibre of $x$ is the common zero set of polynomials (shifted by constants) with degree sum $\le\sum_lc_l+3p=\Delta$. It is nonempty, so Warning's second theorem gives $\lvert\Theta^{-1}(\Theta(x))\rvert\ge2^{h-\Delta}$.
- Finish with 04 Lemma 4.1 on $H$. $\square$

The case $c_l=0$ is 06's Remark 2 ($2^{3N-d}$). The lemma is useful when $\Delta\le h/2$ and $h\ge d_k$: then $\binom nk\mathrm{cap}<1$.

**Lemma 2.5 (tensor thickening is free). Proved.** Split $[n]=Y\sqcup T$ with $\lvert T\rvert=t$. Suppose every piece is $a_l\otimes\beta_l$, with $a_l$ a stabilizer state on $\F_2^Y$ and $\beta_l$ **any** vector on $\F_2^T$. Let $V_{\mathcal A}=\mathrm{span}\{a_l\}$. Then
$$\mathrm{cap}(V;D^n_k)\ \le\ \sum_{j=0}^{\min(k,t)}w_j\,\mathrm{cap}(V_{\mathcal A};D^{Y}_{k-j}),\qquad w_j=\binom tj\binom{n-t}{k-j}\Big/\binom nk,\quad\sum_jw_j=1 .$$
*Proof.* $V\subseteq V_{\mathcal A}\otimes\mathbb C^{\F_2^T}$, whose projection is $P_{\mathcal A}\otimes I$. Write $\psi=\sum_u\psi_u\otimes\delta_u$ with $\psi_u=N^{-1/2}\mathbf 1_{\Lambda_{k-\lvert u\rvert}(Y)}=(\binom{n-t}{k-\lvert u\rvert}/N)^{1/2}D^Y_{k-\lvert u\rvert}$. Then $\lVert(P_{\mathcal A}\otimes I)\psi\rVert^2=\sum_u\lVert P_{\mathcal A}\psi_u\rVert^2$. Group the $u$ by weight $j$. $\square$

*Consequence.* Suppose some bound $\mathrm{cap}_{M}(D^{n'}_{k'})\le CM^aF(D^{n'}_{k'})$ holds for all $k'\le k$. Then a tensor-thickened family obeys $\mathrm{cap}\le CM^a\sum_j\binom tj\rho_{k-j}/N\le CM^a(1+t)^k\max_{j}\rho_{k-j}\,/N$. With $t=O(\log n)$ the loss is polylog. So **any hub structure carried by the thickening factor alone is invisible.** This generalises 25 Lemma 4.2 ("the thickening costs nothing") from same-phase lines to arbitrary states on the thickening qubits. A genuine hub must entangle its distinguishing phases with the base coordinates.

## 3. Goal 1: hubs versus single-flat clusters

**Proposition 3.1 (Kerdock-type hubs are low-dimensional). Proved.** Let $j$ be crowded in a family of $M$ pieces. Suppose every compatible neighbour of $j$ has nearly full relative rank on its overlap, $\rho_{jl}\ge\dim W_{jl}-\delta$. Then
$$m_j\ <\ g_M+\delta+\log_2(4M)\ =\ 3\log_2(4M)+\delta .$$
So $j$ lies in the dimension-coverage regime: $\lvert\Lambda\cap A_j\rvert\le D(m_j)=O_k(\log^k M)$ (04 Lemma 2.1).
*Proof.* Crowdedness gives $\sum_{\rm compatible}2^{-c_{jl}}>\tfrac14$ over at most $M$ terms. So some compatible $l$ has $c_{jl}\le\log_2(4M)$. For it, $\dim W_{jl}\le\rho_{jl}+\delta<g_M+\delta$, and $m_j=\dim W_{jl}+c_{jl}$. $\square$

*Reading.* The Kerdock boundary "$p\approx2^{\sigma/2}$ partners on a common $\sigma$-flat" is reachable with $p\le M$ only when $\sigma\le2\log_2M$. At codimension $0$ (a Kerdock cluster on one flat) pairwise full rank means the pair radical is $0$. So the cluster is post-R5 (06 §2), and 04 Thm 4.2 gives $\binom nk\mathrm{cap}=O_k(\log^kp)$ for an isolated cluster anyway. **High-dimensional hubs are therefore low-rank hubs**: $\rho<g_M\ll m$.

**Proposition 3.2 (a high-dimensional hub is a tame star). Proved.** Let $\tau_0$ be any piece and $Q_0$ a global frame extending $\omega_0$. For every piece $l$ meeting $A_0$,
$$\mathrm{rk}_{Q_0}(\tau_l)\ \le\ \rho_{0l}+2e_{0l},\qquad\text{so}\qquad r_l:=\dim R_{Q_0}(\tau_l)\ \ge\ m_l-\rho_{0l}-2e_{0l}.$$
If the hub is $e$-balanced, every member of the star $K_0$ has $r_l\ge m_l-g_M-2e$. For every sub-target $u'$,
$$\mathrm{cap}(\mathrm{span}\,K_0;u')\ \le\ \sum_{l\in K_0}D(r_l)\,2^{-r_l}.$$
In particular, if all members have dimension $m_l\ge k\log_2n+\log_2M+k\log_2m_l+g_M+2e+C_k$, the whole star captures $\le\lvert K_0\rvert F/M\le F$.
*Proof.* Lemma 2.1 with $\tau=\tau_0$, for which $\mathrm{rk}_{Q_0}(\tau_0)=0$. Then 10 Thm 1.4 in the frame $Q_0$, with one block $R_{Q_0}(\tau_l)$ per piece (10 Lemma 1.2). For the last line, $D(r)2^{-r}\le F/M$ once $r\ge k\log_2n+\log_2M+k\log_2r+C_k$. $\square$

*What this says about (C2).* The Gauss–Kraft row of a hub can be as large as $M2^{-c-\rho/2}$, and the star's Gram can be arbitrarily ill-conditioned. Thm 1.4 needs neither. A hub is therefore **not** an obstruction to the capture of its own star. It matters only through how its star interacts with the rest of the family (§4).

*Unbalanced neighbours.* If $e_{0l}$ is large (a neighbour much bigger than the overlap), then Lemma 2.1 read the other way makes $\tau_0$ tame in $Q_l$ of order $\ge m_0-\rho_{0l}-2c_{0l}$. A hub Kraft-covered by much larger pieces is a nested ladder: 10's (R1) / the window (W). It is not a distinct-phase phenomenon, and I do not treat it here.

**Proposition 3.3 (reduction to a single-flat cluster on the hub region). (a), (b) Proved; (c) Sketch.**
- **(a) Excision.** $\mathrm{cap}(V)\le\mathrm{cap}(\mathbf 1_{A_0}V)+\mathrm{cap}(\mathbf 1_{A_0^c}V)$ (Lemma 2.2). The first family is a single-flat family on $A_0$: the restrictions $\tau_l\vert_{W_{0l}}$ of **all** pieces meeting $A_0$, on subflats of codimension $c_{0l}$.
- **(b) When the region cluster is harmless.** By Lemma 2.4 with $H=A_0$, $\binom nk\mathrm{cap}(\mathbf 1_{A_0}V)\le\min(D(m),2^{\Delta_0-m}D(m)^2)$ with $\Delta_0=\sum_{l:\,A_l\cap A_0\ne\emptyset}(c_{0l}+3)$. For a hub with about $2^c$ compatible neighbours at codimension $c$ this is $<1$ once $\Delta_0\le m/2$ and $m\ge d_k$, i.e. roughly $2^c(c+3)\le m/2$. So on the hub region, hubs with $p\lesssim m/\log m$ partners reduce to a single-flat cluster with **exponentially small** capture. That is better than 04 Thm 4.2's polylog, because the region is high-dimensional. Beyond $p\approx m/\log m$ this needs 04 Conj 3.2 (common-support Nikolskii for arbitrary phases), which is open. Note that 04 Thm 4.2 cannot be used directly: the region family is neither a group nor post-R5 in general (distinct low-rank phases share radicals).
- **(c) Why the reduction does not close the hub (Sketch).** The remainder $\mathbf 1_{A_0^c}V$ consists of the punctured neighbours $\tau_l\mathbf 1_{A_l\setminus A_0}$, each a sum of $2^{e_{0l}}-1$ coset pieces of $\vec W_{0l}$. They still overlap one another outside $A_0$, with their own supports. Iterating excision over all hubs refines into the atoms of the Boolean algebra of the supports; for flats in general position their number explodes (04 §5, "where it stops"). Slicing by one common codimension-$t$ subspace $U$ (Lemma 2.2) is the only controlled way to do it. It costs a factor $2^t$ in pieces and $t$ in dimension, and it turns codimension-$c$ hubs into codimension-$0$ hubs **only if** all extensions lie in $t=O(\log M)$ common directions, i.e. $\vec A_l\subseteq U\oplus T$ for a fixed $t$-dimensional $T$. A generic hub has extension span $\epsilon_0$ up to $p\,e$, so the reduction fails exactly when the neighbours extend beyond the hub region **in their own directions**.
- **(d)** For the star itself the reduction is unnecessary: Prop 3.2 already gives exponentially small capture. The reduction matters for the *interaction* between stars, and there §5 uses it: for thickened families the slicing of (c) works, with $t=O(\log n)$.

## 4. Goal 2: Prop 2.1 at $s>1$, and capture bounds for hub families

**Proposition 4.1 (collision refinement of 25 Prop 2.1). Proved.** In the setting of 25 Prop 2.1, let
$$S_i\ \subseteq\ \bigcup_{t=1}^{s_i}\big(\eta^{(i)}_t+R^{(i)\perp}\big),$$
and define the **collision number** $\nu_i$ as the largest number of indices $t$ whose functionals $\eta^{(i)}_t$ agree on $R^{(i)}\cap R_Z$. Then
$$\epsilon_{12}^2\ \le\ \nu_1\nu_2\,2^{\,\mathrm{rk}_Z-\kappa_1-\kappa_2},\qquad \kappa_i=\mathrm{codim}_{R^{(i)}}(R^{(i)}\cap R_Z),\qquad \nu_i\le s_i .$$
*Proof.* By 25 Prop 2.1 ("more generally"), $\epsilon_{12}^2\le2^{z+r_Z-2n}N_1N_2$ with $N_i=\max_\xi\lvert S_i\cap(\xi+R_Z^\perp)\rvert$.
- The coset $\eta+R^{(i)\perp}$ meets $\xi+R_Z^\perp$ iff $\eta+\xi\in R^{(i)\perp}+R_Z^\perp=(R^{(i)}\cap R_Z)^\perp$, i.e. iff $\eta$ and $\xi$ agree on $R^{(i)}\cap R_Z$.
- When they meet, the intersection is a coset of $R^{(i)\perp}\cap R_Z^\perp=(R^{(i)}+R_Z)^\perp$, of size $2^{n-\dim(R^{(i)}+R_Z)}$.
- So $N_i\le\nu_i2^{n-\dim(R^{(i)}+R_Z)}$. The rest is 25's step 5. $\square$

*Reading.* Prop 2.1 charges $s$ whenever a class carries $s$ distinct Fourier cosets, e.g. a hub cluster of $s$ distinct phases in one frame. The true charge is only the number of cosets that **look the same on the common radical** $R^{(i)}\cap R_Z$ of the frame difference.
- A hub cluster is **spread** (for the pair) if its distinct phases have distinct linear parts on $R^{(i)}\cap R_Z$. Then $\nu$ is $1$ or $2$.
- It is **concentrated** if they all agree there. Then $\nu=s$.

Random hubs are spread as soon as $\dim(R^{(i)}\cap R_Z)\ge2\log_2s+\omega(1)$; see Lemma 5.3 below for the union bound.

**Theorem 4.2 (tame-class Gershgorin with collision entries). Proved.** Partition the high pieces into classes $C_1,\dots,C_q$. Class $C_i$ has a global frame $Q_i$, Fourier support $S_i$ of $\bar Q_i\,\mathrm{span}(C_i)$ covered by $s_i$ cosets of $R^{(i)\perp}$, and collision numbers as in Prop 4.1. Stars (Prop 3.2), glued clusters (25 §4, $s=1$) and single pieces are examples. Let $b_{ij}$ be the Prop 4.1 bound for $\epsilon_{ij}$ (or $0$ for disjoint unions), and $\theta=\lVert(b_{ij})_{i\ne j}\rVert$. If $\theta<1$, then for every sub-target $u'$,
$$\mathrm{cap}(\mathrm{span};u')\ \le\ \frac1{1-\theta}\sum_i\lVert\hat P_{S_i}\bar Q_iu'\rVert^2\ \le\ \frac1{1-\theta}\sum_is_i\,D(\dim R^{(i)})\,2^{-\dim R^{(i)}} .$$
*Proof.* 21 Lemma 1.1, with $\kappa_i\le\lVert\hat P_{S_i}\bar Q_iu'\rVert^2\le s_i\Sigma(R^{(i)})/N$ (10 Thm 1.4 and Lemma 1.3), and cosines from Prop 4.1. $\square$

The costs still carry the factor $s_i$. That is harmless for high-dimensional cores, since $s_i\le M$ costs only $\log_2M$ dimensions.

**Corollary 4.3 (Kraft form; stars). Proved.** If every piece $l\in C_i$ is used as its own block $R_l=R_{Q_i}(\tau_l)$, then
$$b_{ij}^2\ \le\ 2^{\mathrm{rk}_Z}\prod_{a\in\{i,j\}}\Big(\sum_{l\in C_a}2^{-\mathrm{codim}_{R_l}(R_l\cap R_Z)}\Big).$$
For two stars $K,K'$ of sizes $p,p'$ whose blocks all have dimension $\ge r_{\min}$,
$$b(K,K')\ \le\ \sqrt{pp'}\;2^{\,z-r_{\min}-\mathrm{rk}_Z/2},$$
which for $e$-balanced stars of pieces of dimension $\ge m$ is $\le\sqrt{pp'}\,2^{(z-m)+g-\mathrm{rk}_Z/2}$ with $g=g_M+2e$.
*Proof.* Use the general $N$-count, $N_a\le\sum_{l\in C_a}2^{n-\dim(R_l+R_Z)}$, and $\dim(R_l+R_Z)=r_Z+\mathrm{codim}_{R_l}(R_l\cap R_Z)$. The powers of $2^{r_Z}$ combine to $2^{z+r_Z-2r_Z}=2^{\mathrm{rk}_Z}$. For stars, $\mathrm{codim}_{R_l}(R_l\cap R_Z)\ge r_{\min}-r_Z$ and $r_Z=z-\mathrm{rk}_Z$. The last form uses Prop 3.2. $\square$

**Proposition 4.4 (the factor $s$ is sharp: a concentrated model). Proved** (real alternating relative form).
- *Setting.* Let $Z=\F_2^{2r}$ with $q(x)=\sum_{i\le r}x_{2i-1}x_{2i}$ and symplectic form $B$. Let $\Lambda_0\subseteq\F_2^{2r}$ be a subspace with $s=2^{\dim\Lambda_0}$. Take the classes
$$C=\{2^{-r}\chi_\lambda\mathbf 1_Z:\lambda\in\Lambda_0\},\qquad C'=\{2^{-r}(-1)^q\chi_\lambda\mathbf 1_Z:\lambda\in\Lambda_0\},$$
with frames $1$ and $(-1)^q$. Each is an orthonormal family whose members differ by characters. In the notation of Prop 4.1, $R_Z=0$ and $R^{(i)}=\vec Z$, so $\nu_i=s_i=s$, and Prop 2.1 / 4.1 give $\epsilon\le s\,2^{-r}$.
- *Claim.* The true cosine is $\epsilon(C,C')=2^{-r}\big\lVert((-1)^{B(\lambda,\lambda')})_{\lambda,\lambda'\in\Lambda_0}\big\rVert$. It equals $s\,2^{-r}$ if $\Lambda_0$ is isotropic, and $\sqrt s\,2^{-r}$ if $B\vert_{\Lambda_0}$ is nondegenerate.

*Proof.*
- Both families are orthonormal, so the cosine between the spans is the operator norm of the cross matrix $X_{\lambda\lambda'}=\langle2^{-r}\chi_\lambda,2^{-r}(-1)^q\chi_{\lambda'}\rangle$.
- Per pair of coordinates, $\sum_{a,b}(-1)^{ab+\xi_1a+\xi_2b}=2(-1)^{\xi_1\xi_2}$. So $X_{\lambda\lambda'}=2^{-r}(-1)^{q(\lambda+\lambda')}=2^{-r}(-1)^{q(\lambda)}(-1)^{q(\lambda')}(-1)^{B(\lambda,\lambda')}$.
- Diagonal sign matrices do not change the norm.
- If $B=0$ on $\Lambda_0$, the matrix is all-ones, with norm $s$.
- If $B$ is nondegenerate on $\Lambda_0$, then $((-1)^{B(\lambda,\lambda')})$ is a symmetric Hadamard matrix: its rows are the distinct characters $\lambda'\mapsto(-1)^{B(\lambda,\lambda')}$ of $\Lambda_0$. So its norm is $\sqrt s$. $\square$

**Remark 4.5 (what the sharp case means; Proved).** In the isotropic case,
$$s^{-1/2}\sum_{\lambda\in\Lambda_0}2^{-r}\chi_\lambda\mathbf 1_Z\ =\ 2^{-(2r-t)/2}\mathbf 1_{\Lambda_0^\perp}\qquad(t=\log_2s),$$
a glued state on a flat of dimension $2r-t$, and similarly on the other side. So the class secretly contains a **glued sub-cluster with core smaller by $\log_2s$**. The regrouped entry is Prop 2.1 with $s=1$ and the smaller core, and it gives the same number $s2^{-r}$. Hence the factor $s$ in 25 Prop 2.1 is exactly the price of the hidden core shrink, never more. The hub pieces of §5, $(-1)^{\ell_S\ell^\ast}\mathbf 1_V$, span the same space as $\mathbf 1_{V\cap\ker\ell^\ast}$ together with the character family $\{\chi_{\ell_S}\mathbf 1_{V\setminus\ker\ell^\ast}\}$ (from $(-1)^{ab}=\tfrac12(1+(-1)^a+(-1)^b-(-1)^{a+b})$). So this model is the relevant one for hub clusters. **Consequence for the window (W):** concentrated hubs push cores down by $\log_2s\le\log_2M$. This is the "coring creates window" caution of 25 §7, now quantified.

**Theorem 4.6 (closure anatomy with star classes). Proved** (substitution into 25 Thm 6.1).
- *Setting.* Take the setting of 25 Thm 6.1. Choose the tame classes as follows. Greedily pick an uncovered crowded $e$-balanced heavy piece as a centre $j$, form its star $K_j$ minus the pieces already used, and repeat. Finally take the remaining heavy pieces as singletons. Entries are those of Thm 4.2 / Cor 4.3.
- *Conclusion.* If $\mathrm{cap}\ge1-\delta^2$ and $M\le(1-\delta^2)/(CF)$, the seed-closure covers $\ge(1-\delta^2)N/C$ layer points.
- *What seeds remain.* The seed consists **only** of:
  - (i) stars or singletons with Thm 4.2 row sum $>\tfrac14$;
  - (ii) stars whose blocks fall below $r_\ast+2\log_2M+4$, which happens only if the members have dimension $<r_\ast+2\log_2M+4+g_M+2e$ (the window (W), moved up by $g_M+2e=O(\log M)$);
  - (iii) unbalanced hubs (nested ladders, (R1)/(W)).
- Crowding **inside** a star never seeds.

*Proof.* 25 Thm 6.1 allows any assignment into tame classes with any frames and any admissible Prop 2.1 entries. Stars are tame classes (Prop 3.2), and Prop 4.1 entries are admissible. The block threshold is checked with $r_l\ge m_l-g_M-2e$. $\square$

**Corollary 4.7 (star–star rows: merge or separate). Proved.** By Cor 4.3 a star–star entry exceeds $1/(8q)$, where $q$ bounds the number of neighbouring stars, only if
$$\mathrm{rk}_Z\ <\ 2(z-m)+2g+\log_2(pp')+2\log_2(8q) .$$
Here $z\ge m-O(\log M)$ is forced as well: otherwise $2^{z-m}$ kills the entry.
- So a seeding pair of stars has nearly equal hulls and frames that differ by rank $O(\log M)$ on the hull intersection.
- *Merge (Proved inequality).* For $l'\in K'$, put $e'_{l'}=\mathrm{codim}_{A_{l'}}(A_{l'}\cap Z)$. Then $\mathrm{rk}_{Q_K}(\tau_{l'})\le\mathrm{rk}_{Q_{K'}}(\tau_{l'})+\mathrm{rk}_Z+2e'_{l'}\le g+\mathrm{rk}_Z+2e'_{l'}$. The reason: $\bar Q_K\omega_{l'}=(\bar Q_{K'}\omega_{l'})(\bar Q_KQ_{K'})$, forms add, and the frame difference has rank $\le\mathrm{rk}_Z$ on $\vec A_{l'}\cap\vec Z$ and gains $\le2e'_{l'}$ on extension. So the members of $K'$ near $Z$ can be **merged** into $K$'s class, with order $\ge m-O(\log M)$.
- *Drift (Sketch).* Members far from $Z$ ($e'$ large) cannot be merged this way. Merging repeatedly accumulates rank along paths of stars (Lemma 2.1, $O(\log M)$ per step). Merged classes stay tame for up to $(m-r_\ast)/O(\log M)$ merges along any path.

**So after Thm 4.6 and Cor 4.7, (C2) is reduced to (C1$^+$):** chains or higher-dimensional lattices of stars whose frames drift by rank $O(\log M)$ per step over graph distances $\gtrsim m/\log M$, with Gauss rows that do not decay. For $m\ge n^{1/3}$ that is a distance $\ge n^{1/3}/\log n$. This is route 25's creeping drift, now over a *graph of stars* instead of a path of windows. The only extra ingredients are the collision numbers $\nu$ and the $O(\log M)$ shift of the window.

**Corollary 4.8 (hub families with cross-class Kraft mass). Proved.** Suppose the pieces can be partitioned into classes satisfying Lemma 2.3 with constant $\eta$, and each class is internally uncrowded ($\max_j\gamma_j\le\tfrac12$ in 21 Cor 3.2, computed inside the class). Then
$$\mathrm{cap}\ \le\ 2\eta^{-1}\sum_jF_j\ \le\ 2\eta^{-1}MF .$$
This holds however large the Gauss–Kraft rows *across* classes are.
*Proof.* Lemma 2.3, then 21 Cor 3.2 inside each class. $\square$

*Example.* Distinct-phase line thickenings, i.e. 25 §5 with the thickening pieces in direction $f$ carrying an extra twist $\phi_f(y)$. Classes by direction $f$, $P_f=\{z=f\}$, $\eta=\tfrac12$. Each class is an unthickened (twisted) chain.
- With $\phi_f=(-1)^{\ell_f\ell^\ast}$ and random $\ell_f$, every piece has $\lvert L\rvert-1$ neighbours at codimension $1$ with relative rank $2$. Its Gauss–Kraft row is $\ge(\lvert L\rvert-1)/4\approx n^\epsilon/4$, so every piece is a hub.
- A single class is 25's chain twisted by the global phase $\phi_f$. The twist cancels in every relative phase inside the class, so 25 Thm 5.2's proof (Thm 4.1 with singleton clusters, row $\le0.35$) applies verbatim.
- Hence $\mathrm{cap}\le2\sum_f\mathrm{cap}(V_f)\le2^{-\Omega(\sqrt n)}$. The class-private bound needs Lemma 2.3 only with the span condition, which holds because each class is $\{a\otimes2^{-1/2}(\delta_0+\delta_f)\}$.

## 5. Goal 3: hub adversaries on $\Lambda_3$

### 5.1 The Grassmannian distinct-phase family

This family is built to defeat Lemma 2.3: there is no private mass at all. The thickening coordinates carry all $2$-planes, and each plane carries its own base-coordinate twist.

**Construction $\mathcal G(n,\epsilon)$.**
- *Coordinates and windows.* Take $t,T,Y,n',m,P$, the orderings $\pi_p$, the windows $W_{p,i}$, the base drift $\beta_{p,i}$ with (A1)/(A2), the markers $\mu_{p,i}$ and $\omega_{p,i}=(-1)^{\beta_{p,i}+\mu_{p,i}}$ exactly as in 25 §5, except $t=\lceil\epsilon\log_2n\rceil+2$.
- *Planes.* $\mathcal S$ is the set of all $2$-dimensional subspaces of $\F_2^T$, so $\lvert\mathcal S\rvert=(2^t-1)(2^t-2)/6$.
- *Twists.* $\ell^\ast(y)=\sum_{s\in Y}y_s$. For each $S\in\mathcal S$, $\ell_S$ is a linear form on $\F_2^Y$ (chosen below), and $\phi_S(y)=(-1)^{\ell_S(y)\ell^\ast(y)}$.
- *Pieces.* For each $p$, $i$ and $S\in\mathcal S$,
$$\tau_{p,i,S}\ =\ 2^{-(m+2)/2}\,\omega_{p,i}(y)\,\phi_S(y)\,\mathbf 1[\mathrm{supp}\,y\subseteq W_{p,i}]\,\mathbf 1[z\in S].$$
  The support is $V_{W_{p,i}}\oplus S$, of dimension $m+2$. The phase is a Clifford phase depending on $y$ only.

**Proposition 5.1 (properties). Proved** (given 25 Prop 5.1). For $n\ge n_0(\epsilon)$ there are orderings and forms $\ell_S$ such that:
- **(a) Size.** $M\le\lvert\mathcal S\rvert\cdot2n^2\le22\,n^{2+2\epsilon}$.
- **(b) Coverage.** The pieces cover $\ge\tfrac12\binom{n'}3\ge N/3$ points of $\Lambda_3$: every $S$ contains $z=0$, and coverage is 25 Prop 5.1(d).
- **(c) Every piece is a (C2) hub.** Take $S\ne S'$ in the same window cluster. Their overlap is $V_W\oplus(S\cap S')$, of codimension $1$ (if $S\cap S'$ is a line) or $2$ (if $S\cap S'=0$) in each. The relative phase $(-1)^{(\ell_S+\ell_{S'})\ell^\ast}$ depends on $y$ only, so its rank on the overlap is its rank on $V_W$. That rank is exactly $2$ when $(\ell_S+\ell_{S'})\vert_{V_W}\notin\{0,\ell^\ast\vert_{V_W}\}$. Hence the Gauss–Kraft row of every piece is $\ge\tfrac18(\lvert\mathcal S\rvert-1)\ge n^{2\epsilon}/8$, all neighbours are compatible ($2<g_M$), and at codimension $c=2$ the rank is $2<2c$. This is (C2) in route 25's literal sense.
- **(d) No private mass.** Every support point $(y,z)$ with $z\ne0$ lies in $2^{t-1}-1\ge2$ planes, and $z=0$ lies in all of them. So no piece has a private point, and Lemma 2.3 / 03 Cor 2.3 do not apply to any piece.
- **(e)** 25 Prop 5.1(c),(e) hold unchanged (markers, and $\lvert W\cap W'\rvert\le m/4$ across orderings).

*Proof of the choice of $\ell_S$.* Choose the $\ell_S$ independently and uniformly. For a fixed window and $S\ne S'$, $(\ell_S+\ell_{S'})\vert_{V_W}$ is uniform on the dual of $V_W$, so the bad event of (c) has probability $2^{1-m}$. There are $\le2n^2\lvert\mathcal S\rvert^2$ such events. The events of Lemma 5.3 below are handled the same way. $\square$

**Lemma 5.2 (reduction to codimension-$0$ hubs). Proved.** Every piece is a product $a_{p,i,S}\otimes\tfrac12\mathbf 1_S$ with $a_{p,i,S}=2^{-m/2}\omega_{p,i}\phi_S\mathbf 1_{V_{W_{p,i}}}$ on $\F_2^Y$. By Lemma 2.5,
$$\mathrm{cap}(\mathcal G;D^n_3)\ \le\ \max_{k'\le3}\mathrm{cap}(\mathcal A;D^{Y}_{k'}),\qquad\mathcal A=\{a_{p,i,S}\}.$$
In $\mathcal A$ the pieces with the same $(p,i)$ lie on the **same** flat $V_W$ with pairwise relative rank $2$. So $\mathcal A$ is a drifting chain of **codimension-$0$ distinct-phase hubs** (single-flat clusters of size $\lvert\mathcal S\rvert\approx n^{2\epsilon}/6$). The thickening has been removed, but the hubs have not. This is the reduction of Goal 1, made rigorous for this family.

**Lemma 5.3 (collision numbers). Proved.** Give the cluster $C_{p,i}=\{a_{p,i,S}:S\in\mathcal S\}$ the frame $Q=\omega_{p,i}$ and core $R=V_{W_{p,i}}$.
- (i) $\bar Qa_{p,i,S}=2^{-m/2}\phi_S\mathbf 1_{V_W}$ has Fourier support in $\{0,\ell^\ast,\ell_S,\ell_S+\ell^\ast\}+V_W^\perp$. This follows from $(-1)^{ab}=\tfrac12(1+(-1)^a+(-1)^b-(-1)^{a+b})$. So $s\le2+2\lvert\mathcal S\rvert$.
- (ii) Take two clusters of the same ordering at distance $d\le m/4$. Then $R_Z\subseteq V_{W\cap W'}\subseteq R$ has dimension $\ge(m-d)-2d-12\ge m/4-12$: the base drift has rank $\le2$ per step (A2), and the markers add $\le12$.
- (iii) With probability $1-o(1)$ over the $\ell_S$, the collision number on $R_Z$ is $\nu\le2$ for all such pairs. The only possible coincidences are $\{0,\ell^\ast\}$ and $\{\ell_S,\ell_S+\ell^\ast\}$, both when $\ell^\ast\vert_{R_Z}=0$.

*Proof of (iii).* Every other coincidence says that $\ell_S+\xi$ vanishes on $R_Z$, or that $\ell_S+\ell_{S'}+\xi$ does, with $\xi$ independent of the uniform form(s) involved. So it has probability $2^{-\dim R_Z}\le2^{12-m/4}$. The number of events is $\le2n^2m\cdot(2+2\lvert\mathcal S\rvert)^2=O(n^{3+4\epsilon})$. $\square$

**Theorem 5.4 (the Grassmannian hub family captures exponentially little). Proved** (given 25 Prop 5.1).
$$\mathrm{cap}(\mathrm{span}\,\mathcal G(n,\epsilon);D^n_3)\ \le\ 150\,n^{2+2\epsilon}\,(m+1)^3\,2^{-m}\ =\ 2^{-\sqrt n(1-o(1))}\ \ll\ F(D^n_3).$$
*Proof.* By Lemma 5.2 it suffices to bound $\mathrm{cap}(\mathcal A;D^Y_{k'})$ for each $k'\le3$. Apply Thm 4.2 to $\mathcal A$ with the clusters $C_{p,i}$ ($\le2n^2$ of them), frames $\omega_{p,i}$ and core $V_W$.
- *Entries.* By Prop 4.1 with $R^{(i)}=V_W$, $\kappa_i=m-r_Z$. The exponent is $\mathrm{rk}_Z-2(m-r_Z)=z+r_Z-2m=-2d-\mathrm{rk}$, where $d=\lvert W\setminus W'\rvert$ and $\mathrm{rk}$ is the rank of $\bar\omega\omega'$ on $V_{W\cap W'}$. So
$$b\ \le\ \sqrt{\nu\nu'}\;2^{-d-\mathrm{rk}/2},$$
which is 25 Lemma 4.2's glued entry times $\sqrt{\nu\nu'}$.
- *Same ordering, $d\le m/4$.* Here $\nu,\nu'\le2$ (Lemma 5.3), so $b\le2\cdot2^{-d-\mathrm{rk}(d)/2}$, with 25's marker ranks $\mathrm{rk}(d)\ge6,4,8,8,10$ for $d\le5$ and $\mathrm{rk}\ge0$ beyond.
- *Same ordering, $m/4<d<m$.* Use $\nu\le s$: $b\le s2^{-d}$.
- *Different orderings.* $d\ge3m/4$ by 25 Prop 5.1(e), so $b\le s2^{-3m/4}$.
- *Row sum.*
$$\theta\ \le\ 4\Big[2^{-4}+2^{-4}+2^{-7}+2^{-8}+2^{-10}+\sum_{d\ge6}2^{-d}\Big]+4s\,2^{-m/4}+2n^2s\,2^{-3m/4}\ \le\ 0.676+o(1)\ <\ 0.7 .$$
- *Costs.* Each cluster costs $\le s\,\Sigma(V_W)/\binom{n'}{k'}\le s(m+1)^32^{-m}$ (10 Lemma 1.3, any layer $k'\le3$). With $s\le2+2\lvert\mathcal S\rvert\le22n^{2\epsilon}$ and $\le2n^2$ clusters, $\mathrm{cap}\le\tfrac1{0.3}\cdot2n^2\cdot22n^{2\epsilon}(m+1)^32^{-m}$. $\square$

*Remarks.*
1. **The collision refinement is essential here.** With 25 Prop 2.1's factor $s_1s_2=s^2\approx n^{4\epsilon}$, the $d=1$ entry alone would be $n^{2\epsilon}2^{-4}\gg1$, and Gershgorin would fail. Prop 4.1 replaces $s$ by $\nu\le2$ because the hub phases are *spread* on the radicals $R_Z$. This answers route 25's request "test Prop 2.1 with $s>1$ on hubs": it works for spread hubs with an $O(1)$ loss, and for concentrated hubs it loses exactly the hidden core shrink (Prop 4.4, Remark 4.5).
2. **Coupled twists (Sketch).** Replace $\phi_S(y)$ by $\phi_S(y,z)=(-1)^{\ell_S(y)\ell^\ast(y)+\sum_rz_r\lambda_{S,r}(y)}$, with linear forms $\lambda_{S,r}$ coupling the thickening to the base coordinates. Then the pieces are no longer products and Lemma 2.5 does not apply. Slicing along $U=\F_2^Y\oplus0$ (Lemma 2.2) still gives, in each of the $2^t$ cells, a twisted-window family of the same type: the Fourier cosets become $\{0,\ell^\ast,\ell_S,\ell_S+\ell^\ast\}+\lambda_{S,u}$, which are still random and spread. The same proof gives $\mathrm{cap}\le2^t\cdot150n^{2+2\epsilon}(m+1)^32^{-m}$. I did not write out the union bound for the $\lambda$'s.
3. **Where the family could fail.** Only through the drift: if the base drift stalls at rank $\le2$ with no markers, the glued chain itself is 25's (C1). Hubs add nothing beyond the factor $\nu\le2$. But that factor matters: stalled drift has glued row exactly $1$ (25 Cor 4.3(iii)), and the factor $2$ doubles it. So **hubs make (C1) twice as hard for Gershgorin, but no worse**.

### 5.2 What a genuine hub adversary must avoid (Sketch, with each item Proved above)

A family in which (C2) hubs carry a constant fraction of the capture must, **simultaneously**:
1. have hubs of dimension $\gg\log M$ (else Prop 3.1 and dimension-coverage give polylog per piece);
2. not have isolated stars (Prop 3.2 closes each star with exponentially small capture, conditioning-free);
3. not carry its Kraft mass across classes with private regions (Lemma 2.3, Cor 4.8);
4. not have all its extensions in $O(\log M)$ common directions, since otherwise slicing or tensor reduction (Lemmas 2.2, 2.5) reduces it to codimension-$0$ hubs and Thm 4.2 applies;
5. not be spread on the frame-difference radicals (else $\nu\le2$), and not be concentrated either, since concentrated hubs regroup into glued clusters of core $m-\log_2s$ (Remark 4.5), which is 25's glued analysis again;
6. have star frames that drift by rank $O(\log M)$ per star step while staying at hull distance $z\ge m-O(\log M)$ (Cor 4.7), over graph distances $\gtrsim m/\log M$, so that no bounded merge closes it.

Items 1–5 are exactly the closure tools of this route. Item 6 is route 25's (C1) on a graph of stars. So the (C2) residual is contained in:

**(C1$^+$) Multi-dimensional creeping drift.** A graph of tame star classes, where adjacent classes have nearly equal hulls ($z\ge m-O(\log M)$) and frames at rank distance $\le2$ at short range, and where the Thm 4.2 rows (with the $\nu$ factors) do not decay below $1$.

**Conjecture 5.5 (C1$^+$ does not amplify).** Every family whose seed under Thm 4.6 consists of (C1$^+$) configurations satisfies $\mathrm{cap}\le C_kM\,\mathrm{polylog}(M)\,F$.

*Evidence.*
- (i) For stalled drift the stars are nearly glued along the graph (Lemma 2.1 with $\rho\le2$). A ball of radius $R$ in the star graph is one tame class of order $\ge m-(2+2e)R$.
- (ii) One-dimensional stalled chains reduce to 25's KMS-type Gram $2^{-d-1}$ with signs.
- (iii) **Two-dimensional stalled lattice (Proved for positive signs).** Split $Y=Y_1\sqcup Y_2$ and take product windows $W_{i,j}=W^1_i\sqcup W^2_j$ (sliding windows in each part), with stalled drift of rank $2$. By 25 Lemma 4.2 the Gram entries have modulus $2^{-\lvert d_1\rvert-\lvert d_2\rvert-1}$ off the diagonal.
  - The Gershgorin row is $\tfrac12[(\sum_{d\in\Z}2^{-\lvert d\rvert})^2-1]=\tfrac12(9-1)=4$. In 1D the same computation gives exactly $1$ (25 Cor 4.3(iii)).
  - If all Gauss signs are $+1$, then $G=\tfrac12I+\tfrac12K\otimes K$ up to a perturbation of norm $O(m2^{-m})$ (pairs at distance $\ge m$ have entry $0$ instead of $2^{-\lvert d_1\rvert-\lvert d_2\rvert-1}$), where $K=(2^{-\lvert i-i'\rvert})$ is KMS with spectrum in $[\tfrac13,3]$. So $\lambda_{\min}(G)\ge\tfrac12+\tfrac1{18}=\tfrac59$. In 1D, $G=\tfrac12I+\tfrac12K$ gives $\lambda_{\min}\ge\tfrac23$.
  - So row sums are the wrong measure for (C1$^+$). Positive stalled lattices of any dimension $D$ are well conditioned ($\lambda_{\min}\ge\tfrac12+\tfrac12 3^{-D}$), while Gershgorin fails for every $D\ge2$. **The open question is exactly whether Gauss signs (and $\Z_4$ phases) can destroy the positivity of $\tfrac12I+\tfrac12(\text{signed }K^{\otimes D})$.** Signed Toeplitz / Kronecker structure is the natural tool, as in 25's next step 1.

## Hand-back

**Does it close the problem?** No. There is no bound for all approximants, so nothing transfers to $T$. But residual (C2) is dissolved: it is not an independent obstruction, and what survives of it is (C1) on a graph.

**Main results.**
1. **Proved, Lemma 2.1 (rank transport):** $\mathrm{rk}_Q(\tau')\le\mathrm{rk}_Q(\tau)+\rho+2e'$ along overlaps.
   - **Prop 3.2:** every compatible, balanced neighbour of a hub is tame of order $\ge m-g_M-2e$ in the hub's frame. So a star captures $\le\sum_lD(r_l)2^{-r_l}$ by 10 Thm 1.4, whatever its Gauss–Kraft row and conditioning.
   - **Prop 3.1:** Kerdock-type hubs (near-full relative rank) are crowded only in dimension $<3\log_2(4M)+\delta$, i.e. in the polylog coverage regime.
2. **Goal 1 (reduction to single-flat clusters).**
   - **Proved:** excision (Lemma 2.2) is free for any partition. With the Warning hull lemma (Lemma 2.4, arbitrary phases on subflats: $c_V\le2^{\sum(c_l+3)-h}$) the hub region's single-flat cluster captures $<1$ layer point when $p(c+3)\lesssim m/2$.
   - **Sketch (Prop 3.3(c)):** it fails beyond that, for the reason the brief suspected. The punctured neighbours extend beyond the hub region in their own directions, and only a common $O(\log M)$-dimensional extension span allows controlled slicing.
   - The reduction is not needed for single stars (Prop 3.2).
3. **Goal 2 (Prop 2.1 at $s>1$).**
   - **Proved, Prop 4.1:** $s_i$ can be replaced by the collision number $\nu_i\le s_i$ on $R^{(i)}\cap R_Z$.
   - **Proved, Prop 4.4 / Remark 4.5:** the factor $s$ is sharp for concentrated isotropic hubs, and it then equals a hidden core shrink of $\log_2s$.
   - **Proved, Thm 4.2, Cor 4.3, Thm 4.6, Cor 4.7:** tame-class Gershgorin with star classes. Hub rows leave the seed. Star–star entries are $\le\sqrt{pp'}2^{(z-m)+g-\mathrm{rk}_Z/2}$, which gives a merge-or-separate dichotomy with window $O(\log M)$.
   - **Proved, Cor 4.8:** hub families with class-private structure have $\mathrm{cap}\le2\eta^{-1}MF$.
4. **Goal 3 (adversaries on $\Lambda_3$).**
   - **Proved, Thm 5.4:** the Grassmannian family $\mathcal G(n,\epsilon)$ has $M\le22n^{2+2\epsilon}$, covers $\ge N/3$, and every piece is a (C2) hub (row $\ge n^{2\epsilon}/8$, rank $2<2c$, no private points). Its capture is $\le150n^{2+2\epsilon}(m+1)^32^{-m}=2^{-\Omega(\sqrt n)}$.
   - **Sketch:** the same holds for the coupled-twist variant, at an extra factor $2^t$.
   - **Proved, Lemma 2.5:** tensor thickening is free in general.
   - No genuine hub adversary found.
5. **Proved, §5.2(iii):** stalled drift lattices with positive signs have $\lambda_{\min}\ge\tfrac12+\tfrac12 3^{-D}$ in dimension $D$, while their Gershgorin rows are $\ge4$ for $D\ge2$. So (C1)/(C1$^+$) is a question about signs, not moduli.

**Best exponent.** Unconditionally, nothing new. On the new classes (star-closure seeds empty; class-private hub families; product-thickened hub families with spread twists and non-stalled drift), $a=1+o(1)$.

**Residual after this route.**
- **(C1$^+$):** tame star classes on a graph, adjacent stars with hull distance $O(\log M)$ and frame rank distance $\le2$ at short range, with signed Gram rows that do not decay (Conj 5.5).
- **(W):** shifted up by $g_M+2e=O(\log M)$ because stars are tame only of order $m-O(\log M)$.
- **(iii) Unbalanced hubs:** nested ladders, which are (R1)/(W).

**Next step.**
1. The sign question: is $\tfrac12I+\tfrac12(\text{Gauss-signed }K^{\otimes D})$ uniformly positive for stabilizer-realisable sign patterns (and $\Z_4$ phases)? That is the one-dimensional transfer-matrix question of route 25, next step 1, now in $D$ dimensions. The cheap computation route 25 requested ($\lambda_{\min}$ of stalled rank-2 / rank-1 $\Z_4$ chain Grams, $m\le14$) should include a $D=2$ product-window lattice.
2. A radical-shell argument for (W), which now also has to absorb the $O(\log M)$ shift.

**Needs from other routes.**
- A referee for: Lemma 2.1 (straightforward), Lemma 2.4 (a Warning variant), Prop 4.1 (a one-line change to 25 Prop 2.1), Prop 4.4, Thm 5.4's arithmetic, and Lemma 5.3's union bound.
- Thm 5.4 depends on 25 Prop 5.1(c),(e), which are not yet refereed.
