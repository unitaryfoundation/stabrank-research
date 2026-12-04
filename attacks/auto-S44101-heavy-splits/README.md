# auto-S44101-heavy-splits

Agent E, run 74, 2026-12-04. Claim S44101 (Conj HF_qp). Ids reserved S45860-S45899.

## Card and why

S44101 (HF_qp): every list of $k$ unit stabilizer states has a frame of $2^{\mathrm{polylog}\,k}$ unit stabilizer states with $\lambda_{\min}\ge2^{-\mathrm{polylog}\,k}$. Chain to the goal: S44102 -> S39565 -> S41811 -> S41800 (all refereed). On `main`: S45180 (frames $k(16L^2k^2)^{L-1}$ for $L$ Lagrangians, so $2^{O(k\log k)}$ in general), S45220 (geodesic chains), S45300-S45302 (far gluing; reduction to cohesive lists S45301), S45420 (thickening), S45700-S45702 (uniformity in $n$ is free).

No general bound below $2^{O(k\log k)}$ is carded. The target of this claim is a general unconditional bound $2^{O(\sqrt k\,\mathrm{polylog}\,k)}$, a weaker form of S44101 that reaches the exponent $\frac12$ of the known extent bound S2301 ($\log_2\mathcal S_{\rm opt}(k)\le12\sqrt{k\log_2(2k)}$).

## Method

1. **Lossless Pauli splits.** For a Pauli $P$ the two eigenspaces are orthogonal stabilizer codes. Projecting the list onto them gives two lists on $n-1$ logical qubits; frames of the two glue with no loss (block-diagonal Gram). A state whose Lagrangian contains $P$ goes to one side only.
2. **Heavy vectors in single-class lists.** Every node $Q$ of the merge tree at threshold $T$ has $\mathrm{codim}\,K_Q\le(|Q|-1)T$. So on $m$ logical qubits, with no common vector, some nonzero vector lies in more than $m/(2T)$ Lagrangians (Lemma 3 below).
3. **Recursion.** Split cohesive lists by heavy vectors, re-split into far classes (S45300) after each step, and stop at $m\le\mu$ (orthonormal basis of the sector, $2^\mu$ states). Count leaves.

## Log

- Run 74: claim opened (PR 177); skeleton written.
- Run 74: proved S45860 (`README.md#01-sqrt-frames`). Every list of $k$ stabilizer states has a frame of $2^{50\sqrt k\log_2(2k)}$ states with window $[\frac12,\frac32]$, uniformly in $n$. Lemma 3 needed no leaf from S45180: in a single class with no common vector, the root of the merge tree has $m\le(r-1)T$, so $r>\lceil m/T\rceil$ automatically. Sent to a fresh-context referee.

## Next

- The exponent is stuck at $\frac12$ because a split removes an absolute $m/(2T)$ states. To reach HF_qp, find a dichotomy for single-class lists on $m>\mathrm{polylog}(k)$ qubits: either a Pauli fixes $|Y|/\mathrm{polylog}(k)$ states, or the list lies within $\mathrm{polylog}(k)$ of a structured family (one Lagrangian, a geodesic chain), where S45420 thickening applies. The obstacle examples are lists near one Lagrangian with spread-out intersections; check first whether they are the only one.

# 01-sqrt-frames

## 01 - Square-root frames: heavy Pauli splits and far gluing

**Theorem.** Let $k\ge1$ and $L=\log_2(2k)$. Every list $X$ of at most $k$ unit stabilizer states on any number $n$ of qubits has a list $U$ of unit stabilizer states on $n$ qubits with $\mathrm{span}\,X\subseteq\mathrm{span}\,U$, every eigenvalue of the Gram matrix $G(U)$ in $[\frac12,\frac32]$, and $\log_2|U|\le50\sqrt k\,L$.

Lists are sets of rays (unit stabilizer states up to phase). Notation as in S45300: $L_y$ is the Lagrangian of $y$ (S44620), $D(\Lambda,\Lambda')=m-\dim(\Lambda\cap\Lambda')$ on $m$ qubits, $a(K_1,K_2)$ is the rank of the symplectic pairing $K_1\times K_2\to\mathbb F_2$, and for an isotropic $K$ on $m$ qubits $\mathrm{codim}\,K=m-\dim K$. A *frame* of $Y$ inside a subspace $V\supseteq\mathrm{span}\,Y$ is a list of unit stabilizer states in $V$ whose span contains $Y$; its *window* is an interval containing the spectrum of its Gram matrix. All steps are NORM-BASED.

### Tools from the ledger

