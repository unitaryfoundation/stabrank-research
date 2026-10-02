# Route 33: the residual (C1*) of route 28 — structure lemma, splitting, mixed zigzag end cells

**Status (2026-09-27): DONE; see Hand-back.** 28's structure lemma is **Refuted** (dependent-triple star, hull excess $\tfrac32m$), but the counterexample is harmless (Gram $\lambda_{\min}\approx3/(p+7)$, capture linear). Replacement: **lossless splitting** (private mass and flat excision are additive). **Proved:** mixed zigzag chains close with any phases (anchored-shell end-cell step, $O(\log^{k+1}M)$ per zigzag under group/post-R5 shells, $O(N_w^{k+1})$ unconditionally); dependent-trace stars and short loops reduce to single-hull clusters on the hub, polylog under 04 Conj 3.2 and unconditionally for polylog load.

Labels: **Proved**, **Sketch**, **Conjecture**, **Refuted**. Notation as in `28-creeping.md`: $N=\binom nk$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$, pieces $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$, target $u=D^n_k$. Write $F^\sharp_j:=D(m_j)^2 2^{-m_j}/N$ for the rigidity bound on $\lvert\langle\tau_j,u\rangle\rvert^2$ (21 Lemma 1.2 / 04 Lemma 2.1). For a set $S$ and a subspace $V$, $\mathbf 1_SV=\{\mathbf 1_Sv:v\in V\}$.

## 1. The structure lemma as stated is false (but its counterexamples are harmless)

28's Next step 1: *a near-duplicate neighbourhood (pieces pairwise at codimension $\le c=O(\log M)$) that is neither interval nor Harris-coordinate forces a common hull of excess $O(\log M)$.*

**Example 1.1 (dependent-triple star).** Work in $\F_2^Y\times\F_2^T$ with $Y=\F_2^m$ (coordinates $x_1,\dots,x_m$) and fresh coordinates $t_{b,\epsilon}$, $1\le b\le q$, $\epsilon\in\{1,2,3\}$, $2q\le m$. Put
- $A=\F_2^m\times\{0\}$ (the hub, dimension $m$);
- linear forms $\ell_{b,1}=x_{2b-1}$, $\ell_{b,2}=x_{2b}$, $\ell_{b,3}=x_{2b-1}+x_{2b}$, and traces $H_{b,\epsilon}=\{x\in A:\ell_{b,\epsilon}(x)=0\}$;
- neighbours $A_{b,\epsilon}=H_{b,\epsilon}+\mathrm{span}(e_{t_{b,\epsilon}})$ (dimension $m$).

So $p=3q$ neighbours, all pieces of dimension $m$.

**Proposition 1.2. Refuted: the structure lemma. Proved: the facts below.**
1. *Near-duplicates.* $\mathrm{codim}(A\cap A_{b\epsilon})=1$ on both sides, and $A_{b\epsilon}\cap A_{b'\epsilon'}=H_{b\epsilon}\cap H_{b'\epsilon'}$ has codimension exactly $2$ in both (the fresh directions are independent and outside $A$; two distinct forms $\ell$ are independent). So the neighbourhood is pairwise at codimension $\le2$.
2. *Not interval ($q\ge3$).* Take neighbours $j,j',j''$ from three different triples. Then $A_j\cap A_{j''}=H_j\cap H_{j''}$ constrains only coordinates of the triples of $j$ and $j''$, so it contains points with $\ell_{j'}=1$ and is not inside $A_{j'}$ (whose intersection with $A$ is $H_{j'}$). Any ordering of the pieces contains one neighbour from each of three distinct triples; sorted, the middle one violates $A_i\cap A_k\subseteq A_j$. So no ordering is interval. (Inside one triple the arrangement *is* interval: $H_{b1}\cap H_{b2}\subseteq H_{b3}$. Dependence alone is not the obstruction; many independent blocks are.)
3. *Not Harris-coordinate.* Within one triple, $H_{b1}\cup H_{b2}\cup H_{b3}=A$: the hub has private fraction $0$, and no affine basis of $A$ makes the three traces coordinate (a coordinate trace arrangement has Harris private fraction $\ge\prod(1-2^{-\lvert D\rvert})>0$). This is exactly 28's residual (b).
4. *Hull.* $\mathrm{hull}=\F_2^m\times\F_2^{T}$ has excess $3q$ over every piece. With $q=m/2$ the excess is $\tfrac32m$, unbounded by any $O(\log M)$ once $m\gg\log M$ (e.g. $m\ge T=n^{\Omega(1)}$, $M=n^{2+\epsilon}$).

So the neighbourhood is neither interval nor Harris-coordinate, and it has no common hull of excess $O(\log M)$. **The structure lemma is Refuted.**

*A coordinate variant* (windows $U\setminus\{s\}\cup\{t_s\}$, $s\in U$) is Harris-coordinate but with Kraft sum $p/2$, beyond Thm 2.5's affordable range $(1-\epsilon)\tfrac{\ln2}2m$ once $p\ge0.35m$; it also has hull excess $p$. So even "Harris" must be read with the Kraft cap, and then the lemma fails for coordinate stars too.

