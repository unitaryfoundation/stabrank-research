# 04 — upper bounds on $\xi_{\rm sub}(Z)$ for zero sets of hitting families

Agent 04, run 85, 2026-12-04. Claim [[S45263]]. No ledger edits; no ids used.

## 0. Setting and notation

A *node* is a triple $(B,\mathcal F,Z)$: $B$ a subcube of $\mathbb F_2^n$ (the ambient cube), $\mathcal F$ a family of $c=|\mathcal F|$ pairwise disjoint subcubes of $B$ (tiles), and $Z=B\setminus\bigcup\mathcal F\ne\emptyset$. Subcubes of $B$ are subcubes of $\mathbb F_2^n$, so $\Lambda_{\rm sub}(1_Z)$ and $\xi_{\rm sub}(Z)=\Lambda_{\rm sub}(1_Z)^2/|Z|$ do not depend on whether we view $Z$ inside $B$ or inside $\mathbb F_2^n$. Density $\mu=|Z|/|B|$, $L=\log_2(1/\mu)$.

**Gluing inequality (used throughout, proved).** If $Z=Z_1\sqcup Z_2$ then
$$\Lambda_{\rm sub}(1_Z)\le\sqrt{\xi_1|Z_1|}+\sqrt{\xi_2|Z_2|}\le\sqrt{(\xi_1+\xi_2)(|Z_1|+|Z_2|)},$$
so $\xi_{\rm sub}(Z)\le\xi_{\rm sub}(Z_1)+\xi_{\rm sub}(Z_2)$ (Cauchy–Schwarz), with the convention that an empty part contributes $0$.

**Fact 0.1 (one tile, proved).** If $c=1$ with tile of codimension $w\ge1$ in $B$, then $\xi_{\rm sub}(Z)\le(1+2^{-w/2})^2/(1-2^{-w})\le(1+2^{-1/2})^2\cdot2<6$, from $1_Z=1_B-1_T$.

## 1. Ideas tried (one line each; details in later sections)

1. Compatible-subcube splits (a module decomposition of the family): proved subadditive, exact count of tiles. Section 2. **Proved, partial.**
2. Freeing a coordinate with signs, $1_Z=\mathbf 1_j\otimes1_{Z_b}+e_{1-b}\otimes(1_{Z_{1-b}}-1_{Z_b})$: identity proved, recursion does not close. Section 3.
3. Density reformulations: $\mu\ge2^{-\deg 1_Z}$; any bound polynomial in $c$ and $\log(1/\mu)$ is already HIT. Section 4.
4. Unsigned partitions and decision trees: reformulated as a depth moment; heuristic quasi-polynomial barrier from query-complexity separations. Section 5.
5. LP dual: no new certificate found; what a dual must use. Section 6.

## 2. Compatible splits and the reduction to prime families (proved)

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

## 3. Freeing a coordinate with signs (identity proved; recursion fails)

Fix a coordinate $j$, write $y=(y_j,x)$, $\pi$ for deleting $y_j$, and $Z_b=\{x:(b,x)\in Z\}$. Let $\mathcal F_b$ be the tiles fixing $y_j=b$ ($f_b$ of them) and $\mathcal U$ the tiles not fixing $j$.

