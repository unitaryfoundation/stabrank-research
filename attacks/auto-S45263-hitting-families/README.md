# auto-S45263: extent of zero sets of hitting families

Agent B, run 84, 2026-12-04. Claim on [[S45263]] (Q HIT). Ids reserved: S46100–S46139.

**Why this card.** The cards S45100, S45301 and S44101 are held by open pull requests (181, 180, 182), and the owner's rule excludes BWX variants. HIT is concrete and joins the live card [[S42120]] (polynomial rank-extent) in both directions.
- *Yes:* by [[S45262]], a yes makes rank-extent polynomial on laminar subcube lists, a special case of S42120.
- *No:* $1_Z=1-\sum_i1_{T_i}$ has stabilizer rank at most $c+1$. So a family with $\xi$ superpolynomial in $c$ refutes S42120, and with it every chain through S42120. (Hypothesis on the link: none needed, since this is the definition of $\mathcal S_{\rm opt}$.)

**What is known** (dossier):
- product fidelity at least $1/(64c^4)$ ([[S45265]]);
- polynomial extent for a bounded number of multiplicities ([[S45267]]);
- the Möbius bound over the intersection semilattice ([[S45266]]).
None reaches polynomial extent in general.

**Method.**
1. *Subcube extent.* $\xi_{\rm sub}(Z)=\min\big(\sum_k|\alpha_k|\sqrt{|Q_k|}\big)^2/|Z|$ over signed decompositions $1_Z=\sum_k\alpha_k1_{Q_k}$ into subcube indicators. It is an LP over the $3^n$ subcubes, and $\xi\le\xi_{\rm sub}$. Compute it for small $n$ and search for the worst families with $c$ tiles. This gives data on growth only: a large $\xi_{\rm sub}$ does not give a large $\xi$.
2. *Proof attempt.* Look for a signed recursion that keeps the tiles disjoint, guided by the LP optima and their dual witnesses.

## 01 Notation and two easy facts

$Z=\mathbb F_2^n\setminus\bigsqcup_{i\le c}T_i$, tile $T_i=\{y:y_{R_i}=a_i\}$ of codimension $w_i=|R_i|$, density $\mu=|Z|/2^n$. Write $\Lambda$ for the stabilizer extent norm ($\xi=\Lambda^2$ on unit vectors) and $\Lambda_{\rm sub}$ for the same norm restricted to signed sums of subcube indicators, so $\Lambda\le\Lambda_{\rm sub}$.

**Fact 1.1 (certificates).** Every $z\in Z$ lies in a subcube $C_z\subseteq Z$ of codimension at most $c$. Hence $\mu\ge2^{-c}$.
*Proof.* For each $i$ pick $j_i\in R_i$ with $z_{j_i}\ne(a_i)_{j_i}$ ($z\notin T_i$). With $J=\{j_i\}$, $C_z=\{y:y_J=z_J\}$ meets no tile. $\square$

**Fact 1.2 (trivial bound in a subcube).** For a subcube $Q$, $\Lambda_{\rm sub}(1_{Z\cap Q})\le\sqrt{|Q|}+\sum_i\sqrt{|T_i\cap Q|}\le(1+\sqrt{c_Q})\sqrt{|Q|}$, where $c_Q$ is the number of tiles meeting $Q$ (Cauchy–Schwarz with $\sum_i|T_i\cap Q|\le|Q|$). So $\xi_{\rm sub}(Z)\le(1+\sqrt c)^2/\mu\le(1+\sqrt c)^22^c$.

**Fact 1.3 (products).** $\xi_{\rm sub}$ is multiplicative on products $Z_1\times Z_2$: the LP and its dual both tensor, because a subcube of a product is a product of subcubes. The complement of $Z_1\times Z_2$ is $(Z_1^c\times\mathbb F_2^{n_2})\sqcup(Z_1\times Z_2^c)$, which uses $c_1+p_1c_2$ tiles, where $p_1$ is the least number of subcubes partitioning $Z_1$. Example: $Z_0=\{01,10,11\}$ has $c_0=1$, $p_0=2$ and $\xi(Z_0)\ge4/3$ (overlap $\sqrt3/2$ with $|{+}{+}\rangle$). Its powers give $c_k=2^k-1$ and $\xi\ge(4/3)^k$, so any exponent $C$ in HIT is at least $\log_2(4/3)\approx0.415$. Products cannot refute HIT; they only bound $C$ from below.

## 02 Computations of the subcube extent (not part of any proof)

`hit_lp.py` (LP over all $3^n$ subcubes, HiGHS; hill climbing over families of $c$ disjoint random tiles). A helper that printed optimal decompositions was removed to keep the repository lean.

| $c$ | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| best $\xi_{\rm sub}$, $n=6$ | 2.09 | 3.89 | 5.57 | 6.81 | 8.86 | 9.33 | 11.00 | 12.64 | 10.53 | | |
| best $\xi_{\rm sub}$, $n=7$ | 2.09 | 3.89 | 5.57 | 7.79 | 8.76 | 11.27 | 12.62 | 15.03 | 16.23 | 15.81 | 15.14 |

- The values for $c\le3$ agree at $n=6,7$. For $c=1$ the value is $(1+2^{-3/2})/(1-2^{-3/2})$: a codimension-3 tile, decomposed as $1-1_T$.
- The Paley tiling ($n=7$, $c=14$, $|Z|=16$, from `attacks/auto-S43742-tree-lists/README.md`) has $\xi_{\rm sub}=8.85$, attained by a partition of $Z$ into 7 edges and 2 points.
- Every family tested so far has $\xi_{\rm sub}\le2c+1$.
- Non-tree near-tilings (`hit_part.py`): random split/merge walks give subcube partitions, the $c$ largest pieces become the tiles, and the rest is $Z$. Best $\xi_{\rm sub}$ at $n=8$: $2.09,3.89,4.77,5.57,6.81$ for $c=1..5$; $10.66$ ($c=10$), $16.80$ ($c=16$), $19.31$ ($c=20$), $22.20$ ($c=24$). At $n=6$ the best for $c\le20$ is $12.9$. Always $\xi_{\rm sub}\le c+2$.
- Caveat: the maximizers found have density $|Z|/2^n\ge0.4$. Random tiles rarely produce near-tilings, which are the only cases where the trivial bound (Fact 1.2) is weak. For larger $c$ the search is weak.

## 03 Single-coordinate splits reach only the quasi-polynomial scale

The natural induction is on $(c_Q,\dim Q)$ for the claim $\Lambda_{\rm sub}(1_{Z\cap Q})\le K(c_Q)\sqrt{|Z\cap Q|}$, splitting on one coordinate $j$. A split sends each tile fixing $j$ to one half, and copies the others to both halves. If $f_b$ tiles fix $y_j=b$, the halves carry $c-f_1$ and $c-f_0$ tiles, and the Cauchy–Schwarz step needs roughly $K(c-f_1)^2+K(c-f_0)^2\le K(c)^2$.
- *One-sided split* ($f_1=0$). Flip symmetry gives $|Z\cap Q_0|\le|Z\cap Q_1|$. Then $K(c-f_0)\le(\sqrt2-1)K(c)$ suffices, which is polynomial if $f_0\ge\delta c$.
- *Finding a heavy coordinate.* If density $\mu_Q<1/2$, the largest tile has codimension $w^*\le\log_2(2c)$, and every other tile conflicts with it inside $R^*$. So some coordinate is fixed by at least $c/w^*$ tiles: $\delta\approx1/\log_2(2c)$.
- *Two-sided splits* with $f_1$ small but nonzero and the heavier tile mass on side 1 need $K(c)^2-K(c-1)^2\ge K((1-\delta)c)^2$.

