# Route 53: towards $\chi(D^8_2)\ge6$

Pure reasoning; Read/Write/Edit only. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. $V_8=V_{\rm even}(8)$ (7-dimensional), $E=K_8$ (28 edges), $F_i=\{x_i=0\}\cap V_8\cong V_7$.

**Outcome in one line: $\chi(D^8_2)\ge6$ is not proved here.** What is proved is a set of structural reductions: tightness at all 8 vertices, a rationality/$\pi$-adic hierarchy that removes the $\{1,\tfrac12\}$ hypothesis of `16` Lemma 8.2 in a weaker form, and a reduction of the denominator-free case to an $\mathbb F_2$ flat-rank question. The remaining gap is stated precisely in the Summary.

## Plan
1. Setup and tightness: every vertex restriction is an optimal 5-term $K_7$ decomposition, plus the pair-image lemma.
2. Rationality and the $\pi$-adic hierarchy: coefficients in $\mathbb Q(i)$; the minimal-valuation supports form an even cover, or $\mathbf 1_{K_8}$ is an $\mathbb F_2$-sum of flats.
3. The denominator-free case: reduction to a flat-rank problem, with the forced line $\{0,1^8\}$-type structure.
4. The denominator case: even covers and what they force.
5. What would finish it.

## 1. Setup and tightness (Proved)

Suppose $\mathbf 1_{K_8}=\sum_{l\le5}t_l$ with $t_l=c_l\omega_l\mathbf 1_{A_l}$. By $\Pi_{+Z^{\otimes8}}$ and $\chi(D^8_2)\ge5$ we may take $A_l\subseteq V_8$ with all five terms nonzero. The terms $\omega_l\mathbf 1_{A_l}$ are linearly independent, since otherwise the rank would be $\le4$.

**Hyperplane sections of $K_8$ and their ranks.**

| hyperplane | section | rank |
|---|---|---|
| $F_i=\{x_i=0\}$ | $K_7$ | $\ge5$ (`37`) |
| $\{x_i=1\}$ | star $W_7$ | 4 |
| $\{x_i=x_k\}$ | $K_6\sqcup K_2$ | 3 |
| $\{x_i+x_k=1\}$ | $K_{2,6}$ | 3 |
| $\{\lvert x_T\rvert\text{ odd}\}$, $\lvert T\rvert=3,4$ | $K_{3,5}$, $K_{4,4}$ | $\ge4$ ($\gamma(3,4)=\gamma(4,4)=4$) |
| $\{\lvert x_T\rvert\text{ even}\}$, $\lvert T\rvert=3,4$ | $K_5\sqcup K_3$, $K_4\sqcup K_4$ | $\ge3$ (odd 13; restriction to $K_4\sqcup K_3$) |

**(T1) Tightness.** For every $i$ all five terms meet $F_i$, and their traces form an **optimal** decomposition of $K_7$. In particular:
- no support lies in any $\{x_i=1\}$;
- no two traces on any $F_i$ are proportional (else merge to 4 terms);
- no trace lies in the span of two others.

**(T2)** At most one support lies in each $F_i$ (complement $W_7$ has rank 4). At most one lies in each $\{\lvert x_T\rvert\text{ even}\}$, $\lvert T\rvert\in\{3,4\}$. At most two lie in each $\{x_i=x_k\}$ and in each $\{x_i+x_k=1\}$.

**Lemma 1.1 (pair images).** For $i\ne k$ let $I_l\subseteq\mathbb F_2^2$ be the (affine) image of $A_l$ under $(x_i,x_k)$. By (T1), $I_l$ meets $\{x_i=0\}$ and $\{x_k=0\}$. So
$$I_l\in\{\{00\},\ \{00,01\},\ \{00,10\},\ \{00,11\},\ \{01,10\},\ \mathbb F_2^2\}.$$
Let $z,a,b,c,d,p$ be the counts. The restrictions to the four $(x_i,x_k)$-cells carry $K_6$, $W_6$, $W_6$ and the single edge $ik$, of ranks $3,3,3,1$. Together with (T2) this gives
$$z+a+b+c+p\ge3,\quad a+d+p\ge3,\quad b+d+p\ge3,\quad c+p\ge1,\quad z+a\le1,\quad z+b\le1,\quad z+c\le2,\quad d\le2.$$
This system is satisfiable (e.g. $p=5$), so it constrains but does not decide.