**Proposition 1.3 (Gram and capture of Example 1.1). Proved.**
- *Equal phases.* $\langle\tau_A,\tau_j\rangle=2^{-m}\lvert H_j\rvert=\tfrac12$ and $\langle\tau_j,\tau_{j'}\rangle=2^{-m}\lvert H_j\cap H_{j'}\rvert=\tfrac14$. So
$$G=\begin{pmatrix}1&\tfrac12\mathbf 1^{\mathsf T}\\\tfrac12\mathbf 1&\tfrac34I_p+\tfrac14J_p\end{pmatrix}.$$
  On $(0,v)$ with $v\perp\mathbf 1$ the eigenvalue is $\tfrac34$ (multiplicity $p-1$). On $\mathrm{span}\{(1,0),(0,\mathbf 1/\sqrt p)\}$ the block is $\begin{pmatrix}1&\sqrt p/2\\\sqrt p/2&(3+p)/4\end{pmatrix}$, with trace $t=(7+p)/4$ and determinant $\tfrac34$. Hence
$$\lambda_{\min}(G)=\tfrac12\big(t-\sqrt{t^2-3}\big)=\frac{3}{p+7}\,(1+O(p^{-2})).$$
  Polynomial ill-conditioning only.
- *Any phases.* Each neighbour has private region $\{x_{t_j}=1\}\cap A_j$, of fraction $\tfrac12$ (no other piece uses direction $t_j$). Lemma 2.3 below (peeling) with $\pi=\tfrac12$, $\lambda_Q=1$ (the hub alone) and $\Lambda_P\le\lVert G_P\rVert\le1+(p-1)/4$ gives $\lambda_{\min}(G)\ge c/(p+4)$ for an absolute $c>0$, whatever the phases.
- *Capture.* By 28 Prop 4.1, $\mathrm{cap}\le(p+1)F^\sharp/\lambda_{\min}=O(p^2)D(m)^22^{-m}/N$, negligible once $m\ge2k\log_2m+2\log_2p+\omega(1)$. With equal phases the exact picture is even simpler: after the splitting of §2 the hub cell carries $\mathrm{span}\{\mathbf 1_A,\mathbf 1_{H_j}\}=\mathrm{span}\{1,(-1)^{\ell_{b\epsilon}}\}$, $1+3q$ orthogonal characters, so its capture is $\le(1+3q)\max_\chi\lvert\langle\chi2^{-m/2},u\rangle\rvert^2\le(1+p)F^\sharp$: **linear**, no amplification at all.

**Reading.** The obstruction 28 wanted to exclude is not "large hull excess" but **exponential ill-conditioning** (28 Prop 4.1: only $\lambda_{\min}<D(m)^22^{-m}/\rho_k$ matters). Stars, dependent triples and Kraft-heavy coordinate stars have large hulls but only polynomial ill-conditioning, because the neighbours keep private mass through their *outside* directions. The right replacement for the structure lemma is therefore a statement about what remains after private mass is split off. That is §2.

## 2. Lossless splitting: private mass comes off additively

**Lemma 2.1 (set splitting). Proved.** Let $V=\mathrm{span}\{\tau_j\}$ and let $S_1,\dots,S_r$ be disjoint sets covering $\bigcup_jA_j$. Then
$$\mathrm{cap}(V;u)\ \le\ \sum_\alpha\mathrm{cap}(\mathbf 1_{S_\alpha}V;u),\qquad \mathbf 1_{S_\alpha}V=\mathrm{span}\{\mathbf 1_{S_\alpha}\tau_j\}.$$
*Proof.* $V\subseteq\bigoplus_\alpha\mathbf 1_{S_\alpha}V$ (termwise), the summands are mutually orthogonal (disjoint supports), capture is monotone under inclusion and additive on orthogonal sums. $\square$

This is 04 Lemma 5.1 with arbitrary sets. When $S_\alpha$ is a flat, $\mathbf 1_{S_\alpha}\tau_j$ is a (rescaled) stabilizer state on the flat $S_\alpha\cap A_j$ (06, intrinsic coordinates). **No conditioning enters anywhere.**

**Lemma 2.2 (private splitting). Proved.** Let $P$ be any set of pieces, $R_j=A_j\setminus\bigcup_{i\ne j}A_i$ for $j\in P$, $\pi_j=\lvert R_j\rvert/\lvert A_j\rvert$, and $R=\bigsqcup_{j\in P}R_j$. Then
$$\mathrm{cap}(V;u)\ \le\ \sum_{j\in P}\frac{\lvert R_j\cap\Lambda_k\rvert^2}{N\lvert R_j\rvert}\;+\;\mathrm{cap}(V^{\rm cov};u)\ \le\ \sum_{j\in P}\frac{F^\sharp_j}{\pi_j}+\mathrm{cap}(V^{\rm cov};u),$$
where $V^{\rm cov}=\mathbf 1_{R^c}V$ is spanned by the **covered parts** $\mathbf 1_{A_j\setminus R_j}\tau_j$ ($j\in P$) and the untouched $\tau_j$ ($j\notin P$).
*Proof.* Lemma 2.1 with the cells $R_j$ ($j\in P$) and $R^c$. On $R_j$ only $\tau_j$ lives, so $\mathbf 1_{R_j}V$ is the line through $\mathbf 1_{R_j}\omega_j$, and its capture is $\lvert\langle\mathbf 1_{R_j}\omega_j,u\rangle\rvert^2/\lvert R_j\rvert\le\lvert R_j\cap\Lambda_k\rvert^2/(N\lvert R_j\rvert)$. Finally $\lvert R_j\cap\Lambda_k\rvert\le D(m_j)$ (04 Lemma 2.1) and $\lvert R_j\rvert=\pi_j2^{m_j}$. $\square$