The two-sided case forces $K(c)^2=c^{\Theta(\log^2c)}$, and greedy chain splits along the largest tile give $c^{\Theta(\log c)}$ Z-leaves. Both are at or above the scale $2^{O(\log^2c)}$ that [[S44100]] already gives. A polynomial bound needs an argument that does not pay for the tiles copied by a split, for instance one that uses signs inside the pieces.

## 04 Compatible splits: reduction to prime families, linear bound on substitution closures

From agent 04 (`README.md#04-agent-upper`, section 2), checked and rewritten here. A *node* is $(B,\mathcal F)$: a subcube $B$ and a family $\mathcal F$ of $c$ pairwise disjoint subcubes of $B$, with zero set $Z=B\setminus\bigcup\mathcal F$. $\xi_{\rm sub}(Z)=\Lambda_{\rm sub}(1_Z)^2/|Z|$ does not depend on the ambient cube.

**Gluing.** If $Z=Z_1\sqcup Z_2$, then $\Lambda_{\rm sub}(1_Z)\le\Lambda_{\rm sub}(1_{Z_1})+\Lambda_{\rm sub}(1_{Z_2})$, so by Cauchy–Schwarz $\xi_{\rm sub}(Z)\le\xi_{\rm sub}(Z_1)+\xi_{\rm sub}(Z_2)$ (an empty part counts $0$).

**One tile.** If $c=1$ and the tile has codimension $w\ge1$ in $B$, then $1_Z=1_B-1_T$ gives $\xi_{\rm sub}(Z)\le(1+2^{-w/2})^2/(1-2^{-w})\le(1+2^{-1/2})^2\cdot2<6$.

**Moves.**
- *Compatible subcubes.* $Q\subseteq B$ is *compatible* if every tile lies in $Q$ or misses $Q$. Write $\mathcal F_{\rm in}$ for the tiles inside $Q$ and $\mathcal F_{\rm out}$ for the rest.
- *Span.* The span $S$ is the least subcube containing all tiles: $S=\{y\in B:y_J=v_J\}$, where $J$ is the set of coordinates fixed by every tile to the same value $v_j$.
- (M1) If $S\ne B$: $Z=(B\setminus S)\sqcup(Z\cap S)$. The first piece is the zero set of the one-tile node $(B,\{S\})$, so $\xi_{\rm sub}<6$. The second is the node $(S,\mathcal F)$.
- (M2) If $Q\subsetneq B$ is compatible with $2\le|\mathcal F_{\rm in}|\le c-1$: $Z=(Z\cap Q)\sqcup(Z\setminus Q)$. These are the zero sets of the nodes $(Q,\mathcal F_{\rm in})$ and $(B,\mathcal F_{\rm out}\cup\{Q\})$. The second family is disjoint because the outer tiles miss $Q$. The tile counts satisfy $(|\mathcal F_{\rm in}|-1)+(|\mathcal F_{\rm out}|+1-1)=c-1$.

A node is *prime* if $c\ge2$, $S=B$, and no move M2 applies.

**Theorem D.** Let $(B,\mathcal F)$ have $c\ge2$ tiles. Apply M1 and M2 until neither applies, never applying M1 to a node produced by M1, and drop nodes with empty zero set. The one-tile pieces $B\setminus S$ produced by M1 are set aside and never moved again. The stopped nodes $\ell$ that are not M1 pieces are prime, their zero sets are disjoint pieces of $Z$, and
$$\sum_\ell(c_\ell-1)\le c-1,\qquad\xi_{\rm sub}(Z)\le6(2c-3)+\sum_\ell\xi_{\rm sub}(Z_\ell).$$
*Proof.*
- *Potential.* Let $F$ be the number of current non-M1 leaves and $P=\sum(c_v-1)$ over them. Initially $P-F=c-2$, and $P-F\ge0$ always, since each $c_v\ge2$: M2 children have at least 2 tiles, and M1 keeps $c$.
- *Effect of the moves.* M1 changes neither $P$ nor $F$, except when $Z\cap S=\emptyset$. Then the node $(S,\mathcal F)$ is dropped, which lowers $P$ by $c-1\ge1$ and $F$ by $1$, so $P-F$ does not increase; hence $P$ and $P-F$ are still nonincreasing. An M2 with two nonempty children keeps $P$ and raises $F$ by one. An M2 with one empty child keeps $F$ and lowers $P$ by at least one. Both children empty is impossible, since $Z\ne\emptyset$.
- *Counting.* So there are at most $c-2$ M2 moves. M1 applies only to the initial node and to M2 children, at most $1+2(c-2)=2c-3$ nodes, each at most once. Hence there are at most $2c-3$ M1 pieces, each of $\xi_{\rm sub}<6$. $P$ never increases, so $P\le c-1$ at the end.
- *Termination and the bound.* The process ends because both counts are bounded. A stopped node produced by M1 already has span equal to its cube, so every stopped node is prime. The inequality is the gluing step along the tree. $\square$

**Corollary D1 (prime families carry HIT for $\xi_{\rm sub}$).** If every prime node with $c$ tiles has $\xi_{\rm sub}\le Ac^C$ with $C\ge1$, then every node with $c\ge2$ tiles has $\xi_{\rm sub}\le12c+2Ac^C$.
*Proof.* $\sum_\ell Ac_\ell^C\le A\max_\ell\frac{c_\ell^{C}}{c_\ell-1}\sum_\ell(c_\ell-1)\le2Ac^{C-1}(c-1)$. $\square$

