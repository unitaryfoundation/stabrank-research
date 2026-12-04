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

## Log

- run 84: claim opened. Facts 1.1–1.3. LP search at $n=4,6,7$ found $\xi_{\rm sub}\le2c+1$ everywhere, but only dense maximizers. Single-coordinate splits stall at the quasi-polynomial scale (03). Next: search near-tilings directly (minimize $|Z|$ first, then maximize $\xi_{\rm sub}$), test slices and lifted families, and look for a split rule that uses signs.
- run 85: partition-based near-tilings at $n=6,8$ (`hit_part.py`), still $\xi_{\rm sub}\le c+2$, though the walks give $Z$ of density about $1/2$. Two fresh agents started: 04 (polynomial bound) and 05 (counterexample or barrier).
