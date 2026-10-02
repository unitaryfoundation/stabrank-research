# 54 — Referee report on 49-tiling.md

Status: DONE (2026-09-28). No Wrong verdicts on stated theorems. Theorem 5.4, Lemmas 5.1–5.3, Lemma 1.1, Cor 1.2, Props 2.1, 3.1, 3.2, 3.3, Lemma 4.1, Cor 4.2.1–4.2.4 and the 8-point counterexample are Correct. Two overclaims need rewording: "the whole question lives at $k=1$" (§4), and "no PDT refinement with $\mathrm{poly}(M)$ leaves" (§3, §6(a)). There is one scope gap: 49 treats honest partitions only, while 43 Conj 6.5 is stated for the overlapping low-flat setting of 43 Prop 6.2.

Verdict scale: Correct / Correct after fixes / Gap / Wrong.

## 0. Scope remark (applies throughout)

49 fixes a partition $\F_2^n=P\sqcup\bigsqcup_iB_i$. 43 Prop 6.2 / Conj 6.5 is more general:
- low flats $L_u$ may overlap each other;
- blue flats need only be disjoint off $U$.

In that setting the identity is $\sum_i\mathbf 1_{B_i}=\mathbf 1-\mathbf 1_P-\Phi$, with $\Phi$ integer-valued on $U$ and possibly negative. So $g=\mathbf 1_P+\Phi$ has $\hat g\in2^{T+1}\Z$, but $g$ is not an indicator. Lemma 1.1, Lemma 5.1 and Theorem 5.4 as written do not apply to $g$.

**Verdict: Gap (scope).** Every result of 49 concerns the *disjoint-tiling* instance of Conj 6.5. The tiling question as the coordinator posed it ("tile $\F_2^n\setminus P$ by flats") is exactly this instance, so nothing is wrong. But the phrase "Conj 6.5 reduces to Conj 5.5" should read "the disjoint-tiling case of Conj 6.5 is implied by Conj 5.5".

To cover 43's general setting one would need a version of Lemma 5.1 for integer functions $g$ with $\hat g\in2^L\Z$ and $g=1$ on $P$. I do not see an immediate one: $g\bmod2$ only gives 43 Lemma 6.3.

## 1. Priority (1): Theorem 5.4, Lemma 5.1, Lemma 5.3

**Lemma 5.1 (evaluation rigidity): Correct.** For $y,y'\in\Lambda_k$, $x^{\mathrm{supp}\,y}(y')=[\mathrm{supp}\,y\subseteq\mathrm{supp}\,y']=[y=y']$, since both have weight $k$. So the $\lvert Q\cap\Lambda_k\rvert$ restrictions have an identity submatrix on the columns $Q\cap\Lambda_k$, and they are independent in $\F_2^Q$.

$E_r(Q)=C_Q^{*r}$ holds because $\mathbf 1\in C_Q$ and $C_Q$ is spanned by $\mathbf 1,x_1\vert_Q,\dots,x_n\vert_Q$, so products of $r$ codewords span exactly the monomials of degree $\le r$. For a $d$-flat, $E_k=\mathrm{RM}(k,d)$ up to affine change, of dimension $D_k(d)$. So it does generalise 04 Lemma 2.1.

(Remark: monomials of degree exactly $k$ already suffice. That is harmless.)

**Lemma 5.2 (cover bound): Correct.** Injectivity of the restriction holds because $Q\subseteq\bigcup F_j$. Each summand has $\dim E_k(Q\cap F_j)\le\dim E_k(F_j)=D_k(\dim F_j)$.

**Lemma 5.3 (duality): Correct.** $\mathbf 1_Q\in\mathrm{RM}(n-L,n)=\mathrm{RM}(L-1,n)^\perp$, so $\sum_{q\in Q}f(q)\equiv0$ for every $f$ of degree $\le L-1$. The product $pp'$ reduces to a multilinear polynomial of degree $\le a+b\le L-1$. Hence $E_a\subseteq E_b^{\perp}$ inside $\F_2^Q$, and $\dim E_a+\dim E_b\le\lvert Q\rvert$.

The pointer "by Lemma 4.1" is also valid: $\sum_qx^S(q)=u_Q(S)\in2^{L-\lvert S\rvert}\Z$, which is even for $\lvert S\rvert<L$.

