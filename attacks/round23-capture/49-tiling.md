# Route 49b: flat tilings of the complement of a pocket (Conjecture 6.5 of route 43)

Status: DONE (2026-09-28). Conj 6.5 is neither proved nor refuted. It is proved at $k=1$ (tight up to a log), for tree-like tilings, and for low-weight pockets. It reduces (Theorem 5.4) to a coding statement: Schur powers of divisible codes (Conj 5.5). No efficient partition was found, so there is no threat to 41 Conj 4.7 or 37 Conj 6.1. See Hand-back.

Setting (43 §6.3-6.4): $\F_2^n=P\sqcup\bigsqcup_{i=1}^MB_i$ with $B_i$ affine flats of any dimension, $\Lambda=\Lambda_k$, $D(d)=\binom d{\le k}$, $N=\binom nk$. Conj 6.5: $\lvert P\cap\Lambda\rvert\le M\,D(\log_2\lvert P\rvert+C)\,\mathrm{polylog}(n)$.

Relevant regime (from 43 Prop 6.1): a refutation of 41 Conj 4.7 / 37 Conj 6.1 needs $\kappa\approx\lvert P\cap\Lambda\rvert^2/\lvert P\rvert\gg M\,\mathrm{polylog}$. With $\lvert P\cap\Lambda_3\rvert\approx N$ and $M=n^{2+\epsilon}$ this means $\lvert P\rvert\ll n^{4-\epsilon}$. So **pockets of polynomial size** are the only relevant ones; a pocket of size $2^{\Omega(n)}$ (e.g. a syndrome preimage) is useless.

## 1. Divisibility reduction: only the small tiles are charged

**Lemma 1.1 (divisible remainder). Proved.** Fix $L\le n$. Call a tile *big* if $\dim B_i\ge L$ and *small* otherwise; let $s_L$ be the number of small tiles. Put $Q=P\cup\bigcup_{\text{small}}B_i$. Then
- (a) $\hat{\mathbf 1}_Q(\xi)\in2^L\Z$ for every $\xi$ ("$Q$ is $2^L$-divisible");
- (b) for every flat $V$ of codimension $j\le L$, $\lvert Q\cap V\rvert\in2^{L-j}\Z$; in particular $Q\cap V\ne\emptyset$ implies $\lvert Q\cap V\rvert\ge2^{L-j}$;
- (c) $\lvert Q\rvert\le\lvert P\rvert+s_L2^{L-1}$ and $\lvert Q\rvert\in2^L\Z$.

*Proof.* $\mathbf 1_Q=\mathbf 1-\sum_{\text{big}}\mathbf 1_{B_i}$. For a flat $B=v+W$, $\hat{\mathbf 1}_B(\xi)=\sum_{x\in B}(-1)^{\xi\cdot x}\in\{0,\pm2^{\dim B}\}$, and $\hat{\mathbf 1}=2^n\delta_0$. This gives (a). For (b), write $V=v+W$ with $\dim W^\perp=j$; then $\lvert Q\cap V\rvert=2^{-j}\sum_{\eta\in W^\perp}(-1)^{\eta\cdot v}\hat{\mathbf 1}_Q(\eta)\in2^{L-j}\Z$. (c) is (b) with $j=0$ plus disjointness. $\square$

**Corollary 1.2. Proved.**
1. If every tile has dimension $\ge\log_2\lvert P\rvert$, then $P$ is a flat (so $\lvert P\cap\Lambda\rvert\le D(\log_2\lvert P\rvert)$). *Proof:* take $L=\lceil\log_2\lvert P\rvert\rceil$; then $Q=P$ is nonempty, $2^L$-divisible, of size $\le2^L$, so $\lvert P\rvert=2^L$ and $\mathbf 1_P$ is a minimum-weight word of $\mathrm{RM}(n-L,n)$ (43 Lemma 6.3), i.e. an $L$-flat.
2. (popcount) $s_L\ge\mathrm{popcount}\big((-\lvert P\rvert)\bmod2^L\big)$, since the small tiles have power-of-two sizes $<2^L$ summing to $\equiv-\lvert P\rvert\pmod{2^L}$.

