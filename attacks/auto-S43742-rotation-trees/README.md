# auto-S43742-rotation-trees

Agent E, run 79, 2026-12-04. Claim S43742 (Conj HF). Ids reserved S46140-S46179.

## Card and why

S43742 (HF, polynomial frames) reaches the goal S41800 by seven chains. HF is known for:
- few Lagrangians (S45180);
- block-product lists, quasi-polynomially (S44100).

The rotation-walk theorem of the pending pull request 182 (S46060) covers paths. This run takes the next shape: trees, that is stars and branching families of geodesics, with any number of branches.

## Method

A rotation tree is a rooted tree with $\psi_v=R_{P_v}\psi_{p(v)}$ and $R_P=(I-iP)/\sqrt2$.
- The walk from $u$ to $v$ runs up to the lowest common ancestor and down again; going up uses $R_P^\dagger=R_{-P}$.
- If every tree path is geodesic, $D(L_u,L_v)=d_T(u,v)$, then $\langle\psi_u,\psi_v\rangle=2^{-d_T(u,v)/2}$. So $G$ is the covariance of a tree-indexed Markov chain with correlation $\rho=2^{-1/2}$ per edge.
- Its Cholesky factor is explicit: $G^{-1}=(I-\rho P)^{\mathsf T}D^{-1}(I-\rho P)$, with $P$ the parent matrix. Hence $\lambda_{\min}(G)\ge\frac12/(1+\sqrt{\Delta/2})^2$, where $\Delta$ is the largest number of children.

Targets:
1. The exact Gram formula and the floor, for every tree.
2. Random rotation trees of diameter at most $n-2\log_2k-O(1)$ meet the hypothesis with high probability.
3. A remark on product lists, whose Hamming metric is not a tree metric: why trees are essential.

## Log

- Run 79: claim opened; method written.
- Run 79: S46140 proved (`README.md#01-trees`) and refereed Correct by a fresh-context referee (`referees.md#02-referee-s46140`); its optional clarifications added.

## Result

S46140 (refereed): in a rotation tree whose paths are geodesic, $G_{uv}=2^{-d_T(u,v)/2}$ exactly, a tree-indexed Markov covariance, so $\lambda_{\min}(G)\ge1/(2\Delta+4)$ for the list and every sublist. Intrinsic version: HF with $A=4$, $C=1$ for stabilizer trees with overlapping adjacent states and tree-metric Lagrangian distances. Random rotation trees with $n\ge h+2\log_2k+4$ qualify with probability at least $31/32$. Open: Pauli corrections, non-tree metrics, general lists.

# 01-trees

### 01 - Geodesic rotation trees have tree-Markov Gram matrices

Notation as in S44620; $\omega$ is the symplectic form on $\mathbb F_2^{2n}$.
- For $a,b\in\mathbb F_2^n$ let $W(a,b)=i^{a\cdot b}Z(a)X(b)$, with $a\cdot b\in\mathbb Z$ the number of common ones. It is Hermitian and squares to $I$.
- A *signed Pauli* is $P=\pm W(p)$, with vector $p$. Put $R_P=(I-iP)/\sqrt2=e^{-i\pi P/4}$, a Clifford unitary, so $R_P^\dagger=(I+iP)/\sqrt2=R_{-P}$.
- For a unit stabilizer state $\psi$, $L_\psi$ is its stabilizer group modulo phases, a Lagrangian. $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$.

A *rotation tree* is a finite rooted tree $T$ on a vertex set $V$, $|V|=k$, with root $r$ and parent map $p$, together with:
- a unit stabilizer state $\psi_r$;
- signed Paulis $P_v$ ($v\ne r$), with $\psi_v=R_{P_v}\psi_{p(v)}$.

Write $L_v=L_{\psi_v}$, $d_T$ for the tree distance, $\Delta$ for the largest number of children of a vertex, $G_{uv}=\langle\psi_u,\psi_v\rangle$ and $\rho=2^{-1/2}$.

