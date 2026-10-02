# Route 74: referee of route 57 Part 5 (§12–15): coverage slack, one huge block

Read/Write/Edit only; pure reasoning. Verdicts: **Correct** / **Gap-fixable** / **Wrong**.

Setting (57 §13):
- a move-free block-coherent decomposition with $r\le(\tfrac12+\epsilon)m$;
- a unique block $B$ of size $b>s_1=c_1m/\log^2m$, with every other block $\le s_1$;
- $m'=m-b\ge c_3m/\log m$.

## 1. §12 (why per-term value arguments fail): Correct, as motivation

- The two traces of a term have direction spaces $U\cap\mathbb F_2^{B\setminus T}$ and $U\cap\mathbb F_2^O$, supported on disjoint coordinates. The zipper $v=p+q$ has $p\supseteq T$, so $v$ lies in neither and the three pieces are independent. So $\dim U\ge\dim(U\cap\mathbb F_2^{B\setminus T})+\dim(U\cap\mathbb F_2^O)+1$. ✓
- A matching of size $t$ in one coset forces $\ge t-1$ directions, since the differences $e_i+e_j+e_k+e_l$ of disjoint edges are independent. So "near-perfect on both sides implies dimension $\gtrsim b/4+(m-b)/4$" holds, with room to spare. ✓
- Item 2 ("no per-term contradiction from values") is a heuristic, not a theorem. That is harmless: nothing later uses it.

## 2. Lemma 13.1 (coverage-slack identity): Correct

**Step 1 (what non-carriers must cover).**
- Every edge where the carriers' sum is $\ne1$ needs a non-carrier. That is:
  - all $bm'$ cross edges. By Lemma 4.4, a type-(i) carrier covers only within-class edges. Type-(ii) carriers are deferred to Thm 14.1(a), not "13.2" as the text says; see §4.
  - all O-edges except the $O(m+s_1m')$ that carriers cover inside $O$. These are pair-blocks and the within-class edges of blocks of size $\le s_1$. The text writes this as $O(m)$; it is really $O(m+s_1m')$, absorbed by the $2s_1m'$ term.
  - the $V_B$ edges inside $B$.