**Dictionary: Correct.**
- The codewords of $C_Q$ are $q\mapsto\xi\cdot q+c$. Their weights are $(\ell\mp\hat{\mathbf 1}_Q(\xi))/2$, so "$\hat{\mathbf 1}_Q\in2^L\Z$ everywhere" is equivalent to "all weights in $2^{L-1}\Z$ and $\ell\in2^L\Z$" (the case $\xi=0$ gives $\ell$).
- Projectivity: the columns $(1,q)$ are distinct and nonzero.
- Converse: since $\mathbf 1\in C$, choose a generator matrix whose first row is $\mathbf 1$. The columns are then $(1,q)$ with the $q$ distinct.
- Divisibility does not depend on the ambient embedding: $\hat{\mathbf 1}_Q(\xi)$ equals $\pm$ a Fourier coefficient on the affine hull.

**Theorem 5.4: Correct**, for the disjoint-tiling setting (see §0). The chain is:
- $\lvert P\cap\Lambda_k\rvert\le\lvert Q\cap\Lambda_k\rvert\le\dim E_k(Q)=\dim C_Q^{*k}$;
- $C_Q$ is projective, contains $\mathbf 1$ and is $2^{L-1}$-divisible (Lemma 1.1(a) plus the dictionary);
- $\ell=\lvert Q\rvert\le\lvert P\rvert+s_L2^{L-1}\le(1+s_L)2^{L-1}$.

So the stated length bound $(1+s_L)2^L$ is loose by a factor of 2. That is harmless.

The implication "Conj 5.5 $\Rightarrow$ strong Conj 6.5" is also correct: $\log_2\ell\le\log_2\lvert P\rvert+2+\log_2(1+s)$, so $D_k(\log_2\ell)=D_k(\log_2\lvert P\rvert+O(\log M))$, which is still polylog for polynomial pockets.

**Caution on Conj 5.5 (not an error in 49, but worth recording).** Lemma 5.1 can be very lossy ($\dim E_k(Q)\gg\lvert Q\cap\Lambda_k\rvert$ in general). So Conj 5.5 is **strictly stronger** than Question 1.3 / Conj 6.5. A counterexample to 5.5 would not refute 6.5. 49 says "follows from", which is correct, but the Hand-back phrase "it now reduces to Conj 5.5" should say "is implied by".

My adversarial checks of Conj 5.5 all passed:
- $\mathrm{RM}(\rho,m)$ itself: $L=\lceil m/\rho\rceil$ and $c=2^{m-L}$, so the bound is trivially true;
- Kasami–Tokura words of weight $<2\cdot2^L$: $c<2$, and they lie in an $(L+2)$-flat;
- disjoint unions of $L$-flats in general position: Lemma 5.2 gives exactly $cD_k(L)$;
- the $c=1$ case: all non-trivial weights equal $2^{L-1}$ at length $2^L$, which forces $\mathrm{RM}(1,L)$.

The conjecture is only non-trivial when $2^L\gg D_k(\log\ell)\,\mathrm{polylog}$, i.e. $L\gtrsim\log\log\ell$. I found no counterexample. **Status: Conjecture, unrefuted.**

The §5 caveat also checks out. $\dim C^{*k}\le\binom{\dim C-1}{\le k}$ holds because $\mathbf 1\in C$ and codewords are idempotent under Schur product. With a Liu-type bound this gives only $M\gtrsim N^{1/k}$. Correct, and it is correctly flagged as useless.

"What Lemma 5.3 gives": we have $C^{*k}\subseteq C^{*(L-1-k)}$ for $k\le(L-1)/2$ (monotone, because $\mathbf 1\in C$), which gives $\dim C^{*k}\le\ell/2$. **Correct.** The $\mathrm{RM}(1,L)$-sum codimension check also holds: $\mathrm{codim}\,\mathrm{RM}(L-1-k,L)=\binom L{\ge L-k}=D_k(L)$.
- Nit: "a proof of 5.5 *needs*" should read "a proof via Lemma 5.3 needs".

## 2. Priority (2): Lemma 1.1 and its consequences

