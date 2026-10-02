# Route 73: referee of the attacks on the thick-product residual (route 21 Part VII, route 64 Part 2)

Read/Write/Edit only; pure reasoning. Verdicts: **Correct** / **Gap-fixable** / **Wrong**. (`63`'s status line was updated first: "open only for thick product pieces (route 71)".)

## 1. Route 21 §20–21

**Lemma 20.1(a): Correct.**
- Non-carriers see every vertex of $U_H$ as a singleton (block-coherence), so $c_k\le(m-M_H)/2$.
- $e_k\le c_k+\tfrac m2+\mathrm{ex}_k$, where $\mathrm{ex}$ comes only from non-huge large blocks. Each such block is active in $\le2$ terms, so $\sum\mathrm{ex}_k=O(s_0m)$. ✓

**Lemma 20.1(b): Correct up to the constant in $O(s_0m)$.** Carrier edges are of these kinds:
- within huge blocks, or products of two parts inside $U_H$: $\subseteq\binom{U_H}2$;
- within non-huge large blocks: $\le s_0m/2$ as a set;
- huge $\times$ non-huge: $\le2M_Hs_0$, because each huge block is a part only in its $\le2$ carriers. **This is the fact the author asked about. ✓**
- pieces of two non-huge parts: $\le m$ per carrier **only when both parts have size $\le2$**. A carrier can also match two non-huge *large* blocks; those products total $\le2s_0m$ (each such block is active in $\le2$ terms).

So $\lvert E_K\rvert\le\binom{M_H}2+O(s_0m)+\lvert K\rvert m$, with constant $\approx4.5$ rather than 3. Harmless.

**Theorem 20.2: Correct.**
- **Step 1.** Every edge outside $E_K$ needs a non-carrier. So $\sum_{\rm nc}c_k\ge N-\lvert E_K\rvert-r\tfrac m2-O(s_0m)$, and
$$\sum_{\rm nc}\Big(\tfrac{m-M_H}2-c_k\Big)\le r\tfrac{m-M_H}2-\sum c_k\le\tfrac{M_H(2M_H-m)}4+O(\epsilon m^2+s_0m+m\log m).$$
  With $M_H\le(\tfrac12+\tfrac c{\log m})m$ the first term is $\le\tfrac{cm^2}{4\log m}$. ✓
- **Step 2.** $m-M_H\ge m/3$. At most $X=O((c+c_1)m/\log m)$ non-carriers have $c_k<(m-M_H)/4$, and all others have $d\ge c_k\ge m/12$. ✓
- **Step 3.** About $m/(48\log_2m)$ windows in $[m/24,m/12)$, occupied by $\le X+\lvert K\rvert$ terms ($\lvert K\rvert=O(\log m)$). This needs $C_2(c+c_1)\lesssim1/(600\,C_2)$, i.e. **$c,c_1\lesssim10^{-3}$, as stated. ✓**
- **Step 4** is standard. ✓
- **Step 5 (low carriers).**
  - The text says the active blocks and product parts have "total size $\le T_0+2$". Read per piece: route 23 Lemma 3.1 gives $\lvert P\rvert\le\dim+1$ per class (type (i)) and $\lvert P\rvert+\lvert Q\rvert\le\dim+2$ per matched pair (type (ii)). The *total* over several pieces can reach $\approx2\dim$.
  - The per-piece bound is all the counts use:
    - within-block edges: $\le\tfrac{T_0+2}2\sum\lvert X\rvert\le m^2/24$;
    - products with a huge part: $\le2\sum_X\lvert X\rvert(T_0+2)\le m^2/6$, since each huge $X$ lies in $\le2$ carriers and its partner has size $\le T_0+2$.
  - So $\lvert E'\rvert\ge m^2/2-5m^2/24-o(m^2)\ge m^2/48$. **✓ (fix the wording "total" to "per piece").**
- **Step 6** is fidelity. ✓

**Cor 21.1: Correct**, with one constant. (ii) should read "$\ge(\tfrac12+c/\log m)m+4$", since route 57 Cor 2.2 gives $b-4$ for single-carrier blocks (route 62). **Thm 20.2 is colour-blind and product-blind:** thick products between huge blocks lie inside $\binom{U_H}2$. So **every thick-product configuration with $M_H\le(\tfrac12+c/\log m)m$ is closed.**

## 2. Route 64 Part 2

**Theorem 7.1: Correct.**
- Product edges are added to capacity as incidences (term, edge).
- A pair $\{B_i,B_j\}$ can be matched only in a term where both are active, i.e. in $\le2$ terms. So $P\le2\sum_{i<j}b_ib_j$, i.e. $\pi\le2\sum\beta_i\beta_j$, and $Q+\pi\le S^2$. ✓
- For $S\le\tfrac12$ the gain is $\ge S(1-2S)m/4$. ✓
- With a huge block ($S\ge c_h/\log m$) and $S\le\tfrac12-C/\log m$, concavity gives the gain $\gtrsim\min(c_h,2C)m/(8\log m)$. ✓

**Theorem 7.2: Correct, with one reasoning fix in step 5.**
- Lemma 2.2 with $2Q+2\pi-S$ ✓.
- Product-dominated terms go to the low set: $\le32s_1$ thin, $\le2\log m/c'$ thick. ✓
- Windows in $[D_0,m/64)$ ✓.
- Step 5: "$O(\log m)$ thick-product terms below the window cover $o(m^2)$" is not justified as written: $(\log m)\cdot(m/64)^2$ is not $o(m^2)$. The **block-sum** bound fixes it. Each block is in $\le2$ product pieces, and below the window both parts are $<m/64$, so the total is $\le\sum_A2\lvert A\rvert\cdot m/64\le m^2/32$. Then $\lvert E'\rvert\ge N/2$ still holds. Also add the non-carrier matchings inside large blocks (route 71's fix to Thm 2.3). ✓

