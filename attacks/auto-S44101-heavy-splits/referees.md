# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s45860

## 02 - Referee report on S45860 (square-root frames)

Fresh-context referee, 2026-12-04. Card: `ledger/cards/S45860-...md`. Proof: `attacks/auto-S44101-heavy-splits/README.md#01-sqrt-frames`. Cited: S45180 Lemmas B, C (`attacks/auto-S44101-codimension-merges/README.md#01-codimension`), S45300 Lemmas 2, 3, 4 and fix 1 (`attacks/auto-S44101-far-gluing/README.md#01-gluing`), S44620 (overlaps $0$ or $2^{-D/2}$, used only as (O)).

### 1. Tools and Lemma 1

- (C) and (B) are quoted exactly as Lemma C and Lemma B of S45180, which hold for any two isotropic subspaces on the same number of qubits and any sector sets. (E) is Lemma 2 plus Lemma 4 of S45300 (Clifford onto $\mathbb C^{2^c}\otimes|b\rangle$, stabilizer states to stabilizer states, distances and pairing ranks preserved, frames on logical qubits pulled back into the sector with the same Gram matrix). (O) is the standard fact behind S44620(1).
- (Gersh): if $Gx=\lambda x$, $x\ne0$, and $P$ maximises $\|x_P\|$, then $x_P\ne0$, $\lambda$ is real and $G_{PP}$ is Hermitian, so $\|(G_{PP}-\lambda)x_P\|\ge\mathrm{dist}(\lambda,\mathrm{spec}\,G_{PP})\|x_P\|$; the rest is the triangle inequality. Correct.
- Lemma 1(1) is the Pauli measurement rule; the post-measurement Lagrangian $(L_y\cap p^\perp)+\langle p\rangle$ is right. (2): a state with $Py=-y$ has $\Pi_+y=0$, every other state gives at most one ray (rays may coincide, which only helps). (3): $y=\Pi_+y+\Pi_-y$, $\Pi_\pm y\in\mathrm{span}\,Y_\pm\subseteq\mathrm{span}\,U_\pm$, and $\mathcal C_+\perp\mathcal C_-$ gives $G=G(U_+)\oplus G(U_-)$, so the spectrum is the union. The $\pm1$ eigenspaces are the sectors of the one-dimensional isotropic $\langle p\rangle$, so (E) puts them on $m-1$ logical qubits. Correct.

### 2. Lemmas 2 and 3

