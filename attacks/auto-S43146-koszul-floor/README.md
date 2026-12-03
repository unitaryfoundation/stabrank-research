# auto-S43146-koszul-floor (agent A, run 10, 2026-12-03)

## Claim

**Card.** [[S43146]] (Q CONF, priority high): is $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$ a degeneration of the Pauli-configuration tensor $\Lambda_G(|T\rangle^{\otimes2P})$ for some $G$ with $32\log_2|G|\le32Q+37P$?

**Goal link (carded).** S43146 $\Rightarrow$ S43105 by the proved reduction [[S43148]] (through the unchecked import [[S43101]]). Nobody holds a claim on S43146. The earlier round `attacks/auto-S43146-configuration-tensors` notes that CONF fails at $P=1$ (Strassen) and that asymptotic border rank alone does not decide it.

**Reserved ids:** S44020-S44059. Main ends at S43861. Open blocks: PR 124 S43860-S43899, PR 125 and PR 127 S43900-S43939, PR 126 S43940-S43979, PR 128 from S43980.

## Method

1. **Finite-size floor.** The Koszul-flattening bound of Landsberg and Ottaviani (arXiv:1112.6007, Corollary 1.2) gives $\underline R\langle n,n,l\rangle\ge(2n-1)l$. Combined with $|G|\ge\underline R(M_{P,Q})$, this should exclude every $P\le6$ (blocks of at most 12 qubits).
2. **Normal form of the configuration.** For $T$, the Pauli images $P_g|T\rangle^{\otimes b}$ are, up to phases and one fixed invertible map, the vectors $\bigotimes_j(1,i^{k_j})$, $k\in\mathbb Z_4^b$. So $\Lambda_G$ is an orbit tensor of the diagonal group $\mathbb Z_4^b$, and CONF depends only on the set $S\subseteq\mathbb Z_4^b$.
3. **Ranges.** The Pauli count gives $Q\le3P-1$. Under S43101 (unchecked), also $Q>P$; the proof below gives $32Q\ge35P$.

What this could do for the goal: it would not prove CONF. It closes every block of at most 12 qubits, and it records the window that is left for a positive answer.

## Log

- 2026-12-03: claim opened. The Landsberg–Ottaviani statement was checked in arXiv:1112.6007v3: Theorem 1.1 and Corollary 1.2 (2). Their convention: $M_{\langle m,n,l\rangle}=\mathrm{Id}_M\otimes\mathrm{Id}_N\otimes\mathrm{Id}_L$, with $A=M\otimes N^*$, $B=N\otimes L^*$, $C=L\otimes M^*$.
- 2026-12-03: proofs written in `README.md#01-floor` (S44020, S44021) and `README.md#02-window` (S44022), which is conditional on S43101. The cards are in the ledger and the build is clean. One fresh-context referee was started on all three cards.
- 2026-12-03: results of the first referee (`referees.md#03-referee-s44020`): Correct with minor fixes on all three cards.
  - The fixes are applied to S44020 and S44022, and both are refereed.
  - S44021 needed $V_B=V_C=\mathbb C^S$ in its Statement, so it is deprecated and superseded by S44023.
- 2026-12-03: a new referee checked S44023 (`referees.md#04-referee-s44023`): Correct. S44023 is refereed.
- **What did not work, or was not tried.**
  - Rank counting cannot decide $P\ge7$ with $Q\ge6$. Excluding it would need $\underline R\langle128,128,l\rangle\ge2.134\cdot128\,l$, and no rectangular lower bound reaches ratio 2.
  - A barrier from the configuration would have to use the $\mathbb Z_4$-orbit structure of S44023. One way: test whether the A-points of known border-rank decompositions of $\langle n,n,l\rangle$ can be projectively equivalent to points of the harmonic Segre grid. This was not attempted.
  - **A barrier of the form "CONF implies a new upper bound on rectangular matrix multiplication" was considered and dropped.**
    - A witness gives $\omega(1,k,1)\le k+\frac{37}{32}$ at $k=Q/P<3$. With $\omega(1,\kappa,1)\le\omega(1,k,1)+\kappa-k$, this gives $\omega(1,3,1)\le\frac{133}{32}=4.156$.
    - The claimed formula of arXiv:2610.10494 ("Rectangular matrix multiplication from polynomial products", unchecked) gives $\omega(1,3,1)\le\frac{49}{12}=4.083$. So, if that claim holds, CONF implies nothing new.
    - A 2026 table credits $\omega(1,1,3)<4.1989$ to Vassilevska Williams, Xu, Xu and Zhou (2024), which would make $4.156$ new before 2610.10494. That value was not checked against the source, so the remark is not carded.

