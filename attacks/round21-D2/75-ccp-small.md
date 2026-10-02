# Route 75: CCP for the smallest direction-diverse families

Pure reasoning; Read/Write/Edit only. Labels: **Proved / Sketch / Conjecture**.

**CCP** (`66-G2-bipartite.md` §18). Let $\hat s$ be a normalised stabilizer state on a $d$-flat $A$, and let $\tau_1,\dots,\tau_N$ be stabilizer pieces inside $A$, all pairs (piece–piece and piece–$\hat s$) post-R5. Then $\mathrm{cap}:=\lVert P_{\mathrm{span}\{\tau_i\}}\hat s\rVert^2\le CN^22^{-d}$.

A **cluster** is a set of pieces with a common full support, a flat $S\subseteq A$. The open case is several clusters on flats with different direction spaces that meet each other in subflats.

**Answer.**
- No counterexample exists with $\le2$ clusters, nor with 3 clusters whose overlaps are heavy in both directions. For these, $\mathrm{cap}\le\mathrm{poly}(N)2^{-d}$ (Proved), with $N^2$ in the "light overlap" case.
- A polynomial bound $CN^\kappa2^{-d}$ with any fixed $\kappa$ suffices for route 66 Thm 18.1 (§4).

## 0. Post-R5 facts used

For two pieces with direction spaces $L,L'$ that are non-orthogonal, or disjoint (route 42 Lemma 6.1), the relative Hessian is nondegenerate on $L\cap L'$. For intersecting orthogonal pairs it has corank $\le1$, twisted (route 23 Lemma 16.2). Gauss sums then give:
- **(G)** two full-support pieces on the same flat $S$ ($\dim s$) overlap by $0$ or $2^{-s/2}$; so does a full-support piece and $\hat s$ restricted to $S$;
- **(G$_W$)** after restricting to a coset of a subspace $W\subseteq L\cap L'$ ($\dim w$), the relative radical has dimension $\le\dim(L\cap L')-w+1$ (route 42 Lemma 4.2), and the overlap is $\le2^{(\mathrm{rad}-w)/2}$.

## 1. One cluster: $\mathrm{cap}\le4N^22^{-d}$ (Proved; this is route 40 Prop 36.1 with a two-line proof)

**Lemma 1.1.** Let $\mathcal V$ be spanned by $N$ post-R5 full-support pieces on an $s$-flat $S\subseteq A$. Then:
- (a) $\lVert P_{\mathcal V}\hat s\rVert^2\le4N^22^{-d}$;
- (b) $\lVert P_{\mathcal V}\delta_x\rVert^2\le4N^22^{-s}$ for every $x\in S$.

*Proof.*
- If $N>2^{s/2-1}$, then $4N^22^{-s}>1$, so (b) is trivial. For (a), the capture is at most $\lVert\Pi_S\hat s\rVert^2=2^{s-d}<4N^22^{-d}$.
- Otherwise, by (G) the normalised pieces have Gram matrix $I+E$ with $\lVert E\rVert\le N2^{-s/2}\le\tfrac12$. The target overlaps each piece by $\le2^{-s/2}$: $\hat s$ restricted and normalised on $S$ for (a), $\delta_x$ for (b).
- So the capture of the normalised target is $\le N2^{-s}/(1-N2^{-s/2})\le2N2^{-s}$.
- For (a), multiply by $\lVert\Pi_S\hat s\rVert^2=2^{s-d}$. $\square$

**Concentration.** For $X\subseteq S$ put $\mathrm{conc}_{\mathcal V}(X):=\lVert\Pi_XP_{\mathcal V}\rVert^2$. Then
$$\mathrm{conc}_{\mathcal V}(X)\le\lVert\Pi_XP_{\mathcal V}\rVert_F^2=\sum_{x\in X}\lVert P_{\mathcal V}\delta_x\rVert^2\le4N^2\lvert X\rvert2^{-s}.$$

## 2. Two clusters (Proved)