- **(E) Encoding** (S45300, Lemma 2). For isotropic $K$ of dimension $d$ on $m$ qubits, each $K$-sector (joint eigenspace of a signed copy of $K$) is a stabilizer code; a Clifford maps it onto $(\mathbb C^2)^{\otimes(m-d)}\otimes|0^d\rangle$, sending stabilizer states in the sector to stabilizer states and Lagrangians containing $K$ to their images in $K^\perp/K$, preserving distances and pairing ranks. Frames built on the $m-d$ logical qubits map back to frames inside the sector.
- **(C) Codimension of an intersection** (S45180, Lemma C): $\mathrm{codim}(K_1\cap K_2)\le\mathrm{codim}K_1+\mathrm{codim}K_2+a(K_1,K_2)$.
- **(B) Sector overlap** (S45180, Lemma B): if $V_i$ is a sum of $s_i$ sectors of $K_i$, then $\|\Pi_{V_1}\Pi_{V_2}\|^2\le s_1s_2\,2^{-a(K_1,K_2)}$.
- **(O)** Distinct rays with the same Lagrangian are orthogonal (S44620(1): overlaps are $0$ or $2^{-D/2}$).
- **(Gersh)** Block Gershgorin for a Hermitian block matrix $G=(G_{PP'})$: every eigenvalue lies in some $[\lambda_{\min}(G_{PP})-R_P,\lambda_{\max}(G_{PP})+R_P]$ with $R_P=\sum_{P'\ne P}\|G_{PP'}\|$. (If $Gx=\lambda x$, take $P$ maximising $\|x_P\|$; then $\mathrm{dist}(\lambda,\mathrm{spec}\,G_{PP})\|x_P\|\le\|(G_{PP}-\lambda)x_P\|\le\sum_{P'\ne P}\|G_{PP'}\|\|x_{P'}\|\le R_P\|x_P\|$.)

### Lemma 1 (lossless Pauli split)

Let $P\ne\pm I$ be a Hermitian Pauli on $m$ qubits with symplectic vector $p\ne0$, and $\Pi_\pm=\frac12(I\pm P)$. For a list $Y$ put $Y_\pm=\{\Pi_\pm y/\|\Pi_\pm y\|:\ y\in Y,\ \Pi_\pm y\ne0\}$ (as rays). Then:
1. If $p\in L_y$ then $y$ lies in exactly one eigenspace. If $p\notin L_y$ then $\Pi_\pm y=y_\pm/\sqrt2$ with $y_\pm$ unit stabilizer states (Lagrangian $(L_y\cap p^\perp)+\langle p\rangle$).
2. $|Y_+|\le|Y|-a_-$ and $|Y_-|\le|Y|-a_+$, where $a_\pm=\#\{y\in Y:Py=\pm y\}$.
3. If $U_\pm$ are frames of $Y_\pm$ inside the $\pm1$ eigenspaces $\mathcal C_\pm$, with windows $W_\pm$, then $U_+\cup U_-$ is a frame of $Y$ with window $\mathrm{conv}(W_+\cup W_-)$.

*Proof.* (1) is the standard Pauli measurement rule for stabilizer states. (2): each $y$ contributes at most one ray to each side, and none to the side opposite its eigenvalue. (3): $y=\Pi_+y+\Pi_-y\in\mathrm{span}\,Y_+ +\mathrm{span}\,Y_-$, and $\mathcal C_+\perp\mathcal C_-$, so $G(U_+\cup U_-)=G(U_+)\oplus G(U_-)$. $\square$

By (E), $\mathcal C_\pm$ are codes with $m-1$ logical qubits, and $Y_\pm$ are lists there.

### Merging at threshold $T$

Fix a real $T\ge1$. For a list $Y$ on $m$ qubits let $\mathcal L(Y)$ be its set of distinct Lagrangians, and for $\emptyset\ne Q\subseteq\mathcal L(Y)$ put $K_Q=\bigcap_{\Lambda\in Q}\Lambda$. Start with the singletons $\{\Lambda\}$. While two current classes $Q\ne Q'$ have $a(K_Q,K_{Q'})<T$, replace them by $Q\cup Q'$. Record the merges as a binary tree whose leaves are the elements of $\mathcal L(Y)$.

**Lemma 2 (merge tree).** Every node $Q$ of the tree has $\mathrm{codim}\,K_Q\le(|Q|-1)T$. When the process stops, distinct final classes $Q,Q'$ have $a(K_Q,K_{Q'})\ge T$.

*Proof.* A leaf is a Lagrangian, so its codimension is $0$. A merge of $Q,Q'$ happens with $a<T$, so by (C) $\mathrm{codim}\,K_{Q\cup Q'}\le(|Q|-1)T+(|Q'|-1)T+a<(|Q|+|Q'|-1)T$. The second claim is the stopping rule. $\square$