# 01-floor

## 01 Necessary conditions for CONF (S44020, S44021, S44022)

Notation as in [[S43146]] and [[S41561]]: $b=2P$, $\Lambda_G\psi=\sum_{g\in G}(P_g\psi)_A\otimes|g\rangle_B\otimes|g\rangle_C$, and $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$. A *witness* is a triple $(P,Q,G)$ with $P\ge1$, $Q\ge0$, $G$ a set of pairwise non-proportional $2P$-qubit Paulis, $M_{P,Q}$ a degeneration of $\Lambda_G(|T\rangle^{\otimes2P})$, and $32\log_2|G|\le32Q+37P$. The border rank $\underline R(W)$ is the least $r$ such that $W$ is a limit of tensors of rank at most $r$.

### 1. S44020: the Koszul floor

**Theorem.** Every witness has $|G|\ge(2^{P+1}-1)\,2^Q$. Consequently $P\ge7$ and $Q\le3P-1$.

*Step 1: border rank at most $|G|$.* Let $W$ be a degeneration of $V=\Lambda_G\psi$, with $W+\sum_{j=1}^e\epsilon^jW_j=(X_\epsilon\otimes Y_\epsilon\otimes Z_\epsilon)V$ for every $\epsilon\ne0$. Since $V$ is a sum of $|G|$ product tensors, so is each right side. Letting $\epsilon\to0$, $W$ is a limit of tensors of rank at most $|G|$. So $\underline R(W)\le|G|$.

*Step 2: $M_{P,Q}$ is a matrix multiplication tensor.* Write $|x\rangle$ for the computational basis. Then
$$M_{P,Q}=\sum_{x,y\in\{0,1\}^P,\ z\in\{0,1\}^Q}|y,x\rangle_A\otimes|x,z\rangle_B\otimes|z,y\rangle_C,$$
after reordering the tensor factors inside each party (an invertible local map), with $x$ from $E_{AB}^{\otimes P}$, $y$ from $E_{AC}^{\otimes P}$ and $z$ from $E_{BC}^{\otimes Q}$.
- Landsberg and Ottaviani (arXiv:1112.6007v3, Section 3) write $M_{\langle m,n,l\rangle}=\mathrm{Id}_M\otimes\mathrm{Id}_N\otimes\mathrm{Id}_L$ in $A\otimes B\otimes C$, with $A=M\otimes N^*$, $B=N\otimes L^*$, $C=L\otimes M^*$ and $\dim M,N,L=m,n,l$.
- In bases this is $\sum_{i,j,k}(u_i\otimes\nu_j^*)\otimes(\nu_j\otimes\lambda_k^*)\otimes(\lambda_k\otimes u_i^*)$.
- Matching $i\leftrightarrow y$, $j\leftrightarrow x$, $k\leftrightarrow z$ gives $M_{P,Q}\cong M_{\langle2^P,2^P,2^Q\rangle}$ under invertible local maps. Border rank is invariant under these maps.

*Step 3: the bound.* Their Corollary 1.2, equation (2), is the case $m=n$ of their Theorem 1.1 (hypothesis $n\le m$; any $l\ge1$): $\underline R(M_{\langle n,n,l\rangle})\ge2nl-l$. With $n=2^P$, $l=2^Q$ and Steps 1 and 2,
$$|G|\ \ge\ \underline R(M_{P,Q})\ \ge\ (2^{P+1}-1)\,2^Q.$$

