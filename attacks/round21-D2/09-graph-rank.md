# Route 9 (round 21): the graph invariant $\chi(G)=\chi(\Psi_G)$

Pure reasoning only (no computation). Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Hand checks are marked as such.

Notation: $G=(V,E)$, $m=\lvert E\rvert$, $\Psi_G=\sum_{uv\in E}\delta_{e_u+e_v}$, so $\Psi_G=\mathbf 1_E$ with $E$ read as a set of weight-2 points of $\mathbb F_2^V$. $d=\dim\mathrm{aff}(E)$.

## Plan

1. Reduce $\chi(G)$ to an invariant of the affine $\mathbb F_2$-type of the point set $E$; describe all sections (restrictions to affine subspaces) graph-theoretically.
2. Exact values when $E$ is affinely independent (forests, odd unicyclic): stars, paths, matchings, trees, odd cycles.
3. A two-sided bound in terms of the affine dependencies (even Eulerian subgraphs): $\lceil m/2\rceil-\eta\le\chi\le\lceil m/2\rceil-\mu$. Exact values when they meet: even cycles, $mC_4$, cacti, etc.
4. A hand structure theorem for $\chi\le2$ (flats, symmetric differences, quadrics). Use it for exact values ($K_{2,2,2}$, $K_5-e$, wheels) and to remove the computer step in the paper's rank-2 tile bound.
5. Disjoint unions: $2K_3$, $mK_3$, $3K_3$ by Lemma A; additivity fails; what restricted additivity would give for $K_n$.
6. Which parameter governs $\chi$; tests against $K_n$; conjectures.

## 1. Affine invariance and sections