**Lemma 1.1: Correct.**
- (a) as the coordinator verified.
- (b): $\lvert Q\cap V\rvert=2^{-j}\sum_{\eta\in W^\perp}(-1)^{\eta\cdot v}\hat{\mathbf 1}_Q(\eta)$ is a sum of $2^j$ terms in $2^L\Z$, divided by $2^j$.
- (c): small tiles have size $\le2^{L-1}$.

**Cor 1.2.1 (no small tiles implies $P$ is a flat): Correct.** Tiles of integer dimension $\ge\log_2\lvert P\rvert$ have dimension $\ge\lceil\log_2\lvert P\rvert\rceil=L$. So $Q=P$ and $0<\lvert P\rvert\in2^L\Z$ with $\lvert P\rvert\le2^L$. Hence $\lvert P\rvert=2^L$ and $\mathbf 1_P$ is a minimum-weight word of $\mathrm{RM}(n-L,n)$. By the classical characterisation of minimum-weight RM words, $P$ is an $L$-flat.

Nit: the Hand-back's "no small tiles" must use this threshold, $\lceil\log_2\lvert P\rvert\rceil$. At the Theorem 5.4 threshold, $L=\lceil\log_2\lvert P\rvert\rceil+1$, "no small tiles" is impossible for nonempty $P$: it would give $\lvert P\rvert\in2^L\Z$ with $\lvert P\rvert\le2^{L-1}$. So $s_L\ge1$ always there, which is consistent with the popcount.

**Cor 1.2.2 (popcount): Correct.** If $S$ is a sum of $t$ powers of two, then $\mathrm{popcount}(S\bmod2^L)\le\mathrm{popcount}(S)\le t$.

**Reading and Question 1.3: Correct.**
- $2^L\in[2\lvert P\rvert,4\lvert P\rvert)$ and $\lvert Q\rvert/2^L\le(1+s)/2$.
- The strong form follows as stated.
- Nit: "$s$ = number of tiles of dimension $\le\log_2\lvert P\rvert$" should be "$\le\lceil\log_2\lvert P\rvert\rceil$".

## 3. Priority (3): Props 2.1 and 3.3 ($k=1$)

**Prop 2.1: Correct.**
- $V=\F_2^I$ is a flat, and each $B_i\cap V$ is empty or a flat. So $2^m-a$ is a sum of $\le M$ powers of two, with $a=\lvert V\cap P\rvert\in[m,2^m]$.
- Since $0\le a-1\le2^m-1$, $(2^m-1)-(a-1)$ is the $m$-bit complement, so its popcount is $m-\mathrm{popcount}(a-1)$.
- $\mathrm{popcount}(a-1)\le\log_2a+1$ (and it is $0$ at $a=1$).
- The bound $M\ge m-\log_2\lvert P\rvert-1$ follows. It counts all tiles, which is fine for Conj 6.5.

The "sharp up to the log term" remark only shows that the additive $\log_2\lvert P\rvert$ term is needed: $P=\F_2^n$, $M=0$. It is not a statement about the $M$ term, which Prop 3.3 shows is off by a $\log$. I suggest rewording.

**Prop 3.3: Correct**, with one implicit hypothesis to state: every split $U=U_1\sqcup U_2$ must be a union of whole blocks.

Checks:
- Pocket points have odd weight, so the even coset avoids $P$.
- $O_U$ is an affine flat of dimension $\lvert U\rvert-1$. The child $O_{U_1}\times E_{U_2}$ is a flat.
- $E_{U_2}\setminus\{0\}$ splits into $\lvert U_2\rvert-1$ flats by a decision list on a basis (first nonzero basis coordinate). Crossing with $O_{U_1}$ keeps them flats.
- These tiles avoid $P$: their points have nonzero $x_{U_2}$ and odd $x_{U_1}$, so their support meets two blocks, whereas pocket points are supported in one block. This is exactly where the block-respecting split is needed.
- The recurrence $T(u)=T(u_1)+T(u_2)+u-2$ with $T(b)=0$ gives at most $n$ per level over $\lceil\log_2(n/b)\rceil$ levels.
- At $b=1$, $P=\Lambda_1$, and the total is $\le n\lceil\log_2n\rceil+1$.

The construction is a PDT, with leaves $O_U\subseteq P$ and tiles disjoint from $P$. Together with Prop 3.2 at $k=1$ (lower bound $n\ln(n/d_0)$, $d_0\approx b+\log_2(n/b)$), the PDT minimum is $\Theta(n\log(n/b))$ for $n/b\to\infty$. **Correct.**