**Corollary D2 (substitution closures).** (Corrected after the referee of 06. The first version let $\mathcal G$ be any family, and then the class contains every hitting family: substitute $\mathcal H\times\{0\}$ into the tile $\{y_{n+1}=0\}$ of $\{\{y_{n+1}=0\},\{y_{n+1}=1\}\}$.)
- *Substitution.* Replace a tile $Q\in\mathcal F$ ($|\mathcal F|\ge2$) by a family $\mathcal G$ of $|\mathcal G|\ge2$ disjoint subcubes of $Q$.
- *The class.* $\mathcal C_{c_0}$ is the least class of (cube, family) pairs that contains every family with at most $c_0$ tiles and is closed under this rule: if $(B,\mathcal F)$ and $(Q,\mathcal G)$ are in the class, $Q\in\mathcal F$, $|\mathcal F|,|\mathcal G|\ge2$, then $(B,\mathcal F[Q\leftarrow\mathcal G])$ is in the class. So the inserted family must itself be a member, as a family in the cube $Q$.
- *Claim.* For $c_0\ge2$ and every family in $\mathcal C_{c_0}$ with $c\ge2$ tiles and $Z\ne\emptyset$,
$$\xi_{\rm sub}(Z)\le\beta(c_0)(c-1),\qquad\beta(c_0)=\frac{(1+\sqrt{c_0})^2\,2^{c_0}}{c_0-1}.$$
*Proof.*
- *Base.* For $2\le c\le c_0$: Facts 1.1 and 1.2 give $\xi_{\rm sub}\le(1+\sqrt c)^22^c$. Also $h(c)=(1+\sqrt c)^22^c/(c-1)$ is increasing on the integers $c\ge2$ (not on the reals: $h'(2)<0$), with values $23.3$ at $c=2$ and $29.9$ at $c=3$. Indeed $h(c+1)/h(c)=2\frac{(1+\sqrt{c+1})^2}{(1+\sqrt c)^2}\cdot\frac{c-1}{c}\ge2\cdot\frac12=1$ for $c\ge2$.
- *Step.* In $\mathcal F[Q\leftarrow\mathcal G]$ the cube $Q$ is compatible with $\mathcal F_{\rm in}=\mathcal G$, and $2\le|\mathcal G|\le c-1$. M2 at $Q$ gives exactly the nodes $(Q,\mathcal G)$ and $(B,\mathcal F)$, both members of the class with at least 2 tiles, with $(|\mathcal G|-1)+(|\mathcal F|-1)=c-1$. Apply induction and gluing; a child with empty zero set contributes $0$. $\square$

**Remarks.**
- $\mathcal C_3$ already contains non-tree families. For example, the pinwheel $\{01{*},{*}01,1{*}0\}$ in $\mathbb F_2^3$ has zero set $\{000,111\}$, and substitutions into any of its tiles stay in the class.
- Tree families are reached with M1 moves as well, which gives $\xi_{\rm sub}<36c$, the order of [[S45261]] (`README.md#04-agent-upper`, Cor 2.4).
- Products $Z_1\times Z_2$ are reducible. So hard instances, if any, are prime.
- Agent 04 also proved that a bound polynomial in $c$ and $\log(1/\mu)$, or in $c$ and the largest codimension, is equivalent to HIT itself. So such bounds are not partial results.

**Agent 05 (lower bounds, `README.md#05-agent-lower`).**
- $\Lambda_{\rm sub}$ is exactly multiplicative on products, and $\Lambda_{\rm sub}(1_{\{01,10,11\}})=1+\sqrt2$. So the exponent of any polynomial bound on $\xi_{\rm sub}$ is at least $\log_2\frac{(1+\sqrt2)^2}{3}\approx0.958$.
- Dual witnesses built from one Fourier character give at most $c$. Witnesses built from the rectangles of one split of the bits give at most $(c+1)(n+2)^2$, because $1_Z$ has rank at most $c+1$ across every split.
- No superpolynomial family was found.

## Log

- run 84: claim opened. Facts 1.1–1.3. LP search at $n=4,6,7$ found $\xi_{\rm sub}\le2c+1$ everywhere, but only dense maximizers. Single-coordinate splits stall at the quasi-polynomial scale (03). Next: search near-tilings directly (minimize $|Z|$ first, then maximize $\xi_{\rm sub}$), test slices and lifted families, and look for a split rule that uses signs.
- run 85: partition-based near-tilings at $n=6,8$ (`hit_part.py`), still $\xi_{\rm sub}\le c+2$, though the walks give $Z$ of density about $1/2$. Two fresh agents started: 04 (polynomial bound) and 05 (counterexample or barrier).

# 04-agent-upper

## 04 — upper bounds on $\xi_{\rm sub}(Z)$ for zero sets of hitting families

Agent 04, run 85, 2026-12-04. Claim [[S45263]]. No ledger edits; no ids used.

### 0. Setting and notation

A *node* is a triple $(B,\mathcal F,Z)$: $B$ a subcube of $\mathbb F_2^n$ (the ambient cube), $\mathcal F$ a family of $c=|\mathcal F|$ pairwise disjoint subcubes of $B$ (tiles), and $Z=B\setminus\bigcup\mathcal F\ne\emptyset$. Subcubes of $B$ are subcubes of $\mathbb F_2^n$, so $\Lambda_{\rm sub}(1_Z)$ and $\xi_{\rm sub}(Z)=\Lambda_{\rm sub}(1_Z)^2/|Z|$ do not depend on whether we view $Z$ inside $B$ or inside $\mathbb F_2^n$. Density $\mu=|Z|/|B|$, $L=\log_2(1/\mu)$.

**Gluing inequality (used throughout, proved).** If $Z=Z_1\sqcup Z_2$ then
$$\Lambda_{\rm sub}(1_Z)\le\sqrt{\xi_1|Z_1|}+\sqrt{\xi_2|Z_2|}\le\sqrt{(\xi_1+\xi_2)(|Z_1|+|Z_2|)},$$
so $\xi_{\rm sub}(Z)\le\xi_{\rm sub}(Z_1)+\xi_{\rm sub}(Z_2)$ (Cauchy–Schwarz), with the convention that an empty part contributes $0$.

**Fact 0.1 (one tile, proved).** If $c=1$ with tile of codimension $w\ge1$ in $B$, then $\xi_{\rm sub}(Z)\le(1+2^{-w/2})^2/(1-2^{-w})\le(1+2^{-1/2})^2\cdot2<6$, from $1_Z=1_B-1_T$.

### 1. Ideas tried (one line each; details in later sections)

1. Compatible-subcube splits (a module decomposition of the family): proved subadditive, exact count of tiles. Section 2. **Proved, partial.**
2. Freeing a coordinate with signs, $1_Z=\mathbf 1_j\otimes1_{Z_b}+e_{1-b}\otimes(1_{Z_{1-b}}-1_{Z_b})$: identity proved, recursion does not close. Section 3.
3. Density reformulations: $\mu\ge2^{-\deg 1_Z}$; any bound polynomial in $c$ and $\log(1/\mu)$ is already HIT. Section 4.
4. Unsigned partitions and decision trees: reformulated as a depth moment; heuristic quasi-polynomial barrier from query-complexity separations. Section 5.
5. LP dual: no new certificate found; what a dual must use. Section 6.

### 2. Compatible splits and the reduction to prime families (proved)

**Definitions.** Let $(B,\mathcal F,Z)$ be a node. A subcube $Q\subseteq B$ is *compatible* if every tile lies in $Q$ or is disjoint from $Q$; write $\mathcal F_{\rm in}$, $\mathcal F_{\rm out}$ for the two kinds and $c_{\rm in}=|\mathcal F_{\rm in}|$. The *span* $S$ of $\mathcal F$ is the smallest subcube containing $\bigcup\mathcal F$: if $J$ is the set of coordinates that every tile fixes, all to the same value $v_j$, then $S=\{y\in B:y_J=v_J\}$ (a subcube contains a tile $\{y_R=a\}$ only if it fixes a subset of $R$ with the values $a$).

Two moves:
- **(M1) span cut.** If $S\ne B$: $Z=(B\setminus S)\sqcup(Z\cap S)$. The first part is the zero set of the one-tile node $(B,\{S\})$, so it has $\xi_{\rm sub}<6$ (Fact 0.1); the second is the zero set of the node $(S,\mathcal F)$, with the same $c$ (drop it if empty).
- **(M2) compatible split.** If $Q\subsetneq B$ is compatible with $2\le c_{\rm in}\le c-1$: $Z=(Z\cap Q)\sqcup(Z\setminus Q)$, where $Z\cap Q$ is the zero set of the node $(Q,\mathcal F_{\rm in})$ and $Z\setminus Q$ is the zero set of the node $(B,\mathcal F_{\rm out}\cup\{Q\})$. The tiles of the second node are pairwise disjoint because the outer tiles miss $Q$. Tile counts: $c_{\rm in}\ge2$ and $c-c_{\rm in}+1\ge2$, with $(c_{\rm in}-1)+(c-c_{\rm in})=c-1$. Drop a child whose zero set is empty.

By the gluing inequality, each move gives $\xi_{\rm sub}(\text{parent})\le\sum\xi_{\rm sub}(\text{children})$ (plus $6$ for the M1 piece $B\setminus S$).

A node is **prime** if $c\ge2$, its span is $B$, and no compatible $Q\subsetneq B$ has $2\le c_{\rm in}\le c-1$. For $c\ge3$ a prime node has no coordinate fixed by every tile: if $j$ were one, $f_0+f_1=c$ tiles fix $y_j=0,1$; span $=B$ forces $f_0,f_1\ge1$, and then $\{y_j=b\}$ with $f_b\ge2$ (exists as $c\ge3$) is compatible with $2\le c_{\rm in}=f_b\le c-1$.

**Theorem 2.1 (reduction to prime pieces).** Let $(B,\mathcal F,Z)$ be a node with $c\ge2$ tiles. Run any sequence of moves in which M1 is never applied to a node that M1 produced. Then the stopped nodes $\ell$ have pairwise disjoint zero sets $Z_\ell\subseteq Z$, every $c_\ell\ge2$, and
$$\sum_\ell(c_\ell-1)\le c-1,\qquad\xi_{\rm sub}(Z)\le6(2c-3)+\sum_\ell\xi_{\rm sub}(Z_\ell).$$
In particular, running moves until no move applies, every stopped node is prime.

*Proof.* M1 keeps $c$ and both M2 children have at least $2$ tiles, so every non-M1-piece node has $c\ge2$. Keep the frontier (current leaves, M1 pieces excluded); let $F$ be its size and $P=\sum(c_v-1)$ over it. Initially $P-F=c-2$, and always $P-F\ge0$ since each term $c_v-1\ge1$. M1 changes neither. An M2 with two nonempty children keeps $P$ and raises $F$ by one; with one empty child it keeps $F$ and lowers $P$ by $c-c_{\rm in}\ge1$ or $c_{\rm in}-1\ge1$; with both empty it is impossible since $Z\ne\emptyset$. So every M2 lowers $P-F$ by at least one: at most $c-2$ M2 moves, so at most $1+2(c-2)$ nodes not produced by M1, hence at most $2c-3$ M1 moves, each adding less than $6$. At the end $P\le c-1$. The inequality for $\xi_{\rm sub}$ is the gluing inequality applied along the tree. $\square$

**Corollary 2.2 (HIT reduces to prime families, same exponent).** Let $g(c)$ be the supremum of $\xi_{\rm sub}$ over prime nodes with $c$ tiles (all $n$). If $g(c)\le Ac^C$ for all $c\ge2$ with $C\ge1$, then every node with $c\ge2$ tiles has $\xi_{\rm sub}(Z)\le12c+2Ac^C$.
*Proof.* Theorem 2.1 with a maximal run: $\sum_\ell Ac_\ell^C\le A\max_\ell\frac{c_\ell^C}{c_\ell-1}\sum_\ell(c_\ell-1)\le2Ac^{C-1}(c-1)$, using $c_\ell/(c_\ell-1)\le2$ and $c_\ell\le c$. $\square$

**Corollary 2.3 (linear bound for substitution closures).** *Substitution:* given a family $\mathcal F$ in $B$ with $|\mathcal F|\ge2$, a tile $Q\in\mathcal F$ and a family $\mathcal G$ of $|\mathcal G|\ge2$ disjoint subcubes of $Q$, form $\mathcal F[Q\leftarrow\mathcal G]=(\mathcal F\setminus\{Q\})\cup\mathcal G$. Let $\mathcal C_{c_0}$ be the smallest class of families containing every family with at most $c_0$ tiles and closed under substitution. If $\mathcal F'\in\mathcal C_{c_0}$ has $c\ge2$ tiles and nonempty zero set $Z$, then
$$\xi_{\rm sub}(Z)\le\beta(c_0)\,(c-1),\qquad\beta(c_0)=\frac{(1+\sqrt{c_0})^2\,2^{c_0}}{c_0-1}\quad(c_0\ge2).$$
*Proof.* Induction along the construction. In $\mathcal F'=\mathcal F[Q\leftarrow\mathcal G]$ the cube $Q$ is compatible with $\mathcal F'_{\rm in}=\mathcal G$, and $2\le|\mathcal G|\le c'-1$ where $c'=|\mathcal F|+|\mathcal G|-1$. One M2 move at $Q$ produces exactly the nodes $(Q,\mathcal G)$ and $(B,\mathcal F)$ (those with nonempty zero set), with $(|\mathcal G|-1)+(|\mathcal F|-1)=c'-1$. So $\xi_{\rm sub}(Z')\le\beta(c_0)(|\mathcal G|-1)+\beta(c_0)(|\mathcal F|-1)$. Base: a family with $2\le c\le c_0$ tiles has density $\mu\ge2^{-c}$ in its ambient cube (Fact 1.1 of the README) and $\xi_{\rm sub}\le(1+\sqrt c)^2/\mu$ (Fact 1.2), and $(1+\sqrt c)^22^c/(c-1)$ is increasing for $c\ge2$, so it is at most $\beta(c_0)(c-1)$. (No M1 move is needed.) $\square$
Numerically $\beta(2)=4(1+\sqrt2)^2<23.4$ and $\beta(3)<29.9$. The bound is linear in $c$ for each fixed $c_0$, uniformly in $n$ and in the density.