**Theorem 2.1.** Let clusters $\mathcal V_1,\mathcal V_2$ ($N_1,N_2$ pieces, full on flats $S_1,S_2\subseteq A$ of dimensions $s_1,s_2$) be jointly post-R5, and $N=N_1+N_2$. Then
$$\mathrm{cap}(\mathcal V_1+\mathcal V_2)\ \le\ \max\big(8N^2,\ 128N^{10}\big)\,2^{-d}.$$
More precisely: $\le8(N_1^2+N_2^2)2^{-d}$ in the light case, $\le64N^92^{-d}$ or $\le128N^{10}2^{-d}$ in the heavy case.

*Proof.* Two general facts are used:
- **Frame fact:** if $\cos\theta:=\lVert P_{\mathcal V_1}P_{\mathcal V_2}\rVert\le\tfrac12$, then $\lVert v_1+v_2\rVert^2\ge\tfrac12(\lVert v_1\rVert^2+\lVert v_2\rVert^2)$.
- Also $\lvert\langle\hat s|v_1+v_2\rangle\rvert\le\sqrt{c_1}\lVert v_1\rVert+\sqrt{c_2}\lVert v_2\rVert$, with $c_j=\mathrm{cap}(\mathcal V_j)$.

Hence $\mathrm{cap}\le2(c_1+c_2)$.

**Disjoint supports:** $\mathcal V_1\perp\mathcal V_2$, so $\mathrm{cap}=c_1+c_2\le4(N_1^2+N_2^2)2^{-d}$.

Otherwise let $M=S_1\cap S_2$ ($\dim\mu$), $c_j=s_j-\mu$ (its codimension in $S_j$), and $W=L_1\cap L_2=\vec M$. Inner products between $\mathcal V_1$ and $\mathcal V_2$ live on $M$, so
$$\cos\theta\ \le\ \sqrt{\mathrm{conc}_1(M)\,\mathrm{conc}_2(M)}\ \le\ 4N_1N_2\,2^{-(c_1+c_2)/2}.$$

**Light case, $2^{(c_1+c_2)/2}\ge8N_1N_2$:** $\cos\theta\le\tfrac12$, so $\mathrm{cap}\le2(c_1+c_2)\le8(N_1^2+N_2^2)2^{-d}$ by Lemma 1.1(a).

**Heavy case, $2^{c_1+c_2}<64N_1^2N_2^2\le4N^4$.** Localise to the cosets of $W$ (route 42 Thm 12.1). Every piece is a union of $W$-cosets, so
$$\mathrm{cap}\le\mathbb E_C\,\kappa_C^2 ,$$
where $C$ is uniform over the $2^{d-\mu}$ cosets of $W$ in $A$, and $\kappa_C$ is the capture of $\hat s\vert_C$ (normalised) by the local pieces on $C$.
- A coset carries local pieces only if it lies in $S_1\cup S_2$. There are at most $2^{c_1}+2^{c_2}\le2\cdot2^{\max c_j}$ such cosets, each with at most $N$ local pieces.
- By (G$_W$), local overlaps (piece–piece and piece–target) are $\le2^{(\rho-\mu)/2}$ with $\rho:=\max(c_1,c_2)+1$:
  - same-cluster radical $\le c_j$;
  - cross radical $\le1$, since $W=L_1\cap L_2$;
  - target radical $\le c_j$.
- *If $N2^{(\rho-\mu)/2}\le\tfrac12$:* local Gershgorin gives $\kappa_C^2\le2N2^{\rho-\mu}$, so
$$\mathrm{cap}\le2^{\mu-d}\cdot2\cdot2^{\max c}\cdot2N2^{\rho-\mu}\le4N\,4^{\rho}2^{-d}\le4N\cdot4\cdot(4N^4)^2\,2^{-d}=64N^92^{-d}.$$
- *Otherwise* $2^\mu<4N^22^{\rho}$, so the coverage bound gives $\mathrm{cap}\le\lvert S_1\cup S_2\rvert2^{-d}\le2^{\mu}\cdot2\cdot2^{\max c}2^{-d}\le8N^2\,4^{\rho}2^{-d}\le128N^{10}2^{-d}$. $\square$