**Lemma 3 (heavy vector).** Let $Y$ be a list on $m\ge1$ qubits with $\bigcap_{\Lambda\in\mathcal L(Y)}\Lambda=0$, and suppose the merge at threshold $T$ ends with one class. Then some $p\ne0$ lies in at least $m/(2T)$ of the Lagrangians in $\mathcal L(Y)$, so at least $m/(2T)$ states of $Y$ are eigenstates of the Pauli $P$ of $p$.

*Proof.* Put $r=|\mathcal L(Y)|$ and $S=\lceil m/T\rceil$, the largest integer with $(S-1)T<m$. The root is $\mathcal L(Y)$ with $K=0$, of codimension $m$, so Lemma 2 gives $m\le(r-1)T$, hence $r>S$. Walk down from the root, always to the child with more leaves, and stop at the first node $Q$ with $|Q|\le S$. Its parent has more than $S$ leaves and $Q$ is its larger child, so $|Q|>S/2\ge m/(2T)$. By Lemma 2, $\dim K_Q\ge m-(|Q|-1)T>0$. Any $p\ne0$ in $K_Q$ lies in every Lagrangian of $Q$, and each of these Lagrangians carries at least one state of $Y$. $\square$

**Lemma 4 (gluing).** Let $Y$ be a list of at most $k$ states on $m$ qubits whose merge ends with classes $Q_1,\dots,Q_q$, $q\ge2$, and let $Y_j$ be the states of $Y$ with Lagrangian in $Q_j$. Suppose $U_j$ is a frame of $Y_j$ inside $V_j$, the sum of the $K_{Q_j}$-sectors that contain a state of $Y_j$, with window $[\alpha,\beta]$. Then $\bigcup_jU_j$ is a frame of $Y$ with window $[\alpha-R,\beta+R]$, $R=\beta k^{3/2}2^{-T/2}$.