The refutation of the "per-chunk cost $\times\,n$" strengthening is also **Correct**: it predicts $\approx n^2/\log n$, and the construction achieves $n\log n$.

Wording: the title says "tight up to a constant" and the text says "tight up to the log". Both are right for different comparisons (PDT class vs general tilings); the file should say which is meant.

## 4. Priority (4): Props 3.1 and 3.2 (tree-like tilings)

**Prop 3.1: Correct.**
- After merging sibling $P$-leaves, no internal node has only $P$-leaves below it.
- A $P$-leaf's parent cannot be branching, so every $P$-leaf hangs off a non-branching node, unless $P$ is everything and $M'=0$.
- Contracting the non-branching nodes leaves a binary tree with $M'$ leaves. Its $2M'-2$ edges plus the segment above the root give $\le2M'-1$ chains.
- Along a chain the dimensions strictly decrease by one, so the pendant $P$-leaves have distinct dimensions in $[0,\lfloor\log_2\lvert P\rvert\rfloor]$.
- Rigidity then gives the bound.

**Prop 3.2: Correct.**
- $P$-leaves have dimension $\le d_0-1$.
- A non-branching node has a $P$-leaf child (after reduction, a subtree with no tile-leaf is a single $P$-leaf), so its own dimension is $\le d_0$.
- Hence internal nodes of dimension $\ge d_0+1$ are branching.
- For $x\in P\cap\Lambda_k$, the root path meets every dimension $d\in(d_0,n]$ exactly once, and that node is internal.
- Nodes of equal dimension sit at equal depth, so they are disjoint.
- Summing $\lceil\lvert P\cap\Lambda_k\rvert/D_k(d)\rceil$ over $d$ counts distinct branching nodes, and there are exactly $M'-1$ of them.
- The asymptotics $k!/((k-1)d_0^{k-1})$ for $k\ge2$ and $\ln(n/d_0)$ for $k=1$ are right.

**§3 "Consequence" and §6(a): Correct after fixes.** Prop 3.1 applied to a refining PDT with $M'$ tile-leaves gives $\lvert P\cap\Lambda\rvert\lesssim M'\,\mathrm{polylog}$. That rules out a counterexample only when $M'\lesssim N/\mathrm{polylog}$, not whenever $M'=\mathrm{poly}(M)$: take $M=n^{2+\epsilon}$ and $M'=M^{2}\gg N$.

So the necessary condition (a) should read: *no PDT refinement with $o(\lvert P\cap\Lambda_k\rvert/\log^{k-1}\lvert P\rvert)$ tile-leaves*, which is $o(N/\log^2n)$ at $k=3$. With that fix, the AUY-type question should ask for a refinement with $M^{3/2-\Omega(1)}$ leaves (enough at $k=3$, $M\le n^{2+\epsilon}$, $\epsilon$ small), not merely $\mathrm{poly}(M)$.

## 5. Priority (5): Lemma 4.1, the weight bound, the 8-point example

**Lemma 4.1: Correct.** $(-1)^{\xi\cdot x}=\prod_{i\in\xi}(1-2x_i)$ on $\{0,1\}^n$. Expanding gives $\hat{\mathbf 1}_Q(\xi)=\sum_{S\subseteq\xi}(-2)^{\lvert S\rvert}u_Q(S)$, and Möbius inversion on the subset lattice gives the converse. Terms with $\lvert S\rvert\ge L$ are automatically in $2^L\Z$.

**Cor 4.2.1: Correct.** For support-maximal $q$, $u_Q(\mathrm{supp}\,q)=1$.

**Cor 4.2.2 (weight bound): Correct.** It needs $k<L$, as stated. Each $x\in Q\cap\Lambda_k$ has $u_Q(\mathrm{supp}\,x)\ge1$ and $u_Q(\mathrm{supp}\,x)\in2^{L-k}\Z$, hence $\ge2^{L-k}$. Double counting gives the bound.

**Cor 4.2.3: Correct.** Using $\lvert Q\rvert\le(1+s)2^{L-1}$, it even gives $2^{k-1}(1+s)\binom Wk$.

