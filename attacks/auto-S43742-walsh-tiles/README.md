# auto-S43742-walsh-tiles

Agent E, run 80, 2026-12-04. Claim S43742 (Conj HF). Ids reserved S46180-S46219.

## Card and why

S43742 (HF, polynomial frames) reaches the goal S41800 by seven chains. Lists whose Lagrangians lie on one geodesic chain have quasi-polynomial frames (S45220, via product lists and S44100). This run aims at polynomial frames for that class, uniformly in $n$. It is HF's conclusion on a class that contains the Pauli-corrected chains, which are not their own frames.

## Method

By S45220, such a list is a Clifford image of a product list of $|0\rangle,|1\rangle,|\pm\rangle$ whose X-qubit sets are nested (a staircase).
- *Tiles.* Model qubit $q$ by the four points $(x_q,\xi_q)\in\mathbb F_2^2$, with $|c\rangle\mapsto\{x_q=c\}$ and $H|c\rangle\mapsto\{\xi_q=c\}$. Then $|\langle p,q\rangle|^2=|p\cap q|/2^m$ for all such products: these are Walsh phase-plane tiles.
- *Parseval.* Pairwise disjoint tiles are orthonormal, and a tile contained in their union lies in their span. So a disjoint cover of the list's tiles is a frame with Gram matrix exactly $I$.
- *Covers.* A decision tree that splits the extreme qubits gives a cover of at most $k+\sum_{\text{overlapping pairs}}D$ tiles. The proof is an induction with that potential; a level-$0$ tile always meets a top-level tile.
- *Uniformity in $n$.* Cut the levels at gaps of at least $g=O(\log k)$, cover each group, and bound the cross-group Gram entries by $2^{-g/2}$.

## Numerics (exploratory, before the claim)

- With Pauli corrections allowed, geodesic chains of $m+1$ states can have Gram floor about $2^{-m-1}$: an arrowhead Gram matrix. Their span still has an orthonormal stabilizer basis, given in Step 5 below. An earlier note that the coherent chain spans it was wrong: the two spans differ.
- Exact optimal decision-tree covers for staircases with $m\le8$ and $k\le6$ always stayed below $k+\sum_{\text{overlapping pairs}}|\Delta\text{level}|$. For non-nested product patterns that bound fails, because pairwise disjoint tiles already need extra leaves.

## Log

- Run 80: claim opened; method written.
- Run 80: S46180 proved (`README.md#01-tiles`). Refereed Correct with minor fixes (`referees.md#02-referee-s46180`); the fixes were applied.

## Result

S46180 (refereed). For a list of $k$ stabilizer states on one geodesic:
- an orthonormal stabilizer frame of at most $k+\sum_{\text{overlapping pairs}}D$ states;
- a frame of at most $17k^4$ states with Gram eigenvalues in $[1-\frac{17}{256},1+\frac{17}{256}]$, uniformly in $n$. That is HF with $A=17$, $C=4$ for this class, polynomial where S45220 was quasi-polynomial.

Pauli-corrected geodesic chains can have Gram floor below $2^{-m}$. Open: non-nested product patterns, families on no single geodesic, general lists.

# 01-tiles

### 01 - Lists on one geodesic have polynomial orthonormal-tile frames

Notation as in S44620 and S45220. For a unit stabilizer state $s$ on $n$ qubits, $L_s$ is its stabilizer group modulo phases, and $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$. A list $s_1,\dots,s_k$ is *on one geodesic* if the distinct Lagrangians among the $L_{s_i}$ can be ordered as $\Lambda_1,\dots,\Lambda_L$ with $D(\Lambda_1,\Lambda_L)=\sum_{j<L}D(\Lambda_j,\Lambda_{j+1})$.

**Theorem.** Let $s_1,\dots,s_k$ be unit stabilizer states on $n$ qubits, on one geodesic.
1. There is a list $U$ of pairwise orthogonal unit stabilizer states with $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$ and
$$|U|\ \le\ k+\sum_{\{i,j\}:\ \langle s_i,s_j\rangle\ne0}D(L_{s_i},L_{s_j})\ \le\ k+\binom k2n.$$
The sum runs over unordered pairs of distinct states with $s_i\not\propto s_j$.
2. There is a list $U$ of unit stabilizer states with $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$, every Gram eigenvalue in $[1-\frac{17}{256},1+\frac{17}{256}]$, and $|U|\le k^3(8\log_2(2k)+9)\le17k^4$, independent of $n$. This is the conclusion of HF (S43742) with $A=17$, $C=4$.
3. The list itself need not be a frame. For $m\ge1$, the geodesic list $\psi_0=|0^m\rangle$, $\psi_i=|{+}^i\rangle|1\rangle|0^{m-i-1}\rangle$ ($1\le i<m$), $\psi_m=|{+}^m\rangle$ has $D(L_{\psi_i},L_{\psi_j})=|i-j|$ and $\lambda_{\min}(G)=1-\sqrt{1-2^{-m}}<2^{-m}$.

