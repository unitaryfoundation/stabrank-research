# auto-S43742-tree-lists: product lists as families of subcubes

Owner's session, 2026-12-03. Claim on S43742 (Conj HF), pull request 162, card ids S45260-S45299.

Target: polynomial rank-extent for product stabilizer lists with dependent rays on a qubit, the smallest class where S42120 is open (S44100 gives $2^{O(\log^2k)}$, S44580 shows that sublists fail). These notes are about frames that may leave the span (the form of HF) and about a reduction. They do not search for in-span bases (S43822).

## Dictionary

Fix on each qubit $j$ the basis $|0\rangle,|1\rangle$ and a third stabilizer ray $a_j=(|0\rangle+i^{c_j}|1\rangle)/\sqrt2$, $c_j\in\mathbb Z_4$. A word over the alphabet $\{|0\rangle,|1\rangle,a_j\}$ is the unit vector
$$\phi_Q=|Q|^{-1/2}\,1_Q\,\chi,\qquad\chi(y)=\prod_ji^{c_jy_j},$$
where $Q\subseteq\mathbb F_2^n$ is the subcube that fixes $y_j$ where the letter is $|0\rangle$ or $|1\rangle$ and is free where it is $a_j$. Multiplication by $\chi$ is a diagonal Clifford, so one may take $\chi=1$. Every three-ray alphabet that contains an orthogonal pair has this form after a one-qubit Clifford. So a product list over such alphabets is a family of $k$ subcubes of $\mathbb F_2^n$, and its span is the span of their indicators.

With all six rays a word is a subcube with its own $\mathbb Z_4$ product character on the free coordinates. That case, and the alphabets of three mutually unbiased rays, are not treated here.

A family of subcubes is *laminar* if any two members are disjoint or nested. It is a *tree family* if all members are nodes of one decision tree on the bits. Tree families are laminar. The three subcubes $\{y_1=1,y_2=0\}$, $\{y_2=1,y_3=0\}$, $\{y_3=1,y_1=0\}$ are laminar and not a tree family.

## Results

| card | file | statement |
|---|---|---|
| S45260 | `README.md#01-laminar-floor` | a laminar family in which every member keeps a fraction $\theta$ outside its children has Gram floor $\theta/(4-2\theta)$ |
| S45261 | `README.md#02-tree-frames` | $k$ nodes of a decision tree lie in the span of at most $4k-3$ nodes with Gram floor $\frac16$; $\xi\le6(4k-3)\|v\|^2$, uniformly in $n$ |
| S45262 | `README.md#03-laminar-hitting` | $E(c)\le S_{\rm lam}(c+1)$ and $S_{\rm lam}(k)\le k\max_{c<k}E(c)$: laminar lists are the problem of zero sets of hitting families |
| S45263 | (question HIT) | is $E(c)$ bounded by a polynomial in $c$? |
| S45264 | `README.md#04-frame-inequality` | $\sum_i\|P_{R_i}v\|^2\ge\|v\|^2$ on the span of subcubes with fixed sets $R_i$ |
| S45265 | `README.md#05-product-fidelity` | a zero set of $c$ disjoint subcubes has a subcube $A$, $|A|>|Z|/4c^2$, of zero density at least $1/4c$; product fidelity above $1/(64c^4)$ |
| S45266 | `README.md#06-lattice-criterion` | junta projections of nonnegative vectors are cheap; extent bound from the intersection lattice of the fixed sets |
| S45267 | `README.md#07-few-multiplicities` | $\xi(v_Z)\le4(1+c)^{2s+2}$ with $s$ the number of distinct multiplicities |

So the fidelity half of HIT is true: no counterexample can be certified by stabilizer fidelity. The extent half is open.

## Question HIT

$E(c)$ is the supremum of $\xi(v_Z)$ over zero sets $Z$ of at most $c$ pairwise disjoint subcubes of a subcube. Is $E(c)\le Ac^C$?

- Yes gives polynomial rank-extent for every laminar product list (S45262). It does not give general product lists: an arbitrary family of $k$ subcubes has up to $2^k$ cells and is not reduced to laminar families here.
- No refutes S42120 (hence HF S43742 and IN-SPAN S43822) with product states, and puts the truth for product lists at the quasi-polynomial scale of S44100. It would not touch the goal, which needs only $2^{O(k^\gamma)}$, $\gamma<\frac12$ (HF$_{\rm qp}$, S44101).

Known about $E(c)$, with $\zeta=|Z|/|Q|$:
1. $E(c)\le2^{O(\log^2c)}$, by S44100 on the $c+1$ product states.
2. Signed bound: $1_Z=1_Q-\sum1_{Q_i}$ gives $\xi(v_Z)\le(1+\sqrt c)^2/\zeta$. So only almost tiled cubes matter.
3. Tree families: $\xi(v_Z)\le6(4c+1)$ (S45261 with $k=c+1$).
4. Covers: if $Z$ is covered by $L$ disjoint subcubes $A_l$, each meeting $Z$, then applying 2 in each gives $\xi(v_Z)\le(1+\sqrt c)^2L\sum_l|A_l|/|Z|$. So $E$ is polynomial if zero sets always have a cover by polynomially many disjoint subcubes of total volume polynomial in $|Z|$. Greedy use of S45265 gives such a cover with a number of subcubes that I can only bound quasi-polynomially.
5. A zero $z$ has at most $c$ neighbours outside $Z$ (a tile containing $z\oplus e_j$ fixes $y_j$), so $\zeta\ge2^{-c}$ by the edge-isoperimetric inequality.

Literature, from abstracts only:
- Balodis, Ben-David, Göös, Jain, Kothari, arXiv:2102.08348: an unambiguous $k$-DNF that needs CNF width $\tilde\Omega(k^2)$. This is about exact monochromatic subcubes inside $Z$; extent may use signed sums and stabilizer states that are not products.
- Filmus, Hirsch, Riazanov, Smal, Vinyals, arXiv:2302.06241 (hitting formulas) and Filmus et al., arXiv:2212.14685 (irreducible subcube partitions).

## Structure and examples (not carded)

