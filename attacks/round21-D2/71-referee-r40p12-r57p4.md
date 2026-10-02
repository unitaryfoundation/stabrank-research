# Route 71: referee of route 40 Part 12, route 57 Part 4, and route 64 §0–6

Read/Write/Edit only; pure reasoning. Verdicts: **Correct** / **Gap-fixable** / **Wrong**. (Also done first: `63` now states its hypothesis as (T); see §4.)

## 1. Route 40 Part 12

**Entry 41 (literature).** The regime argument (b) is right: two $m$-subspaces of $\mathbb F_2^d$ meet in dimension $\ge2m-d$. So for heavy pieces ($m\ge d-a$) the "contained in a common space" alternative is witnessed by $F$ itself, with codimension $\le a$. The stability theorems are indeed irrelevant (size far below star size). ✓ I did not check the citations.

**Theorem 42.1: Correct.**
- Pieces $\tau_j$ are restrictions of low terms to $F$, of dimension $m_j\ge d-A$.
- The overlap with the target is $2^{-d/2}$ or $0$: the direction space of $A_j\cap F$ is exactly $L_j\cap L_F$ (route 58), and post-R5 relative phases are nondegenerate or twisted.
- Pairwise overlaps inside $F$: the pair's relative Hessian is nondegenerate or corank-1 on $L_i\cap L_j$. Restricted to $L_i\cap L_j\cap L_F$, of codimension $\le d_i-m_i<A$ in $L_i\cap L_j$, the radical is $\le A+1$. (The text's $1+2A$ via Lemma 33.1 is a safe overestimate.) So overlaps are $\le2^{-(d-A-\rho)/2}$.
- Then either Gershgorin gives $G\succeq\tfrac12$ and capture $\le2N2^{-d}$, or $4N^22^{A+\rho-d}\ge1$. ✓

**Theorem 43.1: Correct.**
- $\lVert P_Le_0\rVert^2\le\lvert U_L\cap F\rvert2^{-d}\le N2^{-(A+g)}$ (light pieces have dimension $<d-A-g$). ✓
- $\lVert P_L\tau_j\rVert^2\le N2^{-g}$, and $\lVert\mathrm{Gram}(P_L\tau_H)\rVert\le N^22^{-g}\le\tfrac1{16}$ since $g=2\log_2r+4$. ✓
- If $G_H\succeq\tfrac12$: $\mathrm{Gram}(w)\succeq\tfrac7{16}\ge\tfrac38$, and $\lvert\langle w_j|e_0\rangle\rvert\le2^{-d/2}+\sqrt{N2^{-g}\mathrm{cov}_L}$. Otherwise the trivial bound applies. ✓
- Totals $\le2\mathrm{cov}_L+6N2^{-d}+4N^22^{3A+1}2^{-d}$. ✓

**Cor 43.2: Correct**, with one clarification. The sum is over **all** $\le r$ flats of dimension $>\ell$, not only band flats. For flats with $d>\ell+g$, every piece has codimension $>g$, so the window $(0,g]$ is automatically empty ($A_F=0$, no heavy pieces). Then:
- cover terms: $\le2r\cdot N2^{-g}\le\tfrac18$;
- the rest: $\le r(6r+8r^{2+3C})2^{-\ell}\le\tfrac1{16}$ with $\ell=(3C+3)\log_2r+8$.

So $\lVert P_{lo}S_{hi}\rVert^2\le\tfrac3{16}$, which gives (H$_{23}$) and then $\tfrac23n-O(\log n)$ via route 23 Thm 23.1 with $\ell=O(\log r)$. ✓ (This uses the per-flat localisation, route 23 Prop 31.1, refereed in `58`.)

**"Conj 40.2 is unnecessary": Correct, in this sense.** Webs of heavy pieces with $A=O(\log r)$ are handled by 42.1 whatever their web structure, since $F$ itself is the coset. Mixed families with a codimension gap are handled by 43.1. The residual is no longer a subspace-EKR statement but the **codimension staircase** (Conj 44.1). So Conj 40.2 is superseded by Conj 44.1, not simply removed.

## 2. Route 57 Part 4