*What changes against 28 Lemma 2.1.* There every class needed private mass, and a single class without it (a hub of a dependent triple) blocked the argument. Here private mass is peeled off **additively** and whatever has none simply stays in $V^{\rm cov}$. The price of a piece with private fraction $\pi$ is $F^\sharp/\pi$, as before; the remainder is a family supported on the **double-cover set** $C_2=\bigcup_{i\ne j}(A_i\cap A_j)$.

**Lemma 2.3 (peeling, Gram form; for calibration). Proved.** Split the pieces into $P$ and $Q$, where each $j\in P$ has private fraction $\ge\pi$ against *all* other pieces. Let $\lambda_Q=\lambda_{\min}(G_Q)$, $\Lambda_P=\lVert G_P\rVert$ and $\kappa=\sqrt{\pi\lambda_Q}/(\sqrt\pi+\sqrt{\Lambda_P})$. Then
$$\lambda_{\min}(G)\ \ge\ \frac{\pi\kappa^2}{\pi+\kappa^2}\ \ge\ \frac{\pi\lambda_Q}{8\Lambda_P}\quad(\text{when }\Lambda_P\ge1\ge\pi).$$
*Proof.* For $v=w_P+w_Q$ with coefficient norms $a,b$ ($a^2+b^2=1$): $\lVert v\rVert^2\ge\lVert\mathbf 1_Rv\rVert^2\ge\pi a^2$, and $\lVert v\rVert\ge\sqrt{\lambda_Q}b-\sqrt{\Lambda_P}a$. The convex combination with weight $\theta=\sqrt{\Lambda_P}/(\sqrt\pi+\sqrt{\Lambda_P})$ on the first gives $\lVert v\rVert\ge\kappa b$. Then $\max(\pi a^2,\kappa^2(1-a^2))\ge\pi\kappa^2/(\pi+\kappa^2)$. For the second form, $\kappa^2\le\pi$ and $(\sqrt\pi+\sqrt\Lambda)^2\le4\Lambda$. $\square$

*Use.* Iterating Lemma 2.3 along a peeling sequence $Q_0\supset Q_1\supset\dots\supset Q_L$ (each layer has private fraction $\ge\pi_0$ against the current family) gives $\lambda_{\min}\ge(\pi_0/8M)^L\lambda_{\min}(G_{Q_L})$. With 28 Prop 4.1: **exponential ill-conditioning of high pieces needs either a nonempty self-covered core $Q_L$ or peeling depth $L\ge(m-2k\log_2m)/\log_2(8M/\pi_0)$.** Lemma 2.2 is strictly better (no multiplicative loss per layer); Lemma 2.3 is only used to certify Gram statements such as Prop 1.3.

**Lemma 2.4 (flat excision). Proved.** Let $E$ be a flat. Then $\mathrm{cap}(V)\le\mathrm{cap}(\mathbf 1_EV)+\mathrm{cap}(\mathbf 1_{E^c}V)$, where $\mathbf 1_EV$ is spanned by stabilizer states on the traces $E\cap A_j$ (a **single-hull cluster** with hull $E$ and excess $0$), and $\mathbf 1_{E^c}V$ is spanned by the restrictions of each $\tau_j$ to $A_j\setminus E$, which is a disjoint union of $c_j=\mathrm{codim}_{A_j}(A_j\cap E)$ flats of dimensions $m_j-1,\dots,m_j-c_j$ (or $A_j$ itself if $A_j\cap E=\emptyset$).
*Proof.* Lemma 2.1 with cells $E,E^c$. Writing $A_j\cap E=\{x\in A_j:\ell_1=a_1,\dots,\ell_{c_j}=a_{c_j}\}$, the complement is $\bigsqcup_r\{\ell_1=a_1,\dots,\ell_{r-1}=a_{r-1},\ell_r\ne a_r\}$. $\square$

*Cost.* Excision is lossless, but it multiplies a piece into $c_j$ pieces, of dimensions down to $m_j-c_j$. For near-duplicates of $E$ ($c_j\le c=O(\log M)$) this is a factor $\le c$ in the piece count and a factor $\le2^{c}=M^{O(1)}$ in the rigidity bound $D(m_j-r)^22^{-(m_j-r)}/N$ of a part. Both are harmless for high pieces: everything there is measured in units $2^{-m}\mathrm{poly}(m)$ with $m\ge T=n^{\Omega(1)}\gg\log M$, so any $M^{O(1)}$ factor on a *single-state* cell charge is absorbed. **The only thing excision cannot absorb is a cell carrying many states at once** (a cluster), because then the cell charge is governed by point capture of the cluster (04 Lemma 4.1), which is the CCP. For pieces meeting $E$ in high codimension, excision produces low-dimensional parts, and those are left to §5.

**Principle 2.5 (what (C1\*) really is).** By Lemmas 2.1–2.4, capture is additive over any flat partition, single-state cells are free for high pieces, and private mass is free. So a high family can amplify only through **cells carrying many states**, i.e. through single-hull clusters on the cells of some partition. The structure question is therefore not "is there a small common hull" but "**can the double-cover set be partitioned into $O(M\,\mathrm{polylog})$ flat cells, each carrying a cluster of controlled point capture?**" §3–§4 do this for interval chains and mixed zigzag chains (completely), and §5 for stars, dependent traces and loops (reducing them to single-hull clusters on the hub).

## 3. Interval chains: the window-level decomposition

