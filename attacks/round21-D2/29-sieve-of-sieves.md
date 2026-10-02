# Route 29 (round 21): the adversary, i.e. trying to build a "sieve of sieves"

Pure reasoning, no computation; every identity checked by hand below. Labels: **Proved / Sketch / Conjecture / False**. (`22-efficiency.md` was not present when I started, so there may be overlap with route 22 on small tiles; I stay with the hierarchical question.)

## Plan

1. The naive iteration: is the sieve junk $J_1$ cheaper than $D^n_2$? (No: circular.)
2. The crux: flats $F=x_0+U$ on which weight mod 8 is a stabilizer phase. A complete answer via finite differences.
3. Consequence for hierarchical constructions, and what an adversary could still do.

## 1. The naive iteration is circular (Proved)

Let $\mathrm{sv}_n=\tfrac12(\mathbf 1_{V_n}-(-1)^{e_2}\mathbf 1_{V_n})=\mathbf 1[w\equiv2\ (4)]$ on $V_n=V_{\rm even}(n)$, so $D^n_2=\mathrm{sv}_n-J_1$ with $J_1=\sum_{k\ge1}D^n_{4k+2}$. Then:
- $\chi(J_1)\le\chi(D^n_2)+2$ and $\chi(D^n_2)\le\chi(J_1)+2$, trivially from the identity.
- For $n\equiv0\ (4)$ the complement Clifford $X^{1^n}$ ($w\mapsto n-w$) maps $J_1$ to $\mathrm{sv}_n-D^n_{n-2}$, and $D^n_{n-2}=X^{1^n}D^n_2$. For other $n$ the same holds up to boundary layers.

So **$\chi(J_1)=\chi(D^n_2)\pm2$**: the junk of the global sieve is exactly as hard as the target, and any recursion "sieve, then cancel junk by sieves" has the trivial fixed point. The same holds for the sieve on any $V_{\rm even}(S)$ used as a tile: its junk $J(S)$ satisfies $\chi(J(S))=\chi(D^{\lvert S\rvert}_2)\pm2$. So a tile's efficiency after junk correction is at most the efficiency of $D^{\lvert S\rvert}_2$ itself, plus merge bonuses. **Gains can only come from merging junk across tiles** (the tile16 mechanism), never from iterating one sieve.

## 2. The crux: where is weight mod 8 a stabilizer phase? (Proved)

Write $W(y)=\sum_iy_i\in\mathbb Z$ for the integer weight, and let $\Delta_u f(y)=f(y+u)-f(y)$ (XOR inside, integer difference outside).

**Lemma 2.1 (finite differences of the weight).** For $u,v,w\in\mathbb F_2^n$ and any base point $y$:
$$\Delta_u\Delta_vW(y)=2\big(n_1-n_0\big),\qquad\Delta_u\Delta_v\Delta_wW(y)=4\big(m_0-m_1\big),$$
where $n_b=\#\{i\in u\wedge v:y_i=b\}$ and $m_b=\#\{i\in u\wedge v\wedge w:y_i=b\}$.

*Proof.* $W$ is a sum over coordinates, so compute one coordinate $i$. Its bit is $y_i\oplus(\epsilon\cdot(u_i,v_i,w_i))$. A coordinate contributes to $\Delta_u\Delta_v$ only if $u_i=v_i=1$. Then the four values at $\epsilon=00,10,01,11$ are $y_i,\bar y_i,\bar y_i,y_i$, so the second difference is $2y_i-2\bar y_i=\pm2$ ($+2$ if $y_i=1$). For the third difference only $u_i=v_i=w_i=1$ contributes, and the signed sum $\sum_\epsilon(-1)^{3-\lvert\epsilon\rvert}(y_i\oplus\lvert\epsilon\rvert)$ equals $+4$ if $y_i=0$ (odd $\lvert\epsilon\rvert$: $3+1$ terms, all $+$) and $-4$ if $y_i=1$. $\square$

**Lemma 2.2 (stabilizer exponents).** If $\Phi=\ell+2Q$ is a stabilizer phase exponent on a flat (Fact 1 of `01`), then every $\Delta_u\Delta_v\Phi$ is even and every $\Delta_u\Delta_v\Delta_w\Phi\equiv0\pmod4$.

*Proof.* $2Q$: the second difference of a quadratic is its bilinear form, times $2$; the third difference is $2\cdot0$. $\ell$: the $0/1$ lift of an affine function satisfies $\mathrm{lift}(a\oplus b)=a+b-2ab$, so its second difference is $-2\,(\cdot)$ and its third difference is $0\bmod4$. $\square$

