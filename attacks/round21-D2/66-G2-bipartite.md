# Route 66: (G2) = (SL$_\kappa$) with bipartite tools

Pure reasoning, Read/Write/Edit only. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

Inputs:
- `56-referee-pairblock.md` Parts 3–4 (§13–14: face count, zipper lines, the reduction to DS($\kappa$) with cross edges);
- `21-slope.md` Thm 14.1 as refereed in `56` §5 (window, Gershgorin, mass, fidelity);
- `51-product-class.md` Thm 2.1 (shadow dichotomy).

`64-G2.md` (route 64) was not found in the directory, so this route does not depend on it.

## Plan
1. Set-up: the three parity cosets of $V_{\rm even}$ relative to $B\mid B^c$. The cross edges are exactly the restriction to the odd–odd coset, a copy of $W_b\otimes W_{m-b}$.
2. Zipper lines never meet the odd–odd coset, so they do not help with cross edges.
3. Shadow dichotomy on the cross coset: a decomposition with $r<m$ has $\ge m/8$ terms of dimension $\ge s/8-2$ whose directions mix $B$ and $B^c$ ("high zippers").
4. Route 21's fidelity step on the cross edges: with a separating dimension window, $r\ge\Omega(s^2)$, which is impossible for $r<m$ when $s\gg\sqrt m$. So (SL$_\kappa$) reduces to a window lemma on the dimension profile.
5. Obstruction and assessment.

## 1. Set-up

Setting of `56` §14: a move-free, block-coherent decomposition $\psi_\gamma=D^m_2+\gamma\delta_0=\sum_{k\le r}X_k$, with terms even (supports in $V_{\rm even}$), a huge block $B$, $\lvert B\rvert=b$, and $s=\min(b,m-b)\ge c\,m/\log m$. The target is $r\ge f(b)+f(m-b)-\kappa$ with $f(x)=\tfrac x2+\tfrac{cx}{\log x}-O(\log x)$. Since $f(b)+f(m-b)<m$ for $m\ge m_0$, **we may assume $r<m$.**

$V_{\rm even}$ splits into the cosets
- $C_{ee}=\{\lvert x_B\rvert,\lvert x_{B^c}\rvert\text{ even}\}$, containing $0$, the faces $F_B,F'$, all edges inside $B$ and inside $B^c$;
- $C_{oo}=\{\lvert x_B\rvert,\lvert x_{B^c}\rvert\text{ odd}\}$, containing exactly the $b(m-b)$ cross edges $e_a+e_c$.

**Lemma 1.1 (Proved).** $\psi_\gamma\vert_{C_{oo}}=W_B\otimes W_{B^c}$. Hence at least $\gamma(b,m-b)\ge\lfloor\tfrac{b-1}2\rfloor+\lfloor\tfrac{m-b-1}2\rfloor+1$ terms meet $C_{oo}$, and their restrictions form a decomposition of the grid $K_{b,m-b}$. The points of $C_{oo}$ of total weight 2 are exactly the cross edges, and $0\notin C_{oo}$.

## 2. Zipper lines are invisible on the cross coset

**Lemma 2.1 (Proved).** A zipper line $\{e_a+e_{a'},\,e_c+e_{c'}\}$ ($a,a'\in B$, $c,c'\notin B$) lies in $C_{ee}$, so its restriction to $C_{oo}$ vanishes. More generally, any term whose support lies in $C_{ee}$ (a point in $C_{ee}$ and all directions even on both sides) contributes nothing to the cross edges.

So the terms responsible for the face-count loss $\lvert O\rvert$ in `56` §14.3 are useless for the $\approx b(m-b)\ge sm/2$ cross edges. Some other set of $\ge\gamma(b,m-b)$ terms must meet $C_{oo}$.

## 3. Cross edges force many high "zipper" terms

**Theorem 3.1 (Proved).** If $r<m$ and $s\ge64$, then at least $(m-b)/4$ terms have $B$-shadow on $C_{oo}$ containing $\ge\lfloor s/8\rfloor$ points $e_a$, and at least $b/4$ terms have the analogous $B^c$-shadow. In particular **at least $m/8$ terms have dimension $\ge s/8-2$**.
*Proof.* Apply `51` Thm 2.1 to the restricted decomposition of $W_B\otimes W_{B^c}$ (Lemma 1.1) with $T=\lfloor s/8\rfloor$. If $N_B(T)<(m-b)/4$, then $r\ge b(m-b)/(4(T-1))\ge b(m-b)/(s/2)\ge m$, because $b(m-b)\ge\tfrac s2m$. This contradicts $r<m$; symmetrically for $B^c$. A term whose restriction has $T$ affinely independent points $e_a$ in its $B$-shadow has support dimension $\ge T-1$. $\square$