- So $E_{nc}\ge V_B+bm'+\binom{m'}2-O(m+s_1m')$. ✓

**Step 2 (capacity).**
- Non-carriers see $B$'s vertices as singletons.
- Charging 2 per active pair-block and $\tfrac12$ per singleton gives $e_k\le c_k+\tfrac m2+x_k$.
- The excess comes from O-blocks of size in $[3,s_1]$. Each is active in $\le2$ terms, and each costs $\le s_1\lvert P\rvert$ per slot. So $\sum x_k\le2s_1m'$. ✓
- Also $c_k\le m'/2$, since active pair-blocks of a non-carrier are disjoint and lie in $O$. So $\delta_k\ge0$. ✓

**Steps 3–4 (combine and evaluate).**
- $\sum_{\mathcal N}\delta_k\le\lvert\mathcal N\rvert\tfrac{m+m'}2-E_{nc}+2s_1m'$. The coefficient of $\lvert\mathcal N\rvert$ is positive, so $\lvert\mathcal N\rvert\le(\tfrac12+\epsilon)m$ may be substituted. ✓
- The identity $\tfrac m2\cdot\tfrac{m+m'}2-bm'-\tfrac{m'^2}2=\tfrac{(m-m')(m-2m')}4=\tfrac{b(b-m')}4$ holds (expand with $m=b+m'$). The coordinator's check agrees. ✓

**Cor 13.2: Correct.**
- $\#\{k\in\mathcal N:c_k<m'/4\}<4S/m'$, since each such term has $\delta_k>m'/4$.
- Disjoint active pair-blocks $\{u,v\}$ give independent directions $e_u+e_v$, so $\dim\ge c_k$. ✓

## 3. Theorem 14.1 (unique huge block, gain $1/\log^3m$): Correct after three local fixes

**Case assignment.**
- Prop 2.1's sub-case "$\lambda\rho_0\notin\{\pm1\}$", where nothing vanishes, gives $\omega_B\ge b-5$. It belongs with (a)/(b) ($r\ge b-O(1)$), not with (c).
- "Bichromatic" in (c) should mean $\lambda\rho_0=\pm1$ with both colour classes nonempty. Only then do the carriers vanish on a whole edge class.
- The odd-coset case, and a sieve pair with only one support containing $\mathrm{Even}(B)$, fall under (a). ✓
- Constants: route 62 found Cor 2.2 off by one, so read $b-4$ and $q-4$ throughout. This does not matter.

**Fix 1: case (a), "no type-(i) carrier", is not a contradiction.**
- The claim is $S\le-\tfrac{bm}4+\epsilon m^2+O(s_1m)<0$, justified by "$b>s_1\gg\epsilon m$". That justification is wrong: for $s_1<b\lesssim8s_1$, the $2s_1m'$ term (and the type-(ii) carriers' $\le2bs_1$ cross edges) is at least $bm/4$.
- The fix is to drop "contradiction" and note that $S=O(\epsilon m^2+s_1m)$, which is all the window step uses.

**Fix 2: the $O(bs_1)$ cross edges of a type-(ii) carrier.**
- As written, $X=O(\epsilon m^2/m'+s_1+m/m')$ silently turns $O(bs_1)$ into $O(s_1m')$. That would fail for $m'\approx c_3m/\log m$: $4bs_1/m'$ could be $\Theta(m/\log m)$, far more than the $c_3m/(9\log^2m)$ windows.
- It is fine because type-(ii) carriers occur only in case (a) (or in (d)). There $r\ge b-4$ forces $b\le(\tfrac12+\epsilon)m+4$, so $m'\ge m/2-\epsilon m-4$ and $bs_1/m'=O(s_1)$.
- In cases (b) and (c) the carriers are a sieve pair, both of type (i), so they cover no cross edges and the loss really is $O(s_1m')$. The text should say this.

**Case (c): the vanishing-edge bound is correct.**
- $V_B\ge\min\big(pq,\binom p2+\binom q2\big)\ge pq-\tfrac b2$, since $\binom p2+\binom q2-pq=\tfrac{(q-p)^2-b}2$.
- With $q\ge b/2$ and $p\ge\tfrac{b-m'}2-\epsilon m-4$, this gives $V_B\ge\tfrac{b(b-m')}4-\tfrac{\epsilon bm}2-O(b)$.
- So $S=O(\epsilon m^2+m+s_1m')$. ✓

**Window count: Correct.**
- $X\le4S/m'\le C'\big(\epsilon m\log m/c_3+\log m/c_3+s_1\big)$.
- There are $\ge m'/(9\log_2m)\ge c_3m/(9\log^2m)$ windows in $[D_0,m'/4)$.
- With $\epsilon=c'/\log^3m$, one window is empty once $c'\ll c_3^2$ and $c_1\ll c_3$. ✓
- Case (d) ($b\le m'$, so $m'\ge m/2$) is fine as written. ✓

**Fix 3: the Finish step's bound on carriers is wrong in case (c).**
- The text says "in cases (a)–(c), $b\le(\tfrac12+\epsilon)m+3$". In (c) only $q$ is bounded, and $b=p+q$ can be as large as $m-c_3m/\log m$.
- Correct argument: $B$ is a class of each type-(i) carrier, so each has $\dim\ge b-1$.
  - A carrier lies below the empty window only if $b-1<m'/4$, i.e. $b<m/5+1$. Then $\binom b2\le N/25+O(m)$.
  - Otherwise the carriers are in $H$ and cost nothing.
- Also, the low non-carriers cover $\le Xm+\sum x_k\le Xm+2s_1m'=o(m^2)$, not just $Xm$.
- With these, $\lvert E'\rvert\ge N/2$ and fidelity finishes as in route 21 Thm 14.1 (refereed, route 56). ✓

**Scope.**
- With a unique huge block, every other block is $\le c_1m/\log^2m<c'm/\log m$. So there are **no thick products**, and Thm 14.1 is a special case of hypothesis (NT).
- Route 64 Part 1 (refereed in route 71) and 57's own Thm 16.4 already give the stronger gain $1/\log m$ there. Thm 14.1 is therefore an independent, weaker confirmation, correct with the fixes above.

## 4. §15 (several huge blocks)

- **Without product carriers (Sketch in §15): superseded.** This is the "(NT), several blocks" case. It is written out in full, with gain $1/\log m$, in:
  - route 64 Thms 1.1, 2.3, 3.2, Prop 4.1 and Cor 3.3 (refereed, route 71, with the step-5 fix for non-carrier matchings and $c_0\le1/500$);
  - independently, 57 Part 6 Thm 16.4.
  
  Lemma 16.2 reduces to Lemma 13.1 for one block: $(2Q-S)m^2/4=b(b-m')/4$, which I checked. So **nothing remains to be written for this case.** Thin product carriers ($\min$ side $\le c_1m/\log m$) are included in (NT).
- **With product carriers.**
  - The model ($t_1,t_2$ type (i) on $B_1,B_2$; $t_3$ the product $B_1\times B_2$; $b_i=m/2$) is correctly analysed. The carriers cover all edges, so the coverage slack vanishes, and counting gives only $m/2+O(1)$. ✓
  - This is exactly route 73's residual. In route 73's classification the model sits at the boundary $a\approx m/2$, and it is excluded only through route 64 Prop 9.1 (Sketch): a single-carried block of size $\ge(\tfrac12-\eta)m$.

## 5. What remains for Target T (combining routes 71, 73, 74)

Target T holds except possibly when **all** of the following hold:
1. some term has a **thick** product piece $A\times A'$ with $a,a'>c'm/\log m$;
2. the huge blocks have total size $>(\tfrac12+c/\log m)m$ (route 21 Thm 20.2);
3. the configuration is product-dominated: $2(Q+\pi)-S\ge c_0/\log m$ (route 64 Thms 7.1, 7.2);
4. every block lying in a thick product is single-carried on its region, so $a\le(\tfrac12+\epsilon)m+4$. With Prop 9.1 (Sketch), in fact $a<(\tfrac12-\eta)m$.

The single-huge-block case (this route) and the (NT) several-block case (route 71) are closed. **The only open configuration is product carriers across several huge blocks, as above: the split two-block sieve, route 64 Conj 10.1/13.2.** The only unrefereed ingredient on the closed side is the Prop 9.1 constants.

## Verdict

- **§12: Correct** (motivational; item 2 is heuristic).
- **Lemma 13.1: Correct.** Carriers' O-edges are $O(m+s_1m')$, not $O(m)$, which is absorbed. "Handled in 13.2" should read "handled in Thm 14.1(a)". The algebraic identity checks.
- **Cor 13.2: Correct.**
- **Theorem 14.1: Correct after three local fixes** (Gap-fixable, none structural):
  1. In case (a), "no type-(i) carrier" is not a contradiction for $b\lesssim8s_1$. Replace it with $S=O(\epsilon m^2+s_1m)$.
  2. The $O(bs_1)$ type-(ii) cross edges are harmless only because case (a) forces $m'\ge m/2-O(\epsilon m)$. Say so. Also, $\lambda\rho_0\notin\{\pm1\}$ belongs to (a)/(b), not (c).
  3. In the Finish step, "$b\le(\tfrac12+\epsilon)m+3$ in (a)–(c)" is false in (c). Use instead that carriers have $\dim\ge b-1$, so they are low only if $b<m/5+1$.
- **Scope:** Thm 14.1 is a special case of (NT). It is superseded by route 64 Part 1 and 57 Thm 16.4, both with gain $1/\log m$.
- **§15:** the "no product carriers" case is already written out and refereed (route 64 Part 1 via route 71; 57 Part 6). The product-carrier model is correctly identified as the obstruction.
- **What remains for Target T:** only thick product carriers across several huge blocks, in the product-dominated regime, with total huge size $>(\tfrac12+c/\log m)m$ and each thick-product block single-carried of size $\le(\tfrac12+\epsilon)m+4$ (or $<(\tfrac12-\eta)m$ given Prop 9.1). That is the split two-block sieve.
