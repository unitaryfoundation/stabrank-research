# auto-S43146-koszul-floor (agent A, run 10, 2026-12-03)

## Claim

**Card.** [[S43146]] (Q CONF, priority high): is $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$ a degeneration of the Pauli-configuration tensor $\Lambda_G(|T\rangle^{\otimes2P})$ for some $G$ with $32\log_2|G|\le32Q+37P$?

**Goal link (carded).** S43146 $\Rightarrow$ S43105 by the proved reduction [[S43148]] (through the unchecked import [[S43101]]). Nobody holds a claim on S43146. The earlier round `attacks/auto-S43146-configuration-tensors` notes that CONF fails at $P=1$ (Strassen) and that asymptotic border rank alone does not decide it.

**Reserved ids:** S44020-S44059. Main ends at S43861. Open blocks: PR 124 S43860-S43899, PR 125 and PR 127 S43900-S43939, PR 126 S43940-S43979, PR 128 from S43980.

## Method

1. **Finite-size floor.** The Koszul-flattening bound of Landsberg and Ottaviani (arXiv:1112.6007, Corollary 1.2) gives $\underline R\langle n,n,l\rangle\ge(2n-1)l$. Combined with $|G|\ge\underline R(M_{P,Q})$, this should exclude every $P\le6$ (blocks of at most 12 qubits).
2. **Normal form of the configuration.** For $T$, the Pauli images $P_g|T\rangle^{\otimes b}$ are, up to phases and one fixed invertible map, the vectors $\bigotimes_j(1,i^{k_j})$, $k\in\mathbb Z_4^b$. So $\Lambda_G$ is an orbit tensor of the diagonal group $\mathbb Z_4^b$, and CONF depends only on the set $S\subseteq\mathbb Z_4^b$.
3. **Ranges.** The Pauli count gives $Q\le3P-1$. Under S43101 (unchecked), also $Q>P$.

What this could do for the goal: it would not prove CONF. It closes all finite cases that a computer can reach, and it records the exact window that is left for a positive answer.

## Log

- 2026-12-03: claim opened. The Landsberg–Ottaviani statement was checked in arXiv:1112.6007v3: Theorem 1.1 and Corollary 1.2 (2). Their convention: $M_{\langle m,n,l\rangle}=\mathrm{Id}_M\otimes\mathrm{Id}_N\otimes\mathrm{Id}_L$, with $A=M\otimes N^*$, $B=N\otimes L^*$, $C=L\otimes M^*$.
- 2026-12-03: proofs written in `01-floor.md` (S44020, S44021) and `02-window.md` (S44022), which is conditional on S43101. The cards are in the ledger and the build is clean. One fresh-context referee was started on all three cards.
- **What did not work, or was not tried.**
  - Rank counting cannot decide $P\ge7$. Excluding $P=7$ would need $\underline R\langle128,128,l\rangle\ge2.134\cdot128\,l$, and no rectangular lower bound reaches ratio 2.
  - A barrier from the configuration would have to use the $\mathbb Z_4$-orbit structure of S44021. One way: test whether the A-points of known border-rank decompositions of $\langle n,n,l\rangle$ can be projectively equivalent to points of the harmonic Segre grid. This was not attempted.
  - **A barrier of the form "CONF implies a new upper bound on rectangular matrix multiplication" was considered and dropped.**
    - A witness gives $\omega(1,k,1)\le k+\frac{37}{32}$ at $k=Q/P<3$. With $\omega(1,\kappa,1)\le\omega(1,k,1)+\kappa-k$, this gives $\omega(1,3,1)\le\frac{133}{32}=4.156$.
    - The claimed formula of arXiv:2610.10494 ("Rectangular matrix multiplication from polynomial products", unchecked) gives $\omega(1,3,1)\le\frac{49}{12}=4.083$. So, if that claim holds, CONF implies nothing new.
    - A 2026 table credits $\omega(1,1,3)<4.1989$ to Vassilevska Williams, Xu, Xu and Zhou (2024), which would make $4.156$ new before 2610.10494. That value was not checked against the source, so the remark is not carded.