NORM-BASED (items 2 and 3).

#### Step 0: reduction to staircases

By S45220 (items 1 and 2, with $\Lambda_0=\Lambda_1$, $\Lambda_\infty=\Lambda_L$, and nested subspaces $W_j$ by its Lemma 4), some Clifford unitary $C$ maps every $s_i$, up to a phase, to a product state. In that product, qubits $1,\dots,\ell_i$ are in $\{|{+}\rangle,|{-}\rangle\}$ and qubits $\ell_i+1,\dots,n$ are in $\{|0\rangle,|1\rangle\}$, for some $\ell_i\in\{0,\dots,n\}$.

In detail, a nested chain $W_1\supseteq\dots\supseteq W_L$ of subspaces of $\mathbb F_2^m$ has a common adapted basis $e_1,\dots,e_m$ with $W_j=\mathrm{span}(e_{\ell_j+1},\dots,e_m)$. Here $\ell_j=m-\dim W_j$; S45220's Lemma 4 gives the $W_j$ decreasing along the chain. The CNOT circuit of S45220 sends the Lagrangian of $W_j$ to $\langle X_1,\dots,X_{\ell_j},Z_{\ell_j+1},\dots,Z_n\rangle$. Clifford unitaries preserve inner products and $D$. The theorem is invariant under phases of the $s_i$, and so are the conclusions about $U$, so from now on the $s_i$ are such products.

**Staircase tiles.** For $0\le\ell\le h$, $a\in\mathbb F_2^\ell$ and $b\in\mathbb F_2^{h-\ell}$, put
$$|\ell,a,b\rangle=H|a_1\rangle\otimes\dots\otimes H|a_\ell\rangle\otimes|b_{\ell+1}\rangle\otimes\dots\otimes|b_h\rangle,$$
a *staircase tile of level $\ell$* on qubits $1..h$. Then $L_{|\ell,a,b\rangle}=\langle X_1..X_\ell,Z_{\ell+1}..Z_h\rangle$, so $D=|\ell-\ell'|$ between tiles of levels $\ell,\ell'$.

#### Step 1: the tile model

A *product tile* on $h$ qubits is a state $|A,c\rangle=\bigotimes_{q\in A}H|c_q\rangle\otimes\bigotimes_{q\notin A}|c_q\rangle$ with $A\subseteq[h]$ and $c\in\mathbb F_2^h$. Its *point set* is
$$T(A,c)=\{(x,\xi)\in\mathbb F_2^h\times\mathbb F_2^h:\ \xi_q=c_q\ (q\in A),\ x_q=c_q\ (q\notin A)\},$$
which has $2^h$ points.

**Lemma 1.** For product tiles $p,p'$: $|\langle p,p'\rangle|^2=|T(p)\cap T(p')|/2^h$. If $T(p)\cap T(p')\ne\emptyset$, it equals $2^{-\delta}$, where $\delta=|A\triangle A'|$ is the number of qubits with different bases.

*Proof.* Both sides factor over qubits. On one qubit, consider two states of the same basis: equal bits give overlap $1$ and $2$ common points out of $2$; different bits give $0$ and $0$. For different bases, $|\langle c|H|c'\rangle|^2=\frac12$, and $\{x=c\}\cap\{\xi=c'\}$ is one point out of $2$. $\square$

**Lemma 2 (Parseval).** Let $P$ be product tiles with pairwise disjoint point sets. Then $\{|p\rangle:p\in P\}$ is orthonormal. If a product tile $t$ has $T(t)\subseteq\bigcup_{p\in P}T(p)$, then $|t\rangle\in\mathrm{span}\{|p\rangle:p\in P\}$.

*Proof.* Orthonormality follows from Lemma 1. Also $\sum_{p\in P}|\langle p,t\rangle|^2=\sum_p|T(p)\cap T(t)|/2^h=|T(t)|/2^h=1=\|t\|^2$. Bessel's inequality is therefore an equality, so $t$ equals its projection onto the span. $\square$

Lemma 1 also shows that $\langle p,p'\rangle\ne0$ exactly when the point sets meet. These are the Walsh wave packets of time-frequency analysis, and Lemma 2 is their classical spanning lemma. The proof is included because it is two lines.