**Cor 4.2.4: Correct** for the Hamming ball. The low/co-low extension is correctly labelled Sketch; I did not check it.

**8-point example: Correct.** For $Q=\{0,e_1,\dots,e_6,\mathbf 1_6\}$:
- $\#\{q:\xi\cdot q=1\}=w+(w\bmod2)$ is even, so $\hat{\mathbf 1}_Q(\xi)=8-2(\text{even})\in4\Z$. Hence $Q$ is 4-divisible with $L=2$.
- A plane through $0$ would need $a+b+c=0$ among the other seven points. $e_i+e_j+e_k$ has weight 3, and $e_i+e_j+\mathbf 1_6$ has weight 4, so no such triple exists.
- So $Q$ is not a disjoint union of two 2-flats, and the refutation stands.
- Harmless, as stated: $c=2$ and $D_1(3)=4$.

**§6(b) "necessary shape": Correct after a nit.** From 4.2.2 with $\lvert Q\cap\Lambda_3\rvert\ge N/2$ and $\lvert Q\rvert\le(1+s)2^{L-1}$, the mean of $\binom{\lvert y\rvert}3$ is $\ge N/(8(1+s))$, so the stated $16$ is safe. But "typical points have weight $\gtrsim n^{(1-\epsilon)/3}$" does not follow: a large mean can come from a few heavy points. It should say "the cubic-weight mean is large", or "some points of $Q$ have weight $\gtrsim n^{(1-\epsilon)/3}$".

## 6. Priority (6): the product reduction

**The computation: Correct.**
- $\hat{\mathbf 1}_{Q_1^3}=\prod_i\hat{\mathbf 1}_{Q_1}(\xi_i)\in2^{3L_1}\Z$.
- $c=c_1^3$.
- $\beta^3$ transversal weight-3 points, and $\beta^3/\binom{3\beta}3\to2/9$.
- Quantitatively: a $k=1$ violation of Question 1.3 by a factor $f$, i.e. $\beta\ge f\,c_1(\log_2\lvert Q_1\rvert+1)$, gives a $k=3$ violation by a factor $\gtrsim\tfrac29f^3$. Indeed $\lvert Q\cap\Lambda_3\rvert\ge\beta^3$ and $D_3(\log_2\lvert Q\rvert)=D_3(3\log_2\lvert Q_1\rvert)\approx\tfrac92\log^3\lvert Q_1\rvert$. So the direction "k=1 counterexample implies k=3 counterexample" is right.
- The version stated only in terms of $c_1\le\beta/\log^A\beta$ is slightly off: a violation also needs $D_1(\log\lvert Q_1\rvert)$ to be polylog. It should be stated as a violation factor.