**Boundary tournaments.** For a zero $z$ let $J(z)$ be the directions $j$ with $z\oplus e_j\notin Z$ and $T_j(z)$ the tile containing $z\oplus e_j$. These tiles are distinct, each fixes $y_j$ against $z$ and agrees with $z$ on its other fixed coordinates, and for $j\ne l$ in $J(z)$ either $T_j(z)$ fixes $l$ or $T_l(z)$ fixes $j$ (otherwise both contain $z\oplus e_j\oplus e_l$). So at most $2w-1$ tiles adjacent to $z$ have at most $w$ fixed coordinates. For tree families the tournament is transitive.

**Slices.** $Z=\{|y|=w\}$ needs exactly $c=\binom n{w+1}+\binom n{w-1}$ tiles: a tile that avoids $Z$ fixes at least $w+1$ ones or at least $n-w+1$ zeros, and then contains at most one point of weight $w+1$, respectively $w-1$; the tiles "first $w+1$ ones" and "first $n-w+1$ zeros" attain it. Here $|\langle\phi_A,v_Z\rangle|^2\ge1/|Z|\ge1/c$ for a point $A$, although all cut ranks of $1_Z$ are at most $w+1$. So cut rank does not control $c$.

**Linear codes.** For $Z$ a linear code and $B$ an information set, the rank of $1_Z$ across $(B,B^c)$ is $2^{\rho(B^c)}\le c+1$ and the subcube $\{y_{B^c}=0\}$ has $|\langle\phi_A,v_Z\rangle|^2=2^{-2\rho(B^c)}$. So the product fidelity is at least $(c+1)^{-2}$ while $F=1$. Example: $\{000,111\}^s$ has product fidelity $2^{-s}$ and needs $c\ge2^s-1$.

**The Paley tiling.** On $\mathbb Z_7$ with $j\to j+1,j+2,j+4$, the 14 subcubes
$$T_j=\{y_j=1,\ y_{j+1}=y_{j+2}=y_{j+4}=0\},\qquad T'_l=\{y_l=0,\ y_{l-1}=y_{l-2}=y_{l-4}=1\}$$
are pairwise disjoint and leave 16 zeros: $0$, the all-ones word, 7 words of weight 3 and 7 of weight 4. The zero set is not a linear code, its product fidelity is $\frac18$ and $F=\frac12$ (`check_hitting.py`). This is a hitting family that is not a tree family and whose boundary tournaments are not transitive. The same recipe works for any tournament in which every ordered pair of distinct vertices is joined by a directed path of length 2, but for larger Paley tournaments the tiles cover a vanishing fraction of the cube.

**What a counterexample to HIT must be.** A zero set that has a dense subcube of volume about $|Z|$ in every restriction (S45265) and still has superpolynomial extent. By item 4 it cannot be covered by polynomially many disjoint subcubes of density $1/\mathrm{poly}$.

## Checks

Run as in `scripts/README-MEMORY.md`, for example `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 attacks/auto-S43742-tree-lists/check_tree_frame.py`.
- `check_tree_frame.py` (numpy, floating point): S45260 on random weighted laminar families, S45261 on random trees.
- `check_fourier.py` (exact): S45264, S45265, the identities of S45266 and S45267 on 494 random families of disjoint subcubes with $n\le8$ and on the Paley tiling.
- `check_hitting.py` (exact): the Paley tiling, and all zero sets on $n\le4$ bits with the least number of tiles.

## Not done

- HIT (extent) is open, in both directions. Open sub-questions: is the product fidelity at least a constant times $1/c$; is the number of disjoint dense subcubes needed to cover $Z$ polynomial in $c$.
- General vectors of a laminar span have no fidelity bound here (only the region states $v_Z$), and non-laminar families, characters that differ between words, and alphabets of three mutually unbiased rays are not treated. S45264 needs the projections to commute, which fails for those alphabets.
- The limit of the operator method in `README.md#07-few-multiplicities` is a heuristic, not a proof.
- Novelty not checked. S45260 is elementary and may be folklore. The Fourier support of an unambiguous DNF in the fixed sets of its terms is standard; I did not look for S45265 in the hitting-formula literature.

# 01-laminar-floor

## Gram floor of a laminar family (S45260)

### Statement

Let $X$ be a finite set with positive weights, $\mu$ the resulting measure, and $\mathcal F$ a finite family of distinct subsets of $X$ of positive measure that is *laminar*: any two members are disjoint or nested. For $D\in\mathcal F$ the *children* of $D$ are the maximal members of $\mathcal F$ properly contained in $D$, and $\mathrm{reg}(D)$ is $D$ minus the union of its children. Let $0<\theta\le1$ and suppose $\mu(\mathrm{reg}(D))\ge\theta\mu(D)$ for every $D\in\mathcal F$. Then the Gram matrix of the unit vectors $\mu(D)^{-1/2}1_D\in L^2(\mu)$, $D\in\mathcal F$, has least eigenvalue at least $\theta/(4-2\theta)$.

### Proof

**Structure.** For $x\in\bigcup\mathcal F$ the members that contain $x$ pairwise intersect, so they are pairwise nested and form a chain. Let $D(x)$ be the least of them.

*Claim 1: $x\in\mathrm{reg}(D)$ if and only if $D=D(x)$.* If $D=D(x)$ then no member properly inside $D$ contains $x$, so $x$ is in no child of $D$. Conversely let $x\in\mathrm{reg}(D)$ and suppose $D(x)\subsetneq D$. The members properly inside $D$ that contain $D(x)$ form a chain (they all contain $x$); its largest element $C$ is a maximal member properly inside $D$: a member $C'$ with $C\subsetneq C'\subsetneq D$ would contain $D(x)$ and contradict the choice of $C$. So $C$ is a child of $D$ containing $x$, a contradiction.

So the sets $\mathrm{reg}(D)$ are pairwise disjoint, and the members containing a point of $\mathrm{reg}(D)$ are exactly the members $C\supseteq D$.

*Claim 2.* The children of $D$ are pairwise disjoint (two distinct maximal members inside $D$ cannot be nested), and their union is $D\setminus\mathrm{reg}(D)$, of measure at most $(1-\theta)\mu(D)$.

*Parents.* The members properly containing $D$ form a chain (they contain $D\ne\emptyset$). If it is nonempty let $p(D)$ be its least element. Then $D$ is a child of $p(D)$, and $D$ is a child of no other member: a member $C\supsetneq D$ other than $p(D)$ contains $p(D)$ properly, so $D$ is not maximal inside $C$.