Let $A_1,\dots,A_L$ be an interval chain ($A_i\cap A_k\subseteq A_j$ for $i<j<k$). Put $I^\ell_i=A_i\cap\dots\cap A_{i+\ell-1}$ (so $I^1_i=A_i$, $I^2_i=A_i\cap A_{i+1}$), and
$$P^\ell_i=I^\ell_i\setminus\big(I^{\ell+1}_{i-1}\cup I^{\ell+1}_i\big)\qquad(\text{with }I^{\ell+1}_{i-1}=I^\ell_{i-1}\cap I^\ell_i).$$

**Lemma 3.1 (window levels). Proved.**
1. For each $\ell$, $(I^\ell_i)_i$ is again an interval chain.
2. The sets $P^\ell_i$ (over all $\ell,i$) are pairwise disjoint and cover $\bigcup_jA_j$; $P^\ell_i$ is exactly the set of points of $I^\ell_i$ lying in no other $I^\ell_{i'}$.
3. On $P^\ell_i$ exactly the $\ell$ pieces $i,\dots,i+\ell-1$ are nonzero.

*Proof.*
1. Let $i<j<k$ and $x\in I^\ell_i\cap I^\ell_k$. For $t\in[j,j+\ell-1]$, either $t$ is in one of the two windows, or $i<t<k+\ell-1$ and $x\in A_i\cap A_{k+\ell-1}\subseteq A_t$. So $x\in I^\ell_j$.
2. By (1), $I^\ell_i\cap I^\ell_{i'}\subseteq I^\ell_{i\pm1}$, so $I^\ell_i\cap\bigcup_{i'\ne i}I^\ell_{i'}=I^{\ell+1}_{i-1}\cup I^{\ell+1}_i$. Hence $\bigcup_iI^\ell_i\setminus\bigcup_iI^{\ell+1}_i=\bigsqcup_iP^\ell_i$, and the levels telescope.
3. For $j<i$: if $j<i-1$, $A_j\cap A_{i+\ell-1}\subseteq A_{i-1}$ (interval), so $A_j\cap I^\ell_i\subseteq A_{i-1}\cap I^\ell_i=I^{\ell+1}_{i-1}$, which is removed. The case $j=i-1$ is the same. Symmetrically on the right. $\square$

**Corollary 3.2 (lossless window decomposition). Proved.** For any interval chain and any phases,
$$\mathrm{cap}(V;u)\ \le\ \sum_{\ell\ge1}\sum_i\mathrm{cap}\big(\mathrm{span}\{\mathbf 1_{P^\ell_i}\tau_j:\ i\le j<i+\ell\};u\big).$$
Each $P^\ell_i$ is a flat minus two subflats of codimensions $a,a'$, a disjoint union of $\le(a+1)(a'+1)$ flats, on each of which the $\ell$ states are full-support stabilizer states. *Proof.* Lemma 2.1 and Lemma 3.1. $\square$

*Scope.* Level $1$ is Thm 2.2's private mass. Level $2$ carries **pairs** (cosine $0$, $1$ or $\le2^{-1/2}$ on each flat), level $3$ triples, and so on. For sliding windows of width $m$ the levels run up to $m$ and Thm 2.2 is the better tool. The decomposition is the right tool where the chain has **few levels locally**, which is exactly the zigzag situation: at a zigzag piece $I^3_{i-1}=H_i^-\cap H_i^+=\emptyset$.

## 4. Mixed zigzag chains: the end-cell step (28 Next step 2)

**Setting.** An interval chain $A_1,\dots,A_L$ with no containments $A_i\subseteq A_{i\pm1}$, arbitrary stabilizer phases. $Z$ is the set of zigzag pieces ($H_z^-,H_z^+$ disjoint hyperplanes of $A_z$, so $A_z=H_z^-\sqcup H_z^+$). A **cell** is $K_{i,i+1}:=A_i\cap A_{i+1}$ for each $i$ with $i\in Z$ or $i+1\in Z$. Let $\mathcal K$ be the union of all cells.

**Lemma 4.1 (anchored windows). Proved.** Use the window levels of §3.
1. A nonempty window intersection $I^\ell_i$ ($\ell\ge3$) contains no zigzag piece in the interior of its window: if $i<z<i+\ell-1$, then $I^\ell_i\subseteq A_{z-1}\cap A_z\cap A_{z+1}=H_z^-\cap H_z^+=\emptyset$.
2. Every $x\in\mathcal K$ lies in a unique $P^\ell_i$ with $\ell\ge2$, and the window $[i,i+\ell-1]$ has a zigzag **endpoint** ("anchored window").
3. For a zigzag $w$, the right-anchored windows $[w,w+\ell-1]$ satisfy $P^\ell_w=I^\ell_w\setminus I^{\ell+1}_w$ ($\ell\ge2$), so they are the **shells** of the decreasing chain $I^2_w\supseteq I^3_w\supseteq\dots$ inside the cell $K_{w,w+1}=I^2_w$; symmetrically for left-anchored windows. Each $P^\ell_w$ is a disjoint union of flats, one of each dimension in $[\dim I^{\ell+1}_w,\dim I^\ell_w-1]$ (or the single flat $I^\ell_w$ when $I^{\ell+1}_w=\emptyset$); across $\ell$ these dimension intervals are disjoint.
4. On $P^\ell_w$ exactly the $\ell$ pieces $w,\dots,w+\ell-1$ are present, with full support.

*Proof.* (1) is the definition of a zigzag. (2): $x\in A_z\cap A_{z\pm1}$ for a zigzag $z$, so by Lemma 3.1(3) the window of $x$ contains $z$ and $z\pm1$; by (1) $z$ is not interior, so it is an endpoint. (3): $I^{\ell+1}_{w-1}\cap I^\ell_w\subseteq A_{w-1}\cap A_w\cap A_{w+1}=\emptyset$, so $P^\ell_w=I^\ell_w\setminus I^{\ell+1}_w$; the flat decomposition is Lemma 2.4's. (4) is Lemma 3.1(3). $\square$

This replaces the cell bookkeeping I first tried (cells $K_{i,i+1}$ from the two sides of a non-zigzag stretch can meet, e.g. when $i,j+1\in Z$ and $i+1,\dots,j\notin Z$); the anchored-window partition handles that case automatically, as a window anchored at both ends.

**Theorem 4.2 (mixed chains). Proved.** Partition $\bigcup A_j$ into $\mathcal K^c$ and the anchored shells $P^\ell_w$ of Lemma 4.1 (over zigzags $w$, both directions, $\ell\ge2$; a window anchored at both ends is counted once). Then
$$N\,\mathrm{cap}(V;u)\ \le\ 16\sum_{i\notin Z}N F^\sharp_i\;+\;\sum_{w\in Z}\ \sum_{\pm}\ \sum_{E}\min\big(D(e_E),\ \gamma_E\,D(e_E)^2\big),$$
where, for each zigzag $w$ and direction, $E$ runs over the flats of its anchored shells, $e_E=\dim E$, and $\gamma_E$ is the point capture of the cluster (the $\ell$ window states) on $E$. For each $(w,\pm)$ the dimensions $e_E$ are pairwise distinct. Interior zigzag cells ($w,w+1\in Z$) are the case of a single shell $\ell=2$ (a pair); 28 Prop 4.3 is the sub-case with all pieces zigzags.

*Proof.*
- *Partition.* By Lemma 3.1(2) the $P^\ell_i$ partition $\bigcup A_j$, and by Lemma 4.1(2) those meeting $\mathcal K$ are anchored and lie inside $\mathcal K$ (an anchored $P^\ell_w\subseteq I^2_w=K_{w,w+1}$). So $\mathcal K$ is the disjoint union of the anchored shells. Lemma 2.1 applies.
- *$\mathcal K^c$.* Zigzag supports lie in $\mathcal K$, so only non-zigzag pieces survive, restricted to $A_i\setminus\mathcal K$. Every cell meeting $A_i$ lies in $H_i^-\cup H_i^+$ (a cell $A_z\cap A_{z+1}$ with $i\notin\{z,z+1\}$ meets $A_i$ inside a trace of $A_i$ by the interval property). So the private region $R_i=A_i\setminus(H_i^-\cup H_i^+)$ survives intact, is met by no other surviving piece, and $\lvert R_i\rvert\ge\tfrac14\lvert A_i\rvert$ (Thm 2.2). 28 Lemma 2.1 with singletons gives $\mathrm{cap}\le\sum_i\kappa_i/\pi_i'$ with $\pi_i'\ge\tfrac14$ and $\kappa_i=\lvert(A_i\setminus\mathcal K)\cap\Lambda_k\rvert^2/(N\lvert A_i\setminus\mathcal K\rvert)\le4F^\sharp_i$.
- *Shells.* On each flat $E$ of an anchored shell, the $\ell$ window states have full support (Lemma 4.1(4)); 04 Lemma 4.1 on $E$ gives $N\mathrm{cap}(\mathbf 1_EV)\le\min(D(e_E),\gamma_ED(e_E)^2)$. Distinctness of dimensions is Lemma 4.1(3). $\square$

**Corollary 4.3 (end-cell charge). Proved.** Fix a zigzag $w$ and a direction, and let $N_w$ be the number of pieces meeting the cell $K_{w,w\pm1}$ (so every shell cluster has $\le N_w$ states). The $(w,\pm)$ term of Thm 4.2 is at most $(T+1)^{k+1}+4$, where
- (a) *unconditionally* (06 Remark 2, $\gamma_E\le2^{3N_w-e_E}$): $T=\max(d_k,6N_w)$;
- (b) *if every shell cluster is a phase group or post-R5* ($\gamma_E\le C_0N_w^22^{-e_E}$, $C_0\le4$; 04 Lemma 3.1, 06 §2): $T=\max(d_k,4\log_2(N_w+1)+2\log_2C_0)$, i.e. the term is $O_k(\log^{k+1}(N_w+1))$.

*Proof.* Each dimension occurs at most once (Lemma 4.1(3)). Flats with $e\le T$ contribute $\le\sum_{e\le T}D(e)\le(T+1)^{k+1}$. For $e>T\ge d_k$, $(e+1)^{2k}\le2^{e/2}$, so the rest is $\le\sum_{e>T}\gamma_E2^{e}\cdot2^{-e/2}$, which is $\le2^{3N_w-T/2}/(1-2^{-1/2})\le4$ in (a) and $\le C_0N_w^22^{-T/2}/(1-2^{-1/2})\le4$ in (b). $\square$

**Conclusion for mixed chains.** Every interval chain of length $L$ (no containments, any mix of zigzag and non-zigzag pieces) whose anchored shell clusters are as in (b) has
$$\mathrm{cap}\ \le\ 16\sum_iF^\sharp_i+\frac{2L\,\big((T+1)^{k+1}+4\big)}{N}\ =\ O_k\big(L\log^{k+1}(M+1)\big)\,\frac F{\rho_k},$$
so capture exponent $a=1+o(1)$. **This closes 28's mixed-chain Sketch, with mixed phases allowed**: 28 needed coherent or pairwise-incoherent phases on the nested end-cell chain (20 Lemma 5.0 / 22 Prop R.1), while the shell decomposition needs no relation between the phases of different pieces — only a point-capture bound for the cluster on each shell flat. With arbitrary phases it holds unconditionally when $N_w=\mathrm{polylog}$ (cost $O(N_w^{k+1})$ per cell), and in general under 04 Conj 3.2 (single-flat Nikolskii).

*Sanity checks.* (1) All pieces zigzag: every anchored window has $\ell=2$ (a window of length $3$ would have an interior zigzag), so each cell is a single pair: 28 Prop 4.3's $7\sum F_K$, recovered. (2) No zigzag: $\mathcal K=\emptyset$ and the bound is Thm 2.2's (constant $16$ instead of $4$ because of the crude $\kappa\le4F^\sharp$). (3) The route-26 difference chain and the round-21 path basis are case (1). (4) A nested end-cell chain with interleaved coherent sub-chains (22's open "mixed chain") is just an anchored shell family: no phase relation is used, only the per-shell cluster bound. On the layer this is the shell argument of 04 Cor 5.2 (which already never needed phase coherence); what is new here is that the end cells of a mixed chain *are* such shell families, with every dimension used once per anchor, so the charge is $O(\log^{k+1}M)$ per zigzag rather than 06's $t\,g_k(N)$ with $t\le n$. 22's mixed-chain question (resistance of a single piece against the chain) is a different, target-piece question and stays open; for layer capture it is not needed.

## 5. Stars, dependent traces and loops: reduction to hub cells

**Lemma 5.1 (single-hull Warning). Proved.** Let $H$ be a flat of dimension $h$ and $s_j=\omega_j\mathbf 1_{B_j}$ ($j\le N$) stabilizer states on subflats $B_j\subseteq H$ of codimension $c_j$ in $H$. For $x\in H$, the point capture of $V=\mathrm{span}\{s_j\}$ satisfies
$$c_V(x)\ \le\ 2^{\Delta_x-h},\qquad \Delta_x=\sum_{j:\,x\in B_j}(c_j+3)+\sum_{j:\,x\notin B_j}c_j\ \le\ \Delta:=\sum_j(c_j+3).$$
*Proof.* Extend each $\omega_j$ to a Clifford phase $\tilde\omega_j$ on $H$ (20 Lemma 2.1(1)). Every $v\in V$ is a function of $y\mapsto\big(\mathbf 1_{B_j}(y),\ \mathbf 1_{B_j}(y)\tilde\omega_j(y)\big)_j$, so $V$ lies in the space of functions constant on its fibres, and $c_V(x)\le1/\lvert Z_x\rvert$ for the fibre $Z_x\ni x$. $Z_x$ is cut out by: for $x\in B_j$, the $c_j$ affine equations of $B_j$ and the equality $\tilde\omega_j(y)=\tilde\omega_j(x)$ (degree sum $\le1+2$: low bit linear, high bit quadratic, as in 04 Lemma 3.1); for $x\notin B_j$, the single equation $\prod_{i\le c_j}(1+\ell_i(y)+a_i)=0$ of degree $c_j$. Warning's second theorem gives $\lvert Z_x\rvert\ge2^{h-\Delta_x}$. $\square$

**Corollary 5.2 (hub-cell charge). Proved.** In the setting of Lemma 5.1, $N\,\mathrm{cap}(V;u)\le(\max(d_k,2\Delta)+1)^k$. So a single-hull cluster is polylog as soon as $\sum_j(c_j+3)=\mathrm{polylog}(M)$. *Proof.* As 04 Thm 4.2 / 06 Remark 2: if $h\le T:=\max(d_k,2\Delta)$ use $D(h)\le(T+1)^k$; otherwise $2^{\Delta-h}D(h)^2\le2^{\Delta-h/2}<1$. $\square$

This is 06's unconditional $O_k(N^k)$ bound extended from common-support clusters to **clusters on subflats of a common hull** (supports need not coincide). The price of a support of codimension $c$ is $c+3$ in the degree budget.

**Proposition 5.3 (conditional: excess $O(\log M)$ is polylog). Proved, conditional on 04 Conj 3.2.** Suppose every set of $N'$ Clifford phases on an $h$-flat has point capture $\le CN'^22^{-h}$ (04 Conj 3.2). Then a single-hull cluster of $N$ states on subflats of codimension $\le c$ has $c_V\le C(N2^c)^22^{-h}$ and $N\,\mathrm{cap}\le g_k(N2^c)=O_k((\log N+c)^k)$.
*Proof.* $\mathbf 1_{B_j}=2^{-c_j}\sum_{S\subseteq[c_j]}\prod_{i\in S}(-1)^{\ell_i+a_i}$, so $s_j$ is a combination of $2^{c_j}$ Clifford phases $\tilde\omega_j\chi_S$ on $H$. Hence $V$ lies in the span of $\le N2^c$ Clifford phases, and point capture is monotone. Then 04 Thm 4.2's computation. $\square$

*Unconditional instance.* If all $\tilde\omega_j$ lie in one phase group $\Gamma$ and all constraint forms $\ell_i$ lie in one space of dimension $\lambda_0$, the same span lies in $\mathrm{span}(\Gamma\cdot\widehat{\F_2^{\lambda_0}})$, a phase group of order $\le\lvert\Gamma\rvert2^{\lambda_0}$, and 04 Lemma 3.1 gives $c_V\le\lvert\Gamma\rvert^24^{\lambda_0}2^{-h}$ (this is 04 Prop 5.3 with 06's wording fix).

**Theorem 5.4 (hub reduction). Proved.** Let $E$ be a flat, and apply Lemma 2.4: $\mathrm{cap}(V)\le\mathrm{cap}(\mathbf 1_EV)+\mathrm{cap}(\mathbf 1_{E^c}V)$. Suppose that outside $E$ every flat part $Q$ produced by Lemma 2.4 has private fraction $\ge\pi_0$ against all other parts. Then
$$N\,\mathrm{cap}(V;u)\ \le\ \sum_Q\frac{N F^\sharp_Q}{\pi_0}\;+\;(\max(d_k,2\Delta_E)+1)^k ,\qquad\Delta_E=\sum_{j:\,A_j\cap E\ne\emptyset}(\mathrm{codim}_E(A_j\cap E)+3).$$
*Proof.* Lemma 2.2 on $\mathbf 1_{E^c}V$ with $P$ = all parts (the covered remainder is then empty), and Cor 5.2 on the hub cell. $\square$

**Application to (C1\*) (b), dependent traces.** In Example 1.1 take $E=A$. Outside $A$ each neighbour is the single flat $\{x_{t_j}=1\}\cap A_j$, entirely private ($\pi_0=1$). So
$$N\,\mathrm{cap}\ \le\ \sum_jN F^\sharp_j+(\max(d_k,8p+6)+1)^k .$$
Polylog for $p=\mathrm{polylog}$; for $p\approx m$ the hub term is the only open part, and it is **exactly a single-hull cluster with hull excess $0$ and support codimension $1$** — closed by Prop 5.3 under 04 Conj 3.2, and linear for equal phases (Prop 1.3). So 28's Conj 4.4 is right in substance for (b): the residual is a single-hull cluster, but "hull" must be the **hub support**, not the hull of all pieces (which has excess $3q$).

The hypothesis of Thm 5.4 also holds when the neighbours' outside directions coincide in groups: parts lying in the same coset $A+u$ then form a second hub $E'=A+u$ carrying a cluster of the same shape, and Thm 5.4 is applied to $E\cup E'$ (two disjoint flats). **Sketch:** for neighbours meeting $A$ in codimension-one traces, the outside parts are cosets $A_j\setminus A$ of $\vec A_j\cap\vec A$, and two of them meet only if they lie in the same coset of $\vec A+\vec A_j+\vec A_{j'}$; iterating the hub choice terminates after $\le p$ hubs. For higher-codimension traces I have not written the termination argument.

**Application to (a), loops.** 28 §4 showed that a loop with return period $>m+O(1)$ keeps private mass $\ge\tfrac14-\sum_{\rm wrap}2^{-c}$, and a loop with period $\le m+e$ lives in a hull $H$ of dimension $\le m+e$. Excise $E=H$ (Lemma 2.4): inside, Cor 5.2 with $\Delta\le N_H(e+3)$; outside, the pieces are absent. So **loops are single-hull clusters of excess $e$, polylog when $N_He=\mathrm{polylog}$, and under 04 Conj 3.2 polylog for $e=O(\log M)$ and any $N_H$** (Prop 5.3). The Johnson ball (28 §2, windows $U\setminus\{s\}$) is the extreme case: $e=1$, $N_H=m$, Warning vacuous ($\Delta\approx4m>h$), equal phases linear ($\lambda_{\min}=\tfrac12$), arbitrary phases = Conj 3.2.

**Application to (c), mixed chains.** §4, unconditional for polylog cell loads, and under group/post-R5 shells in general.

## 6. Corrected Conjecture 4.4 and what is left

**Conjecture 6.1 (Conj 4.4', cell form).** Every family of high pieces admits a flat partition (Lemmas 2.1–2.4) into
- private cells (charge $F^\sharp/\pi$ each),
- anchored shells of interval chains (§4),
- hub cells carrying single-hull clusters on subflats of codimension $O(\log M)$ (§5),

with $O(M\,\mathrm{polylog}\,M)$ cells in total, *and* each hub-cell cluster has point capture $\le\mathrm{poly}(\text{load},2^c)2^{-\dim}$.

The second clause is 04 Conj 3.2 (single-flat Nikolskii, via Prop 5.3). The first clause is the true structure lemma. It is **Proved** for: interval chains with any zigzag pattern (§4), dependent-trace stars with separated outside parts (Thm 5.4), and loops of short return period (§5). It is **open** for configurations whose outside parts overlap each other in a way that forces the hub recursion to branch (higher-codimension traces with shared outside directions), and it fails trivially for general-position flats at intermediate codimension — but those are not near-duplicates and belong to (C2)/(W), not (C1\*).

**Why this is the right formulation (Proved remarks).**
- Hull excess is irrelevant by itself (Example 1.1: excess $\tfrac32m$, capture linear).
- Gram conditioning is irrelevant by itself (28 Prop 4.3 remark, Prop 1.3: polynomial ill-conditioning; route-21 nested chain: exponential, but shells split it).
- What matters is the **load** of the cells in a lossless flat partition and their point capture. On single-state cells everything is free for high pieces.

**Relation to the CCP.** Prop 5.3 shows that (C1\*), after splitting, is **no harder than 04 Conj 3.2 on one flat** — the single-flat CCP, strictly smaller than the multi-flat CCP of round 21. Kerdock-type counterexamples to linearity are allowed there (they give $N^2$), and Thm 4.2 of 04 shows $N^2$ is harmless on the layer. So a proof of 04 Conj 3.2 with *any* polynomial exponent would close every (C1\*) configuration listed here with $\mathrm{cap}\le C_kM\,\mathrm{polylog}(M)F$.

## Hand-back

**Main results.**
1. **Refuted: 28's structure lemma as stated** (Prop 1.2). The dependent-triple star (Example 1.1: hub $A$, $3q$ neighbours $H_{b\epsilon}+e_{t_{b\epsilon}}$ with traces $x_{2b-1},x_{2b},x_{2b-1}+x_{2b}$) is pairwise at codimension $\le2$, non-interval ($q\ge3$), non-Harris (hub private fraction $0$), and has hull excess $3q$, unbounded in $\log M$. A coordinate star refutes the Harris-with-Kraft-cap variant too.
2. **Proved: the counterexample is harmless** (Prop 1.3). Equal phases: $\lambda_{\min}=\tfrac12(t-\sqrt{t^2-3})$, $t=(7+p)/4$, i.e. $\approx3/(p+7)$; capture $\le(1+p)F^\sharp$ (linear: the hub cell is $1+3q$ orthogonal characters). Any phases: $\lambda_{\min}\ge c/(p+4)$ by peeling; capture negligible by 28 Prop 4.1.
3. **Proved: lossless splitting** (Lemmas 2.1, 2.2, 2.4). Capture is additive over any flat (or set) partition; private mass comes off at cost $F^\sharp/\pi$ *with no condition on the remainder* (strictly stronger than 28 Lemma 2.1); flat excision is lossless. Peeling Lemma 2.3 (Gram form): exponential ill-conditioning of high pieces needs a self-covered core or peeling depth $\ge m/\log_2(8M/\pi_0)$.
4. **Proved: window-level decomposition of interval chains** (Lemma 3.1, Cor 3.2): each level-$\ell$ window cell carries exactly $\ell$ states.
5. **Proved: mixed zigzag chains, end-cell step (28 Next step 2)** (Lemma 4.1, Thm 4.2, Cor 4.3). Points of zigzag cells lie in windows anchored at a zigzag; anchored windows are the shells of a nested chain inside the cell, one flat per dimension. Charge per zigzag: $(T+1)^{k+1}+4$ with $T=O(\log M)$ if shell clusters are phase groups or post-R5, $T=O(N_w)$ unconditionally. Hence $\mathrm{cap}\le16\sum F^\sharp+O_k(L\log^{k+1}M)/N$: exponent $a=1+o(1)$, **any phases, no coherence hypothesis** (28 needed coherent or pairwise-incoherent end-cell phases). Recovers 28 Prop 4.3 and Thm 2.2 as the two extremes.
6. **Proved: single-hull Warning** (Lemma 5.1, Cor 5.2): $N$ states on subflats of codimension $c_j$ of an $h$-flat have $c_V\le2^{\sum(c_j+3)-h}$, so layer charge $(\max(d_k,2\Delta)+1)^k$. **Proved conditional on 04 Conj 3.2** (Prop 5.3): excess $c=O(\log M)$ hub clusters cost $O((\log N+c)^k)$.
7. **Proved: hub reduction** (Thm 5.4): dependent-trace stars with separated outside parts reduce exactly to one hub-cell single-hull cluster (excess $0$ in the hub's own support). Loops of short return period reduce to single-hull clusters of excess $e$ (§5). **Sketch:** hub recursion terminates for codimension-one traces.
8. **Conjecture 6.1** (Conj 4.4' in cell form) replaces 28 Conj 4.4.

**Best exponent.** Unconditional: $a=1+o(1)$ on (i) every interval chain with any zigzag pattern and any phases whose zigzag cells are met by $\mathrm{polylog}$ pieces, or whose shell clusters are groups/post-R5; (ii) dependent-trace stars and short loops with $\mathrm{polylog}$ load per hub. Conditional on 04 Conj 3.2: all of (C1\*) as catalogued (loops, dependent traces, mixed chains) with $\mathrm{cap}\le C_kM\,\mathrm{polylog}(M)F$, i.e. $\chi_\delta(D^n_k)=\tilde\Omega(n^k)$ on this class. Nothing transfers to $T$ yet: (C2) and (W) are untouched.

**Next steps.**
1. **04 Conj 3.2 (single-flat Nikolskii, any polynomial exponent)** is now the single missing input for (C1\*). Test first on hub clusters of Example 1.1 type with generic phases ($p\approx m$ subflat states of codimension $1$): is point capture $\le\mathrm{poly}(p)2^{-m}$? The Johnson ball with arbitrary phases is the other test case.
2. The termination/cell-count half of Conj 6.1 for higher-codimension traces with shared outside directions.
3. Referee: Lemma 2.2 (it strengthens 28 Lemma 2.1 materially), Lemma 4.1(2)–(3) (anchoring and distinct dimensions), Lemma 5.1 (degree count for the "$y\notin B_j$" equations).

**Needs from other routes.** Anyone working on 04 Conj 3.2 / the CCP: the (C1\*) residual is exactly its single-flat case with supports allowed to be subflats of codimension $O(\log M)$ (reducible to full-support phases by Prop 5.3 at a $2^c$ cost). Route 27 numerics: $\lambda_{\min}$ of Example 1.1 with random $\Z_4$ phases for $p\le12$ (prediction $\ge c/(p+4)$) and the point capture of its hub cell.