#### Step 2: covers by splitting

Let $S$ be a finite set of staircase tiles on qubits $1..h$ (a set: equal tiles are listed once). Put
$$\Phi(S)=|S|+\sum_{\{t,u\}\subseteq S,\ t\ne u,\ T(t)\cap T(u)\neq\emptyset}|\ell(t)-\ell(u)|,$$
where $\ell(t)$ is the level of $t$. Define a finite set $\mathcal C(S)$ of product tiles on qubits $1..h$, by recursion on $h$.
- If $|S|\le1$, put $\mathcal C(S)=S$.
- Otherwise $h\ge1$, since on $0$ qubits there is only one tile. Choose a *split* $(q,\beta)$ by the first rule that applies:
  - (Z) level $h$ is not occupied in $S$: split qubit $q=h$ in the $Z$ basis;
  - (X) level $0$ is not occupied: split qubit $q=1$ in the $X$ basis;
  - (B) both are occupied: split qubit $q=1$ in the $X$ basis.

For a split and a bit $c$, the child $S_c$ is the set of restrictions of the tiles of $S$ to the other qubits. A tile with basis $\beta$ at $q$ and bit $\ne c$ is dropped. Every other tile $t$ contributes $t$ with qubit $q$ removed, written $t|_c$. Then
$$\mathcal C(S)=\bigcup_{c\in\{0,1\}}\{\,(\text{the }\beta\text{-state }c\text{ at qubit }q)\otimes u:\ u\in\mathcal C(S_c)\,\}.$$

The children are again sets of staircase tiles, on $h-1$ qubits.
- Under (Z), a tile of level $\ell<h$ has $Z$ at qubit $h$ and keeps level $\ell$.
- Under (X) and (B), a tile of level $\ell\ge1$ has $X$ at qubit $1$ and becomes level $\ell-1$ on qubits $2..h$. A tile of level $0$ (only under (B)) has $Z$ at qubit $1$, is kept in both children, and stays at level $0$.

So under (Z) and (X) no tile is kept in both children, and under (B) exactly the level-$0$ tiles are.

**Lemma 3.**
(a) The tiles of $\mathcal C(S)$ have pairwise disjoint point sets.
(b) $T(t)\subseteq\bigcup_{p\in\mathcal C(S)}T(p)$ for every $t\in S$.
(c) $|\mathcal C(S)|\le\Phi(S)$.
(d) Every tile of $\mathcal C(S)$ is a staircase tile whose level lies between the least and the largest level in $S$.

*Proof.* Induction on $h$; the case $|S|\le1$ is clear in all four parts. Let $|S|\ge2$ with split $(q,\beta)$.

(a) Tiles from different children differ in the $\beta$-bit at $q$. Within a child, apply induction.

(b) Let $\beta'$ be the other basis. Coordinates at qubit $q$ are pairs $(\beta\text{-coordinate},\beta'\text{-coordinate})$.
- If $t$ has basis $\beta$ at $q$ with bit $c$, then $T(t)=\{\beta_q=c\}\times T(t|_c)$, and $t|_c\in S_c$ is covered by $\mathcal C(S_c)$.
- If $t$ has basis $\beta'$ at $q$, then $T(t)=\bigcup_c\{\beta'_q=t_q,\ \beta_q=c\}\times T(t|_c)$. Each piece lies in $\{\beta_q=c\}\times\bigcup_{u\in\mathcal C(S_c)}T(u)$, since $t|_c\in S_c$.