**Computation.** Let $a\in\mathbb C^{\mathcal F}$ and $g=\sum_Da_D\mu(D)^{-1/2}1_D$. Put
$$b_D=\sum_{C\in\mathcal F,\,C\supseteq D}a_C\,\mu(C)^{-1/2},$$
and $b_{p(D)}=0$ when $D$ has no parent. By Claim 1, $g=b_D$ on $\mathrm{reg}(D)$ and $g=0$ outside $\bigcup\mathcal F$, so
$$\|g\|^2=\sum_D\mu(\mathrm{reg}(D))\,|b_D|^2\ \ge\ \theta\sum_D\mu(D)|b_D|^2.$$
The members $C\supseteq D$ are $D$ and the members $C\supseteq p(D)$, so $a_D\mu(D)^{-1/2}=b_D-b_{p(D)}$ and
$$|a_D|^2=\mu(D)\,|b_D-b_{p(D)}|^2\le2\mu(D)|b_D|^2+2\mu(D)|b_{p(D)}|^2.$$
Summing over $D$ and grouping the second term by the parent $P=p(D)$, Claim 2 gives
$$\sum_D\mu(D)|b_{p(D)}|^2=\sum_P|b_P|^2\sum_{D\text{ child of }P}\mu(D)\le(1-\theta)\sum_P\mu(P)|b_P|^2.$$
Hence
$$\sum_D|a_D|^2\le(4-2\theta)\sum_D\mu(D)|b_D|^2\le\frac{4-2\theta}{\theta}\,\|g\|^2.$$
Since $\|g\|^2=a^*Ga$ for the Gram matrix $G$, this is $\lambda_{\min}(G)\ge\theta/(4-2\theta)$. $\square$

### Remarks

- The bound is a statement about the list itself, with no re-basing. It fails without the hypothesis on $\mathrm{reg}$: a set that is almost tiled by its children is almost a combination of them.
- Numerical check: `check_tree_frame.py`, function `check_laminar` (400 random weighted laminar families; the least ratio of $\lambda_{\min}$ to the bound is $1.36$).

# 02-tree-frames

## Tree families have linear frames (S45261)

### Setting

A *subcube* of $\mathbb F_2^n$ is $Q=\{y:y_j=a_j\text{ for }j\in R\}$; $R=R_Q$ is its fixed set and $|Q|=2^{n-|R|}$. For $c\in\mathbb Z_4^n$ let $\chi_c(y)=\prod_ji^{c_jy_j}$ and $\phi^c_Q=|Q|^{-1/2}1_Q\chi_c\in\mathbb C^{\mathbb F_2^n}=(\mathbb C^2)^{\otimes n}$. Up to a unimodular scalar, $\phi^c_Q$ is the product stabilizer state with letter $|a_j\rangle$ on the qubits $j\in R$ and letter $(|0\rangle+i^{c_j}|1\rangle)/\sqrt2$ on the others.