**Lemma 8.1: Correct.** $\{\lvert x_A\rvert,\lvert x_{A'}\rvert\text{ odd}\}$ is a flat. Its weight-2 points are exactly the $aa'$ cross edges, with the rest of the coordinates 0, and $\delta_0$ dies. ✓

**Prop 8.2: Correct as a conditional**, with one justification repaired.
- "Projection adds only $Z$'s, so no new shared $X$-stabilizers" is **not right as stated**. Restricting to a codimension-2 flat can create common stabilizers: products of original stabilizers with $Z^{1_A},Z^{1_{A'}}$.
- What survives, and what the proof needs, is the **overlap bound**. Restricted pairs have Gauss sums over the intersection with radical $\le1+2$. So the Fact holds with $D_0$ raised by $O(1)$.
- Coefficients rescale consistently: $c'_k=c_k\lVert\Pi\hat s_k\rVert$. Fidelity gives $\lvert H\rvert\ge aa'/58$. ✓
- The two hypotheses (an empty window in the sector, and $L$ covering $\le aa'/2$) are correctly identified as **not** forced.

**Prop 9.1: Plausible, correctly labelled Sketch.**
- The key observation is right: a product term with parts $A,A'$ has $\lvert x_{A'}\rvert$ odd on its support, so it **vanishes on $R_A$**, and $A$ is single-carrier there.
- Slice tightness then forces all but $O((\epsilon+\eta)m)$ terms to dimension $\ge m/9$.
- The step-5 modification (bound $L$'s total coverage instead of the outside edges) is right, once non-carrier matchings in large blocks and the block-sum bound for low product terms are included.
- The constants are not written out. This is the only unrefereed link.

## 3. What thick-product configurations remain

After route 64 Part 1 (route 71), route 21 Thm 19.3 and Thm 20.2, route 64 Thms 7.1, 7.2, Prop 9.1 (Sketch), and route 57 Cor 2.2, a counterexample to Target T must satisfy **all** of the following:
1. At least one **thick** product piece: a type-(ii) term matching two blocks $A,A'$ with $\lvert A\rvert,\lvert A'\rvert>c'm/\log m$. (Otherwise route 64 Part 1 applies.)
2. Huge blocks of **total size $M_H>(\tfrac12+c/\log m)m$**. (Otherwise Thm 20.2.)
3. The **product-dominated** condition (C$'$): $2(Q+\pi)-S\ge c_0/\log m$. (Otherwise Thm 7.1/7.2.)
4. **Every block that lies in a thick product piece has size $<(\tfrac12-\eta)m$.** (Otherwise Prop 9.1, which is a Sketch.)
5. No near-global block (Thm 19.3). No single-carrier or monochromatic block of size $\ge(\tfrac12+c/\log m)m+4$ (route 57).

The canonical instance is route 64's **split two-block sieve**: $A\sqcup A'$ with $a,a'\approx0.45m$, one type-(i) carrier with classes $A,A'$, one thick product $K_{A,A'}$, plus correctors. It needs Conj 10.1 (the $A$-, $A'$- and grid-corrector families cannot coincide).

## Verdict

- **Route 21 Lemma 20.1: Correct.** (b)'s $O(s_0m)$ constant is about 4.5, not 3. The key fact (each huge block is a part only in its $\le2$ carriers) holds.
- **Route 21 Thm 20.2: Correct.**
  - The deficiency, high-dimension and window steps check out, with $c,c_1\lesssim10^{-3}$.
  - Step 5's bound on low carriers is right when read per piece ($\lvert X\rvert+\lvert Y\rvert\le T_0+2$ per matched pair), not "total size".
  - It closes **every** configuration, thick products included, with $M_H\le(\tfrac12+c/\log m)m$.
- **Route 21 Cor 21.1: Correct**, with "$+4$" for single-carrier blocks.
- **Route 64 Thm 7.1: Correct.**
- **Route 64 Thm 7.2: Correct**, but step 5 must use the block-sum bound $\le m^2/32$ for low product terms, not "$O(\log m)$ terms, hence $o(m^2)$".
- **Route 64 Lemma 8.1: Correct.**
- **Route 64 Prop 8.2: Correct as a conditional.** The justification must be the overlap/radical bound (radical $\le3$ after a codimension-2 restriction), not "no new shared stabilizers".
- **Route 64 Prop 9.1: plausible Sketch.**
- **Remaining:** thick-product configurations with $M_H>(\tfrac12+c/\log m)m$, product-dominated (C$'$), and every thick-product block below $(\tfrac12-\eta)m$. The model is the split two-block sieve and Conj 10.1. The Prop 9.1 constants are still owed.