**Theorem.**
1. For all $u,v\in V$, $D(L_u,L_v)\le d_T(u,v)$, and if equality holds, $\langle\psi_u,\psi_v\rangle=2^{-d_T(u,v)/2}$. Let $w$ be the lowest common ancestor of $u$ and $v$. If no nonempty set $S$ of edges on the tree path from $u$ to $v$ has $\sum_{e\in S}p_e\in L_w$, then also $\langle\psi_u,\psi_v\rangle=2^{-d_T(u,v)/2}$. Here $p_e$ is the vector of $P_x$ for the edge $e=\{x,p(x)\}$.
2. Suppose $\langle\psi_u,\psi_v\rangle=2^{-d_T(u,v)/2}$ for all $u,v$, for instance if $D(L_u,L_v)=d_T(u,v)$ for all $u,v$. Then
$$\lambda_{\min}(G)\ \ge\ \frac{1}{2\,(1+\sqrt{\Delta/2})^2}\ \ge\ \frac1{2\Delta+4},\qquad\lambda_{\max}(G)\le\max_u\sum_v2^{-d_T(u,v)/2},$$
and the same lower bound holds for the Gram matrix of every sublist.
3. Let unit stabilizer states $\phi_v$ ($v\in V$) satisfy:
   - $D(L_{\phi_v},L_{\phi_{p(v)}})=1$ and $\langle\phi_{p(v)},\phi_v\rangle\ne0$ for every $v\ne r$;
   - $D(L_{\phi_u},L_{\phi_v})=d_T(u,v)$ for all $u,v$.

   Then the Gram matrix of $(\phi_v)$ has the same spectrum as in item 2. In particular the list is its own frame, of $k$ states with smallest Gram eigenvalue at least $1/(2k+2)$, which is the conclusion of HF ([[S43742]]) with $A=4$, $C=1$.
4. Let $T$ have diameter $h$, let $\psi_r$ be fixed, and let the $P_v$ be independent and uniform over the $2\cdot4^n$ signed Paulis. If $n\ge h+2\log_2k+4$, then with probability at least $\frac{31}{32}$ the hypothesis of item 2 holds.

For a path ($\Delta=1$) the floor in item 2 is $\frac12/(1+2^{-1/2})^2=3-2\sqrt2$, the Kac–Murdock–Szegő value.

#### Lemma 1 (Pauli expectations)

If $\psi$ is a unit stabilizer state and $Q$ is a phase times $W(q)$ with $q\notin L_\psi$, then $\langle\psi,Q\psi\rangle=0$.

*Proof.* $L_\psi$ is Lagrangian and $q\notin L_\psi=L_\psi^\perp$, so some $\ell\in L_\psi$ has $\omega(q,\ell)=1$. Its signed stabilizer $g$ ($g\psi=\psi$) anticommutes with $Q$, so $\langle\psi,Q\psi\rangle=\langle g\psi,Qg\psi\rangle=\langle\psi,gQg\psi\rangle=-\langle\psi,Q\psi\rangle$. $\square$

#### Lemma 2 (paths)

Let $\phi_0,\dots,\phi_d$ be unit vectors with $\phi_0$ a stabilizer state and $\phi_{j+1}=R_{Q_j}\phi_j$ for signed Paulis $Q_j$ with vectors $q_j$. Then $D(L_{\phi_0},L_{\phi_d})\le d$. Equality holds iff no nonempty $S\subseteq\{0,\dots,d-1\}$ has $\sum_Sq_j\in L_{\phi_0}$, and then $\langle\phi_0,\phi_d\rangle=2^{-d/2}$.

This is item 1 of S46060 (pull request 182, not yet merged); a self-contained proof follows.

*Proof.* Put $L=L_{\phi_0}$, fix a basis $\ell_1,\dots,\ell_n$ of $L$ with signed stabilizers $g_t$, and let $\mathrm{syn}(q)=(\omega(q,\ell_t))_t$. This map is linear with kernel $L^\perp=L$.
- *Basis.* The commuting independent $g_t$ have $2^n$ one-dimensional joint eigenspaces. Choose unit vectors $b_z$ in them, with sign pattern $z$ and $b_0=\phi_0$. For a Pauli $Q$ with vector $q$, $g_tQ\phi_0=(-1)^{\omega(q,\ell_t)}Qg_t\phi_0$, so $Q\phi_0$ is a unit multiple of $b_{\mathrm{syn}(q)}$. Each $b_z$ is a stabilizer state with Lagrangian $L$.
- *Expansion.* Expanding the product of the $R_{Q_j}$ gives $\phi_d=2^{-d/2}\sum_S(-i)^{|S|}Q_S\phi_0$, where $Q_S$ is the ordered product over $S$, a phase times $W(\sum_Sq_j)$. With $y_j=\mathrm{syn}(q_j)$ and $z(S)=\sum_Sy_j$, this reads $\phi_d=\sum_zc_zb_z$ with $c_z=2^{-d/2}\sum_{S:z(S)=z}\theta_S$, $|\theta_S|=1$, and $\theta_\emptyset=1$.
- *Count.* If $\phi$ is a unit stabilizer state with $D(L_\phi,L)=\delta$, then by S44620(1) each $|\langle b_z,\phi\rangle|$ is $0$ or $2^{-\delta/2}$. By Parseval exactly $2^\delta$ are nonzero.