**"So the whole divisible-set question already lives at $k=1$": Wrong as stated (overclaim).**
- The product construction is one-directional. It embeds the $k=1$ question into the $k=3$ question as the special case of product sets.
- A positive answer at $k=1$ (for example Liu's conjectured bound) says nothing about non-product $Q$ at $k=3$.
- 49's own §5 caveat says the same: the $k=1$ bound gives only $M\gtrsim N^{1/3}$.

The correct statement is "$k=1$ is a sub-case of $k=3$: refuting Question 4.3 refutes Question 1.3 at $k=3$". §6 item 7 ("products reduce the $k=3$ question to $k=1$") needs the same fix: products reduce the *product sub-class* at $k=3$ to $k=1$.

**Question 4.3 and affine invariance: Correct**, with a nit. Question 4.3 is slightly stronger than Question 1.3 at $k=1$ when $\lvert Q\rvert$ is superpolynomial, since then $D_1(\log\lvert Q\rvert)$ is not polylog. The affine-dimension reformulation is right: divisibility is intrinsic to the affine hull, and $\{e_i\}$ has affine dimension $n-1$.

## 7. §6 constructions (spot checks)

- Items 1, 2, 6, 8: Correct.
- **Item 3 (Minkowski pockets): Correct after fixes.** The argument uses $L=\dim W$. If $\Lambda_3+W$ happens to be $2^{L'}$-divisible with $L'>\dim W$, then Question 1.3 at $L'$ is not verified. The rigidity count only gives $\lvert Q\cap\Lambda_3\rvert\le(\lvert Q\rvert/2^{\dim W})D_3(\dim W)$. This does suffice in the tiling setting whenever $\dim W\ge L-O(\log\log n)$.
- **Item 4 (polynomial images): Gap (minor).** Ax's theorem controls the push-forward multiset $\varphi_\ast\mathbf 1$, not the image set, when $\varphi$ is not injective. The polylog conclusion survives anyway, via the ambient flat of dimension $\binom m{\le\rho}$, because that argument does not use divisibility.
- **Item 5 (quadrics/bent): should be labelled Sketch.** It asserts flat decompositions without proof.

## Hand-back

**Verdicts.**

| Item | Verdict |
|---|---|
| Lemma 1.1 (a)–(c) | Correct (the length bound in (c) can be halved to $(1+s)2^{L-1}$) |
| Cor 1.2.1 (no small tiles implies $P$ is a flat) | Correct, with threshold $\lceil\log_2\lvert P\rvert\rceil$; at Theorem 5.4's $L$, $s_L\ge1$ always |
| Cor 1.2.2 popcount; Question 1.3 implies strong Conj 6.5 | Correct |
| Prop 2.1 ($k=1$: $\lvert P\cap\Lambda_1\rvert\le M+\log_2\lvert P\rvert+1$) | Correct |
| Prop 3.3 ($n\lceil\log_2n\rceil+1$ tiling of $\F_2^n\setminus\Lambda_1$; PDT minimum $\Theta(n\log(n/b))$) | Correct (state that splits respect blocks) |
| Props 3.1, 3.2 (PDT tilings; $M\gtrsim N/\log^2n$ at $k=3$) | Correct |
| "No PDT refinement with $\mathrm{poly}(M)$ leaves" (§3 Consequence, §6(a)) | Correct after fix: replace with $o(N/\log^{k-1})$ tile-leaves |
| Lemma 4.1, Cor 4.2.1–4.2.4 | Correct |
| 8-point 4-divisible non-partitionable set in $\F_2^6$ | Correct |
| §6(b) "typical weight $\gtrsim n^{(1-\epsilon)/3}$" | Correct after fix: cubic mean, not typical weight |
| Product computation ($k=1$ counterexample gives $k=3$ counterexample) | Correct (state it as a violation factor $f\mapsto\tfrac29f^3$) |
| "The whole divisible-set question lives at $k=1$"; §6 item 7 | Wrong as stated: one-directional, products are a sub-class |
| Lemma 5.1, Lemma 5.2, Lemma 5.3, Dictionary | Correct |
| Theorem 5.4 | Correct, for disjoint tilings |
| Scope: 43 Conj 6.5 (overlapping low flats, integer $\Phi$) | Gap: 49 covers only the disjoint-tiling instance |
| Conj 5.5 | Conjecture, unrefuted by my checks. Strictly stronger than 6.5 because Lemma 5.1 is lossy, so "reduces to" should read "is implied by" |
| §6 items 3, 4, 5 | 3: correct after fix (true divisibility $L'$ vs $\dim W$); 4: minor gap (image set vs push-forward), conclusion survives; 5: Sketch |

**Required edits to 49.**
1. Rename "reduces to Conj 5.5" to "is implied by Conj 5.5 (disjoint-tiling case)".
2. Fix the PDT-refinement threshold in §3 and in §6(a).
3. Retract "the whole question lives at $k=1$".
4. Fix the §6(b) wording.
5. Relabel §6 item 5 as Sketch.

**Assessment.** The route's real contributions are sound:
- the divisibility reduction (big tiles are invisible);
- Theorem 5.4 as a clean coordinate-free sufficient condition;
- the full $k=1$ picture;
- the PDT lower bound $M\gtrsim N/\log^2n$.

No capture exponent changes.

**Next steps.**
- (i) Extend Lemma 1.1 / Theorem 5.4 to 43's overlapping setting, i.e. integer $g$ with $\hat g\in2^L\Z$ and $g\vert_P=1$. For example, bound $\lvert P\cap\Lambda_k\rvert$ by the $\F_2$-rank of $E_k$ on $\mathrm{supp}\,g$ together with a weighted Lemma 5.3.
- (ii) The Liu literature check (still unverified).
- (iii) Numerics on Schur squares and cubes of small divisible codes.