**Lemma 3.1 (proved).** For $b\in\{0,1\}$,
$$1_Z=\mathbf 1\otimes1_{Z_b}+e_{1-b}\otimes\Big(\sum_{T\in\mathcal F_b}1_{W_T}-\sum_{T\in\mathcal F_{1-b}}1_{W_T}\Big),\qquad W_T=\pi T\setminus\bigcup_{T'\in\mathcal F_{\bar t}}\pi T',$$
where $\bar t$ is the side opposite to $T$. Here $\mathbb F_2\times Z_b$ is the zero set of the $c-f_{1-b}$ tiles $\mathbb F_2\times\pi T$ ($T\in\mathcal U\cup\mathcal F_b$), and each $W_T$ is the zero set, inside the cube $\pi T$, of at most $f_{\bar t}$ disjoint subcubes $\pi T\cap\pi T'$.
*Proof.* $1_{Z_{1-b}}-1_{Z_b}=1_{Z_{1-b}\setminus Z_b}-1_{Z_b\setminus Z_{1-b}}$. A point of $Z_{1-b}\setminus Z_b$ lies in some $\pi T$ with $T\in\mathcal F_b$, and the $\pi T$, $T\in\mathcal F_b$, are pairwise disjoint (two tiles fixing $y_j=b$ conflict elsewhere). For $U\in\mathcal U$ and $T\in\mathcal F_b$, $U\cap T=\emptyset$ with $U$ free at $j$ forces a conflict off $j$, so $\pi U\cap\pi T=\emptyset$. Hence $\pi T\cap Z_{1-b}=W_T$. Same for the other side. $\square$

So $\Lambda_{\rm sub}(1_Z)\le\Lambda_{\rm sub}(1_{\mathbb F_2\times Z_b})+\sum_{T\in\mathcal F_0\cup\mathcal F_1}\Lambda_{\rm sub}(1_{W_T})$, and choosing $b$ with $|Z_b|\le|Z_{1-b}|$ gives $|\mathbb F_2\times Z_b|\le|Z|$: the $f_{1-b}$ tiles are removed **without** the volume growth of peeling, at the price of up to $f_0+f_1$ defect pieces of total size $|Z_0\triangle Z_1|$, each with at most $\max(f_0,f_1)$ tiles. Peeling one tile ($f_0+f_1=1$) and the one-sided split ($f_{1-b}=0$) are the two extreme cases.

**Why it does not close (the obstruction is exact; that it is unavoidable is heuristic).** With $\Lambda\le\sqrt{K(\cdot)\,|\cdot|}$ inductively and $\delta=|Z_0\triangle Z_1|/|Z|$, Cauchy–Schwarz over the defect pieces and then over the two groups needs
$$\sqrt{K(c-f_{1-b})}+\sqrt{(f_0+f_1)\,K(\max(f_0,f_1))\,\delta}\le\sqrt{K(c)}.$$
This holds with $K$ polynomial when the halves nearly agree ($\delta\le c^{-C'}$ with $f_{1-b}\ge1$) or when $f_0+f_1=O(1)$ and $f_{1-b}\ge1$ with $\delta$ small. It fails for every polynomial $K$ at a coordinate with $f_0\approx f_1\approx c/\log c$ and $\delta=\Theta(1)$: the defect term is about $(c/\log c)^{(C+1)/2}\gg c^{C/2}$. The loss is the count $f_0+f_1$ of defect pieces, each carrying about $f$ tiles; their union $Z_{1-b}\setminus Z_b$ is not a hitting zero set in a subcube, so it cannot be treated as one piece. The defect pieces have tiles $\pi T\cap\pi T'$ given by the bipartite overlap pattern between $\pi\mathcal F_0$ and $\pi\mathcal F_1$, which is generally prime, so Section 2 does not shrink them either. I found no rule for choosing $j$ that is provably good in every prime family.

## 4. Density parameters are not an escape route (proved)

**Lemma 4.1.** $\mu\ge2^{-d}$ where $d=\deg 1_Z\le w_{\max}=\max_i|R_i|$; hence $\xi_{\rm sub}(Z)\le(1+\sqrt c)^22^{w_{\max}}$.
*Proof.* $1_Z=1-\sum_i1_{T_i}$ and $1_{T_i}=\prod_{j\in R_i}[y_j=a_j]$ has degree $|R_i|$. A nonzero multilinear $p$ of degree $\le d$ on $\{0,1\}^n$ has at least $2^{n-d}$ nonzeros: write $p=p_0(x')+y_nq(x')$ with $\deg q\le d-1$; if $p_0$ and $p_0+q$ are both nonzero use induction on each half ($2\cdot2^{n-1-d}$); if one of them vanishes, the other equals $\pm q\ne0$ of degree $\le d-1$, nonzero on $\ge2^{(n-1)-(d-1)}$ points. $\square$

**Proposition 4.2.** Each of the following is equivalent to HIT (polynomial $\xi_{\rm sub}$, up to changing $A,C$): (a) $\xi_{\rm sub}\le A(c\log_2(2/\mu))^C$; (b) $\xi_{\rm sub}\le A(c\,w_{\max})^C$.
*Proof.* (a): $\log_2(1/\mu)\le c$ by README Fact 1.1. (b): peel the set $\mathcal S$ of tiles with $|T|\le|Z|/c^2$: with $Z'=Z\sqcup\bigsqcup_{\mathcal S}T$, $|Z'|\le(1+1/c)|Z|$ and $1_Z=1_{Z'}-\sum_{\mathcal S}1_T$, so $\xi_{\rm sub}(Z)\le(\sqrt{(1+1/c)\,\xi_{\rm sub}(Z')}+1)^2$. Every tile of $Z'$ has $|T|>|Z|/c^2\ge|Z'|/(2c^2)$, so its codimension is $<\log_2(1/\mu')+1+2\log_2c\le c+1+2\log_2c$. Apply (b) to $Z'$. $\square$
So a "partial" bound polynomial in $c$ and $\log(1/\mu)$, or in $c$ and the largest codimension, is not weaker than HIT; it must not be advertised as a partial result.

## 4. Density remarks

## 5. Partitions, decision trees, and a heuristic barrier

**Identity 5.1 (proved).** For a partition $\mathcal P$ of $Z$ into subcubes, with $P(z)$ the piece containing $z$ and $d(z)$ its codimension in $B$,
$$\frac{(\sum_{P\in\mathcal P}\sqrt{|P|})^2}{|Z|}=\Big(\mathbb E_{z\in Z}\,2^{(d(z)-L)/2}\Big)^2,\qquad L=\log_2(1/\mu).$$
(Write $\sqrt{|P|}=\sum_{z\in P}|P|^{-1/2}$ and use $|Z|/|P(z)|=2^{d(z)-L}$.) Let $D(z)$ be the least codimension of a subcube $C$ with $z\in C\subseteq Z$ (README Fact 1.1: $D(z)\le c$). Then every **unsigned** partition costs at least $\big(\mathbb E_{z\in Z}2^{(D(z)-L)/2}\big)^2$. So every method that only produces partitions of $Z$ (decision trees, greedy covering by the dense subcubes of [[S45265]], single-coordinate splits without signs, and the M2 moves of Section 2 if the leaves are partitioned) is capped by the typical certificate gap $D(z)-L$.

**Heuristic barrier (not proved).** If some hitting family with $c$ tiles has $D(z)\ge L+2\Delta$ for at least half of $z\in Z$, every unsigned partition costs at least $2^{2\Delta}/4$. Query complexity has quasi-polynomial separations of exactly this flavour. To my recollection (to be checked before any citation): Göös–Pitassi–Watson (FOCS 2015) and Ambainis–Kokainis–Kothari (CCC 2016) separate decision-tree depth from $\log$ of the subcube partition number by a power $\approx2$, and Balodis–Ben-David–Göös–Jain–Kothari (FOCS 2021, "Unambiguous DNFs and Alon–Saks–Seymour") give an unambiguous $k$-DNF whose complement needs certificates of size $\tilde\Omega(k^2)$. In our language the second says: a hitting family whose tiles have codimension $\le k$ can have points $z\in Z$ with $D(z)=\tilde\Omega(k^2)$. Whether this holds for *typical* $z$, and with $L$ much smaller than $D(z)$, I do not know. If it does with $k\approx\log c$, unsigned partitions cost $2^{\tilde\Omega(\log^2c)}$, which is the quasi-polynomial scale of [[S44100]] and of README section 03. This is the best explanation I have for why all partition-type arguments stall there, and it says a polynomial proof must use cancellation (signed pieces) inside prime families. It is also a lead for agent 05: such a family is a candidate for a superpolynomial $\xi_{\rm sub}$ if a signed dual witness can be built from the bad certificates.

## 6. LP dual (no new result)

$\Lambda_{\rm sub}(1_Z)=\max\{\langle y,1_Z\rangle:\ |y(Q)|\le\sqrt{|Q|}\ \forall Q\}$. What I checked:
- $y=t\,1_Z$ (positive witnesses) gives exactly $\xi_{\rm sub}\ge1/F$, $F$ the best product fidelity; [[S45265]] caps this at $64c^4$. Any superpolynomial witness must be signed.
- Section 2 dualizes: for feasible $y$ and a compatible $Q$, $y1_Q$ is feasible (as $y1_Q(Q')=y(Q'\cap Q)$ and $Q'\cap Q$ is a subcube no larger than $Q'$), and $\langle y,1_Z\rangle=\langle y1_Q,1_{Z\cap Q}\rangle+\langle y,1_{Z\setminus Q}\rangle$. So a witness of value $V$ for $Z$ gives a witness of value $\ge V/2$ for one child, and by Theorem 2.1 a large witness descends to a prime piece; the hard dual witnesses live on prime families.
- For a dual bound one would need, for every $y$ with subcube-discrepancy norm $\le1$, $y(Z)\le K\sqrt{|Z|}$. Writing $y(Z)=y(B)-\sum_iy(T_i)$ only gives the trivial bound; any improvement must use constraints on subcubes that cross tiles, i.e. exactly the overlap structure that makes a family prime. I found no usable inequality.

## 7. Summary

Proved:
- Theorem 2.1 / Corollary 2.2: $\xi_{\rm sub}$ is subadditive under compatible-subcube splits with exact tile bookkeeping $\sum_\ell(c_\ell-1)\le c-1$; hence HIT for $\xi_{\rm sub}$ holds with exponent $C\ge1$ iff it holds for **prime** families (no compatible proper subcube with $2\le c_{\rm in}\le c-1$, span the whole cube), with $\xi_{\rm sub}\le12c+2Ac^C$.
- Corollary 2.3: a **linear** bound $\xi_{\rm sub}\le\beta(c_0)(c-1)$ on the substitution closure of all families with at most $c_0$ tiles, uniformly in $n$ and in the density. It contains iterated substitutions of small prime families that are not tree families (e.g. built from the five-piece partition of $\mathbb F_2^3$). Tree families are handled by the same Theorem 2.1 with M1 moves (Corollary 2.4, $\xi_{\rm sub}<36c$), a combinatorial reproof at the order of [[S45261]].
- Lemma 3.1 (sign identity for freeing a coordinate), Lemma 4.1 ($\mu\ge2^{-w_{\max}}$), Proposition 4.2 (bounds polynomial in $c$ and $\log(1/\mu)$, or in $c$ and $w_{\max}$, are equivalent to HIT), Identity 5.1.

Heuristic only: Section 3's failure analysis for every choice of coordinate; Section 5's barrier for unsigned partitions, which rests on query-complexity separations cited from memory.

Not done: any bound for prime families beyond the trivial $(1+\sqrt c)^2/\mu$ and the quasi-polynomial bound of [[S44100]]. Suggested next step: compute $\xi_{\rm sub}$ only on prime families (filter the searches of `hit_part.py` by Section 2's test), since every other family reduces to them with no loss in the exponent.

Outcome: partial $\xi_{\rm sub}(Z)\le\beta(c_0)(c-1)$ with $\beta(c_0)=(1+\sqrt{c_0})^22^{c_0}/(c_0-1)$ for the substitution closure of families with at most $c_0$ tiles (tree families: $<36c$), and HIT for $\xi_{\rm sub}$ reduces, with the same exponent $C\ge1$, to prime families
