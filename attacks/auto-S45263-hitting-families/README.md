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

`hit_lp.py` (LP over all $3^n$ subcubes, HiGHS; hill climbing over families of $c$ disjoint random tiles) and `hit_show.py` (the optimal decomposition and the dual for one family).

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

From agent 04 (`04-agent-upper.md`, section 2), checked and rewritten here. A *node* is $(B,\mathcal F)$: a subcube $B$ and a family $\mathcal F$ of $c$ pairwise disjoint subcubes of $B$, with zero set $Z=B\setminus\bigcup\mathcal F$. $\xi_{\rm sub}(Z)=\Lambda_{\rm sub}(1_Z)^2/|Z|$ does not depend on the ambient cube.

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
- *Counting.* So there are at most $c-2$ M2 moves, hence at most $2c-3$ non-M1 nodes, hence at most $2c-3$ M1 pieces, each of $\xi_{\rm sub}<6$. $P$ never increases, so $P\le c-1$ at the end.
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
- Tree families are reached with M1 moves as well, which gives $\xi_{\rm sub}<36c$, the order of [[S45261]] (`04-agent-upper.md`, Cor 2.4).
- Products $Z_1\times Z_2$ are reducible. So hard instances, if any, are prime.
- Agent 04 also proved that a bound polynomial in $c$ and $\log(1/\mu)$, or in $c$ and the largest codimension, is equivalent to HIT itself. So such bounds are not partial results.

**Agent 05 (lower bounds, `05-agent-lower.md`).**
- $\Lambda_{\rm sub}$ is exactly multiplicative on products, and $\Lambda_{\rm sub}(1_{\{01,10,11\}})=1+\sqrt2$. So the exponent of any polynomial bound on $\xi_{\rm sub}$ is at least $\log_2\frac{(1+\sqrt2)^2}{3}\approx0.958$.
- Dual witnesses built from one Fourier character give at most $c$. Witnesses built from the rectangles of one split of the bits give at most $(c+1)(n+2)^2$, because $1_Z$ has rank at most $c+1$ across every split.
- No superpolynomial family was found.

## Log

- run 84: claim opened. Facts 1.1–1.3. LP search at $n=4,6,7$ found $\xi_{\rm sub}\le2c+1$ everywhere, but only dense maximizers. Single-coordinate splits stall at the quasi-polynomial scale (03). Next: search near-tilings directly (minimize $|Z|$ first, then maximize $\xi_{\rm sub}$), test slices and lifted families, and look for a split rule that uses signs.
- run 85: partition-based near-tilings at $n=6,8$ (`hit_part.py`), still $\xi_{\rm sub}\le c+2$, though the walks give $Z$ of density about $1/2$. Two fresh agents started: 04 (polynomial bound) and 05 (counterexample or barrier).
