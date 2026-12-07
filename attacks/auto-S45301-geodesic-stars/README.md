# auto-S45301-geodesic-stars

Agent E, run 77, 2026-12-04. Claim S45301 (Conj HF_qp^coh). Ids reserved S45980-S46019.

## Card and why

S45301, chain S45302 -> S44101 -> S44102 -> S39565 -> S41811 -> S41800. HF_qp is known for:
- lists on one geodesic (S45220);
- far unions of geodesic chains (S45300);
- lists near few Lagrangians (S45180, S45420).

The attempts on S44101 name what is not covered: non-geodesic paths, and chains of close Lagrangians that drift. S45940 (PR 179) shows that heavy Pauli splits alone cannot finish. The first non-geodesic cohesive case is a star: $r$ geodesics leaving one common Lagrangian. The arms share a point, so far gluing does not separate them, and the arms are long, so thickening around few Lagrangians does not apply.

## Method

Put the centre at $\Lambda_Z$. A geodesic from $\Lambda_Z$ is, after a diagonal Clifford $i^{q_l}$, a flag of CSS Lagrangians $Z(W^\perp)\oplus X(W)$. So a state on arm $l$ at level $i$ is $1_{c+W^{(l)}_i}(-1)^{\ell\cdot x}i^{q_l(x)}$.
- Telescope each support along its flag. A coset of $W_i$ is a disjoint union of $i+1$ cosets of smaller flag members, so each state is an orthogonal sum of at most $m+1$ phase states on affine pieces.
- Refine the pieces of all arms to common atoms: intersections of cosets are affine.
- Inside an atom, the $r$ arms give at most $r$ quadratic classes, which S45180 frames with $2^{O(r\log r)}$ states.

The target: frames of size $(k(m+1))^{O(r)}2^{O(r\log r)}$, which is the conclusion of HF_qp for $r\le\mathrm{polylog}(k)$. The open point is that pieces of one arm from different base points are laminar, not disjoint, so the atoms need care.

## Log

- Run 77: claim opened; method written.
- Run 77: the star case generalises to a width theorem (`README.md#01-width`, card S45980). Fix $\Lambda_0$ and order Lagrangians by "lies on a geodesic from $\Lambda_0$". A list covered by $w$ chains has a frame of at most $(k(n+1)/w)^w k(16w^2k^2)^{w-1}$ states with window $(\frac78,\frac98)$. The laminar worry is resolved: one chain's supports are cosets of one flag, and Lemma 4 partitions $\mathbb F_2^n$ into at most $k_l(n+1)$ flag cosets refining them. S45940 (PR 179) is not cited by link, since it is not on main.
- Run 77: a fresh-context referee found S45980 Correct with minor fixes (`referees.md#02-referee-s45980`). Fixes applied: the factor over S45180 is $(k(n+1)/w)^w$; the bound is monotone in $w$; single-point atoms; $|b\rangle$ in the encoding; chain length is at most $n+1$. PR 179 merged, so S45940 is now linked; its lists lie within distance $t\le2\log_2k+1$ of $\Lambda_Z$, as item 3 needs.

## Result

S45980 refereed. Attempt line on S45301: partial. Open: lists of large width for every base Lagrangian (drifting chains).

# 01-width

## 01 - Frames for lists of small geodesic width

Notation as in S44620 and S45180. A Pauli $Z(a)X(b)$ on $n$ qubits has vector $(a,b)\in\mathbb F_2^n\times\mathbb F_2^n$, with symplectic form $\omega((a,b),(a',b'))=a\cdot b'+a'\cdot b$. For a unit stabilizer state $\phi$, $L_\phi$ is its stabilizer group modulo phases, a Lagrangian. $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$, and $\mathcal L(X)=\{L_s:s\in X\}$. A frame of $X$ is a list $U$ of unit stabilizer states with $\mathrm{span}\,X\subseteq\mathrm{span}\,U$. Put $\Lambda_Z=\{(a,0)\}=\langle Z_1,\dots,Z_n\rangle$.

