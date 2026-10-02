# Route 77: referee of route 21 Part VIII and route 56 Part 9, and the residual in one place

Pure reasoning, Read/Write/Edit only. Verdict labels: **Correct**, **Correct with fix**, **Gap**, **Wrong**.

Files refereed:
- (A) `21-slope.md` Part VIII (§22–23): Lemma 22.1, Thm 22.2, Lemma 23.1, Thm 23.2 and its constants.
- (B) `56-referee-pairblock.md` Part 9 (§32–33): Thm 32.1, Cor 32.2, and the balanced band §33.2–33.4.

Common setting: an optimal, move-free (hence block-coherent) decomposition $\psi_\gamma=D^m_2+\gamma\delta_0=\sum_{k\le r}c_ks_k$, even terms, $\lvert\gamma\rvert=O(m)$.
- Lemma 4.4 (route 21): a term's edges are either all within-class pairs (type i), or a disjoint union of products $A\times A'$ over a **matching of its parts** (type ii). Parts are its active classes and singletons.
- Lemma 15.1: every block of size $\ge3$ is active in $\le2$ terms.

## 1. (A) Lemma 22.1 — Correct

**Claim.** A non-carrier (of all huge blocks) covers $\le\lvert R\rvert$ edges between $R=[m]\setminus U_H$ and $U_H$.

**Check.**
- In a non-carrier every $x\in U_H$ is a singleton part, so type (i) covers no $R$–$U_H$ edge.
- In type (ii), such an edge lies in a piece $\{x\}\times P$ with $P$ a part contained in $R$. That piece has exactly $\lvert P\rvert$ edges, all of this kind.
- The parts are disjoint, so the total is $\le\sum_{P\subseteq R}\lvert P\rvert\le\lvert R\rvert$. ✓

**Carrier accounting (text after the lemma).**
- A part $P\subseteq R$ is never huge, so $\lvert P\rvert\le s_0$.
- A huge part $X_i$ lies in $\le1$ piece per carrier and has $\le2$ carriers, so pieces $X_i\times P$ contribute $\le2M_Hs_0$ in total.
- Singleton pieces $\{x\}\times P$ contribute $\le\lvert R\rvert$ per carrier, by the same disjointness.
- Type-(i) carriers cover within-class edges only, never $R$–$U_H$ edges. ✓

## 2. (A) Theorem 22.2 — Correct

**Count.** All $\lvert R\rvert M_H$ cut edges have value 1, so each is covered. Hence
$$\lvert R\rvert M_H\le\#\mathrm{nc}\cdot\lvert R\rvert+\lvert K\rvert\,\lvert R\rvert+2M_Hs_0,$$
which gives $\#\mathrm{nc}\ge M_H(1-2s_0/\lvert R\rvert)-\lvert K\rvert$. Since $r\ge\#\mathrm{nc}$, the displayed bound holds; in fact $r\ge M_H(1-2s_0/\lvert R\rvert)$, because $r=\#\mathrm{nc}+\lvert K\rvert$.

**Second claim.** With $s_0=c_1m/\log^2m$ and $\lvert R\rvert\ge(8c_1/c)m/\log m$:
$$\frac{2s_0M_H}{\lvert R\rvert}\le\frac{2c_1m^2/\log^2m}{(8c_1/c)m/\log m}=\frac c4\cdot\frac m{\log m}.$$
With $M_H>(\tfrac12+c/\log m)m$ this gives $r\ge(\tfrac12+\tfrac{3c}{4\log m})m-O(\log^2m)$, which is stronger than stated. ✓

**Convention change** (huge $:=>c_1m/\log^2m$).
- Route 21's Thm 16.2 needs all blocks $\le c_1m/\log m$; lowering the huge threshold only moves more configurations into the huge-block branch, so nothing earlier breaks.
- $\lvert K\rvert\le2\log^2m/c_1$. ✓

## 3. (A) Lemma 23.1 — Gap (fixable in the near-cover regime, with a changed conclusion)

**Claim.** A huge block $X$ ($b=\lvert X\rvert$) in no product piece has its $b(m-b)$ cut edges covered only by:
- non-carriers, at most $\min(b,m-b)$ each;
- carriers of other blocks, $\le2m$ in total;
- singleton pieces of carriers, $\le\lvert K\rvert m$.

This gives $\#\mathrm{nc}\ge\max(b,m-b)-o(m/\log m)$.