*Step 4: $P\ge7$.* The witness condition gives $|G|\le2^{Q+37P/32}$, so $2^{P+1}-1\le2^{37P/32}$, that is $h(P):=2^P(2-2^{5P/32})\le1$.
- $h(1)=1.77$, $h(2)=3.03$, $h(3)=4.93$, $h(4)=7.32$, $h(5)=9.00$, $h(6)=5.43$ (to two decimals; $2^{5P/32}=1.1144,1.2419,1.3839,1.5422,1.7186,1.9152$).
- So $h(P)>1$ for $P\le6$, and no witness has $P\le6$.
- For $P\ge7$, $2^{5P/32}\ge2^{35/32}>2.13>2$, so $h(P)<0$ and the inequality holds. The Koszul bound excludes nothing at $P\ge7$.

*Step 5: $Q\le3P-1$.* There are $4^{2P}$ classes of $2P$-qubit Paulis up to phase, so $|G|\le2^{4P}$. With Step 3 and $2^{P+1}-1>2^P$ (true for $P\ge1$): $2^{P+Q}<2^{4P}$, so $Q\le3P-1$. $\square$

### 2. S44021: the configuration of $T$ is a $\mathbb Z_4^b$-orbit

(The card is S44023, which supersedes S44021: the Statement now fixes $V_B=V_C=\mathbb C^S$ and calls the local maps $L_A,L_B,L_C$.)

**Lemma.** For $k\in\mathbb Z_4^b$ put $v_k=\bigotimes_{j=1}^b(|0\rangle+i^{k_j}|1\rangle)$ and, for $S\subseteq\mathbb Z_4^b$, $\Theta_S=\sum_{k\in S}(v_k)_A\otimes|k\rangle_B\otimes|k\rangle_C$ with $V_A=(\mathbb C^2)^{\otimes b}$ and $V_B=V_C=\mathbb C^S$. Let $\kappa$ be the letter map $I\mapsto0$, $Y\mapsto1$, $Z\mapsto2$, $X\mapsto3$, applied letter by letter. Then $g\mapsto\kappa(P_g)$ is a bijection from any set $G$ of pairwise non-proportional $b$-qubit Paulis onto $S=\kappa(G)$, and $\Lambda_G(|T\rangle^{\otimes b})$ equals $\Theta_S$ up to invertible local maps. Moreover $v_k=\Delta^{k_1}\otimes\dots\otimes\Delta^{k_b}\,v_0$ with $\Delta=\mathrm{diag}(1,i)$.

*Proof.* Put $\omega=e^{i\pi/4}$ and $|T\rangle=(|0\rangle+\omega|1\rangle)/\sqrt2$.
- **One qubit.** $Z|T\rangle=(|0\rangle-\omega|1\rangle)/\sqrt2$.
- $X|T\rangle=(\omega|0\rangle+|1\rangle)/\sqrt2=\omega(|0\rangle+\bar\omega|1\rangle)/\sqrt2$.
- $Y|T\rangle=(-i\omega|0\rangle+i|1\rangle)/\sqrt2=-i\omega(|0\rangle-\bar\omega|1\rangle)/\sqrt2$.
- Since $-\omega=\omega i^2$, $\bar\omega=\omega i^3$ and $-\bar\omega=\omega i$, each $\sigma\in\{I,X,Y,Z\}$ gives $\sigma|T\rangle=c_\sigma(|0\rangle+\omega i^{\kappa(\sigma)}|1\rangle)$ with $c_\sigma\ne0$.
- **Many qubits.** For a Pauli $P_g=\lambda\,\sigma_1\otimes\dots\otimes\sigma_b$ ($\lambda$ a phase), this gives $P_g|T\rangle^{\otimes b}=c_g\,D\,v_{\kappa(P_g)}$, with $c_g\ne0$ and $D=\mathrm{diag}(1,\omega)^{\otimes b}$ invertible.
- Two Paulis are proportional iff they have the same letters, so $\kappa$ is injective on $G$.
- **The tensor.** Hence $\Lambda_G(|T\rangle^{\otimes b})=(D\otimes C_G\otimes\Pi)\,\Theta_S$. Here $\Pi:\mathbb C^S\to\mathbb C^G$, $|\kappa(P_g)\rangle\mapsto|g\rangle$, is a bijection of bases, and $C_G=\mathrm{diag}(c_g)\,\Pi$ on $B$. All three maps are invertible, because $|S|=|G|$ and every $c_g\ne0$.
- **The orbit.** The last claim holds factor by factor, since $\Delta^{k}(|0\rangle+|1\rangle)=|0\rangle+i^k|1\rangle$. $\square$