**Lemma 9.1.**
- (b)–(e): Correct. In (e), a double term contains $p=1_T+e_i+e_j$ (with $x_O=0$) and $q\in F'$, so $v=p+q$ has $\lvert v_B\rvert=6$ and $v_O$ even. Double terms meet $S_{ee}$, and are pure or mixed.
- (b) should read $f(m-b)\ge\lceil(m-b-1)/2\rceil$. That is harmless.
- **(a): Gap-fixable.** In the odd-coset case, and in the single/monochromatic sub-case where the carriers **vanish** on all edges of $B$, **no $y$-edge is required on $F_T$**. The carriers vanish there too, because $y$-edges have even $B$-parity and the vanishing rule is the same. So $\mathcal C_B$ as defined (correctors of required $y$-edges) can be **empty**.
  - **Fix:** in those sub-cases replace $\mathcal C_B$ by the $\ge b-1$ non-carriers covering the internal edges of $K_B$ on $F_B$.
  - Step 1 of Thm 10.1 then needs the double terms redefined as terms meeting both $F_B$ (at an internal edge) and $F'$. Their direction $v$ has $\lvert v_B\rvert=2$ and $v_O$ even, and the same pure/mixed dichotomy and count go through.

**Theorem 10.1: Correct under (A) and the triple-term bound, with the fix above.**
- Step 2's deficit $\le\tfrac{b-4}2(\delta m+\tfrac52)$ is right, so $\le2\delta m+5$ correctors are low-coverage.
- Step 3 applies Lemma 4.1 on the face $F'$. This is legitimate: restriction does not enlarge classes, blocks inside $O$ have size $\le s_0$ by (A), and each is active in $\le2$ terms. It gives $\ell\le4\delta m+8s_0+O(1)$.
- Step 4 counts: few terms outside $\mathcal C_B\cup\mathcal C_O$, and windows in $[D_0,s/5)$ number $\ge s/(11\log_2m)$.
- Step 5 is route 21 steps 4–6. The low terms cover $\le Xm+2s_0m$ edges. ✓

**Remark 10.2: Correct** as a conditional (the $1/\log^2$ induction runs as in `63` with $\varphi=\tfrac x2+\tfrac{cx}{\log^2x}$).

**Cor 11.1: Correct** (contrapositive).

**Superseded.** Assumption (A) (no second huge block in $O$) excludes thick product pieces. Route 64 below proves Target T in the whole non-thick-product range without (A) and without a triple-term bound. So 57 Part 4 is now subsumed, apart from its structural description of triple terms.

## 3. Route 64 §0–6

**Theorem 1.1: Correct** (extending my route-69 check), including the key claim that **carriers cannot cover cross edges without product pieces**.
- A carrier of type (i) covers only within-class edges.
- A carrier of type (ii) meets cross edges only through the piece matching its block with one other part: $\le2\lvert B\rvert$ edges unless that part is large (a product piece).
- Non-carriers see $B$'s vertices as singletons, so their cross edges are $1\times1$ or $1\times2$ pieces, already inside the charge $c_k+\tfrac m2$.