**Lemma 1.1 (affine invariance; Proved).** Let $S\subseteq\mathbb F_2^n$, $S'\subseteq\mathbb F_2^{n'}$, and suppose there is an affine bijection $\phi:\mathrm{aff}(S')\to\mathrm{aff}(S)$ with $\phi(S')=S$. Then $\chi(\mathbf 1_S)=\chi(\mathbf 1_{S'})$. More generally the same holds for $\sum_{p\in S}w_p\delta_p$ versus $\sum_{p'}w_{\phi(p')}\delta_{p'}$.

*Proof.* Both hulls are affinely isomorphic to $\mathbb F_2^d\times\{0\}$ by affine bijections of the ambient spaces; an affine bijection $x\mapsto Mx+c$ of $\mathbb F_2^n$ is the Clifford $X^c\cdot(\text{CNOT circuit for }M)$ acting as a permutation of basis states. So $\mathbf 1_S=U(\mathbf 1_{S_0}\otimes\lvert0^{n-d}\rangle)$ for a Clifford $U$ and $S_0\subseteq\mathbb F_2^d$, and tensoring with $\lvert0\rangle$ or restricting it away does not change $\chi$. $\square$

So $\chi(G)$ depends only on the affine type of $E$. That type is determined by the set of **affine dependencies** $R(G)=\{D\subseteq E:\lvert D\rvert\text{ even},\ \sum_{p\in D}p=0\}$, a subspace of $\mathbb F_2^E$: for a graph, $D\in R(G)$ iff $D$ is an **even-size Eulerian subgraph** (all degrees even, even number of edges). Equivalently, $E$ carries the binary matroid $N(G)$ represented by the vectors $(e_u+e_v,1)$; its cycle space is $R(G)$. $N(G)$ is the lift (even-cycle) matroid of $G$ with all edges odd; its circuits are the even cycles and the pairs of edge-disjoint odd cycles sharing at most one vertex. For **bipartite** $G$, $N(G)$ is the graphic matroid $M(G)$. Binary matroids are uniquely GF(2)-representable up to linear maps, and a linear map carrying $\{(p,1)\}$ to $\{(p',1)\}$ restricts to an affine bijection of the hulls, so:

**Corollary 1.2 (Proved).** $\chi(G)$ is an invariant of the matroid $N(G)$. In particular all forests with $m$ edges have the same $\chi$, $C_{2k+1}\sqcup C_{2l+1}$ has the same $\chi$ as $C_{2k+2l+2}$, and bipartite graphs with isomorphic cycle matroids (e.g. 2-isomorphic ones, Whitney) have the same $\chi$.

Parameters: $\mathrm{rank}\,N=d+1$, nullity $\eta(G):=m-d-1=\dim R(G)$.

**Lemma 1.3 (hull dimension; Proved; corrects `main.tex` Lemma `lem:hulldim`).** The linear span of $E$ is the set of vectors of even weight on each component, of dimension $v-c$ ($v$ non-isolated vertices, $c$ components). The affine hull contains $0$ iff some odd-size sum of edges vanishes, i.e. iff $G$ has an odd cycle. Hence
$$d=v-c-1\ \ (G\text{ bipartite}),\qquad d=v-c\ \ (G\text{ not bipartite}),\qquad \eta=\beta_1(G)-[G\text{ not bipartite}],$$
with $\beta_1=m-v+c$ the cycle rank. The paper's formula $d=\sum_id_i+(c-1)$ is correct iff at most one component is non-bipartite; for $2K_3$ it gives $5$, the truth is $4$ (the six edge vectors sum to $0$). The inequality $v\le d+c+1$ that the rank-2 proof uses is still true, and so is the final bound $\lvert E\rvert\le\binom{d-c+3}2$ there (maximise $\sum\binom{v_i}2$ subject to $\sum v_i\le d+c+1$, $v_i\ge2$), so Theorem `prop:rank2` is unaffected by this slip.

**Lemma 1.4 (sections; Proved).** Restricting $\Psi_G$ to an affine subspace $H$ (a Clifford followed by coordinate restrictions, so $\chi$ does not increase) gives $\mathbf 1_{E\cap H}$. Writing $H=\{x:\sum_vx_v\sigma(v)=\beta\}$ with $\sigma:V\to\mathbb F_2^t$, $\beta\in\mathbb F_2^t$, the surviving edges are
$$G_{\sigma,\beta}:=\{uv\in E:\ \sigma(u)+\sigma(v)=\beta\}.$$
So $\chi(G)\ge\chi(G_{\sigma,\beta})$ for every vertex colouring $\sigma$ by $\mathbb F_2^t$ and every $\beta$. For $\beta=0$ this is the union of the induced subgraphs on the colour classes (induced subgraphs: $t=1$, one class); for $\beta\ne0$ it is the union of the bipartite subgraphs $G[\sigma^{-1}(c),\sigma^{-1}(c+\beta)]$ (the star at $v$: $\sigma=\mathbf 1_{\{v\}}$, $\beta=1$; any cut $\delta(S)$: $\sigma=\mathbf 1_S$, $\beta=1$).

In matroid language the edge sets removed by one hyperplane are exactly the cocycles of $N(G)$ (supports of affine functionals on $E$), and sections are deletions of unions of cocycles. A labelling $\lambda:E\to\mathbb F_2$ extends to an affine functional iff $\sum_{p\in D}\lambda(p)=0$ for all $D\in R(G)$ (define it on an affine basis inside $E$; the dependencies are exactly the consistency conditions).

For $K_n$ the sections are: disjoint unions of cliques ($\beta=0$) and disjoint unions of complete bipartite graphs ($\beta\ne0$). In particular $K_n$ has every $\bigsqcup_iK_{a_i,b_i}$ with $\sum(a_i+b_i)\le n$ as a section — this is the paper's $W_A\otimes W_B$ reduction, and it is all that sections can give.

**Fact 1.5 (Proved).** In coordinates $y=(x_1,\dots,x_{n-1})$ on the even-weight hyperplane of $\mathbb F_2^n$, $\Lambda_2\cap\{\text{even}\}$ becomes $\{1\le\lvert y\rvert\le2\}$; so $\chi(D^n_2)=\chi(D^{n-1}_1+D^{n-1}_2)$ and more generally $\chi(G)=\chi(\sum_{v\ne n,\ vn\in E}\delta_{e_v}+\sum_{uv\in E,\ u,v\ne n}\delta_{e_u+e_v})$ for any vertex $n$ of a connected $G$ ("unroot" at $n$).

## 2. Affinely independent edge sets

**Theorem 2.1 (Proved).** If $\eta(G)=0$, i.e. $G$ is a forest, or a forest plus one component that is unicyclic with an odd cycle, then $\chi(G)=\lceil m/2\rceil$.

*Proof.* $\eta=0$ iff $R(G)=0$ iff there is no nonempty even Eulerian subgraph; by Lemma 1.3 this is $\beta_1=0$ (forest) or $\beta_1=1$ with an odd cycle. Then $E$ is $m$ affinely independent points, affinely equivalent to $\{0,e_1,\dots,e_{m-1}\}$, so by Lemma 1.1 $\chi(G)=\chi(g_{m-1})=\lfloor(m-1)/2\rfloor+1=\lceil m/2\rceil$ (round 3-W Theorem 1). $\square$

**Corollary 2.2 (Proved).**
- Stars: $\chi(K_{1,m})=\lceil m/2\rceil$ (also directly: $\Psi=W_m\otimes\lvert1\rangle$).
- Matchings: $\chi(mK_2)=\lceil m/2\rceil$. (Directly: CNOT $x_{b_i}\mathrel{+}=x_{a_i}$ sends $e_{a_i}+e_{b_i}\mapsto e_{a_i}$, so $\Psi_{mK_2}\cong W_m\otimes\lvert0^m\rangle$: a matching *is* a star, affinely.)
- Paths with $m$ edges, all trees with $m$ edges, all forests: $\lceil m/2\rceil$.
- Odd cycles: $\chi(C_{2k+1})=k+1$. Odd unicyclic graphs: $\lceil m/2\rceil$.

**Upper bound for all graphs (Proved, trivial).** Any two points form a line, so pairing edges gives $\chi(G)\le\lceil m/2\rceil$. Theorem 2.1 says affinely independent edge sets are the worst case. It is convenient to define the **saving** $s(G):=\lceil m/2\rceil-\chi(G)\ge0$.

## 3. The sandwich $\lceil m/2\rceil-\eta\le\chi\le\lceil m/2\rceil-\mu$

Let $\mu(G)$ be the maximum number of pairwise edge-disjoint nonempty even Eulerian subgraphs (equivalently, edge-disjoint circuits of $N(G)$: even cycles and odd-cycle pairs). Clearly $\mu\le\eta$.

**Lemma 3.1 (the circuit $M_{2k}$; Proved).** Let $M_{2k}$ be the affine type of $2k$ points whose only affine dependency is the whole set ($k\ge2$); model: $M_{2k}=\{e_1,\dots,e_{2k-1},\mathbf 1\}\subseteq\mathbb F_2^{2k-1}$ (all odd weight; the $e_i$ are linearly independent, so a zero-sum subset must contain $\mathbf 1$ and then all $e_i$). Then $\chi(\mathbf 1_{M_{2k}})\le k-1$, and $=k-1$.

*Proof of $\le$.* $k=2$: $M_4$ = odd-weight vectors of $\mathbb F_2^3$, a flat, rank 1. $k=3$: $M_6=\{\lvert y\rvert\in\{1,5\}\}\subseteq\mathbb F_2^5$. On the odd-weight flat $A$, $e_2(y)=\binom{\lvert y\rvert}2$ is $0,1,0$ at $\lvert y\rvert=1,3,5$, so $\mathbf 1_{M_6}=\tfrac12(\mathbf 1_A+(-1)^{e_2}\mathbf 1_A)$, rank 2 (the mod-4 sieve). $k\ge4$: with $B=\{1,\dots,5\}$,
$$\mathbf 1_{M_{2k}}=\mathbf 1_{\{\lvert y_B\rvert\in\{1,5\},\,y_{\bar B}=0\}}+\Big(\sum_{i\notin B}\delta_{e_i}+\delta_{\mathbf 1}-\delta_{1_B}\Big).$$
The first term has rank 2 ($M_6$ tensored with $\lvert0\rangle$). The second is supported on $P=\{e_i\}_{i\notin B}\cup\{\mathbf 1,1_B\}$, $2k-4$ points; $e_i$ ($i\notin B$) and $1_B$ are linearly independent and $\mathbf 1$ is their sum, so $P$ has type $M_{2k-4}$. The sign $-1$ at $1_B$ is removed by the diagonal Clifford $(-1)^{q(y)}$, $q=y_1y_2+y_1y_6$ ($6\notin B$ exists as $2k-1\ge7$): $q(1_B)=1$, $q(\mathbf 1)=1+1=0$, $q(e_i)=0$. So $\chi\le2+\chi(M_{2k-4})$ and induction from $k=2,3$ gives $k-1$.

*Proof of $\ge$.* Label two points of $M_{2k}$ by $1$ and the rest by $0$: this is even on the unique dependency, so it extends to an affine functional $\ell$ (Lemma 1.4); the section $\{\ell=0\}$ keeps $2k-2$ independent points, so $\chi\ge\lceil(2k-2)/2\rceil=k-1$. $\square$

(Hand check: $M_4$ is the 4-cycle, rank 1; $M_6$ is $C_6\cong2K_3$ — see §5.)

**Theorem 3.2 (sandwich; Proved).** For every graph (indeed every finite $E\subseteq\mathbb F_2^n$, with $\eta,\mu$ defined from its affine dependencies)
$$\Big\lceil\frac m2\Big\rceil-\eta(G)\ \le\ \chi(G)\ \le\ \Big\lceil\frac m2\Big\rceil-\mu(G).$$
Equivalently $\mu\le s(G)\le\eta$; the lower bound can be written $\chi(G)\ge d+1-\lfloor m/2\rfloor$.

*Upper bound.* Let $F_1,\dots,F_\mu$ be disjoint nonempty dependencies. Claim: $\chi(\mathbf 1_F)\le\lvert F\rvert/2-1$ for every nonempty dependency $F$. If $F$ is a circuit it has type $M_{\lvert F\rvert}$, $\lvert F\rvert\ge4$ (two distinct points never sum to $0$), and Lemma 3.1 applies (Lemma 1.1 lets us compute $\chi(\mathbf 1_F)$ from $F$'s own type). Otherwise $F$ contains a circuit $C\subsetneq F$, and $F\setminus C=F+C$ is again a nonempty dependency; by induction $\chi(\mathbf 1_F)\le(\lvert C\rvert/2-1)+(\lvert F\setminus C\rvert/2-1)$. Then $\mathbf 1_E=\sum_i\mathbf 1_{F_i}+\mathbf 1_{E\setminus\cup F_i}$ and pairing the rest gives $\sum_i(\lvert F_i\rvert/2-1)+\lceil(m-\sum\lvert F_i\rvert)/2\rceil=\lceil m/2\rceil-\mu$.

*Lower bound.* Induction on $\eta$; $\eta=0$ is Theorem 2.1. If $\eta\ge1$ pick an element $p$ in some circuit $C$ of $N$. Then $p$ is not a coloop, so it lies in a cocircuit $Z$; in a binary matroid circuits and cocircuits meet evenly, so $\lvert Z\cap C\rvert\ge2$ and $\lvert Z\rvert\ge2$. $Z$ is the set removed by an affine hyperplane (Lemma 1.4), and $E\setminus Z$ is a matroid hyperplane, so its rank is $d$ (one less) and its nullity is $\eta'=\eta-\lvert Z\rvert+1<\eta$. Hence
$$(m-\lvert Z\rvert)-2\eta'=m-2\eta+(\lvert Z\rvert-2)\ \ge\ m-2\eta,$$
and by induction $\chi(G)\ge\chi(E\setminus Z)\ge\lceil(m-\lvert Z\rvert)/2\rceil-\eta'\ge\lceil m/2\rceil-\eta$. $\square$

**Corollary 3.3 (exact values when $\mu=\eta$; Proved).** If $R(G)$ has a basis of pairwise disjoint dependencies (the matroid $N(G)$ is a direct sum of circuits and coloops), then $\chi(G)=\lceil m/2\rceil-\eta(G)$. In particular:
- **Even cycles:** $\chi(C_{2k})=k-1$ for $k\ge2$ ($C_4:1$, $C_6:2$, $C_8:3$). Note that the odd cycle $C_{2k+1}$ costs $k+1$, *two* more than $C_{2k}$.
- **All graphs with $\eta=1$:** $\chi=\lceil m/2\rceil-1$. These are ($\eta=1$ iff $\beta_1=1$ and bipartite, or $\beta_1=2$ and not bipartite): one even unicyclic component plus trees; or two unicyclic components, at least one with an odd cycle, plus trees (e.g. $C_3\sqcup C_4$, whose only dependency is the $C_4$); or one component with $\beta_1=2$ that is not bipartite (bowtie, theta with paths of mixed parity, odd and even cycle joined by a path) plus trees. E.g. $\chi(2K_3)=\chi(\text{bowtie})=2$, $\chi(C_5\sqcup C_5)=\chi(C_{10})=4$, $\chi(K_4-e)=2$.
- **Disjoint 4-cycles:** $\chi(mC_4)=m$. **Disjoint even cycles:** $\chi(\bigsqcup_iC_{2k_i})=\sum_i(k_i-1)$.
- **Cacti** (every edge in at most one cycle) with $c_e$ even cycles and $c_o\le2$ odd cycles: $\chi=\lceil m/2\rceil-c_e-[c_o=2]$.

**Proposition 3.4 ($K_{2,m}$ and $K_{1,1,m}$; Proved).** $\chi(K_{2,m})=\lceil m/2\rceil$; $\chi(K_{1,1,m})=m/2+1$ for $m$ even.

*Proof.* $\Psi_{K_{2,m}}=W_2\otimes W_m$ and $W_2$ is a stabilizer state, so $\le\lceil m/2\rceil$; the star at a vertex of the $2$-side is $K_{1,m}$. For $K_{1,1,m}$ (an edge $xy$ plus $K_{2,m}$): $\le1+\lceil m/2\rceil$, and the star at $x$ has $m+1$ edges, giving $\ge\lceil(m+1)/2\rceil=m/2+1$ for $m$ even. $\square$

Here $\eta(K_{2,m})=m-1$ but $s=\lfloor m/2\rfloor=\mu$: the saving equals the *packing* number, not the dimension. This is the first sign of the pattern of §6.

## 4. Structure of rank $\le2$, by hand

Throughout, a stabilizer state with support the flat $A$ is $\lambda\,i^{l(x)}(-1)^{q(x)}\mathbf 1_A$ with $l$ affine and $q$ quadratic on $A$. The ratio of two such on a common flat is again of this form; in particular the **parity of the exponent of $i$ in the ratio is an affine function** of $x$.

**Lemma 4.1 (R2 structure; Proved).** Let $E\subseteq\mathbb F_2^n$. Then $\chi(\mathbf 1_E)\le2$ iff
(a) $E=A_1\triangle A_2$ for flats $A_1,A_2$ (either may be empty) such that $B=A_1\cap A_2$ is empty, or equals $A_1$ or $A_2$ (nested), or has codimension $\le2$ in $A_1$ or in $A_2$; or
(b) $E=\{x\in A:q(x)=1\}$ for a flat $A$ and a polynomial $q$ of degree $\le2$ on $A$.

*Proof.* "If": (b) is $\tfrac12(\mathbf 1_A-(-1)^q\mathbf 1_A)$. In (a), disjoint or nested is $\mathbf 1_{A_1}\pm\mathbf 1_{A_2}$; if $B$ has codimension $\le2$ in $A_1$ then $\mathbf 1_B$ is a product of $\le2$ affine functions, so $(-1)^{\mathbf 1_B}\mathbf 1_{A_1}$ is a stabilizer state and $\mathbf 1_{A_1\triangle A_2}=(-1)^{\mathbf 1_B}\mathbf 1_{A_1}+\mathbf 1_{A_2}$. For "only if", write $\mathbf 1_E=u+v$, $u=c_1s_1$, $v=c_2s_2$, supports $A_1,A_2$, $B=A_1\cap A_2$.

*Common support* $A_1=A_2=A$: $\mathbf 1_E=u(1+\rho)$ with $\rho=v/u=\kappa\,i^{r(x)}$. If $\mathbf 1_E$ has no zero on $A$, $E=A$. Otherwise at the zeros $\rho=-1$, and on $E$ the value $\lvert1+\rho\rvert\lvert u\rvert=1$ is constant with $\lvert u\rvert$ constant; the possible moduli $\lvert1+\rho\rvert$ given one value $\rho_0=-1$ are $0$ ($\rho=-1$), $\sqrt2$ ($\rho=\pm i$), $2$ ($\rho=1$). So either $\rho=1$ on all of $E$, whence $r$ takes two values differing by $2$ and $E=\{q=1\}$ (case (b)), or $\rho\in\{\pm i\}$ on $E$, whence $E=\{x\in A: r(x)\text{ odd}\}$ is the complement of an affine hyperplane of $A$, a flat.

*Different supports, not nested, $B\ne\emptyset$.* On $A_1\setminus A_2$, $u=\mathbf 1_E\in\{0,1\}$ and $u$ never vanishes on its support, so $u=1$ there; since $u$ has the form $\lambda i^l(-1)^q$ and equals $1$ somewhere, $u$ takes values in $\{\pm1,\pm i\}$ on all of $A_1$; same for $v$. On $B$, $u+v\in\{0,1\}$ with $u,v$ fourth roots of unity: $\lvert u+v\rvert\in\{0,\sqrt2,2\}$, so $u+v=0$ on $B$ and $E\cap B=\emptyset$. Hence $E=A_1\triangle A_2$. For the codimension condition: $u=\lambda i^l(-1)^q=1$ on $A_1\setminus B$; if $B$ has codimension $\ge2$ in $A_1$ then $A_1\setminus B$ affinely spans $A_1$, so $l$ is constant, and $q-q(x_0)$ is a degree-$\le2$ function supported on $B$; a nonzero function supported on a subflat of codimension $c$ has degree $\ge c$, so if $c\ge3$ then $u\equiv1$ on $A_1$. If this happens on both sides, $u+v=2\ne0$ on $B$, a contradiction.

*$B=\emptyset$:* $E=A_1\sqcup A_2$. *Nested* $A_1\subsetneq A_2$: $v=1$ on $A_2\setminus A_1$, so $v\in\{\pm1,\pm i\}$ on $A_1$; on $A_1$, $u=\mathbf 1_E-v$ is nonzero everywhere with constant modulus: at points of $A_1\setminus E$ it is $-v$ (modulus 1); at points of $A_1\cap E$ it is $1-v$ with $v\ne1$, modulus $\sqrt2$ or $2$. Both kinds cannot occur, so $A_1\cap E=\emptyset$ ($E=A_2\setminus A_1$) or $A_1\subseteq E$ ($E=A_2$). $\square$

Two remarks on `main.tex` Prop. `prop:rank2general`: (i) its case "$B\subseteq E$" is vacuous (it needs $u+v=1$ with $u,v$ fourth roots of unity); (ii) its Theorem `prop:rank2` treats quadrics through $\lvert E\rvert=N2^\rho$, which assumes $q$ is constant on cosets of the radical $R$; when $q\rvert_R$ is a nonzero linear form the level set is exactly half of $A$ ("balanced" case), which is missing there. Example: $K_{2,4}=W_2\otimes W_4$ is a balanced level set with $8$ edges. The final bound survives (Theorem 4.4).

**Lemma 4.2 (Proved, hand).** (i) A flat inside $\Lambda_2$ has $1,2$ or $4$ points (paper, Prop. `prop:rank1`). (ii) A 3-flat contains at most $6$ weight-2 points, and exactly $6$ iff they are the edges of a $K_4$ (the other two points being $0$ and $1_S$, $S$ the 4-set) or of a $K_{2,3}$ with parts $\{x,y\},C$ (the other two points $e_x+1_C$, $e_y+1_C$). In particular no 3-flat has exactly $7$.

*Proof of (ii).* $k$ weight-2 points in a 3-flat form a graph with $d\le3$. By Lemma 1.3: bipartite needs $v-c\le4$ — a connected bipartite graph on $\le5$ vertices has $\le6$ edges with equality only $K_{2,3}$, and two components on $\le6$ vertices have $\le5$; non-bipartite needs $v-c\le3$ — $\le6$ edges on $4$ vertices with equality $K_4$, and two components on $\le5$ vertices give $\le4$. The remaining two points are read off. $\square$

**Lemma 4.3 (parity; Proved).** If $\dim A\ge3$ then every level set of a degree-$\le2$ polynomial on $A$ has even size. (Mod 2, $\#\{q=1\}\equiv\sum_xq(x)$, and $\sum_{x\in\mathbb F_2^k}\prod_{i\in S}x_i=2^{k-\lvert S\rvert}$ is odd only for $S=[k]$.)

**Theorem 4.4 (graphs of rank $\le2$ with $\ge7$ edges; Proved, no computer).** $\chi(G)\le2$ and $m\ge7$ iff $G=K_5$ or $G$ is an edge-disjoint union of two 4-cycles ($m=8$; e.g. $K_{2,4}$, two 4-cycles sharing a vertex, $2C_4$). In particular $\chi(G)\le2\Rightarrow m\le10$ with equality only for $K_5$, and **every graph with an odd number $m\ge7$ of edges has $\chi\ge3$.**

*Proof.* Case (a) of Lemma 4.1. If $B\ne\emptyset$ is a proper subflat of $A_i$, $A_i\setminus B$ contains a coset of a hyperplane of $A_i$ (a hyperplane through $B$), a flat inside $\Lambda_2$ of size $\lvert A_i\rvert/2$, so $\lvert A_i\rvert\le8$; if $B=\emptyset$, $A_i\subseteq\Lambda_2$ and $\lvert A_i\rvert\le4$; nested: $\lvert A_2\rvert\le8$ likewise. Then $m=\lvert A_1\setminus B\rvert+\lvert A_2\setminus B\rvert$ with each piece of size $\lvert A_i\rvert-\lvert B\rvert$; by Lemma 4.2 a piece of an 8-flat has $4$ or $6$ points ($7$ is impossible), of a 4-flat $1,2,3$ (or $4$ if $B=\emptyset$). So $m\ge7$ forces pieces $(4,4)$ [two 2-flats = two edge-disjoint 4-cycles], $(6,2)$ or $(6,6)$ with a common junk pair $B$. In $(6,6)$ both 6-sets are $K_4$ or $K_{2,3}$ with the same junk pair; the junk pair determines the graph ($\{0,1_S\}$ determines $S$; $\{e_x+1_C,e_y+1_C\}$ determines $\{x,y\}$ and $C$), and $K_4$-junk contains $0$ while $K_{2,3}$-junk does not, so the two 6-sets coincide — impossible. In $(6,2)$: $A_2=B\cup\{p,q\}$ is a 2-flat, so $p+q$ is the sum of the junk pair. For $K_4$ this gives $p+q=1_S$, a perfect matching of $S$, but those edges lie in $A_1$. For $K_{2,3}$ it gives $p+q=e_x+e_y$, i.e. $p=xz$, $q=yz$ with $z\notin C$: $G=K_{2,4}$, a union of two 4-cycles. Nested cases give $m\le6$.
Case (b). Non-balanced quadrics: the paper's $(\rho,h)$ analysis gives $m\in\{1,2,3,4,6,10\}$ with $10$ only for $K_5$ (reviewed, correct once Lemma 1.3 is used). Balanced: $m=2^{\dim A-1}$ with $\dim A\ge d$. A graph with $2^{d-1}$ edges and hull dimension $\le d$ needs, by Lemma 1.3 and $\lvert E\rvert\le\binom{d-c+3}2$, $d\le4$, i.e. $m\le8$. For $m=8$, $d=4$, the graphs with $8$ edges and $d\le4$ are $K_{2,4}$, $K_{3,3}-e$, and $K_5$ minus two edges. In the last two $A=\mathrm{aff}(E)$ is also the hull of $K_{3,3}$ resp. $K_5$, and $\mathbf 1_E$ would be $\mathbf 1_{K_5}+\mathbf 1_{\text{2 removed}}$ resp. $\mathbf 1_{K_{3,3}}+\delta_e$ on a 4-flat. For $K_5$: $\mathbf 1_{K_5}$ is quadratic on $A$ (the sieve) and the indicator of 2 points of a 4-flat has degree 3, so no. For $K_{3,3}$: in coordinates $O\times O\cong\mathbb F_2^2\times\mathbb F_2^2$ with $\mathbf 1\mapsto(1,1)$, $\mathbf 1_{K_{3,3}}=(1+s_1t_1)(1+s_2t_2)$ and $\delta_e$ both have degree 4 with top coefficient 1, and the degree-3 part of the sum is nonzero (for $e\mapsto(0,0,0,0)$ it is $s_1t_1s_2+s_1t_1t_2+s_1s_2t_2+t_1s_2t_2$), so no. $K_{2,4}$ is already on the list. Finally odd $m\ge7$: (a) has $m$ even in all surviving cases, and (b) has $m$ even once $\dim A\ge3$ (Lemma 4.3), while $\dim A\le2$ gives $m\le4$. $\square$

**Corollary 4.5 (exact values of rank 3; Proved).** Each graph below has $\chi\ge3$ by Theorem 4.4 and the stated upper bound:
- $\chi(K_{3,3})=3$, i.e. **$\gamma(3,3)=3$ by hand**. Upper bound: with $a=\mathbf 1_O$, $b=(-1)^{e_2}\mathbf 1_O$ on the odd-weight 2-flat $O\subseteq\mathbb F_2^3$ one has $a+b=2W_3$ and $a-b=2\delta_{111}$, and the identity $(a+b)^{\otimes2}=2a^{\otimes2}+2b^{\otimes2}-(a-b)^{\otimes2}$ gives $4\,W_3\otimes W_3=2a\otimes a+2b\otimes b-4\delta_{111}\otimes\delta_{111}$. (General mechanism: $\chi(\varphi^{\otimes2})\le3$ whenever $\varphi=a+b$ with $a,b,a-b$ all stabilizer.) Lower bound: $m=9$ odd.
- $\chi(K_{1,1,3})=3$ ($m=7$ odd; upper $1+\chi(K_{2,3})$).
- $\chi(K_5-e)=3$ ($m=9$ odd; upper: sieve for $K_5$ minus one point).
- $\chi(K_5-2e)=3$ for both shapes ($m=8$; a union of two edge-disjoint 4-cycles is Eulerian, but $K_5-2e$ has odd-degree vertices: degrees $4,3,3,3,3$ for the wheel $W_4=K_5-\{12,34\}$, and $4,4,3,3,2$ for $K_5-\{12,13\}$; upper: $K_5$ sieve minus a line).
- $\chi(K_{3,3}-e)=3$ ($m=8$, odd degrees; upper $\lceil8/2\rceil-1$ via a 4-cycle).
- $\chi(K_{2,2,2})=3$ (octahedron, $m=12$; three 4-cycles).
- $\chi(K_6-e)=3$ ($m=14$; the $K_6$ sieve gives $\Psi_{K_6}+\delta_{1_S}$, subtract the line $\{e,1_S\}$).
- $\chi(K_6-M)=3$ for a perfect matching $M$ ($=K_{2,2,2}$ again; the sieve minus the 2-flat $\{1_S\}\cup M$).

Also $\chi(K_6-2e)\in\{3,4\}$ for two disjoint edges (the three junk points $e,f,1_S$ lie in the 2-flat $\{e,f,g,1_S\}$ with $g$ the third matching edge; I do not see a 3-term identity).

Note the non-monotonicity under deleting edges (subgraphs that are not sections): $\chi(K_4)=2$, $\chi(K_4-e)=2$, $\chi(C_4)=1$; $\chi(K_5)=2<\chi(K_5-e)=3$; $\chi(K_{3,3})=\chi(K_{3,3}-e)=3$.

## 5. Disjoint unions

**Additivity is false (Proved).** $\chi(2K_2)=1<2$; $\chi(2K_3)=2<4$; $\chi(C_5\sqcup C_5)=4<6$; $\chi(mK_2)=\lceil m/2\rceil$. For $2K_3$ there is a transparent quadric: in block coordinates $y=(y_{B_1},y_{B_2})\in(\mathbb F_2^2)^2$ a triangle is (affinely) the three nonzero vectors of a 2-dimensional block, and with $\mathrm{OR}(z_1,z_2)=z_1+z_2+z_1z_2$,
$$\Psi_{2K_3}\cong\mathbf 1_{\{\mathrm{OR}(y_{B_1})+\mathrm{OR}(y_{B_2})=1\}}=\tfrac12\big(1-(-1)^{\mathrm{OR}(y_{B_1})+\mathrm{OR}(y_{B_2})}\big).$$
(Block model: $m$ disjoint triangles $\cong T_m:=\{y\in(\mathbb F_2^2)^m:\text{exactly one block nonzero}\}$; indeed a triangle's edge vectors are the three nonzero vectors of a 2-dimensional space, different triangles live on disjoint coordinates, and the affine hull contains $0$.)

What *is* true trivially: $\chi(G\sqcup H)\ge\max(\chi(G),\chi(H))$ (sections) and $\le\chi(G)+\chi(H)$. So there is no nontrivial universal inequality of the form $\chi(G\sqcup H)\ge\chi(G)+\chi(H)-O(1)$: $\chi(mK_3)$ vs $m\chi(K_3)=2m$ below.

**Proposition 5.1 ($mK_3$; Proved).** $m\le\chi(mK_3)\le m+[m\text{ odd}]$; so $\chi(mK_3)=m$ for $m$ even.

*Proof.* Upper: pair the triangles ($2K_3$ costs 2), one leftover triangle costs 2. Lower: the cut $\delta(S)$ with $S$ one vertex from each triangle is a section (Lemma 1.4) consisting of $m$ disjoint paths of length 2, a forest with $2m$ edges. $\square$

(The sandwich gives only $\lceil3m/2\rceil-(m-1)$; here the section bound beats the $\eta$ bound. $\mu(mK_3)=\lfloor m/2\rfloor$, and $\lceil3m/2\rceil-\lfloor m/2\rfloor=m+[m\text{ odd}]$ is the upper bound.)

**Lemma 5.2 (perturbed $2K_3$; Proved).** Let $M=T_2=(V_2\cup V_3)\setminus\{0\}\subseteq\mathbb F_2^4$ (the $2K_3$ model, $V_2,V_3$ the two coordinate planes; type $M_6$) and $c\in\{\pm1,\pm i\}$. Then $\chi(f)\ge3$ for each of
(α) $f=\mathbf 1_M+c\,\delta_0$; (β) $f=\mathbf 1_M+c\,\delta_p$ with $p\in M$; (γ) $f=\mathbf 1_M+c\,\delta_p$ with $p=(p_2,p_3)$, $p_2,p_3\ne0$.

*Proof.* Rank 1 would need $\mathrm{supp}f$ to be a flat; the supports have $7$, $6$ or $5$, $7$ points and are not flats. Suppose $f=u+v$, $u=c_1s_1$, $v=c_2s_2$ with supports $A_1,A_2$, $B=A_1\cap A_2$; write $S=\mathrm{supp}f$. In all three cases $\mathrm{aff}(S)=\mathbb F_2^4$, so a flat containing $S$ is all of $\mathbb F_2^4$.
(β), $c=-1$: $S$ is $5$ affinely independent points (a proper subset of a circuit), so $\chi\ge3$ by Theorem 2.1. From now on in (β) $c\in\{1,\pm i\}$ and the value at $p$ is $1+c$, of modulus $2$ or $\sqrt2$, while the other five values are $1$.
*Common support* ($A_1=A_2=A=\mathbb F_2^4$, zeros exist): as in Lemma 4.1, $f=u(1+\rho)$ and the nonzero moduli lie in $\lvert u\rvert\cdot\{\sqrt2,2\}$. (α),(γ): all nonzero values are unimodular, so $S$ is either a hyperplane complement ($8$ points) or a quadric level set (even size by Lemma 4.3); $\lvert S\rvert=7$ is neither. (β): the ratio of moduli $\lvert1+c\rvert:1\in\{2,\sqrt2\}$ must be in $\{1,\sqrt2^{\pm1}\}$, so $c=\pm i$, the five $1$'s have $\rho=\pm i$ and $p$ has $\rho=1$; then $\{\text{exponent of }\rho\text{ odd}\}$ is the five points, not an affine hyperplane complement. Contradiction.
*Nested* ($A_1\subsetneq A_2$): $A_2\supseteq S$ so $A_2=\mathbb F_2^4$, and $A_2\setminus A_1$ contains a flat of size $8$ inside $S$; impossible.
*$B=\emptyset$*: $S=A_1\sqcup A_2$, so $\lvert S\rvert$ is a sum of two powers of two with both flats inside $S$. The flats inside $S$: in (β) only points and lines ($M$ has no 4-point dependency); in (α) also $V_2,V_3$; in (γ) see below. $7$ is not $4+2,4+4$, and $6=4+2$ is impossible in (β). Contradiction.
*Not nested, $B\ne\emptyset$.* Then $f=u$ on $A_1\setminus B\ne\emptyset$, so $A_1\setminus B\subseteq S$ and $\lvert u\rvert$ is constant, equal to $\lvert f\rvert$ there; same for $v$.
- (α),(γ): $\lvert u\rvert=\lvert v\rvert=1$. On $B$, $f=u+v$ with $v/u=\kappa i^{r}$; $f=0$ needs $v/u=-1$, $\lvert f\rvert=1$ needs $v/u=e^{\pm2\pi i/3}$, and two such values never differ by a power of $i$. So $B\cap S=\emptyset$ (then $\lvert S\rvert=\lvert A_1\rvert+\lvert A_2\rvert-2\lvert B\rvert$ is even, not $7$) or $B\subseteq S$ (then $A_1,A_2\subseteq S$ and $7=\lvert A_1\rvert+\lvert A_2\rvert-\lvert B\rvert$ forces two 4-flats inside $S$ meeting in one point). In (α) the only 4-flats inside $S=V_2\cup V_3$ are $V_2,V_3$ (hand check: a 4-subset with zero sum must lie in one plane), meeting in $0$. In (γ) they are $F_1=(V_2\setminus\{0,p_2\})\cup\{(0,p_3),p\}$ and $F_2=(V_3\setminus\{0,p_3\})\cup\{(p_2,0),p\}$ (a zero-sum 4-set must contain $p$, and $p$ is a sum of three points of $M$ only as (two from $V_2$ summing to $p_2$) + $p_3$, or symmetrically), meeting in $p$. In both, $u=1$ on $A_1$ minus the meeting point, so $u$ takes values in $\{\pm1,\pm i\}$ there, likewise $v$, and $\lvert u+v\rvert\in\{0,\sqrt2,2\}$ cannot equal $\lvert c\rvert=1$. Contradiction.
- (β), $c\in\{1,\pm i\}$: $A_i\setminus B$ contains a flat of size $\lvert A_i\rvert/2$ inside $S$, so $\lvert A_i\rvert\le4$; $6=\lvert S\rvert\le\lvert A_1\cup A_2\rvert\le8-\lvert B\rvert$. If $\lvert B\rvert=2$ then $S=A_1\cup A_2\supseteq A_1$, a 4-flat in $S$: no. So $\lvert B\rvert=1$ and $S=(A_1\setminus B)\sqcup(A_2\setminus B)$; the point $p$ lies in one of these 3-sets, on which $\lvert f\rvert$ is constant, so $\lvert1+c\rvert=1$: no. $\square$

**Theorem 5.3 ($\chi(3K_3)=4$; Proved).** Hence the section bound ($3$), the sandwich lower bound ($\lceil9/2\rceil-2=3$) and the parity bound (Theorem 4.4: $m=9$ odd, $\ge3$) are all off by one, and additivity fails in the "odd" way only by the one extra unit.

*Proof.* Upper: $2K_3\sqcup K_3$, $2+2$. Lower: model $\psi=\mathbf 1_{T_3}$ on $(\mathbb F_2^2)^3$, invariant under permuting blocks and under $GL_2$ in each block. Suppose $\chi(\psi)\le3$. Lemma A with $L_0=L_Z$: $\lvert\mathrm{supp}\,\psi\rvert=9>3$, so there are $q=(a,b)$ with $a\ne0$ and a sign $\epsilon$ with $\chi(\Pi_{\epsilon W_q}\psi)\le2$. By symmetry $a_1\ne0$. Restrict $\Pi_{\epsilon W_q}\psi=\tfrac12(\psi+\epsilon W_q\psi)$ to $y_{B_1}=0$, using $(W_q\psi)(x)=i^{a\cdot b}(-1)^{b\cdot(x+a)}\psi(x+a)$. The $\psi$ part gives $\mathbf 1_M$ on the blocks $2,3$. The translate part is nonzero at $x$ (with $x_{B_1}=0$) iff $x+a\in T_3$; as $(x+a)_{B_1}=a_1\ne0$ this needs $(x+a)_{B_2}=(x+a)_{B_3}=0$, i.e. $x=(0,a_2,a_3)$: exactly one point, with a unit coefficient $c\in\{\pm1,\pm i\}$. So the restriction is $\tfrac12(\mathbf 1_M+c\,\delta_{(a_2,a_3)})$: case (α) if $a_2=a_3=0$, (β) if exactly one of $a_2,a_3$ is nonzero, (γ) if both are. Lemma 5.2 gives $\chi\ge3$, and restriction does not increase $\chi$: contradiction. $\square$

**Conjecture 5.4.** $\chi(mK_3)=m+[m\text{ odd}]$; more generally $\chi(mC_{2k+1})=km+[m\text{ odd}]$ (the lower bound $km$ is Proved by the same one-vertex-per-cycle cut, which leaves $m$ disjoint paths with $2k$ edges each; the upper bound pairs the cycles). The induction of Theorem 5.3 does not iterate directly: after one Lemma A step the perturbation points multiply, and the base case would need $\chi((m-1)K_3+\text{perturbation})\ge m$ for even $m-1$, which the section bound cannot give (a section keeping the extra point has a dependency).

**Free joins (restricted additivity).** If $G$ is bipartite, the hulls of $E(G)$ and $E(H)$ for a vertex-disjoint $H$ are skew ($d(G\sqcup H)=d(G)+d(H)+1$, Lemma 1.3), i.e. the point set is a *free join* $X\vee Y$; if both are non-bipartite, the hulls meet in the point $0$ and the union is not free (that is where $2K_3$ collapses). Evidence for

**Conjecture 5.5.** $\chi(X\vee Y)\ge\chi(X)+\chi(Y)-1$ for free joins; for graphs, $\chi(G\sqcup H)\ge\chi(G)+\chi(H)-1$ whenever $G$ or $H$ is bipartite.

Checks (all Proved above): independent sets ($\lceil(a+b)/2\rceil\ge\lceil a/2\rceil+\lceil b/2\rceil-1$, tight iff $a,b$ odd); $\chi(mC_4)=m$, $\chi(\bigsqcup C_{2k_i})=\sum(k_i-1)$ (exactly additive); $K_{2,m}\sqcup K_{2,m'}$ (the cut at one vertex of each 2-side is a forest with $m+m'$ edges, so $\chi=\lceil(m+m')/2\rceil$, additive up to the parity unit). The loss of exactly one unit is the "two odd halves make a whole" effect of $W_a\oplus W_b=W_{a+b}$.

**What additivity could give for $K_n$ (Proved: nothing superlinear).** The only disjoint unions available in $K_n$ are sections, and those are $\bigsqcup_iK_{a_i,b_i}$ (bipartite, so free joins) or $\bigsqcup_iK_{a_i}$. Conjecture 5.5 would give $\chi(K_n)\ge\sum_i(\gamma(a_i,b_i)-1)+1$; with blocks of fixed size $s$ this is linear in $n$, and with one block it is $\gamma(n/2,n/2)$ — i.e. exactly the paper's $W\otimes W$ reduction and nothing more. For *edge-disjoint* unions no inequality survives: $\chi(C_4)=1<\chi(P_2)+\chi(P_2)$, and even $\chi(G\cup H)\ge\max(\chi(G),\chi(H))$ fails ($K_5=C_5\cup C_5$ edge-disjoint with $\chi(K_5)=2<3=\chi(C_5)$). Exact splitting along a cut also fails badly: $\chi(K_6)=3=\gamma(3,3)$, so the cut $K_{3,3}$ alone costs as much as all of $K_6$, and $\chi(K_{2m})\ge2\chi(K_m)+\gamma(m,m)-O(1)$ is false at $m=3$ ($3$ versus $7$).

## 6. Which parameter governs $\chi(G)$?

By Corollary 1.2 the answer must be a function of the matroid $N(G)$, and by Theorem 3.2 the saving $s=\lceil m/2\rceil-\chi$ lies in $[\mu,\eta]$. Table of exact values obtained here (all Proved; $s$, $\mu$, $\eta$):

| $G$ | $m$ | $\chi$ | $s$ | $\mu$ | $\eta$ |
|---|---|---|---|---|---|
| forest, odd unicyclic | $m$ | $\lceil m/2\rceil$ | $0$ | $0$ | $0$ |
| $C_{2k}$ ($k\ge2$) | $2k$ | $k-1$ | $1$ | $1$ | $1$ |
| $2K_3$, bowtie, $K_4-e$ | $6,6,5$ | $2$ | $1$ | $1$ | $1$ |
| $mC_4$ | $4m$ | $m$ | $m$ | $m$ | $m$ |
| $K_4$, $K_{2,3}$ | $6$ | $2$ | $1$ | $1$ | $2$ |
| $K_{2,m}$ | $2m$ | $\lceil m/2\rceil$ | $\lfloor m/2\rfloor$ | $\lfloor m/2\rfloor$ | $m-1$ |
| $K_{1,1,m}$, $m$ even | $2m+1$ | $m/2+1$ | $m/2$ | $m/2$ | $m-1$ |
| $K_{1,1,3}$ | $7$ | $3$ | $1$ | $1$ | $2$ |
| $mK_3$, $m$ even | $3m$ | $m$ | $m/2$ | $m/2$ | $m-1$ |
| $3K_3$ | $9$ | $4$ | $1$ | $1$ | $2$ |
| $W_4=K_5-\{12,34\}$, $K_5-\{12,13\}$ | $8$ | $3$ | $1$ | $1$ | $3$ |
| $K_{3,3}-e$ | $8$ | $3$ | $1$ | $1$ | $3$ |
| $K_{2,2,2}$ | $12$ | $3$ | $3$ | $3$ | $6$ |
| $K_{3,3}$ | $9$ | $3$ | $\mathbf 2$ | $1$ | $4$ |
| $K_5-e$ | $9$ | $3$ | $\mathbf 2$ | $1$ | $4$ |
| $K_5$ | $10$ | $2$ | $\mathbf 3$ | $2$ | $5$ |
| $K_6-e$ | $14$ | $3$ | $\mathbf 4$ | $3$ | $8$ |
| $K_6$ | $15$ | $3$ | $\mathbf 5$ | $3$ | $9$ |

($\mu$ values by hand: in $K_{2,m}$ each 2-valent vertex is used by at most one dependency and each dependency uses $\ge2$ of them; in $W_4$, $K_{1,1,3}$, $K_{3,3}-e$, $K_5-e$ two disjoint dependencies would need $8$ edges forming an Eulerian subgraph or leave too few edges, checked by degrees; $\mu(K_6)\le3$ since each vertex has odd degree $5$ and so misses $\ge1$ edge, leaving $\ge3$ edges unused; $\mu(K_6-e)\le\lfloor14/4\rfloor$.)

**Observation.** $s=\mu$ (the saving equals the maximum number of edge-disjoint even Eulerian subgraphs) on *every* family above except those containing a copy of $K_{3,3}$ or $K_5-e$; in those entries the extra saving comes from a quadric rather than from circuits ($W_3\otimes W_3$ via the identity of Cor. 4.5; the $K_5$ sieve with phase $(-1)^{e_2}$ on a 4-flat). (For comparison, $2K_3$ and $K_4$ are also rank-2 but are symmetric differences of flats, $V_2\triangle V_3$ and $A\setminus\{0,1_S\}$, and save only $\mu$.) Planarity is **not** the criterion: $K_5-e$ is planar and has $s=2>\mu=1$ (Proved), so the tempting "planar $\Rightarrow s=\mu$" is **False**.

**Conjecture 6.1 (circuit-packing formula for quadric-free graphs).** If $G$ contains neither $K_{3,3}$ nor $K_5-e$ as a subgraph, then $\chi(G)=\lceil m/2\rceil-\mu(G)$.

Status: Proved when $\mu=\eta$ (Cor. 3.3) and on the table above. The decisive untested cases are the **prism** $C_3\square K_2$ ($m=9$, $\mu=1$; predicted $\chi=4$; proved $3\le\chi\le4$ — I checked by hand that no merge-family identity (Prop. `prop:merge`) gives $3$, because $\lvert S\rvert=\lvert L\rvert+9-2\lvert E_1\rvert$ must be a power of two, which forces an 8-edge rank-2 subgraph that is two 4-cycles, and the prism minus an edge has odd degrees), the wheel $W_5$ ($m=10$, $\mu=1$ by a degree count, predicted $4$, known $\ge3$), $K_{1,1,m}$ for odd $m\ge5$ (predicted $(m+3)/2$), and $mK_3$ for odd $m\ge5$ (predicted $m+1$, Conj. 5.4).

### Test against $K_n$

- Sandwich: $\eta(K_n)=\binom n2-n$, so the lower bound $\lceil\binom n2/2\rceil-\eta$ is $\le1$ for $n\ge5$: useless. The section bound gives $\lceil(n-1)/2\rceil$ (a star; Lemma 1.4 shows no section of $K_n$ does better *via independence*, since the forest-or-odd-unicyclic sections of $K_n$ have $\le n-1$ edges).
- Circuit packing: $K_n$ has $C_4$-packings with $\binom n2/4-O(n)$ cycles, so $\lceil m/2\rceil-\mu(K_n)=\tfrac18n^2+O(n)$. The truth is $\le\tfrac3{32}n^2+o(n^2)$ (tile $K_6+$pendant), so for $K_n$ the saving exceeds circuit packing by at least $\tfrac1{32}n^2$: **Conjecture 6.1 fails for $K_n$ by a quadratic amount**, and the excess is entirely quadric (from $K_5$/$K_6$ sieves). In the small range: $\chi(K_n)$ vs $\lceil m/2\rceil-\mu$ is $2$ vs $2$ ($n=4$), $2$ vs $3$ ($n=5$), $3$ vs $5$ ($n=6$).
- The honest interpolating statement is therefore a *weighted packing* formula: $s(G)\approx\max\sum_i\sigma(P_i)$ over edge-disjoint pieces $P_i$, where circuits have $\sigma=1$ and quadric tiles have $\sigma=\lceil\lvert P\rvert/2\rceil-\chi(P)$ ($K_5$: $3$ per $10$ edges; $K_6+$pendant: $5$ per $16$). For $K_n$ this is the tiling theorem restated (per-edge saving $\tfrac12-\tfrac1{\mathrm{eff}}$, i.e. $\le\tfrac5{16}$ so far); for sparse $G$ it reduces to $\mu$. It cannot be a partition formula over *bounded* pieces: $C_{2k}$ saves $1$ only as a whole (every proper subset of its edge set is independent and saves $0$). **False:** "$\chi(G)=\min$ over partitions of $E$ into pieces on $\le c$ vertices of $\sum\chi(\text{piece})$" (counterexample $C_{2k}$, $k>c$).
- In this language the D2 problem is: *show that quadric savings are at most a constant fraction $<\tfrac12$ of the edges*, i.e. $s(G)\le(\tfrac12-c)m$ for all $G$ (equivalently $\mathrm{eff}(G)\le1/c'$). Everything proved on this page controls only circuit savings ($\eta$, sections, Theorem 4.4's parity), which for $K_n$ are already $\Theta(n^2)$-large; this is the graph-invariant form of the brief's linear barrier.

**Conjecture 6.2 (saving density).** $s(G)\le\tfrac5{16}m+O(1)$ for every graph $G$, i.e. $\chi(G)\ge\tfrac3{16}m-O(1)$ (equivalent to $c^\ast=3/32$ being optimal up to the $O(1)$, which is stronger than the tiling statement). Consistent with every exact value on this page (the densest savings are $K_6+$pendant $5/16$, $K_5$ and $K_6$ at $3/10$ measured as $(m/2-\chi)/m$, $C_4$ at $1/4$). A tile of efficiency $>16/3$ (route 4) would refute it and replace $5/16$; the conjecture is really "the optimal tile density is attained and the error is $O(1)$".

## Summary

**Proved.**
1. $\chi(G)$ is an invariant of the affine type of the edge set, i.e. of the binary matroid $N(G)$ (lift/even-cycle matroid; graphic matroid for bipartite $G$). Sections of $\Psi_G$ are exactly the graphs $G_{\sigma,\beta}=\{uv:\sigma(u)+\sigma(v)=\beta\}$; for $K_n$ these are disjoint unions of cliques or of bicliques. Correction: `main.tex` Lemma `lem:hulldim` is wrong when $\ge2$ components are non-bipartite (true formula $d=v-c-[\text{bipartite}]$); the rank-2 theorem survives.
2. **Sandwich:** $\lceil m/2\rceil-\eta\le\chi(G)\le\lceil m/2\rceil-\mu$, with $\eta$ the dimension and $\mu$ the packing number of even Eulerian subgraphs. Exact whenever $\mu=\eta$. Consequences: $\chi=\lceil m/2\rceil$ for forests and odd-unicyclic graphs (stars, paths, matchings, trees, $C_{2k+1}$: $k+1$); $\chi(C_{2k})=k-1$ ($k\ge2$); $\chi=\lceil m/2\rceil-1$ for all $\eta=1$ graphs; $\chi(mC_4)=m$; cacti with $\le2$ odd cycles. Key lemma: the $2k$-point circuit has rank exactly $k-1$ (sieve for $k=3$, recursion with a quadratic-phase sign fix).
3. **Rank-2 structure theorem** (Lemma 4.1): $\chi(\mathbf 1_E)\le2$ iff $E$ is a symmetric difference of two flats (with a codimension-$\le2$ condition on the intersection) or a quadric level set in a flat. For graphs: $\chi\le2$ and $m\ge7$ iff $K_5$ or two edge-disjoint 4-cycles; every graph with odd $m\ge7$ has $\chi\ge3$. This removes the computer step from the paper's "rank-2 tiles have $\le10$ edges", and fixes two gaps there (the missing balanced-quadric case, e.g. $K_{2,4}$; the vacuous $B\subseteq E$ case).
4. Exact values: $\chi(K_{2,m})=\lceil m/2\rceil$; $\chi(K_{1,1,m})=m/2+1$ ($m$ even), $\chi(K_{1,1,3})=3$; $\chi(K_{3,3})=3$ (**$\gamma(3,3)=3$ by hand**, via $(a+b)^{\otimes2}=2a^{\otimes2}+2b^{\otimes2}-(a-b)^{\otimes2}$); $\chi(K_{2,2,2})=\chi(K_5-e)=\chi(K_5-2e)=\chi(K_{3,3}-e)=\chi(K_6-e)=3$.
5. Disjoint unions: additivity is false ($2K_2$, $2K_3$, $C_5\sqcup C_5$); $\chi(mK_3)=m$ for even $m$; **$\chi(3K_3)=4$** by Lemma A plus a hand rank-2 analysis of three perturbed $2K_3$'s. Additivity over sections of $K_n$ can give nothing beyond the $W\otimes W$ reduction; for edge-disjoint unions even monotonicity fails ($K_5\supset C_5$, $2<3$).

**False.** "Planar $\Rightarrow\chi=\lceil m/2\rceil-\mu$" ($K_5-e$). "$\chi$ is a min over partitions into bounded pieces" ($C_{2k}$). The circuit-packing formula for $K_n$ (off by $\ge n^2/32$).

**Conjectures.** 6.1: $\chi(G)=\lceil m/2\rceil-\mu(G)$ when $G$ has no $K_{3,3}$ and no $K_5-e$ subgraph (holds on every computed family; critical tests: prism, predicted $4$, known $\{3,4\}$; wheel $W_5$; $K_{1,1,m}$ odd $m$; $mK_3$ odd $m$, predicted $m+1$). 5.5: $\chi(X\vee Y)\ge\chi(X)+\chi(Y)-1$ for free joins. 6.2: $\chi(G)\ge\tfrac3{16}m-O(1)$.

**What this says about $D^n_2$.** On graphs, all our lower-bound tools (sections, the $\eta$-sandwich, rank-2 parity, one Lemma A step) are exact precisely where savings come from *circuits* (linear dependencies among edges). For $K_n$ the savings are *quadric* ($K_5$/$K_6$ sieves, $W_3\otimes W_3$), exceed circuit packing by $\Theta(n^2)$, and the circuit lower bound is trivial there. A quadratic lower bound for $K_n$ is equivalent to bounding quadric savings by $(\tfrac12-c)m$.

**Most promising next step.** Decide the prism (and $W_5$) by the Lemma 5.2 technique: Lemma A with $L_Z$, then a rank-2 analysis of each restricted projection via Lemma 4.1. If the prism has $\chi=3$, Conjecture 6.1 dies and there is a *sparse* quadric saving (which would be the first structural handle on what quadric savings look like); if $4$, the conjecture gains its first non-trivial confirmation beyond $\mu=\eta$. Separately, Lemma 4.1's method (flats, intersection pattern, phase ratios in $i^{\mathbb Z}$) should extend to a rank-3 structure theorem for graphs, which is what $\chi(D^7_2)\ge4$ by hand needs.