**Consequence.** CONF holds iff there are $P\ge1$, $Q\ge0$ and $S\subseteq\mathbb Z_4^{2P}$ with $32\log_2|S|\le32Q+37P$ such that $M_{P,Q}$ is a degeneration of $\Theta_S$. This is because the two tensors have the same degenerations. If $S\subseteq S'$, then $\Theta_S$ is a restriction of $\Theta_{S'}$ (project $B$ and $C$ onto $\mathbb C^S$).

# 02-window

## 02 The window for Q under S43101 (S44022)

**Theorem.** Assume [[S43101]]. Then every witness of [[S43146]] has $32Q\ge35P$. With S44020 this means $\lceil35P/32\rceil\le Q\le3P-1$ and $P\ge7$.

*Facts used.* $\phi$ is a spectral point on $\{A,B,C\}$ as in [[S41561]], and $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$.
- (a) **$0\le t_A\le1$.**
  - The scalar tensor $1$ is a restriction of $E_{BC}$: apply $\langle0|$ at $B$ and at $C$. With $\phi(1)=1$ and monotonicity under restriction, $\phi(E_{BC})\ge1$.
  - Applying $\langle0|+\langle1|$ at $A$ to $|000\rangle+|111\rangle$ gives $E_{BC}$. So $\phi(E_{BC})\le\phi(\langle2\rangle)=2$, where $\langle r\rangle=\sum_{g\le r}|ggg\rangle$ is a direct sum of $r$ copies of $1$ and has $\phi(\langle r\rangle)=r$ by additivity.
- (b) **Value of the target.** $M_{P,Q}$ is the tensor product of $P$ copies of $E_{AB}$, $P$ of $E_{AC}$ and $Q$ of $E_{BC}$. Reordering the factors at each party is an invertible local map, so $\phi$ is unchanged. Multiplicativity gives $\log_2\phi(M_{P,Q})=P(t_B+t_C)+Qt_A$.
- (c) **Value of the configuration tensor.** $\Lambda_G\psi=(L\otimes1\otimes1)\langle|G|\rangle$ with $L:|g\rangle\mapsto P_g\psi$, so $\phi(\Lambda_G\psi)\le|G|$.
- (d) **Degenerations.** A degeneration does not raise $\phi$: this is F4' of `attacks/auto-S43146-configuration-tensors/README.md#04-reduction`, Section 0. The proof there takes a Vandermonde combination of $(W+\sum_j\epsilon_l^jW_j)^{\otimes N}$ and then $N$-th roots.

*Proof.* Let $(P,Q,G)$ be a witness, and let $\phi$ be the point of S43101 at $k=1$: $t_A+t_B+t_C\ge\frac94$. By (b), (c), (d) and the witness condition,
$$P(t_B+t_C)+Qt_A\ \le\ \log_2|G|\ \le\ Q+\tfrac{37}{32}P.$$
Substitute $t_B+t_C\ge\frac94-t_A$. The left side is at least $\frac94P+(Q-P)t_A$.
- **Case $Q<P$.** The coefficient $Q-P$ is negative, and $t_A\le1$ by (a), so the left side is at least $\frac54P+Q$. Then $\frac54P\le\frac{37}{32}P$, which is false for $P\ge1$. So this case does not occur.
- **Case $Q\ge P$.** Since $t_A\ge0$ by (a), the left side is at least $\frac94P$. Then $Q\ge\frac94P-\frac{37}{32}P=\frac{35}{32}P$. $\square$

*Remarks.*
1. **$k=1$ is the best point of S43101 here.** For $k\in(\frac12,1]$ the same argument gives $Q\ge P(1+k+\frac1{4k}-\frac{37}{32})$ when $Q\ge kP$. The function $k+\frac1{4k}$ is increasing on $(\frac12,1]$, so its maximum is at $k=1$.
2. **Comparison with the Description of S43146.** That Description uses the claimed bound at exponents $k>1$, outside S43101, and gets $Q\ge\frac85P$. The present bound uses only S43101, at $k=1$.
3. **The resulting window.** The smallest admissible pair is $P=7$, $Q\ge8$, and $|G|\ge255\cdot2^Q$. The Pauli budget is $|G|\le2^{28}$, so $Q\le20$.