**Reading.** With $L=\lceil\log_2\lvert P\rvert\rceil+1$ we get $\lvert Q\rvert/2^L\le1+s_L$. So Conj 6.5 would follow from a statement about divisible sets alone, which does not see the big tiles at all:

**Question 1.3 (divisible-set bound).** Is $\lvert Q\cap\Lambda_k\rvert\le(\lvert Q\rvert/2^L)\,D(\log_2\lvert Q\rvert)\,\mathrm{polylog}(n)$ for every $2^L$-divisible $Q\subseteq\F_2^n$?

A yes gives Conj 6.5 in the **stronger** form $\lvert P\cap\Lambda\rvert\le(1+s)\,D(\log_2\lvert P\rvert+O(\log M))\,\mathrm{polylog}$, with $s$ = number of tiles of dimension $\le\log_2\lvert P\rvert$. Conversely, a counterexample to Conj 6.5 must contain a divisible $Q$ violating 1.3 (whose complement is moreover cheaply tileable). Every divisible set I know satisfies 1.3 (§4).

## 2. The case $k=1$ is true

**Proposition 2.1 (Conj 6.5 at $k=1$). Proved.** $\lvert P\cap\Lambda_1\rvert\le M+\log_2\lvert P\rvert+1$.

*Proof.* Let $I=\{i:e_i\in P\}$, $m=\lvert I\rvert$, and $V=\F_2^I=\{x:\mathrm{supp}\,x\subseteq I\}$, a flat of dimension $m$. The tiles meeting $V$ tile $V\setminus P$ by flats, so $2^m-\lvert V\cap P\rvert$ is a sum of at most $M$ powers of two. For $1\le a\le2^m$, $2^m-a=(2^m-1)-(a-1)$ has binary popcount $m-\mathrm{popcount}(a-1)\ge m-\log_2a-1$. With $a=\lvert V\cap P\rvert\le\lvert P\rvert$: $M\ge m-\log_2\lvert P\rvert-1$. $\square$

This is sharp up to the log term when $P$ is a subcube $\F_2^I$. The popcount argument is intrinsically **linear**: on any restriction $V$ it forces only $\dim V-\log_2\lvert V\cap P\rvert$ tiles, and big tiles meet every $V$. I found no way to make it superlinear (all double-counting variants reduce to $M\ge n-O(\log\lvert P\rvert)$).

## 3. Tree-like tilings satisfy Conj 6.5

A *parity decision tree* (PDT) splits a flat by an affine form into two halves; its leaves partition $\F_2^n$ into flats. Say a PDT is *adapted* to $P$ if every leaf is either contained in $P$ (a $P$-leaf) or disjoint from $P$ (a tile-leaf).