(c) Let $S^*_c$ be the multiset of restrictions, before equal ones are merged, and extend $\Phi$ to multisets by the same formula, with the sum over pairs of distinct positions. Merging a duplicate removes $1$ and some nonnegative pair terms, so $\Phi(S_c)\le\Phi(S^*_c)$. By induction it suffices to show $\Phi(S^*_0)+\Phi(S^*_1)\le\Phi(S)$. For a pair inside one child, $T(t|_c)\cap T(u|_c)\ne\emptyset$ iff $T(t)\cap T(u)\ne\emptyset$: at qubit $q$ either both have basis $\beta$ with the same bit $c$, or exactly one has basis $\beta'$, and then their factors at $q$ meet. Both can have basis $\beta'$ only for pairs inside $\mathcal D$ under (B). Such a pair may be disjoint in $S$ and meet in the child, but its level difference is $0$, so it contributes nothing.
- Under (Z) and (X), each tile lies in one child, and levels are unchanged or all lowered by $1$, so level differences are unchanged. Two tiles in different children are disjoint in $S$. Hence $\Phi(S^*_0)+\Phi(S^*_1)\le\Phi(S)$.
- Under (B), let $\mathcal D$ be the level-$0$ tiles and $\mathcal M=S\setminus\mathcal D$; a tile of $\mathcal M$ lies in exactly one child.
  - Pairs inside $\mathcal M$ in the same child keep their level difference; pairs in different children are disjoint.
  - Pairs inside $\mathcal D$ have difference $0$.
  - A pair $(m,d)\in\mathcal M\times\mathcal D$ lies in exactly one child, the child of $m$. There its difference is $(\ell(m)-1)-0=\ell(m)-\ell(d)-1$, and it meets iff it meets in $S$.

  Hence $\Phi(S^*_0)+\Phi(S^*_1)=\Phi(S)+|\mathcal D|-N$, where $N$ is the number of meeting pairs in $\mathcal M\times\mathcal D$. Under (B) some tile $v$ has level $h\ge1$, so $v\in\mathcal M$. At every qubit one of $v$ and $d\in\mathcal D$ has $X$ and the other $Z$, so $T(v)\cap T(d)\ne\emptyset$. Thus $N\ge|\mathcal D|$.

(d) A tile of $\mathcal C(S)$ is $(\beta\text{-state at }q)\otimes u$ with $u\in\mathcal C(S_c)$, a staircase tile on the other qubits by induction.
- Under (Z): $q=h$ gets $Z$, so the level is that of $u$. The children's levels lie in $[\min S,\max S]$, since $\max S<h$.
- Under (X) and (B): $q=1$ gets $X$, so the level is $\ell(u)+1$. The children's levels lie in $[\max(\min S-1,0),\max S-1]$, and $\min S=0$ under (B), so $\ell(u)+1\in[\min S,\max S]$, as claimed. $\square$

#### Step 3: proof of item 1

After Step 0, let $S$ be the set of distinct staircase tiles among the $s_i$, on $h=n$ qubits; $|S|\le k$. Put $U=C^\dagger\mathcal C(S)$, a list of stabilizer states. By Lemma 3(a) and Lemma 2, $U$ is orthonormal. By Lemma 3(b) and Lemma 2, every $s_i$ lies in $\mathrm{span}\,U$. By Lemma 3(c), $|U|\le\Phi(S)$. By Lemma 1, $T(s_i)\cap T(s_j)\ne\emptyset$ iff $\langle s_i,s_j\rangle\ne0$. Choosing one index $i$ for each tile of $S$ maps pairs of distinct tiles injectively to index pairs with $s_i\not\propto s_j$. Also $|\ell(s_i)-\ell(s_j)|=D(L_{s_i},L_{s_j})\le n$. $\square$

#### Step 4: proof of item 2

Let $\ell_1<\dots<\ell_r$ be the distinct levels in $S$, and put $g=\lceil8\log_2(2k)\rceil+8$. Cut the sequence between $\ell_j$ and $\ell_{j+1}$ whenever $\ell_{j+1}-\ell_j\ge g$. This gives groups $S_1,\dots,S_s$ (by level), with $k_a=|S_a|$ and $\sum_ak_a=|S|\le k$.
- *Within a group.* Consecutive levels of $S_a$ differ by less than $g$, so its levels span at most $(k_a-1)(g-1)$. By Lemma 3(c),
$$|\mathcal C(S_a)|\le\Phi(S_a)\le k_a+\binom{k_a}2(k_a-1)(g-1)\le k_a+\tfrac12k_a^3(g-1)\le k_a^3g,$$
using $k_a\le\frac12k_a^3$ for $k_a\ge2$ and $1\le g$ for $k_a=1$.
- *The list.* Put $U=\bigcup_aC^\dagger\mathcal C(S_a)$, so $|U|\le g\sum_ak_a^3\le gk^3$. By Lemma 3(b) and Lemma 2, every $s_i$ lies in $\mathrm{span}\,U$.
- *Gram matrix.* Within one $\mathcal C(S_a)$ it is the identity (Lemma 3(a), Lemma 2). By Lemma 3(d), tiles of $\mathcal C(S_a)$ have levels in $[\min S_a,\max S_a]$, and these intervals are at least $g$ apart for different $a$. By Lemma 1, tiles $u,v$ from different groups have $|\langle u,v\rangle|\le2^{-\delta/2}\le2^{-g/2}$, since at least $|\ell(u)-\ell(v)|\ge g$ qubits carry different bases. In particular they are different tiles. So $G(U)=I+E$ with $\|E\|\le\max_u\sum_v|E_{uv}|\le|U|\,2^{-g/2}$.
- *Constants.* $2^{g/2}\ge2^{4\log_2(2k)+4}=256k^4$, so $\|E\|\le gk^3/(256k^4)=g/(256k)$. Since $\log_2(2k)\le k$ for $k\ge1$ (equality at $k=1,2$), $g\le8\log_2(2k)+9\le17k$, so $\|E\|\le\frac{17}{256}$. Likewise $|U|\le k^3(8\log_2(2k)+9)\le17k^4$. $\square$

