# Route 06: ground truth on the real target (layer depth)

**Status:** DONE 2026-10-10. On every known span ($n\le10$) the layer's exchange depth is $0$ or $2$ and $a_{\max}\le2$. $e^{\min}(\mathbf 1_{\Lambda_k})$ is settled at all six exact cells with $k\ge2$ (0 at (4,2), 2 elsewhere) and is carried by one sieve pair in a rigid span. Cards S0720 to S0727.

Round 29, route 06, ids S0720 to S0739. Laptop only (private inputs).

## 0. Conventions and definitions used

$t=\mathbf 1_{\Lambda_k}\in\{0,1\}^{2^n}$ (the unnormalised $D^n_k$). $R$, $\varpi$, $v$, $\Sigma(V)$, $L_V$, $L_S(V)$, $e^{\min}(V,t)$, $e^{\min}(t)$, exps, $a_{\max}$ as in [[S0100]]. By [[S0101]] (refereed) $e^{\min}(V,t)=\min\{e\ge0:\varpi^et\in L_S(V)\}$. "Presented depth" of a decomposition $t=\sum_jc_js_j$ is $\max(0,-\min_jv(c_j))$; "exps_B" are the exponents of $L_V/L_B$ for the witness basis $B$.

**Method.** `scripts/r29_06_layer.py` parses each witness, builds the terms as int arrays in the conventions of `scripts/r26_04_amax.py`, checks the identity exactly, runs `sigma_and_amax` (complete enumeration of $\Sigma(V)$, exact Smith form over $R$), and computes $e^{\min}(V,t)$ as the least $e$ for which adjoining the column $\varpi^et$ (on atoms) to the generators of $L_S(V)$ leaves the Smith length $\ell=\sum_ia_i$ unchanged. That test is exact: $\varpi^et\in L_V$ always, and $L_S\subseteq L_S+R\varpi^et\subseteq L_V$, with equal length iff the two lattices are equal. The script also groups the terms by support and runs `sigma_and_amax` on each same-flat group.

