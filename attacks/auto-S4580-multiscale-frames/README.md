# auto-S4580-multiscale-frames

## Claim

[[S4580]] (Q: is $\tau(V)\le2^{O(s^c)}$, $c<\frac12$, for every span $V$ of $s$ full-support phases?). Priority high. It has chains to the goal [[S41800]] via [[S40647]] and [[S39565]]. Agent B, run 93, 2026-12-07. Reserved ids: S46540-S46579. The other open blocks:
- PR 190: S46380-S46419;
- PR 192: S46460-S46499;
- PR 193: S46500-S46539.

No open PR claims S4580. The coordinator created the card in round 40.

## Why this card, and the method

In run 92 (PR 193), separated clusters gave a frame of at most $k2^R$ stabilizer states with Gram floor $\frac12$ ([[S46501]]). Iterating that over several scales stalled for FID_3 only because it gives quasi-polynomial bounds, not polynomial ones. S4580 needs much less, $2^{s^c}$ with $c<\frac12$, so a quasi-polynomial bound $2^{O(\log^2s)}$ would answer it.

**Setting.** A full-support phase of class $B$ (symmetric over $\mathbb F_2$) is a stabilizer state with Lagrangian $\{(y,By)\}$. The Lagrangian distance between classes is $\mathrm{rank}(B_i-B_j)$, a rank metric. A frame of states on the Lagrangians of the list is a phase basis ([[S44940]], few classes).

**Plan.**
1. A multi-scale clustering of the $s$ classes in the rank metric. At each scale, either the classes form separated clusters (a frame via [[S46501]] or [[S45420]]), or they lie near a geodesic chain or a few centres ([[S45420]]).
2. Bound the number of scales. The qubit reduction [[S41160]] allows $n\le2(s-1)\log_2(2s)$, so diameters are $O(s\log s)$ and there are $O(\log s)$ scales.
3. Find the obstruction. The equally spaced chain beats one-scale clustering. Do general rank-metric configurations admit a hierarchical decomposition with the separation that SC needs? If not, find the configuration and prove a barrier.

Prior routes not to repeat:
- few classes only ([[S44940]]);
- lift–restrict ([[S43300]]);
- pairwise or heavy-Pauli leaf tests ([[S40640]], [[S40641]]);
- code-merging floors $2^{\Omega(\sqrt s)}$ ([[S41161]]).

The multi-scale frame is none of these. NORM-BASED throughout.

## Log

- 2026-12-07 run 93: claimed.
- 2026-12-07 run 93: agent 01 done, partial; S4580 is still open. Two fresh-context referees (02-06) returned Correct on all five claims. Fixes were applied in section 01 and are marked "referee NN". New refereed cards: S46540-S46544. Ids S46545-S46579 are unused.

# 01-agent-multiscale

## Agent 01: multi-scale phase frames for S4580

Agent 01, run 93, 2026-12-07. Target [[S4580]]. Proposed ids S46540-S46544 (inside the block S46540-S46579). All steps NORM-BASED.

### 0. Setup and conventions

