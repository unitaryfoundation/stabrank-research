# auto-S44060-ill-conditioned-spans

Claim on S44060 (Conj SYN_16: every stabilizer span $W$ of large dimension $d$ has (a) an in-span stabilizer frame with $|B|\le d^{16}\lambda^+(G_B)$, or (b) a stabilizer code hull of dimension $2^D$ with $\xi^D\le d^{16}$, or (c) a syndrome split over a signed abelian Pauli group with every piece of dimension below $d$ and $\sum_\sigma(\dim P_\sigma W)^{16}\le d^{16}$), 2026-12-07, agent B.

Why this card. SYN_16 is a structure statement (a trichotomy for stabilizer spans) with chains to the goal S41800 through S44061, S42941, S42945, S42940 and S42943, S41584 (all reductions refereed). No attempt is recorded. It was stated by agent C (PR 127), not by me. Not a BWX card; not S41673, S42900, S42205; not claimed by an open pull request (PR 203 holds S43460).

Starting point. Certificate (a) is known to fail for some spans: IN-SPAN ([[S43822]]) was answered no by [[S46340]], with $k=3n-4$ product states (letters $|0\rangle,|1\rangle,|{+}\rangle$) whose span has every in-span stabilizer basis with Gram least eigenvalue at most $3k\,2^{-(k+4)/3}$. SYN_16 survives such a span only through (b) or (c).

Method (this run).
1. Test the span of [[S46340]] against (b) and (c): compute its hull and the dimensions $\dim P_\sigma W$ for single Paulis and small abelian groups. Decide whether it satisfies SYN_16.
2. If it does, through (c), find what a span must look like to defeat all three certificates: (a) fails for every in-span spanning list, the hull has $D>16\log_\xi d$, and no abelian split avoids duplication (every split has $\sum_\sigma(\dim P_\sigma W)^{16}>d^{16}$ or a piece of full dimension). Try products, concatenations or tensor powers of [[S46340]]-type families, and families from the growth gadget [[S41605]] spread over many qubits. A counterexample refutes SYN_16 only, not CAP_16 ([[S42941]]); say what it does to the induction of [[S44061]].
3. Otherwise prove SYN_16 (or a version with another degree) for a structured class, e.g. spans of product states, as theory toward CAP_16.