**Erratum (route 33 referee).** The "if" direction below is **False**. $U=\mathrm{span}\{1234,1256,1357\}$ is self-orthogonal, but $\omega^W=\mathbf 1_U-2\delta_0$ on it. The correct criterion is: $\lvert u\wedge v\rvert$ and $\lvert u\wedge v\wedge w\rvert$ even for all $u,v,w\in U$. The "only if" direction, Cor 2.4 and everything downstream are unaffected. See `33-referee-phase2.md` §3.

**Theorem 2.3 (mod-8 weight characters).** Let $F=x_0+U\subseteq V_{\rm even}$ or $V_{\rm odd}$ be a flat and $\omega=e^{i\pi/4}$. Then $x\mapsto\omega^{W(x)}$ is a stabilizer phase on $F$, i.e. $\omega^{W(x)}=\lambda i^{\Phi(x)}$ with $\Phi$ a stabilizer exponent, **iff $U$ is self-orthogonal** ($\lvert u\wedge v\rvert$ even for all $u,v\in U$; then all weights in $U$ are even).
- *Necessity.* We need $\Phi=(W-W(x_0))/2$ modulo constants. By Lemma 2.1 $\Delta_u\Delta_v\Phi=n_1-n_0\equiv\lvert u\wedge v\rvert\pmod2$, and Lemma 2.2 needs this even.
- *Sufficiency.* For self-orthogonal $U$, $\Phi(x_0+u)=\big(W(x_0)+W(u)-2\lvert x_0\wedge u\rvert\big)/2-W(x_0)/2$. Here $W(u)/2$ is a $\mathbb Z_4$-quadratic form ($W(u+u')/2=W(u)/2+W(u')/2-\lvert u\wedge u'\rvert$, with $\lvert u\wedge u'\rvert$ even), and $\lvert x_0\wedge u\rvert=\sum_{i\in x_0}\mathrm{lift}(u_i)$ is a sum of lifted linear functionals. Both are stabilizer exponents. $\square$

**Corollary 2.4 (the edge graphs that allow mod-8 characters).** If $U$ is self-orthogonal, the edge graph of $F=x_0+U$ is either a **matching** (of any size) or a **subgraph of a 4-cycle**. In particular it has no vertex of degree $\ge3$, and no path of length 2 outside a $C_4$.

*Proof.* Two edges $p,q\in F$ give $p+q\in U$.
- *Two edges share a vertex, $ab,ac\in F$.* Then $bc\in U$. For any further edge $q\in F$, $q+ab\in U$ must meet $bc$ evenly. Since $(q\triangle\{a,b\})\cap\{b,c\}=(q\cap\{b,c\})\triangle\{b\}$, $q$ contains exactly one of $b,c$. If some $q=bd$ exists, then $ad=ab+bd\in U$, and symmetrically every edge contains exactly one of $a,d$. So $q\subseteq\{a,b,c,d\}$, and the edges lie in the 4-cycle $a b d c$. (Check: $F=ab+\mathrm{span}\{bc,ad\}=\{ab,ac,bd,cd\}$, $U=\{0,bc,ad,abcd\}$, overlaps $0,2,2$: self-orthogonal ✓.)
- *No two edges share a vertex.* Then the edges form a matching. This does occur for any size $k$: $F=ab+\mathrm{span}\{ab+p_i\}$ with $p_i$ disjoint edges. The generators have weight 4 and pairwise overlap $\{a,b\}$ of size 2, and the edges of $F$ are exactly $ab,p_1,\dots,p_{k-1}$. In coordinates $y$, $F\cap\Lambda_2=\{0,e_1,\dots,e_{k-1}\}$, a $W_k$-configuration.
- Mixed configurations fail: an edge $ef$ disjoint from a $P_3$ $ab,ac$ violates "exactly one of $b,c$". $\square$

**Interpretation (Proved).** A single stabilizer phase can see weight mod 8 only on flats whose edge graph is a matching or lies in a $C_4$. On such flats the edges form a $W$-configuration (rank $\lceil k/2\rceil$ for $k$ edges) or a single plane, so mod-8 selection buys nothing there. On every flat whose edge graph contains a vertex of degree $\ge3$, or a path of length 2 not inside a $C_4$, stabilizer phases see weight only mod 4. This is the mod-4 wall of round 15, now localised to arbitrary flats: **no single term can distinguish weight 2 from weight 6 on a flat whose edge graph has a vertex of degree $\ge3$.**

(Precise form: on such a flat, any stabilizer phase $i^\Phi$ has all $\Delta_u\Delta_v\Phi$ even, while the mod-8 character needs $\Delta_u\Delta_v\Phi$ odd for some $u,v\in U$ with odd overlap. Separation mod 8 therefore requires sums of $\ge2$ terms, i.e. genuine multi-term cancellation.)

## 3. Consequences for the adversary