**The vertex slices as a twisted pair.** Fix $i$. Every term not inside $F_i$ has $t_l\vert_{\{x_i=1\}}(x)=\kappa_l(x)\,t_l\vert_{F_i}(x+d_l)$ for some $d_l\in\vec A_l$ with $(d_l)_i=1$, where $\kappa_l=\kappa^0_l(-1)^{\rm affine}$ (translation rule). So a rank-5 $K_8$ is the same as an optimal 5-term $K_7$-decomposition $\{a_l\}$ on $F_i$ together with Pauli twists $a_l\mapsto\kappa_lX^{d_l}Z^{z_l}a_l$ ($\le1$ of them may be $0$) that sum to the star $W_7$. This holds for all 8 vertices simultaneously. (Proved; it is only a reformulation.)

## 2. Rationality and the $\pi$-adic hierarchy (Proved)

**Lemma 2.1 (coefficients in $\mathbb Q(i)$).** In a decomposition with linearly independent terms $s_l=\omega_l\mathbf 1_{A_l}$ (entries in $U\cup\{0\}$), the coefficients are the unique solution of a linear system over $\mathbb Z[i]$ with integer right-hand side. Hence $c_l\in\mathbb Q(i)$. This applies to every optimal decomposition.

Let $\pi=1+i$ and $v_l=v_\pi(c_l)$, so $c_l=\pi^{v_l}u_l$ with $u_l$ a $\pi$-adic unit. Note $\mathbb Z[i]/\pi=\mathbb F_2$, units are $\equiv1\pmod\pi$, $2=-i\pi^2$, and every $\omega_l(x)\in U$ is $\equiv1\pmod\pi$. Let $v=\min_lv_l$ and $G_j=\{l:v_l=j\}$.

**Lemma 2.2 (level 1).**
- (a) If $v<0$: $\sum_{l\in G_v}\mathbf 1_{A_l}\equiv0\pmod2$ pointwise. **The minimal-valuation supports form an even cover.**
- (b) If $v\ge0$: $\mathbf 1_E\equiv\sum_{l\in G_0}\mathbf 1_{A_l}\pmod2$ pointwise.

*Proof.* Multiply by $\pi^{-v}$ and reduce mod $\pi$. $\square$

This replaces `16` Lemma 8.2's hypothesis "$m_l\in\{1,\tfrac12\}$": no hypothesis on the moduli is needed, only the valuation grouping. For the known optimal decompositions, $G_v$ is the sieve pair ($v=-2$).

**Lemma 2.3 (level 2).** Write $u_l\omega_l\equiv1+\pi\,\varepsilon_l\pmod{\pi^2}$. Then $\varepsilon_l:A_l\to\mathbb F_2$ is **affine**: it is a constant plus the indicator of the odd-phase points, which is affine by (F1) of `37`. If $v\le-1$:
$$\sum_{l\in G_v}\varepsilon_l\mathbf 1_{A_l}+\sum_{l\in G_{v+1}}\mathbf 1_{A_l}\equiv[v=-1]\,\mathbf 1_E\pmod2 .$$

*Proof.* Multiply by $\pi^{-v}$ and reduce mod $\pi^2$. The part $\sum_{G_v}\mathbf 1_{A_l}=2N$ is $\equiv0\pmod{\pi^2}$ by Lemma 2.2(a). Divide the rest by $\pi$. $\square$

*Sanity check* ($D^6_2=\tfrac12\mathbf 1_V-\tfrac12(-1)^{e_2}\mathbf 1_V-\delta_{1^6}$): $v=-2$, $G_{-2}$ is the sieve pair (an even cover), and $u\omega=\pm i\equiv1+\pi$, so $\varepsilon\equiv1$ on both terms. Level 2 reads $\mathbf 1_V+\mathbf 1_V\equiv0$ ✓.

**Consequence for the $K_7$ sections.** Valuations do not change under restriction. So on each $F_i$, $\mathbf 1_{K_7}$ satisfies the same hierarchy. In case (b), $\deg\mathbf 1_{K_7}=6$ on $F_i$ forces $\sum_{l\in G_0}\lvert A_l\cap F_i\rvert$ to be odd.

## 3. The denominator-free case $v\ge0$ (reduction; Proved)