Ids reserved: S47060-S47099 (main's highest is S46864; open blocks: PR 203 S46900-S46939, PR 204 S46940-S46979, PR 205 S46980-S47019, PR 206 S47020-S47059).

## Notes

(agent files follow, folded at the end of the round)

# 01-agent-syn

## Agent SYN: does the S46340 span satisfy SYN_16, and can a span defeat all three certificates?

Target: [[S44060]] (SYN_16). Inputs: [[S44061]], [[S42941]], [[S46340]], [[S43822]], [[S41605]], [[S45940]].

### 0. Notation and the one-Pauli dimension formula

$F=\cos^2(\pi/8)$, $\xi=1/F=4-2\sqrt2=1.17157$, $\log_2\xi=0.22845$. $W$ is a $d$-dimensional span of stabilizer states on $n$ qubits. For a signed abelian Pauli group $A=\langle a_1,\dots,a_r\rangle$, $-I\notin A$, write $x_\sigma=\dim P_\sigma W$. "(c) with degree $C$" means: every $x_\sigma<d$ and $\sum_\sigma x_\sigma^C\le d^C$.

For a signed Pauli $g\ne\pm I$ let $V_\pm(g)$ be its eigenspaces and
$$p_g=\dim(W\cap V_+(g)),\qquad q_g=\dim(W\cap V_-(g)),\qquad c_g=d-p_g-q_g\ge0 .$$
$c_g$ is the *defect* of $g$ on $W$: $c_g=0$ iff $W$ is $g$-invariant.

**Lemma 0.** For $A=\langle g\rangle$: $x_+=d-q_g$ and $x_-=d-p_g$. Hence $x_++x_-=d+c_g$, and $x_\pm<d$ iff $q_g\ge1$ and $p_g\ge1$.

*Proof.* $P_+=\frac12(I+g)$ restricted to $W$ has kernel $W\cap V_-(g)$, so $\dim P_+W=d-q_g$; symmetrically for $P_-$. $\square$

**Frame bound used throughout** ([[S44061]] step 2, [[S4550]]). If $B$ is a list of unit stabilizer states with $W\subseteq\mathrm{span}B$ then $\|P_WT^{\otimes n}\|^2\le|B|F^n/\lambda^+(G_B)$. (For $\mathrm{span}B=W$ this is the bound behind certificate (a). For $\mathrm{span}B\supsetneq W$ it holds because $P_W\le P_{\mathrm{span}B}$.)

**Lower bound on $\lambda^+$ via one test vector.** If $B$ spans $W$ and $u\in W$ is a unit vector, then $\lambda^+(G_B)\le\langle u|S_B|u\rangle=\sum_{b\in B}|\langle b|u\rangle|^2\le|B|\,\phi_W(u)$. Here $S_B=\sum_b|b\rangle\langle b|$ has the same nonzero spectrum as $G_B$ and range $W$, and $\phi_W(u)=\max\{|\langle s|u\rangle|^2: s\text{ a unit stabilizer state in }W\}$. So **every** in-span spanning list has $|B|/\lambda^+(G_B)\ge1/\phi_W(u)$, and (a) of degree $C$ fails as soon as $\phi_W(u)<d^{-C}$.

### 1. The span of S46340 satisfies SYN_16, through (c) only

Let $n\ge3$ and let $W=W_n$ be the span of [[S46340]]: pieces $A_i$ ($3\le i\le n$), $B_j$ ($2\le j\le n$), $C_j$ ($3\le j\le n$), $E=\{0,e_1,e_2\}$ (the card calls it the set of missing points), $d=3n-4$. (For $n=2$ the Z_1 split below has a full piece; $n\ge3$ throughout.)

**Block description.** The pieces and $E$ partition $\mathbb F_2^n$ ([[S46340]](1)). $\mathbf 1_E=\mathbf 1_{\mathbb F_2^n}-\sum_P\mathbf 1_P\in W$. So $W$ is the space of functions constant on each of the $3n-4$ blocks (the $3n-5$ pieces and $E$), and $d=3n-4$.

**Theorem 1.** For $n\ge3$:
1. (hull) the only stabilizer code containing $W$ is $(\mathbb C^2)^{\otimes n}$, so (b) of degree $C$ holds iff $\xi^n\le(3n-4)^C$; for $C=16$ it fails for every $n\ge800$ and holds for every $n\le700$;
2. (frames) every list $B$ of unit stabilizer states lying in $W$ and spanning $W$ has $|B|/\lambda^+(G_B)\ge2^n/3$; so (a) of degree 16 fails for every $n\ge142$;
3. (split) with $g=Z_1$: $p_g=2n-4$, $q_g=n-1$, $c_g=1$, so $x_+=\dim P_{x_1=0}W=2n-3$ and $x_-=\dim P_{x_1=1}W=n$. Both are $<d$, and $(2n-3)^C+n^C\le(3n-4)^C$ for every $C\ge2$. So $\langle Z_1\rangle$ is a (c)-certificate of every degree $C\ge2$;
4. both pieces have orthonormal bases of stabilizer states lying in them: $P_{x_1=0}W$ has $\{\psi_{A_i}\}_{i\ge3}\cup\{\psi_{C_j}\}_{j\ge3}\cup\{\psi_{\{0,e_2\}}\}$, and $P_{x_1=1}W$ has $\{\psi_{B_j}\}_{j\ge2}\cup\{|e_1\rangle\}$.

Hence $W_n$ satisfies SYN_16 for all $n\ge3$. For $n\ge800$, (c) is its only certificate. It is not a counterexample.

*Proof.* (1) Let $S$ be the stabilizer group of a code containing $W$, and let $g=\omega Z(a)X(b)\in S$. Since $A_n=\{e_n\}$, $|e_n\rangle\in W$. Then $g|e_n\rangle=\omega'|e_n+b\rangle=|e_n\rangle$ forces $b=0$, so $g=\pm Z(a)$. From $g\mathbf 1_{\mathbb F_2^n}=\mathbf 1_{\mathbb F_2^n}$ we get $\pm(-1)^{a\cdot x}=1$ for all $x$, so $a=0$ and $g=I$. Thus $D=n$. Numerics: $n\log_2\xi$ versus $16\log_2(3n-4)$ gives $182.8>179.6$ at $n=800$. The left side grows by $0.228$ per step and the right side by less than $16\cdot3/((3n-4)\ln2)<0.03$, so (b) fails for all $n\ge800$. At $n=700$: $159.9<176.5$.

(2) By the test-vector bound of Section 0 with $u=3^{-1/2}(|0\rangle+|e_1\rangle+|e_2\rangle)$ and $\phi_W(u)=3\cdot2^{-n}$ ([[S46340]](2)), $|B|/\lambda^+\ge2^n/3$. Then (a) of degree 16 needs $2^n\le3(3n-4)^{16}$. At $n=142$: $\log_2(3\cdot422^{16})=1.585+16\cdot8.721=141.1<142$, and the gap only grows with $n$.

(3) $W\cap V_+(Z_1)$ is the set of $f\in W$ supported in $\{x_1=0\}$, i.e. constant on blocks and zero on every block meeting $\{x_1=1\}$. The blocks inside $\{x_1=0\}$ are the $A_i$ and the $C_j$ ($2n-4$ of them). $E\ni e_1$ meets both halves, and the $B_j$ lie in $\{x_1=1\}$. So $p=2n-4$, $q=n-1$ (the $B_j$), and $c=d-p-q=1$ (only $E$ is cut). Lemma 0 gives $x_+=2n-3$ and $x_-=n$. Ratios: $(2n-3)/(3n-4)\le2/3$ (equivalent to $-9\le-8$) and $n/(3n-4)\le3/5$ for $n\ge3$. Then $(2/3)^C+(3/5)^C\le(2/3)^2+(3/5)^2=0.804<1$ for $C\ge2$.

(4) $P_{x_1=0}$ sends $\mathbf 1_P\mapsto\mathbf 1_P$ for the $A_i$ and $C_j$, $\mathbf 1_{B_j}\mapsto0$, and $\mathbf 1_E\mapsto\mathbf 1_{\{0,e_2\}}$. The sets $A_i$, $C_j$ and $\{0,e_2\}=\{x:x_1=x_3=\dots=x_n=0\}$ are disjoint subcubes. The case $x_1=1$ is the same, with $E\cap\{x_1=1\}=\{e_1\}$. $\square$

**Remarks (exact, same counting).**
- For $3\le l\le n$, $Z_l$ has $q=3$ (the blocks $A_l,B_l,C_l$) and cuts $3l-8$ blocks. So $x_{x_l=0}=d-3$ and $x_{x_l=1}=3l-5$. For small $l$ this is also a (c)-certificate of degree 16, e.g. $(d-3)^{16}+4^{16}\le d^{16}$ for $l=3$, $d\ge5$.
- $X_1$ maps $A_i\leftrightarrow B_i$ ($i\ge3$) and maps $B_2$ onto $\bigcup_jC_j\cup\{e_2\}$. So $p_{X_1}=n-1$, $q_{X_1}=n-2$, $x_\pm=2n-2,2n-3$: also cheap.
- In the induction of [[S44061]], $W_n$ is closed in one step: capture $\le(2n-3+n)F^n$. This is the same order as the outside frame of [[S46340]] ($3n-2$ states).
- So the ill-conditioning of [[S46340]] is invisible to SYN_16. That span is a *block span*, and a coordinate cuts only the one exceptional block. Section 2 turns this into a general criterion.

### 2. Low-defect Paulis, block spans, decision trees

**Lemma 2 (defect criterion).** Let $C\ge1$ and let $g$ be a signed Pauli with $p_g,q_g\ge1$. If $(d-1)^C+(c_g+1)^C\le d^C$, then $\langle g\rangle$ is a (c)-certificate of degree $C$ for $W$. The hypothesis holds whenever $c_g+1\le C^{1/C}(d-1)^{1-1/C}$; for $C=16$, whenever $c_g\le1.189(d-1)^{15/16}-1$.

*Proof.* By Lemma 0, $x_+=d-q_g\le d-1$, $x_-=d-p_g\le d-1$ and $x_++x_-=d+c_g$. So $x_+=p_g+c_g\ge c_g+1$, and likewise $x_-\ge c_g+1$. The function $t\mapsto t^C+(d+c_g-t)^C$ is convex on $[c_g+1,d-1]$, so its maximum there is attained at an endpoint, with value $(d-1)^C+(c_g+1)^C\le d^C$. (If $c_g+1>d-1$ the interval is empty; that cannot happen, since $x_+$ lies in it.) For the second sentence, $d^C-(d-1)^C\ge C(d-1)^{C-1}$ by the mean value theorem, and $16^{1/16}=1.189$. $\square$

Special cases:
- $c_g=0$: every Pauli that leaves $W$ invariant and meets both of its eigenspaces in $W$ is a certificate of every degree $C\ge1$.
- $c_g\le1$: a certificate of every degree $C\ge2$ once $d\ge3$, since $(d-1)^C+2^C\le d^C$ (as $C(d-1)^{C-1}\ge C2^{C-1}\ge2^C$).

**Block spans.** Fix a stabilizer basis, say the computational one. A *block span* is a space $W=\{f:\mathbb F_2^n\to\mathbb C$ constant on each of disjoint nonempty blocks $R_1,\dots,R_d$ and zero off their union$\}$. Equivalently, $W$ is a subspace closed under pointwise multiplication. (Such a $W$ is a finite-dimensional reduced commutative algebra, so it is spanned by its idempotents, which are indicators. Its minimal ones are the blocks.) For $g=Z_j$:
- $p_{Z_j}$ is the number of blocks inside $\{x_j=0\}$;
- $q_{Z_j}$ is the number inside $\{x_j=1\}$;
- $c_{Z_j}$ is the number of blocks *cut* by coordinate $j$.

More generally, for $A=\langle Z_j:j\in S\rangle$, $x_\sigma$ is the number of blocks meeting the subcube $\{x_S=\sigma\}$. Theorem 1(3) is the case $c_{Z_1}=1$.

**Decision-tree block spans.** A decision tree on $\mathbb F_2^n$ is a rooted binary tree with these properties:
- each internal node queries a coordinate not queried by any ancestor;
- each leaf $L$ is identified with the subcube of points that reach it.

The leaves partition $\mathbb F_2^n$. Pick a set of leaves; call their union $E$ (exceptional), and call the other leaves $\mathcal P$. Put
$$W(\mathcal T,E)=\mathrm{span}\big(\{\mathbf 1_{\mathbb F_2^n}\}\cup\{\mathbf 1_P:P\in\mathcal P\}\big).$$
This is the block span with blocks $\mathcal P\cup\{E\}$ (drop $E$ if it is empty), spanned by the stabilizer states $\psi_{\mathbb F_2^n},\psi_P$. Its dimension is $d=|\mathcal P|+[E\ne\emptyset]$. The span of [[S46340]] is one: query $x_1$, then $x_2$, then $x_3,\dots$ until the first $1$ after the first two coordinates. Then $E$ is the three all-zero leaves $\{0\},\{e_1\},\{e_2\}$.

**Theorem 3.** Let $W=W(\mathcal T,E)$ with $|\mathcal P|\ge2$. Let $v$ be the deepest common ancestor in $\mathcal T$ of the leaves in $\mathcal P$, and let $j$ be the coordinate it queries. Then:
1. $p_{Z_j},q_{Z_j}\ge1$ and $c_{Z_j}\le1$. So if $d\ge3$, $\langle Z_j\rangle$ is a (c)-certificate of every degree $C\ge2$. Hence $W$ has a $C$-certificate for every $C\ge2$, and SYN_C holds on this class with $d_0=3$.
2. $P_{x_j=a}W=|a\rangle_j\otimes W'_a$, where $W'_a=W(\mathcal T_a,E\cap\{x_j=a\})$ for the restricted tree $\mathcal T_a$ on the other $n-1$ coordinates. So the class is closed under this split.
3. $\|P_WT^{\otimes n}\|^2\le14\,d\,F^n$.

*Proof.* (1) Since $v$ is the deepest common ancestor of at least two leaves, each child subtree of $v$ contains a leaf of $\mathcal P$; otherwise a child would be a deeper common ancestor. Every leaf below $v$ fixes $x_j$. So each half $\{x_j=a\}$ contains a whole block from $\mathcal P$, giving $p,q\ge1$. Every $\mathcal P$-block lies below $v$ and fixes $x_j$, so only $E$ can be cut: $c\le1$. Then apply Lemma 2 (special case $c_g\le1$).

(2) The projection $P_{x_j=a}$ sends $\mathbf 1_{\mathbb F_2^n}\mapsto\mathbf 1_{\{x_j=a\}}$, sends $\mathbf 1_P$ to itself for $P\in\mathcal P$ inside the half, and sends every other $\mathbf 1_P$ to $0$. Pruning $\mathcal T$ at every node that queries $j$ (keep branch $a$) gives a decision tree $\mathcal T_a$ on $\{x_j=a\}\cong\mathbb F_2^{n-1}$. Its leaves are the nonempty sets $L\cap\{x_j=a\}$. The $\mathcal P$-leaves inside the half stay leaves, and $E\cap\{x_j=a\}$ is a union of pruned leaves.

(3) Run the split of (1) recursively on every piece of dimension at least $3$. Such a piece has at least two $\mathcal P$-leaves, since it has at most one exceptional block. Stop at pieces of dimension at most $2$. At each split $x\mapsto(x_0,x_1)$ we have $x_0+x_1\le x+1$, $1\le x_a\le x-1$, and $x_0+x_1\ge x$.

Count the final pieces with the potential $G=\sum_{\text{pieces}}g(\dim)$, where $g(1)=0$ and $g(x)=2x-3$ for $x\ge2$:
- if both $x_a\ge2$, then $g(x_0)+g(x_1)\le2(x+1)-6=g(x)-1$;
- if $x_0=1$, then $x_1=x-1$ and $g(x_1)=g(x)-2$.

So each split lowers $G\ge0$ by at least $1$. There are at most $2d-3$ splits and at most $2d-2$ final pieces.

By [[S44061]] step 1, the capture of $W$ is at most the sum of the captures of the final pieces. Each final piece is a stabilizer span ([[S4554]](1)) of dimension 1 or 2. Dimension 1 gives capture at most $F^n$ ([[S4550]]). Dimension 2 is spanned by two stabilizer states $s,t$ on distinct rays, with $|\langle s|t\rangle|\le2^{-1/2}$ and $\lambda_{\min}=1-|\langle s|t\rangle|$. The frame bound then gives at most $2F^n/(1-2^{-1/2})<6.83F^n$. Total: $(2d-2)\cdot6.83F^n<14dF^n$, and for $d\le2$ the bound is direct. $\square$

**Remarks.**
- The bound $14dF^n$ is linear in $d$, whereas the leaf frame of $W(\mathcal T,E)$ has $|\mathcal P|+\#\{\text{leaves in }E\}$ states, which can be far more than $d$.
- With $k$ exceptional blocks (a coarsening of the leaves in which $k$ blocks are not single leaves), the same proof gives $c_{Z_j}\le k$. Then (c) holds whenever $(d-1)^C+(k+1)^C\le d^C$, e.g. $k\le1.189(d-1)^{15/16}-1$ for $C=16$.
- Everything is invariant under Cliffords, so the same holds for block spans in any stabilizer basis.

### 3. Natural constructions inherit (c); what a counterexample must look like

**Proposition 4 (inheritance and covering).** Let $C\ge1$.
1. (tensor) Suppose $W$ has a (c)-certificate of degree $C$ with group $A$, and $V$ is any span of stabilizer states (dimension $e\ge1$, any qubits). Then $W\otimes V$ has one with group $A\otimes I$. The same holds after any Clifford $U$, with group $UAU^\dagger$. In particular it holds for encodings $W\mapsto U(W\otimes|0^N\rangle)$ into stabilizer codes.
2. (direct sum) If $W$ is invariant under a signed Pauli $g$ and meets both eigenspaces, then $\langle g\rangle$ is a certificate of every degree $C\ge1$.
3. (covering) Let $d\ge2$ and let $\{b_\sigma\}$ be a stabilizer basis, the joint eigenbasis of a signed maximal abelian $A$ with $-I\notin A$. If $W\subseteq\mathrm{span}\{b_\sigma:\sigma\in\Sigma\}$ with $|\Sigma|\le d^C$, then $A$ is a (c)-certificate of degree $C$.
4. (common-eigenframe) Let $O$ be an orthonormal family of $d+e$ stabilizer states with $W\subseteq\mathrm{span}\,O$, each an eigenstate of every element of an abelian $A$. Let $O_\sigma$ be the members with syndrome $\sigma$, and suppose $|O_\sigma|\le d-1$ for all $\sigma$. Then $A$ is a (c)-certificate of degree $C$ whenever $(d-1)^C+(e+1)^C\le d^C$.

*Proof.*
- (1) $(P_\sigma\otimes I)(W\otimes V)=P_\sigma W\otimes V$ has dimension $x_\sigma e<de$, and $\sum(x_\sigma e)^C\le(de)^C$. Conjugation by $U$ maps everything covariantly.
- (2) Lemma 2 with $c_g=0$.
- (3) $P_\sigma$ is the rank-one projector onto $b_\sigma$. So $x_\sigma\le1<d$, $x_\sigma=0$ for $\sigma\notin\Sigma$, and $\sum x_\sigma^C\le|\Sigma|\le d^C$.
- (4) $P_\sigma W\subseteq P_\sigma\,\mathrm{span}\,O=\mathrm{span}\,O_\sigma$, so $x_\sigma\le|O_\sigma|\le d-1$. The numbers $y_\sigma=|O_\sigma|\in[0,d-1]$ sum to $d+e$. Maximising the convex function $\sum y_\sigma^C$ under these constraints concentrates mass at the extremes, giving at most $(d-1)^C+(e+1)^C$, which is $\le d^C$. $\square$

**Consequences.** Tensor products, Clifford images and stabilizer-code encodings of [[S46340]] spans all satisfy SYN_16, by Theorem 1(3) and Proposition 4(1).
- The growth gadget [[S41605]], padded or not, lies in the span of $2^{d'}=\dim+1$ computational basis states. So 4(3) applies, and also 4(4) with $A=\langle Z_1\rangle$ and $e=1$.
- Suppose a gadget is spread over many qubits by sending its $\dim+1$ points to an orthonormal family $O$ of stabilizer states (for example disjoint subcube states). Then $W\subseteq\mathrm{span}\,O$ with $e=1$, and 4(4) applies whenever one Pauli has all of $O$ as eigenstates with both classes of size at most $d-1$. In any case, the outside frame $O$ bounds the capture by $(d+1)F^n$.
- Consider the random CSS lists of [[S45940]] when their $k$ states are linearly independent, so $d=k$. They are covered by at most $2k\cdot k^2=2d^3\le d^4$ computational basis states (item 3 there). So 4(3) applies with $C=4$.

**Lemma 5 (translation pairs).** Let $W$ be a block span in which every block, except possibly some exceptional ones, is a subcube, and let $0<\epsilon<1$. Suppose:
- coordinate $i$ is free in at least $(1-\epsilon)d$ blocks that are subcubes;
- two subcube blocks satisfy $P'=P+e_i\ne P$.

Then $X_i$ is a (c)-certificate of degree $C$ whenever $(d-1)^C+(\epsilon d)^C\le d^C$; for $C=16$ it suffices that $\epsilon\le1.189(d-1)^{15/16}/d$.

*Proof.* Each $\mathbf 1_P$ with $i$ free is $X_i$-invariant, and these are independent, so $p\ge(1-\epsilon)d$. The vector $\mathbf 1_P-\mathbf 1_{P'}\in W$ is negated by $X_i$, so $q\ge1$. Lemma 0 gives $x_-\le\epsilon d$ and $x_+\le d-1$. $\square$

**Lemma 6 (single coordinates fail on spread block spans).** Let $W$ be a block span and $\epsilon<1-2^{-1/16}=0.0424$. If every coordinate is free in at least $(1-\epsilon)d$ subcube blocks, then no $\langle Z_j\rangle$ is a (c)-certificate of degree 16.

*Proof.* Each half of coordinate $j$ meets every block that is free at $j$. So $x_0,x_1\ge(1-\epsilon)d$, and $x_0^{16}+x_1^{16}\ge2(1-\epsilon)^{16}d^{16}>d^{16}$. $\square$

**Corollary 7 (shape of a counterexample).** Let $W$ ($d\ge3$) have no 16-certificate. Then:
1. every in-span spanning list has $|B|/\lambda^+>d^{16}$; in particular $W$ has no orthonormal basis of stabilizer states;
2. its hull has $D>16\log_2d/\log_2\xi=70.04\log_2d$;
3. for every stabilizer basis, $W$ is not contained in the span of $d^{16}$ of its elements (Proposition 4(3));
4. every signed Pauli $g$ with $p_g,q_g\ge1$ has $(d-q_g)^{16}+(d-p_g)^{16}>d^{16}$, and so $c_g>1.189(d-1)^{15/16}-1$. If $W$ contains two orthogonal stabilizer states $s\perp t$, then some $g$ has $gs=s$ and $gt=-t$ (orthogonal stabilizer states have stabilizer groups containing $g$ and $-g$). So such a two-sided $g$ with large defect exists. By 1, $W$ cannot be spanned by pairwise orthogonal stabilizer states, but it may contain many;
5. $W$ is not a Clifford image of $W'\otimes V$ with $W'$ certified, and not a decision-tree block span with at most $1.189(d-1)^{15/16}-1$ exceptional blocks (Theorem 3 and its remark).

**Candidates (heuristic, not proved).**
- *H1 (spread block spans).* Take a block span whose blocks are subcubes from a partition that is not a decision tree, with every coordinate fixed in at most an $\epsilon<1/16$ fraction of blocks. Add one exceptional block $E$ chosen so that $\mathbf 1_E/\sqrt{|E|}$ has in-span fidelity $<d^{-16}$, and avoid translation pairs.
  - Lemma 6 kills all single $Z_j$, and Lemma 5 says translation pairs must be avoided.
  - For $Z_S$ with $|S|=s$ and fixed sets that are random-like, $\sum_\sigma x_\sigma^{16}\approx d^{16}2^{s(1-16\epsilon)}>d^{16}$.
  - Not done: an $E$ with tiny in-span fidelity. The proof of [[S46340]](2) uses the first-one tree, in which $B_2\ni e_1+e_2$ forces the support, and that tree is exactly what gives the cheap $Z_1$. The mixed groups $\langle Z(a)X(b)\rangle$ are also not handled.
- *H2 (random Clifford sums).* Take $W=\sum_{U\in\mathcal U}UW_m$ for a polynomial family $\mathcal U$ of random Cliffords. A Pauli $g$ is cheap on $UW_m$ only if $U^\dagger gU$ is special for the cube structure (as $Z_1$, $Z_l$ with small $l$, $X_1$ are), so for most summands the split duplicates.
  - Not done: (i) the in-span stabilizer states of a sum of subspaces (a new state could have large overlap with $u$); (ii) groups of rank at least 2, where one needs $x_\sigma\ge(\mathrm{Tr}M_\sigma)^2/\mathrm{Tr}(M_\sigma^2)$, $M_\sigma=\Pi_WP_\sigma\Pi_W$, uniformly over all $A$.

Both stall at the same two missing tools: in-span stabilizer states of an unstructured span, and lower bounds on $\dim P_\sigma W$ uniform over abelian groups of every rank.

### 4. Effect on the induction of S44061 and on CAP_16

- [[S44061]](1) bounds $f^*(d)$ by strong induction over **all** spans. One counterexample family to SYN_16 removes the hypothesis but proves nothing about $f^*$, so CAP_16 ([[S42941]]) is untouched.
- The proof of [[S44061]] also goes through with a weaker certificate (a'): a list $B$ of unit stabilizer states, **not necessarily in $W$**, with $W\subseteq\mathrm{span}B$ and $|B|\le d^C\lambda^+(G_B)$. The frame bound in Section 0 covers this case.
  - Call the resulting statement SYN'_C. It is implied by SYN_C, and it still implies $f^*(d)\le d^C$ by the same induction (stated here, not refereed).
  - Any orthonormal stabilizer frame of at most $d^C$ states containing $W$ in its span is an (a')-certificate. [[S46340]]'s span has one with $3n-2$ states. A counterexample that matters for the route must also defeat (a').
- For the classes treated here the capture is bounded directly: $(3n-2)F^n$ for [[S46340]]; $14dF^n$ for decision-tree block spans with one exceptional block (Theorem 3(3)); $d^CF^n$ under covering.
- Heuristic: for H2 the union of the outside frames of the summands, $|\mathcal U|(3n-2)$ states, would bound the capture by $|\mathcal U|(3n-2)F^n/\lambda^+$. That is polynomial if the summands are nearly orthogonal. So H2, even if it refutes SYN_16, is not expected to threaten CAP_16.

### Proposed cards

Ids S47061-S47064 (S47060 spare). None refutes SYN_16; [[S44060]] stays `stated`.

**S47061 - the span of S46340 satisfies SYN_C for every C >= 2 through one Pauli split, and for n >= 800 through (c) only** (theorem).
Statement. Let $n\ge3$, let $W$ be the span of the $k=3n-4$ product states of [[S46340]], $d=3n-4$, $F=\cos^2(\pi/8)$, $\xi=1/F$. Then:
1. the only stabilizer code containing $W$ is $(\mathbb C^2)^{\otimes n}$;
2. every list $B$ of unit stabilizer states lying in $W$ and spanning $W$ has $|B|/\lambda^+(G_B)\ge2^n/3$, where $\lambda^+$ is the least nonzero Gram eigenvalue;
3. $\dim\frac12(I+Z_1)W=2n-3$ and $\dim\frac12(I-Z_1)W=n$;
4. hence for every $C\ge2$, $A=\langle Z_1\rangle$ is a certificate of type (c) of [[S44060]] with degree $C$;
5. for $C=16$, certificate (a) fails for every $n\ge142$ and certificate (b) fails for every $n\ge800$.
In particular $W$ is not a counterexample to SYN_16.
Uses: [[S46340]], [[S44060]], [[S0001]]. Proof: this file, Section 1 (Theorem 1).

**S47062 - defect criterion: a Pauli that meets both eigenspaces of W and cuts few dimensions is a syndrome-split certificate** (lemma).
Statement. Let $W$ be a $d$-dimensional subspace of $(\mathbb C^2)^{\otimes n}$, $g$ a signed Pauli with $g\ne\pm I$, $p=\dim(W\cap V_+(g))$, $q=\dim(W\cap V_-(g))$ and $c=d-p-q$. Then $\dim\frac12(I+g)W=d-q$ and $\dim\frac12(I-g)W=d-p$. If $p,q\ge1$, $C\ge1$ and $(d-1)^C+(c+1)^C\le d^C$, then $\langle g\rangle$ is a certificate of type (c) of [[S44060]] with degree $C$. The inequality holds if $c+1\le C^{1/C}(d-1)^{1-1/C}$. It holds for every $C\ge1$ when $c=0$, and for every $C\ge2$ when $c\le1$ and $d\ge3$.
Uses: [[S44060]]. Proof: Section 0 (Lemma 0) and Section 2 (Lemma 2).

**S47063 - inheritance and covering: (c)-certificates survive tensor products, Cliffords and encodings, and any span inside d^C vectors of one stabilizer basis has one** (proposition).
Statement. Let $C\ge1$ and let $W$ be a $d$-dimensional span of stabilizer states.
1. If $A$ is a certificate of type (c) of [[S44060]] with degree $C$ for $W$, then $A\otimes I$ is one for $W\otimes V$, for every span $V$ of stabilizer states of dimension at least 1. Also $UAU^\dagger$ is one for $UW$, for every Clifford $U$.
2. If $d\ge2$, $A$ is a signed maximal abelian Pauli group with $-I\notin A$ and joint eigenbasis $\{b_\sigma\}$, and $W\subseteq\mathrm{span}\{b_\sigma:\sigma\in\Sigma\}$ with $|\Sigma|\le d^C$, then $A$ is such a certificate.
3. Suppose $O$ is an orthonormal family of $d+e$ stabilizer states with $W\subseteq\mathrm{span}O$, and $A$ is an abelian Pauli group with $-I\notin A$ such that every member of $O$ is an eigenstate of every element of $A$. If each syndrome class of $O$ has at most $d-1$ members and $(d-1)^C+(e+1)^C\le d^C$, then $A$ is such a certificate.
Uses: [[S44060]], [[S47062]]. Proof: Section 3 (Proposition 4).

**S47064 - decision-tree block spans with one exceptional block: SYN_C for every C >= 2, and capture at most 14 d F^n** (theorem).
Statement.
- Setup. Let $\mathcal T$ be a decision tree on $\mathbb F_2^n$: internal nodes query coordinates not queried by an ancestor, and the leaves are subcubes partitioning $\mathbb F_2^n$. Split the leaves into a set $\mathcal P$ with $|\mathcal P|\ge2$ and the rest, with union $E$. Let $W=\mathrm{span}(\{\mathbf 1_{\mathbb F_2^n}\}\cup\{\mathbf 1_P:P\in\mathcal P\})$, of dimension $d=|\mathcal P|+[E\ne\emptyset]$.
- 1. Let $j$ be the coordinate queried at the deepest common ancestor of $\mathcal P$. Then $Z_j$ has defect at most 1 on $W$ and both of its eigenspaces meet $W$. So if $d\ge3$, $\langle Z_j\rangle$ is a certificate of type (c) of [[S44060]] of every degree $C\ge2$.
- 2. Each image $\frac12(I\pm Z_j)W$ is $|a\rangle_j\otimes W'$, with $W'$ of the same form for the restricted tree on the other $n-1$ coordinates.
- 3. $\|P_W|T\rangle^{\otimes n}\|^2\le14\,d\,F^n$, where $|T\rangle$ is the magic state of [[S42940]] and $F=\cos^2(\pi/8)$.
The span of [[S46340]] is the case of the first-one tree with $E=\{0,e_1,e_2\}$.
Uses: [[S47062]], [[S44061]], [[S4550]], [[S4554]]. Proof: Section 2 (Theorem 3).

### Attempts

- 2026-12-07 hull, frames and single-Pauli splits on the span of [[S46340]]: hull is the full space, (a) fails for all in-span lists, $Z_1$ is a (c)-certificate of every degree $\ge2$ - partial (S46340 is not a counterexample; S47061).
- 2026-12-07 tensor products, Clifford images, encodings and direct sums of S46340-type spans as counterexamples - barrier ((c) is inherited, S47063(1)).
- 2026-12-07 growth-gadget spans [[S41605]], padded or spread over orthonormal frames, and the random CSS lists of [[S45940]] - barrier (covered by $d^{O(1)}$ states of one basis, or an outside frame of $d+1$ states; S47063(2,3)).
- 2026-12-07 decision-tree block spans with few exceptional blocks - partial (SYN_C for all $C\ge2$ and capture $\le14dF^n$ proved, S47064).
- 2026-12-07 spread block spans (non-tree subcube partitions, every coordinate free in most blocks) plus one exceptional block - stalled (single $Z_j$ splits provably fail, Lemma 6; no exceptional block with in-span fidelity $<d^{-16}$ found; mixed groups unhandled).
- 2026-12-07 random Clifford sums $\sum_U UW_m$ of S46340 spans - stalled (in-span stabilizer states of sums and splits by groups of rank $\ge2$ not controlled).