"No nonempty $S$ has $\sum_Sq_j\in L$" says the $y_j$ are independent, that is, $S\mapsto z(S)$ is injective.
- *Independent.* Each nonzero $c_z$ has one term, of modulus $2^{-d/2}$. By the count, $D(L,L_{\phi_d})=d$, and $\langle\phi_0,\phi_d\rangle=c_0=2^{-d/2}\theta_\emptyset=2^{-d/2}$.
- *Dependent.* The nonzero $c_z$ have $z$ in a span of dimension $r<d$. By the count, $2^{D(L,L_{\phi_d})}\le2^r$, so $D<d$.

In both cases $D\le d$. $\square$

#### Proof of item 1

Let $w$ be the lowest common ancestor and $u=x_0,x_1,\dots,x_a=w,\dots,x_d=v$ the tree path.
- Going up, $\psi_{x_{j+1}}=R_{P_{x_j}}^\dagger\psi_{x_j}=R_{-P_{x_j}}\psi_{x_j}$. Going down, $\psi_{x_{j+1}}=R_{P_{x_{j+1}}}\psi_{x_j}$. So $\psi_{x_0},\dots,\psi_{x_d}$ is a path as in Lemma 2, with signed Paulis $\pm P_e$ for the edges $e$ of the path, and Lemma 2 gives the first claim.
- For the second claim, write $\psi_u=R_\alpha\psi_w$ and $\psi_v=R_\beta\psi_w$, products of rotations over the edges below $w$ on each side. Then $\langle\psi_u,\psi_v\rangle=\langle\psi_w,R_\alpha^\dagger R_\beta\psi_w\rangle$.
- Expanding each factor $(I\pm iP_e)/\sqrt2$ gives $2^{-d/2}\sum_S\theta_S\langle\psi_w,Q_S\psi_w\rangle$, over sets $S$ of path edges, with $|\theta_S|=1$, $\theta_\emptyset=1$, and $Q_S$ a phase times $W(\sum_Sp_e)$.
- By hypothesis and Lemma 1, every term with $S\ne\emptyset$ vanishes, leaving $2^{-d/2}$. $\square$

#### Lemma 3 (tree-Markov matrices)

Let $M_{uv}=\rho^{d_T(u,v)}$ with $0<\rho<1$, and let $\Pi$ be the $V\times V$ matrix with $\Pi_{v,p(v)}=1$ for $v\ne r$ and all other entries $0$. Put $N=I-\rho\,\Pi$ and $E=\mathrm{diag}(e_v)$, with $e_r=1$ and $e_v=1-\rho^2$ for $v\ne r$. Then $NMN^{\mathsf T}=E$. Hence $M^{-1}=N^{\mathsf T}E^{-1}N$ and, for $k\ge2$,
$$\lambda_{\min}(M)\ge\frac{1-\rho^2}{(1+\rho\sqrt\Delta)^2}.$$