**The gap.** The per-non-carrier bound $\min(b,m-b)$ is wrong. In a non-carrier of $X$, a cut edge lies in a piece $\{x\}\times P$ with $x\in X$ and $P$ a part outside $X$. When $P$ is an active **pair-block**, the piece holds **2** cut edges. So a non-carrier can cover up to $b+c_k^{\rm out}$ cut edges, where $c_k^{\rm out}$ counts its active pair-blocks outside $X$; in general that is up to $\min(2b,m-b)$, not $\min(b,m-b)$. Large (non-huge) and huge partners $P$ are fine: those pieces only occur in $P$'s $\le2$ carriers and are covered by the lemma's second bullet. (That bullet also has a typo: "$\le2b$ per block" should be $\le2\lvert Y\rvert$; the total $\le2m$ is right.)

**Fix in the near-cover regime (the only place it is used).** Here $\lvert R\rvert<\delta'm/\log m$, and every block outside $U_H$, in particular every pair-block, lies in $R$. So $c_k^{\rm out}\le\lvert R\rvert/2$, and each non-carrier covers
$$\le\ \min\big(b+\tfrac{\lvert R\rvert}2,\ m-b\big)$$
cut edges. Hence
$$\#\mathrm{nc}\ \ge\ \frac{b(m-b)-O(m\log^2m)}{b+\lvert R\rvert/2}.$$