## 3. Three clusters

**Definition.** Cluster $j$ is **isolated** if $\sum_{i\ne j}4N_j^2\,2^{-\mathrm{codim}_{S_j}(S_i\cap S_j)}\le\tfrac1{16}$. Terms with $S_i\cap S_j=\emptyset$ contribute 0.

**Lemma 3.1 (Proved).** If $j$ is isolated, then $\cos\theta(\mathcal V_j,\sum_{i\ne j}\mathcal V_i)\le\tfrac14$.

*Proof.* Inner products live on $X=S_j\cap\bigcup_{i\ne j}S_i$. So $\cos\theta\le\sqrt{\mathrm{conc}_{\mathcal V_j}(X)}\le\big(\sum_i4N_j^2\lvert S_i\cap S_j\rvert2^{-s_j}\big)^{1/2}\le\tfrac14$. $\square$

**Theorem 3.2 (Proved for the cases listed; Sketch for one sub-case).** For three jointly post-R5 clusters, $\mathrm{cap}\le\mathrm{poly}(N)2^{-d}$ in each of these cases:
- (i) **Some cluster is isolated.** By Lemma 3.1 and the frame fact, $\mathrm{cap}\le2(c_j+\mathrm{cap}(\text{other two}))$, and Theorem 2.1 applies.
- (ii) **No cluster is isolated, and the heavy relations are two-sided**, i.e. $S_i\cap S_j$ has codimension $\le c^\ast:=2\log_2(64N^2)$ in both $S_i$ and $S_j$ whenever it is small in one.
  - Each cluster has a heavy partner, and with three vertices the heavy graph is then connected.
  - For a heavy path $1\!-\!2\!-\!3$: $\dim(L_1\cap L_2\cap L_3)\ge\dim L_2-2c^\ast$, so $W=\bigcap L_j$ has codimension $\le3c^\ast$ in every $L_j$.
  - Run the heavy case of Thm 2.1 with this $W$: $\le3\cdot2^{3c^\ast}$ covered cosets, radicals $\le3c^\ast+1$. This gives $\mathrm{cap}\le N^{O(1)}2^{-d}$ (exponent about 40, unoptimised).
- (iii) **One-sided heavy relations** (e.g. $S_3$ mostly inside $S_1$, but $S_1\cap S_3$ of large codimension in $S_1$). **Sketch:** replace $\mathcal V_1$ by its restriction to the cosets of $L_1\cap L_3$ that meet $S_3$. The rest of $\mathcal V_1$ is light against $\mathcal V_3$. I have not written out the bookkeeping.

## 4. Polynomial CCP suffices for route 66 (Proved)

**CCP$_\kappa$:** $\mathrm{cap}\le CN^\kappa2^{-d}$.

**Proposition 4.1.** Route 66 Thm 18.1 holds with CCP$_\kappa$ in place of CCP. Take the threshold
$$\tau=D_0+(\kappa-1)\log_2r+\log_2C+6 .$$
Then the leakage is $\sum_{k\in H}Cr^\kappa2^{-d_k}\le Cr^{\kappa+1}2^{-\tau}\le2^{-6}$, and $L=\{d\le\tau\}$ covers $\le rM_b(\tau)\le ms/4$ cross edges as soon as $(\tau+2)^2\le s$. That holds for huge blocks with $s\ge cm/\log m$ and $m\ge m_0(\kappa,C)$. Everything else is verbatim. $\square$

So CCP can be proved with **any** fixed exponent. That is the right target for route 40's general case, and it is what §2–3 deliver in the small cases.

## 5. Explicit small instances ($d\approx8$–$10$)