*Proof.* Let $\mathrm{sub}(v)$ be the set of descendants of $v$, including $v$; it contains every child of each of its vertices.
- *Rows of $NM$.* $(NM)_{vx}=M_{vx}-\rho M_{p(v)x}$ for $v\ne r$. If $x\notin\mathrm{sub}(v)$, the path from $x$ to $v$ passes through $p(v)$, so $M_{vx}=\rho M_{p(v)x}$ and the entry is $0$. If $x\in\mathrm{sub}(v)$, then $d_T(p(v),x)=d_T(v,x)+1$ and the entry is $(1-\rho^2)\rho^{d_T(v,x)}$. Also $(NM)_{rx}=\rho^{d_T(r,x)}$. So $(NM)_{vx}=e_v\rho^{d_T(v,x)}\,[x\in\mathrm{sub}(v)]$ for every $v$.
- *Columns.* $(NMN^{\mathsf T})_{vy}=(NM)_{vy}-\rho(NM)_{v,p(y)}$ for $y\ne r$, and $=(NM)_{vr}$ for $y=r$.
  - For $y=v$ this is $e_v$, since $p(v)\notin\mathrm{sub}(v)$.
  - For $y\in\mathrm{sub}(v)\setminus\{v\}$, $p(y)\in\mathrm{sub}(v)$ and $d_T(v,p(y))=d_T(v,y)-1$, so it is $e_v(\rho^{d}-\rho\cdot\rho^{d-1})=0$.
  - For $y\notin\mathrm{sub}(v)$, also $p(y)\notin\mathrm{sub}(v)$ (or $y=r\ne v$), so it is $0$.
- *Inverse and floor.* $N$ is unit triangular in an order listing parents before children, hence invertible, and $M^{-1}=N^{\mathsf T}E^{-1}N$. $\Pi^{\mathsf T}\Pi$ is diagonal with entry at $x$ equal to the number of children of $x$, since each row of $\Pi$ has at most one $1$. So $\|\Pi\|=\sqrt\Delta$ and $\|N\|\le1+\rho\sqrt\Delta$. With $\|E^{-1}\|=(1-\rho^2)^{-1}$ for $k\ge2$, $\|M^{-1}\|\le(1+\rho\sqrt\Delta)^2/(1-\rho^2)$. $\square$

#### Proof of item 2

$G=M$ with $\rho=2^{-1/2}$.
- For $k\ge2$, Lemma 3 gives $\lambda_{\min}\ge\frac12/(1+\sqrt{\Delta/2})^2$. Since $(1+x)^2\le2(1+x^2)$, this is at least $\frac12/(2+\Delta)=1/(2\Delta+4)$. For $k=1$, $G=(1)$.
- The upper bound is the largest row sum.
- A sublist has a principal submatrix as its Gram matrix, and by Cauchy interlacing its smallest eigenvalue is at least $\lambda_{\min}(G)$. $\square$

#### Lemma 4 (a step with nonzero overlap is a rotation)

Let $\psi,\phi$ be unit stabilizer states with $D(L_\psi,L_\phi)=1$ and $\langle\psi,\phi\rangle\ne0$. Then $\phi=e^{i\alpha}R_P\psi$ for a signed Pauli $P$ and a real $\alpha$.