**Corollary 2.4 (tree families, recovered).** If the tiles are some of the leaves of one decision tree on $B$ (the other leaves lie in $Z$), then $\xi_{\rm sub}(Z)\le6(2c-3)+23.4(c-1)<36c$ for $c\ge2$.
*Proof.* Run: at a tree-family node with $c\ge3$, first apply M1 if the span is not $B$. The span is the subcube of the deepest tree node $u$ whose subtree contains all tiles, and the tiles are leaves of the subtree at $u$, a decision tree on $S$; so the M1 child is again a tree family. Now the root variable $x$ (of the subtree) has $f_0,f_1\ge1$ tiles on its two sides, and some $f_b\ge2$ as $c\ge3$. Apply M2 at $\{x=b\}$: the inner child is the tree family of the subtree on side $b$, and the outer child is the tree family of the tree in which that subtree is collapsed into one leaf, now a tile. Stop at $c=2$. Theorem 2.1 with $\xi_{\rm sub}\le23.4$ for two tiles (Corollary 2.3, $c_0=2$). $\square$
This matches the order of [[S45261]] ($6(4c-3)$, there for the true extent via frames) with an independent, purely combinatorial argument for $\xi_{\rm sub}$.

**What the reduction does not do.** It is a module (substitution) decomposition of the family, so it handles exactly the "hierarchical" part of the problem. Products $Z_1\times Z_2$ are reducible (the cube $P\times\mathbb F_2^{n_2}$ for a piece $P$ of a partition of $Z_1$ is compatible with the $c_2$ tiles $P\times T'$), so the product lower bound $c^{0.415}$ of README Fact 1.3 lives in the reducible part and is consistent with the linear bound there. The hard instances, if any, are prime. A prime family can have tiny density (take a prime subcube partition of $\mathbb F_2^m$ with a point piece $\{z\}$, and let $Z=\{z\}$; the five-piece partition $\{00*,1{*}0,{*}11,101,010\}$ of $\mathbb F_2^3$ with $Z=\{010\}$ is prime with $c=4$, $\mu=1/8$), so the trivial bound alone does not finish prime families; in these examples $\xi_{\rm sub}=1$ though.

### 3. Freeing a coordinate with signs (identity proved; recursion fails)

Fix a coordinate $j$, write $y=(y_j,x)$, $\pi$ for deleting $y_j$, and $Z_b=\{x:(b,x)\in Z\}$. Let $\mathcal F_b$ be the tiles fixing $y_j=b$ ($f_b$ of them) and $\mathcal U$ the tiles not fixing $j$.

**Lemma 3.1 (proved).** For $b\in\{0,1\}$,
$$1_Z=\mathbf 1\otimes1_{Z_b}+e_{1-b}\otimes\Big(\sum_{T\in\mathcal F_b}1_{W_T}-\sum_{T\in\mathcal F_{1-b}}1_{W_T}\Big),\qquad W_T=\pi T\setminus\bigcup_{T'\in\mathcal F_{\bar t}}\pi T',$$
where $\bar t$ is the side opposite to $T$. Here $\mathbb F_2\times Z_b$ is the zero set of the $c-f_{1-b}$ tiles $\mathbb F_2\times\pi T$ ($T\in\mathcal U\cup\mathcal F_b$), and each $W_T$ is the zero set, inside the cube $\pi T$, of at most $f_{\bar t}$ disjoint subcubes $\pi T\cap\pi T'$.
*Proof.* $1_{Z_{1-b}}-1_{Z_b}=1_{Z_{1-b}\setminus Z_b}-1_{Z_b\setminus Z_{1-b}}$. A point of $Z_{1-b}\setminus Z_b$ lies in some $\pi T$ with $T\in\mathcal F_b$, and the $\pi T$, $T\in\mathcal F_b$, are pairwise disjoint (two tiles fixing $y_j=b$ conflict elsewhere). For $U\in\mathcal U$ and $T\in\mathcal F_b$, $U\cap T=\emptyset$ with $U$ free at $j$ forces a conflict off $j$, so $\pi U\cap\pi T=\emptyset$. Hence $\pi T\cap Z_{1-b}=W_T$. Same for the other side. $\square$

So $\Lambda_{\rm sub}(1_Z)\le\Lambda_{\rm sub}(1_{\mathbb F_2\times Z_b})+\sum_{T\in\mathcal F_0\cup\mathcal F_1}\Lambda_{\rm sub}(1_{W_T})$, and choosing $b$ with $|Z_b|\le|Z_{1-b}|$ gives $|\mathbb F_2\times Z_b|\le|Z|$: the $f_{1-b}$ tiles are removed **without** the volume growth of peeling, at the price of up to $f_0+f_1$ defect pieces of total size $|Z_0\triangle Z_1|$, each with at most $\max(f_0,f_1)$ tiles. Peeling one tile ($f_0+f_1=1$) and the one-sided split ($f_{1-b}=0$) are the two extreme cases.

**Why it does not close (the obstruction is exact; that it is unavoidable is heuristic).** With $\Lambda\le\sqrt{K(\cdot)\,|\cdot|}$ inductively and $\delta=|Z_0\triangle Z_1|/|Z|$, Cauchy–Schwarz over the defect pieces and then over the two groups needs
$$\sqrt{K(c-f_{1-b})}+\sqrt{(f_0+f_1)\,K(\max(f_0,f_1))\,\delta}\le\sqrt{K(c)}.$$
This holds with $K$ polynomial when the halves nearly agree ($\delta\le c^{-C'}$ with $f_{1-b}\ge1$) or when $f_0+f_1=O(1)$ and $f_{1-b}\ge1$ with $\delta$ small. It fails for every polynomial $K$ at a coordinate with $f_0\approx f_1\approx c/\log c$ and $\delta=\Theta(1)$: the defect term is about $(c/\log c)^{(C+1)/2}\gg c^{C/2}$. The loss is the count $f_0+f_1$ of defect pieces, each carrying about $f$ tiles; their union $Z_{1-b}\setminus Z_b$ is not a hitting zero set in a subcube, so it cannot be treated as one piece. The defect pieces have tiles $\pi T\cap\pi T'$ given by the bipartite overlap pattern between $\pi\mathcal F_0$ and $\pi\mathcal F_1$, which is generally prime, so Section 2 does not shrink them either. I found no rule for choosing $j$ that is provably good in every prime family.

### 4. Density parameters are not an escape route (proved)

**Lemma 4.1.** $\mu\ge2^{-d}$ where $d=\deg 1_Z\le w_{\max}=\max_i|R_i|$; hence $\xi_{\rm sub}(Z)\le(1+\sqrt c)^22^{w_{\max}}$.
*Proof.* $1_Z=1-\sum_i1_{T_i}$ and $1_{T_i}=\prod_{j\in R_i}[y_j=a_j]$ has degree $|R_i|$. A nonzero multilinear $p$ of degree $\le d$ on $\{0,1\}^n$ has at least $2^{n-d}$ nonzeros: write $p=p_0(x')+y_nq(x')$ with $\deg q\le d-1$; if $p_0$ and $p_0+q$ are both nonzero use induction on each half ($2\cdot2^{n-1-d}$); if one of them vanishes, the other equals $\pm q\ne0$ of degree $\le d-1$, nonzero on $\ge2^{(n-1)-(d-1)}$ points. $\square$

**Proposition 4.2.** Each of the following is equivalent to HIT (polynomial $\xi_{\rm sub}$, up to changing $A,C$): (a) $\xi_{\rm sub}\le A(c\log_2(2/\mu))^C$; (b) $\xi_{\rm sub}\le A(c\,w_{\max})^C$.
*Proof.* (a): $\log_2(1/\mu)\le c$ by README Fact 1.1. (b): peel the set $\mathcal S$ of tiles with $|T|\le|Z|/c^2$: with $Z'=Z\sqcup\bigsqcup_{\mathcal S}T$, $|Z'|\le(1+1/c)|Z|$ and $1_Z=1_{Z'}-\sum_{\mathcal S}1_T$, so $\xi_{\rm sub}(Z)\le(\sqrt{(1+1/c)\,\xi_{\rm sub}(Z')}+1)^2$. Every tile of $Z'$ has $|T|>|Z|/c^2\ge|Z'|/(2c^2)$, so its codimension is $<\log_2(1/\mu')+1+2\log_2c\le c+1+2\log_2c$. Apply (b) to $Z'$. $\square$
So a "partial" bound polynomial in $c$ and $\log(1/\mu)$, or in $c$ and the largest codimension, is not weaker than HIT; it must not be advertised as a partial result.

### 4. Density remarks

### 5. Partitions, decision trees, and a heuristic barrier

**Identity 5.1 (proved).** For a partition $\mathcal P$ of $Z$ into subcubes, with $P(z)$ the piece containing $z$ and $d(z)$ its codimension in $B$,
$$\frac{(\sum_{P\in\mathcal P}\sqrt{|P|})^2}{|Z|}=\Big(\mathbb E_{z\in Z}\,2^{(d(z)-L)/2}\Big)^2,\qquad L=\log_2(1/\mu).$$
(Write $\sqrt{|P|}=\sum_{z\in P}|P|^{-1/2}$ and use $|Z|/|P(z)|=2^{d(z)-L}$.) Let $D(z)$ be the least codimension of a subcube $C$ with $z\in C\subseteq Z$ (README Fact 1.1: $D(z)\le c$). Then every **unsigned** partition costs at least $\big(\mathbb E_{z\in Z}2^{(D(z)-L)/2}\big)^2$. So every method that only produces partitions of $Z$ (decision trees, greedy covering by the dense subcubes of [[S45265]], single-coordinate splits without signs, and the M2 moves of Section 2 if the leaves are partitioned) is capped by the typical certificate gap $D(z)-L$.

**Heuristic barrier (not proved).** If some hitting family with $c$ tiles has $D(z)\ge L+2\Delta$ for at least half of $z\in Z$, every unsigned partition costs at least $2^{2\Delta}/4$. Query complexity has quasi-polynomial separations of exactly this flavour. To my recollection (to be checked before any citation): Göös–Pitassi–Watson (FOCS 2015) and Ambainis–Kokainis–Kothari (CCC 2016) separate decision-tree depth from $\log$ of the subcube partition number by a power $\approx2$, and Balodis–Ben-David–Göös–Jain–Kothari (FOCS 2021, "Unambiguous DNFs and Alon–Saks–Seymour") give an unambiguous $k$-DNF whose complement needs certificates of size $\tilde\Omega(k^2)$. In our language the second says: a hitting family whose tiles have codimension $\le k$ can have points $z\in Z$ with $D(z)=\tilde\Omega(k^2)$. Whether this holds for *typical* $z$, and with $L$ much smaller than $D(z)$, I do not know. If it does with $k\approx\log c$, unsigned partitions cost $2^{\tilde\Omega(\log^2c)}$, which is the quasi-polynomial scale of [[S44100]] and of README section 03. This is the best explanation I have for why all partition-type arguments stall there, and it says a polynomial proof must use cancellation (signed pieces) inside prime families. It is also a lead for agent 05: such a family is a candidate for a superpolynomial $\xi_{\rm sub}$ if a signed dual witness can be built from the bad certificates.

### 6. LP dual (no new result)

$\Lambda_{\rm sub}(1_Z)=\max\{\langle y,1_Z\rangle:\ |y(Q)|\le\sqrt{|Q|}\ \forall Q\}$. What I checked:
- $y=t\,1_Z$ (positive witnesses) gives exactly $\xi_{\rm sub}\ge1/F$, $F$ the best product fidelity; [[S45265]] caps this at $64c^4$. Any superpolynomial witness must be signed.
- Section 2 dualizes: for feasible $y$ and a compatible $Q$, $y1_Q$ is feasible (as $y1_Q(Q')=y(Q'\cap Q)$ and $Q'\cap Q$ is a subcube no larger than $Q'$), and $\langle y,1_Z\rangle=\langle y1_Q,1_{Z\cap Q}\rangle+\langle y,1_{Z\setminus Q}\rangle$. So a witness of value $V$ for $Z$ gives a witness of value $\ge V/2$ for one child, and by Theorem 2.1 a large witness descends to a prime piece; the hard dual witnesses live on prime families.
- For a dual bound one would need, for every $y$ with subcube-discrepancy norm $\le1$, $y(Z)\le K\sqrt{|Z|}$. Writing $y(Z)=y(B)-\sum_iy(T_i)$ only gives the trivial bound; any improvement must use constraints on subcubes that cross tiles, i.e. exactly the overlap structure that makes a family prime. I found no usable inequality.

### 7. Summary

Proved:
- Theorem 2.1 / Corollary 2.2: $\xi_{\rm sub}$ is subadditive under compatible-subcube splits with exact tile bookkeeping $\sum_\ell(c_\ell-1)\le c-1$; hence HIT for $\xi_{\rm sub}$ holds with exponent $C\ge1$ iff it holds for **prime** families (no compatible proper subcube with $2\le c_{\rm in}\le c-1$, span the whole cube), with $\xi_{\rm sub}\le12c+2Ac^C$.
- Corollary 2.3: a **linear** bound $\xi_{\rm sub}\le\beta(c_0)(c-1)$ on the substitution closure of all families with at most $c_0$ tiles, uniformly in $n$ and in the density. It contains iterated substitutions of small prime families that are not tree families (e.g. built from the five-piece partition of $\mathbb F_2^3$). Tree families are handled by the same Theorem 2.1 with M1 moves (Corollary 2.4, $\xi_{\rm sub}<36c$), a combinatorial reproof at the order of [[S45261]].
- Lemma 3.1 (sign identity for freeing a coordinate), Lemma 4.1 ($\mu\ge2^{-w_{\max}}$), Proposition 4.2 (bounds polynomial in $c$ and $\log(1/\mu)$, or in $c$ and $w_{\max}$, are equivalent to HIT), Identity 5.1.

Heuristic only: Section 3's failure analysis for every choice of coordinate; Section 5's barrier for unsigned partitions, which rests on query-complexity separations cited from memory.

Not done: any bound for prime families beyond the trivial $(1+\sqrt c)^2/\mu$ and the quasi-polynomial bound of [[S44100]]. Suggested next step: compute $\xi_{\rm sub}$ only on prime families (filter the searches of `hit_part.py` by Section 2's test), since every other family reduces to them with no loss in the exponent.

Outcome: partial $\xi_{\rm sub}(Z)\le\beta(c_0)(c-1)$ with $\beta(c_0)=(1+\sqrt{c_0})^22^{c_0}/(c_0-1)$ for the substitution closure of families with at most $c_0$ tiles (tree families: $<36c$), and HIT for $\xi_{\rm sub}$ reduces, with the same exponent $C\ge1$, to prime families

# 05-agent-lower

## 05 — lower bounds for HIT (agent lower)

Card: S45263 (Q-HIT). Goal: superpolynomial lower bound on $\xi(|Z|^{-1/2}1_Z)$ or on $\xi_{\rm sub}(Z)$, or a proved barrier.

**Summary.** No superpolynomial lower bound found. Proved here: (P1) $\Lambda_{\rm sub}$ is a projective tensor norm, so it is exactly multiplicative; (P2) the product family $Z_0^{m}$ has $\xi_{\rm sub}=\big(\tfrac{3+2\sqrt2}{3}\big)^m=(c+1)^{0.958}$, so the exponent in any polynomial bound on $\xi_{\rm sub}$ is at least $0.958$; (P3) every *character* dual witness gives at most $c$ (tight on parity); (P4) every dual witness that uses only the rectangle structure of *one* bipartition of the bits gives at most $(c+1)(n+2)^2$. P4 is the reason the communication-complexity separations (CIS, partition number) cannot be imported: their two-party analogue of HIT is true up to $\log$ factors in the matrix size. The query-complexity separations bound only monochromatic covers (positive decompositions), which the signed bound $1_Z=1-\sum_i1_{T_i}$ bypasses.

### 1. Setup and notation

$Z=\mathbb F_2^n\setminus\bigsqcup_{i\le c}T_i$, $T_i=\{y:y_{R_i}=a_i\}$, $w_i=|R_i|$, $\mu=|Z|/2^n$. $\Lambda_{\rm sub}(f)=\min\{\sum_k|\alpha_k|\sqrt{|Q_k|}:f=\sum_k\alpha_k1_{Q_k}\}$, $\xi_{\rm sub}(Z)=\Lambda_{\rm sub}(1_Z)^2/|Z|$. Dual: $\Lambda_{\rm sub}(f)=\max\{\langle y,f\rangle:\|y\|_*\le1\}$ with $\|y\|_*=\max_Q|y(Q)|/\sqrt{|Q|}$ over subcubes $Q$. A *dual witness* is any $y$ with $\|y\|_*\le1$; it certifies $\xi_{\rm sub}(Z)\ge\langle y,1_Z\rangle^2/|Z|$.

**P1 (proved; tensor form).** On $\mathbb R^2$ let $\|\cdot\|_a$ be the gauge of the hexagon ${\rm conv}\{\pm e_0,\pm e_1,\pm(e_0+e_1)/\sqrt2\}$; its dual norm is $\|(p,q)\|_a^*=\max(|p|,|q|,|p+q|/\sqrt2)$. A normalized subcube indicator $1_Q/\sqrt{|Q|}$ is $\bigotimes_j v_j$ with each $v_j\in\{e_0,e_1,(e_0+e_1)/\sqrt2\}$, i.e. an extreme point of the unit ball of $\|\cdot\|_a$, and every $\pm$ product of extreme points is of this form. Hence $\Lambda_{\rm sub}$ is the projective tensor norm on $\bigotimes^n(\mathbb R^2,\|\cdot\|_a)$ and $\|\cdot\|_*$ is the injective norm over $\|\cdot\|^*_a$. Consequences: (a) $\Lambda_{\rm sub}(f\otimes g)=\Lambda_{\rm sub}(f)\Lambda_{\rm sub}(g)$ (tensor the decompositions for $\le$, tensor the dual witnesses for $\ge$: a subcube of a product is a product of subcubes, so $\|y\otimes y'\|_*=\|y\|_*\|y'\|_*$); (b) a product $y=\bigotimes_jy_j$ has $\|y\|_*=\prod_j\|y_j\|_a^*$.

### 2. Candidate families

**P2 (proved; the OR-product family).** $Z_0=\{01,10,11\}\subset\mathbb F_2^2$ ($c_0=1$). Then $\Lambda_{\rm sub}(1_{Z_0})=1+\sqrt2$.
- $\le$: $1_{Z_0}=1_{\{1*\}}+1_{\{01\}}$, cost $\sqrt2+1$.
- $\ge$: $y_{00}=-1$, $y_{01}=y_{10}=1$, $y_{11}=\sqrt2-1$. Points: $|y_x|\le1$. Edges: $y_{00}+y_{01}=0$, $y_{01}+y_{11}=\sqrt2$, $y_{00}+y_{10}=0$, $y_{10}+y_{11}=\sqrt2$, all $\le\sqrt2$. Whole cube: $\sqrt2\le2$. So $\|y\|_*=1$ and $\langle y,1_{Z_0}\rangle=1+\sqrt2$. (Optimality also follows from $2a+b=a+(a+b)\le1+\sqrt2$ in the symmetric reduction.)

By P1(a), $Z=Z_0^m\subseteq\mathbb F_2^{2m}$ has $\xi_{\rm sub}(Z)=\big((1+\sqrt2)^2/3\big)^m=\big(\tfrac{3+2\sqrt2}3\big)^m$. By README Fact 1.3 its complement is a disjoint union of $c=2^m-1$ subcubes ($c_{k+1}=c_k+2^k$, using $p_0=2$). So $\xi_{\rm sub}=(c+1)^{\gamma}$ with $\gamma=\log_2\frac{3+2\sqrt2}{3}\approx0.9581$. **Any bound $\xi_{\rm sub}\le Ac^C$ needs $C\ge0.958$.** For comparison, the trace-norm witness of one cut (P4 below) gives only $(5/3)^m$, exponent $0.737$: $M_{Z_0}=\begin{pmatrix}0&1\\1&1\end{pmatrix}$ has singular values $(\sqrt5\pm1)/2$, trace norm $\sqrt5$.

*Remark (heuristic).* Products of a base $Z_1$ with $p_1$ pieces and $c_1$ tiles give $c_m\approx c_1p_1^{m-1}$ and $\xi_{\rm sub}\le p_1^m$ (Cauchy–Schwarz on the partition), so products of a base whose complement tiling is the one of Fact 1.3 have exponent at most $1$. A product with a cheaper tiling of the complement would need a new idea; none found.

### 3. Lower-bound tools and their caps

**P3 (proved; character witnesses give at most $c$).** For $S\subseteq[n]$ let $w_S=\bigotimes_{j\in S}(1,-1)\otimes\bigotimes_{j\notin S}(1,1)/\sqrt2$. By P1(b) $\|w_S\|_*=1$, and $\langle w_S,1_Z\rangle=2^{(n+|S|)/2}\hat1_Z(S)$ with $\hat f(S)=2^{-n}\sum_xf(x)(-1)^{x_S\cdot\mathbf 1}$. So $\xi_{\rm sub}(Z)\ge F_S:=2^{|S|}\hat1_Z(S)^2/\mu$. Claim: $F_S\le g_S\le\min(c,2^{|S|})$ for $S\ne\emptyset$, where $g_S$ is the number of distinct patterns $a_i|_S$ among tiles with $S\subseteq R_i$.
*Proof.* (i) Z side: $\hat1_Z(S)=2^{-|S|}\sum_{b\in\mathbb F_2^S}\pm\mu_b$ with $\mu_b$ the density of $Z$ in $\{x_S=b\}$, so $|\hat1_Z(S)|\le\mu$ and $F_S\le2^{|S|}\mu$. (ii) Tile side: $\hat1_Z(S)=-\sum_{i:S\subseteq R_i}\pm2^{-w_i}$ (other tiles and the constant have no $S$-coefficient). Tiles with the same pattern $b$ on $S$ are disjoint subcubes of $\{x_S=b\}$, so their $2^{-w_i}$ sum to at most $2^{-|S|}$; hence $|\hat1_Z(S)|\le g_S2^{-|S|}$ and $F_S\le g_S^22^{-|S|}/\mu$. The minimum of (i) and (ii) is at most their geometric mean $g_S$. $\square$
Tight: $Z$ = even-weight vectors, $c=2^{n-1}$ point tiles, $F_{[n]}=2^n\cdot\frac14/\frac12=2^{n-1}=c=\xi_{\rm sub}(Z)$.

**P4 (proved; one-cut witnesses give at most $(c+1)(n+2)^2$).** Fix a bipartition $[n]=A\sqcup B$ and view $f$ as a $2^{|A|}\times2^{|B|}$ matrix $M_f$. Let $\Lambda_{A|B}(f)=\min\sum_k|\alpha_k|\sqrt{|R_k|}$ over decompositions into combinatorial rectangles $R_k=S_k\times T_k$ ($S_k\subseteq\mathbb F_2^A$, $T_k\subseteq\mathbb F_2^B$ arbitrary). Every subcube is such a rectangle, so $\Lambda_{A|B}\le\Lambda_{\rm sub}$; equivalently, a $y$ with $|y(R)|\le\sqrt{|R|}$ for all rectangles of the cut is a dual witness for $\Lambda_{\rm sub}$ (a *one-cut witness*). Claim:
$$\Lambda_{A|B}(1_Z)^2\le4(1+|A|\ln2)(1+|B|\ln2)\,(c+1)\,|Z|\le(n+2)^2(c+1)|Z|.$$
*Proof.* (1) $M_{1_Z}=J-\sum_iM_{1_{T_i}}$ and each subcube is a rectangle, so ${\rm rank}\,M_{1_Z}\le c+1$ and $\|M_{1_Z}\|_{\rm tr}\le\sqrt{c+1}\,\|M_{1_Z}\|_F=\sqrt{(c+1)|Z|}$. (2) Layer cake: for $v\in\mathbb R^N_{\ge0}$ sorted $v_{(1)}\ge\dots\ge v_{(N)}$, $v=\sum_\ell(v_{(\ell)}-v_{(\ell+1)})1_{S_\ell}$ with $S_\ell$ the top $\ell$ entries; cost $\sum_\ell v_{(\ell)}(\sqrt\ell-\sqrt{\ell-1})\le\sum_\ell v_{(\ell)}/\sqrt\ell\le\|v\|_2\sqrt{1+\ln N}$. Splitting a signed $u$ into $u^\pm$ costs $\le\sqrt2\|u\|_2\sqrt{1+\ln N}$. (3) For unit $u,v$, $uv^T=\sum_{k,l}\beta_k\gamma_l1_{S_k\times T_l}$ costs at most the product of the two costs, $\le2\sqrt{(1+\ln N_A)(1+\ln N_B)}$. (4) Apply (3) to each term of the SVD $M=\sum\sigma_ku_kv_k^T$ and use (1). For the last inequality, $4(1+a\ln2)(1+b\ln2)\le(2+n\ln2)^2\le(n+2)^2$ for $a+b=n$. $\square$

*Reading.* P4 is uniform in $c$ only up to $(n+2)^2$. For families with $n\le{\rm poly}(c)$, which includes the lifted query separations in their usual parameters (heuristic: a lift of $f$ on $N$ coordinates by a $b$-bit gadget has $n=Nb$, and in those constructions $c\ge N$), every one-cut witness gives at most ${\rm poly}(c)$. So a superpolynomial lower bound on $\xi_{\rm sub}$ must use a witness that is genuinely multipartite (at least three parts), and by P3 not a single character. For $t\ge3$ parts the rank-to-trace-norm step (1) has no analogue (heuristic example: the rank-2 tensor $u^{\otimes n}-v^{\otimes n}$ with $u\approx v$ has projective norm up to about $\sqrt n$ times its $\ell_2$ norm; I checked only the upper bound $n\|u-v\|$ against $\ell_2\approx\sqrt n\|u-v\|$). That is where a counterexample would have to live.

### 4. Codes and point sets

**P5 (proved).** Let $Z=\mathcal C$ be a binary linear code of dimension $\kappa$ ($m=2^\kappa$), minimum distance $d$, dual distance $d^\perp$.
- (a) If $d\ge2\log_2m$ then $\xi_{\rm sub}(Z)=m$. ($\le$: the $m$ points. $\ge$: $y=1_Z$; a subcube with $k\ge2$ codewords has dimension $\ge d\ge2\log_2k$, so $|Q|\ge k^2$ and $\|y\|_*\le1$; $\langle y,1_Z\rangle^2/|Z|=m$.)
- (b) Every tiling of the complement has $c+1\ge2^{\min(d,d^\perp,n+1)-1}$. (Take $|A|=\min(d,d^\perp,n+1)-1$. Row $u$ of $M_{1_\mathcal C}$ is a coset of $K_B=\{v:(0,v)\in\mathcal C\}$ or empty; distinct cosets are disjoint, so the rank is the number of rows $u\in\pi_A(\mathcal C)$ modulo $K_A=\{u:(u,0)\in\mathcal C\}$. $|A|<d$ gives $K_A=0$, $|A|<d^\perp$ gives $\pi_A(\mathcal C)=\mathbb F_2^A$. So the rank is $2^{|A|}$, and the rank is at most $c+1$.)

So a code refutes polynomial $\xi_{\rm sub}$ only if $d\ge2\kappa$ and its complement tiles with $c=2^{o(\kappa)}$ pieces, which by (b) forces $d^\perp=o(\kappa)$. Example with $d^\perp=2$: $\{0^r,1^r\}^{\kappa}$ ($r\ge2\kappa$), a product, has $c=2(r-1)(2^\kappa-1)$ by Fact 1.3 and $\xi_{\rm sub}=2^\kappa\approx c/(2r)$: linear. Heuristic: low-weight dual words make the code close to a product, and products are polynomial (P2 remark). Also, for a linear code the true extent is $\xi=1$ (a stabilizer state), so codes can never refute HIT itself, only the subcube method. More generally any affine $Z$ is useless for HIT.

*Side remark (proved).* If no two points of $Z$ are adjacent, the $n$ neighbours of each $z\in Z$ lie in $n$ distinct tiles: a subcube containing $z+e_j$ and $z+e_k$ ($j\ne k$) contains $z$. Counting these adjacencies against $\sum_iw_i2^{-w_i}\le\log_2c+0.531$ (entropy, from $\sum_i2^{-w_i}\le1$) bounds $c$ from below for well-spread independent sets; I did not get a bound beyond P5(b).

### 5. Why the literature candidates fail (partly heuristic)

*Recollections, not checked in this session:* Göös (FOCS 2015) gives a function whose 1-inputs are partitioned by width-$k$ certificates (unambiguous DNF) while some 0-input needs CNF width $k^{1+\epsilon}$ ($\epsilon\approx0.128$ after lifting, a CIS lower bound $\Omega(\log^{1.128}N)$); Balodis–Ben-David–Göös–Jain–Kothari (arXiv:2102.08348) improve the width gap to $\tilde\Omega(k^2)$, giving near-optimal CIS and Alon–Saks–Seymour separations; Göös–Pitassi–Watson and Ambainis–Kokainis–Kothari separate deterministic complexity from partition number.

1. **They bound monochromatic covers only.** All these lower bounds concern covers of the 0-side by subcubes (or rectangles) *inside* $Z$. Such covers are the positive decompositions of $1_Z$. For those, the best general lower bound is the fractional one, $\Lambda_+(Z)^2/|Z|\ge\max_{\nu}\big(|Z|\max_{Q\subseteq Z}\nu(Q)^2/|Q|\big)^{-1}$ over distributions $\nu$ on $Z$ (proved, LP duality; $\nu$ uniform gives $|Z|/\max_{Q\subseteq Z}|Q|$). The signed decomposition $1-\sum_i1_{T_i}$ costs $\xi_{\rm sub}\le(1+\sqrt c)^2/\mu$ and needs no monochromatic piece. So these separations bear on $\xi_{\rm sub}$ only if $\mu=c^{-\omega(1)}$, and even then only through the signed problem, which they do not address.
2. **Their two-party forms are capped by P4.** CIS and the partition-number separations are statements about rectangles of one cut. Every subcube is a rectangle of every cut, but the rectangle version of HIT holds up to $(n+2)^2$ (P4), because the 1-side partition makes $M_{1_Z}$ rank $\le c+1$. Any argument that transfers a communication lower bound through one cut gives at most $(c+1)(n+2)^2$.
3. **Dense covers resist counting.** A lower bound on disjoint covers of $Z$ by subcubes of $Z$-density $\ge1/p$ cannot come from counting captured zeros: by S45265 one subcube already captures more than $|Z|/(16c^3)$ zeros. It would have to come from the interaction of disjoint pieces, a partition-number type argument, and the signed setting has no analogue of the monochromatic constraint that drives those arguments.
4. **Products** (P2) give exponent $<1$; **characters** (P3) give at most $c$; **codes and affine sets** (P5) give nothing for $\xi$ and need $d^\perp=o(\log m)$ for $\xi_{\rm sub}$.

### 6. Where a counterexample would have to live (heuristic)

A family with superpolynomial $\xi_{\rm sub}$ needs all of: $\mu=c^{-\omega(1)}$ (Fact 1.2); no polynomial disjoint cover by subcubes of $Z$-density $1/{\rm poly}(c)$; a dual witness that is not a character (P3), not feasible for the rectangles of a single cut (P4, when $n\le{\rm poly}(c)$), and not a tensor power of a small witness (P2). For HIT itself, in addition, $Z$ must be far from affine and the witness must beat entangled stabilizer states, which $\xi_{\rm sub}$ ignores. The natural next object is a genuinely three-party construction: tiles that are products of rectangles across three blocks, where tensor rank $c+1$ does not control the projective norm. I found no candidate with a computable witness.

**Suggested cards for the coordinator** (ids from the S46100–S46139 block if adopted; I did not edit the ledger):
- P2 as a proposition: the OR-product family has $\xi_{\rm sub}=(c+1)^{\log_2((3+2\sqrt2)/3)}$, so the exponent of any polynomial bound on $\xi_{\rm sub}$ is at least $0.958$.
- P3 + P4 as a barrier proposition: character witnesses give at most $c$; one-cut witnesses give at most $(c+1)(n+2)^2$.

Attempt lines for `ledger/attempts/S45263-2026-12-04-lower.md` (format of README "Attempts"):
- **partial** Lower bound via product witnesses: exact $\xi_{\rm sub}$ of $Z_0^m$, exponent $0.958$, polynomial.
- **dead** Lower bound via Fourier characters: capped at $c$ (P3).
- **dead** Lower bound via one bipartition (trace norm, CIS/partition-number lifts): capped at $(c+1)(n+2)^2$ (P4).
- **dead** Query separations (Göös, BBGJK): bound monochromatic covers only; signed $1-\sum_i1_{T_i}$ bypasses them.
- **partial** Codes: $\xi_{\rm sub}=m$ when $d\ge2\log_2m$, but $c+1\ge2^{\min(d,d^\perp)-1}$; useless for $\xi$.

Outcome: partial no superpolynomial family; proved that $\xi_{\rm sub}$ exponent is at least $0.958$ (OR-products), that character witnesses give at most $c$, and that any lower-bound witness using one bipartition gives at most $(c+1)(n+2)^2$, which blocks the import of CIS and partition-number separations