**Structure of these terms (Proved).** Let $X_k$ be one of them and not a carrier of $B$. Block-coherence makes it **classless on $B$**: $U_k$ contains no $e_a+e_{a'}$ with $a,a'\in B$ (`56` §11). Yet its direction space projects onto a $\ge(s/8-2)$-dimensional subspace of $\mathrm{Even}(B)$ (differences of the $e_a$ in its shadow). So $U_k$ has $\ge s/8-3$ independent directions $v$ with $v_B$ of weight 2 and $v_{B^c}\ne0$. These are **high-dimensional zippers**: the cross edges force the "zipper" phenomenon of `56` §14.3 into high dimension.

## 4. The fidelity step on the cross edges

Route 21's Thm 14.1, steps 3–7 (refereed in `56` §5), run with the cross edges in place of all edges.

**Theorem 4.1 (Proved, conditional on a window).** Put $D_0=2\log_2(2r)$ and $g=\lceil2\log_2r\rceil+6$. Suppose there is $T_0\in[D_0,\sqrt s-2-g]$ such that **no term has dimension in $(T_0,T_0+g]$**. Then $r\ge s^2/350$. In particular $r\ge m$ when $s\ge19\sqrt m$, which holds for huge blocks with $m\ge m_0$. So (SL$_\kappa$) holds for such decompositions.
*Proof.* Let $L=\{d\le T_0\}$ and $H=\{d>T_0+g\}$; by the window hypothesis every term is in $L\cup H$.
- **Cross edges left to $H$.** A $d$-flat inside $V_{\rm even}$ contains at most $M_b(d)=\lfloor(d+2)^2/4\rfloor$ cross edges: its points in $C_{oo}$ form a flat in the grid picture, and route 25's rectangle count applies. So $L$ covers $\le rM_b(T_0)\le m(T_0+2)^2/4\le ms/4$ cross edges. Let $E'$ be the uncovered cross edges: $\lvert E'\rvert\ge b(m-b)-ms/4\ge ms/4$.
- **Steps 3–5 of `56` §5 verbatim** (they use only move-freeness, dimensions and supports):
  - $G_{HH}\succeq\tfrac12$;
  - the leakage into $U_L$ is $\le r^22^{-g}\le2^{-6}$;
  - $\lVert c_H\rVert^2\le\tfrac{64}{31}(N+\lvert\gamma\rvert^2)\le\tfrac{64}{31}\cdot\tfrac32m^2$, with $N=\binom m2$ and $\lvert\gamma\rvert\le m$ (`56` §1, $C_\gamma=1$).
- **Step 7.** On $E'$, $f_H=1$, and route 23 Cor 3.2 gives $\lvert E'\rvert\le\lVert c_H\rVert\sqrt{\tfrac{225}{32}\lvert H\rvert}$. Hence
$$\lvert H\rvert\ \ge\ \frac{(ms/4)^2}{\tfrac{64}{31}\cdot\tfrac32m^2\cdot\tfrac{225}{32}}\ \ge\ \frac{s^2}{350}. \qquad\square$$

**Corollary 4.2 (the reduction; Proved).** Take a move-free, block-coherent decomposition with a proper huge block and $r<m$. It must contain a term of dimension in every window $(T,T+g]$ with $D_0\le T\le\sqrt s-2-g$, i.e. at least $\lfloor(\sqrt s-2-D_0)/g\rfloor\approx\sqrt s/(2\log_2m)$ **medium terms**, with dimensions spread across $[D_0,\sqrt s]$. Otherwise (SL$_\kappa$) holds, even with $r\ge m$.

## 5. Obstruction and assessment

**The remaining case: dimension-dense decompositions.** Cor 4.2 needs only about $\sqrt{m}/\log^{3/2}m$ medium terms to block the argument, a vanishing fraction of $r\approx m/2$. Nothing in the residual structure excludes that. Medium terms are low enough to be non-far (the Gershgorin step fails between neighbouring windows) and high enough to leak mass. This is the same mechanism that `21` Thm 14.1 controlled via Prop 12.2(b): there, "others" (non-high terms) were few, because the high terms had to carry almost all pair-blocks. **In (G2) no such count is available.** Most terms can be zipper lines or other low terms on the faces, which are harmless for the cross edges but can occupy windows only if their dimensions are medium.

**What would close it (Conjecture 5.1).** In a move-free, block-coherent decomposition with $r<m$, the number of terms of dimension in $[D_0,\sqrt s]$ is at most $\sqrt s/(4\log_2m)$. Equivalently, a multi-scale version of the mass step that tolerates a sparse middle layer. The natural attempt charges each medium term the cross edges it covers ($\le M_b(\sqrt s)\approx s/4$) and runs the fidelity step with the medium terms moved into $H$. That fails at step 4: the leakage from a medium $k$ into $U_L$ is $\sum_l2^{d_l-d_k}$, not small when $d_k-d_l<g$.

**Relation to the face count.**
- The face count (`56` §14.1) loses $\lvert O\rvert$ through zippers on $C_{ee}$.
- The cross count (Lemma 1.1, Thm 3.1) is untouched by $C_{ee}$-zippers, and forces $\ge m/8$ high zippers across $C_{oo}$.

Together the two counts show that a counterexample to (SL$_\kappa$) needs **both** many low overlap terms on $C_{ee}$ **and** a dense dimension profile $[D_0,\sqrt s]$ among the cross-covering terms. Cor 4.2 turns the second condition into a sharp, checkable statement about dimension profiles. (Adding the counts naively, $2r\ge r_B+r'+r_{oo}-\lvert O\cap\{\text{meets }C_{oo}\}\rvert$, gives only $r\ge\tfrac12(f(b)+f(m-b))$, so it is not useful alone.)

**Did Thm 2.1 help as hoped?** Partly.
- It is what produces the high cross-covering terms (Thm 3.1). This is why the fidelity step has a large $H$ to work with.
- The junk-rank bound (`51` Thm 3.1) needs the product class and does not apply: terms here are arbitrary stabilizer states on $V_{\rm even}$, not products across $B\mid B^c$. Indeed Thm 3.1 shows the relevant terms are highly entangled across the cut.

## Summary

**Asked:** prove (G2) = (SL$_\kappa$) with the bipartite tools. **Not achieved unconditionally.** Proved:
1. **Cross coset (Lemma 1.1).** Restricting to $C_{oo}=\{\lvert x_B\rvert,\lvert x_{B^c}\rvert\text{ odd}\}$ gives exactly $W_B\otimes W_{B^c}$ (the $b(m-b)$ cross edges).
2. **Zippers are invisible there (Lemma 2.1).** The face-count-loss terms of `56` §14.3 lie in $C_{ee}$ and cover no cross edge.
3. **High zippers are forced (Thm 3.1).** If $r<m$, `51` Thm 2.1 on the cross coset forces $\ge m/8$ terms of dimension $\ge s/8-2$. Those that are non-carriers are classless on $B$ yet project onto $\ge s/8-2$ dimensions of $\mathrm{Even}(B)$, i.e. high-dimensional zippers.
4. **Fidelity on cross edges (Thm 4.1).** If some window $(T_0,T_0+g]\subseteq[D_0,\sqrt s-2]$ contains no term dimension, then $r\ge s^2/350\ge m$, so (SL$_\kappa$) holds. The inputs are `21`/`56` steps 3–7 and route 25's grid count $M_b(d)$ for cross edges in a flat.
5. **Reduction (Cor 4.2).** A counterexample to (SL$_\kappa$) with $r<m$ must have terms in every window, i.e. at least $\sim\sqrt s/(2\log_2m)$ medium terms spread over $[D_0,\sqrt s]$, in addition to the zipper overlaps on the faces.

**Obstruction.** No count bounds the medium terms (Conjecture 5.1); in `21` the analogous count came from pair-block coverage, which has no analogue here. **Next step:** a multi-scale mass step. Split $H$ into dimension scales and bound the cross-scale leakage by the move-free Fact applied to pairs of medium terms, rather than by $2^{d_l-d_k}$. That would make the window hypothesis unnecessary and close (G2) for huge blocks with $s\ge19\sqrt m$.

---

# Part 2: the multi-scale mass step

## 6. Widening the window range (Proved)

The proof of Thm 4.1 used the upper limit $\sqrt s$ only to guarantee that $L$ leaves $\ge ms/4$ cross edges uncovered. Let $\mathrm{cc}(X_l)$ be the number of cross edges in $\mathrm{supp}\,X_l$. By Lemma 2.1 it is $0$ for terms inside $C_{ee}$, and it is at most $M_b(d_l)$ in general.

**Proposition 6.1 (Proved).** Let $T^\ast=\max\{T:\sum_{l:\,d_l\le T}\mathrm{cc}(X_l)\le ms/4\}$. The conclusion of Thm 4.1 ($r\ge s^2/350$) holds whenever some window $(T_0,T_0+g]$ with $D_0\le T_0\le T^\ast-g$ contains no term dimension. *Proof:* the same, with $\lvert E'\rvert\ge b(m-b)-ms/4\ge ms/4$ by the definition of $T^\ast$. $\square$

Since zippers and all $C_{ee}$-terms have $\mathrm{cc}=0$, $T^\ast$ is governed only by the cross-covering terms. Then $T^\ast\ge\sqrt s-2$ always (Thm 4.1). $T^\ast$ is much larger when the cross coverage is carried by the high zippers of Thm 3.1. So a counterexample needs term dimensions in **every** $g$-window of $[D_0,T^\ast]$.

## 7. The bottom scales: the parity-kill lemma (Proved)

Route 56's random parity-kill lemma gives $\sum_k2^{-\dim(U_k+\langle p_k\rangle)}\le r-\tfrac m2+1$. In the counterexample regime $r\le\tfrac m2+\epsilon m$ with $\epsilon=\Theta(1/\log m)$, so
$$\#\{k:d_k\le t\}\ \le\ 2^{t+1}(\epsilon m+1).$$
This forces **few terms only for $t\le\log_2(1/\epsilon)-O(1)=\log_2\log m-O(1)$**. The windows start at $D_0=2\log_2(2r)\approx2\log_2m$. So the parity-kill count controls dimensions far below the window range and cannot fill the gap. (It does bound the number of terms of dimension $O(1)$ by $O(m/\log m)$, a useful complement to route 57's mixed-term count.)

## 8. Why the window cannot simply be removed (Proved as a reduction; the obstacle is the conditioning barrier)

The window is used exactly once, in the leakage bound $\sum_{k\in H}\lVert\Pi_{U_L}\hat s_k\rVert^2\le\sum_{k\in H,l\in L}2^{d_l-d_k}$. Here $U_L$ is the coordinate subspace of the low supports, and this projection must contain $f_L$. The alternatives:
- **(a) Project onto $\mathrm{span}\{\hat s_l\}$ instead of coordinates.** Then only non-orthogonal pairs leak, each by $\le2^{-d_k}$ (the move-free Fact), and orthogonal pairs contribute 0. But $\lVert\Pi_{S}\hat s_k\rVert^2=b^\ast G_{LL}^{-1}b$ requires a lower bound on $\lambda_{\min}(G_{LL})$ for the **low** terms. Among far terms ($d>D_0$) Gershgorin gives $\lambda_{\min}\ge\tfrac12$. So the span projection works for every **medium** layer, and the only problem is the truly low terms ($d\le D_0$). Their Gram matrix has no target-independent conditioning bound: this is the amplitude-accounting barrier of the round-21 brief.
- **(b) Hybrid: coordinates for $\{d\le D_0\}$, span for the rest.** Mixing the two needs the medium terms themselves to leak little into the low coordinates. That fails for medium terms whose supports contain a low support; nested supports $A_l\subset A_k$ with $d_l=d_k-1$ give leakage $\tfrac12$ per pair. The Fact forbids this only when the pair is non-orthogonal. **Orthogonal nested pairs are allowed** (relative phase non-constant on $A_l$), and they are exactly what keeps the coordinate leakage large.
- **(c) Averaging the threshold $T$.** $\sum_{T}\Lambda(T)\le\sum_{k}\sum_{l:d_l<d_k}(d_k-d_l)2^{d_l-d_k}\le2\nu r$ if at most $\nu$ terms share any dimension. So some $T$ in a range of length $R$ has $\Lambda(T)\le2\nu r/R$. With $R\le T^\ast\le m$ and $\nu\ge1$, this is $\ge2r/m\approx1$: too weak. Adjacent-dimension leakage is intrinsic.

**Conclusion (Proved as stated).** The window hypothesis in Thm 4.1 / Prop 6.1 can be replaced by either of:
- **(W1)** some $g$-window in $[D_0,T^\ast]$ is empty;
- **(W2)** the low set $\{d\le T_0\}$, for some $T_0\ge D_0$ with $\sum_{l:d_l\le T_0}\mathrm{cc}(X_l)\le ms/4$, has $\lambda_{\min}(G)\ge\eta$, and $\sum_{k:d_k>T_0}\sum_{l:d_l\le T_0,\ l\not\perp k}\eta^{-1}2^{-d_k}\le2^{-6}$. For instance $\eta\ge r^{-C}$ and $T_0\ge(C+2)\log_2r+6$ suffice.

(W2) holds whenever the low terms are polynomially well-conditioned. **So a counterexample to (SL$_\kappa$) must have both a dense dimension profile on $[D_0,T^\ast]$ and a super-polynomially ill-conditioned set of low terms** (for every admissible $T_0$). This is the conditioning barrier appearing inside (G2).

*Proof of (W2).* Take $W=\mathrm{span}\{\hat s_l:d_l\le T_0\}\ni f_L$ and $H=\{d>T_0\}$. Every term of $H$ has $d>D_0$, so $G_{HH}\succeq\tfrac12$ (Gershgorin). Leakage: $\lVert\Pi_W\hat s_k\rVert^2\le\eta^{-1}\sum_l\lvert\langle\hat s_l|\hat s_k\rangle\rvert^2$, where orthogonal pairs vanish and non-orthogonal pairs contribute $\le2^{-d_k}$ (the move-free Fact, $d_k>D_0$). Then run steps 5–7 of Thm 4.1 with $W$ in place of $U_L$: $f_H=\psi_\gamma-f_L$ agrees with $\psi_\gamma$ on $W^\perp$. The cross-edge count needs $E'$ to be "uncovered by $L$". Replace it by the fidelity of $\Pi_{W^\perp}\psi_\gamma$ against $\mathbf 1_{\rm cross}$: this is $\ge b(m-b)-\sum_l\mathrm{cc}(X_l)\cdot\max$ amplitude. That is the same count up to constants if the $\hat s_l$ have bounded coefficients on cross edges. **This last point is the one step I have not checked in full, so (W2) is a Sketch; (W1) is Proved.**

## 9. Combining with route 57

Route 57 Part 3 shows that a counterexample needs $\ge m/4$ mixed terms forming a near-optimal decomposition of $W_b\otimes W_{m-b}$. Here, Thm 3.1 says that among the cross-covering terms, $\ge m/8$ are high zippers of dimension $\ge s/8-2$, and Prop 6.1 says their dimensions must meet every $g$-window up to $T^\ast$. Combined picture of a counterexample:
- $\ge m/4$ mixed cross terms (route 57), near-optimal for $K_{b,m-b}$, at least half of them high ($\ge s/8$), and some in every window of $[D_0,T^\ast]$;
- low terms that are super-polynomially ill-conditioned (§8, conditional on the Sketch in (W2));
- zipper overlaps on the faces, which are paid for (route 57's sector bound).

The near-optimal cross decomposition itself is a $W\otimes W$ problem, where `51` Thm 2.1 forces growing shadows on both sides. A contradiction would follow from "near-optimal decompositions of $K_{b,b'}$ with $\ge b/8$ high terms have a sparse dimension profile". I cannot prove that.

## 10. Conjecture Γ directly (after route 56 Part 5)

Route 56 Part 5 gives $r\ge\gamma(b,m-b)$ for every split. So (G2) follows from **Γ**: $\gamma(a,m-a)\ge(\tfrac12+c/\log m)m-C$ for $cm/\log m\le a\le m/2$. On the pure grid target $W_a\otimes W_{b'}$ ($b'=m-a$) there are no faces and no zippers, so the machinery of §3–8 simplifies.
- **Forced high terms (Proved).** `51` Thm 2.1 applies to *any* decomposition of $W_a\otimes W_{b'}$: if $r<m$, at least $b'/4$ terms have $A$-shadow $\ge a/8$ and at least $a/4$ have $B$-shadow $\ge b'/8$ (Thm 3.1 verbatim, without the carrier discussion).
- **Fidelity with a window (Proved conditionally).** Thm 4.1's proof applies to the grid with $E'$ = grid points uncovered by $L$, provided high terms are pairwise near-orthogonal. That was the only use of move-freeness, via route 23's Fact. For Γ one needs the grid analogue: a **grid-move-free** decomposition, in which no two non-orthogonal terms share a stabilizer with nonzero $X$-part.
- **Grid moves are affordable (Sketch).** If two non-orthogonal terms share such a stabilizer, the projection kills both. By the merge calculus (`20` Lemma 1.2) it costs:
  - two vertices (Bell, types (M)/(A) with zero column);
  - one vertex (type (M) with a nonzero column, leaving a weighted grid);
  - or no vertex (type (J), junk).

  Two kills per $\le2$ vertices is at rate $\ge1>\tfrac12+c/\log m$, so the induction for Γ can take such moves. **But** the non-Bell outcomes leave *weighted* grids or grids with junk. So the induction must run over a class closed under those outcomes (weighted $K_{a,b'}$ plus junk), and the Fact must be re-derived there. This is the joint $D$/Γ induction route 56 is attempting; the class to use is exactly my merge-calculus outputs.
- **What remains for Γ** is then the same as for (G2): the window/conditioning issue of §8. The grid removes faces and zippers, but not the medium-dimension profile or the conditioning of low terms.

## Summary 2 (see Part 3 for corrections)

**Asked:** a multi-scale mass step removing the window hypothesis. **Not achieved;** the reasons are now precise.
1. **Wider windows (Prop 6.1, Proved).** The window may be anywhere in $[D_0,T^\ast]$, where $T^\ast$ is the dimension up to which low terms cover $\le ms/4$ cross edges. $T^\ast\ge\sqrt s-2$, and zippers do not count towards it.
2. **Parity-kill (§7, Proved).** It bounds low-dimensional terms only up to $\log_2\log m$, far below $D_0\approx2\log_2m$, so it cannot fill the gap.
3. **Why multi-scale fails (§8).**
   - Span projections work for every layer above $D_0$ (Gershgorin), so medium layers are harmless *among themselves*.
   - The window is needed only against the **truly low** terms, because coordinate leakage from orthogonal nested supports is intrinsic, and span leakage needs conditioning of the low Gram matrix.
   - Averaging the threshold provably loses.
   - (W2), a Sketch: polynomial conditioning of the low terms replaces the window.
   - So a counterexample to (SL$_\kappa$) needs a dense dimension profile *and* super-polynomially ill-conditioned low terms, which is the amplitude-accounting barrier resurfacing inside (G2).
4. **Combined with route 57.** A counterexample needs $\ge m/4$ near-optimal mixed cross terms, $\ge m/8$ of them high zippers hitting every window of $[D_0,T^\ast]$, ill-conditioned low terms, and paid-for face zippers.

5. **Γ directly (§10).** On the grid, faces and zippers disappear, and Thm 2.1 still forces the high terms. The fidelity step needs a grid-move-free Fact, and grid moves (two kills per $\le2$ vertices, via the merge calculus) are affordable. But the closure class must contain weighted grids and junk, and the window/conditioning issue is unchanged. For coordination with route 56's joint induction: the natural closure class is "weighted $K_{a,b}$ plus junk columns" (`20` §1).

**Next step:** finish the one unchecked step of (W2), the fidelity count with a span projection. Then attack the conditioning of **low** terms in move-free decompositions. Low terms have $d\le D_0$ and small supports, so their Gram matrix is a finite-dimensional object on $\le r2^{D_0}$ points, and a polynomial conditioning bound there may be provable using move-freeness, which forbids the common-stabiliser coincidences that cause ill-conditioning.

---

# Part 3: capture localisation replaces the window by one band

**Correction.** Polynomial conditioning of the low terms, (W2) of §8, is **False** in general. Route 40's Fibonacci plane chain is post-R5, of dimension $\le2$, with $\lambda_{\min}=O(2^{-0.53m})$ (route 40 Entries 8–9, refereed by route 47). So (W2) is withdrawn. The "ill-conditioned low terms" item of Summary 2 is therefore not an obstruction in itself. As shown next, conditioning is not what matters.

Inputs:
- route 42 Lemma 8.1: capture localisation, $\lVert P_{\mathcal T}\hat s_h\rVert\le\lVert P_{\mathrm{span}(\Pi_{A_h}\mathcal T)}\hat s_h\rVert$. This holds because $\hat s_h$ is supported on $A_h$ and $\lVert\Pi_{A_h}w\rVert\le\lVert w\rVert$.
- route 40 Prop 30.1: its quantitative core is that any $u$ supported on a set $\Sigma\subseteq A_h$ has $\lvert\langle u|\hat s_h\rangle\rvert^2\le\lVert u\rVert^2\lvert\Sigma\rvert2^{-d_h}$.

## 11. The one-band theorem

**Theorem 11.1 (Proved).** In the setting of §1 (move-free, block-coherent, huge proper block, $r<m$), put $L=\{k:d_k\le D_0\}$, $H=\{k:d_k>D_0\}$ and $U_L=\bigcup_{l\in L}A_l$. If
$$\Lambda:=\sum_{k\in H}\frac{\lvert A_k\cap U_L\rvert}{2^{d_k}}\ \le\ 2^{-6},$$
then $r\ge s^2/350$; in particular $r\ge m$ once $s\ge19\sqrt m$, and (SL$_\kappa$) holds. **No window is needed. Every term above $D_0$, of any dimension, belongs to $H$.**
*Proof.* All terms of $H$ have $d>D_0$, so $G_{HH}\succeq\tfrac12$ by Gershgorin and the move-free Fact: overlaps $<1/(2r)$ between far terms, and orthogonal pairs contribute 0. Let $W=\mathrm{span}\{\hat s_l:l\in L\}\ni f_L$. By localisation and Cauchy–Schwarz, $\lVert\Pi_W\hat s_k\rVert^2\le\lvert A_k\cap U_L\rvert2^{-d_k}$, independently of how ill-conditioned $L$ is. So the leakage is $\le\Lambda$. The cross edges uncovered by $L$ number $\ge b(m-b)-rM_b(D_0)\ge ms/4$, since $M_b(D_0)=O(\log^2m)\ll s$. On them $f_L=0$, so $f_H=\psi$. Steps 5–7 of Thm 4.1 then give $\lvert H\rvert\ge s^2/350$. $\square$

This removes both the dense-profile obstruction and the conditioning issue of Part 2. Medium terms are now harmless: they lie in $H$ and are Gershgorin-decoupled.

**Where $\Lambda$ can be large (Proved).** Since $\lvert U_L\rvert\le r2^{D_0}=4r^3$, terms with $d_k>D_0+\log_2r+\log_2(r)+7$ contribute $\le r\cdot4r^32^{-d_k}\le2^{-7}$ in total. So $\Lambda>2^{-6}$ forces
$$\sum_{k\in\mathcal B}\frac{\lvert A_k\cap U_L\rvert}{2^{d_k}}\ >\ 2^{-7},\qquad\mathcal B=\{k:D_0<d_k\le D_0+2\log_2r+7\}\ (\text{the }\textbf{band}).$$

**Corollary 11.2 (Proved).** A counterexample to (SL$_\kappa$) with a huge proper block and $r<m$ must have terms in the single band $\mathcal B$ (dimensions $\approx2\log_2m$ to $4\log_2m$) whose supports lie substantially inside the union of the low supports: their support fractions inside $U_L$ sum to $>2^{-7}$. There is no condition on higher dimensions, on windows, or on conditioning.

## 12. Tightening with span capture (Sketch)

The coordinate fraction $\lvert A_k\cap U_L\rvert2^{-d_k}$ overestimates the capture $\lVert P_W\hat s_k\rVert^2$. By localisation only the restricted pieces $\tau_l=\Pi_{A_k}\hat s_l$, which are flats of dimension $\le D_0$ inside $A_k$, matter.
- Post-R5, a piece has overlap $\lvert\langle\hat\tau|\hat s_k\rangle\rvert^2\le2^{1-d_k}$ (radical $\le1$, route 40 Lemma 33.1).
- If the pieces inside $A_k$ are Gershgorin-decoupled among themselves, then $\lVert P_W\hat s_k\rVert^2\le2\cdot\#\text{pieces}\cdot2^{1-d_k}\le4r2^{-d_k}$.
- Summed over band terms with $d_k\ge D_0+6$ this is $\le r\cdot4r2^{-d_k}\le2^{-6}$, which is harmless. Taking $L=\{d\le D_0+6\}$ in Thm 11.1 instead of $\{d\le D_0\}$ changes only constants, so the decoupled case is fully harmless.

So a counterexample needs, inside the support of some band term, **low pieces that are ill-conditioned *and* aligned with that term's phase**. By route 40 Prop 30.1 / route 42 Cor 8.3, large capture additionally needs the pieces to cover a constant fraction of $A_k$. For the summed condition $>2^{-7}$ with $\lvert\mathcal B\rvert\le r$ terms, some band term must be captured to $\ge2^{-7}/r$. That is far below the Prop 30.1 threshold $\tfrac14$, so Prop 30.1 alone does not exclude it. **Open:** a quantitative capture bound $\lVert P\hat s_k\rVert^2\le C\cdot(\text{pieces' support fraction})^{2}$, or anything super-linear in the fraction, would give $\Lambda_{\rm span}\le2^{-6}$ whenever the band terms' coverage fractions are $o(r^{-1/2})$.

## 13. Route 56 Part 6

Route 56 Part 6 recommends attacking the middle range on the $D$ side, not via Γ. Theorem 11.1 is already a $D$-side statement: it uses only the cross-edge part of $D^m_2$ and route 21's move-free Fact, not a grid induction. Its remaining hypothesis concerns only terms of dimension $\le4\log_2m$, a "middle range" at logarithmic scale. §10's Γ remarks are superseded for the purposes of (G2).

## Summary 3

1. **(W2) withdrawn (False),** by route 40's Fibonacci chain. Conditioning of low terms is irrelevant anyway: see 2.
2. **One-band theorem (Thm 11.1, Proved).** With $L=\{d\le D_0\}$ and $H=\{d>D_0\}$ (all far terms, $G_{HH}\succeq\tfrac12$), capture localisation bounds the leakage by $\Lambda=\sum_{k\in H}\lvert A_k\cap U_L\rvert2^{-d_k}$, whatever $L$'s conditioning. If $\Lambda\le2^{-6}$ then $r\ge s^2/350\ge m$, so (SL$_\kappa$) holds. **The window hypothesis and the dense-profile obstruction of Parts 1–2 are gone.**
3. **Remaining obstruction (Cor 11.2).** Only the band $D_0<d\le D_0+2\log_2r+7$ can make $\Lambda$ large, and only through band terms whose supports lie substantially inside the union of the low supports (total fraction $>2^{-7}$).
4. **Tightening (Sketch).** With span capture instead of coordinate fractions, a counterexample needs low pieces inside a band term's support that are ill-conditioned **and** phase-aligned with it. A super-linear quantitative capture-versus-coverage bound would finish (G2) for huge blocks with $s\ge19\sqrt m$.

**Next step:** a quantitative spread lemma, capture $\le C\cdot(\text{coverage fraction})^{1+\delta}$ for post-R5 low pieces inside a flat. It is exactly the small-capture regime of route 42 Cor 8.3, and Fibonacci-type chains (support $O(r)$ inside a flat of size $\ge r^2$) satisfy it trivially.

---

# Part 4: thick products, the spread lemma, and the capture ladder

(Input: `64-G2.md` Thm 5.1. Target T holds except for thick product pieces, i.e. a term matching two blocks $A,A'$ with both $\lvert A\rvert,\lvert A'\rvert>c'm/\log m$.)

## 14. Thm 11.1 is insensitive to thick products (Proved)

**Proposition 14.1.** Theorem 11.1 holds verbatim when thick product pieces are present, for **every** split $B\mid B^c$ with $s=\min(b,m-b)\ge19\sqrt m$. In particular it holds for $B=A$ and $B=A'$ of a thick product piece $A\times A'$, since $b=\lvert A\rvert$ and $m-b\ge\lvert A'\rvert$ are both $\ge c'm/\log m$. A thick-product term contributes $\le4r^32^{-(a+a'-2)}$ to $\Lambda$, a negligible amount.
*Proof.* Thm 11.1 uses:
- the Gershgorin bound on far terms;
- localisation;
- the grid count $M_b$ for low terms;
- the fidelity bound $\lvert\langle\mathbf 1_{E'}|\hat s_k\rangle\rvert\le e(d_k)2^{-d_k/2}\le15/\sqrt{32}$ (route 23 Cor 3.2).

The last holds for every term regardless of how many cross edges it covers: a thick product covers $aa'$ cross edges but has $2^{-d/2}$ amplitude with $d\ge a+a'-2$. So nothing in the argument uses the absence of product pieces. $\square$

**Consequence.** A counterexample to Target T must have a thick product piece (route 64) **and**, for the split $B=A$, band capture $\Lambda>2^{-6}$ (Cor 11.2). The two conditions are independent in mechanism. Thick products are high-dimensional and far, so they sit in $H$ and never cause leakage. The band capture concerns terms of dimension $\approx2$–$4\log_2m$. So I see no way for thick products to make $\Lambda\le2^{-6}$ automatic. **Combining the two routes does not close the residual.**

## 15. The spread lemma is false as stated (Sketch, using route 52 Prop 8.1)

The hope of §12 was capture $\le C\cdot\mathrm{cov}^{1+\delta}$ for post-R5 low pieces inside a band term's flat $A_k$ (dimension $d$), where $\mathrm{cov}$ is the pieces' support fraction.
- Take an $s$-flat $S\subseteq A_k$ with $s\le D_0$.
- Place on it a Kerdock–Fourier dual cluster: about $2^{s/2}$ full-support phases on $S$ with pairwise nondegenerate relative Hessians (post-R5), plus one point. By route 52 Prop 8.1 their span contains $\omega_k\mathbf 1_S$.
- Then $\lVert P\hat s_k\rVert^2=2^{s-d}=\mathrm{cov}$, the Cauchy–Schwarz maximum. **So capture $\le\mathrm{cov}$ is sharp, and no super-linear spread lemma holds.**

The cost is $N\approx2^{s/2}$ low pieces. In the band, $2^{s/2}\le2^{D_0/2}=2r$, so a single cluster of $\approx r$ low terms could capture one band term to $\approx2^{D_0-d_k}$, up to $\tfrac12$. Route 40 Prop 36.2's bound $4N^22^{a+\rho}2^{-d}$ shows this cost is also necessary, but only for clusters in one coset of bounded codimension. (The cluster must also be compatible with the rest of the decomposition. I did not check that its low terms can be completed to a move-free decomposition of $\psi_\gamma$, so this is a Sketch of falsity for the lemma, not a counterexample to (G2).)

## 16. The capture ladder (Proved)

Theorem 11.1 works with any threshold $\tau\in[D_0,\sqrt s-2]$ in place of $D_0$:
- $H_\tau=\{d>\tau\}$ is still Gershgorin-decoupled;
- $L_\tau=\{d\le\tau\}$ covers $\le rM_b(\tau)\le ms/4$ cross edges;
- $\lvert U_{L_\tau}\rvert\le r2^\tau$.

So terms above $\tau+2\log_2r+7$ contribute $\le2^{-7}$ to $\Lambda(\tau)$.

**Theorem 16.1 (Proved).** Put $w=2\log_2r+7$ and $\tau_j=D_0+jw$ for $0\le j<J=\lfloor(\sqrt s-2-D_0)/w\rfloor$. A move-free, block-coherent decomposition with a huge proper block, $s\ge19\sqrt m$ and $r<m$ must satisfy, for **every** $j<J$,
$$\sum_{k:\ \tau_j<d_k\le\tau_{j+1}}\frac{\lvert A_k\cap U_{L_{\tau_j}}\rvert}{2^{d_k}}\ >\ 2^{-7}.$$
That is, every band $(\tau_j,\tau_{j+1}]$ contains terms whose supports lie substantially inside the union of all lower-dimensional supports. $J\approx\sqrt s/(2\log_2m)\ge\sqrt m/(2\log^{3/2}m)$.

So a counterexample to Target T has a **capture ladder**: about $\sqrt m/\log^{3/2}m$ consecutive dimension bands, each "resting on" the supports below it. This combines Part 1's dense profile (every band occupied) with support nesting (occupied by terms sitting inside lower supports). Together with route 64 it also needs a thick product piece.

**Why the ladder is expensive (Sketch).** A band-$j$ term with coverage fraction $\phi$ has $\ge\phi2^{d_k}\ge\phi2^{\tau_j}$ support points inside $U_{L_{\tau_j}}$. Those points must be covered by lower terms, whose total support is $\le r2^{\tau_j}$. Also, by §15's cost bound, capture at the level of $\Lambda$ (not just coverage) needs Kerdock-scale clusters of $\approx2^{s/2}$ lower terms on each captured subflat. Counting how many lower terms the ladder consumes against how few cross edges they cover (Prop 6.1) is the natural way to a contradiction. The obstacle is that one cluster of low terms can serve many band terms, whose supports can overlap on it.

## Summary 4

1. **Thick products do not interfere (Prop 14.1, Proved).** Thm 11.1 holds verbatim with thick products present, for every huge split, in particular $B=A$ from a thick piece $A\times A'$. Thick-product terms are far and contribute negligibly to $\Lambda$. So a counterexample to Target T needs **both** a thick product (route 64) **and** band capture (my Cor 11.2). I found no mechanism by which either forces the other away, so **combining does not close the residual.**
2. **The spread lemma is false as stated (§15, Sketch via route 52 Prop 8.1).** A Kerdock–Fourier dual cluster of $\approx2^{s/2}$ post-R5 low phases on an $s$-subflat of a band term's support captures it to exactly $\mathrm{cov}=2^{s-d}$. The linear bound capture $\le\mathrm{cov}$ is sharp. What survives is the cost: route 40 Prop 36.2 shows capture needs $N\gtrsim2^{s/2}$ pieces, but only for single-coset clusters.
3. **Capture ladder (Thm 16.1, Proved).** Running Thm 11.1 at thresholds $\tau_j=D_0+j(2\log_2r+7)$ shows a counterexample must satisfy band capture in **every** one of $\approx\sqrt s/(2\log_2m)$ consecutive bands up to $\sqrt s$. Each band must contain terms whose supports lie substantially inside the union of all lower supports.
4. **Open.** Turn the ladder into a contradiction by counting: each captured band term needs lower support ($\ge\phi2^{d_k}$ points) and, for span capture, Kerdock-scale clusters. Those lower terms cover almost no cross edges (Prop 6.1). The obstacle is sharing of one low cluster among many band terms.

**Recommendation to route 64.** For the thick-product residual, the most promising joint statement is: *a thick product piece $A\times A'$ forces, via route 64's Lemma 6.1 correctors on the weight-4 grid $J$, many low-dimensional terms. Those terms cannot simultaneously build a capture ladder on the cross coset of $A$.* Both conditions draw on the same small budget $r-\tfrac m2=O(m/\log m)$ of "extra" terms. That budget comparison is the concrete next step, and I have not done it.

---

# Part 5: the budget comparison. The ladder is limited per band, not by the global budget.

## 17. The global budget is the wrong currency (Proved)

The "extra budget" $r-\tfrac m2=O(m/\log m)$ cannot bound the ladder by counting terms. **Coordinate coverage is cheap:** a band-$j$ term of dimension $d_k$ needs covered points in $U_{L_{\tau_j}}$ to reach fraction $\phi_k$. One lower term of dimension $\tau_j$ supplies $2^{\tau_j}$ of them, so $O(\phi_k2^{d_k-\tau_j})$ lower terms suffice, and $\sum_k\phi_k>2^{-7}$ needs only $O(1)$ lower terms per band. Route 64's correctors (Lemma 6.1, $\ge\max(a,a')-O(1)$ low terms on the weight-4 grid) are compatible with this, since low terms may serve both. **So the coordinate ladder of Thm 16.1 fits easily inside the budget,** and the comparison must be made in terms of **span capture**, which is what Thm 11.1 actually needs.

## 18. Span capture is limited per band, under one local conjecture

**Conjecture CCP (capture cost).** Let $\hat s$ be a normalised stabilizer state on a $d$-flat $A$, and let $\tau_1,\dots,\tau_N$ be restrictions to $A$ of terms of a move-free decomposition. So each pair $(\tau_i,\hat s)$ and $(\tau_i,\tau_j)$ is post-R5: relative phases nondegenerate, or corank $\le1$ twisted after accounting for stick-out (route 40 Lemma 33.1). Then
$$\lVert P_{\mathrm{span}\{\tau_i\}}\hat s\rVert^2\ \le\ C\,N^2\,2^{-d}.$$

**Evidence (all Proved elsewhere or trivially).**
- *Full-support pieces on one $s$-flat:* route 40 Prop 36.1, with the coset factor $2^{s-d}$: $\le4N^22^{-d}$. This is **sharp**, since the Kerdock–Fourier dual (route 52) attains $N^22^{-d}$ up to the constant.
- *One coset with bounded codimension $a$ and radical $\rho$:* route 40 Prop 36.2, $\le4N^22^{a+\rho}2^{-d}$.
- *Gershgorin-decoupled pieces:* $\le2N\cdot2^{1-d}$, since a single post-R5 piece overlaps $\hat s$ by $\lvert\langle\hat\tau|\hat s\rangle\rvert^2=2^{\mathrm{rad}-d}\le2^{1-d}$ independently of its dimension.
- *Bounded-dimension or any small-support pieces* (Fibonacci chains, paths): capture $\le$ coverage $\le N2^{D}2^{-d}$ (Cauchy–Schwarz), which is $\le CN^22^{-d}$ for $D=O(1)$.

**Theorem 18.1 (Target T for huge blocks, conditional on CCP).** Assume CCP. Then every move-free, block-coherent decomposition with a huge proper block and $s\ge\max(19\sqrt m,(5\log_2m+\log_2C+10)^2)$ has $r\ge m$. In particular Target T and (SL$_\kappa$) hold, **with or without thick product pieces**.
*Proof.* Suppose $r<m$. Take the threshold $\tau=D_0+\log_2r+\log_2C+4$ in Thm 11.1, with $L=\{d\le\tau\}$ and $H=\{d>\tau\}$.
- $H$ is Gershgorin-decoupled ($\tau>D_0$).
- $L$ covers $\le rM_b(\tau)\le ms/4$ cross edges, since $(\tau+2)^2\le s$.
- The leakage uses span capture: $W=\mathrm{span}\{\hat s_l:l\in L\}\ni f_L$. By route 42's localisation, $\lVert\Pi_W\hat s_k\rVert^2$ is at most the capture of $\hat s_k$ by the $\le r$ pieces $\Pi_{A_k}\hat s_l$, which by CCP is $\le Cr^22^{-d_k}$. Summing over $k\in H$:
$$\sum_{k\in H}Cr^22^{-d_k}\ \le\ Cr^32^{-\tau}=\frac{Cr^3}{4r^2\cdot r\cdot C\cdot16}=2^{-6}.$$
- Steps 5–7 of Thm 4.1 give $r\ge s^2/350\ge m$, a contradiction. $\square$

**Answer to the budget question (Proved, given CCP).** Under CCP a band term of dimension $d_k$ is captured by at most $Cr^22^{-d_k}$, since at most $r$ pieces are available. For any band above $D_0+\log_2r+O(1)$, that is $\ll1/r$ per term. **Such bands cannot be captured at all, whatever the global budget,** because capture needs $N\gtrsim2^{d_k/2}$ pieces for a single term and $2^{d_k/2}>r$ there.
- **One low cluster serving many bands** is exactly what CCP forbids: a cluster of $N$ pieces captures a term of dimension $d$ by $\le CN^22^{-d}$, geometrically less in each higher band.
- **Many correctors at once** (route 64) do not help either. Correctors are just more pieces, and the total number of pieces is capped by $r$, so the ceiling $Cr^22^{-d_k}$ already includes them.

So the ladder of Thm 16.1 is impossible beyond its first $\log_2r+O(1)$ dimensions above $D_0$. With $\tau$ chosen there, Thm 11.1 closes. **(G2) reduces to the single local statement CCP.**

## 19. Where CCP stands

- **Proved cases:** single-coset clusters (full support or bounded codimension), decoupled pieces, bounded-dimension pieces.
- **Open case:** pieces of several different dimensions spread over several cosets of $A$, mutually coupled. This is route 40's remaining regime (its Entry 35 and Part 10) in the $N^2$-normalised form.
- **Plausibility.**
  - By Prop 36.1 the $N^2$ scaling is exactly the capture threshold $N\approx2^{s/2}$ for one coset.
  - Mixing cosets should not help: route 42's coset localisation splits the capture of $\hat s$ over the cosets of any common direction space $W$. By Cauchy–Schwarz, $\sum_c N_c^2\le N^2$, so a family on disjoint cosets obeys CCP if each coset part does.
  - The gap is pieces with **no** common direction space, the non-laminar near-parallel families of route 40 Example 34.1.
  - I did not prove CCP in that case.
- **Coordination with route 21 Part VIII.** Theorem 18.1 does not need route 21's Thm 20.2 caps or any product-piece analysis: it treats all terms above $\tau$ uniformly. If Part VIII proves a cap of the form "capture $\le CN^22^{-d}$" for its product-dominated pieces, that is exactly CCP in their regime.

## Summary 5

1. **The coordinate ladder is cheap (§17, Proved).** The global budget $r-m/2$ cannot rule it out: $O(1)$ lower terms per band suffice for coordinate coverage. The comparison has to be made in span capture.
2. **Everything hinges on one local conjecture.** **Conjecture CCP:** post-R5 pieces capture a $d$-flat state by at most $CN^22^{-d}$. It is sharp (Kerdock–Fourier dual) and proved for single-coset clusters (route 40 Props 36.1–36.2), decoupled pieces and bounded-dimension pieces.
3. **Theorem 18.1 (Proved, conditional on CCP).** With threshold $\tau=D_0+\log_2r+O(1)$, the leakage is $\le Cr^32^{-\tau}\le2^{-6}$. So every move-free, block-coherent decomposition with a huge proper block ($s\ge19\sqrt m$ and $s\ge O(\log^2m)$) has $r\ge m$. That gives Target T and (SL$_\kappa$), **with or without thick products**. Under CCP no low cluster serves more than its own band, and correctors add nothing, since the piece count is capped by $r$.
4. **Net status of (G2).** (G2) is reduced from "thick products + capture ladder" to **CCP for multi-coset, mixed-dimension, non-laminar piece families**, route 40's open regime. The single-coset case is proved, and disjoint cosets combine by Cauchy–Schwarz (Sketch).

**Next step:** prove CCP for multi-coset families. The natural route is route 42's coset localisation over a common direction space, plus an induction on the number of distinct direction spaces, with route 40 Prop 36.1 as the base case.

---

# Part 6: CCP by coset induction. Unification, and the exact gap

(Read: route 40 Parts 14–15, Entries 47–52: the hybrid capture lemma, (L), Thm 48.1, Conj 49.4, Lemma 51.1, Prop 52.1. Route 42 Part 8: Lemma 25.1, **Lemma 26.1** (local hand-off), Prop 26.2.)

## 20. Only polynomial CCP is needed, and it is route 40's 32.2\*\* (Proved)

**Proposition 20.1.** Thm 18.1 holds under the weaker hypothesis
$$\text{(CCP}_{\rm poly})\qquad\lVert P_{\mathrm{span}\{\tau_i\}}\hat s\rVert^2\le C\,N^{K}\,2^{O(A)}\,2^{-d}$$
for any fixed $K$, $C$ and $A=O(\log r)$. *Proof.* Replace $\tau$ by $D_0+(K-1)\log_2r+O(A)+\log_2C+6$. The leakage is then $\le Cr^{K+1}2^{O(A)}2^{-\tau}\le2^{-6}$, and $(\tau+2)^2\le s$ still holds for $s\ge O(\log^2m)$. $\square$

**The chain of implications (each link proved in the cited place).**
$$\text{hub lemma (42, Conj 23.2)}\ \Leftrightarrow\ \text{Conj 49.4 (40)}\ \Rightarrow\ \text{(L) (40)}\ \overset{\text{40, Thm 48.1}}{\Longrightarrow}\ \text{32.2}^{\ast\ast}\equiv\text{CCP}_{\rm poly}\ \overset{\text{Prop 20.1}}{\Longrightarrow}\ \text{(G2)/Target T}.$$
The equivalence on the left is route 40 Entry 52 "up to polynomial factors"; that entry is a Sketch. So **(G2), (PC) and the $\tfrac23n$ programme are all gated by the same core statement**: coherent contributions of pieces meeting a coset non-parallel are Kraft-bounded (squared), not Gershgorin-bounded. Route 21's beyond-$n/2$ bound and route 23's $\tfrac23$ bound now wait on one lemma.

## 21. The induction, done with the local hand-off

Set-up: pieces $\tau_j$ ($j\le N$) of dimensions $m_j$ inside a $d$-flat $X$ with target $\hat e$, post-R5. Fix a direction space $W\subseteq L_X$ of dimension $w=d-A'$. Following route 40 Lemma 51.1, split pieces into **parallel** ($W\subseteq L_j$: they contain full $W$-cosets) and **transverse** (the rest).

**Lemma 21.1 (Proved; route 42 Lemma 26.1 as bookkeeping).** Let $\mathcal P$ be the parallel pieces and $\mathcal T$ the transverse ones. Then
$$\mathrm{cap}_X(\mathcal P\cup\mathcal T)\ \le\ \mathrm{cap}_X(\mathcal P)+\frac{\lVert P_{\mathcal P}^{\perp}\text{-residual of }\hat e\text{ against }\mathcal T\rVert^2}{\lambda^+_{\min}(\mathrm{Gram}(P^\perp_{\mathcal P}\tau_{\mathcal T}))},$$
and $\lVert P_{\mathcal P}S_{\mathcal T}\rVert^2\le\max_x\sum_{j\in\mathcal T,\ x\in B_j}\mathrm{cov}_j(U_{\mathcal P})$.
*Proof.* Route 40's hybrid lemma 47.1 with $V=\mathrm{span}\,\mathcal P$. Route 42's Lemma 26.1 bounds the coupling (Schur test on $RR^\ast$). $\square$

**The parallel part: the mass factor is automatic (Proved, M=0 case of route 40 Prop 52.1, now with a full proof).**

**Proposition 21.2.** Suppose all pieces in $\mathcal P$ and the target contain full $W$-cosets. Write $X=Y\times Z$ with $Z$ the $W$-coordinates, and write each stabilizer phase as $Q(y,z)=Q^{Y}(y)+y^{\mathsf T}Mz+Q^{Z}(z)+\text{linear}$. Assume every piece has the **same** cross matrix as the target ($M_j=M_e$), i.e. no relative $y$–$z$ coupling. Then
$$\mathrm{cap}_X(\mathcal P)\ \le\ 2\,n_Y\,2^{1-A'}\,\max_\alpha\mathrm{cap}_Z(\alpha),\qquad A'\ge2\log_2(4N),$$
where $n_Y$ is the number of distinct $Y$-factors $\alpha$ and $\mathrm{cap}_Z(\alpha)$ is the capture of the target's $Z$-factor (normalised on the $w$-flat) by the $Z$-factors of the pieces with $Y$-factor $\alpha$.
*Proof.* With $M_j=M_e$, every piece and the target factor as (phase on $Y$) $\otimes$ (phase on $Z$), after multiplying all of them by the common $(-1)^{y^{\mathsf T}M_ez}$ (a diagonal Clifford). The overlap with the target factorises as $\langle\alpha_j|a\rangle\langle\beta_j|b\rangle$, with $\lvert\langle\alpha_j|a\rangle\rvert^2=2^{\mathrm{rad}-A'}$ by the Gauss sum on $Y$. A relative $Y$-phase with radical $A'$ (trivial) means piece and target share every $X$-stabilizer along $Y$ with equal signs, which R5 forbids for non-orthogonal pairs. So each factor overlap is $\le2^{1-A'}$ for the $Y$ part. Grouping pieces by their $Y$-factor $\alpha$: pieces with orthogonal $Y$-factors decouple exactly, and pieces with non-orthogonal distinct $Y$-factors have $Y$-overlap $\le2^{-(A'-1)/2}$, which is Gershgorin-small once $A'\ge2\log_2(4N)$. The capture is then $\le2\sum_\alpha2^{1-A'}\cdot\mathrm{cap}_Z(\text{pieces with factor }\alpha)$. Each $Z$-capture is bounded by the coset problem of dimension $w$. $\square$

This is the **additive** step: the parallel family loses no $2^{A'}$, it gains it. The price is a factor equal to the number $n_Y\le N$ of distinct $Y$-factors: in normalised form, $2^d\Phi(d)\le2n_Y\cdot2^w\Phi(w)$. So:
- if the induction on the number of distinct direction spaces has $\ell$ levels, then $\Phi(d)\le(2N)^\ell\cdot\mathrm{base}\cdot2^{-d}$;
- this is **polynomial for $\ell=O(1)$ levels** (boundedly many distinct direction spaces);
- it is **not** polynomial for $\ell\approx d/A'$, where it gives only $N^{O(d/\log N)}2^{-d}$.

**Proved for $M_j=M_e$ and $O(1)$ levels; constants Sketch.** I do not see how route 42's local hand-off would replace $n_Y$ by a local multiplicity. The factor comes from Bessel over distinct $Y$-factors, not from coverage.

## 22. Where the induction stops (the gap, in the three languages)

1. **Relative coupling $M_j\ne M_e$.** Then the restriction of a parallel piece to the coset $y$ is its $Z$-factor modulated by the character $Z^{(M_j+M_e)^{\mathsf T}y}$, which depends on the coset. A coherent capturing vector must work in all cosets with coset-dependent Pauli twists. The capture becomes $\lvert\sum_y\sum_jc_j\,g_j(y)\rvert^2$ over $\sum_y\lVert\sum_jc_j\,\beta_j^{(y)}\rVert^2$. The additive (Kraft) bound would follow from a Parseval identity **if** the maps $y\mapsto(M_j+M_e)^{\mathsf T}y$ had pairwise "independent" images for different $j$. That is exactly route 40's "coherent contributions are Kraft-bounded". I cannot prove it: pieces sharing a common image subspace can conspire.
2. **Transverse pieces.** Lemma 21.1 hands them off only when their coverage of the parallel supports is small (route 42 Prop 26.2). Otherwise they form chains of heavy near-duplicates, which route 42's Conj 27.1 handles for bounded branching only.
3. **Unbounded local multiplicity** ($q\Delta\to\infty$): route 42's hub regime, where both Lemma 26.1 and Prop 21.2 lose polynomial factors per level.

These are the same obstruction: many pieces meeting one coset or point coherently, route 42's hubs. **I did not close it.**

## Summary 6

1. **Unification (Prop 20.1, Proved).** Thm 18.1 needs only polynomial CCP, and polynomial CCP is route 40's 32.2\*\*. With route 40 Thm 48.1, the chain hub lemma $\Leftrightarrow$ Conj 49.4 $\Rightarrow$ (L) $\Rightarrow$ 32.2\*\* $\Rightarrow$ (G2)/Target T. So the beyond-$n/2$ bound (route 21) and the $\tfrac23n$ programme (routes 23/40/42) are gated by **one** lemma. The left equivalence is only a Sketch (route 40 Entry 52).
2. **Coset induction, parallel untwisted case (Prop 21.2, Proved; constants Sketch).** Parallel pieces with the same $y$–$z$ coupling as the target factor as tensor products. Post-R5 kills the aligned $Y$-factor, so each level **gains** the mass factor $2^{-A'}$ instead of losing it. Each level costs a factor (number of distinct $Y$-factors) $\le2N$, so the recursion closes polynomially only for boundedly many distinct direction spaces.
3. **The gap (§22).** Relative coupling ($M_j\ne M_e$) turns coset restrictions into coset-dependent Pauli twists. Additivity then needs a Parseval-type independence of the twist maps across pieces, i.e. **Kraft-bounded coherent contributions**, route 40's single unproved core and route 42's hub lemma. Transverse heavy chains with unbounded branching, and unbounded local multiplicity, are the same obstruction.

**Status:** CCP for multi-coset families is **not proved**. It is proved for single cosets (route 40), for parallel untwisted families with boundedly many distinct direction spaces (here), for decoupled and bounded-dimension families. The remaining case is the hub/Kraft core shared with routes 40 and 42.

---

# Part 7: the target frame, the twisted case, and route 76's weakening

(Read: route 40 Part 16, Entries 53–57: Lemma 53.1 target frame, CCP$^\sharp$, Thm 54.2 scale reduction, Cor 54.3 spike threshold $w_0(N)$, Prop 55.1 Chevalley–Warning, Thm 56.1 bit-product Kraft bound, Conj 57.1.)

## 23. Route 76's weakening of $\Lambda$ is valid (Proved)

**Proposition 23.1.** Theorem 11.1 (and its threshold versions, Thms 16.1, 18.1) remain true with the hypothesis $\Lambda\le2^{-6}$ replaced by
$$\Lambda_{\max}:=\max_x\sum_{k\in H,\ x\in A_k}\lvert A_k\cap U_L\rvert\,2^{-d_k}\ \le\ 2^{-6}.$$
*Proof.* Step 5 of Thm 4.1 used Cauchy–Schwarz, $\lVert\Pi_Wf_H\rVert^2\le\lVert c_H\rVert^2\sum_k\lVert\Pi_W\hat s_k\rVert^2$. Replace it by the operator norm, $\lVert\Pi_Wf_H\rVert\le\lVert\Pi_WS_H\rVert\,\lVert c_H\rVert$, where $S_H$ has columns $\hat s_k$.
- $W=\mathrm{span}\{\hat s_l:l\in L\}\subseteq\ell^2(U_L)$, so $\Pi_W\preceq\Pi_{U_L}$ and $\lVert\Pi_WS_H\rVert^2\le\lVert RR^\ast\rVert$ with $R=\Pi_{U_L}S_H$.
- Route 42 Lemma 26.1's Schur test: $\lVert RR^\ast\rVert\le\max_{x\in U_L}\sum_y\lvert(RR^\ast)_{xy}\rvert\le\max_x\sum_{k\ni x}\lvert\hat s_k(x)\rvert\sum_{y\in A_k\cap U_L}\lvert\hat s_k(y)\rvert=\Lambda_{\max}$.
- Then $\tfrac12\lVert c_H\rVert^2\le\lVert f_H\rVert^2\le\lVert\psi\rVert^2+\Lambda_{\max}\lVert c_H\rVert^2$, so $\lVert c_H\rVert^2\le\lVert\psi\rVert^2/(\tfrac12-2^{-6})$.
- Steps 6–7 are unchanged. $\square$

$\Lambda_{\max}\le\Lambda$ always, and it can be smaller by a factor up to $\lvert H\rvert$ when the high terms' intersections with $U_L$ are spread over different points. So Cor 11.2's band obstruction sharpens: a counterexample needs one **point** $x$ at which band terms through $x$ have summed coverage fractions $>2^{-7}$, i.e. a hub in route 42's sense.

## 24. Prop 21.2 in the target frame: the Bessel factor disappears

**24.1 The coset induction is superseded (Proved).** Route 40's Thm 54.2 (random restriction through the target point, in the target frame) is a dimension induction that applies to **every** family of near-full-support stabilizer states. It gains the full mass factor, $\Phi_d(N)\le2^{w_0(N)+1-d}$, and needs no parallel/transverse split, no common direction space and no untwisting. So my Part 6 induction and its per-level factor $2n_Y$ are unnecessary: **CCP reduces to the spike threshold $w_0(N)=O(\log N)$ (route 40 Conj 57.1) in one step**. By Lemma 53.1 each twisted piece is, in the target frame, just another stabilizer state flat on a flat of codimension $\le1$, so the twist costs nothing **per piece**. What twists affect is only the **joint** structure that the spike threshold is about.

**24.2 Product families obey polynomial CCP, with no Bessel factor (Proved).** Let $X=Y\times Z$ with target $\hat e=a\otimes b$. Let every piece be a product $\alpha\otimes\beta$ with $\alpha$ from a set $F_Y$ of $N_Y$ distinct $Y$-factors and $\beta$ from a set $F_Z$ of $N_Z$ distinct $Z$-factors. Suppose $F_Y$ satisfies CCP relative to $a$ (constant $C$) and $F_Z$ relative to $b$. Then
$$\mathrm{cap}\ \le\ C^2N_Y^2N_Z^2\,2^{-d}\ \le\ C^2N^4\,2^{-d}.$$
*Proof.* The span lies in $V_Y\otimes V_Z$, and the projection onto a tensor product of subspaces is $P_{V_Y}\otimes P_{V_Z}$. So the capture is $\le\lVert P_{V_Y}a\rVert^2\lVert P_{V_Z}b\rVert^2$. The factor families inherit post-R5: the relative radical of $\alpha\otimes\beta$ against $a\otimes b$ is $\mathrm{rad}_Y+\mathrm{rad}_Z\le1$, so each is $\le1$. $\square$

This is Prop 21.2's untwisted parallel case with a polynomial bound $N^4$ and no dependence on the number of levels. For iterated products the exponent doubles per level, so it is polynomial only for $O(1)$ nested levels. For product families with CCP-type factors it is harmless, since Prop 20.1 needs only a polynomial.

**24.3 A common twist costs one factor (Proved).** Suppose instead all pieces carry the same relative coupling $M'\ne0$: after a diagonal Clifford the pieces are products and the target is $g=\sum_ya(y)\lvert y\rangle\otimes Z^{M'^{\mathsf T}y}b$. Then
$$\mathrm{cap}\ \le\ \min\big(CN_Z^22^{-w_Z},\ CN_Y^22^{-w_Y}\big).$$
*Proof.*
- First, $\lVert(P_{V_Y}\otimes P_{V_Z})g\rVert^2\le\lVert(I\otimes P_{V_Z})g\rVert^2=\sum_y\lvert a(y)\rvert^2\lVert P_{V_Z}Z^{M'^{\mathsf T}y}b\rVert^2$.
- $Z$-twisting the target changes only the linear parts of the relative phases, not their radicals, so every twisted target still satisfies the CCP hypothesis with the same pieces.
- Symmetrically on $Y$. $\square$

So a common twist loses exactly the smaller of the two mass factors, $2^{-\min(w_Y,w_Z)}$. Recovering it needs the pieces to be incoherent across the twisted copies $Z^{M'^{\mathsf T}y}b$. That is the Parseval/Kraft statement again: a spike-threshold question for the family $\{\alpha\otimes\beta\}$ against a non-product target. Different twists $M'_j$ for different pieces break the tensor structure entirely and reduce straight to Conj 57.1.

## 25. Where the hard case of Conj 57.1 lives (Proved)

**Lemma 25.1 (bounded pairwise corank).** Let $N$ stabilizer states on $\mathbb F_2^w$, with supports of codimension $\le\rho_0$, have pairwise relative Hessians (on their common support) of corank $\le c$. Then $w_0(N)\le2\log_2N+c+\rho_0+O(1)$.
*Proof.* In the target frame (a Clifford, so overlaps are preserved) the pairwise overlaps are $\le2^{-(w-c-2\rho_0)/2}$ by the Gauss sum. The overlaps with $e_0$ satisfy $\lvert t_i(0)\rvert^2\le2^{\rho_0-w}$ (Lemma 53.1).
- If $N2^{-(w-c-2\rho_0)/2}\le\tfrac12$, Gershgorin gives $\lambda_{\min}\ge\tfrac12$ and $\mathrm{cap}\le2N2^{\rho_0-w}$, which is $<\tfrac12$ once $w>\log_2N+\rho_0+2$.
- So a spike forces $N>\tfrac122^{(w-c-2\rho_0)/2}$. $\square$

This recovers route 40 Props 36.1–36.2 in the target frame, where the parallel/non-parallel distinction is gone. **So Conj 57.1 can fail only for families with unbounded pairwise corank:** pieces whose relative phases are nearly degenerate pairwise, i.e. phase-close, while jointly spanning a large quadratic space. In route 40's Prop 55.1 language this is small $\lambda$ with large $h$. In route 42's language it is non-laminar near-parallel clusters.
- The Kerdock–Fourier dual is the extreme with $c=0$ and $N=2^{w/2}$, where the lemma is sharp.
- The bit-product family (route 40 Thm 56.1) has pairwise corank up to $w-2$ yet obeys $N^2$: so large corank alone does not break CCP, and the product structure is what saves it there.

**What remains, precisely.** Conj 57.1 for families with unbounded pairwise corank that are not products, e.g. non-down-closed bit families (route 40 Conj 56.2) and mixtures of twists (§24.3). My three reductions (target frame, product lemma, bounded corank) cover everything else. I could not prove the averaged Chevalley–Warning / Christoffel inequality that the remaining case needs.

## Summary 7

1. **Route 76's weakening is valid (Prop 23.1, Proved).** Replacing Cauchy–Schwarz by the operator norm plus route 42's Schur test, Thm 11.1 needs only $\Lambda_{\max}=\max_x\sum_{k\ni x}\lvert A_k\cap U_L\rvert2^{-d_k}\le2^{-6}$. A counterexample then needs a single **hub point** at which band terms' coverage fractions sum to $>2^{-7}$.
2. **Target frame supersedes my coset induction (§24.1).** Route 40's Thm 54.2 does the dimension induction for any family, with the full mass factor. The twisted/untwisted distinction is harmless per piece (Lemma 53.1). CCP $\iff w_0(N)=O(\log N)$ in one step. The per-level factor $2n_Y$ of Part 6 is gone.
3. **Product families (§24.2, Proved).** If the $Y$- and $Z$-factor families satisfy CCP, any product family satisfies polynomial CCP, $\mathrm{cap}\le C^2N^42^{-d}$, with no Bessel factor. That suffices for Prop 20.1. With a **common twist** (§24.3, Proved), capture is $\le\min(CN_Z^22^{-w_Z},CN_Y^22^{-w_Y})$: exactly one mass factor is lost, and recovering it is a Parseval/Kraft question.
4. **Bounded pairwise corank (Lemma 25.1, Proved).** $w_0(N)\le2\log_2N+c+\rho_0+O(1)$. So Conj 57.1, and with it CCP, (G2), the hub lemma and (L), can fail only for **non-product families with unbounded pairwise corank**. That is Kerdock-type phase diversity on a near-common support (route 40's "small $\lambda$, large $h$"), plus twist mixtures.

**Status.** Not closed. The single open statement shared by routes 40, 42 and 66 is now: an averaged Chevalley–Warning / Christoffel inequality for non-product, phase-close families. The known extremal cases are Kerdock (tight) and bit-products (tight via Kraft).

---

# Part 8: the unbounded-corank, non-product case of Conj 57.1

(Checked: route 40's file ends at Summary 16; Part 17 is not there yet, so there is nothing to coordinate with beyond Entries 53–57.)

Setting: target frame (route 40 Lemma 53.1). Pieces $t_1,\dots,t_N$ are stabilizer states on $\mathbb F_2^w$ with supports of codimension $\le\rho_0\le1$, target $e_0$. For a pair, $c_{ij}$ is the corank of the relative Hessian (alternating form) on the common support. The **$c$-close graph** $\Gamma_c$ joins $i,j$ when $c_{ij}>c$.

## 26. Idea (a): bounded close-clusters are harmless (Proved)

**Proposition 26.1.** Suppose every connected component of $\Gamma_c$ has $\le k$ vertices, and the family is linearly independent and post-R5 (non-orthogonal pairs pure-$Z$). Then
$$w_0(N)\ \le\ 2\log_2N+c+2\rho_0+2\log_2\frac2{f(k)}+O(1),$$
where $f(k)=\tfrac1{4e}2^{-kT_k}$ is route 42 Lemma 25.1's dimension-free conditioning constant for $k$ independent states.
*Proof.* Write $G=D+E$, with $D$ the block-diagonal part over components of $\Gamma_c$ and $E$ the rest.
- **Blocks.** Each block is a Gram matrix of $\le k$ independent states with pure-$Z$ non-orthogonal pairs, so $\lambda_{\min}(D)\ge f(k)$ by route 42 Lemma 25.1. That lemma is dimension-free, so no bound on the members' dimensions is needed.
- **Off-block.** Entries of $E$ join pairs with corank $\le c$, so $\lvert E_{ij}\rvert\le2^{-(w-c-2\rho_0)/2}$, and $\lVert E\rVert\le N2^{-(w-c-2\rho_0)/2}$. When this is $\le f(k)/2$, $\lambda_{\min}(G)\ge f(k)/2$.
- **Capture.** Then $\mathrm{cap}\le\frac2{f(k)}\sum_i\lvert t_i(0)\rvert^2\le\frac{2N2^{\rho_0-w}}{f(k)}<\tfrac12$ for $w>\log_2N+\rho_0+\log_2(8/f(k))$.
- So a spike forces $\lVert E\rVert>f(k)/2$, i.e. $w<2\log_2N+c+2\rho_0+2\log_2(2/f(k))$. $\square$

**Reading.** Lemma 25.1 is the case $k=1$. Kerdock sets have $\Gamma_c=\emptyset$ for every $c\ge0$ (pairwise full rank), so they sit on the Gershgorin side, as the coordinator expected. **A counterexample to Conj 57.1 therefore needs a connected $c$-close cluster of unbounded size for every fixed $c$.** Bit-product families are exactly of this type: $S,T$ are close iff $\lvert S\triangle T\rvert$ is small, so $\Gamma_c$ is a Hamming-ball graph with one giant component. There route 40's product structure (Thm 56.1) saves the bound, not conditioning.

## 27. Idea (b): what large close clusters look like

**27.1 "Close $\Rightarrow$ product" is false as stated (Proved).** In the target frame fix $v\ne0$ and take the **star family**
$$t_a(x)=2^{-w/2}(-1)^{(v\cdot x)(a\cdot x)},\qquad a\in A\subseteq\mathbb F_2^w .$$
- Each $t_a$ is a full-support stabilizer state. The relative Hessians are $(a-a')\wedge v$, of rank $\le2$, so every pair is close: corank $\ge w-2$, and $\Gamma_c$ is complete for $c<w-2$.
- There is no product structure in general: $A$ can be any set, of size up to $2^w$.
- Yet
$$\mathrm{cap}\big(\mathrm{span}\{t_a\}\big)\ \le\ 2^{1-w}\quad\text{for every }A .$$
  Every $t_a$ equals $2^{-w/2}$ on the hyperplane $H=\{v\cdot x=0\}\ni0$. So a vector $u$ in the span satisfies $u\vert_H=\alpha\,2^{-w/2}\mathbf 1_H$, whence $\lvert u(0)\rvert^2\le\lVert u\vert_H\rVert^2/\lvert H\rvert\le2^{1-w}\lVert u\rVert^2$.

So large close clusters need not be products. The star is harmless for a different reason: **agreement on a large subspace through the target point.**

**Lemma 27.2 (agreement lemma; Proved).** If there is a subspace $H\ni0$ of dimension $h$ and a vector $g$ on $H$ with $\lvert g(0)\rvert^2\le\beta\lVert g\rVert^2$ such that every piece restricts to a multiple of $g$ on $H$, then $\mathrm{cap}\le\beta$. For flat $g$ this gives $\beta=2^{-h}$.
*Proof.* As above: $u\vert_H\in\mathbb Cg$, and $\lVert u\rVert\ge\lVert u\vert_H\rVert$. $\square$

In relative-phase terms, the hypothesis says that all pairwise relative phases are constant on $H$. That forces $H$ to be isotropic for every relative Hessian, so every pair has corank $\ge2h-w$. Agreement is thus an extreme form of closeness.

**27.3 The two mechanisms and a conjecture.** The two known kinds of harmless large close clusters are:
- (i) **agreement** on a big subspace through $0$ (stars; Lemma 27.2): capture $\le2^{-h}$, independent of $N$;
- (ii) **product/Kraft** structure (bit-products; route 40 Thm 56.1): capture $\le N^22^{-w}$.

Bit-products do not agree on any big subspace through $0$: $y_j(x)=1$ only at $(0,0)$ in each pair. Stars are not products. So a Freiman-type structure theorem for idea (b) would have to be of the form

> **Conjecture 27.4 (close-cluster dichotomy).** Every connected $c$-close cluster of size $n$ decomposes, after removing $O(\mathrm{poly}(n)2^{c})$ pieces, into boundedly many sub-families, each either agreeing on a subspace through $0$ of dimension $\ge w-O(\log n+c)$, or a product (in some splitting of coordinates) of families with smaller spike thresholds.

With Prop 26.1 for the cross-cluster part and Lemma 27.2 plus §24.2 inside clusters, Conj 27.4 would give $w_0(N)=O(\log N)$. I have no proof. The step from "pairwise small rank distance" to structure fails even for linear algebra over $\mathbb F_2$: sets of alternating forms with all pairwise differences of rank $\le s$ include stars $\{a\wedge v\}$, block sums $\{\sum_{j\in S}e_{2j-1}\wedge e_{2j}:\lvert S\rvert\le s/2\}$, and mixtures of these. Any structure theorem must allow both.

## 28. Idea (c): mixtures of twists

Setting of §24.3: pieces $D_{M'_q}(\alpha\otimes\beta)$ in $p$ twist groups $q=1,\dots,p$, where $D_M=(-1)^{y^{\mathsf T}Mz}$.

**Proposition 28.1 (Proved).** Suppose each twist group is internally Gershgorin-decoupled or of bounded size $\le k$, and the twist differences satisfy $\mathrm{rank}(M'_q-M'_{q'})\ge c'$ for all $q\ne q'$. Then cross-group pairs have relative Hessian of rank $\ge c'$. So the only $(w-c')$-close pairs are inside groups, and a spike on $\mathbb F_2^w$ forces
$$c'\ \le\ 2\log_2N+O_k(1).$$
In words: **twist groups whose twists differ in rank by more than $2\log_2N+O(1)$ cannot combine into a spike.**
*Proof.* The relative Hessian of two pieces from different groups has the $Y\times Z$ block $M'_q-M'_{q'}$, and a matrix has rank at least that of any submatrix. So cross-group overlaps are $\le2^{-(c'-2\rho_0)/2}$. Run the proof of Prop 26.1 with off-block norm $\le N2^{-(c'-2\rho_0)/2}$, and with block conditioning $\ge\tfrac12$ (decoupled) or $\ge f(k)$ (bounded). A spike needs the off-block norm to exceed half the block conditioning. $\square$

**What remains in (c).** Groups that are internally ill-conditioned and large (product families with a common twist, §24.3). The hybrid lemma (route 40, 47.1) would split off one group as $V$, but it then needs the conditioning of the other groups projected off $V$, which is uncontrolled. For **twists close to each other** (small-rank differences), the groups merge into one close cluster and we are back in §27. So (c) reduces to (b) plus a block-conditioning statement for far-twisted, internally ill-conditioned product groups. I did not prove the latter.

## Summary 8

1. **Idea (a), bounded close-clusters (Prop 26.1, Proved).** If every component of the corank-$c$ close graph has $\le k$ pieces, then $w_0(N)\le2\log_2N+c+O_k(1)$. This combines route 42's dimension-free bounded-size conditioning (its Lemma 25.1) with Gershgorin across components. Kerdock has an empty close graph and bit-products have a giant component. **A counterexample to Conj 57.1 needs, for every $c$, a close cluster of unbounded size.**
2. **Idea (b), the structure of close clusters (§27).**
   - "Close $\Rightarrow$ product" is false. The star family $t_a=(-1)^{(v\cdot x)(a\cdot x)}$ has all pairs of corank $\ge w-2$ and no product structure, **yet capture $\le2^{1-w}$ for any size**, because all pieces agree on the hyperplane $v^\perp\ni0$.
   - General **agreement lemma** (Lemma 27.2, Proved): agreement on a subspace $H\ni0$ gives capture $\le2^{-\dim H}$.
   - The two harmless mechanisms, agreement and product/Kraft, are genuinely different. So the needed Freiman-type statement is a **dichotomy** (Conj 27.4): large close clusters are, up to polynomially many exceptions, agreement families or products. I could not prove it, and any proof must accommodate both stars and block sums among rank-bounded sets of alternating forms.
3. **Idea (c), twist mixtures (Prop 28.1, Proved in the far-twist case).** If the groups are bounded or internally decoupled, a spike needs two twists whose difference has rank $\le2\log_2N+O(1)$. So far-twisted groups cannot combine. Close twists merge into §27. Internally ill-conditioned, far-twisted groups need an unproved block-conditioning statement.

**Net status of Conj 57.1** (and hence CCP, (G2), the hub lemma, (L)):
- proved when close clusters are bounded (Prop 26.1);
- proved for agreement families (Lemma 27.2), for products of CCP families (§24.2), and for bit-products (route 40);
- open for large close clusters that are neither. The precise missing statement is the close-cluster dichotomy, Conj 27.4.