**Consequence for Thm 23.2(a).** Case (a) needs $\#\mathrm{nc}>(\tfrac12+\epsilon)m$ for $b\le(\tfrac12-\eta)m$, i.e.
$$b\big(\tfrac12-\beta-\epsilon\big)\gtrsim\big(\tfrac14+\tfrac\epsilon2\big)\lvert R\rvert,\quad\beta=b/m,\qquad\text{hence}\qquad b\ \gtrsim\ \frac{\lvert R\rvert}{4(\eta-\epsilon)}\ \ge\ \frac{\delta'}{4(C-1)c}\,m=\frac{2c_1}{(C-1)c^2}\,m=:\kappa m .$$
- **So (a) holds only for $\kappa m\le b\le(\tfrac12-\eta)m$**, where $\kappa$ is a constant (small when $c_1\ll c^2$) but not $o(1)$.
- **Huge blocks with no product slot and $c_1m/\log^2m<b<\kappa m$ are not excluded.** This does not create a new obstruction: the residual still needs thick products elsewhere (my Thm 16.4, see §7). But the statement "every huge block lies in a product piece" must be weakened to "every huge block of size $\ge\kappa m$".

## 4. (A) Theorem 23.2 (b) and (c) — Correct with constant fixes

**(b): $X$ in no product, $b\ge(\tfrac12-\eta)m$.**
- By §3's fix, capacity per non-carrier is $\le\min(b+\lvert R\rvert/2,\ m-b)\le(\tfrac12+\eta)m+O(m/\log m)$. The deficiency is $O(\eta m^2)$, provided $\delta'\lesssim C c$, i.e. $c_1\lesssim c^2$.
- Near-tightness leaves all but $O(\eta m)$ non-carriers carrying $\ge\tfrac14\min(b,m-b)$ cut edges.
- **Dimension:** route 21 says "a matching of $p$ edges forces dimension $\ge p-1$". With pair-block partners a piece may hold 2 edges, so the right statement (route 23 Lemma 3.1(b)) is dimension $\ge\#\text{pieces}-1\ge p/2-1$. The floor becomes $\approx m/16$ instead of $m/9$. Windows should be taken in $[m/36,m/18)$; there are still $\Theta(m/\log m)$ of them. **Harmless.**
- **Step 5, carriers of other blocks lying below the window.** A block $Y$ whose carrier has dimension below $m/18$ has $\lvert Y\rvert<m/18$. Its $\le2$ carriers cover $\le2\binom{\lvert Y\rvert}2+2\lvert Y\rvert\max\lvert Y'\rvert$ edges. Summed over such $Y$ this is $\le m^2/18+m^2/9=m^2/6<N/2$. So $\lvert E'\rvert\ge N/2-o(m^2)$ still holds. ✓
- **Verdict (b): Correct with the constant fix.**

**(c): $X$ in a product, $b\ge(\tfrac12-\eta)m$.**
- **The product slot vanishes on $R_X=\{x_{[m]\setminus X}=0\}$** (checked). Take the class-parity map $\rho$. The product carrier's flat maps into $\varepsilon_X+\varepsilon_P+\bar U$, with $\bar U$ of minimum weight $\ge3$ (route 21 Lemma 4.4's proof). A point of $R_X$ maps to $0$ or $\varepsilon_X$, which would put $\varepsilon_X+\varepsilon_P$ or $\varepsilon_P$ in $\bar U$: weight 2 or 1, impossible. ✓
- So $X$ is carried on $R_X$ by $\le1$ term. The dimension-forcing version is route 21's Lemma 19.2 in its **$y$-edge form**: all $\binom{b-4}2$ weight-6 slice points are nonzero, correctors cover matchings of them, and tightness forces near-perfect matchings, hence dimension $\ge(b-4)/4-1$. (My Prop 2.1(i) point-slice version gives the same count but not the dimension; route 21 correctly cites its own $y$-edge form.)
- Single carrier: $r\ge b-4$ (route 56's fix to my Cor 2.2). So a contradiction if $b\ge(\tfrac12+\epsilon)m+5$; otherwise tight.
- **Step 5:** $L$ consists of $O(\eta m)$ correctors (each $\le m$ edges) plus low carriers of small blocks ($\le m^2/6$ as in (b)). $X$'s own carrier has dimension $\ge b-1$ and lies in $H$. ✓
- **Verdict (c): Correct** (it is route 64's Prop 9.1, now with constants).

**Product-graph remarks and Conjecture 23.3.**
- The product graph on huge blocks has maximum degree 2 (each block has $\le2$ slots). ✓
- The 4-cycle count ($r\ge m/2$, tight, closed by (b)-type tightness) is plausible, but I did not re-derive it.
- The product-triangle reduction is correct as stated. With every block in two products, all carriers vanish on every $R_{X_i}$ (as in (c)), so the non-carriers alone realise $\bigoplus_iD^{X_i}_2$ on $\bigcup R_{X_i}$, classless on every block.
- Conj 23.3 is well posed.

## 5. (B) Theorem 32.1 and Corollary 32.2 — Correct

**Per-term bound.**
- Pair-blocks are disjoint from the big blocks, so $c_t\le o/2$.
- Pieces made only of small parts and singletons carry $\le c_t+\tfrac m2\le\tfrac{m+o}2$ edges: charge 2 per pair-block and $\tfrac12$ per singleton, as in route 21 Prop 12.2(a). ✓
- Small large blocks (size $3..s_1$) add $\sum x_t\le2s_1m$ (each is active in $\le2$ terms). ✓
- **Big parts.** Only their $\le2$ carriers have them as parts.
  - Within-class edges of big blocks, and big$\times$big pieces, lie inside $H$: $\le\binom h2$ **as a set**, which is all the count needs. ✓
  - Big$\times$small pieces: $\le\lvert A\rvert s_1$ per carrier, $\le2hs_1$ in total. Singleton partners are included ($\lvert P\rvert=1$). ✓

**Count and algebra.**
- $N\le\binom h2+2hs_1+2s_1m+r\tfrac{m+o}2$, so $r\ge\frac{m(m-1)-h(h-1)-4s_1(h+m)}{m+o}$. The paper's "$8ms_1$" is a valid overcount, and $m+o=2m-h$. ✓
- $m(m-1)-h(h-1)=(m-h)(m+h-1)$, and $\frac{o(m+h)}{2m-h}-\frac m2=\frac{2(m-h)(m+h)-m(2m-h)}{2(2m-h)}=\frac{h(m-2h)}{2(2m-h)}$. ✓

**Cor 32.2 (concavity).**
- Put $u=2(2m-h)$. Then $h=(4m-u)/2$ and $m-2h=u-3m$, so $G=\frac{h(m-2h)}{u}=\frac{(4m-u)(u-3m)}{2u}=\tfrac12\big(-u+7m-\tfrac{12m^2}u\big)$. This is concave in $u$, hence in $h$.
- Endpoint values: $\approx\tfrac{c_1}4\tfrac m{\log m}$ at $h=c_1m/\log m$, and $\approx\tfrac C3\tfrac m{\log m}$ at $h=\tfrac m2-\tfrac{Cm}{\log m}$. ✓
- It needs only Lemma 5.1 (i.e. Lemma 15.1, which requires the block double kill in the move set) and Lemma 4.4. **No assumption (A), no triple terms.** ✓
- Checks: $D^6_2$ ($h=6=m$) gives a negative gain and no claim. ✓

## 6. (B) The balanced band §33.2–33.4 — Correct (modulo the stated re-run)

- **Deficiency.** Define it with $\tilde e_t$ = edges touching $O$ in *small-part* pieces. Then $0\le\tfrac{m+o}2-\tilde e_t$ always, which avoids negative carrier deficits.
  - $\sum_t\tilde e_t\ge N-\binom h2-O(s_1m)$, and $r\le(\tfrac12+\epsilon)m$, give
  $$\sum_t\Big(\tfrac{m+o}2-\tilde e_t\Big)\le\tfrac h2\big(h-\tfrac m2\big)+\tfrac\epsilon2m(2m-h)+O\big(\tfrac{m^2}{\log^2m}\big).$$
  - Check: $\tfrac m2\cdot\tfrac{2m-h}2-\tfrac{m^2}2+\tfrac{h^2}2=\tfrac h2(h-\tfrac m2)$. ✓
- **§33.2's $\sqrt m$ floor, and its correction in §33.3.** Right: coverage $\ge m/4$ forces only dimension $\ge\sqrt{m/2}$ via $e(d)$, which gives too few windows. The correction to Part 8's (DL) is itself correct.
- **§33.4 linear floor.**
  - From $\tilde e_t\le e^{\rm small}_t\le c_t+\tfrac m2+x_t$ and $\tilde e_t\ge\tfrac{m+o}2-\Delta_t$: $c_t\ge\tfrac o2-\Delta_t-x_t$. ✓
  - Excluding $\Delta_t\ge o/4$ and $x_t\ge o/8$ gives $c_t\ge o/8$, hence dimension $\ge o/8\approx m/16$ (independent pair-block directions). ✓
  - The exclusions number $\le\frac{4}{o}\big(\tfrac{C'}4+\tfrac c2\cdot\tfrac32\big)\tfrac{m^2}{\ln m}+O(m/\log^2m)$. With $o\approx m/2$ this matches the paper's $(2C'+8c)m/\ln m$ up to the bookkeeping of $\epsilon$. ✓
  - Windows below $m/16$: $\approx\tfrac{m\ln2}{32\ln m}$. So an empty window exists for $2C'+8c<\ln2/32$. ✓
- **The finish still has to be re-run** (window, Gershgorin via the Fact, mass $\le2^{-6}$, fidelity with $\lvert E'\rvert\ge N/2$). The one point to watch is low carriers of big blocks of size $<m/16$. Their coverage is $\le m^2/6<N/2$, as in §4(b). ✓
- **Band edges.** Cor 32.2 works for any $C>0$ (the gain scales with $\min(c_1/4,C/3)$). So choosing $C=C'$ small leaves no gap between Cor 32.2 and the band. ✓

**Verdict (B): Thm 32.1 Correct, Cor 32.2 Correct, balanced band Correct** (Proved modulo re-running the refereed finish with floor $m/16$, and my step-5 carrier check).

## 7. The residual, in one place

Everything below is within move-free, block-coherent, optimal decompositions of $D^m_2+\gamma\delta_0$ at some stage of route 21's induction ($\lvert\gamma\rvert=O(m)$). Target T means $r\ge(\tfrac12+c/\log m)m-O(1)$.

**Closed configurations, with sources.**
1. All blocks of size $\le2$: route 21 Thm 14.1 (Refereed, route 56 Part 1).
2. All blocks of size $\le c_1m/\log m$: route 21 Thm 16.2 (Refereed, route 56 §9).
3. A near-global block ($b\ge m-c_3m/\log m$): route 21 Thm 19.3 (Refereed, route 62).
4. **No thick product piece**, any number and sizes of blocks: route 57 Thm 16.4 (= route 64 Cor 3.3 + Prop 4.1). *Not yet refereed*: routes 73/74 are checking route 57 Part 5, and Part 6 should go with it.
5. **Total big-block size $h\le\tfrac m2+C'm/\log m$** (big means size $\ge m/\log^2m$): route 56 Cor 32.2 plus the band §33.4 (this referee: Correct).
6. **Huge blocks (size $>c_1m/\log^2m$) of total $M_H>(\tfrac12+c/\log m)m$ that leave $\lvert R\rvert\ge\delta'm/\log m$ vertices outside**: route 21 Thm 22.2 (this referee: Correct).
7. In the near-cover regime ($\lvert R\rvert<\delta'm/\log m$), any huge block $X$ with:
   - no product slot and $\kappa m\le b\le(\tfrac12-\eta)m$ (Thm 23.2(a) as corrected in §3);
   - no product slot and $b\ge(\tfrac12-\eta)m$ (Thm 23.2(b), Correct with constant fixes);
   - a product slot and $b\ge(\tfrac12-\eta)m$ (Thm 23.2(c), Correct).

**Theorem R (the residual; follows from 1–7).** If Target T fails at some stage, the move-free decomposition there has all of the following.
- **(R1) Majority and near-cover.** The huge blocks $X_1,\dots,X_h$ cover all but $<\delta'm/\log m$ vertices (by 5 and 6; in particular $h\ge m/2+C'm/\log m$). This is route 56's majority-sieve regime, sharpened to near-cover by 6.
- **(R2) Thick products exist** (by 4): some term matches two blocks, both of size $>c_1m/\log m$.
- **(R3) No large block.** Every huge block has size $<(\tfrac12-\eta)m$ (by 7(b), 7(c) and 3). Hence there are $\ge3$ huge blocks, since two blocks of size $<(\tfrac12-\eta)m$ cannot cover $m-O(m/\log m)$ vertices.
- **(R4) Product saturation, up to small blocks.** Every huge block of size $\ge\kappa m$ lies in at least one product piece (by 7(a) as corrected). Huge blocks of size in $(c_1m/\log^2m,\kappa m)$ may lack product slots.
- **(R5)** The product graph on the huge blocks has maximum degree 2, so it is a union of paths and cycles (Lemma 15.1).

**Answer to the question asked.** Yes: together with my Thm 16.4/17.1, route 21 Part VIII and route 56 Part 9 leave **exactly the product-saturated majority-sieve residual**. There is one amendment: saturation is proved only for blocks of size $\ge\kappa m$, because of the gap in Lemma 23.1. Route 56's majority-sieve residual ($h\ge m/2+C'm/\log m$) is strictly larger than route 21's (near-cover plus saturation), and route 21's description is the sharper one.
- **Model:** route 21's **product triangle** (three blocks of size $m/3$, pairwise joined by thick products). All carriers vanish on every block region, so the non-carriers must realise $\bigoplus_iD^{X_i}_2$ classlessly.
- **Closing statement needed:** route 21's Conjecture 23.3 (classless direct sums need $(\tfrac12+c/\log M)M$ terms), or route 64's Conj 13.2 (joint face-junk rank). They are the same question for this model.

**Note on route 64's split two-block sieve.** It is no longer residual: (R3) forces $\ge3$ blocks, and route 21's Thm 23.2(c) covers two blocks of size $\approx m/2$. The earlier $0.45m+0.45m$ version leaves $0.1m$ outside the huge blocks, which violates the near-cover condition of (R1), so Thm 22.2 closes it.

## Verdict

- **(A) route 21 Part VIII.**
  - Lemma 22.1: **Correct**.
  - Thm 22.2: **Correct** (in fact $r\ge(\tfrac12+\tfrac{3c}{4\log m})m-O(\log^2m)$).
  - **Lemma 23.1: Gap.** A non-carrier covers up to 2 cut edges per piece with a pair-block partner, so the per-term bound is $\min(b+c_k^{\rm out},m-b)$, not $\min(b,m-b)$. In the near-cover regime, pair-blocks lie in $R$, so the fixed bound is $\min(b+\lvert R\rvert/2,m-b)$. Also a typo: "$2b$ per block" should be $2\lvert Y\rvert$.
  - **Thm 23.2(a): holds only for $b\ge\kappa m$**, with $\kappa=2c_1/((C-1)c^2)$ a constant, which is small if $c_1\ll c^2$.
  - Thm 23.2(b): **Correct with constant fixes** (dimension floor $\approx m/16$ via $\#\text{pieces}-1$, windows in $[m/36,m/18)$, low-carrier coverage $\le m^2/6$).
  - Thm 23.2(c): **Correct** (the product slot vanishes on $R_X$ by the $\rho$-weight argument; the $y$-edge slice tightness gives the dimension).
  - Conj 23.3 is well posed.
- **(B) route 56 Part 9.** Thm 32.1 **Correct** (with a valid overcount). Cor 32.2 **Correct** (concavity re-derived). Balanced band §33.4 **Correct**, modulo re-running the refereed window/fidelity finish with floor $m/16$. The low-carrier edge check is supplied here. §33.3's correction of (DL) to a linear floor is right.
- **The residual (Theorem R).** Exactly the product-saturated, near-cover majority sieve:
  - huge blocks covering all but $O(m/\log m)$ vertices;
  - all of size $<(\tfrac12-\eta)m$, so at least three of them;
  - thick products present;
  - every block of size $\ge\kappa m$ in a product piece;
  - product graph of maximum degree 2.
  
  The model is the product triangle, and the closing statement is Conj 23.3 = Conj 13.2 (classless direct-sum / joint face-junk rank).