**Proposition 3.1 (the hierarchy cannot be driven by mod-8 characters; Proved).** Consider a "sieve of sieves" in which each level selects weight modulo $2^{k+2}$ on a flat by combining phase characters on a common support. Beyond level 1 it is useless. Level 2 needs $\omega^{W}$ on the flat, which by Cor. 2.4 forces the flat's edges to be a matching or a sub-$C_4$. There the edge indicator is already a $W$-configuration or a plane, of rank $\ge$ (edges)$/2$ resp. $1$. So a level-2 flat contributes at most $2$ edges per term (or $4$ per term for a $C_4$), no better than rank-1 tiles, and the hierarchy degenerates to a tiling by bounded tiles.

**What an adversary can still do (Sketch).** The remaining room is *multi-term* mod-8 selection: $k$ terms on different flats whose sum separates $w=2$ from $w=6$ on a large region.
- The smallest instance is $D^6_2=\mathrm{sv}_6-\delta_{1^6}$: the point term separates $6$ from $2$ on $V_{\rm even}(6)$ at cost $1$. It generalises to the merge family (bonus $\le3\lvert J\rvert$, paper Prop. `merge`) and to route 4's efficiency-6 tile.
- An $o(n^2)$ family would need the junk of level $j$ to be cancelled by terms that simultaneously cover $\omega(1)$ new edges each. By Cor. 2.4 no single such term can be a mod-8 character on a large flat. So each correction term is again a sieve-type (mod-4) object with its own junk, which is the circularity of §1.
- I found no mechanism that breaks this: every correction flat through a junk point of weight $\ge6$ with $\ge5$ edges carries junk of its own at the same relative density.

**Test: can a junk *line* sponsor 6 edges (a merge with $\lvert J\rvert=2$, $\lvert S'\rvert=8$)? No (Proved hand check).** Take two $K_6$ sieves on disjoint $S_1,S_2$ with junk $J=\{1_{S_1},1_{S_2}\}$, direction $1_{S_1\cup S_2}$ of weight 12. A plane through $J$ has fourth points $p$, $p+1_{S_1\cup S_2}$, of weights differing by $12-2\lvert p\cap(S_1\cup S_2)\rvert\ge8$ for an edge $p$, so not both edges. The 3-flat $J+\mathrm{span}(d_1,d_2)$ fails the same way. This matches the paper's bound and route 9's Theorem 3.1.

## Summary

**Proved.**
1. **The naive sieve iteration is circular:** $\chi(J_1)=\chi(D^n_2)\pm2$ for the global sieve junk $J_1=\sum_{k\ge1}D^n_{4k+2}$, and likewise for every $V_{\rm even}(S)$-tile. Iterating one sieve cannot gain; gains need junk merging across tiles.
2. **Mod-8 is invisible to single terms on large flats (Theorem 2.3, Cor. 2.4).**
   - $\Delta_u\Delta_vW\equiv2\lvert u\wedge v\rvert\pmod4$ and $\Delta_u\Delta_v\Delta_wW\equiv4\lvert u\wedge v\wedge w\rvert\pmod8$.
   - Stabilizer exponents have even second and $0\bmod4$ third differences.
   - Hence $\omega^{W}$ is a stabilizer phase on a flat $x_0+U$ **iff $U$ is self-orthogonal**, and then the flat's edge graph is **a matching or a subgraph of $C_4$** (a $W$-configuration or a plane, so nothing is gained there).
   
   So on any flat whose edge graph has a vertex of degree $\ge3$ (or a path of length 2 outside a $C_4$), a single term sees weight only mod 4. This is the local form of the mod-4 wall.
   - Correction during writing: I first claimed "at most 4 edges". That is **False**: matchings of any size occur. The corrected statement is the one above.
3. **The "sieve of sieves" cannot be driven by mod-8 phase characters** beyond level 1 (Prop. 3.1). A junk line cannot sponsor a 3-flat of 6 edges.

**Not achieved.** No $o(n^2)$ family and no tile beating efficiency 6. **Structural reason offered for $c^\ast>0$ (Sketch):** separating weight 2 from weight 6 on any flat with $\ge5$ edges needs multi-term cancellation. Every known multi-term separator is a sieve plus a correction whose own flat, if it has $\ge5$ edges, carries its own mod-4-invisible junk. Turning this into a proof needs route 26's junk-cost lemma: correcting junk on a flat with $m$ edges costs $\Omega(m/\text{const})$ terms. Theorem 2.3 is the ingredient that makes that lemma plausible: correction terms cannot themselves be mod-8 selectors on large flats.

**Most promising next step.** Feed Theorem 2.3 to route 26. In a decomposition, consider for each term the largest $P_3$-containing flat on which it is constant up to a mod-4 character. Show that the weight-6 points inside the terms' supports, where every term sees weight 6 exactly like weight 2, force a second covering whose total cost is comparable to the first.