**5.1 Two Kerdock–Fourier dual clusters (hand computation).** Let $d=10$, and let $S_1,S_2$ be 6-flats meeting in a 4-flat $M$ (so $c_1=c_2=2$). Each carries a Kerdock–Fourier dual family: $N_j=2^{3}=8$ pieces spanning $\omega\mathbf 1_{S_j}$ exactly (route 52 Prop 8.1). Assume the cross pairs are post-R5 (not checked; this only helps the adversary).
- The joint span contains $\omega\mathbf 1_{S_1}$ and $\omega\mathbf 1_{S_2}$, with Gram $\begin{pmatrix}64&16\\16&64\end{pmatrix}$ and target overlaps $2^{-5}(64,64)$.
- The capture along their span is $2^{-10}\cdot\dfrac{2\cdot64^2}{80}=102.4\cdot2^{-10}$. This is also the capture of the full joint span, since each cluster's span meets the target only through $\omega\mathbf 1_{S_j}$: by Lemma 1.1 and exactness, $\mathrm{cap}(\mathcal V_j)=2^{-10}\cdot64$ is attained there.
- Compare $N^22^{-10}=256\cdot2^{-10}$: ratio $0.4$. **CCP holds with $C=1$ here.** The overlap *reduces* capture relative to the sum $128\cdot2^{-10}$ of the separate captures.

**5.2 Why overlap never helps in small cases.** Capture beyond $c_1+c_2$ needs $v_1\approx-v_2$ on $M$ (cancellation), with both $v_j$ carrying target mass off $M$. Lemma 1.1(b) makes a cluster's span nearly unable to concentrate on a subflat of codimension $c$ unless $N_j\gtrsim2^{c/2}$. So either the overlap is light (no cancellation) or the two flats nearly coincide (coset localisation). In the latter case the pair behaves like a single bounded-codimension cluster. For $d=8$–$10$ and $N\le2^{d/2}$ both branches were checked with the constants of Thm 2.1: capture $\le102.4\cdot2^{-10}$ in 5.1, and in general $\le8N^2 2^{-d}$ unless $c_1+c_2<2\log_2(8N_1N_2)$.

## Summary

- **No counterexample in the smallest direction-diverse regime.** For **two clusters** (full-support pieces on two flats with different direction spaces, meeting in a subflat, any sizes and dimensions), $\mathrm{cap}\le\max(8N^2,128N^{10})2^{-d}$ (Thm 2.1, Proved).
  - **Light overlap**, $2^{(c_1+c_2)/2}\ge8N_1N_2$ where $c_j$ are the codimensions of $S_1\cap S_2$: the spans are nearly orthogonal, because a cluster cannot concentrate on a high-codimension subflat ($\mathrm{conc}\le4N^2\lvert X\rvert2^{-s}$, Lemma 1.1(b)). This gives CCP with $C=8$.
  - **Heavy overlap**: route 42's coset localisation over $W=L_1\cap L_2$, where every local radical is $O(\log N)$, gives a polynomial bound.
- **Three clusters (Thm 3.2).** Polynomial bound when some cluster is isolated, or when heavy overlaps are two-sided. The one-sided nesting sub-case is a Sketch.
- **Polynomial CCP suffices (Prop 4.1).** Route 66 Thm 18.1, and hence (SL$_\kappa$) for huge blocks, goes through with CCP$_\kappa$ for any fixed $\kappa$, with threshold $\tau=D_0+(\kappa-1)\log_2r+O(1)$. So the general target can be weakened to "capture $\le N^{O(1)}2^{-d}$".
- **Explicit instance.** Two overlapping Kerdock–Fourier dual clusters in $d=10$ ($S_j$ 6-flats meeting in a 4-flat, $N=16$) capture $102.4\cdot2^{-10}$, i.e. $0.4\,N^22^{-d}$. Overlap reduces capture.
- **What remains of CCP.** Many clusters, in the limit $N$ clusters of size 1, with a connected heavy-overlap structure. There the codimension of the common $W$ grows with the number of clusters, and the coset bound becomes $N^{O(\#\text{clusters})}$. The general case needs a way to peel isolated clusters, which Lemma 3.1 provides one at a time, plus a structure theorem for "everybody heavy" families. By the chain argument such families share a common direction space of codimension $O(\text{diameter}\cdot\log N)$. **The bound is polynomial whenever the heavy-overlap graph has bounded diameter.** That is the precise open case to hand to routes 40 and 66.