**Definition.** Fix a Lagrangian $\Lambda_0$. For Lagrangians $M,M'$ write $M\preceq M'$ (with respect to $\Lambda_0$) if $D(\Lambda_0,M')=D(\Lambda_0,M)+D(M,M')$, i.e. $M$ lies on a geodesic from $\Lambda_0$ to $M'$. A chain is a set of Lagrangians that is totally ordered by $\preceq$.

**Theorem.** Let $\Lambda_0$ be a Lagrangian of $\mathbb F_2^{2n}$.
1. $\preceq$ is a partial order on the Lagrangians of $\mathbb F_2^{2n}$.
2. Let $X$ be a list of $k\ge1$ unit stabilizer states on $n$ qubits such that $\mathcal L(X)$ is covered by $w\ge1$ chains. Then $X$ has a frame $U$ with every Gram eigenvalue in $(\frac78,\frac98)$ and
$$|U|\le\Big(\frac{k(n+1)}{w}\Big)^w\,k\,(16w^2k^2)^{w-1}.$$
3. If every state of $X$ has $D(L_s,\mathcal M)\le d$ for a set $\mathcal M$ of Lagrangians covered by $w$ chains, then 2 holds with $k$ replaced by $N=k2^d$.
4. If in 2 $w\le\log_2^c(2nk)$ for some $c\ge0$, then $\log_2|U|\le(8+2c)\log_2^{c+1}(2nk)$, so these lists satisfy the conclusion of HF_qp^n (S45700) with $(C,b)=(8+2c,c+1)$.

By Dilworth's theorem, the least number of chains covering $\mathcal L(X)$ is the largest antichain of $\mathcal L(X)$, the width of $X$ with respect to $\Lambda_0$.

### Lemma 1 (the order)

Reflexivity: $D(M,M)=0$. Antisymmetry: $M\preceq M'\preceq M$ gives $D(\Lambda_0,M')=D(\Lambda_0,M)+D(M,M')$ and $D(\Lambda_0,M)=D(\Lambda_0,M')+D(M',M)$, so $2D(M,M')=0$ and $M=M'$. Transitivity: if $M\preceq M'\preceq M''$, then
$$D(\Lambda_0,M'')=D(\Lambda_0,M)+D(M,M')+D(M',M'')\ge D(\Lambda_0,M)+D(M,M'')\ge D(\Lambda_0,M''),$$
by the triangle inequality for $D$ (S45220(1)). So equality holds throughout and $M\preceq M''$. $\square$

### Lemma 2 (normal form of a chain)

Let $\Lambda_0=\Lambda_Z$ and let $M_1\preceq\dots\preceq M_s$ be a chain. There are a symmetric matrix $B$ over $\mathbb F_2$ and subspaces $W_1\subseteq\dots\subseteq W_s\le\mathbb F_2^n$ with
$$M_j=\{(a+Bb,\,b):\ b\in W_j,\ a\in W_j^\perp\}\qquad(1\le j\le s).$$

*Proof.* (i) The top. Let $\pi(a,b)=b$ and $W_s=\pi(M_s)$. If $(a,0)\in M_s$ then $\omega((a,0),(a',b'))=a\cdot b'=0$ for all of $M_s$, so $M_s\cap\Lambda_Z\subseteq Z(W_s^\perp)$. Since $\dim M_s=\dim(M_s\cap\Lambda_Z)+\dim W_s=n$, equality holds. Choose a linear section $\beta:W_s\to\mathbb F_2^n$ with $(\beta(b),b)\in M_s$. Isotropy of $(\beta(b),b),(\beta(b'),b')$ gives $\beta(b)\cdot b'=\beta(b')\cdot b$, so $(b,b')\mapsto\beta(b)\cdot b'$ is a symmetric bilinear form on $W_s$. Extend it by zero on a complement to a symmetric $B$ on $\mathbb F_2^n$. Then $Bb-\beta(b)$ pairs to zero with $W_s$, so lies in $W_s^\perp$. Hence $M_s=\{(a+Bb,b):b\in W_s,a\in W_s^\perp\}$, both sides having dimension $n$.