A *decision tree* on $n$ bits is a finite rooted tree in which every internal node $u$ carries a bit $j(u)$ that is not carried by any proper ancestor of $u$, and has exactly two children, labelled by the values $0,1$ of $y_{j(u)}$. A node $u$ defines the subcube $Q_u$ fixed by the labels on the path from the root to $u$. Distinct nodes have distinct subcubes; $Q_u\supseteq Q_{u'}$ if $u$ is an ancestor of $u'$, and $Q_u\cap Q_{u'}=\emptyset$ if neither is an ancestor of the other. A child of $u$ has a subcube of half the size of $Q_u$.

### Statement

Let $\mathcal T$ be a decision tree on $n$ bits, $c\in\mathbb Z_4^n$, $U$ a set of $k\ge1$ nodes, and $V=\mathrm{span}\{\phi^c_{Q_u}:u\in U\}$. There is a set $N$ of at most $4k-3$ nodes of $\mathcal T$ such that $V\subseteq\mathrm{span}\{\phi^c_{Q_d}:d\in N\}$ and the Gram matrix of $(\phi^c_{Q_d})_{d\in N}$ has least eigenvalue at least $\frac16$. Consequently $\xi(v)\le6(4k-3)\|v\|^2$ for every $v\in V$, and $\tau_{\rm stab}(V)\le6(4k-3)$, for every $n$. Here $\xi$ is the extent (notation of S2301) and $\tau_{\rm stab}$ is defined in S40887.

### Proof

Multiplication by $\chi_c$ is the diagonal Clifford unitary $\bigotimes_jS^{c_j}$: it preserves spans, Gram matrices, stabilizer states, $\xi$ and $\tau_{\rm stab}$. So it is enough to treat $c=0$; write $\phi_u=|Q_u|^{-1/2}1_{Q_u}$. "Below" means "descendant of", "strictly below" excludes equality.

**Step 1: closure.** Let $M=\{\mathrm{lca}(x,y):x,y\in U\}\supseteq U$. It is closed under lowest common ancestors: for $w=\mathrm{lca}(a,b)$ and $w'=\mathrm{lca}(a',b')$ with $a,b,a',b'\in U$, either one of $w,w'$ is an ancestor of the other and $\mathrm{lca}(w,w')$ is that one, or $w,w'$ lie below different children of $\mathrm{lca}(w,w')$ and then $\mathrm{lca}(w,w')=\mathrm{lca}(a,a')$. In particular $M$ has a unique highest node. For $x\in M$ let $p(x)$ be the nearest proper ancestor of $x$ in $M$, if any; the *$M$-children* of $z\in M$ are the $x$ with $p(x)=z$.

(a) Two $M$-children $x\ne x'$ of $z$ lie below different children of $z$ in $\mathcal T$. Otherwise $w=\mathrm{lca}(x,x')\in M$ is strictly below $z$; it is an ancestor of both, and it differs from at least one of them, say $x$; then $w$ is a proper ancestor of $x$ in $M$ nearer than $z$. So a node of $M$ has at most two $M$-children.

(b) Every $z\in M\setminus U$ has two $M$-children: $z=\mathrm{lca}(u,u')$ with $u,u'\in U$ below different children of $z$, and each of the two child subtrees contains a node of $M$ nearest to $z$.

(c) $|M|\le2k-1$. The number of pairs (node, $M$-child) is at most $|M|-1$, and by (b) at least $2|M\setminus U|\ge2(|M|-k)$.

**Step 2: the frame.** Let $M_2$ be the set of nodes of $M$ with two $M$-children. For $x\in M$ with a parent, let $\mathrm{top}(x)$ be the child of $p(x)$ in $\mathcal T$ on the path to $x$. If $\mathrm{top}(x)\in M$ then $\mathrm{top}(x)=x$, because $p(x)$ is the nearest proper ancestor of $x$ in $M$. Put
$$N=(M\setminus M_2)\ \cup\ \{\mathrm{top}(x):x\in M\text{ has a parent, and }\mathrm{top}(x)\notin M_2\}.$$
Then $|N|\le|M|+(|M|-1)\le4k-3$.

**Step 3: span.** We show $1_{Q_x}\in\mathrm{span}\{1_{Q_d}:d\in N\}$ for every $x\in M$, by induction on the number of nodes of $M$ strictly below $x$. If $x\notin M_2$ then $x\in N$. If $x\in M_2$ with $M$-children $x_1,x_2$, then by (a) $\mathrm{top}(x_1),\mathrm{top}(x_2)$ are the two children of $x$, so $1_{Q_x}=1_{Q_{\mathrm{top}(x_1)}}+1_{Q_{\mathrm{top}(x_2)}}$. Each $\mathrm{top}(x_i)$ is in $N$, or it is in $M_2$ and then equals $x_i$, which is covered by induction.

**Step 4: floor.** The subcubes $Q_d$, $d\in N$, are distinct and form a laminar family of subsets of $\mathbb F_2^n$ with the counting measure. We check the hypothesis of S45260 with $\theta=\frac12$: for each $d\in N$ the members of $N$ strictly below $d$ have subcubes inside one subcube of size at most $\frac12|Q_d|$, or there are none.

*Fact.* If $d'\in N$ is strictly below a node $e$ of $\mathcal T$ and $d'=\mathrm{top}(y)$ with $y\in M$, then $p(y)$ is below $e$ (it is the parent of $d'$ in $\mathcal T$).

*Case $d\notin M$.* Then $d=\mathrm{top}(x)\ne x$ for some $x\in M$. Any $y\in M$ below $d$ is below $x$: $\mathrm{lca}(x,y)\in M$ is below $d$, hence strictly below $p(x)$, and it is an ancestor of $x$ or equal to $x$; by the choice of $p(x)$ it equals $x$. Now let $d'\in N$ be strictly below $d$. If $d'\in M$, it is below $x$. Otherwise $d'=\mathrm{top}(y)$, and by the Fact $p(y)\in M$ is below $d$, hence below $x$, so $d'$ is strictly below $x$. In both cases $Q_{d'}\subseteq Q_x$, and $|Q_x|\le\frac12|Q_d|$ because $x$ is strictly below $d$.

*Case $d\in M\setminus M_2$.* Let $d'\in N$ be strictly below $d$. If $d'\in M$, it is below an $M$-child of $d$. If $d'=\mathrm{top}(y)\notin M$, then by the Fact $p(y)$ is below $d$: either $p(y)=d$, and $y$ is an $M$-child of $d$, or $p(y)$ is strictly below $d$ and lies below an $M$-child of $d$. So if $d$ has no $M$-child there is no such $d'$, and if $d$ has one $M$-child $y_0$ then every such $d'$ is below $\mathrm{top}(y_0)$, a child of $d$, whose subcube has size $\frac12|Q_d|$.

By S45260 the Gram matrix of $(\phi_d)_{d\in N}$ has least eigenvalue at least $\frac{1/2}{4-1}=\frac16$.

**Step 5: consequences.** The $\phi_d$, $d\in N$, are linearly independent stabilizer states and form a basis of $W=\mathrm{span}\{\phi_d\}\supseteq V$, so $\tau_{\rm stab}(V)\le|N|/\lambda_{\min}\le6(4k-3)$. For $v\in V$ write $v=\sum_{d\in N}a_d\phi_d$; then $\|a\|_2^2\le6\|v\|^2$ and $\xi(v)\le\|a\|_1^2\le|N|\,\|a\|_2^2\le6(4k-3)\|v\|^2$. $\square$

### Remarks

- The frame is in general not inside $V$, and $U$ itself can be exponentially ill conditioned: the list $e_j$ of S44580 is, after a Clifford on each qubit, a set of nodes of a caterpillar tree.
- Numerical check: `check_tree_frame.py`, function `check_trees` (400 random trees, $n\le9$, $k\le14$, random $c$): least frame eigenvalue $0.184$, $|N|/k\le2.34$, every $\phi_u$, $u\in U$, in the span of the frame.

# 03-laminar-hitting

## Laminar lists and zero sets of hitting families (S45262)

### Setting

Subcubes of $\mathbb F_2^n$ and the unit vectors $\phi_Q=|Q|^{-1/2}1_Q\in(\mathbb C^2)^{\otimes n}$ are as in `README.md#02-tree-frames` (with $c=0$): $\phi_Q$ is a product stabilizer state with letters $|0\rangle,|1\rangle,|{+}\rangle$. $\xi$ is the extent in the notation of S2301: $\xi(v)=\Lambda_S(v)^2$, where $\Lambda_S(v)$ is the least $\sum_i|c_i|$ over all ways to write $v=\sum_ic_i\sigma_i$ with stabilizer states $\sigma_i$. So $\Lambda_S=\sqrt\xi$ is a norm, and $\Lambda_S(\sigma)\le1$ for a stabilizer state $\sigma$.

A *hitting family* in a subcube $Q$ is a finite set of pairwise disjoint subcubes $Q_1,\dots,Q_c$ of $\mathbb F_2^n$ contained in $Q$ ($c=0$ is allowed). Its *zero set* is $Z=Q\setminus\bigcup_iQ_i$; when $Z\ne\emptyset$ put $v_Z=|Z|^{-1/2}1_Z$. (The complement of $Z$ in $Q$ is the set where an unambiguous DNF is true; $Z$ is the solution set of a hitting formula.)

For $c\ge0$ let $E(c)$ be the supremum of $\xi(v_Z)$ over all $n\ge0$, all subcubes $Q$ of $\mathbb F_2^n$ and all hitting families in $Q$ of at most $c$ subcubes with $Z\ne\emptyset$. For $k\ge1$ let $S_{\rm lam}(k)$ be the supremum of $\xi(v)/\|v\|^2$ over all $n\ge0$, all laminar families $\mathcal F$ of at most $k$ subcubes of $\mathbb F_2^n$, and all nonzero $v\in\mathrm{span}\{1_D:D\in\mathcal F\}$. Both are finite by S2301 (2) and nondecreasing.

### Statement

For all $c\ge0$ and $k\ge1$,
$$E(c)\le S_{\rm lam}(c+1),\qquad S_{\rm lam}(k)\le k\,\max_{0\le c\le k-1}E(c).$$
In particular $E$ is bounded by a polynomial if and only if $S_{\rm lam}$ is.

### Proof

**First inequality.** Let $Q_1,\dots,Q_{c'}$, $c'\le c$, be a hitting family in $Q$ with $Z\ne\emptyset$. Then $Q_i\ne Q$ for all $i$, the family $\{Q,Q_1,\dots,Q_{c'}\}$ is a laminar family of $c'+1\le c+1$ distinct subcubes, and $1_Z=1_Q-\sum_i1_{Q_i}$ is in its span. So $\xi(v_Z)\le S_{\rm lam}(c+1)$.

**Second inequality.** Let $\mathcal F$ be a laminar family of at most $k$ subcubes and $v=\sum_{D\in\mathcal F}a_D1_D\ne0$. With children and $\mathrm{reg}(D)$ as in `README.md#01-laminar-floor` (Claim 1 there, and the disjointness of children in Claim 2, use only laminarity), the sets $\mathrm{reg}(D)$ are pairwise disjoint, $v$ vanishes outside their union, and $v$ is constant on each of them, equal to $b_D=\sum_{C\supseteq D}a_C$. So
$$v=\sum_{D:\ \mathrm{reg}(D)\ne\emptyset}b_D\,|\mathrm{reg}(D)|^{1/2}\,v_{\mathrm{reg}(D)},\qquad\|v\|^2=\sum_D|b_D|^2\,|\mathrm{reg}(D)|.$$
The children of $D$ are pairwise disjoint subcubes inside the subcube $D$, so they form a hitting family in $D$ with zero set $\mathrm{reg}(D)$. Their number $c_D$ is at most $k-1$, because $D$ is not its own child. Hence $\Lambda_S(v_{\mathrm{reg}(D)})\le E(c_D)^{1/2}\le m^{1/2}$ with $m=\max_{0\le c\le k-1}E(c)$. By the triangle inequality and Cauchy-Schwarz over the at most $k$ nonempty regions,
$$\Lambda_S(v)\le\sum_D|b_D|\,|\mathrm{reg}(D)|^{1/2}\,m^{1/2}\le(k\,m)^{1/2}\,\|v\|.\qquad\square$$

### Remarks

- With a character $\chi_c$ common to all words the statement is unchanged, because multiplication by $\chi_c$ is a diagonal Clifford unitary and preserves $\xi$.
- The statement does not cover families of subcubes that are not laminar: $k$ arbitrary subcubes cut $\mathbb F_2^n$ into up to $2^k$ cells.
- Known values and bounds: $E(0)=1$; for one family, $\xi(v_Z)\le(1+\sqrt c)^2|Q|/|Z|$ from $1_Z=1_Q-\sum1_{Q_i}$ (a bound on that $v_Z$, not on the supremum); $E(c)\le2^{O(\log^2c)}$ from S44100 applied to the $c+1$ product states.
- Finiteness for $n=0$, where S2301 (2) is not stated: the only vectors are multiples of one stabilizer state, and $\xi/\|v\|^2=1$.

# 04-frame-inequality

## Frame inequality for junta projections (S45264)

### Setting

Functions on $\mathbb F_2^n$ are vectors of $\mathbb C^{\mathbb F_2^n}=(\mathbb C^2)^{\otimes n}$ with $\langle f,g\rangle=\sum_y\overline{f(y)}g(y)$. For $R\subseteq[n]$ let $J_R$ be the space of functions that depend only on the coordinates in $R$, and $P_R$ the orthogonal projection onto $J_R$. Explicitly
$$(P_Rg)(y)=2^{-(n-|R|)}\sum_{y':\,y'_R=y_R}g(y').$$
In qubit terms $P_R$ is the identity on the qubits of $R$ tensored with $|{+}\rangle\langle{+}|$ on the others. The indicator of a subcube with fixed set $R$ lies in $J_R$.

### Statement

Let $R_1,\dots,R_k\subseteq[n]$, $k\ge1$, and $v\in J_{R_1}+\dots+J_{R_k}$. Then
$$\sum_{i=1}^k\|P_{R_i}v\|^2\ \ge\ \|v\|^2.$$
More precisely, with the Walsh functions $w_S(y)=(-1)^{\sum_{j\in S}y_j}$, coefficients $\hat v(S)=2^{-n}\langle w_S,v\rangle$ and $m(S)=\#\{i:S\subseteq R_i\}$: $\hat v(S)=0$ unless $m(S)\ge1$, and $\sum_i\|P_{R_i}v\|^2=2^n\sum_S m(S)\,|\hat v(S)|^2$.

### Proof

The $w_S$, $S\subseteq[n]$, are an orthogonal basis with $\|w_S\|^2=2^n$, so $v=\sum_S\hat v(S)w_S$ and $\|v\|^2=2^n\sum_S|\hat v(S)|^2$.

If $S\subseteq R$ then $w_S\in J_R$, so $P_Rw_S=w_S$. If $S\not\subseteq R$, pick $j\in S\setminus R$; the sum defining $P_Rw_S$ pairs $y'$ with $y'\oplus e_j$, on which $w_S$ takes opposite values, so $P_Rw_S=0$. Hence the averaging operator $P_R$ is diagonal in the orthogonal Walsh basis with $P_Rw_S=1[S\subseteq R]\,w_S$, so it is an orthogonal projection, and its range is $J_R$ by the next sentence. Also $J_R=\mathrm{span}\{w_S:S\subseteq R\}$ (the $2^{|R|}$ functions $w_S$, $S\subseteq R$, are independent elements of $J_R$, whose dimension is $2^{|R|}$).

So $J_{R_1}+\dots+J_{R_k}=\mathrm{span}\{w_S:m(S)\ge1\}$, which gives $\hat v(S)=0$ when $m(S)=0$. Then
$$\sum_i\|P_{R_i}v\|^2=\sum_i2^n\sum_{S\subseteq R_i}|\hat v(S)|^2=2^n\sum_Sm(S)|\hat v(S)|^2\ \ge\ 2^n\sum_S|\hat v(S)|^2=\|v\|^2.\qquad\square$$

### Remarks

- For a subcube list: if $v$ is in the span of the indicators of subcubes with fixed sets $R_1,\dots,R_k$, the union over $i$ of the orthonormal bases $\{\phi_A:A\text{ a subcube with fixed set }R_i\}$ of $J_{R_i}$ has lower frame bound $1$ on $v$: $\sum_i\sum_A|\langle\phi_A,v\rangle|^2\ge\|v\|^2$.
- The proof needs the $P_{R_i}$ to commute. For the alphabet $|0\rangle,|1\rangle,(|0\rangle+i^{c_j}|1\rangle)/\sqrt2$ conjugate by the diagonal Clifford $\chi_c$. It does not extend to alphabets with two non-orthogonal free letters on one qubit.
- Numerical check: `check_fourier.py` (the assertion "frame inequality" in `check_family`), exact integers, 494 random families of disjoint subcubes and one explicit family.

# 05-product-fidelity

## Zero sets of hitting families have polynomial product fidelity (S45265)

### Setting

Subcubes, fixed sets $R_Q$ and $\phi_Q=|Q|^{-1/2}1_Q$ as in `README.md#02-tree-frames`; $J_R$, $P_R$ as in `README.md#04-frame-inequality`. For a nonempty $Z\subseteq\mathbb F_2^n$, $v_Z=|Z|^{-1/2}1_Z$, and for a subcube $A$
$$|\langle\phi_A,v_Z\rangle|^2=\frac{|Z\cap A|^2}{|A|\,|Z|}.$$
$\phi_A$ is a product stabilizer state, so this number is a lower bound for the stabilizer fidelity $F(v_Z)$ of S0040.

### Statement

Let $c\ge1$, let $T_1,\dots,T_c$ be pairwise disjoint subcubes of $\mathbb F_2^n$ with fixed sets $R_1,\dots,R_c$, and suppose $Z=\mathbb F_2^n\setminus\bigcup_iT_i$ is nonempty.

1. Let $\delta_i$ be the largest value of $|Z\cap A|/|A|$ over the subcubes $A$ with fixed set $R_i$. Then $\sum_{i=1}^c\delta_i\ge1$.
2. There is a subcube $A$, equal to $\mathbb F_2^n$ or with fixed set $R_i$ for some $i$, such that
$$|A|>\frac{|Z|}{4c^2}\qquad\text{and}\qquad|Z\cap A|\ge\frac{|A|}{4c}.$$
Consequently $|\langle\phi_A,v_Z\rangle|^2>\dfrac1{64c^4}$, and $F(v_Z)>\dfrac1{64c^4}$.

### Proof

**A formula.** For $R\subseteq[n]$ the $2^{|R|}$ subcubes $A$ with fixed set $R$ partition $\mathbb F_2^n$, each has size $a_R=2^{n-|R|}$, and the $\phi_A$ are an orthonormal basis of $J_R$. For a real function $f$,
$$\|P_Rf\|^2=\sum_A|\langle\phi_A,f\rangle|^2=\frac1{a_R}\sum_A\Big(\sum_{y\in A}f(y)\Big)^2.\tag{$*$}$$

**Part 1.** $1_Z=1-\sum_i1_{T_i}$ with $1_{T_i}\in J_{R_i}$ and $1\in J_\emptyset\subseteq J_{R_1}$, so $1_Z\in\sum_iJ_{R_i}$. By S45264, $\sum_i\|P_{R_i}1_Z\|^2\ge|Z|$. Fix $i$ and let $N_A=|Z\cap A|$ over the subcubes $A$ with fixed set $R_i$. By $(*)$,
$$\|P_{R_i}1_Z\|^2=\frac1{a_{R_i}}\sum_AN_A^2\le\frac{\max_AN_A}{a_{R_i}}\sum_AN_A=\delta_i\,|Z|.$$
So $|Z|\sum_i\delta_i\ge|Z|$.

**Part 2.** Call $T_i$ *large* if $|T_i|>|Z|/(4c^2)$ and *small* otherwise. Let $W$ be the union of the small tiles, so $|W|\le c\cdot|Z|/(4c^2)=|Z|/(4c)$, and let $Z'=Z\cup W$, a disjoint union.

*No large tile.* Then $Z'=\mathbb F_2^n$, so $2^n\le|Z|(1+\frac1{4c})$. Take $A=\mathbb F_2^n$: $|A|\ge|Z|>|Z|/(4c^2)$ and $|Z\cap A|=|Z|\ge\frac45|A|\ge|A|/(4c)$.

*Some large tile.* $Z'$ is the complement of the union of the large tiles, so as in Part 1, $1_{Z'}\in\sum_{i\text{ large}}J_{R_i}$ and S45264, applied to the $c'\le c$ large tiles, gives a large $i$ with $\|P_{R_i}1_{Z'}\|^2\ge|Z'|/c'$, hence
$$\|P_{R_i}1_{Z'}\|^2\ge\frac{|Z'|}{c}\ge\frac{|Z|}c.$$
Write $a=a_{R_i}=|T_i|$, and for the subcubes $A$ with fixed set $R_i$ let $N_A=|Z\cap A|$, $M_A=|W\cap A|$. By $(*)$, $\sum_A(N_A+M_A)^2\ge a|Z|/c$. Since $M_A\le a$ and $\sum_AM_A=|W|$,
$$\sum_AM_A^2\le a\,|W|\le\frac{a|Z|}{4c}.$$
By the triangle inequality in $\ell_2$,
$$\Big(\sum_AN_A^2\Big)^{1/2}\ge\Big(\frac{a|Z|}c\Big)^{1/2}-\Big(\frac{a|Z|}{4c}\Big)^{1/2}=\frac12\Big(\frac{a|Z|}c\Big)^{1/2},$$
so $\sum_AN_A^2\ge a|Z|/(4c)$. As $\sum_AN_A=|Z|$, some $A$ has $N_A\ge a/(4c)$. This $A$ has fixed set $R_i$, $|A|=a>|Z|/(4c^2)$ and $|Z\cap A|\ge|A|/(4c)$.

*Consequence.* In both cases
$$\frac{|Z\cap A|^2}{|A||Z|}\ge\frac{|A|}{16c^2|Z|}>\frac1{64c^4}.\qquad\square$$

### Remarks

- The statement passes to subcubes: if the $T_i$ are pairwise disjoint subcubes of a subcube $Q$ and $Z=Q\setminus\bigcup T_i$, identify $Q$ with $\mathbb F_2^{n-|R_Q|}$; the subcube $A$ found is then a subcube of $Q$. It also passes to restrictions: for a subcube $B$ with $Z\cap B\ne\emptyset$, $Z\cap B$ is the zero set of the at most $c$ nonempty $T_i\cap B$ in $B$ (if no tile meets $B$ then $Z\cap B=B$ and $A=B$ works).
- Disjointness is used through $1_Z\in\mathrm{span}\{1,1_{T_i}\}$ and through $1_W\ge0$, $|W|\le\sum_{\rm small}|T_i|$. Positivity of $1_Z$ is used in the step $\sum N_A^2\le\max N_A\cdot\sum N_A$.
- Numerical check: `check_fourier.py` (assertions "density lemma" and "Theorem D" in `check_family`), exact arithmetic. The least value of $c\cdot\max_A|\langle\phi_A,v_Z\rangle|^2$ over the 494 random families is $0.75$. `check_hitting.py`: over all zero sets on $n\le4$ bits with $c$ the least number of tiles, $\max_A|\langle\phi_A,v_Z\rangle|^2\ge\frac3{4c}$.

# 06-lattice-criterion

## Junta projections of nonnegative vectors, and the intersection-lattice bound (S45266)

### Setting

Subcubes and $\phi_Q$ as in `README.md#02-tree-frames`; $J_R$, $P_R$, $w_S$ as in `README.md#04-frame-inequality`; $\Lambda_S=\sqrt\xi$ is the norm of `README.md#03-laminar-hitting` (notation of S2301). For nonempty $Z\subseteq\mathbb F_2^n$, $v_Z=|Z|^{-1/2}1_Z$.

### Statement

1. (Positivity.) Let $g:\mathbb F_2^n\to[0,\infty)$ and $R\subseteq[n]$. Then $P_Rg\ge0$, $\|P_Rg\|_1=\|g\|_1$ and $\Lambda_S(P_Rg)\le\|g\|_1\,2^{-(n-|R|)/2}$.
2. (Lattice bound.) Let $c\ge1$, $T_1,\dots,T_c$ pairwise disjoint subcubes of $\mathbb F_2^n$ with fixed sets $R_1,\dots,R_c$ and nonempty zero set $Z=\mathbb F_2^n\setminus\bigcup_iT_i$. Let $\mathcal L$ be the set of all intersections $\bigcap_{i\in I}R_i$, $\emptyset\ne I\subseteq[c]$. There is a unique $\mu:\mathcal L\to\mathbb Z$ with $\sum_{R\in\mathcal L,\,R\supseteq L}\mu_R=1$ for every $L\in\mathcal L$, and
$$1_Z=\sum_{R\in\mathcal L}\mu_R\,P_R1_Z,\qquad\Lambda_S(v_Z)\le\sum_{R\in\mathcal L}|\mu_R|\,\big(|Z|\,2^{|R|-n}\big)^{1/2}.$$
3. (Small tiles.) In the situation of 2, let $Z'\supseteq Z$ be the zero set of the family of those $T_i$ with $|T_i|>|Z|/c^2$. Then $|Z'|\le(1+\frac1c)|Z|$ and $\Lambda_S(1_Z)\le\Lambda_S(1_{Z'})+|Z|^{1/2}$.

### Proof

**1.** $P_Rg$ is an average of values of $g$, so it is nonnegative, and $\sum_y(P_Rg)(y)=\sum_yg(y)$. The subcubes $A$ with fixed set $R$ partition $\mathbb F_2^n$, have size $a=2^{n-|R|}$, and
$$P_Rg=\sum_A\frac{\langle1_A,g\rangle}{a}\,1_A=\sum_A\frac{\langle1_A,g\rangle}{a^{1/2}}\,\phi_A.$$
The $\phi_A$ are stabilizer states and the coefficients are nonnegative with sum $\|g\|_1a^{-1/2}$, so $\Lambda_S(P_Rg)\le\|g\|_1a^{-1/2}$.

**2.** *The function $\mu$.* Order $\mathcal L$ by non-increasing size. The equation for $L$ reads $\mu_L=1-\sum_{R\in\mathcal L,\,R\supsetneq L}\mu_R$ and determines $\mu_L$ from sets of larger size. So $\mu$ exists, is unique and is integer valued.

*The identity.* By `README.md#04-frame-inequality`, $P_Rw_S=1[S\subseteq R]w_S$, and since $1_Z=1-\sum_i1_{T_i}\in\sum_iJ_{R_i}$, the Walsh coefficient $\hat1_Z(S)$ vanishes unless $S\subseteq R_i$ for some $i$. Fix such an $S$ and let $\mathrm{cl}(S)=\bigcap\{R_i:R_i\supseteq S\}\in\mathcal L$. For $R=\bigcap_{i\in I}R_i\in\mathcal L$: if $R\supseteq S$ then every $R_i$, $i\in I$, contains $S$, so $R\supseteq\mathrm{cl}(S)$; conversely $R\supseteq\mathrm{cl}(S)\supseteq S$. Therefore
$$\sum_{R\in\mathcal L}\mu_R\,1[S\subseteq R]=\sum_{R\in\mathcal L,\,R\supseteq\mathrm{cl}(S)}\mu_R=1.$$
So $\sum_R\mu_RP_R$ multiplies every Walsh component of $1_Z$ by $1$, which is the identity.

*The bound.* By 1 with $g=1_Z$, $\Lambda_S(P_R1_Z)\le|Z|\,2^{-(n-|R|)/2}$. The triangle inequality for $\Lambda_S$ and division by $|Z|^{1/2}$ give the bound.

**3.** The removed tiles $T_i$ ($|T_i|\le|Z|/c^2$) are disjoint from $Z$ and from each other, and $Z'$ is the disjoint union of $Z$ and the removed tiles. There are at most $c$ of them, so $|Z'|-|Z|\le|Z|/c$. Also $1_Z=1_{Z'}-\sum_{\rm removed}1_{T_i}$ and $\Lambda_S(1_{T_i})\le|T_i|^{1/2}\le|Z|^{1/2}/c$, so $\Lambda_S(1_Z)\le\Lambda_S(1_{Z'})+c\cdot|Z|^{1/2}/c$. $\square$

### Remarks

- In 2 a set $R$ with $2^{|R|}$ much smaller than $2^n/|Z|$ contributes almost nothing; after 3, with 2 applied to the kept family and its zero set $Z'$ (if no tile is kept, $Z'=\mathbb F_2^n$ and $1_{Z'}$ is a multiple of one stabilizer state), every $R\in\mathcal L$ has $2^{|R|}<c^2\,2^n/|Z|$. So the bound is polynomial in $c$ when $|\mathcal L|$ and $\max|\mu_R|$ are.
- Example: if the $R_i$ form a chain under inclusion then $\mathcal L=\{R_i\}$, $\mu$ is $1$ at the largest set and $0$ elsewhere, and 2 is the expansion of $1_Z$ in subcubes fixing the largest $R_i$.
- Numerical check: `check_fourier.py` verifies the identity of 2 pointwise in exact arithmetic on 150 random families and one explicit family (assertion "Moebius identity").

# 07-few-multiplicities

## Hitting families with few multiplicities have polynomial extent (S45267)

### Setting

As in `README.md#06-lattice-criterion`: subcubes, $J_R$, $P_R$, $w_S$, $\Lambda_S=\sqrt\xi$, $v_Z=|Z|^{-1/2}1_Z$.

### Statement

Let $c\ge1$, $T_1,\dots,T_c$ pairwise disjoint subcubes of $\mathbb F_2^n$ with fixed sets $R_i$ and nonempty zero set $Z=\mathbb F_2^n\setminus\bigcup_iT_i$. Let $I=\{i:|T_i|>|Z|/c^2\}$, and for $S\subseteq[n]$ let $m(S)=\#\{i\in I:S\subseteq R_i\}$. Let $s$ be the number of distinct positive values taken by $m$ ($s=0$ if $I=\emptyset$). Then
$$\xi(v_Z)\le4\,(1+c)^{2s+2}.$$

### Proof

Let $Z'\supseteq Z$ be the zero set of the family $(T_i)_{i\in I}$. By S45266 (3), $|Z'|\le(1+\frac1c)|Z|$ and $\Lambda_S(1_Z)\le\Lambda_S(1_{Z'})+|Z|^{1/2}$.

*Case $I=\emptyset$.* Then $Z'=\mathbb F_2^n$, $1_{Z'}=2^{n/2}\phi_{\mathbb F_2^n}$ and $\Lambda_S(1_{Z'})\le|Z'|^{1/2}\le\sqrt2\,|Z|^{1/2}$. So $\Lambda_S(v_Z)\le1+\sqrt2\le2(1+c)$.

*Case $I\ne\emptyset$.* Let $c'=|I|\le c$ and $K=\frac1{c'}\sum_{i\in I}P_{R_i}$.

Note $s\ge1$ here, since $m(\emptyset)=c'\ge1$; so $s=0$ exactly when $I=\emptyset$.

(i) For $g\ge0$, $g\ne0$: $Kg\ge0$, $\|Kg\|_1=\|g\|_1$, and by S45266 (1) and the triangle inequality
$$\Lambda_S(Kg)\le\frac1{c'}\sum_{i\in I}\|g\|_1\,|T_i|^{-1/2}<\|g\|_1\,\frac{c}{|Z|^{1/2}},$$
because $2^{n-|R_i|}=|T_i|>|Z|/c^2$ for $i\in I$. By induction, for every $d\ge1$, $K^d1_{Z'}=K(K^{d-1}1_{Z'})$ with $K^{d-1}1_{Z'}\ge0$ of $\ell_1$ norm $|Z'|$, so
$$\Lambda_S(K^d1_{Z'})<|Z'|\,\frac{c}{|Z|^{1/2}}\le(c+1)\,|Z|^{1/2}.$$

(ii) $Kw_S=\frac{m(S)}{c'}w_S$ by `README.md#04-frame-inequality`. As $1_{Z'}=1-\sum_{i\in I}1_{T_i}\in\sum_{i\in I}J_{R_i}$, its Walsh coefficients vanish unless $m(S)\ge1$. Let $m_1,\dots,m_s$ be the distinct positive values of $m$, $\lambda_j=m_j/c'\in[\frac1{c'},1]$, and
$$q(t)=1-\prod_{j=1}^s\Big(1-\frac t{\lambda_j}\Big)=\sum_{d=1}^sq_dt^d.$$
Then $q(\lambda_j)=1$ for all $j$, so $q(K)$ multiplies every Walsh component of $1_{Z'}$ by $1$: $q(K)1_{Z'}=1_{Z'}$. The polynomial $q$ has no constant term, and the sum of the absolute values of its coefficients is $\prod_j(1+\frac1{\lambda_j})-1\le(1+c)^s-1$ (expand the product; $1/\lambda_j\le c'\le c$).

(iii) By (i), (ii) and the triangle inequality,
$$\Lambda_S(1_{Z'})\le\sum_{d=1}^s|q_d|\,\Lambda_S(K^d1_{Z'})\le\big((1+c)^s-1\big)(c+1)\,|Z|^{1/2}.$$
Hence $\Lambda_S(v_Z)\le1+(c+1)\big((1+c)^s-1\big)\le(1+c)^{s+1}$.

In both cases $\Lambda_S(v_Z)\le2(1+c)^{s+1}$, and $\xi=\Lambda_S^2$. $\square$

### Remarks

- $s\le c$ always, so this is useful only when the fixed sets are arranged regularly. For the tree families of `README.md#02-tree-frames` the number $s$ can be of order $c$, and that file gives a better bound.
- A limit of the method (heuristic, not proved here): for general $s$ one would use a polynomial $q$ with $q(0)=0$ and $q\approx1$ on $[\frac1c,1]$ with small coefficient sum $B$. Since $|q|\le B$ on the unit disc, the two-constants theorem with the harmonic measure of the slit $[\frac1c,1]$ suggests $\log B\gtrsim\sqrt c$.
- Numerical check: `check_fourier.py`, function `check_calculus`, verifies $\prod_j(1-K/\lambda_j)1_Z=0$ in exact arithmetic (with $I$ all tiles) on families with up to 16 distinct multiplicities.