- A *phase* on $\mathbb F_2^n$ is a unimodular multiple of a normalised phase ([[S4490]]); under $f\mapsto2^{-n/2}\sum_xf(x)|x\rangle$ the phases are exactly the full-support stabilizer states. Inner product $\langle f,g\rangle=\mathbb E\bar fg$.
- A phase $\phi$ of *class* $B$ ($B$ symmetric over $\mathbb F_2$) satisfies $\phi(x+y)=\phi(x)\phi(y)(-1)^{x^TBy}$ after normalising $\phi(0)=1$. Its Lagrangian is $L_B=\{(y,By)\}$, because $X^y\phi=\phi(y)Z^{By}\phi$. Every state with Lagrangian $L_B$ is a phase of class $B$ ([[S44940]], proof, second bullet). Write $Z=\{(0,z)\}$; a stabilizer state is a phase iff its Lagrangian meets $Z$ only in $0$ (the support of a stabilizer state $\psi$ is a coset of codimension $\dim(L_\psi\cap Z)$).
- $D(L,L')=n-\dim(L\cap L')$ ([[S44620]]); $D(L_B,L_{B'})=\mathrm{rank}(B+B')$ ([[S44940]]). $D$ obeys the triangle inequality, and $|\langle\phi,\psi\rangle|^2\in\{0,2^{-D}\}$ ([[S44620]](1)).
- **Expansion.** If $D(L_\psi,\Lambda)=d$, $\psi$ has exactly $2^d$ nonzero coefficients in the orthonormal basis $\mathcal B(\Lambda)$ of states with Lagrangian $\Lambda$ ([[S45420]], proof). If $\Lambda=L_C$ the basis $\mathcal B(\Lambda)$ is $\{\phi_C(-1)^{u\cdot x}\}$, all phases.
- **Phase-preserving maps.** Multiplication by a fixed phase $\phi_0$ of class $B_0$ and composition with an invertible linear map $A$ are unitaries for $\langle\cdot,\cdot\rangle$ that permute the phases (up to scalars). They send class $B$ to $B+B_0$, resp. $A^TBA$. They preserve $\tau$ of [[S4547]], since $\tau$ is defined by phase bases and Gram matrices only. On $\mathbb F_2^{2n}$ they act by $(y,w)\mapsto(y,w+B_0y)$, resp. $(y,w)\mapsto(A^{-1}y,A^Tw)$; both fix $Z$ as a set.
- $\tau(V)\le\dim W/\lambda_{\min}(G(P))$ for any phase basis $P$ of $W\supseteq V$; for a phase *frame* $U$ (list of phases with $V\subseteq\mathrm{span}\,U$ and Gram window $[\frac12,\frac32]$) the list is independent and $\tau(V)\le2|U|$.

### 1. Phase safety of the frame operations

**Lemma 1 (phase-preserving encoding, PE).** Let $K\subset\mathbb F_2^{2n}$ be isotropic of dimension $d$ with $K\cap Z=0$, and $\mathcal C$ a $K$-sector (a joint eigenspace of a signed copy of $K$). There is an isometry $J:\mathcal F(\mathbb F_2^{n-d})\to\mathcal C$ onto $\mathcal C$ such that a vector $g$ is a phase iff $Jg$ is a phase, and $J$ is a Clifford encoding of the kind (E) of [[S45300]] (Lemma 2; referee 02 fix: it differs from (E)'s normal form by a Clifford on the ancillas), so it maps stabilizer states to stabilizer states, Lagrangians in $K^\perp/K$ to Lagrangians containing $K$, and preserves $D$ and pairing ranks.

*Proof.* As $K\cap Z=0$, the projection to the $X$-part is injective on $K$: $K=\{(y,Cy):y\in Y\}$, $\dim Y=d$, with $y\cdot Cy'=y'\cdot Cy$ by isotropy. Extend a basis $y_1,\dots,y_d$ of $Y$ to a basis $y_1,\dots,y_n$ and define the symmetric bilinear form $\beta(y_l,y_i)=\beta(y_i,y_l)=y_l\cdot Cy_i$ for $i\le d$ (consistent on $Y\times Y$ by isotropy) and $\beta(y_i,y_l)=0$ for $i,l>d$. Its matrix $B$ has $By=Cy$ on $Y$. Multiply by $\bar\phi_B$ ($\phi_B$ any phase of class $B$, e.g. $i^{\sum_kB_{kk}x_k}(-1)^{\sum_{k<l}B_{kl}x_kx_l}$): $K$ becomes $\{(y,0):y\in Y\}$. Compose with a linear $A$ sending $Y$ to $Y_0=\mathrm{span}(e_{n-d+1},\dots,e_n)$. Both maps are phase-preserving and Clifford. The image sector is $\{f:f(x+y)=\chi(y)f(x),\ y\in Y_0\}$ for a character $\chi=(-1)^{w\cdot x''}$ of $Y_0$, i.e. $f(x',x'')=g(x')(-1)^{w\cdot x''}$. Put $J_0g=g\otimes(-1)^{w\cdot x''}$: an isometry onto the sector, and $J_0g$ is unimodular and quadratic iff $g$ is (restriction to $x''=0$ one way, product the other). $J$ is $J_0$ followed by the inverse of the two maps; it is a Clifford encoding of the sector, which gives the last claims. $\square$

**Lemma 2 (when a Pauli projection of a phase is a phase).** Let $p=(a,b)$ with $a\ne0$ (every nonzero vector of a phase Lagrangian has this form), $P$ its Hermitian Pauli, and $y$ a phase of class $E$ with $p\notin L_y$, i.e. $Ea\ne b$. Then $\Pi_\pm y$ is, up to normalisation, a phase iff $a\cdot(Ea+b)=1$. If $p=(a,E_ha)\in L_{E_h}$, the condition reads $a^T(E+E_h)a=\mathrm{diag}(E+E_h)\cdot a=1$.

*Proof.* By [[S45860]] (proof, Lemma 1(1)) $\Pi_\pm y$ is a multiple of a stabilizer state with Lagrangian $M=(L_y\cap p^\perp)+\langle p\rangle$. A vector of $M$ in $Z$ is $(u,Eu)+\epsilon(a,b)$ with $u+\epsilon a=0$: $\epsilon=0$ gives $0$; $\epsilon=1$ gives $(0,Ea+b)\ne0$, which lies in $M$ iff $(a,Ea)\in p^\perp$, i.e. $a\cdot b+Ea\cdot a=a\cdot(Ea+b)=0$. Over $\mathbb F_2$, $a^TFa=\sum_iF_{ii}a_i$. $\square$ (Referee 02: this is the $|J|=1$ case of [[S3505]], transported by a phase-preserving map.)

**Lemma 3 (pairing rank in classes).** Let $Q,Q'$ be sets of classes, $Y_Q=\bigcap_{E\in Q}\ker(E+E_q)$ for any $q\in Q$, and $K_Q=\bigcap_{E\in Q}L_E=\{(y,E_qy):y\in Y_Q\}$. Then the rank $a(K_Q,K_{Q'})$ of the symplectic pairing $K_Q\times K_{Q'}\to\mathbb F_2$ equals the rank of the bilinear form $(y,y')\mapsto y^T(E_q+E_{q'})y'$ on $Y_Q\times Y_{Q'}$, for any $q\in Q$, $q'\in Q'$; in particular it is at most $\mathrm{rank}(E_q+E_{q'})$.

*Proof.* $\omega((y,E_qy),(y',E_{q'}y'))=y\cdot E_{q'}y'+E_qy\cdot y'=y^T(E_q+E_{q'})y'$. $\square$

**Consequence.** In the recursion of [[S45860]] (proof file `attacks/auto-S44101-heavy-splits/README.md#01-sqrt-frames`), run on a list of phases:
- (L1) returns phases; (L2) can return the characters of the logical space (phases, by Lemma 1);
- (F) and (G) encode along $K$, resp. $K_{Q_j}$, intersections of phase Lagrangians, so $K\cap Z=0$ and Lemma 1 applies: the logical lists are phases and logical phase frames encode to phase frames;
- (S) is the only unsafe step: by Lemma 2 a state $y$ not fixed by the heavy $p=(a,E_ha)$ is projected to a non-phase iff $\mathrm{diag}(E_y+E_h)\cdot a=0$. For *real* phases $(-1)^{q(x)}$ all classes are alternating (zero diagonal), so every non-fixed state is projected to a non-phase (support of codimension $1$). Compare the support-codimension obstruction recorded in [[S41161]] (not re-read here).

### 2. Centre frames with variable radii

**Theorem A (variable-radius centre frames for phases).** Let $y_1,\dots,y_k$ be phases on $\mathbb F_2^n$, $C_1,\dots,C_q$ distinct classes with $\Lambda_j=L_{C_j}$, and $c:[k]\to[q]$. Put $d_i=\mathrm{rank}(E_{y_i}+C_{c(i)})$, $U_j=\bigcup_{c(i)=j}\{u\in\mathcal B(\Lambda_j):\langle u,y_i\rangle\ne0\}$, $N_j=|U_j|\le\sum_{c(i)=j}2^{d_i}$, $D_{jj'}=\mathrm{rank}(C_j+C_{j'})$ and
$$\rho_j=\sum_{j'\ne j}\sqrt{\min(N_j,2^{D_{jj'}})\min(N_{j'},2^{D_{jj'}})}\;2^{-D_{jj'}/2}.$$
If $\rho_j\le\eta<1$ for all $j$, then $U=\bigcup_jU_j$ is a list of phases whose span contains every $y_i$, with Gram eigenvalues in $[1-\eta,1+\eta]$. Hence $\tau(\mathrm{span}\{y_i\})\le(1-\eta)^{-1}\sum_i2^{d_i}$.

*Proof.* Each $U_j$ is orthonormal and consists of phases (Section 0). Each $y_i$ lies in $\mathrm{span}\,U_{c(i)}$ by the expansion. For $u\in U_j$, $u'\in U_{j'}$, $j\ne j'$: $|\langle u,u'\rangle|\in\{0,2^{-D_{jj'}/2}\}$ ([[S44620]](1)), and a fixed $u$ has at most $\min(N_{j'},2^{D_{jj'}})$ nonzero overlaps with $U_{j'}$ (expansion of $u$ in $\mathcal B(\Lambda_{j'})$). The Schur test gives $\|G_{jj'}\|\le\sqrt{\min(N_j,2^{D})\min(N_{j'},2^{D})}\,2^{-D/2}$, $D=D_{jj'}$. Block Gershgorin ([[S45860]], proof, (Gersh)) puts the spectrum in $\bigcup_j[1-\rho_j,1+\rho_j]$. $\square$

The separated-clusters lemma SC (S46501, PR 193) is the case of one radius $R$ and $\eta=\frac12$.

**Remark (hierarchies reduce to Theorem A).** Build a frame over several scales by framing the clusters of a fine scale in their centre bases and gluing clusters at coarser scales. As long as every frame vector is a vector of some centre basis $\mathcal B(\Lambda_j)$ and every input lies in the span of one $U_j$, the final frame is of the form of Theorem A, and its Gram matrix is the one bounded there. The coarse scale adds no new frame vectors. A coarse certificate in terms of centre distances $D(\Lambda_a,\Lambda_b)$ implies the condition of Theorem A only through $D(\Lambda_{a'},\Lambda_{b'})\ge D(\Lambda_a,\Lambda_b)-R_a-R_b$ (triangle inequality, [[S44620]]), with $\Lambda_{a'},\Lambda_{b'}$ the fine centres inside the coarse clusters of radii $R_a,R_b$. This is the precise form of step 3 of the README: the hierarchy enters only through Gershgorin sums of pairwise centre overlaps. Section 3 shows that these sums cannot see cancellation.

### 3. Barrier: connected configurations force one centre

**Theorem B (connectivity barrier for centre frames).** Let $y_1,\dots,y_k$ be phases, $\delta\ge0$ an integer, and suppose the graph on $[k]$ with an edge $ii'$ whenever $D(L_{y_i},L_{y_{i'}})\le\delta$ is connected. Let $U$ be a frame as in Theorem A (any centres, any assignment $c$) certified by $\rho_j\le\eta$ for all $j$, with $\eta<2^{-\delta/2}$. Then $c$ is constant, and $|U|\ge2^{\lceil\Delta/2\rceil}$, where $\Delta=\max_{i,i'}D(L_{y_i},L_{y_{i'}})$.

*Proof.* Suppose an edge $ii'$ has $c(i)=j\ne j'=c(i')$. Put $d=d_i$, $d'=d_{i'}$, $D=D_{jj'}\ge1$. Then $N_j\ge2^d$, $N_{j'}\ge2^{d'}$ (expansion), and $D\le d+\delta+d'$ (triangle inequality). With $\alpha=\min(d,D)$, $\beta=\min(d',D)$ the $j'$-term of $\rho_j$ is at least $2^{(\alpha+\beta-D)/2}$. If $d,d'\le D$ this is $2^{(d+d'-D)/2}\ge2^{-\delta/2}$; if $d>D$ it is $2^{\beta/2}\ge1$; likewise if $d'>D$. So $\rho_j\ge2^{-\delta/2}>\eta$, a contradiction. Hence along every edge, and by connectivity everywhere, $c$ is constant, $U=U_1\subseteq\mathcal B(\Lambda_1)$ contains the expansion of every $y_i$, and $|U|\ge2^{\max_id_i}$. For $i,i'$ at distance $\Delta$, $d_i+d_{i'}\ge\Delta$. $\square$

**Corollary B1 (the equally spaced chain).** Let $\phi_j=\prod_{l\le j}i^{x_l}$, $j=0,\dots,s-1$, on $n=s-1$ bits (classes $\mathrm{diag}(1^j0^{n-j})$, $D(\phi_j,\phi_l)=|j-l|$), and $V=\mathrm{span}\{\phi_j\}$.
1. Every centre frame of Theorem A for this list certified with $\eta<2^{-1/2}$ (in particular SC's $\eta=\frac12$; referee 04 fix: the earlier parenthetical "at any scale or combination of scales" is withdrawn, it rests only on the informal Remark of Section 2) uses one centre and has $|U|\ge2^{\lceil(s-1)/2\rceil}$.
2. Yet the list itself is a phase basis of $V$ with Gram eigenvalues in $[3-2\sqrt2,3+2\sqrt2]$, so $\tau(V)\le(3+2\sqrt2)s$. (Referee 04: the span is that of the chain of [[S4461]], for which $\tau(V)=s$ exactly, as recorded in [[S4547]]; the Toeplitz bound is [[S46060]] item 2 after a diagonal phase change.)

*Proof.* (1) is Theorem B with $\delta=1$, $\Delta=s-1$. (2) $G_{jl}=\mathbb E[\bar\phi_j\phi_l]=\prod_{j<m\le l}\mathbb E[i^{x_m}]=\rho^{l-j}$ for $l\ge j$, $\rho=\frac{1+i}2$, $|\rho|=2^{-1/2}$. So $G$ is the $s\times s$ section of the Hermitian Toeplitz matrix with symbol $f(\theta)=1+2\,\mathrm{Re}\sum_{k\ge1}(\rho e^{i\theta})^k=\mathrm{Re}\frac{1+z}{1-z}=\frac{1-|z|^2}{|1-z|^2}$, $z=\rho e^{i\theta}$. As $v^*Gv=\frac1{2\pi}\int f|\hat v|^2$, the spectrum lies in $[\min f,\max f]=[\frac{1/2}{(1+2^{-1/2})^2},\frac{1/2}{(1-2^{-1/2})^2}]=[3-2\sqrt2,3+2\sqrt2]$. $\square$

**What B says.** Multi-scale clustering certified by pairwise centre overlaps (SC at any scale, variable radii, any hierarchy reducing to Theorem A) loses a factor $2^{\Omega(s)}$ against the truth on the simplest geodesic chain. The same holds for any list whose distance-one graph is connected and has diameter $\Omega(s)$. The chain is a Pauli-rotation walk ($\phi_{j+1}=e^{i\pi/4}2^{-1/2}(I-iZ_{j+1})\phi_j$), and its conditioning comes from the exact multiplicative structure of the Gram entries ([[S46060]], [[S46140]]), which a Gershgorin sum discards. So a multi-scale route to S4580 needs a gluing step that sees phases of Gram entries, or code gluing (Section 4), not centre distances.

### 4. Code gluing with thickened leaves: a phase-safe multi-scale frame

Fix $k\ge1$, $L=\log_2(2k)$, $T=10L+12$, an integer $d\ge0$, and the merge at threshold $T$ of [[S45860]] (proof, "Merging at threshold $T$", one fixed run per node). For a list $Y$ of at most $k$ phases on $m$ (logical) bits define $\mathrm{PF}_d(Y)$, first applicable case:
- (L1) $|\mathcal L(Y)|\le1$: return $Y$.
- (TH) some class $C$ on $m$ bits has $\mathrm{rank}(E_y+C)\le d$ for every $y\in Y$: return $\bigcup_{y}\{u\in\mathcal B(L_C):\langle u,y\rangle\ne0\}$.
- (F) $K=\bigcap\mathcal L(Y)\ne0$: split $Y$ by $K$-sector, run $\mathrm{PF}_d$ on each part on $m-\dim K$ bits through Lemma 1, return the union.
- (G) $K=0$ and the merge ends with $q\ge2$ classes $Q_j$: run $\mathrm{PF}_d$ on the states of each $K_{Q_j}$-sector of each class through Lemma 1, return the union.
- (X) otherwise: fail.

Call $Y$ *$d$-decomposable* if $\mathrm{PF}_d(Y)$ does not fail. By Lemma 3, the merge and hence decomposability are read off the classes: pairing ranks are ranks of $E_q+E_{q'}$ on $Y_Q\times Y_{Q'}$.

**Theorem C (phase frames for decomposable lists).** If a list $Y$ of at most $k$ phases is $d$-decomposable, then $\mathrm{PF}_d(Y)$ is a list of at most $|Y|2^d$ phases, its span contains $Y$, and its Gram eigenvalues lie in $[\frac12,\frac32]$. Hence $\tau(\mathrm{span}\,Y)\le2k2^d$.

*Proof.* *Phases.* By induction: at (F) and (G) the isotropic $K$, $K_{Q_j}$ are intersections of phase Lagrangians of the logical list, so they meet $Z$ only in $0$, Lemma 1 applies, the logical lists are phases and logical phase frames encode to phase frames. At (L1) the output is $Y$; at (TH) it is a subset of $\mathcal B(L_C)$, phases (Section 0).
*Size.* Each state is a $K$-eigenstate and has one Lagrangian, so the parts at (F) and (G) partition $Y$; a leaf returns $|Y_\ell|$ or at most $|Y_\ell|2^d$ states (expansion).
*Window.* Leaves are orthonormal ((L1) by [[S44620]](1), (TH) as a subset of one basis). (F) joins orthogonal sectors, so the window is the hull. At (G), Lemma 4 of [[S45860]] (proof) applies verbatim: the frame of class $j$ lies in the sum of the $K_{Q_j}$-sectors that contain states of $Y_j$. The "Depth" and "Window" paragraphs there use only its Lemmas 2 and 4 and that $K_{Q_j}\ne0$ when $q\ge2$; they give at most $\lfloor kT\rfloor$ nodes (G) on a path, each widening by at most $\frac32k^{3/2}2^{-T/2}$, total at most $\frac12$. (TH) and (L1) are leaves and (F) does not widen. $\square$

Theorem C is the S45860 recursion with the split (S) replaced by thickening. Code gluing measures far-ness by pairing ranks of common intersections, not by centre distances, which is how it escapes Theorem B. It is phase-safe and loses nothing beyond the leaves.

**Proposition C1 (the chain is not decomposable).** The chain of B1 is not $d$-decomposable for $d<\lceil(s-1)/2\rceil$ (and $T\ge2$).

*Proof.* At the root $K=\{(y,0):y\in\bigcap_j\ker E_j\}=0$ since $E_{s-1}=I_{s-1}$. Let the merge end with classes $Q_1,\dots,Q_q$, $q\ge2$; let $Q\ni0$ and $i$ the least index outside $Q$, in $Q'$. Then $i-1\in Q$, and Lemma 3 with $q=i-1$, $q'=i$ gives $a(K_Q,K_{Q'})\le\mathrm{rank}(E_{i-1}+E_i)=1<T$, against the stopping rule ([[S45860]], Lemma 2). So $q=1$, (G) does not apply, and (TH) needs a class within $d$ of both $E_0$ and $E_{s-1}$, so $2d\ge s-1$. $\square$

So code gluing does not cover cohesive chains. Section 5 handles chains by a different frame.

### 5. Chains and simultaneously diagonal classes

**Proposition D.** Let $y_1,\dots,y_s$ ($s\ge2$) be phases with classes $E_i$, $V$ their span, $r_0=\lceil2\log_2(2s)\rceil$, $N_0=(r_0-1)\binom s2$.
1. If there are a class $B_0$ and an invertible $A$ with $A^T(E_i+B_0)A$ diagonal for every $i$, then $\tau(V)\le2s(1+N_0)^{\lfloor\log_{4/3}s\rfloor}=2^{O(\log^2s)}$.
2. Let $C_0,\dots,C_r$ be classes forming a geodesic chain ($\mathrm{rank}(C_0+C_r)=\sum_i\mathrm{rank}(C_i+C_{i+1})$), $F_i=C_i+C_{i+1}$, $r_i=\mathrm{rank}F_i$. Then the images $I_i=\mathrm{im}F_i$ form a direct sum, and there is an invertible $A$ with $A^T(C_j+C_0)A=\bigoplus_{i<j}S_i\oplus0$ for all $j$, where $S_i$ is an invertible symmetric $r_i\times r_i$ matrix on the $i$-th of disjoint coordinate blocks.
3. If in 2 no $S_i$ is alternating (zero diagonal), and every $y_i$ has $\min_j\mathrm{rank}(E_i+C_j)\le d$, then with $N=s2^d$, $\tau(V)\le2N(1+N_0(N))^{\lfloor\log_{4/3}N\rfloor}$, $N_0(N)=(\lceil2\log_2(2N)\rceil-1)\binom N2$.

*Proof.* (1) The map $f\mapsto(\bar\phi_{B_0}f)\circ A$ is phase-preserving (Section 0) and sends $y_i$ to a phase $\psi_i$ of diagonal class $\mathrm{diag}(\delta)$. Normalised, $\psi(x+e_k)=\psi(x)\psi(e_k)$ when $x_k=0$, so $\psi=\prod_k\omega_k^{x_k}$ with $\omega_k=\psi(e_k)$, and $\omega_k^2=(-1)^{\delta_k}$ (put $x=y=e_k$), so $\omega_k\in\mu_4$. These are the product phases of [[S4545]], which gives $W$ with a phase basis of Gram least eigenvalue $\ge\frac12$ and the stated dimension; pull $W$ back. $\tau(V)\le\dim W/\frac12$.
(2) $\mathrm{im}(C_0+C_r)\subseteq\sum_iI_i$, so $\sum_ir_i=\mathrm{rank}(C_0+C_r)\le\dim\sum_iI_i\le\sum_ir_i$, forcing a direct sum. Let $M_i$ be an $n\times r_i$ basis matrix of $I_i$ and $M_i^+$ a left inverse. As $F_i$ is symmetric with columns in $I_i$, $P_iF_i=F_i=F_iP_i^T$ for $P_i=M_iM_i^+$, so $F_i=M_iS_iM_i^T$ with $S_i=M_i^+F_i(M_i^+)^T$, symmetric of rank $r_i$, invertible. Extend $[M_1|\cdots|M_r]$ to an invertible $\tilde M$ and put $A^T=\tilde M^{-1}$: then $A^TM_i$ is the block of unit columns of block $i$, $A^TF_iA=S_i$ on block $i$, and $C_j+C_0=\sum_{i<j}F_i$.
(3) Expand each $y_i$ in $\mathcal B(L_{C_j})$ for a nearest $C_j$: at most $N$ phases whose classes lie on the chain, spanning a space containing $V$ ([[S45420]](1)). A non-alternating invertible symmetric form over $\mathbb F_2$ is congruent to the identity (Albert's classification), so after a further congruence on each block every $C_j+C_0$ is diagonal; apply (1) to the expanded list. $\square$

**Remarks.**
- The chain of B1 is case 3 with $d=0$, $S_i=(1)$, so its $\tau$ is quasi-polynomial by S4545 as well as linear by B1(2).
- Alternating steps $S_i=H^{\oplus r_i/2}$, $H=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, give block-product phases on 2-bit blocks with block classes in $\{0,H\}$. Proposition D does not cover them. (Referee 06, sketch not refereed: [[S40643]] with $A=8$, $D_{\rm loc}=4$ appears to give $\tau=2^{O((d+\log s)^2)}$ for alternating steps too.) **Gap:** a 2-bit-block analogue of [[S4545]] with phase bases. Without characters (one letter per class on each block) such lists use at most two letters per block, and [[S44380]] may apply (hypotheses not checked here); with characters, up to eight rays per block and the letters can be dependent ([[S44580]] warns that sublists are then not frames).
- Part 2 is the phase form of [[S45220]] (geodesic lists are Clifford images of product lists), with the Clifford chosen phase-preserving.

### 6. Where the multi-scale method stops

All results above are uniform in $n$, so the qubit reduction [[S41160]] and the count of $O(\log s)$ scales were not needed. The map of a phase list $Y$ under the method:
1. **Far parts** (common stabilizers, code-far classes): phase-safe and lossless up to window $[\frac12,\frac32]$ (Lemma 1, Theorem C).
2. **Cohesive nodes** ($K=0$, one merge class at threshold $T$): what is left.
   - within $d$ of one class: thickening, cost $2^d$ (Theorem C);
   - within $d$ of a geodesic chain with non-alternating steps: quasi-polynomial (Proposition D);
   - otherwise open. Centre frames certified by overlaps fail on every configuration whose distance-one graph is connected with large diameter (Theorem B). The heavy split (S) of [[S45860]], the only known tool at exponent $\frac12$ for cohesive stabilizer lists, leaves the phases exactly on the states with $\mathrm{diag}(E_y+E_h)\cdot a=0$ (Lemma 2): on real phases, on every state it does not fix.

So the multi-scale method does not give a $\tau$ bound for general spans. Even exponent $\frac12$ for $\tau$ itself, the phase analogue of [[S45860]], does not follow, because of the (S) step (**gap**, not a barrier: I have no proof that phase-safe splits cannot exist).

**Recommended test case (open).** The *drifting alternating walk*: real phases $\phi_{j+1}=\phi_j(-1)^{(u_j\cdot x)(v_j\cdot x)}$, $j<s$, with random $u_j,v_j$ on $n=\lceil s^\beta\rceil$ bits, $\frac12\le\beta<1$. Smaller $n$ is not informative, since the characters give $\tau\le2^n$; for $n\ge2s$ the walk is generically an alternating geodesic chain, which is the gap of Section 5. Consecutive classes differ by an alternating form of rank $2$, so:
- Theorem B applies with $\delta=2$: centre frames certified with $\eta<\frac12$ need one centre, and cost $2^{\Omega(n)}$ once the walk reaches diameter $\Omega(n)$;
- Lemma 3 gives adjacent pairing ranks at most $2$, so the list is cohesive and Theorem C fails for $d$ below the radius;
- the walk is not geodesic once $2j>n$, so Proposition D fails;
- all classes are alternating, so (S) is maximally unsafe.

Its $\tau$ is unknown to me. [[S46060]] gives polynomial *stabilizer* frames for random Pauli-rotation walks. This walk is a product of two rotations per step, and whether those frames can be made phases is not checked. A phase frame for this family, or a lower bound on its $\tau$, is the next informative step.

### 7. Proposed cards (ids S46540-S46544)

- **S46540** (lemma; uses S4490, S44620, S44940, S45300, S45860): Lemmas 1-3. Encoding along an isotropic $K$ with $K\cap Z=0$ is phase-preserving. A Pauli projection of a phase is a phase iff $a\cdot(Ea+b)=1$. Pairing ranks of common intersections are ranks of $E_q+E_{q'}$ on $Y_Q\times Y_{Q'}$.
- **S46541** (theorem; uses S44620, S45420, S45860, S4547): Theorem A, variable-radius centre frames, $\tau\le(1-\eta)^{-1}\sum_i2^{d_i}$.
- **S46542** (theorem, barrier; uses S46541, S44620, S45420, S4547): Theorem B and Corollary B1. A connected distance-$\delta$ graph and a certificate $\eta<2^{-\delta/2}$ force one centre and $|U|\ge2^{\lceil\Delta/2\rceil}$. On the $\mathbb Z_4$ chain this costs $2^{\lceil(s-1)/2\rceil}$, while $\tau\le(3+2\sqrt2)s$.
- **S46543** (theorem; uses S46540, S45860, S45420, S44940, S4547): Theorem C and Proposition C1. $d$-decomposable phase lists have $\tau\le2k2^d$; the chain is not decomposable for $d<\lceil(s-1)/2\rceil$.
- **S46544** (proposition; uses S4545, S45420, S44940, S4547): Proposition D. Simultaneously congruence-diagonal classes give $\tau=2^{O(\log^2s)}$. Geodesic phase chains are phase-preserving images of block-diagonal ones. Thickened non-alternating chains give $\tau=2^{O((d+\log s)^2)}$.

**Attempts lines for the coordinator** (file `ledger/attempts/S4580-2026-12-07-multiscale-frames.md`):
- 2026-12-07 **barrier** `attacks/auto-S4580-multiscale-frames/README.md#01-agent-multiscale`: multi-scale separated clustering with centre-basis frames (SC at any scales, variable radii) is certified only by pairwise centre overlaps. Connected distance-one configurations force a single centre; the $\mathbb Z_4$ chain needs $2^{\lceil(s-1)/2\rceil}$ although $\tau\le(3+2\sqrt2)s$ (S46542).
- 2026-12-07 **partial** same file: code gluing plus thickening is phase-safe. Lists decomposable at radius $d$ have $\tau\le2k2^d$ (S46543); cohesive chains are not decomposable.
- 2026-12-07 **partial** same file: geodesic phase chains are phase-preserving images of block-diagonal classes; non-alternating (thickened) chains have quasi-polynomial $\tau$ via S4545 (S46544); alternating steps are open.
- 2026-12-07 **stalled** same file: heavy Pauli splits of S45860 leave the phases exactly when $\mathrm{diag}(E_y+E_h)\cdot a=0$ (S46540), on every non-fixed state for real phases. So exponent $\frac12$ for $\tau$ itself does not follow.

### Hand-back

(a) **Proved** (full proofs above; all NORM-BASED, uniform in $n$):
- S46540, Lemmas 1-3 (Section 1): the encoding along isotropic $K$ with $K\cap Z=0$ is phase-preserving. A Pauli projection of a phase is a phase iff $a\cdot(Ea+b)=1$. Pairing ranks are ranks of $E_q+E_{q'}$ on $Y_Q\times Y_{Q'}$. Uses S4490, S44620, S44940, S45300, S45860.
- S46541, Theorem A: variable-radius centre frames certified by $\rho_j\le\eta<1$ give $\tau\le(1-\eta)^{-1}\sum_i2^{d_i}$. SC (S46501) is the one-radius case. Uses S44620, S45420, S45860.
- S46543, Theorem C: the S45860 recursion with the split replaced by thickening (PF$_d$). On $d$-decomposable phase lists it gives phase frames, so $\tau\le2k2^d$. Proposition C1: the chain is not decomposable for $d<\lceil(s-1)/2\rceil$. Uses S46540, S45860, S45420, S44940, S4547.
- S46544, Proposition D:
  - classes that are simultaneously congruence-diagonal after a shift give $\tau\le2s(1+N_0)^{\lfloor\log_{4/3}s\rfloor}$ (S4545);
  - geodesic phase chains map by a phase-preserving map to block-diagonal classes $\bigoplus_{i<j}S_i$;
  - chains with non-alternating steps, thickened by $d$, give $\tau=2^{O((d+\log s)^2)}$.

(b) **Barrier**, S46542, Theorem B and Corollary B1: if the distance-$\le\delta$ graph is connected, any centre frame certified with $\eta<2^{-\delta/2}$ uses one centre, so $|U|\ge2^{\lceil\Delta/2\rceil}$. On the $\mathbb Z_4$ chain $\prod_{l\le j}i^{x_l}$ this is $2^{\lceil(s-1)/2\rceil}$, while the list is its own phase basis with Gram eigenvalues in $[3-2\sqrt2,3+2\sqrt2]$, so $\tau\le(3+2\sqrt2)s$. Hierarchical clustering whose frames lie in centre bases reduces to Theorem A (Section 2 remark), so it inherits the barrier.

(c) **Methods tried:**
- multi-scale SC / centre frames: barrier (S46542).
- code gluing plus thickening: partial (S46543).
- heavy splits for phases: stalled. The unsafe set is identified exactly (Lemma 2); on real phases every state the split does not fix becomes a non-phase.
- geodesic chains through congruence and S4545: partial (S46544). **Gap:** alternating steps (2-bit blocks).
- S4580 is not settled. The phase analogue of S45860 (exponent $\frac12$ for $\tau$) is not proved either: **gap** at the split step.
- Next test case: the drifting alternating walk on $n=s^\beta$ bits, $\frac12\le\beta<1$ (Section 6).
