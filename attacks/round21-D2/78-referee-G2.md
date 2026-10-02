# Route 78: referee of route 57 Part 6 (§16–17) and route 64 Part 3 (§11–15)

Read/Write/Edit only; pure reasoning. Verdicts: **Correct** / **Gap-fixable** / **Wrong**.

Priorities, as asked:
- Thm 16.4, which would give a second refereed proof of the no-thick-product case (NT);
- then Prop 15.1's reduction to (NC$_1$).

---

# Part A: route 57 §16–17

## A1. Lemma 16.1 (capacity): Correct

**Charging.** Every vertex of a large block $B_i$ is a singleton in each term not active on $B_i$ (block-coherence). Charging 2 per active pair-block and $\tfrac12$ per singleton gives:

| piece | edges | charge |
|---|---|---|
| $1\times1$ | 1 | 1 |
| pair $\times$ singleton | 2 | $\tfrac52$ |
| pair $\times$ pair | 4 | 4 |
| a type-(i) pair-block | 1 | 2 |

So these pieces carry $\le c_k+\tfrac m2$ edges. Pair-blocks avoid the large blocks, so $c_k\le\tfrac{(1-S)m}2$. ✓

**Excess $X_k$.**
- "Large $\times(\le2)$" pieces: each large block is a part of $\le1$ piece in each of its $\le2$ active terms, giving $\le4m$ in total. ✓
- Thin products: $\le s_1\max(\lvert A\rvert,\lvert A'\rvert)$ each, summing to $\le2s_1m$. ✓
- Note that $2s_1m=2c_1m^2/\log m$ is **not** $O(m)$. Every later use has to keep it as $O(c_1m^2/\log m)$, and the proof of Thm 16.4 does so.

**Coverage.**
- Edges outside the large blocks have target 1. ✓
- A $V_i$-edge has active-term sum $\ne1$, so some term not active on $B_i$ contains it. In that term $u$ and $v$ are singletons, so the edge is a $1\times1$ piece and is counted. ✓

## A2. Lemma 16.2 (slack identity): Correct

- $\sigma_k\ge0$ follows from $e^\ast_k\le c_k+\tfrac m2+X_k\le\tfrac{(2-S)m}2+X_k$. ✓
- Also $N-\sum\binom{b_i}2=\tfrac{m^2-m-\sum b_i^2+\sum b_i}2\ge\tfrac{(1-Q)m^2-m}2$. ✓
- The coefficient $\tfrac{2-S}4-\tfrac{1-Q}2=\tfrac{2Q-S}4$ is right, and $r\tfrac{(2-S)m}2\le\tfrac{(2-S)m^2}4+\epsilon m^2$. ✓
- For one block, $\tfrac{(2Q-S)m^2}4=\tfrac{b(2b-m)}4=\tfrac{b(b-m')}4$, matching Lemma 13.1 (route 74). ✓

## A3. Lemma 16.3 (dimension from coverage): Correct

Use route 23 Lemma 3.1(b), $\dim\ge\sum_{\rm pieces}(\lvert A\rvert+\lvert A'\rvert-1)-1$, and bound edges per unit of dimension:
- $1\times1$, pair$\times$singleton and pair$\times$pair pieces have edges/contribution $\le4$;
- "large $\times\le2$" pieces have ratio $\le2$;
- type-(i) pair-blocks have ratio 1.

Within-class edges of large blocks are excluded from $e^\ast$, and under (NT) no thick pieces occur. So $\dim\ge\tfrac14(e^\ast_k-\text{thin})-1\ge\tfrac m{64}-1$. ✓

## A4. Theorem 16.4 (Target T under (NT)): Correct, with four local repairs

**Case 1 (spread, $S-2Q\ge C/\log m$).**
- $\Phi\le-\tfrac{Cm^2}{4\log m}+\epsilon m^2+2c_1\tfrac{m^2}{\log m}+5m<0$ once $c+2c_1<C/4$. ✓
- This is a contradiction without any tightness step.

**Case 2 (dominant block, $\beta_1\ge\tfrac12+C/\log m$).**
- Since $2Q-S=\sum\beta_i(2\beta_i-1)$ and every block other than $B_1$ contributes $\le0$, we get $2Q-S\le\beta_1(2\beta_1-1)$. ✓
- **Single-term, monochromatic or not doubly carried.** $r\ge b_1-4>(\tfrac12+\epsilon)m$ for $c<C$. (Route 62 found Cor 2.2 off by one, so read $-4$.) ✓
- **Repair 1.** Prop 2.1's bichromatic sub-case with $\lambda\rho_0\notin\{\pm1\}$ gives $\omega_B\ge b-5$. It belongs to this bullet, not to the "bichromatic" bullet: $V_1$ can be small there, since nothing vanishes. The text's "bichromatic" must mean $\lambda\rho_0=\pm1$ with both colours present.
- **Odd coset.** No active support contains an internal edge (these are points of $R_{B_1}$), so $\lvert V_1\rvert=\binom{b_1}2$ and $\Phi\le-\tfrac{\beta_1m^2}4+O(\epsilon m^2+c_1m^2/\log m)<0$. ✓ (This case is also covered by Prop 2.1(i).)
- **Bichromatic.**
  - $q\le r+4$ gives $p\ge\tfrac{(2\beta_1-1)m}2-\epsilon m-4$.
  - With $q\ge b_1/2$, $V_1\ge\min\big(pq,\binom p2+\binom q2\big)\ge pq-\tfrac{b_1}2$.
  - So $V_1\ge\tfrac{\beta_1(2\beta_1-1)m^2}4-\tfrac{\epsilon m^2}2-O(m)$, and $\Phi\le\tfrac32\epsilon m^2+2c_1m^2/\log m+O(m)$. ✓

**Case 3 (balanced).**
- **Repair 2.** As stated, the three cases are not exhaustive. The sliver $2Q-S\in[C/\log m,\ (1+2C/\log m)C/\log m)$ with $\beta_1<\tfrac12+C/\log m$ is not literally in case 3.
- What case 3 needs is only $2Q-S\le\beta_1(2\beta_1-1)<(1+o(1))\,C/\log m$, which covers the sliver.
- Then $\Phi\le(\tfrac C4+c+2c_1+o(1))\,m^2/\log m$. ✓

**Step 4 (under-used terms).**
- $e^\ast_k<m/8$ gives $\sigma_k\ge\tfrac{3m}8$, so there are $\le\tfrac{8\Phi}{3m}$ such terms. ✓
- Thin-dominated terms number $\le32s_1$. ✓
- Every other term has $\dim\ge m/64-1$. ✓
- **This applies to all terms, carriers included.** No "$\le2$ carriers" exception is needed, which is an improvement on route 21's Thm 20.2.

**Step 5 (window).**
- The window count is $\tfrac{m/64}{2\log_2r+6}\ge\tfrac m{140\log_2m}$ for large $m$. ✓
- $\lvert\mathcal U\rvert\le\big[\tfrac23C+\tfrac83c+(\tfrac{16}3+32)c_1+o(1)\big]\tfrac m{\log m}$.
- With $C\le10^{-4}$ and $c,c_1\le C/10$, this is $<\tfrac m{140\log_2m}$. It is also consistent with case 1's $c+2c_1<C/4$ and case 2's $c<C$. **The constants are consistent.** ✓

**Step 6 (finish). Repair 3.**
- The bullet "$L$-terms cover $<m/8+X_k$ $E^\ast$-edges each" is wrong for the thin-dominated members of $L$, which may have $e^\ast_k$ up to $c_k+\tfrac m2+X_k$.
- It also ignores edges inside large blocks outside $V_i$ that an $L$-term covers as $1\times1$ pieces. These are not in $E^\ast$, but they do reduce $E'$.
- **Correct count.** By Lemma 4.4, an $L$-term's support contains at most:
  - its $1\times1$/pair pieces, $\le c_k+\tfrac m2\le m$ edges, whether or not they lie in $E^\ast$;
  - its excess $X_k$;
  - within-class edges of blocks active in it. Such a block has size $\le\dim+1<m/64+1$.
  
  So $\lvert\bigcup_L\mathrm{supp}\cap\binom{[m]}2\rvert\le\lvert L\rvert m+4m+2s_1m+\tfrac{m^2}{64}=O\big((C+c+c_1)\tfrac{m^2}{\log m}\big)+\tfrac{m^2}{64}$.
- Hence $\lvert E'\rvert\ge N/2$, and route 21's fidelity step (Thm 14.1, refereed by route 56) finishes. ✓

**Repair 4 (constants inherited).** Use $b-4$ / $q-4$ (route 62), as above.

**What Thm 16.4 depends on.**
- Route 21 Lemma 4.4, Lemma 15.1, the Fact, and the window/fidelity step of Thm 14.1 (refereed, routes 56/62);
- 57 Prop 2.1 (refereed, route 62);
- route 23 Lemma 3.1(b).

It does **not** use route 64's Thms 2.3/3.2, Prop 4.1 or Cor 3.3. **So this is a second, independent refereed proof of Target T under (NT), with gain $c/\log m$.** It also covers near-global blocks, since the dominant-block case handles $\beta_1\to1$, so route 21 Thm 19.3 is not needed there.

## A5. Theorem 17.1 (the residual): Correct

**(R1).**
- Combining Thm 16.4 with route 64 Thms 7.1/7.2 (refereed in route 73, with the step-5 block-sum repair): failure needs a thick piece and $2(Q+\pi)-S\ge c_0/\log m$.
- Since $Q+\pi\le S^2$ (Thm 7.1), this gives $S(2S-1)\ge c_0/\log m$, hence $S\ge\tfrac12+\Omega(1/\log m)$. ✓
- Harmonise "thick": 57 uses $c_1m/\log m$ and 64 uses $c'm/\log m$. Take the smaller constant for "thin" in both.

**(R2) (proved here in full, since the text gives only a sentence).** Let a term $t$ have matched parts $A,A'$, both classes, and let the terms be even ($U_t\subseteq$ even-weight vectors). Suppose $y\in\mathrm{supp}\,t$ has $y_{[m]\setminus A}=0$, and fix a cross edge $p=e_u+e_w\in\mathrm{supp}\,t$. Then:
- $y+p\in U_t$ has $A'$-part $e_w$ and no support outside $A\cup A'$;
- reducing the $A$-part modulo $\mathrm{Even}(A)\subseteq U_t$ leaves $e_w$ (odd weight, impossible) or $e_{u'}+e_w$ (which puts $u'\sim w$, contradicting that $A\neq A'$ are classes).

So **the product vanishes on $R_A$**. $A$'s only other slot is at most one type-(i) term, so Prop 2.1(i) gives $r\ge a-4$. If both slots are products, no active term covers $A$'s internal edges, and $\omega_A\ge a-1$. ✓

**(R3)** follows. The model and the orientation counts are consistent with Lemma 12.1 below. ✓

**Relation to route 73.** Routes 73 and 74 reached the same residual (items 1–5 there). Route 73's item 4 said a thick-product block is single-carried; the proof in (R2) above closes that step.

---

# Part B: route 64 §11–15

## B1. Lemma 11.1 (R5 is a rate-$\ge\tfrac23$ move): Correct, given route 23 Lemma 16.1

- The arithmetic is right: $2\ge3(\tfrac12+c/\log m)$ iff $c/\log m\le\tfrac16$.
- The claim "$X$-weight $\ge3$: 2 kills for 3 vertices" is inherited from route 23 Lemma 16.1: the move uses 3 coordinates of the $X$-part regardless of its weight. I did not re-derive it. R5 is already in the move list used by `63`.
- **Wording in "Consequence".** "Common stabilizer direction" must mean a **shared stabilizer** $\pm X^vZ^z$, not a shared direction $v\in L_k\cap L_l$. Read that way, it is correct: three terms sharing $\pm P$ have two equal signs, so R5 fires. Route 40's triangle cocycle handles pairwise-different $Z$-parts. The distinction matters for Prop 14.1.

## B2. Lemma 12.1 (face-junk ranks): Correct, and it does not need the model's global sector hypothesis

- On the flat $\{x_{O''}=0\}$, every direction of $t_1$ or $t_2$ lying in $\mathbb F_2^{A\cup A'}$ is in $\mathrm{Even}(A)\oplus\mathrm{Even}(A')$. The argument is the one in A5: an odd vector reduces to $e_u$ or $e_u+e_w$.
- So $t_1\vert_{x_{O''}=0}$ is one coset of $\mathrm{Even}(A)\oplus\mathrm{Even}(A')$. It is the $ee$ coset, because it contains edges inside $A$.
- Likewise $t_2\vert_{x_{O''}=0}$ is the $oo$ coset, because it contains cross edges.
- Hence $t_2\vert_{R_A}=0$, $t_1\vert_{\Sigma_\times}=0$, and the three junk functions are as stated. ✓
- The counts $\ge\chi(\cdot)$ of meeting terms hold because restriction to a flat is stabilizer-preserving. ✓

## B3. Lemma 13.1 and §13: Correct (one overstatement)

- On an affine basis $p_0,\dots,p_k$, a stabilizer phase $c\,i^{\ell\cdot x}(-1)^{q(x)}$ takes values $c\,i^{j_0},\dots,c\,i^{j_k}$ with arbitrary $j_i\in\mathbb Z_4$, and it extends from $\mathrm{aff}(P)$ to any containing flat. ✓
- "Arbitrary unit multiples" should read "arbitrary values in $c\{\pm1,\pm i\}$".
- The weight-10 2-flat observation checks out:
  - $p_1+p_2+p_3=1_T+e_i+e_j+e_k+e_l+e_s+e_t$ with $\lvert T\rvert=4$;
  - it lies in $\mathrm{Even}(A)$, so $t_1$ contributes there;
  - the target is 0 there.
- The methodological conclusion (value constraints bind only sums) agrees with route 56 Prop 30.1 and 57 §12.
- Conj 13.2 is correctly labelled a conjecture.

## B4. Prop 14.1 (same-direction correctors): the proof is wrong; true under a stronger hypothesis

- **The flaw.** Let a corrector $k$ have $v\in L_k$. Its stabilizer with $X$-part $v$ is $\pm X^vZ^{z_k}$, where $z_k$ is fixed by the shift formula modulo $L_k^\perp$. Two correctors share a stabilizer with $X$-part $v$ only if $z_k-z_l\in L_k^\perp+L_l^\perp=(L_k\cap L_l)^\perp$.
- Nothing forces this. Correctors with the same direction $v$ and generic phases $(-1)^{z_k\cdot x}$ share no stabilizer at all, so R5 says nothing about them.
- "Otherwise the sign can be flipped as in route 42 Lemma 6.1" has no content: without a common stabilizer there is no sign to compare.
- So "at most $2\kappa$ correctors serve both faces" does **not** follow from "$\le\kappa$ connecting directions".
- **What is true.** If the hypothesis names $\le\kappa$ connecting **stabilizers** $\pm X^vZ^z$ (the $Z$-part up to sign, per class of correctors), then the triangle argument gives $\le2$ correctors per stabilizer and the bound $r\ge2+f(a)+f(a')-2-2\kappa$ holds.
- The strengthened hypothesis prices even fewer adversaries than the text admits. Since this proposition is not used anywhere downstream, the damage is local.

## B5. Prop 15.1 (carrier-amplitude dichotomy under (NC$_1$)): Correct after one repair

**Step 1. Repair.** $\langle\hat t_1\vert\hat t_2\rangle=0$ is justified by "supports $ee$ versus $oo$". B2 proves this only on the flat $\{x_{O''}=0\}$. Globally, $t_1$ may have a GHZ-like direction $e_u+y$ with $u\in A$ and $y\subseteq O''$ of odd weight $\ge3$; B2's argument excludes such directions only inside $\mathbb F_2^{A\cup A'}$. Then $t_1$'s support meets several $(A,A')$-parity sectors, and it can overlap $t_2$.
- Fix: both carriers have dimension $\ge a+a'-2\gg D_0$, so by the Fact $\lvert\langle\hat t_1\vert\hat t_2\rangle\rvert\le2^{-(a+a'-2)/2}$ in a move-free decomposition.
- Carrying the extra $c_2\langle\hat t_1\vert\hat t_2\rangle$ term changes step 2 only by a factor $1+2^{-\Omega(m/\log m)}$. ✓

**Step 1 otherwise.** $\langle\hat t_1\vert\Phi\rangle=\langle P_{\mathcal K}\hat t_1\vert\Phi\rangle$ because $\Phi\in\mathrm{span}\,\mathcal K$. ✓

**Step 2.** $\lvert c_1\rvert+\lvert c_2\rvert\le12+\lVert\psi_\gamma\rVert$ is correct algebra. ✓
- **Improvement.** The same algebra with $\rho:=\max_i\lVert P_{\mathcal K}\hat t_i\rVert$ gives $(1-2\rho)(\lvert c_1\rvert+\lvert c_2\rvert)\le6+2\rho\lVert\psi_\gamma\rVert$.
- Step 3 only needs $\lvert c_i\rvert\le2^{(a+a'-2)/2}\cdot o(1)$.
- So **(NC$_1$) can be weakened to $\rho\le\tfrac12-2^{-(a+a')/5}$**: the correctors may capture almost half of each carrier's norm.

**Step 3.** $\lvert c_i\hat t_i(x)\rvert\le\lvert c_i\rvert2^{-d_i/2}$, with $d_1\ge(a-1)+(a'-1)$ from the classes and $d_2\ge a+a'-2$ from route 23 Lemma 3.1(b). This is $2^{-\Omega(m/\log m)}$. ✓

**Step 4.** A corrector is not active on $A$ or $A'$, so all of $A\cup A'$ are singletons in it. Two of its edges in $K_{A\cup A'}$ sharing a vertex would differ by a weight-2 direction inside $A\cup A'$, which is excluded. So it covers a matching. ✓

**Step 5.** $\lvert\mathcal K\rvert\ge a+a'-1$, so $r\ge a+a'+1$. ✓

**Scope (Sketch, my addition).** The argument does not use the split structure beyond three facts:
- (i) every term active on a thick-product block has dimension $\ge c'm/\log m-1$;
- (ii) all other terms see those blocks as singletons;
- (iii) near-orthogonality of the carriers, which follows from the Fact.

For the whole residual:
- Let $U$ be the union of the large blocks all of whose active terms have dimension $\ge c'm/\log m$, and $\mathcal C$ the set of those active terms. Then $\lvert\mathcal C\rvert\le2\cdot\#\text{blocks}\le2\log m/c'$.
- Summing the step-2 inequalities gives $(1-\lvert\mathcal C\rvert\rho-o(1))\sum\lvert c_j\rvert\le3\lvert\mathcal C\rvert+\lvert\mathcal C\rvert\rho\lVert\psi\rVert$.
- So **(NC) with $\rho\le c'/(4\log m)$ for every $\hat t\in\mathcal C$ gives $r\ge\lvert U\rvert-1+\lvert\mathcal C\rvert$.**
- This is Target T whenever $\lvert U\rvert\ge(\tfrac12+c/\log m)m$.

**Relation to (DL).** "(DL) plus an empty band of width $3\log_2r+10$ above $D_0$ implies (NC$_1$)" is plausible, but as written it is a **Sketch**:
- It cites route 23 Thm 22.1 with a single test vector.
- The mass estimate for Near supports ($\le\epsilon m\cdot16r^2$ points) and the Gershgorin bound for Far are right.
- The Schur-complement step is not written out, and "empty band" is an extra hypothesis, not a consequence.
- Label it "Sketch, conditional on route 23 Thm 22.1".

## Verdict

**Route 57 Part 6**
- **Lemmas 16.1, 16.2, 16.3: Correct.** The thin excess is $2c_1m^2/\log m$, not $O(m)$, and the proof treats it correctly.
- **Theorem 16.4: Correct, with four local repairs:**
  1. $\lambda\rho_0\notin\{\pm1\}$ belongs to the single/monochromatic branch;
  2. the case split must be read with the bound $2Q-S<(1+o(1))C/\log m$ in case 3;
  3. step 6 must bound all edges in $L$'s supports by $\lvert L\rvert m+4m+2s_1m+m^2/64$, not only $E^\ast$-edges;
  4. use $b-4$.
  
  Constants $C\le10^{-4}$, $c,c_1\le C/10$ are consistent. **This is a second, independent refereed proof of Target T under (NT), gain $c/\log m$.** It uses route 21/57 refereed material and route 23 Lemma 3.1(b), but none of route 64's Part 1 theorems. It also covers near-global blocks.
- **Theorem 17.1: Correct.** (R2) is now fully proved: a product term vanishes on $R_A$ by the class/evenness argument of A5. Harmonise the thick threshold ($c_1$ vs $c'$).

**Route 64 Part 3**
- **Lemma 11.1: Correct** given route 23 Lemma 16.1. "Common stabilizer direction" must mean a shared stabilizer, not a shared direction.
- **Lemma 12.1: Correct.** On $\{x_{O''}=0\}$ the carriers are single cosets ($ee$, resp. $oo$), so no global sector hypothesis is needed.
- **Lemma 13.1 and §13: Correct.** "Arbitrary unit multiples" should read "values in $c\{\pm1,\pm i\}$". Conj 13.2 is correctly a conjecture.
- **Prop 14.1: Wrong as proved.** A shared connecting *direction* does not give a shared stabilizer, so R5 need not apply. It is correct if the hypothesis is "$\le\kappa$ connecting stabilizers $\pm X^vZ^z$". It is not used downstream.
- **Prop 15.1: Correct modulo (NC$_1$), after one repair.** Carrier orthogonality must come from the Fact ($\le2^{-(a+a'-2)/2}$), not from global sector disjointness. The same algebra shows:
  - (NC$_1$) can be relaxed to $\max\lVert P_{\mathcal K}\hat t_i\rVert\le\tfrac12-2^{-(a+a')/5}$;
  - (Sketch) the argument extends to the whole residual: (NC) with $\rho\le c'/(4\log m)$ for all high-dimensional carriers of blocks covering $\ge(\tfrac12+c/\log m)m$ gives Target T.
- **"(DL) + empty band $\Rightarrow$ (NC$_1$)": Sketch**, conditional on route 23 Thm 22.1 and on the band hypothesis.

**State of Target T after routes 71/73/74/78.**
- (NT) now has two refereed proofs: route 64 Part 1 and 57 Thm 16.4.
- The residual is: thick products, product-dominated, $S\ge\tfrac12+\Omega(1/\log m)$, with every thick-product block single-carried of size $\le(\tfrac12+\epsilon)m+4$. The model is the split two-block sieve.
- In the model, Target T follows from the no-capture statement (NC$_1$) (relaxed to $\rho<\tfrac12$). This single-flat no-capture statement for flats of dimension $\Omega(m/\log m)$ is the cleanest open target.