#### Step 5: proof of item 3

In the notation of Step 0, $\psi_i$ is a staircase tile of level $i$, so $D(L_{\psi_i},L_{\psi_j})=|i-j|$ and the list is on one geodesic. Take $0\le i<j<m$. Then $\psi_j$ has $Z$-bit $1$ at qubit $j+1$, while $\psi_i$ has $Z$-bit $0$ there: $\psi_0$ is all zeros, and for $i\ge1$ qubit $j+1>i+1$ carries a $0$. So $\langle\psi_i,\psi_j\rangle=0$. Also $\langle\psi_i,\psi_m\rangle=2^{-(m-i)/2}>0$: the $X$-bits agree (all $0$) and the $m-i$ qubits $i+1..m$ have $Z$ in $\psi_i$ and $X$ in $\psi_m$.

So $G=\begin{pmatrix}I_m&v\\v^{\mathsf T}&1\end{pmatrix}$ with $v_i=2^{-(m-i)/2}$, and $\|v\|^2=\sum_{d=1}^m2^{-d}=1-2^{-m}$. The eigenvalues are $1$ (multiplicity $m-1$) and $1\pm\|v\|$. Hence $\lambda_{\min}=1-\sqrt{1-2^{-m}}=\frac{2^{-m}}{1+\sqrt{1-2^{-m}}}<2^{-m}$.

Consecutive states $\psi_i,\psi_{i+1}$ with $i+1<m$ are orthogonal at Lagrangian distance $1$: these are the Pauli-corrected steps. The span still has an orthonormal stabilizer basis inside it: $\psi_0,\dots,\psi_{m-1}$ and $|1\,0^{m-1}\rangle$.
- They are pairwise disjoint tiles. $|1\,0^{m-1}\rangle$ differs from $\psi_0$ at qubit $1$, and from $\psi_i$ ($i\ge1$) at qubit $i+1$.
- The squared overlaps of $\psi_m$ with them sum to $2^{-m}+\sum_{d=1}^{m-1}2^{-d}+2^{-m}=1$, so $\psi_m$ is in their span by Lemma 2.
- $G$ is positive definite, so the list spans $m+1$ dimensions, as many as there are basis states. The two spans are therefore equal.

$\square$

### Remarks

- **What is new.** S45220 gave lists on one geodesic quasi-polynomial frames, $\log_2|U|=O(\log^2k)$. Item 2 makes them polynomial, $|U|\le17k^4$ with window $[0.93,1.07]$, which is HF's conclusion for this class. Item 1 gives an orthonormal frame, with $G(U)=I$ exactly, at the price of a factor $n$.
- **Mechanism.** Staircase product states are Walsh wave packets, and nonzero overlaps are meeting tiles. Disjoint covers are orthonormal frames (Lemma 2), and splitting at the extreme qubits keeps covers small, because the extreme levels always meet. The splitting is a Walsh-packet best-basis tree that is chosen for the list.
- **Corrected chains.** Item 3 shows that Pauli-corrected geodesic chains are far from being their own frames, unlike the coherent walks of the pending S46060 (pull request 182). Items 1 and 2 frame them anyway.
- **Numerics.** Exact optimal split-tree covers for staircases with $h\le8$, $k\le6$ always stayed below $\Phi$. For product lists whose X-sets are not nested this fails: three pairwise disjoint tiles can need four leaves, and the excess grows with $k$. A cover need not come from a split tree, though, so this says nothing against covers.
- **Not covered.**
  - Product lists whose X-qubit sets are not nested. These are the families with a common adapted basis in S45220 item 2, and Lemmas 1 and 2 still apply to them.
  - Families on no single geodesic.
  - General lists.
- **Literature.** Lemma 2 is the classical spanning lemma for Walsh wave packets (Hytönen's time-frequency notes, Lemma 1.5; arXiv:1004.4019, Section 2). A search for stabilizer frames built from Walsh packets or time-frequency tiles found nothing.
