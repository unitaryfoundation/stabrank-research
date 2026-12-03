# auto-S44101-n-uniformity (agent E, run 54, 2026-12-03)

**Claim.** Card S44101 (Conj HF_qp). Goal chain S44102 -> S39565 -> S41811 -> S41800.

**Method.** Show that uniformity in $n$ is free. Merge the Lagrangians of a list as in S45180 with a polylogarithmic threshold $T$. The final classes are $T$-far, and their common codes have codimension at most $(k-1)T$. Each class is then a sum of sector lists on at most $(k-1)T$ logical qubits (S45300, Lemma 2), and far classes glue (S45300, Lemma 3, rerun with general windows). So frames of size $2^{\mathrm{polylog}(nk)}$, with $\lambda_{\min}$ at least the inverse, for all $n$ give HF_qp.

**Card ids reserved:** S45700-S45739 (above main's highest block S45660).

## Log

- Run 54 start: PRs 162-167 and 169-172 merged; S45300 and S45420 on main.
- Referee `01-referee-S45701`: Correct with minor fixes. Required fix (remarks only) applied: the theorem does transfer to classes closed under logical lists, block-product lists included (recovering S44100 with S43860).

# 01-n-free

## HF_qp is equivalent to its form with polylogarithmic dependence on n (S45700-S45702)

**Notation** (as in [[S45180]], [[S45300]]). $L_\phi$ is the stabilizer group of a unit stabilizer state modulo phases, a Lagrangian of $\mathbb F_2^{2n}$ ([[S44620]]). For isotropic $K_1,K_2$, $a(K_1,K_2)$ is the rank of the symplectic pairing $K_1\times K_2\to\mathbb F_2$. A $K$-sector of an isotropic $K$ of codimension $c$ (dimension $n-c$) is a joint eigenspace of Hermitian Paulis over a basis of $K$, of dimension $2^c$. A frame for a list $X$ is a finite list $U$ of unit stabilizer states with $\mathrm{span}\,X\subseteq\mathrm{span}\,U$. Logarithms are to base $2$.

**Conjecture HF_qp^n (S45700).** There are constants $C\ge1$, $b\ge1$ such that for all $n,k\ge1$, every list of $k$ unit stabilizer states on $n$ qubits has a frame $U$ with $|U|\le2^{C\log^b(2nk)}$ and $\lambda_{\min}(G(U))\ge2^{-C\log^b(2nk)}$.

**Theorem (S45701).** If HF_qp^n holds with $(C,b)$, then HF_qp ([[S44101]]) holds with $(A,b)$, where $A=1+C(2+b+\log M)^b$ and $M=M(C,b)$ is the least integer $M\ge2$ with $M\ge3+4C(2+b+\log M)^b$. Conversely ([[S45702]]), HF_qp with $(A,a)$ implies HF_qp^n with $(A,a)$. Moreover HF_qp^n is only used on lists of at most $k$ states on at most $(k-1)M\log^b(2k)$ qubits.

**Lemma 1 (merging).** Let $X$ be a list of $k$ unit stabilizer states and $T>0$. There is a partition $\mathcal P$ of the distinct Lagrangians of $X$ such that, with $K_P=\bigcap_{\Lambda\in P}\Lambda$: $a(K_P,K_{P'})\ge T$ for distinct $P,P'\in\mathcal P$, and $\mathrm{codim}\,K_P\le(|P|-1)T\le(k-1)T$ for every $P$.

*Proof.* Start from singletons $\{\Lambda\}$, with $K=\Lambda$ of codimension $0$. While two classes $P_1,P_2$ have $a(K_{P_1},K_{P_2})<T$, replace them by $P_1\cup P_2$; then $K_{P_1\cup P_2}=K_{P_1}\cap K_{P_2}$, and by Lemma C of [[S45180]] (`attacks/auto-S44101-codimension-merges/README.md#01-codimension`) its codimension is at most $\mathrm{codim}K_{P_1}+\mathrm{codim}K_{P_2}+a(K_{P_1},K_{P_2})<(|P_1|-1)T+(|P_2|-1)T+T=(|P_1\cup P_2|-1)T$. The number of classes drops at each merge, so the process stops, with all pairs at $a\ge T$. The number of distinct Lagrangians is at most $k$. $\square$

**Lemma 2 (gluing with any window).** Let $X$ be a list of at most $k$ unit stabilizer states with a partition $\mathcal P$ as in Lemma 1 for some $T$. For $P\in\mathcal P$ let $X_P$ be the members with Lagrangian in $P$, $S_P$ the $K_P$-sectors containing a member, $s_P=|S_P|$, $V_P=\sum_{\sigma\in S_P}\mathrm{ran}\,\Pi^{K_P}_\sigma$. If each $X_P$ has a frame $W_P\subseteq V_P$ whose Gram eigenvalues lie in $[\alpha,\beta]$, then the concatenation $W$ is a frame for $X$ with Gram eigenvalues in $[\alpha-\eta,\beta+\eta]$, $\eta=\beta k^{3/2}2^{-T/2}$.

*Proof.* This is the proof of Lemma 3 of [[S45300]] (`attacks/auto-S44101-far-gluing/README.md#01-gluing`) with $T$ in place of $\tau_k$. By Lemma B of [[S45180]], $\|W_P^*W_{P'}\|\le\beta\|\Pi_{V_P}\Pi_{V_{P'}}\|\le\beta\sqrt{s_Ps_{P'}}2^{-T/2}$. Since $\sum_Ps_P\le k$ and $|\mathcal P|\le k$, Cauchy–Schwarz gives $\sum_{P'\ne P}\sqrt{s_Ps_{P'}}\le k^{3/2}$, so every block row sum of the off-diagonal part is at most $\eta$; the block Schur test and Weyl's inequality finish. $\square$

**Lemma 3 (classes on logical qubits).** In Lemma 2, let $c_P=\mathrm{codim}\,K_P$. If $c_P=0$, the distinct rays of $X_P$ form an orthonormal frame inside $V_P$. If $c_P\ge1$, for each $\sigma\in S_P$ the members of $X_P$ in sector $\sigma$ correspond, by a Clifford $E_\sigma$, to a list $X'_{P,\sigma}$ of unit stabilizer states on $c_P$ qubits, and frames $W'_\sigma$ of the $X'_{P,\sigma}$ lift to a frame $W_P=\bigcup_\sigma E_\sigma^\dagger(W'_\sigma\otimes|b_\sigma\rangle)\subseteq V_P$ whose Gram matrix is block diagonal with blocks $G(W'_\sigma)$.

*Proof.* Lemmas 2 and 4 of [[S45300]] and its case $c=0$ (`#01-gluing`). $\square$

**Proof of the Theorem.** Let $s_1,\dots,s_k$ be stabilizer states on $n$ qubits; normalise them (spans do not change). Put $\lambda=\log(2k)\ge1$, $T=M\lambda^b$, and $F=2^{C\log^b(2k^2T)}$.
- Lemma 1 gives a partition $\mathcal P$ with pairwise $a(K_P,K_{P'})\ge T$ and $c_P\le(k-1)T$.
- For $c_P\ge1$ and $\sigma\in S_P$, the list $X'_{P,\sigma}$ has $t_\sigma\le k$ states on $c_P\le(k-1)T$ qubits, so $2c_Pt_\sigma\le2k^2T$. HF_qp^n, whose bounds increase with $nk$, gives a frame $W'_\sigma$ with $|W'_\sigma|\le F$ and $\lambda_{\min}\ge1/F$. Also $\lambda_{\max}(G(W'_\sigma))\le\mathrm{tr}\,G(W'_\sigma)=|W'_\sigma|\le F$.
- By Lemma 3 every $W_P$ lies in $V_P$ with Gram eigenvalues in $[1/F,F]$ (for $c_P=0$ in $\{1\}$), and $\sum_P|W_P|\le\sum_Ps_P\max(F,1)\le kF$.
- By Lemma 2 the concatenation $W$ is a frame for the list with Gram eigenvalues in $[1/F-\eta,F+\eta]$, $\eta=Fk^{3/2}2^{-T/2}$.

*Claim:* $\eta\le1/(2F)$, that is $T\ge2+3\log k+4\log F=2+3\log k+4C\log^b(2k^2T)$. Indeed $\log(2k^2T)=1+2\log k+\log M+b\log\log(2k)\le(2+\log M+b)\lambda$, using $1+2\log k\le2\lambda$, $\log M\le\lambda\log M$ and $\log\lambda\le\lambda$. Hence the right side is at most $3\lambda+4C(2+b+\log M)^b\lambda^b\le(3+4C(2+b+\log M)^b)\lambda^b\le M\lambda^b=T$.

So $\lambda_{\min}(G(W))\ge1/(2F)$ and $|W|\le kF$. With $\log F\le C(2+b+\log M)^b\lambda^b$: $\log|W|\le\lambda+C(2+b+\log M)^b\lambda^b\le A\lambda^b$ and $\log(1/\lambda_{\min})\le1+\log F\le A\lambda^b$. This is HF_qp with $(A,b)$. HF_qp^n was used only on lists of at most $k$ states on at most $(k-1)T$ qubits. $M$ exists because $3+4C(2+b+\log M)^b$ grows polylogarithmically in $M$.

*Converse.* HF_qp with $(A,a)$ gives $|U|\le2^{A\log^a(2k)}\le2^{A\log^a(2nk)}$ and the same for $1/\lambda_{\min}$. $\square$

**Corollary (case $b=1$).** If every list of $k$ unit stabilizer states on $n$ qubits has a frame of at most $(2nk)^C$ states with $\lambda_{\min}\ge(2nk)^{-C}$, then HF ([[S43742]]) holds: frames of at most $(2k)^A$ states with $\lambda_{\min}\ge(2k)^{-A}$, $A=1+C(3+\log M)$.

**What it gives.**
- Uniformity in $n$ costs nothing for frame questions of quasi-polynomial (or polynomial) size: an $n$-dependent bound $2^{\mathrm{polylog}(nk)}$ already gives HF_qp, and $\mathrm{poly}(nk)$ gives HF. The bound is needed only for $n\le k\,\mathrm{polylog}(k)$.
- So HF_qp can be attacked with methods that lose factors polynomial in $n$ per level of a recursion of depth $\mathrm{polylog}(k)$, such as Pauli splitting with qubit counts. For block-product lists [[S43860]] has exactly such a bound, $(n+1)^{(2^{b+1}+2)\ln k}$; for general lists the only known $n$-dependent bound is $2^n$.
- The merge step needs no cohesion or structure: Lemma 1 holds for every list.

**Restricted classes** (corrected after the referee). The proof transfers to any class of lists that is closed under passing to the logical lists of Lemma 3 for some choice of the Cliffords $E_\sigma$: an $n$-dependent bound $2^{\mathrm{polylog}(nk)}$ on that class gives HF_qp's conclusion on it. Block-product lists with blocks of at most $b_0$ qubits form such a class: their Lagrangians and the codes $K_P$ split block by block, and $E_\sigma$ can be taken as a product of per-block Cliffords, so the logical lists are block-product with blocks of at most $b_0$ qubits. With [[S43860]] this recovers the quasi-polynomial bound of [[S44100]] (exponent $2$) by another route; nothing new there.

**What it does not give.** HF_qp^n is open for general lists, and the reduction to $n\le k\,\mathrm{polylog}(k)$ qubits does not by itself make any known bound quasi-polynomial.