- Lemma 2: leaves are Lagrangians (codimension $0=(1-1)T$). At a merge $a<T$, so (C) gives $\mathrm{codim}\,K_{Q\cup Q'}\le(|Q|-1)T+(|Q'|-1)T+a<(|Q|+|Q'|-1)T$. The second claim is the stopping rule. Correct for real $T\ge1$.
- Lemma 3, choice of $S$: $(S-1)T<m\iff S<m/T+1$, whose largest integer solution is $\lceil m/T\rceil$; $S\ge1$ since $m\ge1$.
- $r>S$: the root is $\mathcal L(Y)$ with $K=0$, codimension $m$, so $m\le(r-1)T$, i.e. $r\ge m/T+1>S$. Correct.
- Walk: the root has more than $S$ leaves and leaves have $1\le S$, so the walk stops at a non-root node $Q$ whose parent has more than $S$ leaves; $Q$ is the larger child of a binary node, so $|Q|\ge\frac12|\text{parent}|>S/2\ge m/(2T)$. Lemma 2 gives $\dim K_Q\ge m-(|Q|-1)T\ge m-(S-1)T>0$, so a nonzero $p\in K_Q$ exists and lies in all $|Q|$ Lagrangians of $Q$, each carrying at least one state; these states are $P$-eigenstates. Correct (the count is even strictly more than $m/(2T)$).
- The merge is not canonical (the order of merges is a choice). The proof is consistent as long as one fixed run is used both to choose between (G) and (S) and to build the tree in Lemma 3; see remark R1.

### 3. Lemma 4

- Each $y\in Y_j$ has $K_{Q_j}\subseteq L_y$, so it is a joint eigenvector of $K_{Q_j}$ and lies in exactly one $K_{Q_j}$-sector; hence $s_j\le|Y_j|$, $\sum_js_j\le|Y|\le k$, and $q\le|\mathcal L(Y)|\le k$.
- $\|U_j\|^2=\lambda_{\max}(G(U_j))\le\beta$ and $U_j=\Pi_{V_j}U_j$, so $\|G_{jj'}\|\le\beta\|\Pi_{V_j}\Pi_{V_{j'}}\|\le\beta\sqrt{s_js_{j'}}2^{-a(K_{Q_j},K_{Q_{j'}})/2}$ by (B), and $a\ge T$ by Lemma 2. Correct.
- Cauchy-Schwarz: $\sum_{j'}\sqrt{s_{j'}}\le\sqrt q\,(\sum s_{j'})^{1/2}\le\sqrt{qk}\le k$ and $\sqrt{s_j}\le\sqrt k$, giving $R_j\le\beta k^{3/2}2^{-T/2}$. (Gersh) then puts the spectrum in $[\alpha-R,\beta+R]$ since each diagonal block has spectrum in $[\alpha,\beta]$. Spans: $\mathrm{span}\,Y=\sum_j\mathrm{span}\,Y_j\subseteq\mathrm{span}\bigcup U_j$. Correct.
- This is the same computation as Lemma 3 of S45300 with $\tau_k$ replaced by $T$ and Weyl replaced by block Gershgorin; both are valid. The note that every $K_{Q_j}\ne0$ when $q\ge2$ is right ($a(0,\cdot)=0<T$).

### 4. The procedure, depth and window

Case hypotheses.
- (L1): one Lagrangian means distinct rays are orthogonal by (O), window $[1,1]$. (L2): an orthonormal stabilizer basis, $2^m$ states, window $[1,1]$; reached only with $|Y|\ge1$.
- (F): reached with $|\mathcal L(Y)|\ge2$, so $1\le\dim K<m$; sectors of $K$ are orthogonal, each state lies in one, (E) maps each part to $m-\dim K<m$ logical qubits, block-diagonal Gram. Correct.
- (G): $K=0$, $q\ge2$; Lemma 4 applies with $V_j$ exactly as defined there, $U_j$ built sector by sector inside $V_j$ (block-diagonal within $V_j$, window the hull). Children have $m-\dim K_{Q_j}\le m-1$ qubits. A class with one Lagrangian has $\dim K_{Q_j}=m$: its children live on $0$ logical qubits, where a sector is a single ray, so the child list has one state and (L1) returns it (remark R2).
- (S): $K=0$, one final class, $|\mathcal L(Y)|\ge2$, $m>\mu\ge1$: exactly the hypotheses of Lemma 3. Children on $m-1\ge\mu\ge1$ qubits.
- Every child has fewer qubits, so the recursion ends. Child lists have at most $|Y|\le k$ states, so the fixed $T$ and Lemma 4 (which needs $\le k$ states) remain valid at every node.

Depth. At (S), $m=\mathrm{codim}\,K_{\rm root}\le(r-1)T\le(k-1)T\le kT$, and $m$ is an integer, so $m\le D^*$ and $d=m$; children have $d\le m-1$. At (G), a child has $m'=\mathrm{codim}\,K_{Q_j}\le(|Q_j|-1)T\le kT-T\le kT-1$, so $m'\le\lfloor kT\rfloor-1=D^*-1$, and $m'\le m-1$; hence $d(\text{child})=m'\le\min(m,D^*)-1$. At (F), $d$ does not increase. Since $d\ge0$ everywhere and drops by at least one at every (G) or (S) node, a path from the root ($d\le D^*$) meets at most $D^*$ such nodes. Correct.

Window. Leaves give $[1,1]$; (F), (S) take hulls of children's windows (block-diagonal Gram); at (G) all children have at most $g-1$ (G) nodes below them, so a common window $[1-(g-1)\varepsilon,1+(g-1)\varepsilon]$ with $\beta\le\frac32$ (from $g\varepsilon\le\frac12$ at the root, $g$ only decreasing downward), and Lemma 4 adds $R\le\frac32k^{3/2}2^{-T/2}=\varepsilon$. Numerics: $2^{T/2}=2^{5L+6}=64(2k)^5=2048k^5$; $T=10L+12\le22L$ as $L\ge1$; $L\le2k$; so $3k^{5/2}T\le132k^{7/2}\le2048k^5$, which gives $D^*\varepsilon\le kT\cdot\frac32k^{3/2}2^{-T/2}\le\frac12$. Correct.

### 5. Size induction and arithmetic

Claim $|\mathrm{Frame}(Y)|\le2^\mu|Y|\sum_{j\le J(Y)}\binom{d(Y)}j$, $J=\lfloor|Y|/\theta\rfloor$, by induction on $m$.
- (L1): $|Y|$ (the $j=0$ term). (L2): $2^m\le2^\mu\le2^\mu|Y|$ as $|Y|\ge1$.
- (F), (G): each state lies in exactly one part (one sector, and in (G) one class); logical maps are isometries, so part sizes sum to $|Y|$; children have $|Y_i|\le|Y|$, $d\le d(Y)$, and the sum is monotone in $J$ and $d$. Correct.
- (S): $a_++a_-\ge|Q|>m/(2T)>\mu/(2T)$, so $\max(a_+,a_-)>\mu/(4T)=\theta$; the child opposite the larger count has $|Y_1|\le|Y|-\max(a_+,a_-)<|Y|-\theta$, and $x<y-1$ implies $\lfloor x\rfloor\le\lfloor y\rfloor-1$, so $J(Y_1)\le J(Y)-1$ (and $J(Y)\ge1$ here, since $|Y|>2\theta$). The other child has $J\le J(Y)$; both have $d\le d(Y)-1$ (Depth) and size at most $|Y|$. Pascal: $\sum_{j\le J}\binom{d-1}j+\sum_{j\le J-1}\binom{d-1}j=\sum_{j\le J}\binom dj$. Correct.

Arithmetic. $\sum_{j\le J}\binom Nj\le(N+1)^J$ (compare with $\sum_iJ^{\underline i}N^i/i!$, or $\binom Ni\le N^i$ and $(N+1)^J\ge\sum_{i\le J}N^i$), and $J(X)\le k/\theta=4kT/\mu$, $\log_2(D^*+1)\le\Lambda$. So $\log_2|U|\le\mu+\log_2k+4kT\Lambda/\mu$; with $2\sqrt{kT\Lambda}\le\mu\le2\sqrt{kT\Lambda}+1$ this is at most $4\sqrt{kT\Lambda}+1+\log_2k=4\sqrt{kT\Lambda}+L$. Further $kT+1\le22kL+1\le23kL$ and $\log_2(23kL)=\log_2 23-1+L+\log_2L\le3.53+L+\log_2L\le6.53L$ for $L\ge1$ (equality region near $L=1$: $4.53\le6.53$; the right side grows faster). Hence $kT\Lambda\le22\cdot6.53\,kL^2<144kL^2$, $4\sqrt{kT\Lambda}\le48\sqrt kL$, and $\log_2|U|\le48\sqrt kL+L\le50\sqrt kL$. Correct.

### 6. Small cases

- $k=1$: $L=1$, $T=22$, $\mu=\lceil2\sqrt{22\log_223}\rceil=20$. A single state is returned by (L1); the bound $2^{50}$ is far from tight but valid.
- $k=2$, distinct Lagrangians at distance $D$ on $n$ qubits: $T=32$, $\Lambda=\log_265$, $\mu=40$. If $n\le40$, (L2). Otherwise (F) factors out $\Lambda_1\cap\Lambda_2$ and leaves two logical states on $D$ qubits with trivially intersecting Lagrangians. If $D<32$ they merge into one class, and since $D\le(k-1)T=32<\mu$, (L2) applies: $2^D$ orthonormal states. If $D\ge32$, (G) with two one-Lagrangian classes, each framed by its own ray on $0$ logical qubits; the cross Gram entry is $\le2^{-16}$, inside $\varepsilon=\frac32\cdot2^{3/2}\cdot2^{-16}$. Consistent with the general argument.
- Few qubits ($n\le\mu$): always (L2) or (L1), an orthonormal basis. Consistent.
- A cluster of $k$ states on one Lagrangian: (L1), $k$ orthonormal states.

### 7. Errors, required fixes, optional remarks

No errors or gaps found. Every lemma of S45180 and S45300 is used within its hypotheses (Lemma B and C hold for arbitrary isotropic pairs and sector sets; the encoding (E) is used only for sectors of isotropic subspaces). No required fixes.

Optional remarks (none affects validity):
- R1. State that the merge at each node is one fixed run (the final partition may depend on the merge order), and that the same run decides (G) versus (S) and supplies the tree for Lemma 3.
- R2. In (G), a class with a single Lagrangian gives children on $0$ logical qubits; say explicitly that such a child is a single ray and is handled by (L1), as in the "case $c=0$" fix of S45300.
- R3. In (S), "at least $m/(2T)$" can be "more than $m/(2T)$", which is what the strict inequality $a_++a_->\mu/(2T)$ uses; the proof already has it via $m>\mu$.
- R4. Lemma 4's Cauchy-Schwarz line would read more clearly as $\sqrt{s_j}\cdot\sqrt q\,(\sum_{j'}s_{j'})^{1/2}\le\sqrt k\cdot k$.
- R5. The card's Description says $\log_2\mathcal S_{\rm opt}(k)\le50\sqrt kL+1$; this is outside the Statement and was not refereed here beyond noting that $\lambda_{\min}\ge\frac12$ gives the factor $2$.

Verdict: Correct