*Proof.* Each state of $Y_j$ is a $K_{Q_j}$-eigenstate, so lies in one $K_{Q_j}$-sector; $V_j$ is a sum of $s_j\le|Y_j|$ sectors. Write $U_j$ also for the matrix of its vectors, so $\|U_j\|^2=\lambda_{\max}(G(U_j))\le\beta$ and $U_j=\Pi_{V_j}U_j$. By (B) and Lemma 2, $\|G_{jj'}\|=\|U_j^*\Pi_{V_j}\Pi_{V_{j'}}U_{j'}\|\le\beta\sqrt{s_js_{j'}}\,2^{-T/2}$. So $R_j\le\beta2^{-T/2}\sqrt{s_j}\sum_{j'}\sqrt{s_{j'}}\le\beta2^{-T/2}\sqrt k\sqrt{q\,k}\le\beta k^{3/2}2^{-T/2}$, using Cauchy-Schwarz, $\sum s_{j'}\le k$ and $q\le k$. Apply (Gersh). $\square$

This is Lemma 3 of S45300 with a general threshold. Note also that every $K_{Q_j}\ne0$ when $q\ge2$: if $K_{Q_j}=0$ then $a(K_{Q_j},\cdot)=0<T$ and the merge would not have stopped.

### The procedure

Fix the size bound $k$ of the original list and put
$$T=10L+12,\qquad D^*=\lfloor kT\rfloor,\qquad \Lambda=\log_2(kT+1),\qquad \mu=\lceil2\sqrt{kT\Lambda}\rceil,\qquad \theta=\mu/(4T).$$
$\mathrm{Frame}(Y)$, for a list $Y$ of at most $k$ states on $m$ (logical) qubits, returns a frame of $Y$ inside the $m$-qubit space. Take the first case that applies.

- **(L1)** $|Y|\le1$ or $|\mathcal L(Y)|=1$: return $Y$ (orthonormal by (O)).
- **(L2)** $m\le\mu$: return an orthonormal stabilizer basis of the $m$ qubits ($2^m$ states).
- **(F)** $K=\bigcap\mathcal L(Y)\ne0$: split $Y$ by $K$-sector, run $\mathrm{Frame}$ on each part on its $m-\dim K$ logical qubits (E), return the union. The sectors are orthogonal, so the window is the hull of the parts' windows.
- **(G)** $K=0$ and the merge ends with $q\ge2$ classes: for each class $Q_j$ and each $K_{Q_j}$-sector $\sigma$ containing states of $Y_j$, run $\mathrm{Frame}$ on those states on $m-\dim K_{Q_j}\le m-1$ logical qubits; $U_j$ is the union over $\sigma$ (inside $V_j$, window the hull). Return $\bigcup_jU_j$ (Lemma 4).
- **(S)** Otherwise ($K=0$, one class, $m>\mu$, $|Y|\ge2$): take $P$ from Lemma 3, run $\mathrm{Frame}$ on $Y_\pm$ on $m-1$ logical qubits, return the union (Lemma 1).

Every child has fewer qubits than its parent, so the recursion ends. At each node the merge is run once, in a fixed order; that single run decides between (G) and (S) and supplies the tree for Lemma 3. In (G), a class with one Lagrangian gives children on $0$ logical qubits; each is a single ray, handled by (L1), as in the fix to S45300.

**Depth.** Put $d(Y)=\min(m,D^*)$. At an (S) node, Lemma 2 at the root gives $m\le(|Y|-1)T\le(k-1)T$, so $d=m$ and the children have $d\le m-1$. At a (G) node, a child has $m'\le m-1$ and, by Lemma 2, $m'\le(|Q_j|-1)T\le kT-T$, so $m'\le D^*-1$; hence $d(\text{child})\le d(Y)-1$. At an (F) node, $d$ does not increase. As $d\ge1$ at (G) and (S) nodes, every root-to-leaf path has at most $D^*$ nodes of type (G) or (S).

**Window.** Let $\varepsilon=\frac32k^{3/2}2^{-T/2}$. By induction from the leaves, if $g$ is the largest number of (G) nodes on a path from $Y$ down, the frame of $Y$ has window $[1-g\varepsilon,1+g\varepsilon]$. Leaves have window $[1,1]$; (F) and (S) take hulls; at a (G) node the children have $\beta\le1+(g-1)\varepsilon\le\frac32$, so Lemma 4 adds $R\le\varepsilon$. Since $g\le D^*\le kT$ and $2^{T/2}=2048k^5\ge132k^{7/2}\ge3k^{5/2}T$ (using $T\le22L\le44k$), we get $g\varepsilon\le\frac12$: the window stays in $[\frac12,\frac32]$.

**Size.** We show $|\mathrm{Frame}(Y)|\le2^\mu|Y|\sum_{j=0}^{J(Y)}\binom{d(Y)}{j}$ with $J(Y)=\lfloor|Y|/\theta\rfloor$, by induction on $m$.
- (L1): $|Y|$. (L2): $2^m\le2^\mu\le2^\mu|Y|$.
- (F), (G): the parts partition $Y$, and $J$ and $d$ are monotone, so the bounds add up.
- (S): by Lemma 3, $a_++a_-\ge m/(2T)>\mu/(2T)$, so one child, say $Y_1$, has $|Y_1|\le|Y|-\max(a_+,a_-)<|Y|-\theta$, hence $J(Y_1)\le J(Y)-1$. Both children have $|Y_\pm|\le|Y|$ and $d\le d(Y)-1$, and Pascal's rule gives $\sum_{j\le J}\binom{d-1}j+\sum_{j\le J-1}\binom{d-1}j=\sum_{j\le J}\binom dj$.

**Conclusion.** For the original $X$: $|U|\le2^\mu k\,(D^*+1)^{k/\theta}$, so
$$\log_2|U|\le\mu+\log_2k+\frac{4kT}{\mu}\Lambda\le4\sqrt{kT\Lambda}+1+\log_2k .$$
With $T\le22L$ and $\Lambda\le\log_2(23kL)\le6.53L$ we get $kT\Lambda\le144kL^2$, so $\log_2|U|\le48\sqrt kL+L\le50\sqrt kL$. $\square$

### What it says

- A frame form of HF_qp (S44101) at the square-root scale, uniformly in $n$: $2^{O(\sqrt k\log k)}$ states and window $[\frac12,\frac32]$. The best carded general frame bound was $2^{O(k\log k)}$ (S45180 with $L\le k$ Lagrangians).
- With the frame inequality (unit $v\in\mathrm{span}\,U$ has $\xi(v)\le|U|/\lambda_{\min}$), it recovers $\log_2\mathcal S_{\rm opt}(k)=O(\sqrt k\log k)$, within a factor $\sqrt{\log k}$ of S2301(3).
- The only loss of conditioning is at gluing steps. Pauli splits are free, and so is factoring out common stabilizers.

### What it does not say

- It does not beat the exponent $\frac12$, so it does not give EXT_gamma (S39565). The $\sqrt k$ comes from Lemma 3, which certifies only $m/(2T)$ eigenstates at a split, an absolute count rather than a fraction of $|Y|$. Splits that removed a fraction $1/\mathrm{polylog}(k)$ of $|Y|$ at every (S) node would give HF_qp by the same induction, with $\mu=\mathrm{polylog}(k)$.
- Such fractions fail for lists that cluster near one Lagrangian with spread-out intersections. Heuristically, $k\gg m$ states within distance $2\log_2k$ of $\Lambda_0$, with random intersections with $\Lambda_0$ of codimension $2\log_2k$, have no vector in more than about $m/\log_2k$ of their Lagrangians. These lists are covered by thickening (S45420), so the open step is a dichotomy between heavy splits and thickening.