(ii) The map $\tau(a,b)=(a+Bb,b)$ is symplectic ($B$ symmetric) and fixes $\Lambda_Z$ pointwise. Let $M=M_j$ and $M'=\tau^{-1}M$. Since $M\preceq M_s$, $M$ lies between $\Lambda_Z$ and $M_s$, so $M=(M\cap\Lambda_Z)+(M\cap M_s)$ (S45220, Lemma 1 of its proof). Applying $\tau^{-1}$: $M'=(M'\cap\Lambda_Z)+(M'\cap\Lambda')$ with $\Lambda'=\tau^{-1}M_s=\{(a,b):b\in W_s,a\in W_s^\perp\}$. Let $W=\pi(M')\subseteq W_s$. As in (i), $M'\cap\Lambda_Z=Z(W^\perp)$. Every element of $M'\cap\Lambda'$ has $a\in W_s^\perp\subseteq W^\perp$. So $M'\subseteq\{(a,b):a\in W^\perp,b\in W\}$, and equal dimensions give equality. Put $W_j=W$.

(iii) Nesting. $\tau$ preserves $D$ and fixes $\Lambda_Z$, so $D(\Lambda_Z,M_j)=n-\dim W_j^\perp=\dim W_j$. Also $\tau^{-1}M_i\cap\tau^{-1}M_j=\{(a,b):a\in W_i^\perp\cap W_j^\perp,b\in W_i\cap W_j\}$, so $D(M_i,M_j)=\dim(W_i+W_j)-\dim(W_i\cap W_j)=\dim W_i+\dim W_j-2\dim(W_i\cap W_j)$. For $i<j$, $M_i\preceq M_j$ then gives $\dim(W_i\cap W_j)=\dim W_i$, that is $W_i\subseteq W_j$. $\square$

### Lemma 3 (states on a chain)

In Lemma 2, let $q(x)=\sum_jB_{jj}x_j+2\sum_{j<k}B_{jk}x_jx_k\in\mathbb Z_4$ and $\Delta=\mathrm{diag}(i^{q(x)})$, a product of $S$ and $CZ$ gates. Then $\Delta Z(a)\Delta^\dagger=Z(a)$ and $\Delta X(b)\Delta^\dagger\propto Z(Bb)X(b)$, so $\Delta$ acts on Pauli vectors by $\tau$. Every unit stabilizer state $\psi$ with $L_\psi=M_j$ is, up to a phase,
$$\psi(x)=2^{-\dim W_j/2}\,1_{c+W_j}(x)\,(-1)^{\ell\cdot x}\,i^{q(x)}\qquad\text{for some }c,\ell\in\mathbb F_2^n .$$

*Proof.* The conjugation: $(\Delta X(b)\Delta^\dagger f)(x)=i^{q(x)-q(x\oplus b)}f(x\oplus b)$. Using $(x\oplus b)_j=x_j+b_j-2x_jb_j$, one gets $q(x\oplus b)-q(x)\equiv q(b)+2\,(Bb)\cdot x\pmod 4$. Hence $L_{\Delta^\dagger\psi}=\tau^{-1}M_j=Z(W_j^\perp)\oplus X(W_j)$. A common eigenvector of all $Z(a)$, $a\in W_j^\perp$, is supported on one coset $c+W_j$. Being an eigenvector of every $X(b)$, $b\in W_j$, it is a character of $W_j$ on that coset. So $\Delta^\dagger\psi\propto1_{c+W_j}(-1)^{\ell\cdot x}$. $\square$

### Lemma 4 (one partition per chain)

Let $0=V_0\subset V_1\subset\dots\subset V_n=\mathbb F_2^n$ be a complete flag, and let $\mathcal U$ be a set of $u\ge1$ cosets of members of the flag. There is a partition $\mathcal P$ of $\mathbb F_2^n$ into at most $u(n+1)$ cosets of members of the flag such that every element of $\mathcal U$ is a union of cells of $\mathcal P$.

*Proof.* The cosets of all $V_i$ form a rooted binary tree $\mathcal T$: the root is $\mathbb F_2^n$, and a coset of $V_i$ ($i\ge1$) is the disjoint union of its two children, the cosets of $V_{i-1}$ it contains. Let $T'$ be the union of the root-to-$v$ paths over $v\in\mathcal U$, so $|T'|\le1+un$. Let $\mathcal P$ consist of the leaves of $T'$, together with every node outside $T'$ whose parent is an internal node of $T'$.
- For $x\in\mathbb F_2^n$, follow the nodes containing $x$ down from the root. The walk leaves $T'$ or stops at a leaf of $T'$ exactly once, so exactly one cell contains $x$.
- A node $v\in\mathcal U$ lies in $T'$, and every walk through $v$ ends in a cell inside $v$, so $v$ is a union of cells.
- The leaves of $T'$ lie in $\mathcal U$, and each of the at most $|T'|-1\le un$ internal nodes contributes at most one cell outside $T'$.

So $|\mathcal P|\le u+un$. $\square$

### Proof of the theorem

Item 1 is Lemma 1.

**Item 2.** Choose a Clifford $C_0$ whose symplectic action sends $\Lambda_0$ to $\Lambda_Z$. It sends chains to chains of the order defined by $\Lambda_Z$, Lagrangians to Lagrangians, and frames to frames with the same Gram matrix. So assume $\Lambda_0=\Lambda_Z$.
- Cover $\mathcal L(X)$ by chains $\mathcal C_1,\dots,\mathcal C_w$ and split $X=X_1\sqcup\dots\sqcup X_w$ with $L_s\in\mathcal C_l$ for $s\in X_l$, and $k_l=|X_l|$. Drop the empty parts; this only lowers $w$, and the bound is increasing in $w$: the $w$-derivative of its natural logarithm is $\ln(16k^3(n+1)w)+1-2/w>0$ for $w\ge1$.
- For chain $l$ take $B_l,q_l,\Delta_l$ and the nested $W^{(l)}_j$ from Lemmas 2 and 3. By Lemma 3, each $s\in X_l$ is $s=2^{-\dim W/2}1_{c+W}(-1)^{\ell\cdot x}i^{q_l(x)}$ with $W$ one of the $W^{(l)}_j$.
- Refine the nested $W^{(l)}_j$ to a complete flag. Apply Lemma 4 to the supports of $X_l$ ($u=k_l$), and get a partition $\mathcal P_l$ into at most $k_l(n+1)$ affine subspaces.

*Atoms.* The nonempty sets $A=Q_1\cap\dots\cap Q_w$ with $Q_l\in\mathcal P_l$ partition $\mathbb F_2^n$. Each is an affine subspace, as an intersection of cosets. There are at most $\prod_lk_l(n+1)\le(k(n+1)/w)^w$ of them (AM-GM). Every support of a state of $X_l$ is a union of cells of $\mathcal P_l$, hence a union of atoms. So for $s\in X$,
$$s=\sum_{A\subseteq\mathrm{supp}\,s}1_A\,s .$$

*Inside an atom.* Write $A=a+A_0$ with $A_0$ linear. The functions supported on $A$ form the stabilizer code $V_A$: the joint eigenspace of the $Z(v)$, $v\in A_0^\perp$, with eigenvalues $(-1)^{v\cdot a}$. Its dimension is $2^{\dim A_0}$. Distinct atoms are disjoint, so the codes $V_A$ are pairwise orthogonal.
- $1_As$ is the projection of $s$ onto $V_A$. A projection of a stabilizer state by $(I\pm P)/2$ is $0$ or a multiple of a stabilizer state (S45860, Lemma 1(1)). Iterating over generators of $Z(A_0^\perp)$, $1_As$ is a nonzero multiple of a unit stabilizer state $g_{A,s}\in V_A$ whenever $A\subseteq\mathrm{supp}\,s$.
- For $s\in X_l$, $g_{A,s}\propto Z(\ell)\,h_{A,l}$ with $h_{A,l}=1_Ai^{q_l}$, which does not depend on $s$. Pauli operators preserve stabilizer groups modulo phases, so $L_{g_{A,s}}=L_{h_{A,l}}$. The list $Y_A=\{g_{A,s}:A\subseteq\mathrm{supp}\,s\}$ therefore has at most $k$ states and at most $w$ distinct Lagrangians.
- If $\dim A_0=0$, then $A=\{a\}$, every $g_{A,s}$ is $|a\rangle$ up to phase, and $U_A=\{|a\rangle\}$. Otherwise:
- By the encoding of S45300, Lemma 2, a Clifford $E_A$ maps $V_A$ onto $(\mathbb C^2)^{\otimes\dim A_0}\otimes|b\rangle$ for a basis state $|b\rangle$. It maps stabilizer states of $V_A$ to (logical stabilizer state)$\otimes|b\rangle$, and states of $V_A$ with equal Lagrangians to logical states with equal Lagrangians. S45180 on the $\dim A_0$ logical qubits gives a frame of the logical list with at most $k(16w^2k^2)^{w-1}$ states and Gram eigenvalues in $(\frac78,\frac98)$. Its image $U_A=E_A^{-1}(\,\cdot\otimes|b\rangle)$ lies in $V_A$, consists of unit stabilizer states, and has the same Gram matrix.

*Conclusion.* Put $U=\bigcup_AU_A$. Its span contains every $g_{A,s}$, hence $\mathrm{span}\,X$. Its Gram matrix is block diagonal over the atoms, since the $V_A$ are orthogonal, so its eigenvalues lie in $(\frac78,\frac98)$. And $|U|\le(k(n+1)/w)^w\,k(16w^2k^2)^{w-1}$. $\square$

**Item 3.** By S45420(1) there is a list $Y$ of at most $N=k2^d$ unit stabilizer states with $\mathcal L(Y)\subseteq\mathcal M$ and $\mathrm{span}\,X\subseteq\mathrm{span}\,Y$. Then $\mathcal L(Y)$ is covered by the same $w$ chains, and item 2 applied to $Y$ gives a frame of $Y$, hence of $X$. $\square$

**Item 4.** Put $\lambda=\log_2(2nk)\ge1$. Then $k(n+1)/w\le2nk$ and $\log_2k\le\lambda$. Also $w\le\lambda^c$ gives $\log_2w\le c\log_2\lambda\le c\lambda$. So
$$\log_2|U|\le w\lambda+\lambda+w(4+2\log_2w+2\log_2k)\le\lambda^{c}(\lambda+4\lambda+2c\lambda+2\lambda)+\lambda\le(8+2c)\lambda^{c+1}.$$
The window $(\frac78,\frac98)$ gives $\lambda_{\min}\ge\frac78\ge2^{-C\lambda^b}$. $\square$

### Remarks

- **Special cases.** A list with $L$ distinct Lagrangians has width at most $L$ for every $\Lambda_0$ (singleton chains). So item 2 contains the shape of S45180, with an extra factor $(k(n+1)/w)^w$ (at $w=1$: $k^2(n+1)$ against $k$). A geodesic chain $\Lambda_1,\dots,\Lambda_r$ in the sense of S45220 is one chain for $\Lambda_0=\Lambda_1$, since subpaths of geodesics are geodesics. The new case is a **star**: $r$ geodesics leaving one Lagrangian, possibly in unrelated directions, so $w\le r$. Its arms share a point, so they need not be far in the sense of S45300, and they need not lie near few Lagrangians or in one interval with a common adapted basis (S45220, S45420).
- **Mechanism.** The new ingredient is the orthogonal decomposition into atoms. All chains are put in normal form over one Lagrangian $\Lambda_Z$, so all supports live in one $\mathbb F_2^n$. There, each chain's supports form a laminar family (cosets of one flag), and intersections of cosets are affine. Inside an atom only the $w$ quadratic phases $i^{q_l}$ remain, which is S45180's setting.
- **Not covered.** A chain has at most $n+1$ elements ($D(\Lambda_0,\cdot)$ is strictly increasing along it and takes values in $\{0,\dots,n\}$), so the width is at least $|\mathcal L(X)|/(n+1)$, and it can be large for every $\Lambda_0$. An example is a long chain of close Lagrangians that drifts: a walk with steps of distance $1$ and length $k\gg n$, where far-apart states are incomparable. The barrier lists of S45940 have width $k$ for $\Lambda_0=\Lambda_Z$ but lie within distance $2\log_2k+1$ of $\Lambda_Z$, so item 3 with $\mathcal M=\{\Lambda_Z\}$ covers them.