Let $\mathcal D=\{A_l:l\in G_0\}$ ($\le5$ flats). Then $\mathbf 1_{K_8}\equiv\sum_{A\in\mathcal D}\mathbf 1_A\pmod2$ on $V_8$. Use coordinates $x'=(x_1,\dots,x_7)$, so $V_8\cong\mathbb F_2^7$ and $\mathbf 1_{K_8}=[\lvert x'\rvert\in\{1,2\}]$.

**ANF of $\mathbf 1_{K_8}$.** For a symmetric $f(\lvert x'\rvert)$, the coefficient of $x_S$ is $\sum_w\binom{\lvert S\rvert}wf(w)$. Here this is $\binom{s+1}2\bmod2$, nonzero iff $s\equiv1,2\pmod4$. So $\mathbf 1_{K_8}=e_1+e_2+e_5+e_6$ (elementary symmetric), of degree 6.

**Top-degree bookkeeping.** A flat of codimension $c$ contributes only to degrees $\le c$.
- A point $\delta_p=\prod_i(1+p_i+x_i)$ has degree-7 part $x_{[7]}$ and degree-6 part $\sum_i(1+p_i)x_{[7]\setminus i}$.
- A line is $\delta_p+\delta_q$.
- Points in $\mathcal D$: by (T1) every support meets all $F_i$, so a point support is $\{0\}$. The degree-7 coefficient forces an even number of points. With at most one $\{0\}$ term (two would be parallel), **$\mathcal D$ has no points**.
- Lines in $\mathcal D$: $\{p,q\}$ meets every $F_i$, so $p\wedge q=0$ (disjoint supports). Put $d=p+q$. The degree-6 part of the line is $\sum_id'_ix_{[7]\setminus i}$. So
$$\sum_{\text{lines in }\mathcal D}d=1^8\qquad\text{(each vertex lies in an odd number of line directions).}$$
  In particular $\mathcal D$ contains a line.
- Degree 5 (coefficient of $x_{[7]\setminus\{i,j\}}$): $\Omega_{ij}:=1+\sum_{p\in\text{line endpoints}}(1+p_i)(1+p_j)$ must equal $\sum_{\text{2-flats }A\in\mathcal D}\mathrm{Pl}_{ij}(\vec A)$ (Plücker coordinates). So $\mathrm{rank}\,\Omega\le2\cdot\#\{\text{2-flats in }\mathcal D\}$.

**Example (the forced shape with one line).** With the single line $\{0,1^8\}$ (i.e. $x'\in\{0,1^7\}$), $\Omega=0$, and
$$f:=\mathbf 1_{K_8}+\delta_0+\delta_{1^8}=[\lvert x'\rvert\in\{0,1,2,7\}]=1+e_3+e_4 ,$$
which must be an $\mathbb F_2$-sum of $\le4$ flats of dimension $\ge2$, each meeting all $F_i$. On each $F_i$ this becomes the Hamming ball $B_2(\mathbb F_2^6)$ (22 points, $1+e_3+e_4$).

**Open (Question 3.1).** Is $B_2$-type $f=1+e_3+e_4$ on $\mathbb F_2^7$ an $\mathbb F_2$-sum of $\le4$ flats of dimension $\ge2$? More generally: is the $\mathbb F_2$ flat rank of $\mathbf 1_{K_8}$ (flats meeting all $F_i$) at most 5? If not, the denominator-free case is closed. I did not settle this. The degree-4 part $e_4$ needs many decomposable contributions, which suggests the answer is no. **[Conjecture]**

## 4. The denominator case $v<0$ (Proved structure, not closed)

By Lemma 2.2(a) the terms of minimal valuation cover every point an even number of times. With $k=\lvert G_v\rvert\le5$:
- $k=2$: equal supports (a "sieve-type pair", not necessarily a quadric sieve);
- $k=3$: each point lies in 0 or 2 of the three flats. This forces the shapes of `03` Lemma 2.1 (iii)/(iv): $A_1=A_2\sqcup A_3$ (parallel halves), or a triangle $X\sqcup Y$, $X\sqcup Z$, $Y\sqcup Z$ (cosets of one subspace);
- $k=4,5$: two pairs, a pair plus a disjoint-support structure, or genuinely 4-/5-flat even covers.

**Tightness transfers.** On every $F_i$ the traces of $G_v$ again form an even cover, and by (T1) no two traces there are proportional.

**Level 2** (Lemma 2.3).
- If $v=-1$: $\mathbf 1_{K_8}\equiv\sum_{G_{-1}}\varepsilon_l\mathbf 1_{A_l}+\sum_{G_0}\mathbf 1_{A_l}$ with $\varepsilon_l$ affine. Restricting to $F_i$ ($\deg\mathbf 1_{K_7}=6$) forces, for every $i$, a $G_{-1}$ trace of dimension $\le1$ or a $G_0$ point trace.
- If $v\le-2$: $\sum_{G_v}\varepsilon_l\mathbf 1_{A_l}\equiv\sum_{G_{v+1}}\mathbf 1_{A_l}$.
- The target enters only at level $-v+1$, where the data are of degree $\le2$ ($q$-parts of the phases). This is the mod-4 sieve mechanism. The hierarchy then becomes route 19's degree calculus, which is capped (route 19's barrier). I did not push it further.

## 5. What would finish it

In decreasing order of how directly they decide $\chi(D^8_2)$:
1. **$\chi(D^7_2)\ge6$** (route 45's question) gives $\chi(D^8_2)=6$ by restriction. This is strictly stronger than needed.
2. **A structure theorem for optimal 5-term $K_7$ decompositions** would combine with the eight simultaneous twisted pairs of §1. Examples: "the minimal-valuation group is a single equal-support pair on a flat of dimension $\ge5$", or "some trace is a point". Every vertex slice must admit Pauli twists summing to $W_7$, and the eight slices share the same five supports. This is the most promising lever, but it needs the $K_7$ theorem first.
3. **The denominator-free case**: Question 3.1 (flat rank of $\mathbf 1_{K_8}$ mod 2). This is a finite $\mathbb F_2$ problem; see §3 for the forced lines.
4. **The partitionable case**: `16`'s $\chi(K_8-C_4)$, $\chi(K_8-\{12,34\})\ge5$. On a vertex restriction each gives a 19-edge graph $K_7-P_3$ or $K_7-2K_2$ (odd), so the parity machinery of `37` could apply. It would have to be redone for these graphs, since the sections change.
5. Lemma A$^+$ with rank-5 certificates for the Pauli projections of $D^8_2$. The Bell projection is $\tfrac12(D^6_2+\eta\delta_0)\lvert0\rangle+W_6\lvert1\rangle$ (a weighted $K_7$). Its rank is $\le6$, and the lower bound 5 is not known. This needs a weighted version of `37`.

## Summary

- **Not proved:** $\chi(D^8_2)\ge6$. The status stays at $5\le\chi(D^8_2)\le6$.
- **Proved (new):**
  - (T1)/(T2) and the pair-image Lemma 1.1: all eight vertex restrictions of a rank-5 $K_8$ are optimal $K_7$ decompositions, with merge and span exclusions, plus the incidence system.
  - The twisted-pair reformulation: a rank-5 $K_8$ is an optimal $K_7$ decomposition whose Pauli-twisted terms sum to $W_7$, for every vertex at once.
  - **Lemma 2.1:** optimal decompositions have coefficients in $\mathbb Q(i)$.
  - **Lemma 2.2/2.3 ($\pi$-adic hierarchy):** the minimal-valuation supports form an even cover (no moduli hypothesis), or, without denominators, $\mathbf 1_E\equiv\sum_{G_0}\mathbf 1_{A_l}\pmod2$. Level 2 involves only affine phase data.
  - **Denominator-free case reduced (§3):** no point term, $\ge1$ line, line directions summing to $1^8$ with disjoint endpoint supports, and a Plücker-rank condition at degree 5. The case closes if Question 3.1 has a negative answer.
- **Not done:** the denominator case beyond level 2, and Question 3.1.
- **Conjecture (unchanged, moderate):** $\chi(D^8_2)=6$.
- **Recommendation:** the cheapest decisive target is item 3 (a finite $\mathbb F_2$ question). The most valuable is item 2, via a structure theorem for 5-term $K_7$, which is also route 45's problem.

---

# Part 2: Question 3.1 (the denominator-free case)

Setting: $\mathcal D$ is a family of $\le5$ flats of $V_8$, each meeting every $F_i$ (tightness), such that $\mathbf 1_{K_8}\equiv\sum_{A\in\mathcal D}\mathbf 1_A\pmod2$. From §3: $\mathcal D$ has no point, and its lines $\{p,q\}$ have $p\wedge q=0$, with directions $d=p+q$ satisfying $\sum d=1^8$.

## 6. The test-flat principle (Proved)

For any flat $G$: $\sum_{A\in\mathcal D}\lvert A\cap G\rvert\equiv\lvert K_8\cap G\rvert\pmod2$. A flat meets $G$ in an odd number of points iff it meets $G$ in exactly one point. For the coordinate flats $G_{T,R}=\{x_T=1,\ x_R=0\}\cap V_8$ ($T\cap R=\emptyset$), this happens iff:
- the restriction map $A\to\mathbb F_2^{T\cup R}$ is injective, and
- its image contains the target $(1^T,0^R)$.

Also $\lvert K_8\cap G_{T,R}\rvert=\binom{8-\lvert T\rvert-\lvert R\rvert}{2-\lvert T\rvert}$.

**Level of single coordinates** ($\lvert T\cup R\rvert=1$). Only lines cross a hyperplane in one point. This recovers "each vertex lies in an odd number of line directions".

**Level of pairs ($\lvert T\cup R\rvert=2$). Proposition 6.1 (Proved).** For a 2-flat $A$ with direction $\langle w_1,w_2\rangle$, colour each vertex $i$ by $(w_{1,i},w_{2,i})\in\mathbb F_2^2$. Its **Plücker graph** $\mathrm{Pl}(A)$ is the complete tripartite graph on the colour classes $10$, $01$, $11$ (class $00$ isolated). Then, as edge sets mod 2,
$$\sum_{\text{2-flats }A\in\mathcal D}\mathrm{Pl}(A)\;=\;\Gamma,\qquad \Gamma(x,y)=s(x)s(y)+\sum_{\text{lines }\{p,q\}}\big(p(x)p(y)+q(x)q(y)\big),$$
where $s(x)=\sum_ix_i$ and $p(x)=1_{\mathrm{supp}\,p}\cdot x$. Hence
$$\operatorname{rank}\Gamma\le2\cdot\#\{\text{2-flats in }\mathcal D\}.$$

*Proof.* For a pair $\{i,j\}$ and a target $z\in\mathbb F_2^2$:
- a 2-flat contributes $1$ to all four targets iff it is bijective on $(x_i,x_j)$, i.e. iff $ij\in\mathrm{Pl}(A)$;
- a line contributes to the patterns of its two endpoints if $d_{ij}\ne0$, with types $\{00,10\}$, $\{00,01\}$, $\{00,11\}$, $\{10,01\}$;
- larger flats never meet a codimension-2 coordinate flat in one point.

The four parity conditions (targets $11,10,01,00$, with $K_8$-counts $1,6,6,15$) reduce, using the single-coordinate condition, to
$$\#\{\text{2-flats with }ij\in\mathrm{Pl}\}\equiv1+\#\{\text{lines with an endpoint}\supseteq\{i,j\}\}.$$
As alternating forms, $K_S\leftrightarrow1_S1_S^T+I_S$. The diagonal parts $I_{\mathrm{supp}\,d}$ of the lines sum to $I$ (each vertex in an odd number of directions), which cancels the $I$ of $K_8$. What remains is $\Gamma$. $\square$

**Examples.** With one line $\{p,q\}$ we have $d=1^8$, so $s=p+q$ and $\Gamma=pq^T+qp^T$, of rank 2, or rank 0 when $p=0$. So the pair level allows one 2-flat and does not decide. (The case $p=0$, the line $\{0,1^8\}$, is the example of §3.)

## 7. The Hamming-coset picture (Proved)

Let $H_8\le V_8$ be an extended Hamming code (dimension 4, weights $0,4,8$), and $Q=V_8/H_8\cong\mathbb F_2^3$.
- $K_8\cap H_8=\emptyset$.
- Each of the 7 nontrivial cosets $C$ contains exactly 4 edges, forming a **perfect matching $M_C$ of $[8]$**. The weight-4 words form an $S(3,4,8)$, and the 3 blocks through a pair partition the other 6 vertices. $M_C$ consists of 4 affinely independent points spanning the 3-flat $P_C=M_C\cup(M_C+1^8)$, and $\sum_{x\in M_C}x=1^8$.

For a flat $A$ let $t_A=\dim(\vec A\cap H_8)$ and $j_A=\dim(\text{image of }A\text{ in }Q)$. Then $A$ meets $2^{j_A}$ cosets, each in a $t_A$-flat.

**Lemma 7.1 (thin traces).** In every nontrivial coset $C$ the traces of $\mathcal D$ XOR to $\mathbf 1_{M_C}$. This has degree 3 on the 4-flat $C$, with degree-3 part $\leftrightarrow\sum_{M_C}x=1^8$. Hence:
- every nontrivial coset is met by a **thin** flat ($t_A\le1$, trace a point or a line; such a flat has $\dim A\le4$);
- the number of point traces in each coset is even;
- the line directions plus paired point traces in $C$ sum to $1^8$; in $H_8$ they sum to $0$.

*Proof.* For an even set $X\subseteq\mathbb F_2^4$, the degree-3 part of $\mathbf 1_X$ corresponds to $\sum_{x\in X}x$. This holds for pairs and is linear. Flats of dimension $\ge2$ contribute $0$. $\square$

**A failed construction, recorded.** Try the line $\{0,1^8\}$ plus two translates $A$, $A+1^8$ of a 3-flat bijective onto $Q$. Its point $a(C)$ in each coset would have to lie in $P_C$ to make every remaining coset target a 2-flat. That forces the 7 nonzero points of $A$ to be edges or co-edges, i.e. modulo $1^8$ a 3-dimensional space of pairwise-adjacent edges. That is impossible: a star is not closed under addition, and a triangle has only 3 edges. So this shape leaves 6-point targets in some cosets, needing $\ge2$ further flats there. The count is then tight at 5 and I could not close or realise it. **[not decided]**

## 8. Status of Question 3.1

**Not settled.** The problem is finite. After §§3, 6, 7 it reads: find $\le5$ flats meeting every $F_i$ such that
- (i) there are no points, and the lines have disjoint endpoint supports with $\sum d=1^8$;
- (ii) the Plücker condition of Prop 6.1 holds;
- (iii) in each Hamming coset the traces XOR to the matching $M_C$ (Lemma 7.1).

All three levels are consistent for the one-line configurations I tried, so no cheap contradiction appears. I expect the answer to be "impossible" (moderate confidence). A proof needs either an exhaustive run over thin-flat patterns across the 8 cosets, or one more invariant (the degree-2 level in $Q$). I did not complete it.

## 9. The parity route for the split case (not attempted in detail)

$\chi(K_8-C_4)\ge5$ and $\chi(K_8-\{12,34\})\ge5$ would kill the remaining (1+4) split type. Their vertex restrictions $K_7-P_3$ and $K_7-2K_2$ have 19 edges (odd), so the degree lemmas of `37` apply. But the case split of `37` depends on the $K_7$ section census (Lemma 2.4, the coset table 3.7, Props 4.3–4.6), and all of these change for the two graphs. It amounts to redoing `37` twice. Not started.

## Summary 2

- **Question 3.1 (denominator-free case): not settled.** New proved tools:
  - the test-flat principle;
  - **Prop 6.1**: the pair level is exactly a Plücker identity $\sum_{\text{2-flats}}\mathrm{Pl}(A)=\Gamma$ with $\Gamma=ss^T+\sum_{\rm lines}(pp^T+qq^T)$, so $\operatorname{rank}\Gamma\le2\#\{\text{2-flats}\}$;
  - **Lemma 7.1**: the extended-Hamming coset picture, in which each of the 7 nontrivial cosets carries a perfect matching and needs a thin (point- or line-trace) flat.
  - None of these gives a contradiction by itself. One natural construction shape is excluded.
- **Parity route for $K_8-C_4$, $K_8-\{12,34\}$:** not attempted; it needs a full redo of `37`'s section census for 19-edge graphs.
- **Overall status unchanged:** $5\le\chi(D^8_2)\le6$. Both the denominator-free and the split case remain open, as does the main (denominator) case.
- **Assessment.** The denominator-free case is not as cheap as it looked: it is a genuine 5-flat $\mathbb F_2$ design problem. The most promising lever remains a structure theorem for optimal 5-term $K_7$ decompositions (route 45), transported to $K_8$ via tightness at all eight vertices.