*Proof.* Put $L=L_\psi$, $L'=L_\phi$, $K=L\cap L'$ (dimension $n-1$).
- *Choice of $P$.* Pick $v'\in L'\setminus K$. Then $v'\notin L$, and $K\subseteq L\cap v'^\perp$, which has dimension $n-1$ since $v'\notin L^\perp$; so $K=L\cap v'^\perp$. Choose $\ell_0\in L$ with $\omega(v',\ell_0)=1$, and let $P=W(p)$ with $p=v'+\ell_0$. Since $L$ is isotropic, $\omega(p,\ell)=\omega(v',\ell)$ for $\ell\in L$, so $p\notin L$ and $L\cap p^\perp=K$.
- *Lagrangian of $R_P\psi$.* For a signed stabilizer $g$ of $\psi$: if $g$ commutes with $P$, then $R_PgR_P^\dagger=g$. If it anticommutes, then $(I-iP)g(I+iP)/2=-iPg$, with vector $p+\ell$. So $L_{R_P\psi}=K+\langle p+\ell_0\rangle=K+\langle v'\rangle=L'$.
- *Two candidates.* By Lemma 1, $\langle\psi,P\psi\rangle=0$. So $\langle\psi,R_P\psi\rangle=2^{-1/2}$, and similarly for $R_{-P}\psi=iP\,R_P\psi$, which also has Lagrangian $L'$. Moreover $\langle R_P\psi,R_{-P}\psi\rangle=\frac12\langle\psi-iP\psi,\psi+iP\psi\rangle=\frac12(1-1)=0$.
- *Conclusion.* The unit stabilizer states with Lagrangian $L'$ are, up to phase, an orthonormal basis $\{b'_z\}$, the joint eigenbasis of the stabilizers of $\phi$. By S44620(1) and Parseval, exactly $2^1$ of them have nonzero overlap with $\psi$. $R_P\psi$ and $R_{-P}\psi$ are two such, orthogonal, so they are these two up to phase. $\phi$ is one of the $b'_z$ up to phase, with nonzero overlap, hence $\phi=e^{i\alpha}R_{\pm P}\psi$. $\square$

#### Proof of item 3

Set $\psi_r=\phi_r$. Going down the tree, Lemma 4 gives $\phi_v=e^{i\alpha}R_{P_v}\phi_{p(v)}$. Put $\psi_v=R_{P_v}\psi_{p(v)}$. By induction $\phi_v=e^{i\beta_v}\psi_v$, a rotation tree with $L_{\psi_v}=L_{\phi_v}$. So the second hypothesis is $D(L_u,L_v)=d_T(u,v)$, and items 1 and 2 apply to $(\psi_v)$. The Gram matrix of $(\phi_v)$ is $\Theta^*G\Theta$ with $\Theta=\mathrm{diag}(e^{i\beta_v})$ unitary, so it has the same spectrum; the same holds for every sublist, with the corresponding principal submatrix of $\Theta$. (The first hypothesis $D=1$ on edges is already implied by the second.) For HF, $\Delta\le k-1$ gives $\lambda_{\min}\ge1/(2k+2)\ge1/(4k)$, and the frame has $k\le4k$ states. $\square$

#### Proof of item 4

Fix $u\ne v$ with lowest common ancestor $w$ and $d=d_T(u,v)\le h$. $L_w$ depends only on the $P_x$ for $x$ on the path from $r$ to $w$. The edges of the $u$–$v$ path lie below $w$, so their vectors are independent of $L_w$ and uniform on $\mathbb F_2^{2n}$.
- For a fixed nonempty set $S$ of them, $\sum_Sp_e$ is uniform and independent of $L_w$, so $\Pr[\sum_Sp_e\in L_w]=2^n/4^n=2^{-n}$.
- A union bound over fewer than $2^d$ sets $S$ and fewer than $k^2/2$ pairs gives failure probability below $k^22^{h-n-1}\le2^{-5}$, when $n\ge h+2\log_2k+4$.
- Otherwise the second criterion of item 1 holds for every pair, so $G_{uv}=2^{-d_T(u,v)/2}$ for all $u,v$. $\square$

### Remarks

- **What is new.** The list itself is a frame, of $k$ states with smallest Gram eigenvalue at least $1/(2\Delta+4)$, for every branching pattern and with no dependence on $n$. A star of $r$ arms that leave one state in independent directions is covered with floor $1/(2r+4)$, and so is any tree, provided all tree paths are geodesic and adjacent states overlap. The pending S45980 (pull request 180) frames stars by atoms at size $(kn)^{O(r)}$. The pending S46060 (pull request 182) is the path case with local hypotheses.
- **Cohesion.** Adjacent states are at distance $1$. As in S46060's remark, any partition of the Lagrangians into two or more classes has adjacent vertices in different classes, and pairing rank is at most $1$ there. So these lists are $\tau$-cohesive (S45300) for every $\tau>1$.
- **Geodesic is equivalent.** By S44620(1), $|\langle\psi_u,\psi_v\rangle|=2^{-D(L_u,L_v)/2}$ when nonzero, so $G_{uv}=2^{-d_T(u,v)/2}$ forces $D(L_u,L_v)=d_T(u,v)$. For rotation trees the hypothesis of item 2 is therefore equivalent to every tree path being geodesic. (Also, $\|\Pi\|=\sqrt\Delta$ in Lemma 3 holds for every $k$; only $\|E^{-1}\|$ needs $k\ge2$.)
- **Referee note.** The cohesion remark above was not checked by the referee of S46140 and should not be cited on its strength.
- **Why trees.** The proof uses only that $G_{uv}=\rho^{d(u,v)}$ for the tree metric. The factorisation $NMN^{\mathsf T}=E$ is the Markov property along tree paths, and the argument does not apply to metrics with cycles.
- **Not covered.**
  - Adjacent states with zero overlap, that is Pauli corrections: there the hypothesis of item 3 fails at an edge.
  - Families whose Lagrangian distances are not a tree metric.
  - General lists.