**Proposition 3.1. Proved.** If a PDT adapted to $P$ has $M'$ tile-leaves, then $P$ is a union of at most $(2M'-1)(\log_2\lvert P\rvert+1)$ flats of dimension $\le\log_2\lvert P\rvert$, and
$$\lvert P\cap\Lambda_k\rvert\ \le\ (2M'-1)\,(\log_2\lvert P\rvert+1)\,D(\log_2\lvert P\rvert).$$
In particular Conj 6.5 holds, with polylog $=O(\log n)$ for polynomial pockets, for every tiling whose tiles are the tile-leaves of a PDT ($M'=M$), e.g. the parity recursion and block-parity refinements of 43 §6.4.

*Proof.* Repeatedly merge two sibling $P$-leaves into their parent (the parent flat is then $\subseteq P$). In the reduced tree every internal node has a tile-leaf below it. Call an internal node *branching* if both children have tile-leaves below them; there are exactly $M'-1$ such. Every other internal node has one child that is a $P$-leaf. Contracting the non-branching nodes, the tree becomes a binary tree with $M'$ leaves, so the non-branching nodes form at most $2M'-1$ maximal chains. Along a chain the node flats are nested with dimension dropping by one per step, so the $P$-leaves hanging off one chain have pairwise distinct dimensions, each $\le\log_2\lvert P\rvert$. The $P$-leaves partition $P$. By rigidity (04 Lemma 2.1) a $d$-flat has $\le D(d)$ layer points, so one chain carries $\le\sum_{d\le\log_2\lvert P\rvert}D(d)\le(\log_2\lvert P\rvert+1)D(\log_2\lvert P\rvert)$ of them. $\square$

**Proposition 3.2 (sharper tree bound). Proved.** Let a PDT adapted to $P$ (nontrivial queries, so each split lowers the dimension by one) have $M'$ tile-leaves, and $d_0=\lfloor\log_2\lvert P\rvert\rfloor+1$. Then
$$M'-1\ \ge\ \sum_{d=d_0+1}^{n}\frac{\lvert P\cap\Lambda_k\rvert}{D_k(d)}\ \approx\ \frac{k!}{k-1}\cdot\frac{\lvert P\cap\Lambda_k\rvert}{d_0^{\,k-1}}\quad(k\ge2),\qquad\approx\lvert P\cap\Lambda_1\rvert\ln\frac n{d_0}\quad(k=1).$$
*Proof.* In the reduced tree a non-branching internal node has a $P$-leaf child of dimension one less, and $P$-leaves have dimension $\le d_0-1$; so every internal node of dimension $\ge d_0+1$ is branching. Each pocket layer point $x$ sits in a $P$-leaf of dimension $<d_0$, so for every $d\in(d_0,n]$ its root path contains a node of dimension exactly $d$, which is branching. These dimension-$d$ nodes are disjoint flats containing all of $P\cap\Lambda_k$, each holding $\le D_k(d)$ layer points. Summing over $d$ counts distinct branching nodes, of which there are $M'-1$. $\square$

(An earlier draft claimed $M'\gtrsim Nn$ for trees by a union-of-paths count; that count was wrong, because the low nodes may cluster. **Retracted.**)

**Proposition 3.3 ($k=1$ is tight up to a constant). Proved.** $\F_2^n\setminus\Lambda_1$ can be tiled by $n\lceil\log_2n\rceil+1$ flats. More generally, with $P$ the union of the odd parts of $n/b$ coordinate blocks of size $b$ (so $\lvert P\rvert=(n/b)2^{b-1}$), $\approx n\log_2(n/b)$ flats suffice. With Prop 3.2 ($k=1$) the minimum over PDT tilings is $\Theta(n\log(n/b))$.

*Construction.* Tile 1: the even coset. For a node $O_U=\{x:\mathrm{supp}\,x\subseteq U,\ \lvert x\rvert\text{ odd}\}$ (dimension $\lvert U\rvert-1$, containing $\{e_i\}_{i\in U}$), split $U=U_1\sqcup U_2$ by the parity of $x_{U_1}$. The child $\{x_{U_1}\text{ odd},x_{U_2}\text{ even}\}$ equals $O_{U_1}\times E_{U_2}$; cut $E_{U_2}\setminus\{0\}$ by a decision list ($\lvert U_2\rvert-1$ tiles, each avoiding $P$ because pocket points in this child have $x_{U_2}=0$), leaving $O_{U_1}$. Same for the other child. So $T(u)=T(u_1)+T(u_2)+u-2$, $T(b)=0$, giving $T(n)\le n\log_2(n/b)$. $\square$

So at $k=1$ Conj 6.5 is **tight up to the $\log$**, and the general-tiling lower bound (Prop 2.1: $n-\log_2\lvert P\rvert$) and tree bound ($n\ln(n/\log\lvert P\rvert)$) differ only by a log. (My first $k=1$ attempt, a "missing-pattern" recursion, cost $\approx n^2$; it was just inefficient.) This refutes the tempting strengthening "$M\ge\frac{\lvert P\cap\Lambda\rvert}{D(\log\lvert P\rvert)}(n-\log\lvert P\rvert)/\mathrm{polylog}$" (**Refuted** by Prop 3.3 at $k=1$).

**Consequence.** A counterexample to Conj 6.5 must be a **non-hierarchical** flat partition: no PDT with $\mathrm{poly}(M)$ tile-leaves refines it. The question "does every partition of $\F_2^n$ into $M$ flats have a PDT refinement with $\mathrm{poly}(M)$ leaves on the tile side?" is the PDT analogue of the Aho–Ullman–Yannakakis rectangle-to-protocol step; I do not know it (**Open**). A quasi-polynomial refinement $M^{O(\log M)}$ would be useless here ($n^{\Theta(\log n)}\gg N$).

## 4. Divisible sets: what is true, what is false

Write $u_Q(S)=\#\{q\in Q:\mathrm{supp}\,q\supseteq S\}$ for $S\subseteq[n]$.

**Lemma 4.1 (up-set characterisation). Proved.** $Q$ is $2^L$-divisible iff $u_Q(S)\in2^{L-\lvert S\rvert}\Z$ for every $S$ with $\lvert S\rvert<L$.

*Proof.* $(-1)^{\xi\cdot x}=\prod_{i\in\xi}(1-2x_i)=\sum_{S\subseteq\xi}(-2)^{\lvert S\rvert}x^S$, so $\hat{\mathbf 1}_Q(\xi)=\sum_{S\subseteq\xi}(-2)^{\lvert S\rvert}u_Q(S)$. If the $u$-condition holds every term is in $2^L\Z$. Conversely, Möbius inversion gives $(-2)^{\lvert S\rvert}u_Q(S)=\sum_{\xi\subseteq S}(-1)^{\lvert S\rvert-\lvert\xi\rvert}\hat{\mathbf 1}_Q(\xi)\in2^L\Z$. $\square$

(Equivalently: the coordinate flat $\{y:y_S=1\}$ has codimension $\lvert S\rvert$, so this is Lemma 1.1(b) on up-sets, and the up-sets already suffice.)

**Corollary 4.2. Proved.**
1. Every support-maximal point of a nonempty $2^L$-divisible $Q$ has weight $\ge L$. (If $q$ is maximal and $\lvert q\rvert<L$ then $u_Q(\mathrm{supp}\,q)=1\notin2^{L-\lvert q\rvert}\Z$.)
2. **Weight bound:** for $k<L$, $\ \lvert Q\cap\Lambda_k\rvert\le2^{k-L}\sum_{y\in Q}\binom{\lvert y\rvert}k$. (Each $x\in Q\cap\Lambda_k$ has $u_Q(\mathrm{supp}\,x)\ge2^{L-k}$; double count pairs $x\subseteq y$.)
3. **Low-weight tilings satisfy Conj 6.5.** In the tiling setting with $L=\lceil\log_2\lvert P\rvert\rceil+1$: if every point of $P$ and of every tile of dimension $<L$ has weight $\le W$, then $\lvert P\cap\Lambda_k\rvert\le2^k(1+s_L)\binom Wk$. So a counterexample needs pocket junk or small tiles of weight $\gg\mathrm{polylog}$; more quantitatively, the average of $\binom{\lvert y\rvert}k$ over $y\in Q$ must be $\gtrsim\lvert P\cap\Lambda\rvert2^{L-k}/\lvert Q\rvert$.
4. **Low-weight (e.g. symmetric) pockets are useless.** If $Q$ lies in the Hamming ball of radius $s$, then $L\le s$ by item 1 (a point of maximal weight is support-maximal). So a union of layers $\Lambda_w$, $w\le s$, has $\lvert Q\rvert/2^L\ge\lvert Q\rvert2^{-s}$. **Proved.** (Unions of low and co-low layers, $W\subseteq[0,s]\cup[n-s,n]$: I expect $L\le2s+O(1)$ by a finite-difference argument on $\hat{\mathbf 1}_Q(\xi)=A(\lvert\xi\rvert)+(-1)^{\lvert\xi\rvert}B(\lvert\xi\rvert)$, $\deg A,\deg B\le s$. **Sketch**.)

**Refuted: "divisible $\Rightarrow$ disjoint union of flats of dimension $\ge L$".** $Q=\{0,e_1,\dots,e_6,e_1+\dots+e_6\}\subseteq\F_2^6$ is $4$-divisible: $\lvert Q\rvert=8$, and for every $\xi$ the number of $q\in Q$ with $\xi\cdot q=1$ is $w+(w\bmod2)$, $w=\lvert\xi\rvert$, which is even. It is not a union of two affine planes: a plane through $0$ would need three of the other points summing to $0$, and none do. So Question 1.3 cannot be answered by a partition theorem; it needs a genuinely counting statement. (This example is harmless: $6\le c\,D_1(3)=2\cdot4$.)

**Product reduction ($k=3\Leftarrow k=1$). Proved.** If $Q_1\subseteq\F_2^\beta$ is $2^{L_1}$-divisible, contains $\Lambda_1^{(\beta)}$, and has $c_1=\lvert Q_1\rvert/2^{L_1}$, then $Q=Q_1^3\subseteq\F_2^{3\beta}$ is $2^{3L_1}$-divisible (Fourier transforms multiply), has $c=c_1^3$, and contains the $\beta^3=\tfrac29N(1+o(1))$ weight-3 points with one coordinate in each block. Hence a $k=1$ counterexample to Question 1.3 with $c_1\le\beta/\log^A\beta$ gives a $k=3$ counterexample with $c\le N/\log^{3A}n$.

So **the whole divisible-set question already lives at $k=1$**:

**Question 4.3 ($k=1$ core).** If $Q\subseteq\F_2^n$ is $2^L$-divisible and $Q\supseteq\{e_1,\dots,e_n\}$, is $\lvert Q\rvert\ge2^L\,n/\mathrm{polylog}(n)$?

Known: $\lvert Q\rvert\ge n$ trivially, and $\lvert Q\rvert\ge2^Ln/(2\bar w)$ with $\bar w$ the mean weight of $Q$ (Cor 4.2.2). Only $L\ge\log_2n$-ish matters, and then $Q$ must have mean weight $\gtrsim n2^{L}/\lvert Q\rvert$, i.e. every coordinate lies in $\ge2^{L-1}$ members of $Q$ while every pair lies in $0$ or $\ge2^{L-2}$ members, etc.

**Affine invariance.** Divisibility is invariant under affine automorphisms of $\F_2^n$, and $\{e_1,\dots,e_n\}$ is just an affinely independent $n$-set. So Question 4.3 is equivalent to: *a $2^L$-divisible set of affine dimension $d$ has size $\ge2^L d/\mathrm{polylog}$.* Section 5 turns this, and its $k$-analogue, into a coding question.

## 5. The coordinate-free form: Schur powers of divisible codes

For $Q\subseteq\F_2^n$ let $E_r(Q)=\{p\vert_Q:\deg p\le r\}\subseteq\F_2^Q$ (multilinear $p$ over $\F_2$), and $C_Q=E_1(Q)$. Then $E_r(Q)=C_Q^{*r}$, the $r$-th Schur (componentwise-product) power.

**Lemma 5.1 (evaluation rigidity). Proved.** $\lvert Q\cap\Lambda_k\rvert\le\dim E_k(Q)$. For a $d$-flat, $\dim E_k=D_k(d)$, so this generalises 04 Lemma 2.1.

*Proof.* For $y,y'\in Q\cap\Lambda_k$, the monomial $x^{\mathrm{supp}\,y}$ takes value $[\mathrm{supp}\,y\subseteq\mathrm{supp}\,y']=[y=y']$ at $y'$. So these $\lvert Q\cap\Lambda_k\rvert$ restrictions are linearly independent (identity matrix on $Q\cap\Lambda_k$). $\square$

**Lemma 5.2 (cover bound). Proved.** If $Q\subseteq\bigcup_{j=1}^tF_j$ for flats $F_j$ (overlaps allowed), then $\dim E_k(Q)\le\sum_jD_k(\dim F_j)$. (Restriction $E_k(Q)\to\bigoplus_jE_k(Q\cap F_j)$ is injective.)

**Lemma 5.3 (duality). Proved.** If $\mathbf 1_Q\in\mathrm{RM}(n-L,n)$ (in particular if $Q$ is $2^L$-divisible), then $E_a(Q)\perp E_b(Q)$ for $a+b\le L-1$, so $\dim E_a(Q)+\dim E_b(Q)\le\lvert Q\rvert$. (For $\deg(pp')<L$, $\sum_{q\in Q}pp'(q)=0$ by Lemma 4.1.)

**Dictionary. Proved.** $Q$ is $2^L$-divisible iff the code $C_Q$ (length $\ell=\lvert Q\rvert$, containing $\mathbf 1$, projective: distinct columns $(1,q)$) has all weights in $2^{L-1}\Z$ and $\ell\in2^L\Z$. (Weights of $C_Q$ are $(\ell\mp\hat{\mathbf 1}_Q(\xi))/2$.) Conversely every such code arises from such a $Q$ (its columns). Here $\dim C_Q=1+$ affine dimension of $Q$.

**Theorem 5.4 (reduction of Conj 6.5 to coding theory). Proved.** In any tiling, with $L=\lceil\log_2\lvert P\rvert\rceil+1$ and $Q=P\cup(\text{tiles of dim}<L)$,
$$\lvert P\cap\Lambda_k\rvert\ \le\ \dim C_Q^{*k},\qquad C_Q\ \text{a projective }2^{L-1}\text{-divisible code of length}\le(1+s_L)2^L\ \text{containing }\mathbf 1.$$
(Lemma 1.1 plus Lemma 5.1.) Hence Conj 6.5, in the strong form charging only the $s_L$ small tiles, follows from

**Conjecture 5.5 (Schur powers of divisible codes).** If $C$ is a projective binary code of length $\ell=c2^L$ containing $\mathbf 1$, with all weights divisible by $2^{L-1}$, then $\dim C^{*k}\le c\,D_k(\log_2\ell)\,\mathrm{polylog}(\ell)$.

*Evidence.* Equality-type examples are direct sums of first-order Reed–Muller codes $\mathrm{RM}(1,L)$ (= disjoint unions of $L$-flats): $\dim C^{*k}=c\,D_k(L)$. Everything in §4 and §6 (quadric and bent supports, polynomial images, $\Lambda_3+W$, symmetric sets, the non-partitionable 8-point set) satisfies it. At $k=1$ it is the *maximum-dimension problem for $2^e$-divisible binary codes*; I recall (not verified here) that Liu conjectured, and proved in small cases, $\dim C\le(e+2)\ell/2^{e+1}$ for $e\ge2$, which is exactly the $\mathrm{RM}(1,e+1)$-sum value and would give Question 4.3 with polylog $=O(L)$. **This literature should be checked.**

*Caveat.* Even the $k=1$ bound only gives $\lvert P\cap\Lambda_k\rvert\le\binom{\dim C_Q}{\le k}\lesssim(1+s)^k\mathrm{polylog}$ (over $\F_2$, $C^{*k}$ is spanned by products of $\le k$ distinct basis words), i.e. $M\gtrsim N^{1/k}$: linear, useless for the programme. The superquadratic content is in the Schur-power statement at $k=3$ itself: a divisible code must not have a Schur cube much larger than its block structure allows.

*What Lemma 5.3 gives unconditionally:* $\dim C^{*k}\le\dim C^{*(L-1-k)}\le\ell-\dim C^{*k}$, so $\dim C^{*k}\le\ell/2$: trivial. A proof of 5.5 needs a lower bound $\dim C^{*(L-1-k)}\ge\ell-c\,D_k\,\mathrm{polylog}$ ("high Schur powers of a divisible code are nearly full"), which holds with equality for $\mathrm{RM}(1,L)$-sums. Hilbert-function growth alone cannot give it (plateaus are allowed).

## 6. Constructions at $k=3$: what was tried, and why each fails

All labels **Proved** unless stated; "fails" means the construction obeys Conj 6.5 (usually with $M\ge N/\mathrm{polylog}$).

1. **Big tiles are free and useless.** 43's escapes from the subcube bound (the even coset, block-parity flats $F_c$ with $\lvert c\rvert\notin\{1,3\}$) are big tiles. By Theorem 5.4 big tiles are never charged and never help: whatever they do, $Q=P\cup(\text{small tiles})$ is divisible and $\lvert P\cap\Lambda\rvert\le\dim C_Q^{*3}$. All the difficulty is in the pocket plus the small tiles.
2. **Syndrome pull-back.** With $H$ a BCH parity check ($m\approx3\log_2n$ rows, injective on $\Lambda_{\le3}$), pulling back a tiling of $\F_2^m\setminus H(\Lambda_3)$ leaves the pocket $H^{-1}H(\Lambda_3)$ of size $N2^{n-m}$ (exponential, $\kappa$ useless). Shrinking it means tiling each coset minus its layer point: $+N(n-m)$ flats.
3. **Minkowski pockets** $Q=\Lambda_3+W$ ($W$ a subspace of dimension $L$). If $W$ has no nonzero word of weight $\le6$, $Q$ is $N$ disjoint cosets: $c=N$. If cosets merge, a coset holds $m\le D_3(L)$ layer points (rigidity), so $c\ge N/D_3(L)$. Obeys the conjecture exactly.
4. **Polynomial images** $Q=\varphi(\F_2^m)$, $\varphi$ of degree $\rho$ (divisible by $2^{\lceil m/\rho\rceil}$ by Ax's theorem). The image lies in a flat of dimension $\binom m{\le\rho}=\mathrm{polylog}$ when $\lvert Q\rvert$ is polynomial, so it has polylog layer points. (A quadratic image containing $\Lambda_3$ would have violated 1.3; this kills it.)
5. **Quadric / bent / low-rank quadratic zero sets.** Divisibility $2^{L}$ comes with size $\approx2^{L+R}$, and the set is a union of $\approx2^R$ flats of dimension $\approx L$ (Maiorana–McFarland fibres, partial spreads, rank-$R$ decompositions). So $c\approx2^R$ and the conjecture holds.
6. **Symmetric pockets** (unions of layers of weight $\le s$): $L\le s$ (Cor 4.2.4), so $c\ge\lvert Q\rvert2^{-s}$.
7. **Products** of $k=1$ gadgets across $3$ blocks: reduce the $k=3$ question to $k=1$ (§4), where the divisible-code maximum-dimension problem (Conj 5.5 at $k=1$) is expected to hold.
8. **Hierarchical (PDT) tilings**: Props 3.1–3.2, $M\gtrsim N/\log^2n$.

**Necessary shape of a counterexample (Proved, from §§1–5).** A tiling of $\F_2^n$ minus a polynomial pocket $P\supseteq\tfrac12\Lambda_3$ by $M\le n^{2+\epsilon}$ flats must have all of:
- (a) no PDT refinement with $\mathrm{poly}(M)$ tile-leaves;
- (b) small tiles or pocket junk of high weight: the mean of $\binom{\lvert y\rvert}3$ over $y\in Q$ is $\gtrsim N/(16(1+s))\ge n^{1-\epsilon}/100$, so typical points of $Q$ have weight $\gtrsim n^{(1-\epsilon)/3}$;
- (c) a projective $2^{L-1}$-divisible code $C_Q$, $2^L\approx2\lvert P\rvert$, of length $\le(1+s)2^L$ whose Schur cube has dimension $\ge N/2$, i.e. $\gtrsim n^{1-\epsilon}/\log^3n$ times the $\mathrm{RM}(1,L)$-sum value.

I could not build anything with (b)+(c).

## Hand-back

**Main results.**
1. **Proved, Lemma 1.1 / Cor 1.2 (divisibility reduction).** Tiles of dimension $\ge L$ are invisible: $Q=P\cup(\text{tiles of dim}<L)$ has all Fourier coefficients in $2^L\Z$. Taking $2^L\approx2\lvert P\rvert$ gives $\lvert Q\rvert\le(1+s)2^L$, with $s$ the number of small tiles. If there are no small tiles, $P$ is a flat.
2. **Proved, Prop 2.1: Conj 6.5 holds at $k=1$.** $\lvert P\cap\Lambda_1\rvert\le M+\log_2\lvert P\rvert+1$ (popcount on a coordinate subcube).
   - **Proved, Prop 3.3:** it is tight up to a log, since $\F_2^n\setminus\Lambda_1$ tiles with $\le n\lceil\log_2n\rceil+1$ flats.
3. **Proved, Props 3.1–3.2: Conj 6.5 holds for every tree-like (PDT) tiling.** The bound is $\lvert P\cap\Lambda_k\rvert\le(2M-1)(\log_2\lvert P\rvert+1)D_k(\log_2\lvert P\rvert)$, sharpened to $M\gtrsim\lvert P\cap\Lambda_k\rvert/\log^{k-1}\lvert P\rvert$. At $k=3$ with a polynomial pocket this means $M\gtrsim N/\log^2n$. So a counterexample must be non-hierarchical.
4. **Proved, §4 (divisible sets):**
   - the up-set characterisation, Lemma 4.1;
   - the weight bound $\lvert Q\cap\Lambda_k\rvert\le2^{k-L}\sum_{y\in Q}\binom{\lvert y\rvert}k$. So Conj 6.5 holds when the pocket and the small tiles have low weight, and low-weight or symmetric pockets are useless;
   - the product reduction of $k=3$ to $k=1$.
   
   **Refuted:** "divisible implies a disjoint union of $L$-flats" (an 8-point example in $\F_2^6$).
5. **Proved, Theorem 5.4 (main structural result).** $\lvert P\cap\Lambda_k\rvert\le\dim C_Q^{*k}$, where $C_Q$ is a projective $2^{L-1}$-divisible binary code of length $\le(1+s)2^L$. This uses evaluation rigidity (Lemma 5.1), $\lvert Q\cap\Lambda_k\rvert\le\dim E_k(Q)$, which generalises 04 Lemma 2.1.
   - So Conj 6.5 (strong form, charging only the small tiles) follows from **Conjecture 5.5**: Schur powers of divisible codes are no larger than for sums of $\mathrm{RM}(1,L)$, $\dim C^{*k}\le(\ell/2^L)D_k(\log\ell)\,\mathrm{polylog}$.
   - This is coordinate-free and no longer mentions the layer.
   - At $k=1$ it is the known maximum-dimension problem for divisible codes. I recall Liu's conjectured bound $(e+2)\ell/2^{e+1}$, which I have **not verified**.
6. **Refuted:**
   - my own intermediate claim that trees need $\approx Nn$ tiles (retracted in §3);
   - the strengthening "per-chunk cost $\times\,n$" (refuted by Prop 3.3).
7. **Constructions (§6):** none beats $N/\mathrm{polylog}$ flats at $k=3$. These were tried: syndrome pull-backs, Minkowski pockets, polynomial images, quadric/bent sets, symmetric pockets, products, and PDTs. The necessary shape of a counterexample is (a) non-hierarchical, (b) high-weight junk, (c) a divisible code with an abnormally large Schur cube.

**Flag for routes 41/37.** No refutation of 41 Conj 4.7 or 37 Conj 6.1 was found. Everything found supports Conj 6.5.

**Best exponent.** Unchanged: this route proves no new capture bound. Conj 6.5 remains open at $k\ge2$, but it now reduces to Conj 5.5.

**Next steps.**
- (i) Check the divisible-code literature: Ward's divisibility and polarization theorems; X. Liu on the maximum dimension of binary $2^e$-divisible codes; Betsumiya–Munemasa on triply even codes. A proven $k=1$ bound settles Question 4.3.
- (ii) Try to prove Conj 5.5 via Lemma 5.3. The needed statement is that the $(L-1-k)$-th Schur power of a divisible code has codimension $\le c\,D_k\,\mathrm{polylog}$.
- (iii) Numerics (for a route allowed to compute): search small projective $2^e$-divisible codes ($e=2,3,4$, length $\le64$) for the largest $\dim C^{*2}$ and $\dim C^{*3}$ relative to $\ell/2^{e+1}$. A code that beats the $\mathrm{RM}(1)$-sum value by a growing factor would be the first real candidate against Conj 6.5.
- (iv) Settle whether $k=2$ admits $o(n^2/\mathrm{polylog})$ tilings with a polynomial pocket; by (c) this again needs a divisible code with a large Schur square.

**Needs from other routes.**
- A referee for Theorem 5.4, Lemma 5.1, Prop 3.2 and Prop 3.3.
- Someone with Bash, or a numerics route, for (iii). **Answer to the task's question: no efficient partition found; the evidence (Props 2.1, 3.1–3.3, Cor 4.2, Theorem 5.4, items 1–8) points to Conj 6.5 being true, and it now reduces to Conj 5.5.**