Commands (all exact, all under 30 s except the last, run through the watchdog):
- `uv run --with numpy python scripts/r29_06_layer.py D42 D52 D63 D62 D73`
- `uv run --with numpy python scripts/r29_06_layer.py D84 D72 D82 D83 W4 W5p W5s W6 W7 W8`
- `uv run --with numpy python scripts/r29_06_layer.py D52 D62 D72 D82 D83 D84 W5s D92` (with the same-flat groups)
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_06_layer.py D102 D82r7 > attacks/round29-depth/logs/r29_06_layer.log 2>&1 &` (peak RSS 0.22 GiB, exit 0)

## 1. Extraction of the witnesses (validation)

Term data $(k,x_0,W,Q,l)$ means the unnormalised vector $x_0+yW\mapsto i^{\sum_jl_jy_j}(-1)^{\sum_{j\le j'}Q_{jj'}y_jy_{j'}}$, $y\in\mathbb F_2^k$. This is the `coeffs_int_convention` written in the d9 records ("$T_j$ the unnormalized $i^{l.y}(-1)^{Q(y)}$ vector"). The Lean modules carry the same data, with coefficient $C_j/\mathrm{Den}$ in the basis $(1,\sqrt2,i,\sqrt2i)$. The parser asserts that every $\sqrt2$ component is $0$ and every `scalar` is $1$.

**Computed.** All 18 witnesses reproduce $t$ exactly ($\sum_jc_js_j=\mathbf 1_{\Lambda_k}$ at every point, Fraction arithmetic over $\mathbb Q(i)$). The witnesses checked are: the Lean modules D42, D52, D63, D62, D73, D84, D72, D82, D83, D82Rank7, W4, W5Pairs, W5Sym, W6, W7, W8, and the d9 records `D9-2-upper-8.json` and `D10-2-upper-9.json`. All terms are distinct points with $\mu_4$ values, so every term is a stabilizer state. Only the numbers below leave the laptop; no witness data is quoted here.

## 2. Unique-optimum cells: D^5_2, D^6_2, D^7_3, D^8_4

**Computed 2.1.** For the witness span $V$ (spanned by the witness terms):

| cell | $M$ | atoms | $\lvert\Sigma(V)\rvert$ | exps | exps_B | $e^{\min}(V,t)$ | presented | term dims |
|---|---|---|---|---|---|---|---|---|
| (5,2) | 2 | 3 | 2 | [0,2] | [0,2] | 2 | 2 | 4,4 |
| (6,2) | 3 | 4 | 3 | [0,0,2] | [0,0,2] | 2 | 2 | 0,5,5 |
| (7,3) | 3 | 4 | 3 | [0,0,2] | [0,0,2] | 2 | 2 | 0,6,6 |
| (8,4) | 3 | 4 | 3 | [0,0,2] | [0,0,2] | 2 | 2 | 1,7,7 |

In each case $\Sigma(V)$ is exactly the witness basis, so $L_S(V)=L_B$. The basis is then trivially lattice-maximal, and presented depth $=e^{\min}(V,t)$. $t\notin L_S(V)$ and $\varpi^2t\in L_S(V)$.

**Proved 2.2 (given S0371).** $e^{\min}(\mathbf 1_{\Lambda_2})=2$ on $\mathbb F_2^5$ and on $\mathbb F_2^6$, $e^{\min}(\mathbf 1_{\Lambda_3})=2$ on $\mathbb F_2^7$, and $e^{\min}(\mathbf 1_{\Lambda_4})=2$ on $\mathbb F_2^8$. *Proof.* By [[S0371]] there is exactly one optimal decomposition, so exactly one rank-attaining span $V$ (a rank-attaining span has a stabilizer basis, which is an optimal decomposition). Hence $e^{\min}(t)=e^{\min}(V,t)=2$ by 2.1. $\square$ The step resting on computation is the uniqueness in S0371 (dictionary computation, `exact_certify.py`) plus 2.1.

**Proved 2.3 (independent of uniqueness, at (5,2), (6,2), (7,3)).** [[S0346]](1): every decomposition with presented depth $\le1$ has $r\ge\rho_2(\delta_{n,k})$. [[S0342]]: $(\rho_2,\chi)=(3,2),(4,3),(5,3)$ at these cells. So every basis of every rank-attaining span has presented depth $\ge2$, i.e. $e^{\min}(t)\ge2$, and the witness gives $\le2$. This also settles round 25 Prop 5.2's conjecture $e^{\min}(D^7_3)=2$ (`attacks/round25-exchange/05-small-rank-ground-truth.md`). At $(8,4)$, $\rho_2(\delta_{8,4})$ is not in the ledger, so there only the uniqueness proof 2.2 applies.

## 3. Rank-2 and rank-3 cells

**Computed 3.1.**
- $(4,2)$: witness $\mathbf 1_{A_3}-\mathbf 1_{A_1}$ with term dims 3 and 1 (nested). $\lvert\Sigma(V)\rvert=3$, exps $[0,0]$, $a_{\max}=0$, $e^{\min}(V,t)=0$.
- $(6,3)$: term dims 5 and 5 (the same-flat pair $\frac12(\mathbf 1_{O_6}-(-1)^{e_2}\mathbf 1_{O_6})$ of round 25 Prop 5.1). $\lvert\Sigma\rvert=2$, exps $[0,2]$, $e^{\min}(V,t)=2$.

**Proved 3.2.** $e^{\min}(\mathbf 1_{\Lambda_2})=0$ on $\mathbb F_2^4$: the witness is a rank-attaining decomposition of depth $0$ ($\chi=2$, [[S0349]]). $e^{\min}(\mathbf 1_{\Lambda_3})=2$ on $\mathbb F_2^6$: round 25 Prop 5.1 (every rank-2 decomposition has depth exactly 2, uncarded until now). Independently, [[S0346]](1) and $\rho_2(\delta_{6,3})=3>2$ ([[S0342]]) give $\ge2$. All values agree with [[S0181]] ($e^{\min}\in\{0,2\}$ at rank 2) and [[S0183]] ($\le2$ at rank $\le3$).

## 4. Cells with chi in {5,6}: (7,2), (8,2), (8,3)

**Computed 4.1** (six-term Lean witnesses; D82r7 is the older 7-term witness at (8,2)):

| cell | $M$ | atoms | $\lvert\Sigma\rvert$ | exps | $e^{\min}(V,t)$ | presented | term dims |
|---|---|---|---|---|---|---|---|
| (7,2) | 6 | 7 | 6 | [0,0,0,0,0,2] | 2 | 2 | 0,1,1,1,5,5 |
| (8,2) | 6 | 11 | 6 | [0,0,0,0,0,2] | 2 | 2 | 1,2,2,2,6,6 |
| (8,3) | 6 | 7 | 6 | [0,0,0,0,0,2] | 2 | 2 | 1,1,1,1,7,7 |
| (8,2), 7 terms | 7 | 8 | 11 | [0,0,0,0,0,0,2] | 2 | 2 | 0,0,2,2,2,5,5 |

exps_B = exps in all four, so the witness basis is lattice-maximal.

**What is known about other optimal decompositions (Proved, from cards).** $\chi\in\{5,6\}$ is open at these cells ([[S0371]]). No list of six-term decompositions exists in `attacks/dicke-program/proofs/` (only the single D82 witness record, the same rank-6 data). At $(7,2)$, [[S0346]] gives that every decomposition with at most five terms has presented depth $\ge2$. Hence if $\chi(D^7_2)=5$, every basis of every rank-attaining span is such a decomposition, and $e^{\min}(t)\ge2$, with no upper bound known. If $\chi=6$, then $e^{\min}(t)\le2$ by 4.1, and $\ge2$ would follow from $\rho_2(\delta_{7,2})=7$ (S0342 has $\{6,7\}$); open. So $e^{\min}(\mathbf 1^{(7)}_{\Lambda_2})\in\{0,1,2\}$ if $\chi=6$, and $\ge2$ if $\chi=5$. At $(8,2)$, (8,3) only the upper bound $\le2$ if $\chi=6$ is known. **Question:** can $e^{\min}=1$ occur for a layer?

*Consistency check (Computed).* At the four unique cells, uniqueness of the decomposition forces the span to have exactly one stabilizer basis, i.e. $\lvert\Sigma(V)\rvert=M$, and that is what the enumeration finds. The 7-term D82 witness is not rank-attaining under either value of $\chi$; it is listed only as data.

## 5. W_n (k = 1)

**Computed 5.1.**
- W5Pairs, W6, W7, W8 (pair decompositions $\sum\mathbf 1_{\{e_{2j-1},e_{2j}\}}$ plus at most a point): $\lvert\Sigma\rvert=M$, exps all $0$, $e^{\min}(V,t)=0$, presented $0$. This confirms [[S0185]](i) at $n=5,\dots,8$. At $n=4$ the pair decomposition $\mathbf 1_{\{e_1,e_2\}}+\mathbf 1_{\{e_3,e_4\}}$ has depth $0$ by inspection.
- The Lean W4 witness and W5Sym are instead the depth-2 block of S0185(i): a same-flat pair of dim $n-1$, plus a point for W5Sym (whose pair has coefficients $\frac12,\frac12$). Each has $\lvert\Sigma\rvert=M$, exps $[0,\dots,0,2]$, $e^{\min}(V,t)=2$.

So at $k=1$ the rank-attaining spans include both depths $0$ and $2$, and $e^{\min}(W_n)=0$ comes from the pair spans.

## 6. n = 9, 10 at k = 2

Neither cell has a known $\chi$ (lower bound $5$, [[S0370]]); these are witness spans only.

**Computed 6.1.**
- `D9-2-upper-8.json` (8 terms, dims 2,2,3,3,4,4,5,5): 15 atoms, $\lvert\Sigma\rvert=8$, exps $[0^6,2,2]$, $e^{\min}(V,t)=2$, presented $2$. The two same-flat pairs (dims 5 and 4) each have exps $[0,2]$ and 2 rays.
- `D10-2-upper-9.json` (9 terms, dims 0,5,5,5,5,6,6,6,6; it beats S0370's bound 11): 28 atoms, $\lvert\Sigma\rvert=9$, exps $[0^7,2,2]$, $e^{\min}(V,t)=2$, presented $2$. There is only **one** same-flat pair (dim 5, coefficients $\pm\frac12$, 2 rays, exps $[0,2]$), so the second exponent-$2$ divisor comes from terms on distinct flats (dims 5, 5, 6, 6, 6, 6). This is the one case in the data where depth is not carried by sieve pairs alone. Its configuration was not analysed further; that is the next thing to look at.

The 9-term record improves S0370's $\chi(D^{10}_2)\le11$ to $\le9$. It was exactly re-verified here; the coordinator may want a card, but the record is in the private folder and not mine to card.

## 7. Table

$t=\mathbf 1_{\Lambda_k}$. "spans" = number of optimal spans known. $e^{\min}$ = $e^{\min}(V,t)$ of the listed span, and $=e^{\min}(t)$ where marked (P).

| cell | $\chi$ | spans | $e^{\min}$ | exps | $\lvert\Sigma\rvert$ | presented |
|---|---|---|---|---|---|---|
| (4,2) | 2 | witness (not unique) | 0 (P) | [0,0] | 3 | 0 |
| (5,2) | 2 | unique | 2 (P) | [0,2] | 2 | 2 |
| (6,3) | 2 | all depth 2 (r25 Prop 5.1) | 2 (P) | [0,2] | 2 | 2 |
| (6,2) | 3 | unique | 2 (P) | [0,0,2] | 3 | 2 |
| (7,3) | 3 | unique | 2 (P) | [0,0,2] | 3 | 2 |
| (8,4) | 3 | unique | 2 (P) | [0,0,2] | 3 | 2 |
| (7,2) | 5 or 6 | 6-term witness | 2 | [0^5,2] | 6 | 2 |
| (8,2) | 5 or 6 | 6-term witness | 2 | [0^5,2] | 6 | 2 |
| (8,3) | 5 or 6 | 6-term witness | 2 | [0^5,2] | 6 | 2 |
| $W_n$, $n\le8$ | $\lceil n/2\rceil$ | many ([[S0349]]) | 0 (P) pairs; 2 for W4, W5Sym | 0s / [0..,2] | $M$ | 0 / 2 |
| (9,2) | 5..8 | 8-term witness | 2 | [0^6,2,2] | 8 | 2 |
| (10,2) | 5..9 | 9-term witness | 2 | [0^7,2,2] | 9 | 2 |

In every span $a_{\max}(V)\le2$ and exps_B = exps.

## 8. Answer: does the depth stay at 0 or 2?

**Computed 8.1 (answer: yes, on all data).** Over every known rank-attaining span, and over the six-term witnesses at $\chi\in\{5,6\}$ and the 8- and 9-term witnesses at $n=9,10$, the values are as follows. $e^{\min}(V,t)\in\{0,2\}$ and $a_{\max}(V)\le2$. The value is 2 at every cell with $k\ge2$ except $(4,2)$. The value 0 occurs only where $t$ is a sum of disjoint or nested flats ($(4,2)$, the $W$ pair spans). As $\chi$ grows from 2 to 6, and to 9 on witnesses, the exponent profile does not deepen; only the number of $0$'s grows. The number of exponent-$2$ divisors is $1$ up to $\chi=6$ and $2$ for the two large witnesses. No value $1$ and no value $\ge3$ was seen.

**Computed 8.2 (the structure that carries the value).** In every span with $a_{\max}=2$ at $n\le9$, each exponent-$2$ divisor is matched by a same-flat pair (at $(10,2)$ one of the two is; see 6.1). The pair has the form $\{\mathbf 1_E,\pm(-1)^q\mathbf 1_E\}$:
- $E$ is a hyperplane ($\dim E=n-1$) at all unique cells, at $(6,3)$ and at $(8,3)$. It has dim $n-2$ at (7,2) and (8,2), dims $5$ and $4$ (two pairs) at $(9,2)$, and see 6.1 for $(10,2)$. Whether $E$ is the parity class ([[S0347]]'s "first kind") was not tested.
- The coefficients are $\pm\frac12$, and the ratio takes the values $\{1,-1\}$ only.
- Run alone, the pair has exactly $2$ rays and exps $[0,2]$. A real ratio with an *affine* $q$ would be a Pauli pair with 6 rays ([[S0205]]), so $q$ is a non-affine quadratic.

This is the sieve pair of [[S0110]]/[[S0125]]: $\frac12(\mathbf 1_E\pm(-1)^q\mathbf 1_E)$ is the indicator of a quadric level set in $E$. It is the mechanism of [[S0182]] and of round 25 Prop 5.1. All other terms are small flats (points, lines, planes, and two 3-flats at $(9,2)$) entering at depth $0$.

Moreover $\lvert\Sigma(V)\rvert=M$ in every deep span. The span contains no stabilizer state besides its basis, so no exchange is possible, and the presented depth $2$ is the lattice depth. The depth of the layer at $n\le8$ is exactly "one sieve pair". It is not a Pauli/Z-split phenomenon: the deep pair is not a Pauli pair, so [[S0405]]'s non-Z steps are not what produces it.

**Proved 8.3 (why the value is never 0 at these cells).** By [[S0346]](1), presented depth $\le1$ forces $r\ge\rho_2(\delta_{n,k})$, the $\mathbb F_2$ flat rank. Wherever $\rho_2>\chi$ ([[S0342]]: (5,2), (6,2), (6,3), (7,3)), every rank-attaining decomposition has depth $\ge2$, so $e^{\min}(t)\ge2$. In words, the lower bound 2 is the $\mathbb F_2$ shadow, and the upper bound 2 is one sieve pair. Pushing $e^{\min}(t)\ge3$ by the same route would need the depth-2 shadow ([[S0346]](2), at most $r(r+3)/2$ flats and quadrics) to fail, and S0346(4) says counting alone cannot do that at $k=2$ beyond $r\approx n/2$.

**Reading for the dichotomy (Sketch).**
- The data are consistent with "polynomial-dimensional layer spans have bounded depth", and contain no catch-up of the sign-chain kind. The layer's spans at $n\le10$ are rigid (no extra rays), so their depth is a property of one same-flat pair.
- However, the regime of Cor 10.2 ($T\le n^{1-2/k}$) is invisible at $n\le10$: there $n^{1-2/k}<3.2$ for $k\le4$. The data therefore cannot distinguish $e^{\min}=O(1)$ from $e^{\min}\approx n^{1-2/k}$.
- **Question 8.4:** is $e^{\min}(\mathbf 1_{\Lambda_k})\le2$ for all $(n,k)$ with $k\ge1$? At $n\le8$, $a_{\max}=2$ of every known span comes from a single sieve pair. The $(10,2)$ witness shows a second mechanism already giving exponent 2.

## 9. Proposed cards

In `attacks/round29-depth/cards-06/`. No existing card is settled, so there is no SETTLES.md. Two round-25 results were never carded and are carded now: Prop 5.1 (in S0723), and Prop 5.2's conjecture, now proved (S0724).

- S0720 `e_min(1_{Lambda_2}) = 0 on F_2^4` (proved)
- S0721 `= 2 on F_2^5` (proved: S0346 + S0342 lower bound, witness upper bound)
- S0722 `= 2 on F_2^6`, $k=2$ (proved, same route)
- S0723 `e_min(1_{Lambda_3}) = 2 on F_2^6` (proved; round 25 Prop 5.1 plus the same route)
- S0724 `e_min(1_{Lambda_3}) = 2 on F_2^7` (proved; settles round 25 Conj 5.2)
- S0725 `e_min(1_{Lambda_4}) = 2 on F_2^8` (computation; rests on S0371 uniqueness)
- S0726 depth profile of all known witness spans, $n\le10$ (computation)
- S0727 Question: $e^{\min}(\mathbf 1_{\Lambda_k})\le2$ always? ever $1$?

## Hand-back

**Results.**
- **Computed:** 18 private witnesses (Lean D42 to D84, D72/D82/D83 six-term, D82 seven-term, W4 to W8, d9 records D9-2 with 8 terms and D10-2 with 9 terms) parsed and checked exactly to reproduce $\mathbf 1_{\Lambda_k}$. Script `scripts/r29_06_layer.py`, laptop only, numbers only.
- **Proved (S0720 to S0724):** $e^{\min}(\mathbf 1_{\Lambda_k})=0$ at $(4,2)$, and $=2$ at $(5,2)$, $(6,2)$, $(6,3)$, $(7,3)$. The lower bound is S0346(1) (depth $\le1$ forces $r\ge\rho_2$) with $\rho_2>\chi$ (S0342); the upper bound is the witness.
- **Computed (S0725):** $e^{\min}=2$ at $(8,4)$ via S0371 uniqueness plus exact $L_V/L_S(V)$.
- **Computed (S0726):** every known span has $a_{\max}\le2$, $e^{\min}(V,t)\in\{0,2\}$, and a lattice-maximal witness basis. $\lvert\Sigma(V)\rvert=M$ (no extra rays) except $(4,2)$ and the 7-term D82.
- Exps: $[0^{M-1},2]$ for every deep cell with $n\le8$; $[0^{M-2},2,2]$ at $(9,2)$ and $(10,2)$.
- $W_n$: the pair spans have depth $0$ (S0185 confirmed, $n=5..8$). The Lean W4 and W5Sym spans have depth $2$.
- $\chi\in\{5,6\}$ cells: the six-term witness spans have $e^{\min}(V,t)=2$. At $(7,2)$: $e^{\min}\ge2$ if $\chi=5$ (S0346, $\le5$ terms forces depth $\ge2$), and $\le2$ if $\chi=6$. No other six-term decompositions are listed anywhere in the private folder.
- **Computed (side):** `D10-2-upper-9.json` exactly re-verified: $\chi(D^{10}_2)\le9$, better than S0370's stated $11$. Coordinator: card or update S0370.

**Answer.** Yes: while $\chi$ grows from 2 to 6 (and to 9 on witnesses) the layer's depth stays at $0$ or $2$, never $1$, never $\ge3$.
- **Mechanism (Computed):** the depth $2$ sits on one same-flat real sign pair $\{\mathbf 1_E,\pm(-1)^q\mathbf 1_E\}$ with coefficients $\pm\frac12$, two rays and exps $[0,2]$, so $q$ is non-affine. This is the sieve pair of S0110/S0125 and S0182 on a hyperplane or codim-2 flat. All other terms are small flats at depth 0.
- The spans are rigid ($\Sigma(V)=B$), so no exchange is possible. The mechanism is not Pauli/Z-split (S0405): the deep pair is not a Pauli pair.
- Exception: at $(10,2)$ one of the two exponent-$2$ divisors is not carried by a same-flat pair (Section 6.1); not analysed.

**Dichotomy (Sketch).** The real target shows bounded, rigid depth at polynomial (tiny) dimension, with no sign-chain-type catch-up. But $n\le10$ cannot see $T\le n^{1-2/k}$ ($<3.2$), so the data are consistent with both branches. The lower bound $2$ is the $\mathbb F_2$ shadow (S0346, S0342); a depth-$3$ lower bound would need the depth-2 shadow to fail, which S0346(4) says counting cannot show at $k=2$.

**Next.**
1. Analyse the second exponent-2 divisor of the $(10,2)$ witness (which terms; is it a hidden pair after exchange?).
2. Compute $\rho_2(\delta_{8,4})$ to make S0725 independent of uniqueness.
3. Decide $\rho_2(\delta_{7,2})\in\{6,7\}$: $7$ gives $e^{\min}(D^7_2)=2$ if $\chi=6$.
4. Route 07: S0346(1) is a target-specific lever, giving depth $\ge2$ whenever $\rho_2>\chi$.

**Needs.** None from other routes.