**Lemma 2.1: Correct.**
- Route 23 Lemma 3.1(b) gives $d\ge\sum(\lvert A\rvert+\lvert A'\rvert-1)-1$.
- Edges per unit of contribution are $\le4$ for small pieces and $\le2$ for large×small pieces.

**Lemma 2.2: Correct.** Slack is $\ge3m/8$ for under-used terms because $S\le1$. The bracket is $\le m^2(\tfrac{2Q-S}4+\epsilon)+4.5m$.

**Theorem 2.3: Correct, with one omission in step 5.** A non-carrier $L$-term can also cover a **matching inside each large block**, which is not counted in $e^{\rm out}$. Add $\le\lvert L\rvert\cdot\tfrac m2$. That is still $o(m^2)$, so $\lvert E'\rvert\ge N/2$ stands. The window count needs $\tfrac{10}3c_0<\tfrac1{64}$; $c_0\le1/400$ works.

**Lemma 3.1: Correct**, with two edits.
- (a) "single carrier" gives $r\ge b-4$, not $b-3$ (my route-62 correction of 57's Cor 2.2).
- The monochromatic "vanishes on all edges" sub-case belongs with (b) ($U_B=K_B$).
- (c): $\lvert U_B\rvert$ is the cut, $x(1-x)b^2$, or the within-class set, $\ge x(1-x)b^2-b/2$. ✓

**Theorem 3.2: Correct.**
- The coverage bound extends to $N_{\rm out}\cup U_B$, because non-carriers cover $U_B$ only by $1\times1$ pieces inside the singleton budget:
$$r\ge\tfrac m2+\frac{(S-2Q)m^2+4\lvert U_B\rvert}{2(2-S)m}-O(1),\qquad S-2Q\ge\beta(1-2\beta).$$
- Case (b): gain $\ge\beta m/4$.
- **Case (c):** the slice bound $(1-x)b-3\le r$ gives $x\ge x_0=1-(\tfrac12+\epsilon')/\beta\le\tfrac12$, and $x(1-x)$ is increasing on $[0,\tfrac12]$. At $\epsilon'=0$, $4x_0(1-x_0)\beta^2=2\beta-1$, so the numerator is $\ge(2\beta-1)(1-\beta)m^2$ and **the gain is $(2\beta-1)(1-\beta)m/4-O(\epsilon m)$.** ✓ It is concave in $\beta$. At the endpoints $\tfrac12+\tfrac{c_0}{2\log m}$ and $1-\tfrac{c_3}{\log m}$ it is $\approx\tfrac{c_0}{2\log m}$ and $\approx\tfrac{c_3}{\log m}$. ✓
- The no-vanishing sub-case falls under (a). ✓

**Corollary 3.3: Correct.** The three ranges of $S-2Q$ are exhaustive, and the near-global end is Thm 19.3.

**Proposition 4.1: Correct**, with one constant adjustment.
- Each large block lies in $\le2$ product pieces, so $P\le2ms_1$.
- The shifts in Thm 1.1, Lemma 2.2 and Thm 3.2 are $O(c'm/\log m)$.
- Low-dimensional terms from thin pieces number $\le32s_1$, after which $d\ge m/64-1$.
- With windows now in $[D_0,m/64)$ the window count requires $\tfrac{10}3c_0+37c'<\tfrac1{128}$. So take **$c_0\le1/500$** rather than $1/400$ (and $c'\le c_0/2^{12}$).

**Theorem 5.1: Correct.** At most $2\log m/c'$ terms can carry thick product pieces.

**Lemma 6.1: Correct.**
- The grid $J$ lies in the support: $1_T+e_{u'}+e_v=(e_u+e_v)+(e_u+e_{u'}+1_T)$ with the second summand in $\mathrm{Even}(A)$.
- A term classless on both blocks meets $J$ in a matching.
- Terms active on only one side meet $J$ in $\le1$ point per row or column, and there are at most two such terms besides $t$ (each block is active in $\le2$ terms). This gives $r\ge\max(a,a')-O(1)$.
- The honest caveat about a second term active on both blocks is right.

## 4. `63` restated

`63` now states **Hypothesis (T)**. It takes $c=\min(c_2,c_4,c_T,\tfrac1{12})/2$ and $C_1\ge C_T$, and keeps (SL$_\kappa$) as a sufficient alternative. The top line reads "conditional only on hypothesis (T)". With this referee, the Status of (T) there can be updated to "open only for thick product pieces".

## Verdict

- **Route 40 Part 12:**
  - **Thm 42.1: Correct** (radical $\le A+1$ suffices).
  - **Thm 43.1 and Cor 43.2: Correct.** The sum in 43.2 runs over all high flats; flats above the band have an automatic empty window.
  - **"Conj 40.2 is unnecessary": Correct.** It is superseded by the codimension-staircase Conj 44.1, which is the single remaining obstruction for (H$_{23}$).
- **Route 57 Part 4:**
  - **Lemma 9.1: Gap-fixable.** In the odd-coset and "carriers vanish" sub-cases, $\mathcal C_B$ may be empty; use the $\ge b-1$ internal-edge coverers instead.
  - **Thm 10.1, Remark 10.2, Cor 11.1: Correct** under (A) and the triple-term bound, with that fix.
  - **Superseded by route 64** outside thick products.
- **Route 64:** Thm 1.1, Lemmas 2.1 and 2.2, Thm 2.3 (add non-carrier matchings in step 5), Lemma 3.1 (single carrier $b-4$), Thm 3.2 (the gain $(2\beta-1)(1-\beta)m/4$ verified), Cor 3.3, Prop 4.1 ($c_0\le1/500$), Thm 5.1 and Lemma 6.1: **all Correct**, modulo these small edits.
- **Precise statement:** **Target T, and hence $\chi(D^n_2)\ge(\tfrac12+c/\log n)n-O(\log n)$, holds except in the presence of thick product pieces.** A thick product piece is a type-(ii) term matching two blocks, both of size $>c'm/\log m$. At most $O(\log m)$ terms can carry one.
